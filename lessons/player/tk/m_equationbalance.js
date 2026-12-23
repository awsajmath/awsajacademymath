/* Kit tool: equationbalance (Equation balance). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). Home tool for the look: tk/scale.js.
   What it does: a big pan balance that mirrors an equation. Each side's numbers are yellow cubes in ten-frame rows (5 a row, a
   small gap after each 10); a "?" side gets orange cubes from the tray until the beam is level, and the strip mirrors the pans
   ("6 + ? = 10"). The beam tilts for real (the heavier side goes down); level: "=" at the top of the stand.
   Why it was made: 74 lesson set-ups (13 lessons) name equationbalance, and the balance in tk/scale.js weighs things, not numbers.
   Set-ups (as the lessons write them): { left: '6 + ?', right: '10', show: 'cubes', answer: 4 } (a missing number),
     { left: '5 + 5', right: '10', show: 'cubes' } (equal or not), { left: 'apple', right: '6 cubes', show: 'pictures' }
     (the apple weighs ? cubes), { left: '18 + 3', right: '15', show: 'numbers' } (number tiles, no cubes).
   Touch (Try it): tap the tray = one orange cube onto the "?" side (drag works too); tap an orange cube = take it off. No "?"
   side: tap a pan to pick it, then the tray adds there. The beam moves with each cube.
   Show me: a missing number: count each side, add cubes and count on, it balances. Equal or not: count each side, "=" or "≠"
   (the beam tips). Pictures: add cubes until it balances. Null: two "?" or a "?" that would be below 0. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_X = '#c62828', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  // one move of the Show me on the shared motion kit (tk/motion.js): it waits, then plays
  const seqOf = svg => { const M = window.AwsajMotion; if (!svg || !M || !Element.prototype.animate) return null; const q = M.seq(svg); let n = 0;
    return { go: (el, kf, delay, dur, ease) => { if (!el) return; n++; const T = delay + dur, e = ease || 'cubic-bezier(.3,.7,.25,1)'; q.to(el, [Object.assign({}, kf[0], { offset: 0 })].concat(kf.map((k, i) => Object.assign({ easing: e }, k, { offset: (delay + dur * (k.offset != null ? k.offset : i / (kf.length - 1))) / T }))), { ms: T, with: true }); }, play: () => n ? q.play() : null }; };
  const FADE = [{ opacity: 0 }, { opacity: 1 }];
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const EQ = TK.EQ;
  const SIDE = ['left', 'right'];
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  /* ---------------- the set-up */
  function side(str) {
    const t = String(str == null ? '' : str).trim();
    let m = t.match(/^(\d+)\s*(cubes?|blocks?)$/i); if (m) return { k: 'cubes', terms: [+m[1]] };
    // "a + b − c": plus terms, and "sub" = the numbers taken away (18 Dec: a "−" side was read as a picture name)
    const u = t.replace(/[−–]/g, '-');
    if (/^[\d?\s+-]+$/.test(u) && /[\d?]/.test(u) && !/^\s*-/.test(u)) {
      const terms = [], sub = []; let ok = true;
      u.split(/(?=[+-])/).forEach(tok => { const neg = tok.trim()[0] === '-', x = tok.replace(/[+-]/, '').trim(); if (!x) { ok = false; return; } const v = x === '?' ? '?' : +x; if (v !== '?' && !Number.isFinite(v)) ok = false; (neg ? sub : terms).push(v); });
      if (ok && terms.length && !sub.includes('?')) return sub.length ? { k: 'num', terms, sub } : { k: 'num', terms };
      if (ok && sub.includes('?')) return { k: 'num', terms, sub, bad: true };
    }
    return { k: 'pic', name: t.toLowerCase() || 'apple', terms: [] };
  }
  const plus = sd => sd.terms.reduce((t, x) => t + (x === '?' ? 0 : x), 0);
  const subOf = sd => (sd.sub || []).reduce((t, x) => t + (x === '?' ? 0 : x), 0);
  const known = sd => plus(sd) - subOf(sd);
  const hasQ = sd => sd.terms.includes('?');
  function parse(cfg) {
    const c = cfg || {}, L = side(c.left), R = side(c.right), S = [L, R];
    const show = /num/i.test(c.show || '') ? 'numbers' : 'cubes';
    // over 40 on a side: number tiles (250 cubes would leave the picture)
    const many = S.some(sd => sd.k !== 'pic' && known(sd) > 40);
    const s = { S, show: many ? 'numbers' : show, kind: 'full', q: -1, ans: null, o: [0, 0], side: 0, cnt: [false, false], lit: [], picW: 1 };
    const qs = S.map(hasQ), nq = S.reduce((t, sd) => t + sd.terms.filter(x => x === '?').length, 0);
    const pi = S.findIndex(sd => sd.k === 'pic');
    if (pi >= 0) {
      const o = S[1 - pi];
      if (o.k !== 'pic' && !hasQ(o)) { s.kind = 'pic'; s.q = 1 - pi; s.picW = known(o); s.ans = s.picW; o.terms = []; o.k = 'cubes'; }
      else { s.kind = 'none'; s.picW = 1; }
    } else if (S.some(sd => sd.bad)) { s.kind = 'none'; s.q = qs.indexOf(true);
    } else if (nq === 1) {
      const q = qs.indexOf(true), a = known(S[1 - q]) - known(S[q]);
      s.kind = 'miss'; s.q = q; s.ans = a >= 0 ? a : null;
      if (c.answer != null && s.ans != null && +c.answer !== s.ans) s.warn = 'answer ' + c.answer + ' but the sides say ' + s.ans;
    } else if (nq > 1) { s.kind = 'none'; s.q = qs.indexOf(true); }
    else { s.kind = 'full'; s.ans = known(L) === known(R) ? '=' : '≠'; s.side = known(L) <= known(R) ? 0 : 1; }
    return s;
  }
  const val = (s, i) => s.S[i].k === 'pic' ? s.picW : Math.max(0, known(s.S[i]) + s.o[i]);
  const addSide = s => s.kind === 'miss' || s.kind === 'pic' || (s.kind === 'none' && s.q >= 0) ? s.q : s.side;
  const termsTxt = sd => sd.k === 'pic' ? sd.name : sd.terms.map(x => String(x)).join(' + ') + (sd.sub || []).map(x => ' − ' + x).join('');

  /* ---------------- drawing */
  const W = 720, CX = 360, CY = 380, ARM = 212, BASEY = 480, TRAY = 512;
  const angOf = s => clamp((val(s, 1) - val(s, 0)) * 3, -12, 12);
  const ends = a => { const r = a * Math.PI / 180; return [[CX - ARM * Math.cos(r), CY - ARM * Math.sin(r)], [CX + ARM * Math.cos(r), CY + ARM * Math.sin(r)]]; };
  // the cubes of one side, in rows of 5 (each given number starts a new row; orange cubes go on from the "?" side's numbers)
  function cubesOf(s, i) {
    const sd = s.S[i], G = [];
    sd.terms.forEach(x => { if (x !== '?' && x > 0) G.push({ n: x, c: 'y' }); });
    if (s.o[i] > 0) G.push({ n: s.o[i], c: 'o', cont: true });
    const out = []; let row = 0, col = 0;
    G.forEach(g => {
      if (!g.cont && col > 0) { row++; col = 0; }
      for (let k = 0; k < g.n; k++) { if (col === 5) { row++; col = 0; } out.push({ c: g.c, row, col, oi: g.c === 'o' ? k : -1 }); col++; }
    });
    // taken away: the last cubes fade with a red cross (they do not count on the scale)
    for (let k = 0, n = subOf(sd); k < n && k < out.length; k++) out[out.length - 1 - k].x = true;
    return out;
  }
  function picSVG(name, x, y, sz) {
    const W2 = window.AwsajW2;
    if (/apple/.test(name) || !(W2 && W2.pic && W2.KINDS && W2.KINDS().includes(name))) {
      if (/apple/.test(name)) return `<g><path d="M${x + sz / 2} ${y + sz * 0.28} C${x + sz * 0.1} ${y + sz * 0.05} ${x - sz * 0.05} ${y + sz * 0.7} ${x + sz * 0.3} ${y + sz * 0.95} C${x + sz * 0.42} ${y + sz} ${x + sz * 0.58} ${y + sz} ${x + sz * 0.7} ${y + sz * 0.95} C${x + sz * 1.05} ${y + sz * 0.7} ${x + sz * 0.9} ${y + sz * 0.05} ${x + sz / 2} ${y + sz * 0.28}Z" fill="#e53935" stroke="${INK}" stroke-width="3"/>` +
        `<path d="M${x + sz / 2} ${y + sz * 0.28} q2 -18 12 -24" fill="none" stroke="#6b4423" stroke-width="5" stroke-linecap="round"/><path d="M${x + sz * 0.56} ${y + sz * 0.14} q16 -12 28 0 q-14 10 -28 0z" fill="#3fae5a" stroke="${INK}" stroke-width="2"/></g>`;
      return `<g><rect x="${x}" y="${y + sz * 0.3}" width="${sz}" height="${sz * 0.7}" rx="12" fill="#fff" stroke="${INK}" stroke-width="3"/><text x="${x + sz / 2}" y="${y + sz * 0.75}" text-anchor="middle" font-size="24" font-weight="800" fill="${INK}">${esc(name)}</text></g>`;
    }
    return W2.pic(name, (W2.COLN || {})[(W2.KIND_COL || {})[name]] || '#e53935', x, y, sz);
  }
  // one pan's things, drawn around (0, 0) = the end of the beam; returns { g, top }
  function panSVG(s, i, show, fin) {
    const sd = s.S[i], D = -30;                  // the dish top
    let g = `<rect x="-6" y="${D}" width="12" height="30" fill="#8a93a0"/><path d="M-138 ${D} h276 l-20 18 h-236z" fill="#cfd6de" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>`;
    let top = D - 10;
    if (sd.k === 'pic') {
      g += picSVG(sd.name, -66, D - 132, 132);
      top = D - 140;
      return { g, top };
    }
    if (s.show === 'numbers') {
      const T = sd.terms.filter(x => x !== '?'), tiles = T.map(x => ({ t: String(x), c: 'y' })).concat(s.o[i] > 10 ? [{ t: show && !fin && !known(sd) ? '?' : String(s.o[i]), c: 'o', oi: s.o[i] - 1 }] : Array.from({ length: s.o[i] }, (_, k) => ({ t: '1', c: 'o', oi: k }))).concat((sd.sub || []).map(x => ({ t: '−' + x, c: 's' })));
      const tw = t => t.c === 'o' && t.t.length < 2 ? 46 : 30 + 22 * t.t.length, rows = [[]]; let rw = 0;
      tiles.forEach(t => { if (rw + tw(t) > 260 && rows[rows.length - 1].length) { rows.push([]); rw = 0; } rows[rows.length - 1].push(t); rw += tw(t) + 8; });
      rows.forEach((R, r) => {
        const tot = R.reduce((a, t) => a + tw(t) + 8, -8); let x = -tot / 2; const y = D - 64 - r * 66;
        R.forEach(t => {
          const w = tw(t), o = t.c === 'o';
          const sb = t.c === 's';
          g += `<g${o ? ` data-o="${i}:${t.oi}"` : ''}><rect x="${x}" y="${o ? y + 14 : y}" width="${w}" height="${o ? 46 : 60}" rx="10" fill="${o ? C_O : sb ? '#fff' : C_Y}" stroke="${o ? C_OB : sb ? C_X : C_YB}" stroke-width="3"/><text x="${x + w / 2}" y="${o ? y + 47 : y + 42}" text-anchor="middle" font-size="${o ? 26 : 34}" font-weight="800" fill="${INK}">${esc(t.t)}</text></g>`;
          x += w + 8;
        });
        top = Math.min(top, y - 6);
      });
      if (hasQ(sd) && !s.o[i]) { g += `<rect x="-36" y="${D - 66 - (rows[0].length ? 66 : 0)}" width="72" height="60" rx="10" fill="none" stroke="${GREY}" stroke-width="3" stroke-dasharray="8 6"/><text x="0" y="${D - 24 - (rows[0].length ? 66 : 0)}" text-anchor="middle" font-size="32" font-weight="800" fill="${GREY}">?</text>`; top = Math.min(top, D - 140); }
      return { g, top };
    }
    const C = cubesOf(s, i), rows = C.length ? C[C.length - 1].row + 1 : 0, P = rows > 5 ? Math.max(24, 230 / rows) : 44, cs = P - 5;
    const yOf = r => D - 4 - (r + 1) * P - Math.floor(r / 2) * 8;
    C.forEach((cb, k) => {
      const x = -2.5 * P + cb.col * P, y = yOf(cb.row), o = cb.c === 'o';
      g += `<g${o ? ` data-o="${i}:${cb.oi}"` : ''}><rect x="${x + 2}" y="${y}" width="${cs}" height="${cs}" rx="5" fill="${o ? C_O : C_Y}" stroke="${o ? C_OB : C_YB}" stroke-width="2.5"${cb.x ? ' opacity="0.35"' : ''}/>` +
        (cb.x ? `<path d="M${x + 6} ${y + 4} l${cs - 8} ${cs - 8} m0 ${-(cs - 8)} l${-(cs - 8)} ${cs - 8}" stroke="${C_X}" stroke-width="4.5" stroke-linecap="round"/>` : '') +
        (s.cnt[i] && !cb.x ? `<text data-n="${k + 1}" x="${x + 2 + cs / 2}" y="${y + cs * 0.7}" text-anchor="middle" font-size="${cs * 0.52}" font-weight="800" fill="${fin && k === C.length - 1 && s.kind === 'pic' ? BLUE : INK}">${k + 1}</text>` : '') + '</g>';
      top = Math.min(top, y - 6);
    });
    // the "?" side with no cubes yet: a dashed space
    if (hasQ(sd) && !s.o[i] && !show) {
      const r = rows, y = yOf(r);
      g += `<rect x="${-2.5 * P}" y="${y}" width="${5 * P}" height="${P}" rx="8" fill="none" stroke="${GREY}" stroke-width="3" stroke-dasharray="8 6"/><text x="0" y="${y + P * 0.75}" text-anchor="middle" font-size="${P * 0.7}" font-weight="800" fill="${GREY}">?</text>`;
      top = Math.min(top, y - 6);
    }
    if (hasQ(sd) && !s.o[i] && show) {
      const y = yOf(rows);
      g += `<rect x="${-2.5 * P}" y="${y}" width="${5 * P}" height="${P}" rx="8" fill="none" stroke="${GREY}" stroke-width="3" stroke-dasharray="8 6"/>`;
      top = Math.min(top, y - 6);
    }
    if (subOf(sd)) g += `<text x="0" y="48" text-anchor="middle" font-size="26" font-weight="800" fill="${C_X}">take away ${subOf(sd)}</text>`;
    return { g, top };
  }

  /* ---------------- Show me plans */
  const countOn = (a, b) => { const n = b - a + 1; return n <= 0 ? '' : n <= 6 ? Array.from({ length: n }, (_, k) => a + k).join(', ') : `${a}, ${a + 1}, ${a + 2}, ... ${b}`; };
  const andList = xs => xs.length <= 1 ? String(xs[0]) : xs.slice(0, -1).join(', ') + ' and ' + xs[xs.length - 1];
  const eqHTML = (s0, ansHTML, mid) => {
    const t = sd => sd.terms.map(x => x === '?' ? ansHTML : esc(x)).join(' + ') + (sd.sub || []).map(x => ' − ' + esc(x)).join('');
    return `${t(s0.S[0])} ${mid} ${t(s0.S[1])}`;
  };
  const MINUS = sd => (sd.sub || []).map(x => `<span class="eq-op">−</span>${EQ.g(x)}`).join('');
  // a side with numbers taken away, in words: "Right: 9 take away 4 is 5."
  const takeDesc = (sd, i, v) => `${cap(SIDE[i])}: ${sd.terms.filter(x => x !== '?').join(' + ') || 'some cubes'} take away ${subOf(sd)} is ${B(v)}.`;
  function plan(s0) {
    const S = s0.S;
    if (s0.kind === 'miss' && s0.ans != null && (subOf(S[0]) || subOf(S[1]))) {
      const q = s0.q, o = 1 - q, T = known(S[o]), a = s0.ans, Kp = plus(S[q]), n = subOf(S[q]);
      const other = subOf(S[o]) ? takeDesc(S[o], o, T) : `${cap(SIDE[o])} has ${SP('y', T)}.`;
      const steps = [{ say: other + (n ? ` ${cap(SIDE[q])}: ${Kp ? SP('y', Kp) + ' and ' : ''}some cubes, then take ${n} away.` : Kp ? ` ${cap(SIDE[q])} has ${SP('y', Kp)}.` : ` ${cap(SIDE[q])} has no cubes yet.`), run: Sx => { Sx.cnt = [true, true]; } }];
      steps.push({ say: (a > 0 ? `Add cubes to the ${SIDE[q]}: ${countOn(Kp + 1, Kp + a)}.` : 'No cubes to add.') + (n ? ` Take ${n} away: ${T} are left.` : ''), run: Sx => { Sx.o[q] = a; } });
      const qt = S[q].terms.map(x => x === '?' ? B(a) : esc(x)).join(' + ');
      const why = n ? `Take ${n} away from ${Kp + a} and ${T} are left. Both sides have ${T}.` : `Both sides have ${T}.`;
      const echo = n ? `${qt} take away ${n} is ${esc(T)}.` : `${qt} is the same as ${S[o].terms.join(' + ')} take away ${subOf(S[o])}.`;
      steps.push({ say: `It balances. ${eqHTML(s0, SP('a', a), '=')}.` + EQ.end(why, echo), run: () => { } });
      const strip = d => { const t = sd => sd.terms.map(x => x === '?' ? EQ.a(a, d) : EQ.g(x)).join('<span class="eq-op">+</span>') + MINUS(sd); return `${t(S[0])}<span class="eq-op">=</span>${t(S[1])}`; };
      return { eq: strip, steps, hint: 'Tap the tray to add a cube. Tap a cube to take it off.', hidden: true };
    }
    if (s0.kind === 'miss') {
      if (s0.ans == null) return null;
      const q = s0.q, K = known(S[q]), T = known(S[1 - q]), a = s0.ans, vals = [0, 1].map(i => i === q ? K : T);
      // "8 + 3 + 5 = ?": the ? is alone, so the total is the answer: the words keep it for the last step
      const lone = K === 0 && S[q].terms.length === 1 && (S[1 - q].terms.length > 1);
      const has = i => lone && i !== q ? `${cap(SIDE[i])}: ${andList(S[i].terms.map(x => SP('y', x)))}.` : vals[i] === 0 && i === q ? `${cap(SIDE[i])} has nothing yet.` : `${cap(SIDE[i])} has ${SP('y', vals[i])}.`;
      const steps = [{ say: `${has(0)} ${has(1)}`, run: Sx => { Sx.cnt = lone ? [false, false] : [true, true]; } }];
      steps.push({ say: lone && a > 0 ? `Add ${s0.show === 'numbers' ? 'weight' : 'cubes'} to the ${SIDE[q]} until it balances.` : a > 0 ? (s0.show === 'numbers' && a > 10 ? `Add to the ${SIDE[q]} until it balances: ${K ? `${K} and ${SP('o', a)} more` : SP('o', a)}.` : `Add cubes to the ${SIDE[q]}: ${countOn(K + 1, T)}.`) : 'No cubes to add. The sides are the same.', run: Sx => { Sx.o[q] = a; } });
      const qt = S[q].terms.map(x => x === '?' ? B(a) : esc(x)), echo = qt.length > 1 ? `${andList(qt)} make ${esc(T)}.` : `${B(a)} is the same as ${esc(T)}.`;
      steps.push({ say: `It balances. ${eqHTML(s0, SP('a', a), '=')}.` + EQ.end(`Both sides have ${T}.`, echo), run: Sx => { Sx.cnt = [true, true]; } });
      const strip = d => { const t = sd => sd.terms.map(x => x === '?' ? EQ.a(a, d) : EQ.g(x)).join('<span class="eq-op">+</span>') + MINUS(sd); return `${t(S[0])}<span class="eq-op">=</span>${t(S[1])}`; };
      return { eq: strip, steps, hint: 'Tap the tray to add a cube. Tap a cube to take it off.', hidden: true };
    }
    if (s0.kind === 'pic') {
      const p = 1 - s0.q, q = s0.q, N = s0.ans, nm = S[p].name, cu = n => n === 1 ? 'cube' : 'cubes';
      const steps = [{ say: `The ${esc(nm)} is on the ${SIDE[p]}. That side goes down.`, run: Sx => { Sx.lit = [p]; } },
        { say: `Add cubes to the ${SIDE[q]}: ${countOn(1, N)}.`, run: Sx => { Sx.o[q] = N; Sx.cnt[q] = true; Sx.lit = []; } },
        { say: `It balances. The ${esc(nm)} weighs ${SP('a', N)} ${cu(N)}.` + EQ.end('The two sides balance.', `It balances. The ${esc(nm)} weighs ${B(N)} ${cu(N)}.`), run: () => { } }];
      return { eq: d => `<span class="eq-op">The ${esc(nm)} weighs</span>${EQ.a(N, d)}<span class="eq-op">${cu(N)}.</span>`, steps, hint: 'Tap the tray to add cubes until it balances.', hidden: true };
    }
    if (s0.kind === 'full') {
      const v = [known(S[0]), known(S[1])], eq = v[0] === v[1], sign = eq ? '=' : '≠';
      const neg = [0, 1].find(i => v[i] < 0);
      if (neg != null) {
        // "2 − 5": more taken away than there is (the whole goes first)
        const sd = S[neg], p0 = plus(sd), n0 = subOf(sd), Lt = termsTxt(S[0]), Rt = termsTxt(S[1]);
        const steps = [{ say: `${cap(SIDE[neg])} has ${SP('y', p0)}. Take away ${n0}?`, run: Sx => { Sx.cnt[neg] = true; Sx.lit = [neg]; } },
          { say: `We cannot take ${n0} away from ${p0}. There are only ${p0}.`, run: Sx => { Sx.lit = [neg]; } },
          { say: `So ${eqHTML(s0, '', SP('a', '≠'))}. The whole goes first: ${n0} − ${p0} = ${n0 - p0}.` + EQ.end(`We cannot take away more than we have.`, `${esc(p0)} take away ${esc(n0)} ${B('does not work')}. The whole goes first.`), run: Sx => { Sx.cnt[1 - neg] = true; Sx.lit = []; } }];
        const strip = d => { const t = sd => sd.terms.map(x => EQ.g(x)).join('<span class="eq-op">+</span>') + MINUS(sd); return `${t(S[0])}${EQ.a('≠', d)}${t(S[1])}`; };
        return { eq: strip, steps, hint: 'Tap a pan. Then tap the tray to add a cube there.', hidden: true };
      }
      const desc = i => subOf(S[i]) ? takeDesc(S[i], i, v[i]) : S[i].terms.length > 1 ? `${cap(SIDE[i])}: ${andList(S[i].terms.map(x => SP('y', x)))} make ${B(v[i])}.` : `${cap(SIDE[i])} has ${SP('y', v[i])}.`;
      const L = termsTxt(S[0]), R = termsTxt(S[1]);
      const steps = [{ say: desc(0), run: Sx => { Sx.cnt[0] = true; Sx.lit = [0]; } },
        { say: desc(1), run: Sx => { Sx.cnt[1] = true; Sx.lit = [1]; } },
        { say: (eq ? `Both sides have ${v[0]}. So ${eqHTML(s0, '', SP('a', '='))}.` : `${v[0]} is not equal to ${v[1]}. So ${eqHTML(s0, '', SP('a', '≠'))}.`) +
          EQ.end(eq ? `Both sides have ${v[0]}. "=" means "the same as".` : `${v[0]} and ${v[1]} are not the same. The beam tips.`, eq ? `${esc(L)} ${B('is the same as')} ${esc(R)}.` : `${esc(L)} ${B('is not the same as')} ${esc(R)}.`),
          run: Sx => { Sx.lit = []; } }];
      const strip = d => { const t = sd => sd.terms.map(x => EQ.g(x)).join('<span class="eq-op">+</span>') + MINUS(sd); return `${t(S[0])}${EQ.a(sign, d)}${t(S[1])}`; };
      return { eq: strip, steps, hint: 'Tap a pan. Then tap the tray to add a cube there.', hidden: true };
    }
    return null;
  }

  const def = {
    key: 'equationbalance', ownTry: true, title: 'Equation balance', icon: '⚖️', place: 'tab', kit: 'Number', headH: 0, winId: 'p-eqbal', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 900),
    init(cfg) { return parse(cfg); },
    fix(ctx) { const s = ctx.s; s.o = s.o || [0, 0]; s.cnt = s.cnt || [false, false]; s.lit = s.lit || []; },
    hideAnswer(cfg) { const c = Object.assign({}, cfg); delete c.answer; return c; },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink' && k !== 'col') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = [];
      s.S.forEach((sd, i) => { sd.terms.forEach(x => { if (x !== '?') out.push(String(x)); }); if (sd.k === 'pic') out.push(sd.name); if (s.o[i]) out.push(String(s.o[i])); });
      if (val(ctx.s, 0) === val(ctx.s, 1)) out.push('='); else if (s.all) out.push('≠');
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx) {
      const s0 = JSON.parse(ctx.start || 'null'), p = s0 ? plan(s0) : null; if (p) p.steps.forEach((x, i) => { x.anim = c => def.tilt(c, i, p.steps.length); });
      return p;
    },
    // Show me: the numbers come in one after another, new cubes drop onto the pan, the beam moves with them, the sign last
    tilt(ctx, i, n) {
      const svg = ctx.svg(), mq = seqOf(svg), M = ctx._move; if (!mq) return null; let t = 0;
      const drop = [...svg.querySelectorAll('[data-o]')].filter(e => i === 1 && ctx.s.kind !== 'full'), gap = Math.min(300, 2700 / Math.max(1, drop.length));
      drop.forEach((e, k) => mq.go(e, [{ opacity: 0, transform: 'translate(0px,-90px)' }, { opacity: 1, transform: 'none' }], k * gap, 380)); if (drop.length) t = drop.length * gap;
      if (M && M.a !== M.pa) {
        const rot = v => `translate(${CX}px,${CY}px) rotate(${v}deg) translate(${-CX}px,${-CY}px)`, D = Math.max(700, t), tr = p => `translate(${p[0]}px,${p[1]}px)`;
        mq.go(svg.querySelector('.eb-arm'), [{ transform: rot(M.pa) }, { transform: rot(M.a) }], 0, D, 'ease-in-out');
        [0, 1].forEach(j => mq.go(svg.querySelector(`[data-pan="${j}"]`), [{ transform: tr(M.PE[j]) }, { transform: tr(M.E[j]) }], 0, D, 'ease-in-out')); t = D;
      }
      const s = ctx.s, nums = i < n - 1 || (ctx.s.kind === 'miss' && !(ctx._cnt || [])[0]) ? s.cnt.flatMap((c, j) => c && !(i && ctx._cnt && ctx._cnt[j]) ? [...svg.querySelectorAll(`[data-pan="${j}"] [data-n]`)] : []) : [];
      ctx._cnt = s.cnt.slice(); if (!drop.length) nums.forEach((e, k) => mq.go(e, FADE, k * Math.min(180, 2400 / nums.length), 240));
      if (i === n - 1) [...svg.querySelectorAll('.eb-sign')].forEach(e => mq.go(e, [{ opacity: 0 }, { opacity: 1 }, { opacity: 0.3 }, { opacity: 1 }], t, 900));
      else if (!drop.length && !nums.length) [...svg.querySelectorAll('[data-pan]')].forEach((e, k) => { if (s.lit.includes(k)) mq.go(e.firstElementChild, FADE, 0, 600); });
      return mq.play();
    },
    draw(ctx) {
      const s = ctx.s, show = ctx.mode === 'show', fin = !!s.all, a = angOf(s), pa = ctx._ang == null ? a : ctx._ang, E = ends(a), PE = ends(pa), an = Math.abs(a - pa) > 0.01 && !show;      // Try it: the beam moves by itself; Show me: tilt()
      ctx._move = { a, pa, E, PE };
      ctx._ang = a;
      const P = [0, 1].map(i => panSVG(s, i, show, fin)), tops = P.map((p, i) => E[i][1] + p.top);
      const Y0 = Math.max(0, Math.min(250, Math.min(...tops) - 16)), H = 604 - Y0;
      let g = `<rect x="0" y="${Y0}" width="${W}" height="${H}" fill="#fff"/>`;
      g += `<path d="M${CX} ${CY} L${CX - 54} ${BASEY} H${CX + 54}Z" fill="#9aa5b1" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/><rect x="${CX - 140}" y="${BASEY - 4}" width="280" height="20" rx="8" fill="#8a93a0" stroke="${INK}" stroke-width="3"/>`;
      g += `<g class="eb-arm" transform="rotate(${a} ${CX} ${CY})">${an ? `<animateTransform attributeName="transform" type="rotate" from="${pa} ${CX} ${CY}" to="${a} ${CX} ${CY}" dur="0.6s" fill="freeze"/>` : ''}<rect class="eb-beam" x="${CX - ARM - 8}" y="${CY - 8}" width="${2 * ARM + 16}" height="16" rx="8" fill="#6b7480" stroke="${INK}" stroke-width="3"/></g>`;
      g += `<circle cx="${CX}" cy="${CY}" r="13" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
      [0, 1].forEach(i => {
        const [x, y] = E[i], [px, py] = PE[i], pick = s.kind === 'full' && !show && s.side === i, lit = (s.lit || []).includes(i);
        g += `<g data-pan="${i}" transform="translate(${x} ${y})">${an ? `<animateTransform attributeName="transform" type="translate" from="${px} ${py}" to="${x} ${y}" dur="0.6s" fill="freeze"/>` : ''}` +
          `<rect x="-142" y="${P[i].top - 10}" width="284" height="${-P[i].top + 30}" rx="18" fill="${lit ? C_Y : 'transparent'}" opacity="${lit ? 0.45 : 1}" stroke="${pick ? C_OB : 'none'}" stroke-width="3" stroke-dasharray="10 7"/>${P[i].g}</g>`;
      });
      // the sign at the top of the stand: "=" when level; "≠" on the answer when the sides differ
      const lvl = Math.abs(a) < 0.01, sg = lvl && !(show && s.kind === 'full' && !fin) ? '=' : fin && s.kind === 'full' ? '≠' : '';
      if (sg) { const blue = fin && s.kind === 'full'; g += `<g class="eb-sign" pointer-events="none"><rect x="${CX - 36}" y="${CY - 112}" width="72" height="68" rx="14" fill="#fff" stroke="${blue ? BLUE : INK}" stroke-width="${blue ? 5 : 3}"/><text x="${CX}" y="${CY - 62}" text-anchor="middle" font-size="52" font-weight="800" fill="${blue ? BLUE : INK}">${sg}</text></g>`; }
      // the tray of orange cubes (or 1 tiles)
      // the last Show me step (balanced, finished): no empty tray under the scale
      if (!(show && fin)) {
      g += `<g data-tray="1" opacity="${show ? 0.45 : 1}"><rect x="${CX - 200}" y="${TRAY}" width="400" height="84" rx="16" fill="#fff7ef" stroke="${C_OB}" stroke-width="3" stroke-dasharray="${show ? '0' : '8 6'}"/>`;
      for (let k = 0; k < 6; k++) g += s.show === 'numbers' ? `<rect x="${CX - 168 + k * 56}" y="${TRAY + 18}" width="46" height="46" rx="9" fill="${C_O}" stroke="${C_OB}" stroke-width="3"/><text x="${CX - 145 + k * 56}" y="${TRAY + 51}" text-anchor="middle" font-size="26" font-weight="800" fill="${INK}">1</text>`
        : `<rect x="${CX - 164 + k * 56}" y="${TRAY + 22}" width="40" height="40" rx="6" fill="${C_O}" stroke="${C_OB}" stroke-width="3"/>`;
      g += '</g>';
      }
      ctx.v.box.innerHTML = `<svg viewBox="0 ${Y0} ${W} ${H}" xmlns="${NS}" role="img" aria-label="Balance: ${esc(termsTxt(s.S[0]))} and ${esc(termsTxt(s.S[1]))}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-tray], [data-o], [data-pan]',
    partLabel: (ctx, el) => el.dataset.tray ? 'Tap: add one' : el.dataset.o ? 'Tap: take it off' : 'The ' + SIDE[+el.dataset.pan] + ' pan',
    add(ctx, i) {
      const s = ctx.s;
      if (s.o[i] >= 20) return ctx.toast('That is a lot of cubes. Take some off.');
      ctx.act(() => { s.o[i]++; });
      if (val(s, 0) === val(s, 1)) ctx.toast('It balances!');
    },
    take(ctx, i) {
      const s = ctx.s; if (!s.o[i]) return;
      ctx.act(() => { s.o[i]--; });
      if (val(s, 0) === val(s, 1)) ctx.toast('It balances!');
    },
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = x => el.closest && el.closest(x);
      if (q('[data-tray]')) return def.add(ctx, addSide(s));
      const o = q('[data-o]'); if (o) return def.take(ctx, +o.dataset.o.split(':')[0]);
      const p = q('[data-pan]'); if (p && s.kind === 'full') { const i = +p.dataset.pan; if (s.side !== i) ctx.act(() => { s.side = i; }); }
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      window.AwsajW1.gestures(ctx, {
        grab: el => { if (el.closest && el.closest('[data-tray]')) return { tray: 1 }; const o = el.closest && el.closest('[data-o]'); return o ? { from: +o.dataset.o.split(':')[0] } : null; },
        over: (ref, p) => p[1] > TRAY - 20 ? (ref.from != null ? { text: 'Take it off', go: true } : null) : { text: `Put it on the ${p[0] > CX ? 'right' : 'left'}`, go: true },
        drop: (ref, p) => {
          const s = ctx.s;
          if (p[1] > TRAY - 20) { if (ref.from == null) return ctx.draw(); return def.take(ctx, ref.from); }
          const to = p[0] > CX ? 1 : 0;
          if (ref.from === to) return ctx.draw();
          if (s.kind !== 'full' && to !== addSide(s)) { ctx.toast(s.kind === 'pic' ? 'Put the cubes on the other side.' : 'Put the cubes on the ? side.'); return ctx.draw(); }
          if (ref.from != null) return ctx.act(() => { s.o[ref.from]--; s.o[to]++; });
          if (s.kind === 'full') s.side = to;
          def.add(ctx, to);
        },
        noRing: () => true,
      });
    },
    summary: ctx => ({ kind: ctx.s.kind, left: val(ctx.s, 0), right: val(ctx.s, 1), added: ctx.s.o.slice() }),
    help: [{ demo: 'tap', say: 'Tap the tray to add a cube. Tap a cube to take it off.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Say "=" as "is the same as".', 'Ask "Which side is heavier? How many more cubes make it level?"'],
    coach: [HELPBTN],
    parse, plan,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { equationbalance: ['⚖️ Equation balance', c => TK.open('equationbalance', c)] });
})();
