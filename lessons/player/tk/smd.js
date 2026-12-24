/* Tool kit helper for the Show me steps of the shape, measure, time, money, data and position tools (Tim, 22 Dec: every
   Best tool works through its own problems, loads the problem's numbers, and its steps animate). Loaded by tools.js after
   tk/tk.js and tk/motion.js, before those tools. Additive: the shell (tk.js) is not changed.

   AwsajSM.info(P)            the problem as words: { text, low, answer, how, tp, key, opts: [{ id: 'a', t: '...' }], claim, tf, ans, gives }
                                text    the problem without its slide furniture ("Extra Practice ... ★★", "We Do", "Make it ›")
                                answer  the answer as written on the slide, else the no-pencil card's answer, else the last
                                        "How to do it" line (how: all its lines; tp: the Teaching point)
                                claim   "Sara says: “...”" -> { who, say }; tf true / false when the answer says so
   AwsajSM.agrees(I, v)       true when the problem's answer names v (a number, a word or a list of either), or no answer is known
   AwsajSM.demo(ctx, plan)    plan: { kind, eq: done => html, steps: [{ say, run(S), mo(q, svg, ctx) }], hint } -> the kit's plan
                                or null (fewer than 2 steps, more than 6, a NaN / undefined in the words). Each step animates:
                                mo builds an AwsajMotion.seq when given, else AwsajMotion compares the two pictures and moves
                                what changed. The first step fades in.
   AwsajSM.end(why, echo)     the last step's Why line and Class echo (plain words, at most 7 words a chunk)
   AwsajSM.y / o / g / a      a given number (yellow), part 1 (orange), part 2 (green), the answer (blue) in a step's words */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || window.AwsajSM) return;
  const { esc } = TK.util, EQ = TK.EQ;
  const clean = t => String(t == null ? '' : t).replace(/\s+/g, ' ').trim();
  const lower = t => clean(t).toLowerCase().replace(/[’‘]/g, "'").replace(/[“”]/g, '"').replace(/−/g, '-').replace(/kilometre/g, 'kilometer').replace(/centimetre/g, 'centimeter').replace(/millimetre/g, 'millimeter').replace(/\bmetre/g, 'meter').replace(/litre/g, 'liter');
  const strip = h => { const e = document.createElement('div'); e.innerHTML = h; e.querySelectorAll('li, p').forEach(x => x.after(document.createTextNode(' '))); return clean(e.textContent); };

  // the guide's note of the problem on screen: the words that say what its answer is
  function note(key) {
    const g = ((window.LESSON || {}).guideProblems || {})[key], out = { how: [], tp: '', np: '' }; if (!g || !g.html) return out;
    const e = document.createElement('div'); e.innerHTML = g.html;
    const sec = n => [...e.querySelectorAll('h4')].find(x => clean(x.textContent) === n);
    const h = sec('How to do it'), t = sec('Teaching point');
    if (h && h.nextElementSibling) out.how = [...h.nextElementSibling.querySelectorAll('li')].map(x => clean(x.textContent)).filter(Boolean);
    if (t && t.nextElementSibling) out.tp = clean(t.nextElementSibling.textContent);
    const np = e.querySelector('[data-np]'); if (np) { try { const j = JSON.parse(np.dataset.np); if (j.answer != null) out.np = clean([].concat(j.answer).join(', ')); } catch (x) { /* no card */ } }
    return out;
  }
  function info(P) {
    P = P || {};
    const key = P.key != null ? P.key : (() => { try { const q = window.AwsajPlayer.currentProblem(); return q ? q.key : ''; } catch (e) { return ''; } })();
    const n = P.note || note(key);
    let at = typeof P.answer === 'string' ? P.answer : null;
    if (at == null) { try { const el = TK.probEl && TK.probEl(), a = el && el.querySelector('.answer, .ylist .a, .wansv'); at = a ? TK.textOf(a, true) : ''; } catch (e) { at = ''; } }
    at = clean(at).replace(/^Answer\s*:?\s*/i, '');
    let text = clean(P.text);
    // the slide's furniture before the problem ("We DoMMake it ›SSee it ›WWrite it ›KKnow it Hours in a day ★ ...")
    text = clean(text.replace(/^(?:Extra ?Practice|I ?Do|We ?Do|You ?Do|Exit ?Ticket|Warm-?up)?\s*(?:MMake it ›\s*SSee it ›\s*WWrite it ›\s*KKnow it)?/i, ''));
    const title = clean(P.title != null ? P.title : (window.LESSON || {}).title); if (title && text.startsWith(title)) text = clean(text.slice(title.length));
    text = clean(text.replace(/^[★☆\s]+/, ''));
    const answer = at || n.np || n.how[n.how.length - 1] || '', low = lower(text);
    const opts = [], re = /(?:^|[^a-z])([a-f])\)\s*(.*?)(?=\s*(?:[^a-z\s]|\b|[a-z.])?[a-f]\)\s|$)/gi;
    { const parts = text.split(/([a-f])\)\s/); for (let i = 1; i + 1 < parts.length; i += 2) opts.push({ id: parts[i], t: clean(parts[i + 1]) }); void re; }
    const c = text.match(/([A-Z][a-z]+) (?:says|thinks|said|writes|wrote)\s*:?\s*[“"]([^”"]+)[”"]/);
    const tf = /^\s*(?:circle )?true\b/i.test(answer) ? true : /^\s*(?:circle )?false\b/i.test(answer) ? false : null;
    return { text, low, answer, exact: !!at, how: n.how, tp: n.tp, key, opts, claim: c ? { who: c[1], say: c[2] } : null, tf, ans: TK.numsIn(answer), gives: P.gives || TK.numsIn(text) };
  }
  const wordIn = (t, w) => new RegExp('(^|[^a-z0-9.,:])' + lower(w).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![a-z0-9]|[.,:]\\d)', 'i').test(t);
  function agrees(I, v) {
    if (!I || !I.answer) return true;
    const vs = Array.isArray(v) ? v : [v], t = lower(I.answer), all = lower([I.answer].concat(I.how, I.tp).join(' ; '));
    return vs.every(x => typeof x === 'number' ? I.ans.concat(I.exact ? [] : TK.numsIn(all)).some(a => Math.abs(a - x) < 1e-6 * Math.max(1, Math.abs(x))) : wordIn(I.exact ? t : all, x));
  }

  const RM = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // the last step's card is taller: a tool laid out for its room is drawn once more a frame later, which would leave the
  // step's end picture standing still. The step then starts its motion again on the new picture
  function keep(c, go) {
    const A = { t: Date.now(), go, h: go() }; c._smA = A;
    if (!c._smDraw && c.draw) { const d = c._smDraw = c.draw; c.draw = () => { const B = c._smA; d(); if (B && B.h && c._smA === B && c.mode === 'show' && c.hop === B.h && Date.now() - B.t < 450) { try { B.h.stop(); } catch (e) { /* its picture is gone */ } c.hop = B.h = B.go(); } }; }
    return A.h;
  }
  function demo(ctx, plan) {
    if (!plan || !Array.isArray(plan.steps)) return null;
    const L = plan.steps.filter(Boolean);
    if (L.length < 2 || L.length > 6 || L.some(x => !x.say || /NaN|undefined|null/.test(x.say))) return null;
    let was = null;
    // the kit applies a step's run just before it draws: the picture still on screen is the step before
    const shot = () => { const M = window.AwsajMotion, box = ctx.v && ctx.v.box; was = M && box && ctx._anim && !RM() ? M.shot(box) : null; };
    const wrap = html => { const len = strip(html).length, k = len > 17 ? Math.max(0.55, 17 / len) : 1; return k < 1 ? `<span class="sm-eq" style="font-size:${k.toFixed(2)}em">${html}</span>` : html; };
    return {
      kind: plan.kind, hint: plan.hint, eq: done => { const h = plan.eq ? plan.eq(done) : ''; return h ? wrap(h) : ''; },
      steps: L.map(x => ({ say: x.say, try: x.try, run: S => { shot(); if (x.run) x.run(S); }, anim: c => {
        const M = window.AwsajMotion, box = c.v.box, svg = c.svg && c.svg(); if (!M || !svg) return null;
        return keep(c, () => { const svg = c.svg(); if (!svg) return null; try {
          if (x.mo) { const q = M.seq(svg), r = x.mo(q, svg, c); return (r && r.play ? r : q).play(); }
          return M.play(box, was, { text: strip(x.say) });
        } catch (e) { console.warn('steps motion', e); return null; } });
      } })),
    };
  }
  const st = document.createElement('style');
  st.textContent = '.wyt .sm-eq { display: inline-flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 8px; }';
  document.head.appendChild(st);
  const span = c => x => `<span class="${c}">${esc(x)}</span>`;
  window.AwsajSM = { info, agrees, demo, lower, clean, strip, end: (why, echo) => EQ.end(why, String(echo || '').replace(/ \/ (?=\D)/g, ' ')),   // no chunk marks on the card
    y: span('dm-y'), o: span('dm-o'), g: span('dm-g'), a: span('dm-a'), g_: EQ.g, box: EQ.a, op: EQ.op, RM };
})();
