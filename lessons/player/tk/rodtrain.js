/* Kit tool: rodtrain (Number rods; Tim 18 Dec picked the mockup /mnt/project-files/tools-missing/4-number-rods-before-after.png).
   Why it was made: 37 set-ups named "numrods" with trains (PK Patterns and relationships: "4 white rods make 1 purple rod",
   doubles "2 red rods make 1 purple rod") stayed a grey coming-soon chip. (Rods with no trains still open cube towers.)
   Set-up as the lessons write it: { k: 'numrods', rods: [4] or [2, 4], trains: [[2, 2]], units }. The longest rod goes on top;
   the train is made of the train's rods. Rods keep the usual colours: 1 white, 2 red, 3 green, 4 purple, 5 yellow,
   6 dark green, 7 black, 8 brown, 9 blue, 10 orange.
   Show me (3 steps): the long rod, half the train laid under it end to end with big numbers, the whole train: it matches
   (edges blue, the count in blue), then a Why line and a Class echo.
   Touch (Try it): tap a rod in the tray to add it to the end of the train; tap a rod in the train to take it back. A rod that
   would make the train too long is not added (a short question shows). A train as long as the top rod turns blue. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#9aa3ad';
  const COL = { 1: ['#f4f1ea', '#9c9688', 'white'], 2: ['#e0473e', '#9e2a23', 'red'], 3: ['#7cc36a', '#3f8a30', 'green'], 4: ['#a879d6', '#6b3fa0', 'purple'], 5: ['#f5d33f', '#b39412', 'yellow'],
    6: ['#2f8f5b', '#1c5e3a', 'dark green'], 7: ['#3a3a3a', '#111', 'black'], 8: ['#9a6a3e', '#634121', 'brown'], 9: ['#3f7fd6', '#24559c', 'blue'], 10: ['#f08a24', '#a95a0c', 'orange'] };
  const W = 720, RH = 70, Y1 = 26, Y2 = 124, Y3 = 238;
  const B = x => `<b>${esc(x)}</b>`;
  const A = x => `<span class="dm-a">${esc(x)}</span>`;
  const cname = n => (COL[n] || COL[1])[2];
  const pl = (n, w) => n === 1 ? w : w + 's';

  function parse(cfg) {
    const R = (Array.isArray(cfg.rods) ? cfg.rods : []).map(Number).filter(x => x >= 1 && x <= 10);
    const T = Array.isArray(cfg.trains) && Array.isArray(cfg.trains[0]) ? cfg.trains[0].map(Number).filter(x => x >= 1 && x <= 10) : [];
    let rod = Math.max(...(R.length ? R : [4])), want = T.length ? T : [1, 1, 1, 1];
    if (want.reduce((a, b) => a + b, 0) !== rod) { const p = Math.min(...want); want = []; for (let i = 0; i < Math.floor(rod / p); i++) want.push(p); if (want.reduce((a, b) => a + b, 0) !== rod) want = Array(rod).fill(1); }
    const kinds = [...new Set(want)], tray = [...new Set([1, 2, 3].filter(x => x < rod).concat(kinds))].sort((a, b) => a - b);
    return { rod, want, same: kinds.length === 1, tray, train: [], fin: false, all: false };
  }
  // one move of the Show me on the shared motion kit (tk/motion.js): it waits, then plays
  const seqOf = svg => { const M = window.AwsajMotion; if (!svg || !M || !Element.prototype.animate) return null; const q = M.seq(svg); let n = 0;
    return { go: (el, kf, delay, dur, ease) => { if (!el) return; n++; const T = delay + dur, e = ease || 'cubic-bezier(.3,.7,.25,1)'; q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: e }, k, { offset: (delay + dur * (k.offset != null ? k.offset : i / (kf.length - 1))) / T }))), { ms: T, with: true }); }, play: () => n ? q.play() : null }; };
  const FADE = [{ opacity: 0 }, { opacity: 1 }];
  const sum = a => a.reduce((x, y) => x + y, 0);

  /* ---------------- Show me */
  // the new rods slide in one after another
  function slideIn(ctx, from, tr) {
    const svg = ctx.svg(), mq = seqOf(svg); if (!mq) return null;
    const L = tr ? [...svg.querySelectorAll('[data-rod]')].filter(e => +e.dataset.rod >= from) : [svg.firstElementChild];
    L.forEach((e, k) => mq.go(e, [{ opacity: 0, transform: `translate(${tr ? 60 : -60}px,0px)` }, { opacity: 1, transform: 'none' }], k * Math.min(420, 3000 / L.length), 480)); return mq.play();
  }
  function plan(s) {
    const n = s.want.length, p = s.want[0], top = cname(s.rod), half = Math.max(1, Math.ceil(n / 2) === n ? n - 1 : Math.ceil(n / 2));
    const what = s.same ? `${pl(2, cname(p) + ' rod')}` : 'rods';
    const steps = [
      { say: `This is 1 ${B(top)} rod.`, run: X => { X.train = []; X.fin = false; }, anim: c => slideIn(c, 0) },
      { say: `Lay ${what} under it, end to end: ${s.want.slice(0, half).map((_, i) => i + 1).join(', ')}…`, run: X => { X.train = s.want.slice(0, half); X.fin = false; }, anim: c => slideIn(c, 0, 1) },
      { say: (s.same ? `They match! ${A(n)} ${pl(n, cname(p) + ' rod')} make 1 ${top} rod.` : `They match! ${s.want.join(' + ')} make 1 ${top} rod.`) + (s.same && n === 2 ? ` Double ${p} is ${s.rod}.` : '') + TK.EQ.end(
          `The ${pl(n, 'rod')} line up from end to end with no gap: the train is as long as the ${top} rod.`,
          s.same ? `${n} ${pl(n, cname(p) + ' rod')} / make 1 ${top} rod.` : `${s.want.join(' and ')} / make ${s.rod}.`),
        run: X => { X.train = s.want.slice(); X.fin = true; }, anim: c => slideIn(c, half, 1) }];
    return { eq: d => s.same ? `<span class="eq-op">1 ${esc(top)} rod =</span>${TK.EQ.a(String(n), d)}<span class="eq-op">${esc(pl(n, cname(p) + ' rod'))}</span>` : `<span class="eq-op">${s.want.join(' + ')} =</span>${TK.EQ.a(String(s.rod), d)}`,
      steps, hint: `Make a train as long as the ${top} rod.`, hidden: true };
  }

  function rodSvg(x, y, n, u, attrs, faded) {
    const c = COL[n] || COL[1], w = n * u - 4;
    let g = `<rect ${attrs || ''} x="${x.toFixed(1)}" y="${y}" width="${w.toFixed(1)}" height="${RH}" rx="10" fill="${c[0]}" stroke="${c[1]}" stroke-width="3.5"${faded ? ' opacity=".35"' : ''}/>`;
    g += `<rect x="${(x + 6).toFixed(1)}" y="${y + 6}" width="${Math.max(4, w - 12).toFixed(1)}" height="13" rx="6" fill="#fff" opacity=".35" pointer-events="none"/>`;
    return g;
  }

  /* ---------------- the tool */
  const def = {
    key: 'rodtrain', title: 'Number rods', icon: '▬', place: 'tab', kit: 'Count', headH: 0, winId: 'p-rodtrain', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.6, 820),
    init(cfg) { return parse(cfg || {}); },
    fix(ctx) { ctx.s.train = ctx.s.train || []; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { s.train = []; s.fin = false; s.all = false; } }];
    },
    shows(ctx) { const s = ctx.s; return [String(s.rod), s.fin || s.all ? String(s.want.length) : '?']; },
    steps(ctx) { const p = def.demo(ctx); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx) { const s0 = JSON.parse(ctx.start || 'null'); return s0 ? plan(s0) : null; },
    answer(ctx, on) { const s = ctx.s; s.all = !!on; if (on) { s.train = s.want.slice(); s.fin = true; } },
    draw(ctx) {
      const s = ctx.s, tryit = ctx.mode === 'try', H = tryit ? Y3 + RH + 20 : Y2 + RH + 26;
      const u = Math.min(160, 660 / s.rod), x0 = (W - s.rod * u) / 2, done = s.fin || s.all, full = sum(s.train) === s.rod;
      let g = rodSvg(x0, Y1, s.rod, u);
      let x = x0;
      s.train.forEach((n, i) => {
        g += `<g data-rod="${i}">`;
        g += rodSvg(x, Y2, n, u, `data-tr="${i}"`);
        const cx = x + n * u / 2 - 2; g += `<g pointer-events="none"><circle cx="${cx}" cy="${Y2 + RH / 2}" r="20" fill="${full ? BLUE : '#1F4E8C'}"/><text x="${cx}" y="${Y2 + RH / 2 + 8}" text-anchor="middle" font-size="22" font-weight="800" fill="#fff">${i + 1}</text></g>`;
        g += '</g>';
        x += n * u;
      });
      // the space still to fill: dashed (Show me shows where the train's next rods go)
      if (!full) {
        if (!tryit) { let gx = x; s.want.slice(s.train.length).forEach(n => { g += `<rect x="${gx}" y="${Y2}" width="${n * u - 4}" height="${RH}" rx="10" fill="#fbfaf7" stroke="${GREY}" stroke-width="3" stroke-dasharray="8 6" pointer-events="none"/>`; gx += n * u; }); }
        else g += `<rect x="${x}" y="${Y2}" width="${x0 + s.rod * u - x - 4}" height="${RH}" rx="10" fill="none" stroke="${GREY}" stroke-width="3" stroke-dasharray="8 6" pointer-events="none"/>`;
      }
      if (full) g += `<g pointer-events="none" stroke="${BLUE}" stroke-width="5"><line x1="${x0 - 5}" y1="${Y1 - 12}" x2="${x0 - 5}" y2="${Y2 + RH + 12}"/><line x1="${x0 + s.rod * u + 1}" y1="${Y1 - 12}" x2="${x0 + s.rod * u + 1}" y2="${Y2 + RH + 12}"/></g>`;
      if (tryit) {
        const tu = Math.min(u, 640 / (sum(s.tray) + 1.5)), gap = (W - 40 - sum(s.tray) * tu) / Math.max(1, s.tray.length - 1);
        g += `<line x1="10" y1="${Y3 - 16}" x2="${W - 10}" y2="${Y3 - 16}" stroke="#e6e8ec" stroke-width="2" pointer-events="none"/>`;
        let tx = 20; s.tray.forEach(n => { g += rodSvg(tx, Y3, n, tu, `data-ty="${n}"`); tx += n * tu + Math.min(gap, 40); });
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Number rods">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-ty],[data-tr]',
    partLabel: (ctx, el) => el.dataset.ty ? 'Add a ' + cname(+el.dataset.ty) + ' rod' : 'Take rod ' + (+el.dataset.tr + 1) + ' back',
    mount(ctx) { if (window.AwsajW1 && window.AwsajW1.gestures) window.AwsajW1.gestures(ctx, { noRing: () => true }); },
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s; if (s.all || !el.closest) return;
      const t = el.closest('[data-ty]'), r = el.closest('[data-tr]');
      if (t) {
        const n = +t.dataset.ty;
        if (sum(s.train) + n > s.rod) return ctx.toast("Too long! Try a shorter rod.");
        return ctx.act(() => { s.train.push(n); s.fin = sum(s.train) === s.rod; });
      }
      if (r) return ctx.act(() => { s.train.splice(+r.dataset.tr, 1); s.fin = sum(s.train) === s.rod; });
    },
    summary: ctx => { const s = ctx.s; return { rod: s.rod, train: s.train, want: s.want }; },
    help: [{ demo: 'tap', say: 'Tap a rod in the tray to add it to the train. Tap a rod in the train to take it back.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Hold the real rods up next to the screen.', 'Ask "Is the train as long as the top rod? Too short? Too long?"', 'For doubles, ask "Are the 2 rods the same?"'],
    coach: [HELPBTN],
    parse, plan,
  };
  TK.define(def);
  const open = c => TK.open('rodtrain', c);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { rodtrain: ['▬ Number rods', open] });
})();
