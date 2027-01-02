/* Show me steps for the first three tools that still had none (27 Dec, before the third audit). Asked last of all: only when every other plan gives
   nothing (or when the row's button is only a name, put there for these steps), and only for a whole problem. The steps are data: AwsajToolSteps = { lesson: { mark: { tool: work } } }, one file for each grade
   (tk/gaps/<grade>.js, made by lessons/_kit/gaps/build.js from the hand-written files beside it). mark = the problem's words and answer
   (mark() below, the same as in extrawork.js), so a problem that changes loses its steps and never shows another problem's.
   Problems of a lesson with the same words and answer (different pictures) are kept apart by their place: 'youdo-3@mark'.
   (The name was AwsajGaps until 27 Dec. cpa_types.js uses that name for its own pictures, so the file that came last wiped out the other one.)
   work: a set-up of any kind of AwsajWork (cnt, bx, paper, bars, scene, face, jugs, strips, cards, lots, table ...). */
(function () {
  'use strict';
  const TK = window.AwsajTK, K = window.AwsajWork, SM = window.AwsajSM; if (!TK || !K || !SM || window.AwsajGapSteps) return;
  const slug = (/\/lessons\/([^/]+)/.exec(location.pathname) || [])[1] || '', mark = t => { let h = 5381; for (let i = 0; i < t.length; i++) h = ((h * 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); };
  const here = () => { const el = TK.slideEl(); if (!el) return null; const at = [...el.querySelectorAll('.answer, .ylist .a, .wansv')].map(x => TK.textOf(x, true)).join(' ').replace(/^\s*Answer\s*:?/i, '').trim();
    const G = (window.AwsajToolSteps || {})[slug] || {}, m = mark((TK.textOf(el, false, true) + '|' + at).replace(/★/g, '').replace(/\s+/g, ' ').trim()); let q = ''; try { q = (window.AwsajPlayer.currentProblem() || {}).key || ''; } catch (e) { q = ''; }
    return G[q + '@' + m] || G[m]; };
  const inRow = k => { try { const el = document.querySelector('#guideBody > .gbest-top[data-best], #guide > .gbest-top[data-best]'); const L = JSON.parse(el.dataset.best), B = window.AwsajPlayer.bestParse; return L.some(b => b.k === k) || !!B && B(el, true).list.some(b => b.k === k); } catch (e) { return false; } };
  const names = (def, k) => [...new Set([k, def.key, ...(def.aliases || [])])].filter(Boolean);      // one tool can go by several names (fraction bar, fraction circles)
  // the name its steps are kept under: its own, or another name of the same tool that has no button of its own in the row (percent grid, decimal grid)
  // from: the button that was tapped, when its tool hands the work to another one (Position opens Position scene). It says so in _from (tk.js, openWin)
  // a tapped name that is not in the row (sequencecards opens as ordercards): the row's own name counts
  const pick = (G, def, k, from) => { if (from && G[from] && inRow(from)) return from; const N = names(def, k), row = N.filter(inRow); return !row.length ? null : k && G[k] ? k : !(k && row.includes(k)) && row.find(n => G[n]) || N.find(n => G[n] && !row.includes(n)); };
  const fromOf = ctx => (ctx && ctx.loaded || {})._from;
  // a button that is only a name ({ k: 'partwhole' }) was put in the row for these steps: they come before the tool's own example (6 + 4 = 10)
  // first: these steps mend steps the tool had, so they come first too
  const bare = (def, k, from) => { try { const G = here(), n = G && pick(G, def, k, from); if (!n) return false; if (G[n].first) return true; const el = document.querySelector('#guideBody > .gbest-top[data-best], #guide > .gbest-top[data-best]'), L = JSON.parse(el.dataset.best).filter(b => b.k === n);
    return L.length > 0 && L.every(b => Object.keys(b).length === 1); } catch (e) { return false; } };
  function plan(ctx, P) {
    if (ctx.part || !P || P.again) return null; let w = null; try { const G = here(); const k = G && pick(G, ctx.def, ctx.key, fromOf(ctx)); w = k && G[k]; } catch (e) { w = null; } const p = w && K.make(w); if (!p) return null;
    // Try it starts with the first step of Show me to read, so the picture is the problem's own from the start (the tool's example, 4 × 3, stood beside "Put in the sides: 10")
    // all: these steps work the whole problem, so tk.js does not cut it into parts
    const d = SM.demo(ctx, { kind: 'x-' + w.do, eq: p.eq, steps: p.steps.map((x, i) => ({ say: x.say, try: !i && p.steps.length > 1 ? false : undefined, run: S => { S.work = w; S.dm = { wk: i }; }, mo: K.move(p, i) })) }); const only = Object.keys(ctx.loaded || {}).every(k => /^(?:k|gap|_.*)$/.test(k));      // a button that is only a name: the tool's own Try it has nothing of the problem (the Bar model builder with one "?"), so these steps make it
    return d && Object.assign(d, { all: 1 }, only ? { guide: 1 } : null);
  }
  // a tool tapped while the slide was still coming in found no steps (1 of 4,000 taps in a test): it looks once more, half a second later
  const again = ctx => { if (ctx._gap2 || ctx.part) return; ctx._gap2 = 1; setTimeout(() => { try { const G = here(); if (G && !ctx.dplan && !ctx.stp && !ctx.part && ctx.root.isConnected && ctx.opts.problem == null && !ctx.opts.store && pick(G, ctx.def, ctx.key, fromOf(ctx))) ctx.load(); } catch (e) { /* the tool stays as it is */ } }, 500); };
  // only the tools that have steps in this lesson are touched, and the tools that may open in their place
  const MINE = new Set(Object.values((window.AwsajToolSteps || {})[slug] || {}).flatMap(Object.keys));
  if ([...MINE].some(k => (TK.defs[k] || {}).redirect)) ['placescene', 'equalgroups', 'factorpairs', 'partwhole'].forEach(k => MINE.add(k));
  [...new Set([...MINE].map(k => TK.defs[k]).filter(Boolean))].forEach(def => { if (!def._wk) { K.tool(def); def._wk = 1; } const d0 = def.demo; def.demo = function (ctx, P) { const r = (bare(def, ctx.key, fromOf(ctx)) && plan(ctx, P)) || (d0 ? d0.call(this, ctx, P) : null) || plan(ctx, P); if (!r) again(ctx); return r; };
    // a button with no numbers of its own ({ k: 'partwhole' }) opens loaded all the same when its steps are here
    const f0 = def.fromScreen; def.fromScreen = () => { if (bare(def)) return { gap: 1 }; const c = f0 ? f0.call(def) : null; if (c) return c; try { const G = here(); return G && pick(G, def) ? { gap: 1 } : null; } catch (e) { return null; } }; });
  // a tool the teacher opened while this file was still on its way: it opens again on the problem, now with its steps
  try { const G = here(); if (G) TK.live().forEach(c => { if (!c.dplan && !c.stp && c.opts.problem == null && !c.opts.store && pick(G, c.def, c.key)) c.load(); }); } catch (e) { /* it opens with its steps the next time */ }
  // has('grid'): this problem has steps for that button (player.js: Grid paper then opens as a tool, not as lines over the slide)
  window.AwsajGapSteps = { mark, here, has: k => { try { const G = here(); return !!(G && G[k] && inRow(k)); } catch (e) { return false; } } };
})();
