/* Kit tool: topview (Side and top view). Set-up keys (as the lessons write them): { items: [[x, y, 'name'], ...] (x across,
   y = row; row 0 is nearest us, at the bottom of the map), cols, rows, view: 'side' | 'both', from: 'front' | 'back', words,
   copy, route: [[x, y], ...] (the corners of a path on the map) }. 211 set-ups, all PK: position words, maps, routes, side and
   top views, copying a scene.
   Rebuild (tools audit 18 Dec, round 2; Tim: "the drawings need to be better"; approved mockups/topview_mock2.html #A-#F and
   32-topview-round2-before-after.png). The drawings are tk/m_topview_art.js (window.AwsajTVArt): one dark outline, flat
   colours, one shade, one highlight; a side picture and a picture from above for every thing the lessons name; an unknown
   name is a labelled tile.
   The set-up's squares cannot say "under" (a ball in front of a table is how the lessons write "under the table"), so the plan
   comes from the PROBLEM (P = probInfo: its words; its hidden "Answer:" line when it is on the page): it never contradicts
   them. readProb() finds what the problem asks and offers a plan only when it agrees with the problem (and its answer):
     A  position words  ("Circle the cat under the table"): the two things drawn in that place (under, on, next to, in), an
                        arrow "below the top", the word chips with the word picked
     B  in front of / behind ("Circle the teddy in front of the log"): the front one over the other, the eye "We look from here"
     C  maps from above: a route (what you pass first, what comes after, the way from A to B: the walker walks the route) or
                        a place on the map (find it; the place next to / below another)
     D  side and top view ("A bird looks down. Circle the table seen from above", "Match each thing to its top view", "the
                        house on the map and the model")
     E  plan and model (copy: true): compare (ring what is different), the same, put a thing on the model, build the tower
   Show me (def.demo, the shared frame): 2 to 5 steps, each its own picture (s.dm); new parts fade in, the walker walks the
   route, a thing glides into its place (Web Animations; nothing moves with reduced motion); the strip's answer box is blue
   at the end; the last step has a Why line and a plain Class echo (TK.EQ.end).
   Try it: A / B (mockup F), 2 steps on a step card: 1 drag the thing to the place (dashed drop zones; a wrong one gets a
   gentle toast and it slides back), 2 tap the word. C: tap the place on the map. Otherwise (and with no plan) the free tool:
   the side view (the eye: from the front or the back) and the map from above; tap a thing to light it in both; copy: drag
   the tiles from the tray onto the empty map. */
(function () {
  'use strict';
  const TK = window.AwsajTK, A = window.AwsajTVArt; if (!TK || !A) return;
  const W1 = window.AwsajW1;
  const { esc, NS, HELPBTN, size, clamp, elC } = TK.util;
  const RMQ = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const { OL, f2, RR, E: EL, TX, drawArrow, drawBlockArrow, drawEye, drawHand, drawGirl } = A;
  const C = { bl: '#1565C0', bk: '#0D47A1', ink: '#1A1614', mut: '#6B6158', y: '#fde68a', ye: '#C9A227', o: '#F6B26B', oe: '#C77A1E', paper: '#F6F3EC', line: '#E5DED1',
    floor: '#EFE0C4', floorE: '#D9C29B', grass: '#D3E8BA', grassE: '#9CC77A', map: '#CFE6B2', mapE: '#8DBA69', sky: '#F6F3EC', path: '#E9DFCB', road: '#9A9AA0', roadE: '#6E6E76', hl: '#E3EEFF' };
  if (!document.getElementById('tk-css-topview')) {
    const st = document.createElement('style'); st.id = 'tk-css-topview';
    st.textContent = `.wyt[data-tool="topview"] .tv-mat { fill: var(--paper, ${C.paper}); stroke: var(--line, ${C.line}); stroke-width: 2; }
.wyt[data-tool="topview"] [data-it], .wyt[data-tool="topview"] [data-eye], .wyt[data-tool="topview"] [data-tray], .wyt[data-tool="topview"] [data-chip], .wyt[data-tool="topview"] [data-zone], .wyt[data-tool="topview"] [data-drag] { cursor: pointer; }
.wyt[data-tool="topview"] [data-drag] { touch-action: none; }
.wyt[data-tool="topview"] .tv-pop { transform-box: fill-box; transform-origin: center; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="topview"] .wy-mrow { flex-wrap: wrap; }
.wyt.narrow.dmstack.wy-hasdm:not(.wy-dmon)[data-tool="topview"] .wy-eqn { flex-basis: auto; min-width: 0; }
.wyt[data-tool="topview"] .wy-eqn .eq-op { white-space: nowrap; }
.wyt[data-tool="topview"] .tv-eq { display: inline-flex; align-items: center; justify-content: center; gap: 4px 8px; flex-wrap: wrap; font-size: calc(var(--k, 1) * 1em); }
.wyt.dmstack[data-tool="topview"] .tv-eq,
.wyt.narrow[data-tool="topview"] .tv-eq { font-size: calc(var(--kn, 1) * 1em); }
`;
    document.head.appendChild(st);
  }
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const norm = t => String(t || '').replace(/[’‘`]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim();
  const reEsc = x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  // a thing's name as a sentence says it ("Grandma", "the ducks")
  const kn = k => k && typeof k === 'object' ? k.k : k;
  const nm = k => /^grandma$/i.test(kn(k)) ? 'Grandma' : lc(kn(k));
  const the = k => /^grandma$/i.test(kn(k)) ? 'Grandma' : 'the ' + lc(kn(k));
  // the answer in blue, with its "the": "the <b>shop</b>", "<b>Grandma's house</b>"
  const theA = k => /^grandma$/i.test(kn(k)) ? `<span class="dm-a">Grandma's house</span>` : `the <span class="dm-a">${esc(lc(kn(k)))}</span>`;
  const isP = k => /^(palms|ducks|forest)$/.test(A.kindOf(kn(k)).k || '') || /s$/.test(lc(kn(k))) && !/grass$/.test(lc(kn(k)));
  const be = k => isP(k) ? 'are' : 'is';
  const place = k => /^grandma$/i.test(kn(k)) ? "Grandma's house" : the(k);

  /* ---------------- how big things are next to each other (toy sizes) */
  const NOM = { table: 100, bench: 80, box: 72, hay: 58, log: 46, fence: 70, tree: 190, palms: 200, forest: 190, house: 170, school: 170, shop: 160, cow: 96, sheep: 72, hen: 50,
    dog: 62, cat: 54, ball: 36, teddy: 80, giraffe: 210, camel: 140, duck: 36, ducks: 40, bird: 32, girl: 100, grandma: 106, wolf: 78, car: 70, cube: 40, block: 36, roof: 38, cup: 34,
    plate: 10, pond: 28, road: 14, 'parking lot': 62, garden: 64, playground: 92, 'soccer field': 46, park: 96, grass: 26, river: 18, mud: 16, cave: 130 };
  const kindOf = n => A.kindOf(n).k;
  const nomH = n => NOM[kindOf(n)] || 60;
  const CONTAIN = { box: 1, fence: 1 };
  // the words for each thing's top or room under it
  const UNDERW = { table: 'below the top', bench: 'below the seat', tree: 'below the leaves', palms: 'below the leaves' };
  const SHAPE = { box: 'square', cube: 'square', block: 'rectangle', ball: 'circle', cup: 'circle', plate: 'circle', table: 'rectangle', pond: 'circle', hay: 'rectangle', log: 'rectangle', bench: 'rectangle' };

  /* ---------------- the set-up */
  function parse(cfg) {
    cfg = cfg || {};
    const raw = (Array.isArray(cfg.items) ? cfg.items : []).filter(x => Array.isArray(x) && x.length >= 3);
    const Cn = clamp(parseInt(cfg.cols, 10) || Math.max(1, ...raw.map(x => +x[0] + 1)), 1, 10), R = clamp(parseInt(cfg.rows, 10) || Math.max(1, ...raw.map(x => +x[1] + 1)), 1, 8);
    const items = raw.map((x, i) => ({ x: clamp(Math.round(+x[0]) || 0, 0, Cn - 1), y: clamp(Math.round(+x[1]) || 0, 0, R - 1), k: String(x[2]), i }));
    const view = cfg.view === 'both' ? 'both' : /^(above|top)$/.test(lc(cfg.view)) ? 'top' : 'side', copy = !!cfg.copy;
    const route = (Array.isArray(cfg.route) ? cfg.route : []).filter(p => Array.isArray(p) && p.length >= 2).map(p => [Math.round(+p[0]), Math.round(+p[1])]).filter(p => p.every(Number.isFinite) && p[0] >= 0 && p[1] >= 0 && p[0] < Cn && p[1] < R);
    return { items, C: Cn, R, view, copy, top: view !== 'side' || copy, words: !!cfg.words, from: lc(cfg.from) === 'back' ? 'back' : 'front', hasFrom: !!cfg.from,
      route, placed: {}, lit: [], ylit: [], pick: -1, eyeLit: false, tr: freshTr(), rev: {} };
  }
  const freshTr = () => ({ st: 1, done: false, at: null, tapped: null });
  // the route's squares, one by one (a corner to the next goes straight across, then up or down)
  function routeCells(route) {
    const out = []; if (!route.length) return out;
    out.push(route[0].slice());
    for (let i = 1; i < route.length; i++) {
      let [x, y] = out[out.length - 1]; const [tx, ty] = route[i];
      while (x !== tx) { x += Math.sign(tx - x); out.push([x, y]); }
      while (y !== ty) { y += Math.sign(ty - y); out.push([x, y]); }
    }
    return out;
  }
  // what the route passes: the start, the end, and the things on it or beside it, in order
  function routeOrder(s) {
    const cells = routeCells(s.route); if (cells.length < 2) return null;
    const d = (it, c) => Math.abs(it.x - c[0]) + Math.abs(it.y - c[1]);
    const near = (it, c) => d(it, c) <= 1;
    const atOrNear = c => { const on = s.items.filter(it => d(it, c) === 0); return on.length ? on : s.items.filter(it => near(it, c)); };
    const st = atOrNear(cells[0]), en = atOrNear(cells[cells.length - 1]);
    if (st.length !== 1 || en.length !== 1 || st[0] === en[0]) return null;
    const start = st[0], end = en[0];
    const pass = [];
    s.items.forEach(it => {
      if (it === start || it === end) return;
      // first touch: on the route, or beside it (not only beside the start's or the end's square)
      let k = cells.findIndex(c => d(it, c) === 0);
      if (k < 0) k = cells.findIndex((c, j) => j > 0 && j < cells.length - 1 && near(it, c));
      if (k >= 0) pass.push({ it, k });
    });
    pass.sort((p, q) => p.k - q.k || p.it.x - q.it.x);
    // two things at the same place: no single "first"
    const amb = pass.length > 1 && pass[0].k === pass[1].k;
    return { cells, start, end, pass, amb, straight: s.route.length === 2 || cells.every(c => c[1] === cells[0][1]) || cells.every(c => c[0] === cells[0][0]) };
  }

  /* ---------------- reading the problem */
  const WORDS = [['in front of', 'in front of'], ['behind', 'behind'], ['next to', 'next to'], ['beside', 'next to'], ['at the side of', 'next to'], ['underneath', 'under'], ['under', 'under'], ['below', 'under'], ['beneath', 'under'],
    ['on top of', 'on'], ['on', 'on'], ['inside', 'in'], ['in', 'in'], ['above', 'above'], ['over', 'above']];
  const WRE = WORDS.map(w => reEsc(w[0])).join('|');
  const canon = w => (WORDS.find(x => x[0] === lc(w)) || [])[1] || null;
  // the ways a problem names a thing
  function variants(k) {
    const n = lc(k), K = kindOf(k), out = new Set([n]);
    if (!/s$/.test(n)) out.add(n + 's'); else out.add(n.replace(/s$/, ''));
    Object.keys(A.ALIAS).forEach(a => { if (A.ALIAS[a] === K && K) out.add(a); });
    if (K === 'grandma') { out.add("grandma's house"); out.add('grandma'); }
    if (K === 'palms') { out.add('palm trees'); out.add('palm tree'); }
    if (K === 'forest') { out.add('trees'); out.add('woods'); }
    if (K === 'teddy') out.add('teddy bear');
    if (K === 'cube' || K === 'block') { out.add(n.replace(/^\w+\s+/, '')); }
    return [...out].sort((p, q) => q.length - p.length);
  }
  // the item a word in the problem means (null: none or more than one kind)
  function resolve(s, word) {
    const w = lc(word).replace(/^the\s+/, '');
    const hit = s.items.filter(it => variants(it.k).includes(w));
    if (hit.length) return hit[0];
    if (/^trees?$/.test(w)) { const t = s.items.filter(it => /^(forest|palms|tree)$/.test(kindOf(it.k))); if (t.length === 1 || (t.length && t.every(x => lc(x.k) === lc(t[0].k)))) return t[0]; }
    return null;
  }
  // "the X <word> the Y" statements -> [{ x, y, w }] (x, y items)
  function statements(s, text) {
    const t = ' ' + lc(norm(text)).replace(/[.,!?;:()]/g, ' $& ') + ' ', out = [];
    const names = []; s.items.forEach(it => variants(it.k).forEach(v => names.push([v, it])));
    names.sort((p, q) => q[0].length - p[0].length);
    const alt = names.map(n => reEsc(n[0])).join('|'); if (!alt) return out;
    const re = new RegExp(`(?:^|\\W)(?:the\\s+|a\\s+)?(${alt})\\s+(?:is\\s+|are\\s+|goes\\s+|sits\\s+|stands\\s+|hides\\s+|was\\s+)?(?:right\\s+)?(${WRE})\\s+(?:the\\s+|a\\s+)?(${alt})(?=\\W)`, 'g');
    let m; while ((m = re.exec(t))) {
      const X = names.find(n => n[0] === m[1])[1], Y = names.find(n => n[0] === m[3])[1], w = canon(m[2]);
      if (X && Y && X !== Y && lc(X.k) !== lc(Y.k) && w) out.push({ x: X, y: Y, w, wd: m[2] });
      re.lastIndex = m.index + 1;
    }
    return out;
  }
  // the problem's hidden answer line, when the problem on the page is this one
  function answerOf(P) {
    if (P && typeof P.answer === 'string') return norm(P.answer);
    try { const el = TK.probEl && TK.probEl(); if (!el || !P || norm(TK.textOf(el)) !== norm(P.text)) return ''; const a = el.querySelector('.answer'); return a ? norm(a.textContent).replace(/^Answer:\s*/i, '') : ''; } catch (e) { return ''; }
  }
  const VIEWPT = /\b(ali|sara sees|seat \d|from the front|from the back|both are right|from each side|other side)\b/i;
  function readProb(s, P) {
    const Q = norm(P && P.text), Aw = answerOf(P), q = lc(Q), all = Q + ' ' + Aw;
    if (!Q || !s.items.length) return null;
    // C: a route
    if (s.route.length > 1) {
      const RO = routeOrder(s); if (!RO) return null;
      const who = /\bsara\b/i.test(Q) ? 'Sara' : '';
      const named = [...q.matchAll(/\bstart at the ([a-z' ]+?)(?:[.,]|$)/g)].map(m => resolve(s, m[1]));
      if (named.some(n => n && n !== RO.start)) return null;
      if (/pass(?:es)? first|first place/.test(q)) {
        if (!RO.pass.length || RO.amb) return null;
        const ans = RO.pass[0].it;
        if (Aw && !variants(ans.k).some(v => lc(Aw).includes(v))) return null;
        return { kind: 'route', mode: 'first', RO, ans, who };
      }
      const af = q.match(/\bafter the ([a-z' ]+?)(?:[.?,]|$)/);
      if (af) {
        const Y = resolve(s, af[1]); if (!Y) return null;
        const seq = [RO.start].concat(RO.pass.map(p => p.it), [RO.end]), i = seq.indexOf(Y);
        if (i < 0 || i === seq.length - 1 || RO.amb) return null;
        const ans = seq[i + 1];
        if (Aw && !variants(ans.k).some(v => lc(Aw).includes(v))) return null;
        return { kind: 'route', mode: 'after', RO, ans, after: Y, who };
      }
      const ls = q.match(/\bshow the (.+?),? then (?:the )?([a-z' ]+?)\.?$/);
      if (ls) {
        const names = ls[1].split(/,\s*(?:the\s+)?|\s+and\s+/).concat([ls[2]]).map(x => resolve(s, x));
        const seq = RO.pass.map(p => p.it).concat([RO.end]);
        if (names.some(x => !x) || RO.amb) return null;
        // the names in order along the route
        let j = 0; for (const n of names) { const k = seq.indexOf(n, j); if (k < 0) return null; j = k + 1; }
        return { kind: 'route', mode: 'way', RO, ans: RO.end, who, list: names };
      }
      if (/\bthe way\b|\bdraw a line\b|\bdraw the way\b|\bshow the way\b|\bthe path\b/.test(q)) {
        const fm = q.match(/\bfrom the ([a-z' ]+?) to (?:the )?([a-z' ]+?)(?:[.?,]|$)/), tm = q.match(/\bway to (?:the )?([a-z' ]+?)(?:[.?,]|$)/);
        let a = null, b = null;
        if (fm) { a = resolve(s, fm[1]); b = resolve(s, fm[2]); if (!a || !b) return null; }
        else if (tm) { b = resolve(s, tm[1]); if (!b) return null; }
        else return null;
        if (b !== RO.end || (a && a !== RO.start)) return null;
        return { kind: 'route', mode: 'way', RO, ans: RO.end, who };
      }
      return null;
    }
    // E: copy a scene
    if (s.copy) {
      const cubes = s.items.length > 1 && s.items.every(it => /^(cube|block)$/.test(kindOf(it.k))) && s.items.every(it => it.x === s.items[0].x && it.y === s.items[0].y);
      if (cubes && /\btower\b/.test(q)) return { kind: 'copy', mode: 'tower' };
      if (/\bwhat is different\b|\bsame or different\b|\bcompare\b/.test(q)) {
        // the thing that moved is the one the answer names ("Different: the car is next to the tree"): never a guess
        const src = Aw || Q, dp = lc(src).search(/\bdifferent\b/), L = namedOrder(s, dp >= 0 ? src.slice(dp) : src);
        if (!L.length || /\b(?:same|yes)\b/.test(lc(src).slice(0, 12)) && dp < 0) return null;
        const mv = moveOne(s, L[0], L.find(x => lc(x.k) !== lc(L[0].k)));
        return mv ? { kind: 'copy', mode: 'diff', mv, both: s.view === 'both' } : null;
      }
      if (/\bthe (?:copy|model|picture) that (?:is the same|matches)\b/.test(q)) return { kind: 'copy', mode: 'same', both: s.view === 'both' };
      const pm = q.match(/\b(?:show|draw|put) (?:the|a) ([a-z' ]+?) on the model\b/);
      if (pm && s.view === 'both') { const X = resolve(s, pm[1]); if (X && s.items.filter(it => lc(it.k) === lc(X.k)).length === 1) return { kind: 'copy', mode: 'put', x: X }; }
    }
    // D: side and top views
    if (/\bfrom above\b|\btop view\b|\blooks? down\b/.test(q)) {
      if (/\bmatch each\b/.test(q)) {
        if (s.items.length < 2 || s.items.length > 3 || s.items.some(it => !SHAPE[kindOf(it.k)])) return null;
        const pairs = s.items.map(it => ({ it, sh: SHAPE[kindOf(it.k)] }));
        // the answer, when there is one, matches each thing to the same shape
        if (Aw && pairs.some(p => { const m = lc(Aw).match(new RegExp(`\\b${reEsc(lc(p.it.k))} goes to the (\\w+)`)); return m && m[1] !== p.sh; })) return null;
        if (new Set(pairs.map(p => p.sh)).size < 2) return null;
        return { kind: 'views', mode: 'match', pairs };
      }
      const tm = q.match(/\bthe ([a-z' ]+?) seen from above\b|\bthe ([a-z' ]+?) from above\b/), X = tm && resolve(s, tm[1] || tm[2]);
      if (X) return { kind: 'views', mode: 'one', x: X, with: s.items.filter(it => it !== X && it.x === X.x && it.y === X.y || (it !== X && Math.abs(it.x - X.x) <= 1 && it.y === X.y && SHAPE[kindOf(it.k)] === 'circle' && kindOf(X.k) === 'table')) };
      return null;
    }
    const mm = q.match(/\b(?:find|circle) the ([a-z' ]+?) on the map and the model\b/);
    if (mm) { const X = resolve(s, mm[1]); return X && s.view === 'both' && s.items.filter(it => lc(it.k) === lc(X.k)).length === 1 ? { kind: 'views', mode: 'both', x: X } : null; }
    // C: a place on the map
    if (s.view === 'both') {
      const nx = q.match(/\b(?:the )?(?:place|thing)? ?(?:next to|beside) the ([a-z' ]+?)(?:,|\.|$| at its side)/), fx = q.match(/\b(?:find|circle) the ([a-z' ]+?) (?:next to|beside) the ([a-z' ]+?)(?:[.,]|$)/);
      const bl = q.match(/\bthe place (below|above) the ([a-z' ]+?)(?:[.,]|$)/);
      if (fx && resolve(s, fx[1])) {
        const X = resolve(s, fx[1]), Y = resolve(s, fx[2]); if (!X || !Y) return null;
        const n = neighbours(s, Y, 'side'); return n.length === 1 && n[0] === X ? { kind: 'map', mode: 'next', x: X, y: Y } : null;
      }
      if (nx && /\b(?:find|circle)\b/.test(q)) {
        const Y = resolve(s, nx[1]); if (!Y) return null;
        const n = neighbours(s, Y, 'side'); if (n.length !== 1) return null;
        if (Aw && !variants(n[0].k).some(v => lc(Aw).includes(v)) && !lc(Aw).includes(lc(n[0].k))) return null;
        return { kind: 'map', mode: 'next', x: n[0], y: Y };
      }
      if (bl) {
        const Y = resolve(s, bl[2]); if (!Y) return null;
        let n = neighbours(s, Y, bl[1]); if (!n.length && Aw) n = s.items.filter(it => (bl[1] === 'below' ? it.y < Y.y : it.y > Y.y) && lc(Aw).startsWith('the ' + lc(it.k)));
        return n.length === 1 ? { kind: 'map', mode: bl[1], x: n[0], y: Y } : null;
      }
      const fm = q.match(/\b(?:find|circle) the ([a-z' ]+?)(?: on the map)?(?:[.?]|$)/);
      if (fm && !/\bthings?\b/.test(fm[1])) { const X = resolve(s, fm[1]); return X ? { kind: 'map', mode: 'find', x: X } : null; }
      return null;
    }
    // A / B: "the X <word> the Y" in the side view
    const st = statements(s, Q), sa = Aw ? statements(s, Aw) : [];
    let S0 = st[0];
    const pairOf = x => [x.x, x.y].map(it => lc(it.k)).join('|');
    // a problem about two points of view (Ali, Sara, seat 1, seat 2) uses its answer only when every sentence there
    // about the two things says the same word (Ali: "The bird is next to the tree." Sara: "I can't see the bird.")
    if (!S0 && sa.length && (!VIEWPT.test(all) || sa.every(x => pairOf(x) !== pairOf(sa[0]) || x.w === sa[0].w))) S0 = sa[0];
    if (!S0) return null;
    // every statement about the same two things says the same word (an answer with two seats or two children may differ)
    const same = (st.length ? st.concat(VIEWPT.test(Aw) ? [] : sa) : sa).filter(x => pairOf(x) === pairOf(S0) || pairOf({ x: x.y, y: x.x }) === pairOf(S0));
    if (same.some(x => pairOf(x) === pairOf(S0) && x.w !== S0.w)) return null;
    if (!fits(S0.x.k, S0.y.k, S0.w)) return null;
    return { kind: 'pos', look: /^(in front of|behind)$/.test(S0.w) ? 'B' : 'A', x: S0.x, y: S0.y, w: S0.w, wd: S0.wd || S0.w, back: s.from === 'back' && s.hasFrom };
  }
  // can we draw it: under needs room under, on a top, in a box or a pen
  function fits(xk, yk, w) {
    const Y = kindOf(yk), X = kindOf(xk); if (!Y || !X) return false;
    if (w === 'under') return !!A.UNDER[Y];
    if (w === 'on') return A.SURF[Y] > 0;
    if (w === 'in') return !!CONTAIN[Y];
    return true;
  }
  // the things next to Y on the map: 'side' = the nearest on its left and right in the same row; 'below' / 'above' = the
  // nearest in the same column
  function neighbours(s, Y, dir) {
    const out = [];
    if (dir === 'side') {
      [-1, 1].forEach(dx => { let best = null; s.items.forEach(it => { if (it.y === Y.y && it !== Y && lc(it.k) !== lc(Y.k) && Math.sign(it.x - Y.x) === dx && (!best || Math.abs(it.x - Y.x) < Math.abs(best.x - Y.x))) best = it; }); if (best) out.push(best); });
    } else {
      const dy = dir === 'below' ? -1 : 1; let best = null;
      s.items.forEach(it => { if (it.x === Y.x && it !== Y && Math.sign(it.y - Y.y) === dy && (!best || Math.abs(it.y - Y.y) < Math.abs(best.y - Y.y))) best = it; });
      if (best) out.push(best);
    }
    return out;
  }
  // a model with one thing in another place (E, compare): an animal or a small thing goes to a free square by another thing
  // the things a sentence names, in the order it names them
  function namedOrder(s, text) {
    const t = ' ' + lc(norm(text)) + ' ', hits = [];
    s.items.forEach(it => variants(it.k).forEach(v => { const m = t.search(new RegExp(`\\b${v.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`)); if (m >= 0) hits.push([m, it]); }));
    hits.sort((p, q) => p[0] - q[0]);
    const seen = new Set(); return hits.map(h => h[1]).filter(it => { const k = lc(it.k); if (seen.has(k)) return false; seen.add(k); return true; });
  }
  // the copy with one thing moved: it, next to by when the answer names one
  function moveOne(s, it, by) {
    const occ = new Set(s.items.map(o => o.x + '_' + o.y));
    const near = by ? [by].concat(s.items.filter(o => o !== by)) : s.items;
    for (const o of near) {
      if (o === it || (o.x === it.x && o.y === it.y)) continue;
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, -1], [0, 1]]) {
        const x = o.x + dx, y = o.y + dy;
        if (x < 0 || y < 0 || x >= s.C || y >= s.R || occ.has(x + '_' + y)) continue;
        if (Math.abs(x - it.x) + Math.abs(y - it.y) < (o === by ? 1 : 2)) continue;
        return { i: it.i, x, y, by: o };
      }
    }
    return null;
  }

  /* ================================================================ drawing helpers */
  const tw = (t, fs) => [...String(t)].reduce((a, ch) => a + (/[ .,']/.test(ch) ? 0.3 : /[mw]/.test(ch) ? 0.9 : /[A-Z]/.test(ch) ? 0.7 : /[il]/.test(ch) ? 0.32 : 0.6), 0) * fs;
  const chipW = t => Math.max(84, tw(t, 22) + 42);
  function chip(cx, cy, t, on, id, hit) {
    const w = chipW(t);
    return `<g data-id="${id}"${hit ? ` data-chip="${esc(t)}" role="button" aria-label="${esc(t)}"` : ''}${on ? ' class="tv-pop"' : ''}><rect x="${f2(cx - w / 2)}" y="${f2(cy - 25)}" width="${f2(w)}" height="50" rx="25" fill="${on ? C.bl : '#fff'}" stroke="${C.bl}" stroke-width="3.5"/>` + TX(cx, cy + 1, t, { c: on ? '#fff' : C.bl, sz: 22 }) + '</g>';
  }
  function chipRow(cx, cy, words, sel, hit, maxW, k0) {
    let ws = words.map(chipW); const gap = 14; let tot = ws.reduce((a, b) => a + b, 0) + gap * (ws.length - 1);
    const k = Math.min(k0 || 1, maxW && tot > maxW ? maxW / tot : 1);
    let x = cx - tot * k / 2, o = '';
    words.forEach((t, i) => { o += `<g transform="translate(${f2(x + ws[i] * k / 2)} ${f2(cy)}) scale(${f2(k)})">${chip(0, 0, t, t === sel, 'chip' + i, hit)}</g>`; x += (ws[i] + gap) * k; });
    return o;
  }
  // a name tag under or over a thing
  const tag = (x, y, t, o = {}) => TX(x, y, t, Object.assign({ sz: 22, halo: 7 }, o));
  // a ring round a thing: blue (the answer) or yellow (look here)
  function ring(id, cx, cy, rx, ry, kind) {
    const c = kind === 'y' ? '#E0A800' : C.bl;
    return `<g data-id="${id}" pointer-events="none"><ellipse cx="${f2(cx)}" cy="${f2(cy)}" rx="${f2(rx)}" ry="${f2(ry)}" fill="none" stroke="#fff" stroke-width="12"/><ellipse cx="${f2(cx)}" cy="${f2(cy)}" rx="${f2(rx)}" ry="${f2(ry)}" fill="${kind === 'y' ? 'rgba(253,230,138,.28)' : 'none'}" stroke="${c}" stroke-width="6"${kind === 'd' ? ' stroke-dasharray="13 9"' : ''}/></g>`;
  }
  // a thing we have no drawing for: a labelled tile
  function tile(name, x, y, w, h) {
    const fs = clamp(w / Math.max(3, String(name).length) * 1.5, 14, 26);
    return `<g><rect x="${f2(x - w / 2)}" y="${f2(y - h)}" width="${f2(w)}" height="${f2(h)}" rx="12" fill="#fff" stroke="${OL}" stroke-width="4"/>` + TX(x, y - h / 2, name, { sz: fs }) + '</g>';
  }
  const sideArt = (name, x, y, h, o) => A.has(name) ? A.side(name, x, y, h, o) : tile(name, x, y, Math.max(60, h * 1.2), Math.max(40, h * 0.7));
  const topArt = (name, x, y, sz) => A.has(name) ? A.top(name, x, y, sz) : tile(name, x, y + sz * 0.3, sz * 0.9, sz * 0.6);
  const sideW = (name, h) => { const D = A.natural(name); return D ? D.w * h / D.h : h * 1.2; };

  // names that never sit on one another: a name that would cover another moves down a line, then up, else it is left
  // out (a ringed thing's name always shows: it goes first)
  function placeLabels(L) {
    const box = l => { const w = tw(l.t, l.sz) + 8, x0 = l.a === 'start' ? l.x : l.x - w / 2; return [x0, l.y - l.sz * 0.6, x0 + w, l.y + l.sz * 0.6]; };
    const hit = (a, b) => a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3], done = [];
    let g = '';
    L.filter(Boolean).sort((a, b) => b.must - a.must).forEach(l => {
      for (const dy of [0, l.sz * 1.1, -l.sz * 1.1]) {
        const m = Object.assign({}, l, { y: l.y + dy }), b = box(m);
        if (!done.some(d => hit(d, b)) || (l.must && dy === -l.sz * 1.1)) { done.push(b); g += TX(m.x, m.y, m.t, { sz: m.sz, c: m.c, a: m.a || 'middle', halo: 7 }); return; }
      }
    });
    return g;
  }

  /* ================================================================ A / B / F: two things in a place */
  // the parts in units: [{ k, x, y (ground, up is minus), h, o (options), id, z (draw order) }]
  function relParts(X, Y, w) {
    const kx = kindOf(X), ky = kindOf(Y);
    let hy = nomH(Y), hx = nomH(X);
    hx = clamp(hx, hy * 0.3, hy * 2.4);
    const wy = () => sideW(Y, hy), wx = () => sideW(X, hx);
    const P = [];
    const py = { k: Y, x: 0, y: 0, h: hy, id: 'y', z: 1 };
    if (w === 'under') {
      hx = Math.min(hx, (A.UNDER[ky] || 0.5) * hy * 0.82); if (/^(tree|palms)$/.test(ky)) hx = Math.min(nomH(X), A.UNDER[ky] * hy * 1.15);
      P.push(py, { k: X, x: 0, y: 0, h: hx, id: 'x', z: 2 });
    } else if (w === 'on') {
      const surf = A.SURF[ky] * hy; if (wx() > wy() * 0.6) hx *= wy() * 0.6 / wx();
      P.push(py, { k: X, x: 0, y: -surf, h: hx, id: 'x', z: 2 });
    } else if (w === 'in') {
      if (ky === 'fence') { hy = hx / 1.25; const fw = Math.max(wx() * 1.7, hy * 2.2), D = A.natural(Y), nw = fw * D.h / hy; P.push({ k: Y, x: 0, y: -hy * 0.22, h: hy * 0.9, id: 'yb', z: 0, o: { part: 'back', w: nw } }, { k: X, x: 0, y: -hy * 0.1, h: hx, id: 'x', z: 1 }, { k: Y, x: 0, y: 0, h: hy, id: 'y', z: 2, o: { w: nw } }); }
      else { hx = Math.min(hx, hy * 1.05); P.push({ k: Y, x: 0, y: 0, h: hy, id: 'yb', z: 0, o: { open: true, part: 'back' } }, { k: X, x: -hy * 0.08, y: -hy * 0.32, h: hx, id: 'x', z: 1 }, { k: Y, x: 0, y: 0, h: hy, id: 'y', z: 2, o: { open: true, part: 'front' } }); }
    } else if (w === 'next to') {
      P.push(py, { k: X, x: wy() / 2 + wx() / 2 + Math.max(10, hy * 0.08), y: 0, h: hx, id: 'x', z: 2 });
    } else if (w === 'in front of') {
      // a big thing in front hides the thing behind: it stands lower and a bit to the side, so both show
      const big = hx > hy * 0.6, dy = Math.min(hy * 0.3, Math.max(hx, hy) * (big ? 0.24 : 0.16));
      P.push(py, { k: X, x: -wy() * (big ? 0.3 : 0.08), y: dy, h: hx, id: 'x', z: 2 });
    } else if (w === 'behind') {
      hx *= 0.9; const big = hx > hy * 1.4;
      P.push({ k: X, x: big ? wy() * 0.1 : wy() * 0.24, y: -hy * 0.14, h: hx, id: 'x', z: 0 }, Object.assign(py, { z: 1 }));
    } else if (w === 'above') {
      P.push(py, { k: X, x: 0, y: -(hy + Math.max(18, hx * 0.5)), h: hx, id: 'x', z: 2 });
    } else return null;
    return P;
  }
  const extent = p => { const w = sideW(p.k, p.h) * (p.o && p.o.w ? p.o.w / (A.natural(p.k) || { w: 1 }).w : 1); return { x0: p.x - w / 2, x1: p.x + w / 2, y0: p.y - p.h * (p.k && kindOf(p.k) === 'log' ? 1.4 : p.k && kindOf(p.k) === 'box' && p.o && p.o.open ? 1.3 : 1.02), y1: p.y }; };
  // the words for the chips (5 or fewer): the answer and its neighbours
  const CHIPS = ['on', 'under', 'next to', 'in', 'in front of', 'behind', 'above'];
  function chipWords(w) {
    const base = ['on', 'under', 'next to', 'in front of', 'behind'];
    if (!base.includes(w)) base.splice(w === 'in' ? 3 : 4, 1, w);
    return CHIPS.filter(x => base.includes(x));
  }
  // F: the drop zones (the answer and up to 2 others that have room)
  function zoneWords(X, Y, w) {
    const ky = kindOf(Y), out = [w];
    ['next to', 'on', 'under'].forEach(z => { if (out.length < 3 && z !== w && fits(X, Y, z) && !(w === 'in' && z === 'on')) out.push(z); });
    if (out.length < 2) out.push(w === 'in front of' ? 'next to' : 'in front of');
    void ky; return out;
  }
  /* the scene: V = { X, Y, w, show: 'y' | 'xy', hl: 'x' | 'y', arrow, chips, sel, eye, from, zones, start, tag } in box bx */
  function relScene(V, bx) {
    const parts = relParts(V.X, V.Y, V.w) || [];
    const shown = parts.filter(p => p.id !== 'x' || V.show !== 'y');
    // the space: the parts, the zones' places, the start of the drag
    const zs = (V.zones || []).map(z => { const pp = relParts(V.X, V.Y, z) || [], px = pp.find(p => p.id === 'x'); return { z, p: px }; }).filter(z => z.p);
    let ext = parts.map(extent);
    zs.forEach(z => ext.push(extent(z.p)));
    const pX = parts.find(p => p.id === 'x'), pY = parts.find(p => p.id === 'y');
    const startP = V.start ? { k: V.X, x: Math.min(...ext.map(e => e.x0)) - sideW(V.X, pX.h) * 0.75 - 20, y: 0, h: pX.h, id: 'xs' } : null;
    if (startP) ext.push(extent(startP));
    const x0 = Math.min(...ext.map(e => e.x0)), x1 = Math.max(...ext.map(e => e.x1)), y0 = Math.min(...ext.map(e => e.y0)), y1 = Math.max(...ext.map(e => e.y1));
    // a short box (a Guide tab, a band): smaller chips, the eye in the corner of the floor
    const cmp = bx.h < 340, chK = cmp ? 0.78 : 1;
    // a very short box shows no word chips in Show me (the sentence over the picture has the word): the things stay big
    if (cmp && bx.h < 250 && V.chips && !V.chipHit && !V.keepChips) V = Object.assign({}, V, { chips: null });
    const chipH = V.chips ? (cmp ? 52 : 70) : 0, eyeH = V.eye ? (cmp ? 30 : 56) : 0, top = bx.y + (cmp ? 38 : 46), bot = bx.y + bx.h - chipH - eyeH - (cmp ? 16 : 24);
    const k = Math.min((bx.w - 120) / (x1 - x0), (bot - top) / (y1 - y0), 3.2);
    const ox = bx.x + bx.w / 2 - (x0 + x1) / 2 * k, oy = bot - y1 * k;
    const X = u => ox + u * k, Yp = u => oy + u * k;
    const gy = Yp(0);
    let g = `<path d="M${bx.x + 2} ${f2(gy - 26)}H${bx.x + bx.w - 2}V${f2(bx.y + bx.h - chipH - 2)}H${bx.x + 2}Z" fill="${V.grass ? C.grass : C.floor}"/><path d="M${bx.x + 2} ${f2(gy - 26)}H${bx.x + bx.w - 2}" stroke="${V.grass ? C.grassE : C.floorE}" stroke-width="4"/>`;
    // the drop zones (Try it): dashed boxes with their words
    const zoneG = zs.map(z => {
      const e = extent(z.p), pad = 14, zx = X(e.x0) - pad, zy = Yp(e.y0) - pad, zw = (e.x1 - e.x0) * k + 2 * pad, zh = (e.y1 - e.y0) * k + 2 * pad;
      const hot = V.hot === z.z;
      return { z: z.z, r: [zx, zy, zw, zh], g: `<g data-zone="${esc(z.z)}" data-id="zone-${esc(z.z)}" role="button" aria-label="${esc(z.z)}"><rect x="${f2(zx)}" y="${f2(zy)}" width="${f2(zw)}" height="${f2(zh)}" rx="14" fill="${hot ? C.hl : 'rgba(255,255,255,.6)'}" stroke="${hot ? C.bl : '#A99F90'}" stroke-width="${hot ? 4.5 : 3.5}" stroke-dasharray="${hot ? '12 8' : '10 8'}"/>` + TX(zx + zw / 2, z.z === 'in front of' ? zy + zh - 16 : zy + zh / 2, z.z === V.w && V.wd ? V.wd : z.z, { c: hot ? C.bl : C.mut, sz: hot ? 26 : 23, halo: 6 }) + '</g>' };
    });
    // a zone under a table is drawn after the table (it is in front of the legs), the others before
    const after = zoneG.filter(z => z.z !== 'behind'), before = zoneG.filter(z => !after.includes(z));
    g += before.map(z => z.g).join('');
    const spot = {};
    shown.slice().sort((p, q) => p.z - q.z).forEach(p => {
      const e = extent(p);
      spot[p.id] = { x: X(p.x), y: Yp(p.y), w: (e.x1 - e.x0) * k, h: (e.y1 - e.y0) * k, top: Yp(e.y0) };
      const hl = (V.hl === 'x' && p.id === 'x') || (V.hl === 'y' && (p.id === 'y' || p.id === 'yb'));
      if (hl && p.id !== 'yb') g += `<ellipse data-id="hl-${p.id}" cx="${f2(X(p.x))}" cy="${f2(Yp(p.y) - p.h * k * 0.5)}" rx="${f2((e.x1 - e.x0) * k * 0.62 + 10)}" ry="${f2(p.h * k * 0.66 + 10)}" fill="rgba(253,230,138,.45)" stroke="#E0A800" stroke-width="5" stroke-dasharray="12 8" pointer-events="none"/>`;
      if (p.id === 'x' && zoneG.length && !V.placed) return;
      g += `<g data-id="${p.id}"${p.id === 'x' ? ' class="tv-x"' : ''}>${sideArt(p.k, X(p.x), Yp(p.y), p.h * k, p.o)}</g>`;
    });
    g += after.map(z => z.g).join('');
    if (startP && !V.placed) {
      const sx = X(startP.x), sy = Yp(0) + 6;
      g += `<g data-drag="x" data-id="xs" role="button" aria-label="${esc(nm(V.X))}">${sideArt(V.X, sx, sy, startP.h * k)}<rect x="${f2(sx - sideW(V.X, startP.h) * k / 2 - 10)}" y="${f2(sy - startP.h * k - 10)}" width="${f2(sideW(V.X, startP.h) * k + 20)}" height="${f2(startP.h * k + 20)}" fill="transparent"/></g>`;
      if (!V.noHand) g += `<g data-id="hand" pointer-events="none">${drawArrow(sx + 10, sy - startP.h * k - 30, (zoneG[0] ? zoneG.find(z => z.z === V.w).r[0] - 12 : sx + 120), (zoneG[0] ? zoneG.find(z => z.z === V.w).r[1] + 30 : sy), { c: C.mut, w: 5, bend: 60, dash: '2 12', head: 20, halo: false })}${drawHand(sx + 14, sy - startP.h * k * 0.45, 0.62, -24)}</g>`;
    }
    // the names, when the step asks to find a thing
    if (V.tag) { const sp = spot[V.tag === 'x' ? 'x' : 'y'], t = nm(V.tag === 'x' ? V.X : V.Y); if (sp) g += tag(sp.x, Math.max(bx.y + 24, sp.top - 22), t, { c: C.ink, id: 'tag-' + V.tag }); }
    // the arrow and its words ("below the top", "nothing in the way")
    if (V.arrow && spot.x) {
      const SX = spot.x, sx = SX.x, sy = SX.y - (SX.h || 40) * 0.5, lab = arrowWords(V), right = sx < bx.x + bx.w * 0.62;
      const lx = right ? bx.x + bx.w - 30 - tw(lab, 24) / 2 : bx.x + 30 + tw(lab, 24) / 2, ly = bx.y + 30;
      let tx = sx + (right ? 1 : -1) * Math.min(SX.w * 0.5 + 6, 90), ty = sy;
      if (V.w === 'behind') { const yy = (relParts(V.X, V.Y, V.w) || []).find(p => p.id === 'y'); if (yy) { tx = X(yy.x) + (right ? 1 : -1) * sideW(yy.k, yy.h) * k * 0.3; ty = Yp(yy.y) - yy.h * k * 0.6; } }
      if (V.w === 'next to') { const yy = parts.find(p => p.id === 'y'); tx = (X(yy.x) + sideW(yy.k, yy.h) * k / 2 + sx - SX.w / 2) / 2; ty = gy - 18; }
      if (V.w === 'on' || V.w === 'above') { tx = sx + (right ? 1 : -1) * SX.w * 0.55; ty = sy; }
      g += `<g data-id="arrow" pointer-events="none">${drawArrow(lx + (right ? -20 : 20), ly + 22, tx, ty, { bend: right ? -40 : 40 })}${TX(lx, ly, lab, { c: C.bl, sz: 24, halo: true })}</g>`;
    }
    // the eye: we look from here
    if (V.eye && !cmp) { const ey = bx.y + bx.h - chipH - eyeH / 2 - 6; g += `<g data-id="eye" pointer-events="none">${drawEye(bx.x + bx.w / 2 - 100, ey, 0.85)}${TX(bx.x + bx.w / 2 - 58, ey + 1, V.back ? 'We look from the back' : 'We look from here', { sz: 20, a: 'start' })}</g>`; }
    else if (V.eye) { const ey = bx.y + bx.h - chipH - eyeH / 2 - 4, ex = V.start ? bx.x + bx.w - 210 : bx.x + 40; g += `<g data-id="eye" pointer-events="none">${drawEye(ex, ey, 0.55)}${TX(ex + 28, ey + 1, V.back ? 'We look from the back' : 'We look from here', { sz: 19, a: 'start', halo: 5 })}</g>`; }
    if (V.chips) g += chipRow(bx.x + bx.w / 2, bx.y + bx.h - (cmp ? 28 : 38), V.chips, V.sel, !!V.chipHit, bx.w - 24, chK);
    return { g, zones: zoneG.map(z => ({ z: z.z, r: z.r })), spot, k, X, Yp };
  }
  function arrowWords(V) {
    const ky = kindOf(V.Y);
    return V.w === 'under' ? UNDERW[ky] || 'below it' : V.w === 'on' ? 'on the top' : V.w === 'next to' ? 'at its side' : V.w === 'in' ? 'inside' : V.w === 'above' ? 'higher up'
      : V.w === 'in front of' ? 'nothing in the way' : `the ${nm(V.Y)} is in the way`;
  }

  /* ================================================================ the map from above (C, D, E, the free tool) */
  // sd = { items, C, R, route }, P = box; o = { rings: {i: 'b' | 'y' | 'd'}, walk: k (a route square), trail: k, labels, lit, ylit, hide: {i}, cell: true (copy squares), eye: 'front' | 'back' | null, hitCells }
  function mapGeo(sd, P, o = {}) {
    const eye = o.eye ? 48 : 0;
    // squares that may stretch a little (up to 1.25 : 1 either way), so a map fills its box
    let qx = Math.min(170, (P.w - 24) / sd.C), qy = Math.min(170, (P.h - 24 - eye) / sd.R);
    qx = Math.floor(Math.min(qx, qy * 1.25)); qy = Math.floor(Math.min(qy, qx * (sd.R === 1 ? 2 : 1.4)));
    const q = Math.min(qx, qy), gw = qx * sd.C, gh = qy * sd.R, x0 = P.x + (P.w - gw) / 2, y0 = P.y + (P.h - eye - gh) / 2 + (o.eye === 'back' ? eye : 0);
    return { q, qx, qy, gw, gh, x0, y0, cx: x => x0 + (x + 0.5) * qx, cy: y => y0 + (sd.R - 1 - y + 0.5) * qy, rx: x => x0 + x * qx, ry: y => y0 + (sd.R - 1 - y) * qy };
  }
  function mapG(sd, P, o = {}) {
    const T = mapGeo(sd, P, o), q = T.q, qx = T.qx, qy = T.qy;
    let g = `<path d="${RR(T.x0 - 6, T.y0 - 6, T.gw + 12, T.gh + 12, 16)}" fill="${C.map}" stroke="${C.mapE}" stroke-width="4"/>`;
    // a few grass tufts on empty squares
    const occ = new Set(sd.items.map(it => it.x + '_' + it.y));
    const cells = routeCells(sd.route || []), onRoute = new Set(cells.map(c => c[0] + '_' + c[1]));
    let tf = '';
    for (let x = 0; x < sd.C; x++) for (let y = 0; y < sd.R; y++) if (!occ.has(x + '_' + y) && !onRoute.has(x + '_' + y) && (x * 7 + y * 3) % 4 === 1) tf += A.tuftP(T.cx(x) + q * 0.22, T.cy(y) + q * 0.3, Math.max(0.6, q / 110));
    if (tf) g += `<path d="${tf}" fill="none" stroke="#7FB05C" stroke-width="3.5" stroke-linecap="round" pointer-events="none"/>`;
    if (o.cell) for (let x = 0; x < sd.C; x++) for (let y = 0; y < sd.R; y++) g += `<rect data-cell="${x}_${y}" x="${f2(T.rx(x) + 3)}" y="${f2(T.ry(y) + 3)}" width="${qx - 6}" height="${qy - 6}" rx="10" fill="rgba(255,255,255,.28)" stroke="${o.hotCells ? '#7E9A68' : 'rgba(255,255,255,.7)'}" stroke-width="2.5"${o.hotCells ? ' stroke-dasharray="8 6"' : ''}/>`;
    // the route: a grey road when it runs past the places, else a sandy path
    if (cells.length > 1) {
      const pts = cells.map(c => [T.cx(c[0]), T.cy(c[1])]);
      const road = cells.slice(1, -1).every(c => !occ.has(c[0] + '_' + c[1])) && cells.length >= 4 && sd.route.length === 2;
      if (road) {
        const yy = pts[0][1], xa = Math.min(pts[0][0], pts[pts.length - 1][0]), xb = Math.max(pts[0][0], pts[pts.length - 1][0]), horiz = cells.every(c => c[1] === cells[0][1]);
        if (horiz) {
          // footpaths from the start and the end to the road
          (o.ends || []).forEach(it => { if (it.y !== cells[0][1]) g += `<path d="M${f2(T.cx(it.x))} ${f2(yy)}V${f2(T.cy(it.y))}" stroke="${C.path}" stroke-width="${f2(q * 0.3)}" stroke-linecap="round" pointer-events="none"/>`; });
          g += `<path d="M${f2(T.x0)} ${f2(yy - q * 0.3)}H${f2(T.x0 + T.gw)}V${f2(yy + q * 0.3)}H${f2(T.x0)}Z" fill="${C.road}" pointer-events="none"/><path d="M${f2(T.x0)} ${f2(yy - q * 0.3)}H${f2(T.x0 + T.gw)}M${f2(T.x0)} ${f2(yy + q * 0.3)}H${f2(T.x0 + T.gw)}" stroke="${C.roadE}" stroke-width="5" pointer-events="none"/><path d="M${f2(T.x0 + 14)} ${f2(yy)}H${f2(T.x0 + T.gw - 14)}" stroke="#fff" stroke-width="5" stroke-dasharray="22 18" opacity=".9" pointer-events="none"/>`;
          void xa; void xb;
        } else g += `<polyline points="${pts.map(p => p.map(f2).join(',')).join(' ')}" fill="none" stroke="${C.path}" stroke-width="${f2(q * 0.36)}" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`;
      } else g += `<polyline points="${pts.map(p => p.map(f2).join(',')).join(' ')}" fill="none" stroke="#B9A57E" stroke-width="${f2(q * 0.36 + 6)}" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/><polyline points="${pts.map(p => p.map(f2).join(',')).join(' ')}" fill="none" stroke="${C.path}" stroke-width="${f2(q * 0.36)}" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`;
      T.roadY = road ? 1 : 0; T.pts = pts;
    }
    // the things: from above, their names under them. A thing with empty squares at its sides may be drawn bigger
    const byCell = {}; sd.items.forEach(it => { if (o.hide && o.hide[it.i]) return; (byCell[it.x + '_' + it.y] = byCell[it.x + '_' + it.y] || []).push(it); });
    const used = new Set(sd.items.map(it => it.x + '_' + it.y));
    const freeAt = (x, y) => x < 0 || x >= sd.C ? 0.4 : used.has(x + '_' + y) ? 0 : 1;
    const sizeAt = (x, y) => Math.min(qy * 0.9, qx * (0.9 + 0.85 * Math.min(freeAt(x - 1, y), freeAt(x + 1, y))), 150);
    const labs = [];
    Object.values(byCell).forEach(L => {
      // a table (a box, a fence, the hay) and what is on it or in it share the square: the base first and big, the rest on it
      const baseOf = it => { const kk = kindOf(it.k); return kk === 'table' || kk === 'bench' || A.SURF[kk] > 0 || !!CONTAIN[kk]; };
      L.sort((p, qq) => baseOf(qq) - baseOf(p));
      const S0 = sizeAt(L[0].x, L[0].y);
      const n = L.length, big = n > 1 && baseOf(L[0]), pen = big && kindOf(L[0].k) === 'fence';
      L.forEach((it, j) => {
        const sz = big ? (j ? S0 * (pen ? 0.6 : 0.5) : S0 * 1.02) : n > 1 ? S0 * 0.66 : S0;
        const cx = T.cx(it.x) + (big ? (j ? (j - 1 - (n - 2) / 2) * S0 * 0.4 : 0) : n > 1 ? (j - (n - 1) / 2) * Math.min(qx * 0.42, S0 * 0.5) : 0), cy = T.cy(it.y) - qy * 0.06 - (big && j ? S0 * 0.04 : 0);
        const lit = (o.lit || []).includes(it.i), yl = (o.ylit || []).includes(it.i);
        if (lit || yl) g += `<rect x="${f2(T.rx(it.x) + 4)}" y="${f2(T.ry(it.y) + 4)}" width="${qx - 8}" height="${qy - 8}" rx="14" fill="${lit ? '#FFE2C2' : C.y}" fill-opacity=".7" stroke="${lit ? C.oe : C.ye}" stroke-width="4" pointer-events="none"/>`;
        g += `<g data-it="${it.i}" data-id="mt${it.i}" aria-label="${esc(nm(it.k))}">${pen && !j ? `<g transform="translate(${f2(cx)} ${f2(cy)})">${A.T.pen(sz / 100)}</g>` : topArt(it.k, cx, cy, sz)}<rect x="${f2(T.rx(it.x) + 2)}" y="${f2(T.ry(it.y) + 2)}" width="${qx - 4}" height="${qy - 4}" fill="transparent"/></g>`;
        if (o.labels !== false && j === 0) labs.push([it, T.cx(it.x), Math.min(T.cy(it.y) - qy * 0.06 + S0 * 0.5 + 4, T.ry(it.y) + qy + 6), L.slice(1).filter(z => !big).map(z => z.k)]);
      });
    });
    const lfs = clamp(Math.round(Math.min(qx * 1.5, qy) * 0.23), 16, 25);
    // rings (under the names, so a name always shows)
    Object.keys(o.rings || {}).forEach(i => { const it = sd.items.find(x => x.i === +i); if (!it) return; const S0 = sizeAt(it.x, it.y); g += ring('ring' + i, T.cx(it.x), T.cy(it.y) - qy * 0.06, S0 * 0.62, Math.min(S0, qy) * 0.56, o.rings[i]); });
    // squares too small for every name: only the ringed things keep theirs
    g += placeLabels(labs.map(([it, x, y]) => { const r = o.rings && o.rings[it.i], ans = r === 'b'; return q < 40 && r !== 'b' ? null : { x, y, t: cap2(it.k, sd), sz: ans ? lfs + 2 : lfs, c: ans ? C.bl : C.ink, must: !!r }; }));
    // the route as blue dots (Show me), up to the walker
    if (o.trail != null && T.pts) {
      const k = Math.max(0, Math.min(T.pts.length - 1, o.trail)), pts = T.pts.slice(0, k + 1);
      const off = T.roadY ? qy * 0.12 : 0;
      if (pts.length > 1) g += `<polyline data-id="trail" points="${pts.map(p => [p[0], p[1] + off].map(f2).join(',')).join(' ')}" fill="none" stroke="${C.bl}" stroke-width="10" stroke-dasharray="0.1 19" stroke-linecap="round" stroke-linejoin="round" pointer-events="none"/>`;
      if (o.arrowEnd && pts.length > 1) { const a = pts[pts.length - 2], b = pts[pts.length - 1]; g += `<g data-id="trailhead" pointer-events="none">${drawArrow(a[0] + (b[0] - a[0]) * 0.4, a[1] + off + (b[1] - a[1]) * 0.4, b[0] - Math.sign(b[0] - a[0]) * q * 0.32, b[1] + off - Math.sign(b[1] - a[1]) * q * 0.32, { w: 0.1, head: 24, halo: false })}</g>`; }
    }
    if (o.walk != null && T.pts) {
      const p = T.pts[clamp(o.walk, 0, T.pts.length - 1)], gs = clamp(q / 150, 0.42, 0.72);
      g += `<g data-id="walker" pointer-events="none">${drawGirl(p[0], p[1] + q * 0.22, gs)}${o.who ? TX(p[0] + 34 * gs + 6, p[1] + q * 0.22 - 60 * gs, o.who, { sz: 19, a: 'start', halo: 6 }) : ''}</g>`;
    }
    // the eye (the free tool): where the side view looks from
    if (o.eye) { const ex = T.x0 + T.gw / 2, ey = o.eye === 'back' ? T.y0 - 30 : T.y0 + T.gh + 30; g += `<g data-eye="1" role="button" aria-label="Look from the other side"><circle cx="${f2(ex)}" cy="${f2(ey)}" r="26" fill="${o.eyeLit ? '#FFE2C2' : '#fff'}" stroke="${o.eyeLit ? C.oe : '#C9C2B4'}" stroke-width="3"/>${drawEye(ex, ey, 0.56)}</g>` + TX(ex + 36, ey + 1, o.eye, { sz: 20, a: 'start', c: C.mut }); }
    return { g, T };
  }
  const cap2 = (k) => /^grandma$/i.test(k) ? 'Grandma' : lc(k);

  /* ---------------- the side view of the whole set-up (the model; the free tool) */
  function sideG(sd, P, o = {}) {
    const R = sd.R, Cn = sd.C, from = o.from || 'front';
    const dep = it => from === 'front' ? it.y : R - 1 - it.y, col = it => from === 'front' ? it.x : Cn - 1 - it.x;
    const gt = P.y + P.h * 0.34, gb = P.y + P.h - (o.eyeRow ? 50 : 12) - (o.labels !== false && !o.eyeRow ? 22 : 0);
    let g = `<path d="M${P.x + 2} ${f2(gt)}H${P.x + P.w - 2}V${f2(P.y + P.h - 2)}H${P.x + 2}Z" fill="${o.grass ? C.grass : C.floor}"/><path d="M${P.x + 2} ${f2(gt)}H${P.x + P.w - 2}" stroke="${o.grass ? C.grassE : C.floorE}" stroke-width="4"/>`;
    const cw = (P.w - 40) / Cn, items = sd.items.filter(it => !(o.hide && o.hide[it.i]));
    // the biggest thing sets the size: everything at toy sizes, the front row biggest
    const maxN = Math.max(...sd.items.map(it => nomH(it.k)), 1);
    const base = d => gb - 6 - (R > 1 ? d * (gb - 6 - gt - 18) / (R - 1) : 0), sc = d => R > 1 ? 1 - 0.38 * d / (R - 1) : 1;
    // things may be wider than their column when no neighbour stands in the same row
    let gapMin = 3; sd.items.forEach(a => sd.items.forEach(b => { if (a !== b && a.y === b.y && a.x !== b.x) gapMin = Math.min(gapMin, Math.abs(a.x - b.x)); }));
    const fac = R > 1 ? clamp(gapMin * 0.95, 1.15, 1.9) : 1.25;
    // as big as the board allows: the widest thing fits its column, a tall thing at the back stays inside the board
    const z0 = Math.min((gb - P.y - 40) * 0.92, cw * fac * maxN / Math.max(...sd.items.map(it => sideW(it.k, nomH(it.k))), 1),
      ...sd.items.map(it => (base(dep(it)) - P.y - 30) * maxN / (nomH(it.k) * sc(dep(it)))));
    const mid = P.x + P.w / 2, xAt = (c, d) => { const x = P.x + 20 + (c + 0.5) * cw; return mid + (x - mid) * (R > 1 ? 1 - 0.18 * d / (R - 1) : 1); };
    const cells = {}; items.forEach(it => { const key = it.x + '_' + it.y; (cells[key] = cells[key] || []).push(it); });
    const order = Object.values(cells).sort((p, q) => dep(q[0]) - dep(p[0]) || 0);
    const labs = [], spots = {};
    order.forEach(L => {
      const d = dep(L[0]), s0 = sc(d), cx = xAt(col(L[0]), d), by = base(d);
      const hOf = it => nomH(it.k) / maxN * z0 * s0;
      const put = (it, x, y, h, opt) => {
        spots[it.i] = { x, y, h, w: sideW(it.k, h) };
        const lit = (o.lit || []).includes(it.i), yl = (o.ylit || []).includes(it.i);
        if (lit || yl) g += `<ellipse cx="${f2(x)}" cy="${f2(y - h * 0.5)}" rx="${f2(sideW(it.k, h) * 0.6 + 8)}" ry="${f2(h * 0.62 + 8)}" fill="${lit ? '#FFE2C2' : C.y}" fill-opacity=".6" stroke="${lit ? C.oe : C.ye}" stroke-width="4" pointer-events="none"/>`;
        g += `<g data-it="${it.i}" data-id="st${it.i}" aria-label="${esc(nm(it.k))}">${sideArt(it.k, x, y, h, opt)}<rect x="${f2(x - sideW(it.k, h) / 2)}" y="${f2(y - h)}" width="${f2(sideW(it.k, h))}" height="${f2(h)}" fill="transparent"/></g>`;
        if (o.labels !== false) labs.push([it, x, y]);
      };
      const k0 = kindOf(L[0].k);
      if (L.length > 1 && L.every(it => /^(cube|block)$/.test(kindOf(it.k)))) {
        let y = by; L.forEach(it => { const h = Math.min(hOf(it), cw * 0.5); put(it, cx, y, h); y -= h * 0.86; });
      } else if (L.length > 1 && A.SURF[k0] > 0) {
        const h0 = hOf(L[0]); put(L[0], cx, by, h0);
        const rest = L.slice(1), w0 = sideW(L[0].k, h0);
        rest.forEach((it, j) => { let h = hOf(it); if (sideW(it.k, h) > w0 / rest.length * 0.8) h *= w0 / rest.length * 0.8 / sideW(it.k, h); put(it, cx + (j - (rest.length - 1) / 2) * w0 * 0.42, by - A.SURF[k0] * h0, h); });
      } else if (L.length > 1 && CONTAIN[k0]) {
        const h0 = hOf(L[0]);
        L.slice(1).forEach(it => { put(it, cx, by - h0 * 0.12, Math.min(hOf(it), h0 * 1.1)); });
        g += `<g pointer-events="none">${sideArt(L[0].k, cx, by, h0, k0 === 'box' ? { open: true, part: 'front' } : {})}</g>`;
        spots[L[0].i] = { x: cx, y: by, h: h0, w: sideW(L[0].k, h0) }; if (o.labels !== false) labs.push([L[0], cx, by]);
      } else {
        const n = L.length; L.forEach((it, j) => { const h = hOf(it) * (n > 1 ? 0.75 : 1); put(it, cx + (j - (n - 1) / 2) * sideW(it.k, h) * 0.9, by, h); });
      }
    });
    Object.keys(o.rings || {}).forEach(i => { const sp = spots[i]; if (sp) g += ring('sring' + i, sp.x, sp.y - sp.h * 0.5, sp.w * 0.6 + 14, sp.h * 0.6 + 14, o.rings[i]); });
    // names under the things (beside them when a thing in front would hide the name)
    const lfs = clamp(Math.round(z0 * 0.15), 17, 23);
    g += placeLabels(labs.map(([it, x, y]) => { const r = o.rings && o.rings[it.i]; if (z0 < 60 && r !== 'b') return null; const hid = items.some(oo => oo !== it && col(oo) === col(it) && dep(oo) < dep(it)); const sp = spots[it.i]; return { x: hid ? sp.x + sp.w * 0.5 + 6 : x, y: hid ? sp.y - sp.h * 0.55 : y + lfs * 0.75, t: cap2(it.k), sz: lfs, a: hid ? 'start' : 'middle', c: r === 'b' ? C.bl : C.ink, must: !!r }; }));
    if (o.eyeRow) g += `<g data-eye="1" role="button" aria-label="Look from the other side"><circle cx="${P.x + 42}" cy="${f2(P.y + P.h - 26)}" r="24" fill="${o.eyeLit ? '#FFE2C2' : '#fff'}" stroke="${o.eyeLit ? C.oe : '#C9C2B4'}" stroke-width="3"/>${drawEye(P.x + 42, P.y + P.h - 26, 0.52)}</g>` + TX(P.x + 74, P.y + P.h - 25, `From the ${from}`, { sz: 20, a: 'start' });
    return { g, spots };
  }

  // a big, mostly empty plan drawn smaller: runs of empty columns (rows) shrink to one, empty edges go. Order and
  // gaps stay (things that were apart stay apart), so the map and the model still match. Only for a map beside a model.
  function squeeze(sd) {
    if (sd.C * sd.R <= 16 || (sd.route && sd.route.length)) return sd;
    const axis = (n, key) => { const on = new Set(sd.items.map(it => it[key])), m = {}; let k = 0, gap = false, seen = false;
      for (let i = 0; i < n; i++) { if (on.has(i)) { if (gap && seen) k++; m[i] = k++; seen = true; gap = false; } else gap = true; }
      return { m, n: k }; };
    const X = axis(sd.C, 'x'), Y = axis(sd.R, 'y');
    return Object.assign({}, sd, { C: Math.max(2, X.n), R: Math.max(1, Y.n), items: sd.items.map(it => Object.assign({}, it, { x: X.m[it.x], y: Y.m[it.y] })) });
  }

  // the model (a side view) in a board no taller than it needs: sky, then the ground
  function sideBoard(sd, P, o) {
    const h = Math.min(P.h, P.w * 0.8), Q = { x: P.x, y: P.y + (P.h - h) / 2, w: P.w, h };
    return `<path d="${RR(Q.x, Q.y, Q.w, Q.h, 14)}" fill="#E6F2FA"/>` + sideG(sd, Q, o).g;
  }

  // titles over two boards: smaller in a short box
  const TT = bx => bx.h < 260 ? 28 : 40, TF = bx => bx.h < 260 ? 19 : 23;
  /* ================================================================ D: from the side and from above */
  function viewsScene(V, bx) {
    let g = '';
    if (V.mode === 'one') {
      const sh = bx.h < 260, t0 = sh ? 28 : 44, lw = bx.w * 0.44, L = { x: bx.x + 10, y: bx.y + t0, w: lw, h: bx.h - t0 - (sh ? 30 : 52) }, Rb = { x: bx.x + bx.w - lw - 10, y: L.y, w: lw, h: L.h };
      g += TX(L.x + lw / 2, bx.y + t0 / 2 + 2, 'From the side', { sz: TF(bx), c: '#3B322A' }) + TX(Rb.x + lw / 2, bx.y + t0 / 2 + 2, 'From above', { sz: TF(bx), c: '#3B322A' });
      // side: the thing and what is with it
      // both pictures the same size, side by side in the middle of the box; the captions just under them
      const main = V.x, hy = Math.min(L.h * 0.8, lw * 0.9 / sideW(main, 1)), gy = Math.min(L.y + L.h - 8, L.y + L.h / 2 + hy * 0.55), capY = Math.min(bx.y + bx.h - (sh ? 16 : 26), gy + (sh ? 24 : 40));
      g += `<path d="M${f2(L.x)} ${f2(gy - 22)}H${f2(L.x + lw)}V${f2(gy + 6)}H${f2(L.x)}Z" fill="${C.floor}"/>`;
      g += `<g data-id="sv">${sideArt(main, L.x + lw / 2, gy, hy)}`;
      const surf = (A.SURF[kindOf(main)] || 0) * hy, ww = sideW(main, hy);
      (V.with || []).forEach((it, j, arr) => { g += sideArt(it.k, L.x + lw / 2 + (j - (arr.length - 1) / 2) * ww * 0.42, gy - surf, Math.min(nomH(it.k) / nomH(main) * hy, hy * 0.4)); });
      g += '</g>';
      g += TX(L.x + lw / 2, capY, 'we see the legs', { sz: 22 });
      if (V.top) {
        const sz = Math.min(Rb.w * 0.95, Rb.h * 1.3, hy * 1.9), cx = Rb.x + lw / 2, cy = gy - hy * 0.5;
        g += `<g data-id="tv">${topArt(main, cx, cy, sz)}`;
        (V.with || []).forEach((it, j, arr) => { g += topArt(it.k, cx + (j - (arr.length - 1) / 2) * sz * 0.4, cy, sz * 0.26); });
        g += '</g>' + `<g data-id="barrow">${drawBlockArrow(L.x + lw + 8, gy - hy * 0.5 - 10, Rb.x - L.x - lw - 16)}</g>` + TX(Rb.x + lw / 2, capY, 'like a bird looking down', { sz: Math.min(22, 22 * lw / tw('like a bird looking down', 22)), c: C.bl, id: 'cap2' });
      }
      return g;
    }
    if (V.mode === 'match' && bx.h < 400) {
      // a short box: each pair in a row, the side picture, an arrow, the shape from above
      const n = V.pairs.length, cw = (bx.w - 20) / n, mid = bx.y + bx.h / 2 - 8;
      g += TX(bx.x + 14, bx.y + 18, 'side', { sz: 18, a: 'start', c: C.mut }) + TX(bx.x + bx.w - 14, bx.y + 18, 'from above', { sz: 18, a: 'end', c: C.mut });
      V.pairs.forEach((p, i) => {
        const x0 = bx.x + 10 + cw * i, h = Math.min(bx.h * 0.5, cw * 0.32 / sideW(p.it.k, 1)), sx = x0 + cw * 0.24, tx = x0 + cw * 0.74, sz = Math.min(bx.h * 0.42, cw * 0.3);
        g += `<g data-id="s${i}">${sideArt(p.it.k, sx, mid + h / 2, h)}</g>` + TX(sx, Math.min(bx.y + bx.h - 14, mid + h / 2 + 18), nm(p.it.k), { sz: 19, halo: 6 });
        g += `<g data-id="t${i}">${topArt(p.it.k, tx, mid, sz)}</g>`;
        if (V.done > i) g += `<g data-id="m${i}">${drawArrow(sx + sideW(p.it.k, h) / 2 + 6, mid - 4, tx - sz / 2 - 8, mid - 4, { bend: -18, head: 16 })}${TX(tx, Math.min(bx.y + bx.h - 14, mid + sz / 2 + 18), p.sh, { sz: 21, c: C.bl, halo: true })}</g>`;
      });
      return g;
    }
    if (V.mode === 'match') {
      const n = V.pairs.length, cw = bx.w / n, rowS = bx.y + 30, rowT = bx.y + bx.h * 0.58;
      g += TX(bx.x + 16, rowS - 4, 'From the side', { sz: 20, a: 'start', c: C.mut }) + TX(bx.x + 16, rowT - 6, 'From above', { sz: 20, a: 'start', c: C.mut });
      V.pairs.forEach((p, i) => {
        const cx = bx.x + cw * (i + 0.5), h = Math.min(bx.h * 0.3, cw * 0.5 / (sideW(p.it.k, 1)));
        g += `<g data-id="s${i}">${sideArt(p.it.k, cx, rowS + bx.h * 0.36, h)}</g>` + TX(cx, rowS + bx.h * 0.36 + 18, nm(p.it.k), { sz: 20, halo: 6 });
        const sz = Math.min(bx.h * 0.26, cw * 0.5), ty = rowT + sz * 0.62;
        g += `<g data-id="t${i}">${topArt(p.it.k, cx, ty, sz)}</g>`;
        if (V.done > i) g += `<g data-id="m${i}">${drawArrow(cx + h * 0.9, rowS + bx.h * 0.36 - h * 0.3, cx + sz * 0.62, ty - sz * 0.4, { bend: -30 })}${TX(cx, Math.min(ty + sz * 0.5 + 24, bx.y + bx.h - 16), p.sh, { sz: 24, c: C.bl, halo: true })}</g>`;
      });
      return g;
    }
    // mode both: the map (from above) and the model (from the side)
    const half = (bx.w - 24) / 2, Lb = { x: bx.x + 8, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 }, Rb = { x: bx.x + 16 + half, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 };
    const tz = Math.min(TF(bx), TF(bx) * (half - 10) / tw('The model (from the side)', TF(bx)));
    g += TX(Lb.x + half / 2, bx.y + TT(bx) / 2, 'The map (from above)', { sz: tz, c: '#3B322A' }) + TX(Rb.x + half / 2, bx.y + TT(bx) / 2, 'The model (from the side)', { sz: tz, c: '#3B322A' });
    const sq = squeeze(V.sd);
    g += mapG(sq, Lb, { rings: V.ringM ? { [V.x.i]: V.ringM } : {} }).g;
    g += sideBoard(sq, Rb, { rings: V.ringS ? { [V.x.i]: V.ringS } : {}, grass: true });
    return g;
  }

  /* ================================================================ E: plan and model */
  function cmpScene(V, bx) {
    const half = (bx.w - 30) / 2, cap = V.cap && bx.h >= 260 ? 40 : 0, L = { x: bx.x + 10, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 - cap }, Rb = { x: bx.x + 20 + half, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 - cap };
    let g = TX(L.x + half / 2, bx.y + TT(bx) / 2, V.both ? 'The map' : 'The plan', { sz: TF(bx), c: '#3B322A' }) + TX(Rb.x + half / 2, bx.y + TT(bx) / 2, 'The model', { sz: TF(bx), c: '#3B322A' });
    // empty columns and rows go from both boards alike, so the things are bigger and still match
    const n0 = V.sd.items.length, sq = squeeze(Object.assign({}, V.sd, { items: V.sd.items.concat((V.sdB || V.sd).items) })), sdA = Object.assign({}, sq, { items: sq.items.slice(0, n0) }), sdB = Object.assign({}, sq, { items: sq.items.slice(n0) });
    // both boards from above (the approved mockup E): where each thing is shows best on a plan
    g += `<g data-id="pa">${mapG(sdA, L, { rings: V.ringA || {} }).g}</g><g data-id="pb">${mapG(sdB, Rb, { rings: V.ringB || {} }).g}</g>`;
    if (cap) g += TX(bx.x + bx.w / 2, bx.y + bx.h - 20, V.cap, { sz: 21, c: C.bl, id: 'cap' });
    return g;
  }
  // put a thing on the model: the map, and the model with the thing gliding in
  function putScene(V, bx) {
    const half = (bx.w - 30) / 2, L = { x: bx.x + 10, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 }, Rb = { x: bx.x + 20 + half, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 };
    let g = TX(L.x + half / 2, bx.y + TT(bx) / 2, 'The map', { sz: TF(bx), c: '#3B322A' }) + TX(Rb.x + half / 2, bx.y + TT(bx) / 2, 'The model', { sz: TF(bx), c: '#3B322A' });
    const sq = squeeze(V.sd);
    g += mapG(sq, L, { rings: V.ringM ? { [V.x.i]: V.ringM } : {} }).g;
    g += sideBoard(sq, Rb, { hide: V.placed ? {} : { [V.x.i]: 1 }, rings: V.ringS ? { [V.x.i]: V.ringS } : {}, grass: true });
    return g;
  }
  // the tower: cubes one on another, the newest gliding down
  function towerScene(V, bx) {
    const its = V.items.slice(0, V.n), half = (bx.w - 30) / 2;
    const L = { x: bx.x + 10, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 }, Rb = { x: bx.x + 20 + half, y: bx.y + TT(bx), w: half, h: bx.h - TT(bx) - 10 };
    let g = TX(L.x + half / 2, bx.y + TT(bx) / 2, 'The tower', { sz: TF(bx), c: '#3B322A' }) + TX(Rb.x + half / 2, bx.y + TT(bx) / 2, 'My tower', { sz: TF(bx), c: '#3B322A' });
    const draw = (P, list, pre) => {
      const h = Math.min(P.h * 0.8 / V.items.length / 0.9, P.w * 0.32), gy = P.y + P.h - 10;
      let o = `<path d="M${f2(P.x)} ${f2(gy - 20)}H${f2(P.x + P.w)}V${f2(gy + 8)}H${f2(P.x)}Z" fill="${C.floor}"/>`;
      list.forEach((it, j) => { o += `<g data-id="${pre}${j}">${sideArt(it.k, P.x + P.w / 2, gy - j * h * 0.9, h * 0.95)}</g>`; });
      return o;
    };
    g += draw(L, V.items, 'a') + draw(Rb, its, 'b');
    return g;
  }

  /* ================================================================ the pictures */
  let DW = 760;
  const setDW = ctx => { const rm = ctx.room ? ctx.room() : { w: 0 }; DW = rm.w > 40 ? clamp(Math.round(rm.w * (rm.h > 40 && rm.h < 300 ? 1.12 : 1.3)), rm.h > 40 && rm.h < 300 ? 460 : 560, 900) : 760; };
  // a map's caption (it says again what the step says): left out when the map needs the room
  const capOn = (V, h) => !!V.cap && h >= 260 && !(V.sd && V.sd.R >= 4 && h < 380);
  function picture(V, H) {
    const bx = { x: 14, y: 6, w: DW - 28, h: H - 12 };
    let g = `<rect class="tv-mat" x="${bx.x}" y="${bx.y}" width="${bx.w}" height="${bx.h}" rx="14"/>`;
    if (V.look === 'rel') g += relScene(V, bx).g;
    else if (V.look === 'map') g += mapG(V.sd, { x: bx.x + 8, y: bx.y + 8, w: bx.w - 16, h: bx.h - 16 - (capOn(V, bx.h) ? 40 : 0) }, V.o).g + (capOn(V, bx.h) ? TX(bx.x + bx.w / 2, bx.y + bx.h - 24, V.cap, { sz: 22, c: V.capB ? C.bl : C.mut, id: 'cap' }) : '');
    else if (V.look === 'views') g += viewsScene(V, bx);
    else if (V.look === 'cmp') g += cmpScene(V, bx);
    else if (V.look === 'put') g += putScene(V, bx);
    else if (V.look === 'tower') g += towerScene(V, bx);
    return g;
  }
  const ariaOf = V => V.look === 'rel' ? `The ${nm(V.X)} and the ${nm(V.Y)}` : V.look === 'map' ? 'A map seen from above' : 'Side and top view';
  const renderDemo = (V, H) => `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="${esc(ariaOf(V))}">${picture(V, H)}</svg>`;
  const heightFor = (ctx, V) => {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, asp = rm.w > 40 && rm.h > 40 ? rm.h / rm.w : 0.5;
    // the picture keeps to its room's shape (a short Guide tab gets a short picture: the scenes squeeze to fit)
    return clamp(Math.round(DW * asp), 130, 900);
  };

  /* ---------------- animation: new parts fade in; the walker walks; a thing glides in */
  const looks = h => h.replace(/\s(?:x|y|cx|cy|x1|x2|y1|y2|d|transform|width|height|points|r|rx|ry|font-size|stroke-width)="[^"]*"/g, '').replace(/id="tvk\d+"|url\(#tvk\d+\)/g, '');
  const sigOf = html => { const d = document.createElement('div'); d.innerHTML = html; const o = {}; d.querySelectorAll('[data-id]').forEach(el => { o[el.dataset.id] = looks(el.outerHTML); }); return o; };
  function animate(ctx, sig, V, prev) {
    const svg = ctx.svg && ctx.svg(); if (!svg || RMQ() || !Element.prototype.animate) return null;
    const an = [], go = (el, kf, o) => { try { an.push(el.animate(kf, Object.assign({ duration: 450, easing: 'cubic-bezier(.3,.7,.25,1)', fill: 'backwards' }, o))); } catch (e) { /* */ } };
    let late = 0;
    // the walker walks the route square by square
    const wk = svg.querySelector('[data-id="walker"]');
    if (wk && V.look === 'map' && prev && prev.o && prev.o.walk != null && V.o.walk !== prev.o.walk) {
      const T = mapGeo(V.sd, { x: 22, y: 14, w: DW - 44, h: (ctx._dmH || 400) - 28 - (capOn(V, (ctx._dmH || 400) - 12) ? 40 : 0) }, V.o), cells = routeCells(V.sd.route);
      const a = prev.o.walk, b = V.o.walk, idx = []; for (let k = a; a < b ? k <= b : k >= b; k += a < b ? 1 : -1) idx.push(k);
      const pe = cells[b], fx = T.cx(pe[0]), fy = T.cy(pe[1]);
      const kf = idx.map((k, j) => ({ transform: `translate(${f2(T.cx(cells[k][0]) - fx)}px, ${f2(T.cy(cells[k][1]) - fy)}px)`, offset: idx.length > 1 ? j / (idx.length - 1) : 1 }));
      const dur = Math.min(4200, 380 * Math.max(1, idx.length - 1));
      if (kf.length > 1) { go(wk, kf, { duration: dur, easing: 'linear', fill: 'backwards' }); late = dur; }
      const tr = svg.querySelector('[data-id="trail"]');
      if (tr) { const L = tr.getTotalLength ? tr.getTotalLength() : 0; if (L) { tr.style.strokeDasharray = '0.1 19'; go(tr, [{ opacity: 0.25 }, { opacity: 1 }], { duration: dur }); } }
    }
    // a thing that moved (the ball into its place, a cube down onto the tower)
    if (V.glide) {
      const el = svg.querySelector(`[data-id="${V.glide.id}"]`);
      if (el) { go(el, [{ transform: `translate(${V.glide.dx || 0}px, ${V.glide.dy || -60}px)`, opacity: V.glide.fade ? 0 : 1 }, { transform: 'none', opacity: 1 }], { duration: 700, easing: 'cubic-bezier(.25,.8,.3,1.15)' }); late = Math.max(late, 600); }
    }
    svg.querySelectorAll('[data-id]').forEach(el => {
      const id = el.dataset.id; if (id === 'walker' || (V.glide && id === V.glide.id) || sig[id] === looks(el.outerHTML)) return;
      const was = sig[id] != null, pop = /^chip|^ring|^m\d|^arrow|^cap/.test(id);
      if (pop && /^chip/.test(id) && !el.classList.contains('tv-pop')) { if (!was) go(el, [{ opacity: 0 }, { opacity: 1 }]); return; }
      if (pop) go(el, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1.08)', offset: 0.6 }, { opacity: 1, transform: 'none' }], { delay: late, duration: 520 });
      else go(el, [{ opacity: was ? 0.35 : 0 }, { opacity: 1 }], { delay: /^tag|^hl/.test(id) ? 60 : late * 0.5, duration: 450 });
      if (/^arrow|^m\d|^barrow/.test(id)) el.querySelectorAll('path[fill="none"]').forEach(p => { try { const L = p.getTotalLength(); go(p, [{ strokeDasharray: `${L} ${L}`, strokeDashoffset: L }, { strokeDasharray: `${L} ${L}`, strokeDashoffset: 0 }], { delay: late, duration: 600 }); } catch (e) { /* */ } });
    });
    return { stop: () => an.forEach(x => { try { x.finish(); } catch (e) { /* */ } }) };
  }

  /* ================================================================ the plans */
  const Yy = x => `<span class="dm-y">${esc(x)}</span>`, Aa = x => `<span class="dm-a">${esc(x)}</span>`;
  const sdOf = s => ({ items: s.items, C: s.C, R: s.R, route: s.route });
  const EQ = TK.EQ;
  function planPos(R0, s) {
    const X = R0.x.k, Y = R0.y.k, w = R0.w, wd = R0.wd || w, B = R0.look === 'B';
    const base = { look: 'rel', X, Y, w, wd, chips: chipWords(w).map(c => c === w ? wd : c), grass: B || /^(tree|palms|log|fence|hay|house|school)$/.test(kindOf(Y)), eye: B, back: R0.back };
    const steps = [];
    steps.push({ say: `Find ${the(Y)}.`, D: Object.assign({}, base, { show: 'y', hl: 'y', tag: 'y' }) });
    steps.push({ say: B ? `Look from the ${R0.back ? 'back' : 'front'}. Find ${the(X)}.` : `Find ${the(X)}. Look where it is.`, D: Object.assign({}, base, { show: 'xy', hl: 'x', tag: 'x', glide: { id: 'x', dx: w === 'next to' ? 60 : -70, dy: w === 'on' || w === 'above' ? -70 : w === 'in' ? -80 : 0, fade: true } }) });
    const WHY = {
      under: [`The ${nm(X)} is below the ${nm(Y)}${/^(table|bench)$/.test(kindOf(Y)) ? ' top' : ''}.`, 'Under means below.'],
      on: [`The ${nm(X)} is on the top of the ${nm(Y)}.`, 'On means on top.'],
      'next to': [`The ${nm(X)} is at the side of the ${nm(Y)}.`, 'Next to means at the side.'],
      in: [`The ${nm(Y)} is all around the ${nm(X)}.`, 'In means inside.'],
      above: [`The ${nm(X)} is higher than the ${nm(Y)}.`, 'Above means higher.'],
      'in front of': [`We see all of the ${nm(X)}. Nothing is in the way.`, 'In front of: closer to us.'],
      behind: [`The ${nm(Y)} is in the way. We see only a part of the ${nm(X)}.`, 'Behind: farther away.'],
    }[w];
    const sent = `${cap(the(X))} ${be(X)} ${Aa(wd)} ${the(Y)}.`;
    steps.push({ say: sent + EQ.end(WHY[0], WHY[1]), D: Object.assign({}, base, { show: 'xy', arrow: true, sel: wd }) });
    return { kind: 'pos', look: R0.look, steps, eq: done => `<span class="eq-op">${esc(cap(the(X)))} ${be(X)}</span>${EQ.a(wd, done)}<span class="eq-op">${esc(the(Y))}.</span>`, R: R0 };
  }
  function planRoute(R0, s) {
    const RO = R0.RO, sd = sdOf(s), steps = [], st = RO.start, en = RO.end, ends = [st, en], who = R0.who;
    const o = (x) => Object.assign({ ends, who }, x);
    const M = (x, cap, capB) => ({ look: 'map', sd, o: o(x), cap, capB });
    const pathW = RO.cells.slice(1, -1).every(c => !s.items.some(it => it.x === c[0] && it.y === c[1])) && s.route.length === 2 ? 'road' : 'path';
    const kOf = it => { const p = RO.pass.find(x => x.it === it); return p ? p.k : it === en ? RO.cells.length - 1 : 0; };
    steps.push({ say: `Start at ${the(st)}.`, D: M({ walk: 0, rings: { [st.i]: 'y' } }, `Start at ${the(st)}.`) });
    if (R0.mode === 'first') {
      const a = R0.ans, k = kOf(a);
      steps.push({ say: `Walk along the ${pathW}. Look at each side.`, D: M({ walk: k, trail: k, rings: { [st.i]: 'y' } }, `Walk along the ${pathW}.`) });
      steps.push({ say: `The first place is ${theA(a)}.` + EQ.end(`${cap(the(a))} ${be(a)} the first place we pass after ${the(st)}.`, `Start at ${the(st)}, follow the ${pathW}.`), D: M({ walk: k, trail: k, rings: { [st.i]: 'y', [a.i]: 'b' } }, `First: ${the(a)}`, true) });
      return { kind: 'route', look: 'C', steps, eq: done => `<span class="eq-op">${esc(who || 'You')} pass${who ? 'es' : ''} the</span>${EQ.a(nm(a.k), done)}<span class="eq-op">first.</span>`, R: R0, tryAns: a };
    }
    if (R0.mode === 'after') {
      const y = R0.after, a = R0.ans, ky = kOf(y), ka = kOf(a);
      steps.length = 0;
      steps.push({ say: `Find ${the(y)} on the ${pathW}.`, D: M({ walk: ky, trail: ky, rings: { [y.i]: 'y' } }, `Find ${the(y)}.`) });
      steps.push({ say: `Walk on along the ${pathW}.`, D: M({ walk: ka, trail: ka, rings: { [y.i]: 'y' } }, 'Walk on.') });
      steps.push({ say: `After ${the(y)} comes ${theA(a)}.` + EQ.end(`${cap(place(a))} ${be(a)} the next place after ${the(y)}.`, 'Follow the path, one place at a time.'), D: M({ walk: ka, trail: ka, rings: { [y.i]: 'y', [a.i]: 'b' } }, `After ${the(y)}: ${the(a)}`, true) });
      return { kind: 'route', look: 'C', steps, eq: done => `<span class="eq-op">After ${esc(the(y))}:</span>${EQ.a(nm(a.k), done)}`, R: R0, tryAns: a };
    }
    // the way: walk to each place named (or straight to the end)
    const stops = (R0.list || []).filter(x => x !== en).slice(0, 3);
    stops.forEach((p, j) => { const k = kOf(p); steps.push({ say: `${j ? 'Then' : 'Walk along the ' + pathW + ' to'} ${the(p)}.`, D: M({ walk: k, trail: k, rings: { [st.i]: 'y', [p.i]: 'y' } }, `${j ? 'Then' : 'First'}: ${the(p)}`) }); });
    const kE = RO.cells.length - 1, passT = R0.list ? '' : RO.straight && RO.pass.length && RO.pass.length <= 3 ? ` We pass ${RO.pass.map(p => the(p.it)).join(', ').replace(/, ([^,]*)$/, ' and $1')}.` : '';
    if (!stops.length) steps.push({ say: `Follow the ${pathW}.${passT}`, D: M({ walk: kE, trail: kE, rings: { [st.i]: 'y' } }, `Follow the ${pathW}.`) });
    steps.push({ say: `Stop at ${theA(en)}. That is the way.` + EQ.end(`The ${pathW} goes from ${the(st)} to ${place(en)}.`, 'Start, follow the path, stop.'), D: M({ walk: kE, trail: kE, arrowEnd: true, rings: { [st.i]: 'y', [en.i]: 'b' } }, `From ${the(st)} to ${the(en)}`, true) });
    return { kind: 'route', look: 'C', steps, eq: done => `${EQ.g(nm(st.k))}<span class="eq-op">→</span>${EQ.a(nm(en.k), done)}`, R: R0 };
  }
  function planMap(R0, s) {
    const sd = sdOf(s), X = R0.x, steps = [];
    const M = (o, cap, capB) => ({ look: 'map', sd, o, cap, capB });
    steps.push({ say: 'This is a map. We see it from above, like a bird.', D: M({}, 'A map: from above') });
    if (R0.mode === 'find') {
      steps.push({ say: `Find ${theA(X)} on the map.` + EQ.end(`${cap(the(X))} ${be(X)} here on the map.`, 'A map shows places from above.'), D: M({ rings: Object.fromEntries(s.items.filter(it => lc(it.k) === lc(X.k)).map(it => [it.i, 'b'])) }, cap(the(X)), true) });
      return { kind: 'map', look: 'C', steps, eq: done => `<span class="eq-op">Find</span>${EQ.a(nm(X.k), done)}`, R: R0, tryAns: X };
    }
    const Y = R0.y, word = R0.mode === 'next' ? 'next to' : R0.mode;
    steps.push({ say: `Find ${the(Y)}.`, D: M({ rings: { [Y.i]: 'y' } }, `Find ${the(Y)}.`) });
    const look = R0.mode === 'next' ? 'Look at its side' : R0.mode === 'below' ? 'Look down the map' : 'Look up the map';
    steps.push({ say: `${look}. ${cap(theA(X))} ${be(X)} ${word} ${the(Y)}.` + EQ.end(R0.mode === 'next' ? `${cap(the(X))} ${be(X)} at the side of ${the(Y)}, in the same row.` : `${cap(the(X))} ${be(X)} ${word} ${the(Y)} on the map.`, R0.mode === 'next' ? 'Next to means at the side.' : `${cap(word)}: ${word === 'below' ? 'lower' : 'higher'} on the map.`), D: M({ rings: { [Y.i]: 'y', [X.i]: 'b' } }, `${cap(the(X))} ${be(X)} ${word} ${the(Y)}.`, true) });
    return { kind: 'map', look: 'C', steps, eq: done => `<span class="eq-op">${esc(cap(word))} ${esc(the(Y))}:</span>${EQ.a(nm(X.k), done)}`, R: R0, tryAns: X };
  }
  function planViews(R0, s) {
    const steps = [];
    if (R0.mode === 'one') {
      const X = R0.x.k, b = { look: 'views', mode: 'one', x: X, with: R0.with };
      steps.push({ say: `From the side, we see the ${nm(X)}${/^(table|bench)$/.test(kindOf(X)) ? ' and its legs' : ''}.`, D: Object.assign({}, b, { top: false }) });
      const wl = R0.with.length ? ` and the ${R0.with.length > 1 ? nm(R0.with[0].k) + 's' : nm(R0.with[0].k)}` : '';
      steps.push({ say: `From above, we see the top${wl}. We ${Aa('cannot see the legs')}.` + EQ.end('A bird looks down. It sees only the top.', 'From above, we see the top.'), D: Object.assign({}, b, { top: true }) });
      return { kind: 'views', look: 'D', steps, eq: () => `<span class="eq-op">The ${esc(nm(X))} from above</span>`, R: R0 };
    }
    if (R0.mode === 'match') {
      const P = R0.pairs, b = { look: 'views', mode: 'match', pairs: P };
      steps.push({ say: `From the side: ${P.map(p => the(p.it.k)).join(' and ')}. From above: the shapes.`, D: Object.assign({}, b, { done: 0 }) });
      P.forEach((p, i) => { const last = i === P.length - 1; steps.push({ say: `From above, ${the(p.it.k)} is a ${last ? Aa(p.sh) : esc(p.sh)}.` + (last ? EQ.end('From above, we see the top of each thing.', 'From above, we see the top.') : ''), D: Object.assign({}, b, { done: i + 1 }) }); });
      return { kind: 'views', look: 'D', steps, eq: done => P.map((p, i) => `<span class="eq-op">${esc(nm(p.it.k))} →</span>${EQ.a(p.sh, done)}${i < P.length - 1 ? '<span class="eq-op">,</span>' : ''}`).join(''), R: R0 };
    }
    const X = R0.x, b = { look: 'views', mode: 'both', sd: sdOf(s), x: X };
    steps.push({ say: `Find ${the(X.k)} on the map. The map is from above.`, D: Object.assign({}, b, { ringM: 'b' }) });
    steps.push({ say: `Find ${theA(X)} on the model. The model is from the side.` + EQ.end('The map and the model show the same place.', 'Map from above, model from the side.'), D: Object.assign({}, b, { ringM: 'b', ringS: 'b' }) });
    return { kind: 'views', look: 'D', steps, eq: done => `<span class="eq-op">Find</span>${EQ.a(nm(X.k), done)}`, R: R0 };
  }
  function planCopy(R0, s) {
    const steps = [], sd = sdOf(s);
    if (R0.mode === 'tower') {
      const items = s.items.slice(), b = { look: 'tower', items };
      items.forEach((it, j) => {
        const c = lc(it.k).split(' ')[0], last = j === items.length - 1;
        const say = j === 0 ? `Put the ${esc(lc(it.k))} at the bottom.` : last ? `Put the ${Aa(lc(it.k))} on top.` : `Put the ${esc(lc(it.k))} on the ${esc(lc(items[j - 1].k))}.`;
        void c;
        steps.push({ say: say + (last ? EQ.end('Look at the tower from the bottom to the top.', 'Bottom first, then up.') : ''), D: Object.assign({}, b, { n: j + 1, glide: { id: 'b' + j, dy: -90, fade: true } }) });
      });
      if (steps.length > 5) return null;
      const cols = items.map(it => lc(it.k).split(' ')[0]);
      return { kind: 'copy', look: 'E', steps, eq: done => cols.map((c, j) => j < cols.length - 1 ? `<span class="eq-op">${esc(c)} →</span>` : EQ.a(c, done)).join(''), R: R0 };
    }
    const both = R0.both;
    if (R0.mode === 'put') {
      const X = R0.x, b = { look: 'put', sd, x: X };
      steps.push({ say: `Find ${the(X.k)} on the map.`, D: Object.assign({}, b, { ringM: 'y' }) });
      steps.push({ say: `Put ${theA(X)} in the same place on the model.` + EQ.end('The model must match the map.', 'Same place on the map and the model.'), D: Object.assign({}, b, { ringM: 'y', ringS: 'b', placed: true, glide: { id: 'st' + X.i, dy: -80, fade: true } }) });
      return { kind: 'copy', look: 'E', steps, eq: done => `<span class="eq-op">Put</span>${EQ.a(nm(X.k), done)}<span class="eq-op">on the model.</span>`, R: R0 };
    }
    const b = { look: 'cmp', sd, both, top: both };
    if (R0.mode === 'same') {
      steps.push({ say: 'Look at the plan.', D: Object.assign({}, b) });
      steps.push({ say: 'Check each thing, one by one.', D: Object.assign({}, b, { ringA: Object.fromEntries(s.items.slice(0, 1).map(it => [it.i, 'y'])), ringB: Object.fromEntries(s.items.slice(0, 1).map(it => [it.i, 'y'])) }) });
      steps.push({ say: `Every thing is in the same place. They are ${Aa('the same')}.` + EQ.end('Each thing is in the same place in both.', 'Check each thing, one by one.'), D: Object.assign({}, b, { cap: 'Every thing is in the same place.' }) });
      return { kind: 'copy', look: 'E', steps, eq: done => `<span class="eq-op">The same?</span>${EQ.a('Yes', done)}`, R: R0 };
    }
    const mv = R0.mv, it = s.items.find(x => x.i === mv.i), sdB = Object.assign({}, sd, { items: s.items.map(x => x.i === mv.i ? Object.assign({}, x, { x: mv.x, y: mv.y }) : x) });
    const old = s.items.filter(o2 => o2 !== it && Math.abs(o2.x - it.x) + Math.abs(o2.y - it.y) <= 1).sort((p, q) => (Math.abs(p.x - it.x) + Math.abs(p.y - it.y)) - (Math.abs(q.x - it.x) + Math.abs(q.y - it.y)))[0];
    const capT = old && lc(old.k) !== lc(mv.by.k) ? `The ${nm(it.k)} should be by ${the(old.k)}, not by ${the(mv.by.k)}.` : `The ${nm(it.k)} is in a different place.`;
    const bb = Object.assign({}, b, { sdB });
    steps.push({ say: 'Look at the plan. Then look at the model.', D: bb });
    steps.push({ say: 'Check each thing, one by one.', D: Object.assign({}, bb, { ringA: { [it.i]: 'y' } }) });
    steps.push({ say: `The ${nm(it.k)} is in a different place. They are ${Aa('not the same')}.` + EQ.end(capT, 'Check each thing, one by one.'), D: Object.assign({}, bb, { ringA: { [it.i]: 'y' }, ringB: { [it.i]: 'd' }, cap: capT }) });
    return { kind: 'copy', look: 'E', steps, eq: done => `<span class="eq-op">The same?</span>${EQ.a('No', done)}`, R: R0 };
  }
  function planOf(s, P) {
    const R0 = readProb(s, P); if (!R0) return null;
    const p = R0.kind === 'pos' ? planPos(R0, s) : R0.kind === 'route' ? planRoute(R0, s) : R0.kind === 'map' ? planMap(R0, s) : R0.kind === 'views' ? planViews(R0, s) : planCopy(R0, s);
    return p;
  }
  const frameSteps = list => list.map((x, i) => {
    const j = JSON.stringify(x.D), prev = i ? list[i - 1].D : null;
    return { say: x.say.replace(/\.\./g, '.'), run: S => { S.dm = JSON.parse(j); }, anim: prev ? ctx => { const H = ctx._dmH || 400, sig = sigOf(renderDemo(prev, H)); ctx._tvRe = { until: performance.now() + 1500, key: j, sig, prev }; return animate(ctx, sig, JSON.parse(j), prev); } : null };
  });
  function demo(ctx, P) {
    if (!ctx.start) return null;
    const S0 = JSON.parse(ctx.start);
    try { ctx._P = P; } catch (e) { /* */ }
    let p = null; try { p = planOf(S0, P); } catch (e) { p = null; }
    try { ctx._tv = p; } catch (e) { /* */ }
    if (!p || p.steps.length < 2 || p.steps.length > 6 || p.steps.some(x => /NaN|undefined/.test(x.say))) { try { ctx._tv = null; } catch (e) { /* */ } return null; }
    return {
      kind: p.kind, look: p.look, steps: frameSteps(p.steps), guide: p.kind !== 'pos' && p.tryAns == null,      // no hands-on task of its own: the steps make the Try it
      eq: done => {
        const s = ctx.s || S0, on = done || (ctx.mode === 'try' && (!!s.all || !!(s.tr && s.tr.done)));
        const h = p.eq(on), len = h.replace(/<[^>]+>/g, '').length, k = len > 24 ? Math.max(0.6, 24 / len) : 1, kn = len > 16 ? Math.max(0.55, 16 / len) : 1;
        return `<span class="tv-eq" style="--k:${k.toFixed(2)};--kn:${kn.toFixed(2)}">${h}</span>`;
      },
    };
  }

  /* ================================================================ Try it */
  // the step card at the bottom of the picture: a hand (or a tick), the step's words and a hint
  function cardSVG(card, done) {
    if (!card || !(card[0] || card[1])) return { h: 0, gfn: () => '' };
    const x = 26, w = DW - 52, f1 = 26, f2s = 24, tx = x + 84;
    const wrap = (t, fs, max) => { const ws = String(t).split(' '), out = []; let cur = ''; ws.forEach(wd => { if (tw((cur + ' ' + wd).trim(), fs) > max && cur) { out.push(cur); cur = wd; } else cur = (cur + ' ' + wd).trim(); }); if (cur) out.push(cur); return out; };
    const L1 = card[0] ? wrap(card[0], f1, x + w - tx - 16) : [], L2 = card[1] ? wrap(card[1], f2s, x + w - tx - 16) : [], h = 24 + L1.length * f1 * 1.28 + L2.length * f2s * 1.3;
    return { h: h + 18, gfn: H => {
      const y = H - h - 12;
      let g = `<rect x="${x}" y="${f2(y)}" width="${w}" height="${f2(h)}" rx="14" fill="#EEF4FF" pointer-events="none"/><rect x="${x}" y="${f2(y)}" width="8" height="${f2(h)}" rx="4" fill="${C.bl}" pointer-events="none"/>`;
      const cr = 24, cx = x + 46;
      g += `<circle cx="${cx}" cy="${f2(y + h / 2)}" r="${cr}" fill="${done ? C.bl : '#1F4E8C'}" pointer-events="none"/>`;
      g += done ? TX(cx, y + h / 2 + 2, '✓', { sz: 28, c: '#fff' }) : `<g pointer-events="none">${drawHand(cx - 3, y + h / 2 - 16, 0.27, 0, { skin: '#fff', skinD: '#D5E2F4', line: '#1F4E8C', cuff: '#FFD34D' })}</g>`;
      let yy = y + 12;
      L1.forEach(t => { g += TX(tx, yy + f1 * 0.64, t, { sz: f1, c: done ? C.bl : C.ink, a: 'start' }); yy += f1 * 1.28; });
      L2.forEach(t => { g += TX(tx, yy + f2s * 0.65, t, { sz: f2s, c: done ? C.bk : C.bl, a: 'start', w: done ? 800 : 700 }); yy += f2s * 1.3; });
      return g;
    } };
  }
  // what Try it shows: { V, card, kind: 'pos' | 'tap' | 'free' }
  function tryView(ctx) {
    const s = ctx.s, p = ctx._tv, fin = !!s.all || s.tr.done;
    if (p && p.kind === 'pos') {
      const R0 = p.R, X = R0.x.k, Y = R0.y.k, w = R0.w, wd = R0.wd || w, st = fin ? 3 : s.tr.st;
      const V = { look: 'rel', X, Y, w, wd, show: 'xy', grass: R0.look === 'B' || /^(tree|palms|log|fence|hay|house|school)$/.test(kindOf(Y)), eye: R0.look === 'B', back: R0.back };
      if (st === 1) Object.assign(V, { zones: zoneWords(X, Y, w), start: true, placed: false, hot: s.tr.hot || null, noHand: !!s.tr.moved });
      else Object.assign(V, { placed: true, chips: chipWords(w).map(c => c === w ? wd : c), chipHit: st === 2, sel: st >= 3 ? wd : null, arrow: st >= 3 });
      const sent = `${cap(the(X))} ${be(X)} ${wd} ${the(Y)}.`;
      const card = st === 1 ? [`Step 1 of 2: drag ${the(X)} to the place.`, `Put ${the(X)} ${wd} ${the(Y)}.`] : st === 2 ? ['Step 2 of 2: tap the word.', `${cap(the(X))} is ___ ${the(Y)}.`] : ['Yes!', sent];
      return { V, card, kind: 'pos', step: st };
    }
    if (p && p.tryAns != null && (p.kind === 'map' || p.kind === 'route')) {
      const R0 = p.R, sd = sdOf(s), a = p.tryAns;
      const o = { ends: R0.RO ? [R0.RO.start, R0.RO.end] : [], who: R0.who, rings: fin ? { [a.i]: 'b' } : {} };
      if (R0.kind === 'route') { o.walk = R0.mode === 'after' ? R0.RO.cells.findIndex(c => R0.after.x === c[0] && R0.after.y === c[1]) : 0; if (o.walk < 0) o.walk = 0; o.rings[(R0.mode === 'after' ? R0.after : R0.RO.start).i] = 'y'; }
      else if (R0.y) o.rings[R0.y.i] = 'y';
      if (s.tr.tapped != null && !fin) o.lit = [s.tr.tapped];
      const ask = R0.kind === 'route' ? (R0.mode === 'first' ? 'Tap the place you pass first.' : `Tap the place after ${the(R0.after)}.`) : R0.mode === 'find' ? `Tap ${the(a)} on the map.` : `Tap the place ${R0.mode === 'next' ? 'next to' : R0.mode} ${the(R0.y)}.`;
      return { V: { look: 'map', sd, o }, card: fin ? ['Yes!', `It is ${the(a)}.`] : [ask, R0.kind === 'route' ? 'Follow the path with your finger.' : 'Look at the map from above.'], kind: 'tap' };
    }
    return { kind: 'free' };
  }
  function drawTry(ctx) {
    const s = ctx.s, Y = tryView(ctx); ctx._tryY = Y;
    if (Y.kind === 'free') return drawFree(ctx);
    const fin = !!s.all || s.tr.done, cd = cardSVG(Y.card, fin), H = Math.max(heightFor(ctx, Y.V), cd.h + 200);
    const bx = { x: 14, y: 6, w: DW - 28, h: H - 12 - cd.h };
    let body = `<rect class="tv-mat" x="${bx.x}" y="${bx.y}" width="${bx.w}" height="${H - 12}" rx="14"/>`;
    if (Y.kind === 'pos') { const r = relScene(Y.V, bx); body += r.g; ctx._zones = r.zones; ctx._rel = r; }
    else body += mapG(Y.V.sd, { x: bx.x + 8, y: bx.y + 8, w: bx.w - 16, h: bx.h - 16 }, Y.V.o).g;
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${H}" xmlns="${NS}" role="img" aria-label="${esc(ariaOf(Y.V))}">${body}${cd.gfn(H)}</svg>`;
    ctx.minFs = 22; size(ctx, DW, H);
  }
  // a drop (or a tap on a zone) in Try it step 1
  function dropAt(ctx, z, from) {
    const s = ctx.s, p = ctx._tv; if (!p || p.kind !== 'pos' || s.tr.st !== 1) return false;
    const w = p.R.w;
    if (z === w) {
      ctx.act(() => { s.tr.st = 2; s.tr.hot = null; s.tr.moved = true; });
      const sv = ctx.svg && ctx.svg(), el = sv && sv.querySelector('[data-id="x"]');
      if (el && from && !RMQ() && el.animate) { try { const r = ctx._rel, sp = r && r.spot.x; if (sp) el.animate([{ transform: `translate(${f2(from[0] - sp.x)}px, ${f2(from[1] - (sp.y - sp.h / 2))}px)` }, { transform: 'none' }], { duration: 450, easing: 'cubic-bezier(.25,.8,.3,1.1)' }); } catch (e) { /* */ } }
      return true;
    }
    ctx.toast(z ? `Look again: that is ${z} ${the(p.R.y.k)}. Find ${p.R.wd || w} ${the(p.R.y.k)}.` : `Drag ${the(p.R.x.k)} into a dashed box.`);
    s.tr.hot = null; s.tr.moved = true; ctx.draw();
    return false;
  }
  function pickWord(ctx, wd) {
    const s = ctx.s, p = ctx._tv; if (!p || p.kind !== 'pos' || s.tr.st !== 2) return;
    if (wd === (p.R.wd || p.R.w)) { ctx.act(() => { s.tr.st = 3; s.tr.done = true; }); ctx.toast(`Yes: ${the(p.R.x.k)} ${be(p.R.x.k)} ${wd} ${the(p.R.y.k)}.`); return; }
    ctx.toast(`Look again: is ${the(p.R.x.k)} ${wd} ${the(p.R.y.k)}?`);
  }

  /* ---------------- the free tool: the side view and the map (and the tray of tiles to copy) */
  const isPlaced = (s, i) => !s.copy || !!s.placed[i] || s.all;
  function freeLayout(s) {
    const tray = s.copy ? 128 : 0;
    if (!s.top) return { W: DW, H: 430, side: { x: 14, y: 6, w: DW - 28, h: 418 } };
    const sh = 300, q = Math.floor(Math.min(110, (DW - 60) / s.C, (900 - sh - tray - 80) / s.R)), th = q * s.R + 84;
    return { W: DW, H: sh + th + tray + 18, side: { x: 14, y: 6, w: DW - 28, h: sh }, topP: { x: 14, y: sh + 12, w: DW - 28, h: th }, tray: tray && { x: 14, y: sh + th + 14, w: DW - 28, h: tray } };
  }
  function drawFree(ctx) {
    const s = ctx.s, L = freeLayout(s); ctx._free = L;
    let g = '';
    const lit = s.lit, ylit = s.ylit;
    if (L.side) g += `<rect class="tv-mat" x="${L.side.x}" y="${L.side.y}" width="${L.side.w}" height="${L.side.h}" rx="14"/>` + sideG(sdOf(s), L.side, { from: s.from, lit, ylit, eyeRow: !s.top, eyeLit: s.eyeLit, grass: s.top, hide: s.copy && !s.top ? Object.fromEntries(s.items.filter(it => !isPlaced(s, it.i)).map(it => [it.i, 0])) : null }).g + TX(L.side.x + 18, L.side.y + 26, `${cap(s.from)} view`, { sz: 22, c: C.mut, a: 'start' });
    if (L.topP) {
      const hide = Object.fromEntries(s.items.filter(it => !isPlaced(s, it.i)).map(it => [it.i, 1]));
      g += `<rect class="tv-mat" x="${L.topP.x}" y="${L.topP.y}" width="${L.topP.w}" height="${L.topP.h}" rx="14"/>` + TX(L.topP.x + 18, L.topP.y + 26, 'Top view', { sz: 22, c: C.mut, a: 'start' });
      g += mapG(sdOf(s), { x: L.topP.x + 10, y: L.topP.y + 34, w: L.topP.w - 20, h: L.topP.h - 40 }, { lit: lit.concat(s.pick >= 0 ? [s.pick] : []), ylit, hide, cell: s.copy, hotCells: s.copy && s.pick >= 0, eye: s.from, eyeLit: s.eyeLit, ends: [] }).g;
    }
    if (L.tray) g += traySVG(s, L.tray);
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${L.W} ${L.H}" xmlns="${NS}" role="img" aria-label="Side view${s.top ? ' and top view' : ''}">${g}</svg>`;
    ctx.minFs = 18; size(ctx, L.W, L.H);
  }
  function traySVG(s, P) {
    const left = s.items.filter(it => !isPlaced(s, it.i));
    let g = `<rect x="${P.x}" y="${P.y}" width="${P.w}" height="${P.h}" rx="14" fill="#FFFDF6" stroke="${C.line}" stroke-width="2"/>`;
    if (!left.length) return g + TX(P.x + P.w / 2, P.y + P.h / 2, 'Every thing is on the map.', { sz: 24, c: C.mut });
    const tw0 = Math.min(118, (P.w - 40) / left.length - 10), tot = left.length * (tw0 + 10) - 10; let x = P.x + (P.w - tot) / 2;
    left.forEach(it => {
      const on = s.pick === it.i;
      g += `<g data-tray="${it.i}" role="button" aria-label="${esc(nm(it.k))}"><rect x="${f2(x)}" y="${P.y + 10}" width="${f2(tw0)}" height="${P.h - 20}" rx="12" fill="${on ? '#FFE2C2' : '#fff'}" stroke="${on ? C.oe : '#C9C2B4'}" stroke-width="${on ? 4 : 2.5}"/>${topArt(it.k, x + tw0 / 2, P.y + 10 + (P.h - 20) * 0.42, Math.min(tw0 * 0.8, (P.h - 20) * 0.62))}${TX(x + tw0 / 2, P.y + P.h - 22, cap2(it.k), { sz: clamp(tw0 / Math.max(3, it.k.length) * 1.6, 13, 19) })}</g>`;
      x += tw0 + 10;
    });
    return g;
  }

  /* ================================================================ the tool */
  const def = {
    key: 'topview', title: 'Side and top view', icon: '👁️', place: 'tab', kit: 'Shapes', headH: 0, winId: 'p-topview', fluid: 'both', ctrlAt: 'under',
    demo,
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) { return parse(cfg); },
    fix(ctx) { const s = ctx.s; s.rev = s.rev || {}; s.placed = s.placed || {}; s.lit = s.lit || []; s.ylit = s.ylit || []; if (!s.tr || typeof s.tr !== 'object') s.tr = freshTr(); if (s.pick == null) s.pick = -1; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s, Y = ctx._tryY;
      return [{ t: 'btn', k: 'clear', label: Y && Y.kind !== 'free' ? 'Clear: start Try it again' : 'Start again', ic: 'rotate-ccw', clear: true, opt: !!(Y && Y.kind !== 'free'),
        run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink') s[k] = n[k]; }); s.all = false; s.tr = freshTr(); } }];
    },
    shows(ctx) {
      const s = ctx.s, out = [];
      s.items.forEach(it => { if ((s.top && isPlaced(s, it.i)) || s.copy || !s.top || s.lit.includes(it.i)) out.push(it.k); });
      const p = ctx._tv; if (p && p.kind === 'pos' && (s.tr.done || s.all)) out.push(p.R.wd || p.R.w);
      out.push(s.from);
      return [...new Set(out)];
    },
    steps: () => [],
    summary: ctx => { const s = ctx.s, p = ctx._tv, Y = ctx._tryY; return { from: s.from, view: s.view, copy: s.copy, placed: Object.keys(s.placed).length, items: s.items.length, lit: s.lit, kind: p ? p.kind : null, look: p ? p.look : null, word: p && p.R && p.R.w || null, st: s.tr.st, done: s.tr.done, demo: !!s.dm, tryKind: Y ? Y.kind : null }; },
    draw(ctx) {
      const s = ctx.s; setDW(ctx);
      if (s.dm && !(ctx.stp && ctx.stp.demo)) delete s.dm;
      if (s.dm) {
        const H = heightFor(ctx, s.dm); ctx._dmH = H;
        const svg = renderDemo(s.dm, H);
        if (ctx._dmSvg !== svg || !ctx.svg()) {
          const re = ctx._tvRe, live = re && performance.now() < re.until && re.key === JSON.stringify(s.dm) && ctx.hop;
          if (live) { try { ctx.hop.stop(); } catch (e) { /* */ } ctx.hop = null; }
          ctx.v.box.innerHTML = svg; ctx._dmSvg = svg;
          if (live && !ctx._anim && !RMQ()) ctx._anim = () => { ctx.hop = animate(ctx, re.sig, s.dm, re.prev); };
        }
        ctx.minFs = 22; size(ctx, DW, H); return;
      }
      ctx._dmSvg = null;
      drawTry(ctx);
    },
    parts: '[data-it], [data-tray], [data-eye], [data-cell], [data-zone], [data-chip]',
    partLabel: (ctx, el) => el.dataset.eye ? 'The eye: look from the other side' : el.dataset.cell ? 'A square' : el.dataset.tray ? 'A tile to put on the map' : el.dataset.zone ? 'A place: ' + el.dataset.zone : el.dataset.chip ? 'The word ' + el.dataset.chip : 'A thing',
    // put item i on square (x, y) (copy): it, or a thing with the same name that belongs there; false = a wrong square
    place(ctx, i, x, y) {
      const s = ctx.s, k = lc(s.items[i].k), j = s.items.find(it => !s.placed[it.i] && lc(it.k) === k && it.x === x && it.y === y);
      if (!j) { ctx.toast('Look at the side view again.'); s.pick = -1; ctx.draw(); return false; }
      ctx.act(() => { s.placed[j.i] = true; s.pick = -1; s.lit = []; });
      return true;
    },
    tap(ctx, el) {
      if (ctx.mode === 'show' || !el) return;
      const s = ctx.s, q = x => el.closest && el.closest(x), Y = ctx._tryY || { kind: 'free' };
      if (Y.kind === 'pos') {
        if (s.tr.done || s.all) return;
        const z = q('[data-zone]'), c = q('[data-chip]');
        if (z && s.tr.st === 1) return dropAt(ctx, z.dataset.zone, null);
        if (c && s.tr.st === 2) return pickWord(ctx, c.dataset.chip);
        return;
      }
      if (Y.kind === 'tap') {
        if (s.tr.done || s.all) return;
        const it = q('[data-it]'); if (!it) return;
        const i = +it.dataset.it, a = ctx._tv.tryAns;
        if (i === a.i || lc(s.items[i].k) === lc(a.k)) { ctx.act(() => { s.tr.done = true; s.tr.tapped = null; }); ctx.toast(`Yes: ${the(a.k)}.`); return; }
        ctx.toast(`Look again: that is ${the(s.items[i].k)}.`); ctx.act(() => { s.tr.tapped = i; });
        return;
      }
      const eye = q('[data-eye]'), tr = q('[data-tray]'), it = q('[data-it]'), cell = q('[data-cell]');
      if (eye) return ctx.act(() => { s.from = s.from === 'front' ? 'back' : 'front'; });
      if (tr) { const i = +tr.dataset.tray; return ctx.act(() => { s.pick = s.pick === i ? -1 : i; s.lit = s.pick >= 0 ? [i] : []; }); }
      if (it && !(s.copy && s.pick >= 0 && cell)) { const i = +it.dataset.it; return ctx.act(() => { s.lit = s.lit.includes(i) ? [] : [i]; s.pick = -1; }); }
      if (cell && s.copy && s.pick >= 0) { const [x, y] = cell.dataset.cell.split('_').map(Number); return def.place(ctx, s.pick, x, y); }
    },
    mount(ctx) {
      if (!W1 || !W1.gestures) return;
      const cellAt = p => { const s = ctx.s, L = ctx._free; if (!L || !L.topP) return null; const T = mapGeo(sdOf(s), { x: L.topP.x + 10, y: L.topP.y + 34, w: L.topP.w - 20, h: L.topP.h - 40 }, { eye: s.from }), x = Math.floor((p[0] - T.x0) / T.qx), y = s.R - 1 - Math.floor((p[1] - T.y0) / T.qy); return x >= 0 && y >= 0 && x < s.C && y < s.R ? [x, y] : null; };
      const zoneAt = p => (ctx._zones || []).find(z => p[0] >= z.r[0] - 10 && p[0] <= z.r[0] + z.r[2] + 10 && p[1] >= z.r[1] - 10 && p[1] <= z.r[1] + z.r[3] + 10);
      W1.gestures(ctx, {
        grab: el => {
          if (ctx.mode === 'show') return null;
          const d = el.closest && el.closest('[data-drag]'); if (d && ctx._tryY && ctx._tryY.kind === 'pos' && ctx.s.tr.st === 1) return { drag: true, el: d };
          const t = el.closest && el.closest('[data-tray]'); return t && ctx._tryY && ctx._tryY.kind === 'free' ? { i: +t.dataset.tray } : null;
        },
        lift: (ref, on) => { if (ref.drag && ref.el) { ref.el.style.opacity = on ? '0.9' : ''; if (!on) ref.el.style.transform = ''; } },
        over: (ref, p) => {
          if (ref.drag) {
            if (!ref.p0) ref.p0 = p;
            const sv = ctx.svg(), m = sv && sv.getScreenCTM && sv.getScreenCTM(), k = m ? m.a : 1; void k;
            ref.el.setAttribute('transform', `translate(${f2(p[0] - ref.p0[0])} ${f2(p[1] - ref.p0[1])})`); ref.last = p;
            const z = zoneAt(p); if ((z && z.z) !== (ctx.s.tr.hot || null)) { ctx.s.tr.hot = z ? z.z : null; ctx.v.box.querySelectorAll('[data-zone]').forEach(el => { const on = el.dataset.zone === ctx.s.tr.hot, r = el.querySelector('rect'); r.setAttribute('stroke', on ? C.bl : '#A99F90'); r.setAttribute('fill', on ? C.hl : 'rgba(255,255,255,.6)'); }); }
            return { text: z ? z.z : '', go: !!z };
          }
          const c = cellAt(p); return { text: c ? `Put the ${ctx.s.items[ref.i].k} here` : ctx.s.items[ref.i].k, go: !!c };
        },
        drop: (ref, p) => {
          if (ref.drag) { const z = zoneAt(p); return dropAt(ctx, z ? z.z : null, p); }
          const c = cellAt(p); if (!c) return ctx.draw(); def.place(ctx, ref.i, c[0], c[1]);
        },
        noRing: () => true,
      });
    },
    // where the right drop or tap is (tests and help)
    tryTarget(ctx) {
      const s = ctx.s, Y = ctx._tryY, p = ctx._tv; if (!Y || !p) return null;
      if (Y.kind === 'pos') return s.tr.st === 1 ? ctx.v.box.querySelector(`[data-zone="${p.R.w}"]`) : s.tr.st === 2 ? ctx.v.box.querySelector(`[data-chip="${p.R.wd || p.R.w}"]`) : null;
      if (Y.kind === 'tap') return ctx.v.box.querySelector(`[data-it="${p.tryAns.i}"]`);
      return null;
    },
    help: [
      { demo: 'tap', say: 'Try it: drag the thing to the place. Then tap the word.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-drag]') || elC(ctx, '.wy-svg svg')] }) },
      { demo: 'tap', say: 'Tap a thing: it lights in both views. Tap the eye to look from the other side.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-it]') || elC(ctx, '.wy-svg svg')] }) },
    ],
    tips: ['Ask "What is closest to us? What is farthest away?"', 'Swap the eye to the back: ask what is in front now.', 'Walk the route with a finger: name each place you pass.'],
    coach: [HELPBTN],
    readProb, planOf, routeOrder, statements, relParts,
  };
  /* Try it for the plans with no drag or tap task of their own (the way on a map, side and top views, copying): the steps by hand */
  function handOf(p, X) {
    if (X.ctx.s && X.ctx.s.job) return window.AwsajJobs.hand(p, X); const R = X.ctx._tv ? X.ctx._tv.R : null; if (!R) return; const S = p.steps, D = X.D, n = S.length;
    const at = (c, q, ok, l) => { const e = X.els(c.v.box, q)[0], r = e && X.boxOf(e); return r && X.grow(r, 2, { ok, l }); };
    const pick = (i, ask, it, sd, side, hint) => { S[i].try = X.move({ t: 'pick', one: 1, ask, hint, places: c => sd.items.map(z => at(c, side.replace('#', z.i), z.i === it.i, nm(z.k))).filter(Boolean) }); };
    const quietD = o => { p._bare = Object.assign({}, D[0], o); };
    const MT = '[data-id="mt#"]', two = (a, b) => (a < b ? [a, b] : [b, a]);
    if (R.kind === 'route') {
      const sd = D[0].sd, RO = R.RO, st = (R.list || []).filter(x => x !== RO.end).slice(0, 3); quietD({ o: Object.assign({}, D[0].o, { rings: {}, walk: null }), cap: '' });
      pick(0, `We start at ${the(RO.start)}. Tap ${the(RO.start)}.`, RO.start, sd, MT); st.forEach((x, j) => pick(j + 1, `${j ? 'Then we go' : 'First we go'} to ${the(x)}. Tap ${the(x)}.`, x, sd, MT, 'Look for its picture on the map.'));
      return pick(n - 1, `We stop at ${the(RO.end)}. Tap the end of the way.`, RO.end, sd, MT, 'Follow the path to the end.');
    }
    if (R.kind === 'views' && R.mode === 'one') { S[1].try = { ask: 'A bird looks down from above. Can it see the legs? [[Yes|No:No]]', hint: 'Look at the picture from above. Can you find the legs?' }; return; }
    if (R.kind === 'views' && R.mode === 'match') {
      const sh = [...new Set(R.pairs.map(q => q.sh))]; if (sh.length < 2) sh.push(sh[0] === 'circle' ? 'square' : 'circle');
      R.pairs.forEach((q, i) => { S[i + 1].try = { ask: `Look from above. What shape is ${the(q.it.k)}? [[${two(...sh.slice(0, 2)).join('|')}:${q.sh}]]`, hint: 'Look at the shape under it.' }; }); return;
    }
    if (R.kind === 'views') { const sd = D[0].sd; quietD({ ringM: null }); pick(0, `Find ${the(R.x.k)} on the map. Tap it.`, R.x, sd, MT); return pick(1, `Now find ${the(R.x.k)} on the model. Tap it.`, R.x, sd, '[data-id="st#"]', 'Look for the same thing, seen from the side.'); }
    if (R.mode === 'tower') {
      const L = D[0].items; quietD({ n: 0 });
      L.forEach((z, j) => { S[j].try = X.move({ t: 'pick', one: 1, ask: j ? `Which cube goes ${j === n - 1 ? 'on top' : 'next'}? Tap it on the tower.` : 'Which cube goes at the bottom? Tap it on the tower.', hint: 'Go from the bottom to the top.', places: c => L.map((q, i) => at(c, `[data-id="a${i}"]`, i === j, nm(q.k))).filter(Boolean) }); }); return;
    }
    if (R.mode === 'put') {
      const sd = D[0].sd, id = `[data-id="st${R.x.i}"]`; quietD({ ringM: null }); pick(0, `Find ${the(R.x.k)} on the map. Tap it.`, R.x, sd, MT);
      S[1].try = X.move({ t: 'pick', one: 1, ask: `Where ${be(R.x.k) === 'are' ? 'do' : 'does'} ${the(R.x.k)} go on the model? Tap the place.`, hint: 'Look at the map again. What is it next to?', places: c => {
        const z = X.pic(c, 2, b => ({ r: X.boxOf(X.els(b, id)[0]), o: X.els(b, '[data-id^="st"]').filter(e => !e.matches(id)).map(X.boxOf).filter(Boolean) })); if (!z || !z.r) return null;
        // the other places: over or under the thing's place, and at the height of its place beside the others
        const f = c.v.box.querySelector('svg').getScreenCTM(), g = 54 / (f && f.a || 1), q0 = { x: z.r.x + z.r.w / 2, y: z.r.y + z.r.h / 2 }, C2 = q => [q.x + q.w / 2, q.y + q.h / 2], all = z.o.map(q => [...C2(q), g * 0.6]).concat([[q0.x, q0.y, g]]), free = [];
        z.o.map(C2).flatMap(([x, y]) => [[x, q0.y], [q0.x, y]]).forEach(([x, y]) => { if (free.length < 2 && all.every(([u, v, k]) => Math.abs(u - x) > k || Math.abs(v - y) > k)) { free.push({ x: x - z.r.w / 2, y: y - z.r.h / 2, w: z.r.w, h: z.r.h }); all.push([x, y, g]); } });
        return [Object.assign({}, z.r, { ok: true, l: 'A place' })].concat(free.slice(0, 2).map(q => Object.assign(q, { ok: false, l: 'A place' }))).sort((q, r) => q.x - r.x);
      } });
      return;
    }
    const PB = '[data-id="pb"] [data-id="mt#"]';
    if (R.mode === 'same') { S[1].try = { ask: 'Look at the plan. Find each thing on the model. Is every thing in the same place? [[Yes|No:Yes]]' }; S[2].try = { ask: 'So, are they the same? [[Yes|No:Yes]]' }; return; }
    if (R.mode === 'diff') { const it = D[1].sd.items.find(z => z.i === R.mv.i); S[1].try = null; pick(1, 'One thing on the model is in a different place. Tap it on the model.', it, D[0].sdB, PB, 'Check each thing with the plan, one by one.'); S[2].try = { ask: 'So, are they the same? [[Yes|No:No]]' }; }
  }
  if (window.AwsajJobs) window.AwsajJobs.wrap(def);
  if (window.AwsajTap) window.AwsajTap.wrap(def, handOf, c => !!(c.s && c.s.job) || !!(c._tv && c._tv.kind !== 'pos' && c._tv.tryAns == null));      // Try it by hand (tk/shapes2d.js)
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { topview: ['👁️ Side and top view', c => TK.open('topview', c)] });
})();
