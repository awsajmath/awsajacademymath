/* Kit tool: tally chart. Key and set-up keys as before: { k: 'tally', cats: [...], counts: [...] (or vals), n (one row of n marks),
   label (that row's name), head (the first column's heading), hide: true (the counts are ? until shown; or a list of rows),
   table: true }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a row's marks = add a mark (the tally move itself) and pick
   the row; drag a mark off its row = take one away; tap a row's name = pick the row; tap a ? count = show it (tap it again =
   hide it). Under the picture: the picked row's marks − / + (hold to go faster); the Total (a ? to show) when there are 2
   or more rows. Behind the gear: Tally marks | Numbers, Hide every count / Show every count, Take away every mark. Show
   steps: count each hidden row in 5s, then add the rows for the total. */
/* AwsajDataTap (23 Dec): Try it, one step at a time, for the data and position tools: tally, line plot, rule table, function machine,
   sorter, bar and picture graph, table, pattern maker, grid map, order cards, action pattern, line graph, match and compare.
   The step's picture is drawn as in Show me; the student taps on it. This file is loaded before those tools.
     AwsajDataTap.tool(def, gen, { max })   gen(c) gives a step's own task, or null for the automatic box. c: { i, n, k (kind), say (words, no Why), html,
                               D (the step's picture), P (the picture before it; the first step: D with nothing lit), D1 (the next one), s (the set-up), ctx, all }
       a tap task              { ask, cand: [{ id, q (css) | r: [x, y, w, h] }] or svg => [..], ans: [ids], any (one of them is enough), ok (picks) => true | false,
                                 hint, dm (the picture to tap on), quiet (one dashed place around all of them) }
       a building task         { ask, add: { from, to, set(D, n), at: css or [x, y, w, h] or svg => [..] }, hint } each tap adds 1, the − takes 1 off
       a box or a choice       { ask: '... [[30]] ... [[more|less:more]]' }
       dm with a box in the first step: the picture to look at (else the tool's own first picture)
       at most 2 of the steps get a move: the others keep the box.
     AwsajDataTap.boxes(html, w => [choices] | null)   the step's words with its answers as boxes, words as choices; null when the automatic box is as good.
       What says the answer again after the box is left out. */
(function () {
  'use strict';
  const TK = window.AwsajTK, SM = window.AwsajSM; if (!TK || window.AwsajDataTap) return;
  const { esc } = TK.util, BLUE = '#1857b8', f1 = v => (+v).toFixed(1), rnd = L => L.map((x, i) => [(i * 7 + String(x).length * 3 + 2) % 11, x]).sort((p, z) => p[0] - z[0]).map(x => x[1]);
  const el = h => { const e = document.createElement('div'); e.innerHTML = h; e.querySelectorAll('.dm-whyl, .dm-echo, .dm-rhyme').forEach(x => x.remove()); return e; }, plain = h => el(h).textContent.replace(/\s+/g, ' ').trim();
  const NUM = /−?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?::\d\d)?/g, reN = x => new RegExp('(^|[^\\d.,:/])' + String(x).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\d/]|[.,:]\\d)', 'i');
  const sents = h => h.split(/(?<=[.?!](?:<\/span>|<\/b>)?)\s+(?=(?:<[^>]+>)*[A-Z0-9(−“])/);
  function boxes(html, opts) {
    const e = el(html); if (e.querySelector('.fr')) return null; let own = false; const got = [], bad = [];
    e.querySelectorAll('.dm-a, .dm-o, .dm-g, .dm-p').forEach(x => {
      const w = x.textContent.trim(), a = x.classList.contains('dm-a'), L = opts && opts(w, a);
      if (L && L.length > 1) { const M = L.some(o => o === w) ? L : L.concat(w); if (M.some(o => /[|\]:]/.test(o))) return; x.outerHTML = `[[${M.map(esc).join('|')}:${esc(w)}]]`; own = true; got.push(w); return; }
      if (!a) return; if (/\d/.test(w) && w.replace(NUM, '').replace(/[a-z²³°%().,\s=+×÷−]/gi, '') === '') { x.innerHTML = esc(w).replace(NUM, m => { got.push(m); return `[[${m}]]`; }); return; }
      bad.push(w);
    });
    if (bad.length || !got.length) return null;
    // after the box, nothing says the answer again; a count that ends in the answer stops before it
    const S = sents(e.innerHTML), out = [], at = S.findIndex(s => /\[\[/.test(s)); let cut = false;
    S.forEach((s, j) => { const t = plain(s.replace(/\[\[.*?\]\]/g, '')); if (j > at && !/\[\[/.test(s) && got.some(x => reN(x).test(t))) { cut = true; return; } let u = s; got.forEach(x => { const r = new RegExp('(\\d), ' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?=\\.(?:\\s|$|<))'); if (/^[\d,.]+$/.test(x) && r.test(u) && !/\[\[/.test(u.slice(0, u.search(r)))) { u = u.replace(r, '$1, ...').replace('....', '...'); cut = true; } }); out.push(u); });
    return own || cut ? out.join(' ') : null;
  }
  const LIT = ['hr', 'hc', 'c', 'ring', 'foot', 'col', 'lab', 'guide', 'runs', 'runs1', 'line', 'gap', 'hot', 'num', 'loops', 'lit', 'bad', 'res', 'link', 'loop', 'left', 'ends', 'row1', 'lx', 'ly', 'an', 'hi', 'ans'], bare = D => { const z = JSON.parse(JSON.stringify(D || {})); LIT.forEach(k => delete z[k]); return z; };
  // where a place is in the picture's own units, and never too small to touch
  function rects(svg, T) {
    const M = svg.getScreenCTM(); if (!M) return []; const I = M.inverse(), z = M.a || 1, vb = svg.viewBox.baseVal, L = (typeof T.cand === 'function' ? T.cand(svg) : T.cand).map(c => {
      if (c.r) return { id: String(c.id), r: c.r.slice() }; const E = c.e || [...svg.querySelectorAll(c.q)]; if (!E.length) return null; let a = 1e9, b = 1e9, x = -1e9, y = -1e9;
      E.forEach(e => { const q = e.getBoundingClientRect(); if (!q.width && !q.height) return; a = Math.min(a, q.left); b = Math.min(b, q.top); x = Math.max(x, q.right); y = Math.max(y, q.bottom); }); if (x < a) return null;
      const p = new DOMPoint(a, b).matrixTransform(I), w = new DOMPoint(x, y).matrixTransform(I), g = c.pad == null ? 0 : c.pad; return { id: String(c.id), r: [p.x - g, p.y - g, w.x - p.x + 2 * g, w.y - p.y + 2 * g] };
    }).filter(Boolean), min = 50 / z;
    [0, 1].forEach(k => L.forEach(c => { const need = min - c.r[k + 2]; if (need <= 0) return; let lo = need / 2, hi = need / 2; L.forEach(o => { if (o === c) return; const j = 1 - k, over = c.r[j] < o.r[j] + o.r[j + 2] - 1 && o.r[j] < c.r[j] + c.r[j + 2] - 1; if (!over) return; const gapA = c.r[k] - (o.r[k] + o.r[k + 2]), gapB = o.r[k] - (c.r[k] + c.r[k + 2]); if (gapA > -2) lo = Math.min(lo, Math.max(0, gapA / 2)); if (gapB > -2) hi = Math.min(hi, Math.max(0, gapB / 2)); }); c.r[k] -= lo; c.r[k + 2] += lo + hi; }));
    void vb; return L;
  }
  const on = ctx => !!(ctx && ctx.mode === 'try' && ctx.tr && ctx.tr.move && !ctx.tr.done && ctx._tap && ctx.s && ctx.s.tap);
  function overlay(ctx) {
    const T = ctx._tap, svg = ctx.v.box.querySelector('svg'), S = ctx.s.tap; if (!svg) return; if (T.dress) T.dress(svg);
    const g = document.createElementNS(svg.namespaceURI, 'g'); g.setAttribute('class', 'tap-g'); const z = (svg.getScreenCTM() || { a: 1 }).a || 1, sw = 3.5 / z, dash = `${f1(9 / z)} ${f1(7 / z)}`; let h = '';
    if (T.add) {
      const a = T.add, R = rects(svg, { cand: [Object.assign({ id: 'plus' }, typeof a.at === 'function' ? { r: a.at(svg) } : Array.isArray(a.at) ? { r: a.at } : { q: a.at })] })[0]; if (!R) return; const [x, y, w, hh] = R.r, b = Math.min(56 / z, Math.max(hh, 40 / z)), small = w < b * 4.5, V = svg.viewBox.baseVal, [lx, ly] = !small ? [x + w - b * 2.2, y + (hh - b) / 2] : y + hh + b + 4 / z <= V.height ? [x + w - b, y + hh + 4 / z] : x + w + b + 4 / z <= V.width ? [x + w + 4 / z, y + (hh - b) / 2] : x >= b + 4 / z ? [x - b - 4 / z, y + (hh - b) / 2] : [x + w - b, y + (hh - b) / 2];   // the − does not stand on a small place
      h = `<g class="tap-p" data-tap="plus" role="button" tabindex="0" aria-label="Add 1"><rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(hh)}" rx="${f1(8 / z)}" fill="${BLUE}" fill-opacity=".05" stroke="${BLUE}" stroke-width="${f1(sw)}" stroke-dasharray="${dash}"/>${a.sign === false || small && S.n > (a.from || 0) ? '' : `<text x="${f1(x + w - b * .55)}" y="${f1(y + hh / 2)}" font-size="${f1(b * .8)}" font-weight="800" fill="${BLUE}" text-anchor="middle" dominant-baseline="central">+</text>`}</g>` +
        (S.n > (a.from || 0) && a.max !== a.to ? `<g class="tap-p" data-tap="less" role="button" tabindex="0" aria-label="Take 1 off"><rect x="${f1(lx)}" y="${f1(ly)}" width="${f1(b)}" height="${f1(b)}" rx="${f1(8 / z)}" fill="#fff" stroke="${BLUE}" stroke-width="${f1(sw)}"/><text x="${f1(lx + b / 2)}" y="${f1(ly + b / 2)}" font-size="${f1(b * .8)}" font-weight="800" fill="${BLUE}" text-anchor="middle" dominant-baseline="central">−</text></g>` : '');
    } else {
      const R = rects(svg, T); if (T.quiet && R.length) { const x0 = Math.min(...R.map(c => c.r[0])), y0 = Math.min(...R.map(c => c.r[1])), x1 = Math.max(...R.map(c => c.r[0] + c.r[2])), y1 = Math.max(...R.map(c => c.r[1] + c.r[3])); h += `<rect class="tap-h" x="${f1(x0)}" y="${f1(y0)}" width="${f1(x1 - x0)}" height="${f1(y1 - y0)}" rx="${f1(8 / z)}" fill="none" stroke="${BLUE}" stroke-width="${f1(sw)}" stroke-dasharray="${dash}"/>`; }
      R.forEach(c => { const p = S.pk.includes(c.id), [x, y, w, hh] = c.r, cx = x + w / 2, cy = y + hh / 2; h += `<g class="tap-p${p ? ' on' : ''}" data-tap="${esc(c.id)}" role="button" tabindex="0" aria-pressed="${p}">` + (T.quiet ? `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(hh)}" fill="#fff" fill-opacity="0"/>${p ? `<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(13 / z)}" fill="${BLUE}" stroke="#fff" stroke-width="${f1(3 / z)}"/>` : ''}` : `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(hh)}" fill="#fff" fill-opacity="0"/><rect x="${f1(x + sw)}" y="${f1(y + sw)}" width="${f1(Math.max(1, w - 2 * sw))}" height="${f1(Math.max(1, hh - 2 * sw))}" rx="${f1(8 / z)}" fill="${BLUE}" fill-opacity="${p ? '.2' : '.04'}" stroke="${BLUE}" stroke-width="${f1(p ? sw * 1.7 : sw)}"${p ? '' : ` stroke-dasharray="${dash}"`}/>`) + '</g>'; });
    }
    g.innerHTML = h; svg.appendChild(g);
    const act = t => { const id = t.dataset.tap; if (T.add) { const mx = T.add.max || T.add.to + 5; S.n = Math.max(T.add.from || 0, Math.min(mx, S.n + (id === 'less' ? -1 : 1))); T.add.set(ctx.s.dm, S.n); } else { const one = T.any || !T.ok && T.ans.length === 1, k = S.pk.indexOf(id); if (k >= 0) S.pk.splice(k, 1); else if (one) S.pk = [id]; else S.pk.push(id); } ctx.tr.msg = ''; ctx.tr.bad = false; ctx.draw(); };
    g.addEventListener('pointerdown', e => { const t = e.target.closest('[data-tap]'); if (!t || e.button) return; e.stopPropagation(); e.preventDefault(); if (on(ctx)) act(t); });
    g.addEventListener('keydown', e => { const t = e.target.closest('[data-tap]'); if (!t || e.key !== 'Enter' && e.key !== ' ') return; e.stopPropagation(); e.preventDefault(); const id = t.dataset.tap; if (on(ctx)) { act(t); const q = ctx.v.box.querySelector(`[data-tap="${CSS.escape(id)}"]`); if (q) q.focus({ preventScroll: true }); } });
  }
  // a task as the kit's try: the picture stands as it was before the step, with nothing of the step on it
  function moveOf(T, c) {
    return { ask: T.ask + (T.tail === false ? '' : ''), move: true,
      start(S, ctx) { ctx._tap = T; S.dm = JSON.parse(JSON.stringify(T.dm || c.P)); S.tap = { pk: [], n: T.add ? T.add.from || 0 : 0 }; if (T.add) T.add.set(S.dm, S.tap.n); },
      check(S) {
        const p = S.tap; if (T.add) { if (p.n === T.add.to) return true; return T.hint || (p.n < T.add.to ? `You have ${p.n}. Put in more.` : `You have ${p.n}. That is too many. Take some off.`); }
        if (!p.pk.length) return 'Tap a blue box first.'; const A = T.ans.map(String), ok = T.ok ? T.ok(p.pk) : T.any ? A.includes(p.pk[0]) : p.pk.length === A.length && A.every(x => p.pk.includes(x)); if (ok === true) return true; const h = typeof T.hint === 'function' ? T.hint(p.pk) : T.hint; if (h && (T.any || A.length === 1)) return h;
        if (!T.any && A.length > 1 && !T.ok) return p.pk.every(x => A.includes(x)) ? 'These fit. Look for more.' : `Look again at ${p.pk.length > 1 ? 'each one you tapped' : 'the one you tapped'}. ${h || ''}`; return h || 'Look at the picture again.';
      } };
  }
  function tool(def, gen, opt) {
    const dm = def.demo, dr = def.draw;
    def.demo = function (ctx, P) {
      const p = dm.apply(this, arguments); if (!p || !p.steps || !gen) return p; let L = null;
      const plan = c0 => { if (L) return L; let s = null; try { s = JSON.parse(ctx.start || 'null'); } catch (e) { /* none */ } const X = s ? JSON.parse(ctx.start) : { rev: {} }, was = ctx._anim, n = p.steps.length; ctx._anim = false; const Ds = p.steps.map(x => { try { x.run && x.run(X); } catch (e) { /* the picture as it is */ } return JSON.parse(JSON.stringify(X.dm || {})); }); ctx._anim = was;
        let m = 0; const all = p.steps.map(x => plain(x.say)); L = p.steps.map((x, i) => { let T = null; const c = { i, n, k: p.kind, say: all[i], html: x.say, D: Ds[i], P: i ? Ds[i - 1] : bare(Ds[0]), D1: Ds[i + 1], Ds, s: s || {}, ctx: c0, all, m }; try { T = gen(c); } catch (e) { console.warn('try it', def.key, e); }
          if (!i) c0._first = T && T.dm && !T.cand && !T.add ? T.dm : null; if (T === false) return false; if (!T || !T.ask) return null; if (T.cand || T.add) { if (m >= ((opt && opt.max) || 2) || T.cand && !T.ans.length && !T.ok) return T.alt ? { ask: T.alt } : null; m++; return moveOf(T, c); } return { ask: T.ask, hint: T.hint }; }); return L; };
      p.steps.forEach((x, i) => { if (x.try === undefined) x.try = c => plan(c || ctx)[i]; }); return p;
    };
    def.draw = function (ctx) { ctx.v.box.querySelectorAll('.tap-g').forEach(e => e.remove()); const t0 = ctx.tr; if (t0 && !t0.k && !t0.move && !t0.read && !t0.done && ctx.mode === 'show' && ctx._first && ctx.s && !ctx.s.dm) ctx.s.dm = JSON.parse(JSON.stringify(ctx._first)); if (!on(ctx)) return dr.apply(this, arguments); ctx.mode = 'show'; try { dr.apply(this, arguments); } finally { ctx.mode = 'try'; } try { overlay(ctx); } catch (e) { console.warn('try it', def.key, e); } };
    ['note', 'read', 'controls'].forEach(k => { const f = def[k]; if (typeof f === 'function') def[k] = function (ctx) { return on(ctx) ? k === 'note' ? '' : [] : f.apply(this, arguments); }; });
    return def;
  }
  // a set-up `job` in a narrow window (its own rules put the arrows in the row of the number keys): the keys first, Check under them;
  // a tap step in a thin window: Check and Show this step beside each other, so the picture stays big enough to tap
  if (!document.getElementById('tap-css')) { const e = document.createElement('style'), q = '.wyt.wyt.narrow.dmstack:has(svg.jb) .wy-dm:has(.tr-pad)', z = '.wyt.dmstack.wy-thin:has(.tap-g) .wy-dm:has(.tr-card)'; e.id = 'tap-css'; e.textContent = `${q} .dm-nav { grid-column: 1 / -1; grid-row: 3; justify-self: stretch; } ${q} .dm-next { flex: 1; justify-content: center; } ${q} .dm-play { grid-column: 1 / -1; grid-row: 4; } ${z} .dm-nav { grid-column: 1; grid-row: 3; } ${z} .dm-play { grid-column: 2; grid-row: 3; min-height: 50px; }`; document.head.appendChild(e); }
  const chip = '<span class="dm-a">?</span>', fresh = (a, b) => { const A = a || [], B = b || []; return Array.isArray(A) ? A.filter(x => !B.includes(x)) : Object.keys(A).filter(x => !(x in (b || {}))); };
  // the words with each answer as a "?" (for a tap): what says it again is left out
  const blank = html => { const e = el(html), W = []; e.querySelectorAll('.dm-a').forEach(x => { W.push(x.textContent.trim()); x.textContent = '?'; }); const S = sents(e.innerHTML); return { W, t: S.filter(s => />\?</.test(s) || !W.some(w => reN(w).test(plain(s)))).join(' ') }; };
/*JOB*/
  // word answers as choices: pairs that go together, names in the problem, letters on the picture
  const PAIR = [['yes', 'no'], ['true', 'false'], ['right', 'left'], ['up', 'down'], ['across', 'up'], ['vertical', 'horizontal', 'diagonal'], ['same', 'different'], ['the same', 'different'], ['more', 'fewer', 'less'], ['longer', 'shorter'], ['taller', 'shorter'], ['greater', 'smaller'], ['odd', 'even'], ['before', 'after'], ['above', 'below'], ['not turn', 'turn'], ['not flip', 'flip'], ['fits', 'not fit'], ['fit', 'not fit'], ['wider', 'narrower'], ['x', 'y'], ['x-coordinate', 'y-coordinate'], ['x-axis', 'y-axis'], ['the x-coordinate', 'the y-coordinate'], ['forward', 'backward'], ['clockwise', 'counterclockwise'], ['a quarter turn', 'a half turn', 'a three-quarter turn', 'a full turn'], ['quarter turn', 'half turn', 'three-quarter turn', 'full turn'], ['a slide', 'a flip', 'a turn'], ['translate', 'reflect', 'rotate'], ['highest point', 'lowest point'], ['a horizontal line', 'a vertical line'], ['line', 'line segment', 'ray'], ['right side up', 'upside down'], ['the first', 'the second'], ['square', 'rectangle', 'triangle'], ['a square', 'a rectangle', 'a triangle'], ['day', 'night'], ['<', '>', '=']];
  const lw = x => String(x).toLowerCase().trim(), asIn = (w, z) => lw(z) === lw(w) ? w : /^[A-Z]/.test(w) ? z.charAt(0).toUpperCase() + z.slice(1) : z, prob = () => { try { const E = TK.probEl && TK.probEl(); return E ? TK.textOf(E) : ''; } catch (e) { return ''; } };
  const pair = w => { const L = PAIR.find(z => z.includes(lw(w))); return L ? L.map(z => asIn(w, z)) : null; };
  const who = w => { if (!/^[A-Z][a-z]+$/.test(w)) return null; const L = [...new Set([...prob().matchAll(/\b([A-Z][a-z]{2,})\s+(?:says|said|thinks|is|has|goes|went|puts|put|plots|plotted|wrote|writes|draws|drew|makes|made|did|starts|walks)\b/g)].map(m => m[1]).filter(z => !/^(What|Which|Who|Where|This|That|There|Here|The|How|When|Point|Shape|It|One)$/.test(z)))]; return L.length > 1 && L.length < 5 && L.includes(w) ? L : null; };
  const letters = (w, D) => { const m = /^([A-Z])$/.exec(w), L = m && D && D.el ? [...new Set(D.el.map(e => String(e.tx || '')).filter(t => /^[A-Z]$/.test(t)))].sort() : []; return L.length > 1 && L.includes(w) ? L : null; };
  const words = (html, own, D) => boxes(html, (w, a) => { const L = opt(w, a, own, D), t = plain(html).toLowerCase(); return L && !L.some(z => lw(z) !== lw(w) && t.includes('not ' + lw(z)) ) ? L : null; });
  const opt = (w, a, own, D) => ((own && own(w, a)) || (a || pair(w) && !/^(x|y|line|square)$/i.test(w) ? pair(w) || a && (who(w) || letters(w, D)) : null));
  // "Count the vertices: 1, 2, 3, 4." asks for the last number only
  const count = html => { const t = plain(html), m = /^((?:\d\. )?(?:Now )?[Cc]ount[^:.]*): 1, (?:[\d, .]*, )?(\d+)\.$/.exec(t); return m ? `${m[1]}. How many? [[${m[2]}]]` : null; };
  // the first step's picture with nothing of the step on it: the grid and what the problem gives
  const clean = (D, J, ring) => { const B = (J.base || []).map(q => q[1]).concat(ring ? D.el.filter(e => e.t !== 'g').map(e => e.i) : []); return Object.assign({}, D, { el: D.el.filter(e => /^(gl|ax|mir|xx|yy|xt|yt|x\d+|y\d+|Ln?\d.*)$/.test(e.i) || e.t === 'p' && !/h$/.test(e.i) || B.some(b => e.i === b || e.i === b + 'l' || e.i === b + 'h' || e.i === b + 'n')) }); };
  // the pictures of a set-up `job` (position.js): a grid with numbers along the sides
  // each place has at least 30 px of its own on the screen, so a finger can hit it
  const room = (c, W, C) => { const sv = c.ctx.v.box.querySelector('svg'), m = sv && sv.getScreenCTM(), z = Math.min((c.ctx.v.box.getBoundingClientRect().width || W) / W, m && m.a || 9); return C.every((a, j) => C.every((b, k) => k <= j || Math.max(Math.abs(a.x - b.x), Math.abs(a.y - b.y)) * z >= 30)); };
  function job(c) {
    const { D, P, i } = c, Q = c.i ? P : { el: [] }, S = sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), L = D.el || [], old = (Q.el || []), at = e => `${Math.round(e.x)},${Math.round(e.y)}`, nw = L.filter(e => !old.some(z => z.i === e.i && at(z) === at(e))), axis = k => L.filter(e => e.t === 't' && new RegExp('^' + k + '\\d+$').test(e.i)).map(e => ({ v: +e.i.slice(1), x: e.x, y: e.y, tx: String(e.tx) })), ax = axis('x').filter(e => e.v || e.tx !== '0' || L.some(z => z.i === 'y0')), ay = axis('y');
    if (c.s.job.job === 'grid' || c.s.job.job === 'reflect' || c.s.job.job === 'move') {
      const text = S.map(plain), p0 = text.join(' '), cs = L.filter(e => e.t === 'c' && e.R === 11), oldc = old.filter(e => e.t === 'c').map(at), np = cs.filter(e => !oldc.includes(at(e))), rg = nw.filter(e => e.t === 'g'), wA = [...el(c.html).querySelectorAll('.dm-a')].map(x => x.textContent).join(' ');
      if (ax.length > 1 && ay.length > 1) {
        const f = /^(?:.*?\. )?(Find .*?)\.(?: |$)/.exec(p0), side = rg.length === 1 && ax.concat(ay).find(e => Math.hypot(e.x - rg[0].x, e.y - rg[0].y) < 14);
        if (f && side && !wA && room(c, D.W, ax.includes(side) ? ax : ay)) { const X = ax.includes(side), T = X ? ax : ay; return { ask: `${S.find(s => /^Find /.test(plain(s)))} Tap it.`, cand: T.map(e => ({ id: e.v, r: X ? [e.x - 24, e.y - 34, 48, 50] : [e.x - 24, e.y - 15, 48, 30] })), ans: [side.v], dm: i ? null : clean(D, c.s.job, true), hint: X ? 'Read along the bottom.' : 'Read the numbers up the side.' }; }
        const k = ax.length - 1, gx = (ax[k].x - ax[0].x) / (ax[k].v - ax[0].v), y0 = ay[0], y1 = ay[ay.length - 1], gy = (y0.y - y1.y) / (y1.v - y0.v), X = v => ax[0].x + (v - ax[0].v) * gx, Y = v => y0.y - (v - y0.v) * gy, V = e => [(e.x - ax[0].x) / gx + ax[0].v, y0.v - (e.y - y0.y) / gy];
        const np2 = cs.filter(e => !old.some(z => z.R === 11 && at(z) === at(e))); if (np2.length === 1 && /^(Go|March)|to the (line|point)/.test(p0) && /\bGo\b.*(line|point)/.test(p0) && !wA) { const ids = old.filter(e => e.t === 'c').concat(np), l = L.filter(e => e.t === 'l' && !/^(gl|ax|mir|u|a|b)$/.test(e.i)).map(e => [...String(e.d).matchAll(/[ML]([\d.]+) ([\d.]+)/g)].map(m => ({ x: +m[1], y: +m[2] }))).sort((p, q) => q.length - p.length)[0] || [], C = l.length > 2 ? l : ids, hit = C.find(p => Math.hypot(p.x - np2[0].x, p.y - np2[0].y) < 6); if (C.length > 2 && hit && room(c, D.W, C)) return { ask: `${blankDir(S[0])} Tap the point.`, cand: C.map((p, j) => ({ id: j, r: [p.x - 24, p.y - 24, 48, 48] })), ans: [C.indexOf(hit)], hint: 'Go straight from the place you found.' }; }
        if (np.length === 1 && !wA && /plot|mark it|across .*up|stays?\b|\bGo\b|\bup\b/i.test(p0) && !/look at the cards|it is here|^\(\d+, \d+\) is|^find/i.test(p0)) {
          const v = V(np[0]).map(z => Math.round(z * 100) / 100), xs = [], ys = []; for (let q = 0; X(q) <= Math.max(...ax.map(e => e.x)) + 1; q++) xs.push(q); const st = ay[1].v - ay[0].v || 1; for (let q = y0.v > 0 ? 0 : y0.v; q <= y1.v + 1e-6; q += st) ys.push(q); if (!ys.includes(v[1])) return null; const w = Math.min(gx, st * gy) / 2;
          const keep = S.filter(s => !/It is at \(|is \(\d|^(A|B|C|D) is /.test(plain(s))); if (c.m > 1 || 2 * w * (c.ctx.v.box.getBoundingClientRect().width || D.W) / D.W < 36) return null; if (keep.length) return { ask: `${keep.join(' ')} Tap the place.`, cand: xs.flatMap(a => ys.map(b => ({ id: a + ',' + b, r: [X(a) - w, Y(b) - w, 2 * w, 2 * w] }))), ans: [v.join(',')], quiet: true, dm: i ? null : clean(D, c.s.job), hint: 'Go across first. Then go up.' };
        }
      }
    }
    const q = count(c.html) || words(c.html, null, D); void i; return q ? { ask: q } : null;
  }
  const blankDir = h => h;
/*END JOB*/
  window.AwsajDataTap = { tool, boxes, words, pair, who, letters, job, count, prob, plain, bare, fresh, blank, chip, sents, rnd, esc, el, reN };
  void SM;
})();

(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { clamp, int, num, NS, P2S, R2S, elC, HELPBTN, size } = TK.util;
  const RH = 100, TOP = 62, CW = 130, MAX = 60;
  const fullW = n => Math.floor(n / 5) * 96 + (n % 5) * 18;
  // the columns as wide as the names and the longest row of marks need (room for a few more marks): no wide empty margin
  function geo(s) {
    const I = (window.AwsajTools2 || {}).ICON || {}, nw = c => (I[String(c).toLowerCase()] ? 104 : 40) + String(c).length * 17;
    const NW = Math.max(170, Math.min(260, Math.max(...s.cats.map(nw), (s.head || '').length * 14 + 30)));
    const AW = Math.max(330, Math.min(560, fullW(Math.max(...s.cnt, 0)) + 110));
    return { NW, AW, W: 8 + NW + AW + CW + 8 };
  }
  const fives = n => { const a = []; for (let k = 5; k <= n; k += 5) a.push(k); if (n % 5 || !n) a.push(n); return a.join(', '); };
  const tot = s => s.cnt.reduce((a, b) => a + b, 0);
/*DM*/
  /* ---------------- Show me (Tim, 22 Dec): the questions about the chart, worked by AwsajDataQ (tk/barchart.js): count a row in
     5s then 1s, how many more, in all, the most / the least, draw the marks. Each row's marks are ringed and counted in turn. */
  const SM = window.AwsajSM, dq = () => window.AwsajDataQ, DW = 620;
  function planOf(s, I) {
    const DQ = dq(); if (!DQ || !I) return null; const { a, o, y } = SM, E = TK.EQ, Q = I.low, n = s.cnt[0], one = s.cats.length === 1, id = '0_0', nums = I.ans, okN = v => nums.includes(v) || !I.exact && TK.numsIn(I.how.join(' ; ').replace(/(\d)\.(\d)/g, '$1. $2')).includes(v), hd = t => `<span class="eq-op">${TK.util.esc(t)}</span><span class="eq-op">=</span>`;
    // one row of marks: count them, or draw them
    if (one && n > 0 && !/true|false|is \w+ right|circle/.test(Q)) { const g5 = Math.floor(n / 5), r1 = n % 5, dr = Q.match(/draw (?:tally marks for |the tally marks for )?.*?(\d+)/);
      if (dr && +dr[1] === n && /tally/.test(Q)) return { kind: 'draw', eq: d => `${hd('Marks for ' + n)}${E.a(n, d)}`, L: [{ say: `We need ${y(n)} marks. 1 gate is 5.`, D: { set: { [id]: 0 } } }, g5 && { say: `Draw ${o(g5 + (g5 > 1 ? ' gates' : ' gate'))}: ${DQ.five(g5 * 5)}.`, D: { set: { [id]: g5 * 5 }, runs: [id], col: { [id]: 'o' } } }, { say: `${r1 ? `Draw ${r1} more. ` : ''}That is ${a(n)}.` + SM.end(g5 ? 'Every gate has 5 marks, so we count by 5s first.' : 'Each mark stands for 1 thing.', `<b>${n}</b> marks in all.`), D: { set: { [id]: n }, runs: [id], col: { [id]: 'o' }, lab: { [id]: 1 } } }].filter(Boolean) };
      if (/count|how many|tally marks/.test(Q) && okN(n)) return { kind: 'count', eq: d => `${hd(/^tally$/i.test(s.cats[0]) ? 'Total' : s.cats[0])}${E.a(n, d)}`, L: [{ say: g5 ? 'Look for the gates. 1 gate is 5 marks.' : 'Each mark is 1.', D: {} }, { say: `${g5 ? `Count the gates in 5s${r1 ? ', then the single marks in 1s' : ''}` : 'Count the marks'}: ${o(DQ.five(n))}.`, D: { runs: [id], col: { [id]: 'o' } } }, { say: `There are ${a(n)}.` + SM.end(g5 ? 'Every gate has 5 marks, so we count by 5s first.' : 'Each mark stands for 1 thing.', `There are <b>${n}</b>.`), D: { runs: [id], col: { [id]: 'o' }, lab: { [id]: 1 } } }] };
      if (!/find|how many|draw|complete/.test(Q) && !(/^count the tally marks\.?$/.test(Q.trim()) && TK.numsIn(I.tp || '').includes(n))) return null; }
    // marks to draw on an empty chart; the gate is 5; a count with no answer written on the slide
    { const m = Q.match(/show (\d+) with tally marks/), k = m && +m[1], mk = (v, S) => ({ set: { [id]: v }, col: { [id]: 'o' }, runs: v ? [id] : [], ...S }); if (one && k > 4 && k < 30) { const g5 = Math.floor(k / 5), r1 = k % 5; return { kind: 'draw', eq: d => `${hd('Marks for ' + k)}${E.a(`${g5} gate${g5 > 1 ? 's' : ''}${r1 ? ` and ${r1}` : ''}`, d)}`, L: [{ say: `We need ${y(k)} marks. 1 gate is 5.`, D: mk(0) }, { say: `Draw ${o(g5 + (g5 > 1 ? ' gates' : ' gate'))}: ${DQ.five(g5 * 5)}.`, D: mk(g5 * 5) }, { say: `${r1 ? `Draw ${r1} more: ${Array.from({ length: r1 }, (_, i) => g5 * 5 + i + 1).join(', ')}. ` : ''}That is ${a(k)}.` + SM.end('Every gate has 5 marks, so we count by 5s first.', `${g5} gate${g5 > 1 ? 's' : ''}${r1 ? ` and <b>${r1} more</b>` : ''}.`), D: mk(k, { lab: { [id]: 1 } }) }] }; }
      if (one && n === 6 && /1 gate and 1 more mark is 5/.test(Q) && /^no\b/i.test(I.answer)) return { kind: 'claim', eq: d => `${E.g(5)}${E.op('+')}${E.g(1)}<span class="eq-op">=</span>${E.a(6, d)}`, L: [{ say: `1 gate is ${o('5 marks')}. Count them.`, D: mk(5) }, { say: `1 more mark: ${o(5)} + 1 = ${a(6)}.`, D: mk(6) }, { say: `It is ${a(6)}, not 5. ${I.claim ? I.claim.who + ' is not right. ' : ''}${a('No')}.` + SM.end('The gate has 5 marks already, so 1 more makes 6.', '5 and 1 more is <b>6</b>.'), D: mk(6, { lab: { [id]: 1 }, foot: { t: '5 + 1 = 6', c: 'a' } }) }] };
      if (one && n > 0 && (/^(?:.*★ ?)?count the tally marks\.?$/.test(Q.trim()) && !I.exact || /circle all the 50 dh coins/.test(Q) && okN(n))) { const co = /coins/.test(Q); return { kind: 'count', eq: d => `${hd(co ? s.cats[0] : 'Total')}${E.a(n, d)}`, L: [{ say: co ? `Make 1 mark for each ${o(s.cats[0])} coin you circle.` : 'Look for the gates. 1 gate is 5 marks.', D: co ? mk(0) : {} }, { say: `${co ? 'Count' : 'Count in 5s, then in 1s'}: ${o(DQ.five(n))}.`, D: mk(n) }, { say: `There are ${a(n)}.` + SM.end(n < 5 ? 'Each mark stands for 1 thing.' : 'Every gate has 5 marks, so we count by 5s first.', `There are <b>${n}</b>${co ? ' coins' : ''}.`), D: mk(n, { lab: { [id]: 1 } }) }] }; } }
    return DQ.plan({ cats: s.cats, A: s.cnt, B: null, series: [], view: 'tally', key: 1, step: 0 }, I);
  }
  function drawDm(ctx, D) {
    const DQ = dq(), { PAL, txt, box, nf } = DQ, s = ctx.s, n = s.cats.length, V = i => { const id = '0_' + i; return D.set && D.set[id] != null ? D.set[id] : s.cnt[i]; }, ft = D.foot ? 60 : 0, solo = n === 1 && /^tally$/i.test(s.cats[0]), nx = solo ? 14 : Math.min(200, Math.max(...s.cats.map(c => c.length)) * 15 + 22), rh = Math.min(n === 1 ? 170 : 100, (316 - ft) / n), mx = Math.max(6, ...s.cnt, ...s.cats.map((_, i) => V(i))), gw = m => Math.floor(m / 5) * 5.6 + m % 5, u = Math.min(n === 1 ? 34 : 24, rh * 0.32, (DW - nx - 92) / gw(mx)), H = n * rh + 10 + ft;
    const xo = (i, k) => nx + 12 + (Math.floor((k - 1) / 5) * 5.6 + (k - 1) % 5) * u;      // the k-th mark of a row
    let g = '';
    s.cats.forEach((c, i) => { const id = '0_' + i, y = 4 + i * rh, hot = (D.runs || []).includes(id), v = V(i), cc = D.col && D.col[id], P = PAL[cc || 'n'], hh = rh * (hot ? 0.56 : 0.6), y1 = y + rh - 8, y0 = y1 - hh, sw = Math.max(4, u * 0.2);
      if (cc) g += `<rect data-rowbg="${id}" x="2" y="${(y + 1).toFixed(1)}" width="${DW - 4}" height="${(rh - 2).toFixed(1)}" rx="8" fill="${P[2]}"/>`;
      g += `<line x1="0" y1="${(y + rh).toFixed(1)}" x2="${DW}" y2="${(y + rh).toFixed(1)}" stroke="#cfd6df" stroke-width="2"/>`; if (!solo) g += txt(nx - 10, y + rh / 2, c, Math.min(26, (nx - 14) / (c.length * 0.56)), '', 'end');
      for (let k = 1; k <= v; k++) { const x = xo(i, k), gate = k % 5 === 0, a = xo(i, k - 4), last = Math.floor(v / 5) * 5; g += gate ? `<line data-mk="${id}" data-k="${k}" x1="${(a - u * 0.35).toFixed(1)}" y1="${(y1 - hh * 0.12).toFixed(1)}" x2="${(a + u * 3.35).toFixed(1)}" y2="${(y0 + hh * 0.12).toFixed(1)}" stroke="${cc ? P[1] : '#1d2733'}" stroke-width="${sw}" stroke-linecap="round"/>` : `<line data-mk="${id}" data-k="${k}" x1="${x.toFixed(1)}" y1="${y0.toFixed(1)}" x2="${x.toFixed(1)}" y2="${y1.toFixed(1)}" stroke="${cc ? P[1] : '#1d2733'}" stroke-width="${sw}" stroke-linecap="round"/>`;
        if (hot && (gate || k > last)) { const t = String(k), few = k > last && v - last > 1 && k > 9; g += txt(gate ? a + u * 1.5 : x, y0 - 12, t, few ? Math.min(22, u * 0.78) : Math.min(26, rh * 0.32), '', 'middle', `data-run="${id}"`); } }
      if (D.lab && D.lab[id]) g += box(DW - 42, y + rh / 2, 72, Math.min(48, rh - 8), nf(v), 28, cc || 'n', `data-lab="${id}"`);
      if (D.ring && D.ring.includes(id)) g += `<rect data-ring="${id}" x="3" y="${(y + 2).toFixed(1)}" width="${DW - 6}" height="${(rh - 4).toFixed(1)}" rx="10" fill="none" stroke="#1857b8" stroke-width="5"/>`;
      if (D.gap && D.gap[0] === id) { const b = V(+D.gap[1].slice(2)); if (v > b && (b % 5 === 0 || Math.floor(v / 5) === Math.floor(b / 5))) { const x0 = xo(i, b + 1) - u * 0.45 - (Math.floor(b / 5) * 5 !== b && Math.floor(v / 5) * 5 > b ? 0 : 0), x2 = Math.max(xo(i, v) + (v % 5 ? u * 0.45 : -u * 0.6), x0 + u); g += `<rect data-gap="1" x="${x0.toFixed(1)}" y="${(y0 - 3).toFixed(1)}" width="${(x2 - x0).toFixed(1)}" height="${(hh + 8).toFixed(1)}" rx="8" fill="none" stroke="#1857b8" stroke-width="5"/>`; } } });
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${DW} ${(H).toFixed(1)}" xmlns="${NS}" role="img" aria-label="Tally chart">${g + DQ.foot(D, DW, H)}</svg>`; ctx._cells = s.cats.map((_, i) => [2, 5 + i * rh, DW - 4, rh - 2]); ctx._mark = (i, k) => [xo(i, k), 4 + i * rh + rh - 8 - rh * .6, u, rh * .6]; size(ctx, DW, H);
  }
  // a step's moves: new marks are drawn one by one, a row is counted (its numbers come in one at a time), then the total
  function moveDm(D, P0) {
    return (q, svg) => { const P = P0 || {}, all = k => [...svg.querySelectorAll(`[data-${k}]`)], by = (k, id) => svg.querySelector(`[data-${k}="${id}"]`), pv = id => P.set && P.set[id] != null ? P.set[id] : null;
      if (D.set && P0) Object.keys(D.set).forEach(id => { if (pv(id) !== D.set[id]) { const L = all('mk').filter(e => e.dataset.mk === id && +e.dataset.k > (pv(id) || 0)); if (L.length) q.draw(L, { gap: Math.min(300, 2600 / L.length), ms: 320 }); } }); else if (!P0) { const L = all('mk'); q.draw(L, { gap: Math.min(90, 1500 / Math.max(1, L.length)), ms: 300 }); }
      const bg = Object.keys(D.col || {}).filter(id => !(P.col && P.col[id])).map(id => by('rowbg', id)).filter(Boolean); if (bg.length) q.fade(bg, { ms: 400 });
      (D.runs || []).filter(id => !(P.runs || []).includes(id) || pv(id) !== null).forEach(id => { const L = all('run').filter(e => e.dataset.run === id); if (L.length) q.appear(L, { gap: Math.min(600, 3400 / L.length) }); });
      const lb = Object.keys(D.lab || {}).filter(id => !(P.lab && P.lab[id])).map(id => by('lab', id)).filter(Boolean); if (lb.length) q.appear(lb, { gap: 250 });
      if (D.gap && !P.gap && by('gap', 1)) q.draw(by('gap', 1), { ms: 900 });
      const rg = (D.ring || []).filter(id => !(P.ring || []).includes(id)).map(id => by('ring', id)).filter(Boolean); if (rg.length) q.draw(rg, { ms: 800 });
      if (D.foot && !(P.foot && P.foot.t === D.foot.t)) q.fade(by('foot', 1), { ms: 500 });
      return q; };
  }
/*DM*/
  const def = {
    key: 'tally', title: 'Tally chart', icon: '𝍸', place: 'tab', kit: 'Table', headH: 0, winId: 'p-tally',
    winW: (ctx, AWd) => Math.min(AWd * 0.7, 820),
    init(cfg) {
      let cats, cnt;
      if (cfg.n != null && cfg.cats == null) { cats = [String(cfg.label || 'Tally')]; cnt = [clamp(int(cfg.n, 0), 0, MAX)]; }
      else { cats = W4.list(cfg.cats || ['Red', 'Blue', 'Green']).slice(0, 8).map(String); const c = W4.list(cfg.counts != null ? cfg.counts : cfg.vals); cnt = cats.map((_, i) => clamp(int(c[i], 0), 0, MAX)); }
      const hs = Array.isArray(cfg.hide) ? cfg.hide.map(Number) : null, hide = cfg.hide === true, rev = {};
      cats.forEach((_, i) => { if (!hide && !(hs && hs.includes(i))) rev['n' + i] = true; });
      return { cats, cnt, hide: hide || !!(hs && hs.length), table: !!cfg.table, last: cats.length === 1 ? 0 : null, head: cfg.head ? String(cfg.head) : '', rev };
    },
    fix(ctx) { const s = ctx.s; if (!Array.isArray(s.cnt)) s.cnt = s.cats.map(() => 0); },
    // the counts are on the picture (the Total column): the only reading is the Total of 2 or more rows (a ? to show)
    read(ctx) { const s = ctx.s; return s.cats.length > 1 ? [{ k: 'tot', label: 'Total', val: String(tot(s)), big: true }] : []; },
    row(ctx) { const s = ctx.s, r = ctx.sel && ctx.sel.row; return r != null && r < s.cats.length ? r : s.last != null && s.last < s.cats.length ? s.last : 0; },
    controls(ctx) {
      const s = ctx.s, i = this.row(ctx), on = ctx.shown('n' + i), keep = () => { ctx.sel = { row: i }; };
      const allOn = s.cats.every((_, j) => ctx.shown('n' + j));
      return [
        { t: 'step', k: 'n', label: s.cats.length > 1 ? s.cats[i] : 'Marks', html: on ? String(s.cnt[i]) : '?', val: s.cnt[i], min: 0, max: MAX,
          inc: () => { keep(); return this.add(ctx, i, 1); }, dec: () => { keep(); return this.add(ctx, i, -1); } },
        { t: 'seg', k: 'tb', label: 'Show', val: s.table ? 1 : 0, opt: true, opts: [[0, 'Tally marks'], [1, 'Numbers']], pick: v => { s.table = !!+v; } },
        { t: 'btn', k: 'hide', label: allOn ? 'Hide every count' : 'Show every count', ic: allOn ? 'eyeoff' : 'eye', opt: true,
          run: () => { s.cats.forEach((_, j) => { s.rev['n' + j] = !allOn; }); if (allOn) { s.all = false; s.hide = true; } } },
        { t: 'btn', k: 'clear', label: 'Take away every mark', ic: 'trash', opt: true, dis: !tot(s), why: 'There are no marks', run: () => { s.cnt = s.cnt.map(() => 0); if (s.cats.length > 1) s.rev.tot = false; } },
      ];
    },
    // what the model shows (tools_touch_test): the heading, the row names, the counts on show, the total on show
    shows(ctx) {
      const s = ctx.s, out = []; if (s.head) out.push(s.head);
      s.cats.forEach((c, i) => { out.push(c); if (ctx.shown('n' + i)) out.push(String(s.cnt[i])); });
      if (s.cats.length > 1 && ctx.shown('tot')) out.push(String(tot(s)));
      return out;
    },
    // a count that is the problem's answer (not a number it gives) becomes a "?" (the marks stay to be counted)
    hideAnswer(cfg, A) {
      if (cfg.n != null && cfg.cats == null) { if (A.hit(num(cfg.n))) cfg.hide = true; return cfg; }
      if (cfg.hide === true) return cfg;
      const rows = []; W4.list(cfg.counts != null ? cfg.counts : cfg.vals).forEach((v, i) => { if (A.hit(num(v))) rows.push(i); });
      if (rows.length) cfg.hide = [...new Set((Array.isArray(cfg.hide) ? cfg.hide : []).concat(rows))];
      return cfg;
    },
    // Show steps (Tim, 4 Dec): one row a step, its marks lit, counted in 5s, with the running total; the last row gives the total
    steps(ctx) {
      const s = ctx.s, out = [], n = s.cats.length, g = Math.max(1, Math.ceil(n / 9)), multi = n > 1;
      let run = 0;
      for (let j = 0; j < n; j += g) {
        const rs = Array.from({ length: Math.min(g, n - j) }, (_, k) => j + k), add = rs.reduce((t, i) => t + s.cnt[i], 0), was = run; run += add;
        const last = j + g >= n;
        out.push({ say: rs.map(i => `${s.cats[i]}: count in 5s: ${fives(s.cnt[i])}`).join('. ') + '.' + (multi ? (j ? ` ${was} + ${add} = ${run}.` : ` So far: ${run}.`) : '') + (last && multi ? ` The total is ${tot(s)}.` : ''),
          run: S => { rs.forEach(i => { S.rev['n' + i] = true; }); S.last = rs[rs.length - 1]; if (last && multi) S.rev.tot = true; }, hi: rs.map(i => `[data-add="${i}"] .w4-cell`) });
      }
      return out;
    },
    summary: ctx => { const s = ctx.s; return { cats: s.cats.slice(), cnt: s.cnt.slice(), total: tot(s), table: s.table, hide: s.hide, last: s.last, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    H: s => TOP + s.cats.length * RH + 14,
    marks(n, x, y, c, AW) {
      // gates of 5: 4 strokes and a slanted 5th; the marks shrink to fit the row
      const groups = Math.floor(n / 5), rest = n % 5, full = fullW(n), k = Math.min(1, (AW - 30) / Math.max(1, full)), sp = 18 * k, gw = 96 * k;
      let g = '', xx = x + 16;
      const st = c ? ` style="stroke:${c}"` : '';
      for (let q = 0; q < groups; q++) {
        for (let j = 0; j < 4; j++) g += `<line class="w4-mk" x1="${xx + j * sp}" y1="${y + 18}" x2="${xx + j * sp}" y2="${y + RH - 26}"${st}/>`;
        g += `<line class="w4-gate" x1="${xx - 9 * k}" y1="${y + RH - 32}" x2="${xx + 3 * sp + 9 * k}" y2="${y + 24}"/>`;
        xx += gw;
      }
      for (let j = 0; j < rest; j++) g += `<line class="w4-mk" x1="${xx + j * sp}" y1="${y + 18}" x2="${xx + j * sp}" y2="${y + RH - 26}"${st}/>`;
      return g;
    },
    demo(ctx, P) { if (!SM || !dq()) return null; return dq().demo(ctx, planOf(JSON.parse(ctx.start || JSON.stringify(ctx.s)), dq().info(P)), moveDm); },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      const { s, v } = ctx, Hh = this.H(s), sel = ctx.sel || {}, I = (window.AwsajTools2 || {}).ICON || {}, { NW, AW, W } = geo(s);
      let g = `<rect class="w4-th" x="8" y="8" width="${W - 16}" height="${TOP - 14}" rx="10"/>` + W4.txt(8 + NW / 2, TOP / 2 + 1, s.head || (s.cats.length > 1 ? 'Kind' : ''), 24) +
        W4.txt(8 + NW + AW / 2, TOP / 2 + 1, s.table ? 'Number' : 'Tally', 24) + W4.txt(W - 8 - CW / 2, TOP / 2 + 1, 'Total', 24);
      s.cats.forEach((c, i) => {
        const y = TOP + i * RH, col = s.col['r' + i], hi = sel.row === i, pic = I[String(c).toLowerCase()];
        g += `<g data-row="${i}"><rect class="w4-row${i % 2 ? ' alt' : ''}${hi || (s.cats.length > 1 && def.row(ctx) === i) ? ' hi' : ''}" x="8" y="${y}" width="${NW}" height="${RH}"/>`;
        if (pic) g += W2.pic(String(c).toLowerCase(), W2.COLN[W2.KIND_COL[String(c).toLowerCase()] || 'red'], 14, y + RH / 2 - 40, 80);
        g += W4.txt(pic ? 102 : 8 + NW / 2, y + RH / 2 + 1, c, W4.fitSize(c, pic ? NW - 104 : NW, 28, 18), 'w4-t', pic ? 'start' : 'middle') + '</g>';
        g += `<g data-add="${i}"><rect class="w4-cell${i % 2 ? ' alt' : ''}" x="${8 + NW}" y="${y}" width="${AW}" height="${RH}"/>`;
        g += s.table ? W4.txt(8 + NW + AW / 2, y + RH / 2 + 1, ctx.shown('n' + i) ? s.cnt[i] : '?', 36) : this.marks(s.cnt[i], 8 + NW, y, col, AW);
        g += '</g>';
        g += `<g data-n="${i}"><rect class="w4-cell${i % 2 ? ' alt' : ''}" x="${W - 8 - CW}" y="${y}" width="${CW}" height="${RH}"/>${W2.qbox(W - 8 - CW / 2, y + RH / 2, CW - 24, RH - 24, 'n' + i, ctx.shown('n' + i), String(s.cnt[i]), 36)}</g>`;
      });
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${Hh}" xmlns="${NS}" role="img" aria-label="Tally chart">${g}</svg>`;
      size(ctx, W, Hh);
    },
    add(ctx, i, d) {
      const s = ctx.s, n = s.cnt[i] + d;
      if (n < 0) { ctx.toast('This row has no marks'); return false; }
      if (n > MAX) { ctx.toast(`Up to ${MAX} marks in a row`); return false; }
      s.cnt[i] = n; s.last = i; if (s.cats.length > 1) s.rev.tot = false;
    },
    parts: '[data-row], [data-add], [data-n]',
    partLabel: (ctx, el) => { const i = +(el.dataset.row || el.dataset.add || el.dataset.n); return (ctx.s.cats[i] || 'Row') + (el.dataset.add != null ? ': tally marks' : el.dataset.n != null ? ': total' : ''); },
    part(ctx, el) { const r = el.closest && el.closest('.wyt [data-row], .wyt [data-add], .wyt [data-n]'); return r ? 'r' + (r.dataset.row || r.dataset.add || r.dataset.n) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { const i = +id.slice(1); if (!(i >= 0 && i < ctx.s.cats.length)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): the marks get one more; a name picks its row; a ? count shows (tap it again: it hides)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const a = el.closest && el.closest('[data-add]'), r = el.closest && el.closest('[data-row]'), n = el.closest && el.closest('[data-n]');
      if (a) { const i = +a.dataset.add; return ctx.act(() => { ctx.sel = { row: i }; return this.add(ctx, i, 1); }); }
      if (n) { const i = +n.dataset.n, on = ctx.shown('n' + i); return ctx.act(() => { s.rev['n' + i] = !on; if (on) s.all = false; s.last = i; ctx.sel = { row: i }; }); }
      if (r) { const i = +r.dataset.row; ctx.sel = ctx.sel && ctx.sel.row === i ? null : { row: i }; return ctx.draw(); }
    },
    rowAt(ctx, p) { const { NW, AW } = geo(ctx.s), i = Math.floor((p[1] - TOP) / RH); return p[0] > 8 + NW && p[0] < 8 + NW + AW && i >= 0 && i < ctx.s.cats.length ? i : -1; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const a = el.closest && el.closest('[data-add]'); return a && ctx.s.cnt[+a.dataset.add] ? { i: +a.dataset.add } : null; },
        over: (ref, p) => this.rowAt(ctx, p) === ref.i ? { text: 'Drag off the row to take 1 away' } : { text: 'Take 1 away', go: true },
        drop: (ref, p) => { if (this.rowAt(ctx, p) === ref.i) return ctx.draw(); ctx.act(() => this.add(ctx, ref.i, -1)); },
        noRing: () => true,
      });
    },
    rowC(ctx, i, part) { const { NW, AW, W } = geo(ctx.s), y = TOP + Math.min(i, ctx.s.cats.length - 1) * RH + RH / 2; return P2S(ctx, part === 'add' ? 8 + NW + AW * 0.75 : part === 'n' ? W - 8 - CW / 2 : 8 + NW / 2, y); },
    help: [
      { demo: 'tap', say: 'Tap a row to add a tally mark.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'add')] }) },
      { demo: 'drag', say: 'Drag a mark off the row to take it away.', show: ctx => { const p = def.rowC(ctx, 0, 'add'); return { pts: [p, [p[0], p[1] + 160]] }; } },
      { demo: 'tap', say: 'Tap a name to pick its row, then use − and + under the chart.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'row'), elC(ctx, '[data-cc="n"][data-cd="1"]')] }) },
      { demo: 'tap', say: 'Count in 5s. Tap a ? count to check it.', show: ctx => ({ tap: true, pts: [def.rowC(ctx, 0, 'n')] }) },
    ],
    tips: ['Each gate of 5 is 4 marks and a slanted 5th: count the gates in 5s, then the ones.',
      'Hide the counts (start with hide, or Hide every count in the gear) so students count the marks first; tap ? to check.',
      'Collect class data live: tap a row for every vote.',
      'Numbers (in the gear) switches the marks to a table, to compare the two ways of showing data.'],
    coach: [
      { at: ctx => { const { NW, AW } = geo(ctx.s); return R2S(ctx, 8 + NW, TOP, AW, RH); }, say: 'Tap the row to add a tally mark.', side: 'below' },
      { at: ctx => R2S(ctx, 8, TOP, geo(ctx.s).NW, RH), say: 'Tap a name to pick its row.', side: 'right' },
      HELPBTN],
    fives,
  };
  if (window.AwsajWork) window.AwsajWork.tool(def);   // the set-up field `work` (tk/cube.js)
/*TRY*/
  // Try it, one step at a time: the same tasks as the bar and picture graph (AwsajDataQ.tryIt, tk/barchart.js)
  window.AwsajDataTap.tool(def, c => c.s.work || !dq() || !dq().tryIt ? null : dq().tryIt(c, 'tally'));
/*END TRY*/
  TK.define(def);
})();
