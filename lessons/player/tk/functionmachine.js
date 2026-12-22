/* Kit tool: function machine. Key and set-up keys as before: { k: 'functionmachine', input: 4 | "?", rules: ["× 3", "+ 2"] | "?"
   (or rule), output: "?" | 14, answer, answers }. A given In or Out that is the problem's answer loads as "?".
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a "?" (In, Out or a hidden rule) to show it; tap a box or a
   machine to pick it. Drag the In number into a machine = it comes out (Out shows); drag Out into a machine = run it
   backwards (In shows). Under the picture, for the picked part: In − / + (Out becomes a "?"), Out − / + (In becomes a "?"),
   or the machine's rule (+ − × ÷ and its number − / +), and Hide (?) / Show. Behind the gear: Machines − / + (1 to 3),
   Hide every rule / Show every rule. No readings: In, the rules and Out are on the picture. Show steps: each machine in
   turn (forwards, or backwards with the inverse), then the "?". */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W2 = window.AwsajW2, W4 = window.AwsajW4; if (!TK || !W1 || !W2 || !W4) return;
  const { num, NS, P2S, R2S, elC, HELPBTN, size, fmt } = TK.util;
  /* laid out for its room (fluid): one row (In, the machines, Out), or, when that draws bigger, Out under the last machine
     (s._L); the boxes grow taller to fill a taller room (s._bh, the In / Out box height; a machine is 28 taller) */
  const BW = 150, AG = 64, LT = 46, AV = 60, BH0 = 112;
  const geo = s => {
    const n = s.rules.length, L = !!s._L, BH = s._bh || BH0, MH = BH + 28, cy = LT + MH / 2;
    const MW = L ? (n > 2 ? 170 : 220) : Math.min(230, (900 - 2 * BW - 40 - (n + 1) * AG) / n), mx = i => 20 + BW + AG + i * (MW + AG);
    if (!L) { const ox = 20 + BW + n * MW + (n + 1) * AG; return { n, L, BH, MH, cy, MW, mx, ox, oy: cy, W: ox + BW + 20, H: cy + MH / 2 + 10 }; }
    const ox = mx(n - 1) + MW / 2 - BW / 2, oy = cy + MH / 2 + AV + BH / 2;
    return { n, L, BH, MH, cy, MW, mx, ox, oy, W: mx(n - 1) + MW + 20, H: oy + BH / 2 + 10 };
  };
  function vals(s) {
    const rq = s.rules.map(W4.isQ), iq = W4.isQ(s.inp), oq = s.out == null || s.out === '' || W4.isQ(s.out);
    const ops = s.rules.map(r => W4.isQ(r) ? null : W4.parseRule(r)), all = ops.every(Boolean) ? [].concat(...ops) : null;
    const nq = (iq ? 1 : 0) + (oq ? 1 : 0) + rq.filter(Boolean).length;
    const ans = (i, v) => Array.isArray(s.answers) && s.answers.length && nq === 1 ? s.answers.join(' or ') : s.answer != null && nq === 1 ? String(s.answer) : Array.isArray(s.answers) && s.answers[i] != null ? String(s.answers[i]) : v;
    const iv = num(s.inp, NaN), ov = num(s.out, NaN);
    const inV = iq ? ans(0, all && Number.isFinite(ov) ? fmt(W4.r3(W4.applyRule(W4.inverse(all), ov))) : '?') : String(s.inp);
    const outV = oq ? ans(0, all && Number.isFinite(iv) ? fmt(W4.r3(W4.applyRule(all, iv))) : '?') : String(s.out);
    const rV = s.rules.map((r, i) => rq[i] ? ans(i, '?') : (ops[i].length ? W4.opTxt(ops[i]) : String(r)));
    return { iq, oq, rq, inV, outV, rV };
  }
  const hidR = (s, i) => W4.isQ(s.rules[i]) || !!s.hr[i];
  const OPS = [['+', '+'], ['−', '−'], ['×', '×'], ['÷', '÷']];
  const opOf = r => { const o = W4.isQ(r) ? [] : W4.parseRule(r); return o.length === 1 ? [o[0][0] === '-' ? '−' : o[0][0] === '*' ? '×' : o[0][0] === '/' ? '÷' : o[0][0], o[0][1]] : null; };
  const N = v => { const x = num(v, NaN); return Number.isFinite(x) ? x : null; };
  /* ------------------------------------------------------------- Show me, for this tool and the rule table: window.AwsajRule = { plan(N, I), draw(ctx, D) }
     N: { ops: [['×', 3], ...] or null, ins: [n or '?'], outs: [n or '?'], hide }. Kinds: apply, backwards, table, find the rule, scale, times (two patterns),
     pattern (count on by the rule), weeks, formula, equation, same output.
     dm: { k: 'm', rows: [{ in, ms, out, calc, inv, on }] } | { k: 't', la, cap, ins, outs, op, hi, up } | { k: 'q', s, n, op, arcs, lab, hi }, each with res */
  const SM = window.AwsajSM, INK = '#22303c', BLUE = '#1857b8', OR = '#d9731a', GO = '#d4a514', esc = TK.util.esc;
  let NOW = null; const els = q => NOW ? [...NOW.querySelectorAll(q)] : [], tw = (t, z) => String(t).length * z * 0.57, TX = (x, y, t, z, c, w) => { z = w ? Math.min(z, w / Math.max(1, tw(t, 1))) : z; return `<text x="${x}" y="${y}" font-size="${z}" font-weight="800" fill="${c || INK}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text>`; };
  const BOX = (x, y, w, h, f, c, r, d) => `<rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="${r == null ? 14 : r}" fill="${f}" stroke="${c}" stroke-width="5"${d ? ' stroke-dasharray="12 9"' : ''}/>`;
  const AR = (x1, y1, x2, y2, c, at) => { const L = Math.hypot(x2 - x1, y2 - y1), u = (x2 - x1) / L, v = (y2 - y1) / L, k = Math.min(18, L * .55); return `<g ${at || ''}><path d="M${x1} ${y1}L${x2 - u * k * .8} ${y2 - v * k * .8}" stroke="${c}" stroke-width="7" fill="none"/><path d="M${x2} ${y2}L${x2 - u * k - v * k * .7} ${y2 - v * k + u * k * .7}L${x2 - u * k + v * k * .7} ${y2 - v * k - u * k * .7}Z" fill="${c}"/></g>`; };
  function drawRule(ctx, D) {
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, on = rm.w > 40 && rm.h > 40, W = 900, fz = on ? Math.max(27, Math.min(44, 17.5 * W / rm.w)) : 28, g = [],
      // the least height that keeps every row readable; in a very low room the result strip goes (the equation on top says it)
      low = D.k === 'm' ? (R => { const b = R.some(r => r.inv); return (R.length > 2 ? fz * 1.05 : 0) + R.length * (fz * (R.length > 2 ? 2.2 : 2.9) + (b ? 48 : 0) + fz * (b ? 3.8 : 1.9)); })(D.rows) : D.k === 't' ? fz * ((D.cap && D.cap.some(Boolean) ? 1.5 : 0) + (/, /.test(D.op) ? 3.3 : 2.2) + 3.8) + 16 : 0, H0 = on ? Math.min(1000, W * rm.h / rm.w) : 560, rh = H0 - fz * 2.3 < low ? 0 : fz * 2.3, H = Math.max(rh ? 360 : 240, low, H0);
    const cell = (x, y, w, h, v, st, at) => `<g ${at || ''}>${BOX(x, y, w, h, st === 'y' ? '#fff3c4' : st === 'g' ? '#f4f6f8' : '#fff', st === 'q' || st === 'a' ? BLUE : st === 'y' ? GO : INK, 12, v === '?')}${TX(x, y + 2, v, fz * 1.75, st === 'q' || st === 'a' ? BLUE : INK, w - 18)}</g>`;
    if (D.k === 'm') {
      const R = D.rows, n = Math.max(...R.map(r => r.ms.length)), bw = n > 2 ? 140 : R.some(r => tw(r.out, fz * 1.75) > 150) ? 210 : 170, gp = n > 2 ? 34 : 48, mw = Math.min(230, (W - 24 - 2 * bw - (n + 1) * gp) / n), back = R.some(r => r.inv), lb = fz * 1.05, few = R.length < 3, t0 = few ? 0 : lb, lt = few ? lb : lb * .4, h = (H - rh - t0) / R.length, bh = Math.min(150, h * (back ? .32 : .5), (h - lt - lb * 1.7 - (back ? gp : 0)) / (back ? 2 : 1));
      R.forEach((r, k) => {
        const m = r.ms.length, x0 = (W - (2 * bw + m * mw + (m + 1) * gp)) / 2, used = lt + bh + (back ? bh + gp + lb * 1.7 : lb * 1.7), cy = t0 + k * h + (h - used) / 2 + lt + bh / 2, mx = i => x0 + bw + gp + i * (mw + gp) + mw / 2, ix = x0 + bw / 2, ox = x0 + bw * 1.5 + m * mw + (m + 1) * gp;
        if (few || !k) g.push(TX(ix, cy - bh / 2 - lb * .7, 'Input', lb), TX(ox, cy - bh / 2 - lb * .7, 'Output', lb));
        g.push(cell(ix, cy, bw, bh, r.in, r.back ? (r.in === '?' ? 'q' : 'a') : 'y', `data-in="${k}"`), cell(ox, cy, bw, bh, r.out, r.back ? 'y' : r.out === '?' ? 'q' : 'a', `data-out="${k}"`));
        r.ms.forEach((t, i) => { const x = mx(i), hi = (r.on || []).includes(i), by = cy + bh + gp; g.push(AR(x - mw / 2 - gp + 5, cy, x - mw / 2 - 4, cy, INK), `<g data-m="${k}-${i}">${BOX(x, cy, mw, bh, hi && !r.inv ? '#ffd9b8' : '#fff', OR, 26)}${TX(x, cy + 2, t, fz * 1.75, INK, mw - 24)}</g>`);
          if (r.inv && r.inv[i]) g.push(AR(x, cy + bh / 2 + 4, x, by - bh / 2 - 4, OR, `data-ar="${i}"`), `<g data-inv="${i}">${BOX(x, by, mw, bh, hi ? '#ffd9b8' : '#fff', OR, 26)}${TX(x, by + 2, r.inv[i], fz * 1.75, INK, mw - 24)}</g>`);
          if (r.calc && r.calc[i]) g.push(`<g data-calc="${k}-${i}">${TX(x, (back ? by : cy) + bh / 2 + lb * 1.05, r.calc[i], fz * 1.3, INK, mw + gp + 14)}</g>`); });
        g.push(AR(ox - bw / 2 - gp + 5, cy, ox - bw / 2 - 4, cy, INK));
      });
    } else if (D.k === 't') {
      const n = D.ins.length, ol = D.op.split(', '), cap = D.cap && D.cap.some(Boolean), lw = Math.min(210, Math.max(...D.la.map(t => tw(t, fz * 1.15)), ...ol.map(t => tw(t, fz * 1.2))) + 34), cw = Math.min(190, (W - 16 - lw) / n), top = cap ? fz * 1.5 : 4, md = fz * (ol.length > 1 ? 3.3 : 2.2), ch = Math.min(150, (H - rh - top - md - 16) / 2), x0 = (W - lw - n * cw) / 2, y1 = (H - rh - top - md - 2 * ch) / 2 + top + ch / 2, y2 = y1 + ch + md, X = i => x0 + lw + (i + .5) * cw;
      g.push(TX(x0 + lw / 2, y1, D.la[0], fz * 1.15, INK, lw - 12), TX(x0 + lw / 2, y2, D.la[1], fz * 1.15, INK, lw - 12), `<g data-op="1">${BOX(x0 + lw / 2, (y1 + y2) / 2, Math.min(lw - 6, Math.max(...ol.map(t => tw(t, fz * 1.2))) + 26), md * .84, D.op === '?' ? '#fff' : '#ffd9b8', OR, 12)}${ol.map((t, i) => TX(x0 + lw / 2, (y1 + y2) / 2 + 1 + (i - (ol.length - 1) / 2) * fz * 1.3, t, fz * 1.2, INK, lw - 22)).join('')}</g>`);
      D.ins.forEach((v, i) => { const hi = (D.hi || []).includes(i), x = X(i), sh = (D.ar || []).includes(i), up = (D.up || []).includes(i); if (cap && D.cap[i]) g.push(TX(x, y1 - ch / 2 - fz * .75, D.cap[i], fz, INK, cw - 6));
        g.push(cell(x, y1, cw - 10, ch, v, v === '?' ? 'q' : D.ni && D.ni.includes(i) ? 'a' : hi ? 'y' : '', `data-ci="${i}"`), cell(x, y2, cw - 10, ch, D.outs[i], D.outs[i] === '?' ? 'q' : D.no && D.no.includes(i) ? 'a' : hi ? 'y' : '', `data-co="${i}"`)); if (sh || hi) g.push(up ? AR(x, y2 - ch / 2 - 5, x, y1 + ch / 2 + 5, OR, `data-ar="${i}"`) : AR(x, y1 + ch / 2 + 5, x, y2 - ch / 2 - 5, OR, `data-ar="${i}"`)); });
    } else {
      const n = D.s.length, two = n > 7, p = two ? Math.ceil(n / 2) : n, bw = Math.min(150, (W - 16) / p), rows = two ? 2 : 1, ah = fz * 2.5, lh = D.lab ? fz * 1.4 : 0, bh = Math.min(120, bw * .8, (H - rh) / rows - ah - lh - 8), rowH = ah + bh + lh + 8, y0 = (H - rh - rows * rowH) / 2, X = i => (W - bw * p) / 2 + (i % p + .5) * bw, Y = i => y0 + Math.floor(i / p) * rowH + ah + bh / 2;
      D.s.forEach((v, i) => { const hi = (D.hi || []).includes(i); g.push(cell(X(i), Y(i), bw - 14, bh, v, v === '?' ? 'q' : i >= D.n || (D.new || []).includes(i) ? 'a' : hi ? 'y' : '', `data-b="${i}"`)); if (D.lab) g.push(TX(X(i), Y(i) + bh / 2 + fz * .8, D.lab[i], fz, INK, bw - 4));
        if (i && (D.arcs || []).includes(i)) { const same = i % p, a = same ? X(i - 1) : X(i) - bw * .75, b = X(i), y = Y(i) - bh / 2 - 6; g.push(`<path data-arc="${i}" d="M${a + 6} ${y}Q${(a + b) / 2} ${y - ah * .85} ${b - 6} ${y}" fill="none" stroke="${OR}" stroke-width="6"/><g data-al="${i}">${TX((a + b) / 2, y - ah * .68, D.op, fz * 1.05, INK, bw)}</g>`); } });
    }
    if (D.res && rh) { const z = Math.min(fz * 1.45, (W - 60) / Math.max(1, tw(D.res, 1))), bw = Math.min(W - 16, tw(D.res, z) + 56); g.push(`<g data-res="1"><rect x="${W / 2 - bw / 2}" y="${H - rh + 6}" width="${bw}" height="${rh - 14}" rx="16" fill="#fff" stroke="${BLUE}" stroke-width="5"/>${TX(W / 2, H - rh / 2 + 1, D.res, z, BLUE)}</g>`); }
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Rule">${g.join('')}</svg>`; NOW = ctx.v.box.querySelector('svg'); size(ctx, W, H);
  }
  let MON = false; const C = x => typeof x !== 'number' ? String(x) : (MON && x % 1 && same(x, Math.round(x * 100) / 100) ? x.toFixed(2) : fmt(W4.r3(x))).replace(/^(-?\d+)/, m => m.replace(/\B(?=(\d{3})+$)/g, ',')), app = (ops, x) => W4.r3(W4.applyRule(ops, x)), S1 = o => o === '-' ? '−' : o, OP = o => `${S1(o[0])} ${C(o[1])}`, OPS2 = ops => ops.map(OP).join(', '), same = (a, b) => Math.abs(a - b) < 1e-6, eqn = (x, o) => `${C(x)} ${OP(o)} = ${C(app([o], x))}`;
  const VERB = o => ({ '+': 'add ', '-': 'subtract ', '×': 'multiply by ', '÷': 'divide by ' })[o[0]] + C(o[1]), UND = { '+': 'Subtract undoes add.', '-': 'Add undoes subtract.', '×': 'Divide undoes multiply.', '÷': 'Multiply undoes divide.' }, CAP = t => t.charAt(0).toUpperCase() + t.slice(1), EQT = (t, v, d) => `${TK.EQ.op(t)}${TK.EQ.op('=')}${TK.EQ.a(v, d)}`;
  const sym = (ops, L) => { let t = L; ops.forEach(([o, n]) => { t = o === '×' ? (/ /.test(t) ? `${C(n)}(${t})` : /^\d/.test(t) ? `${C(n)} × ${t}` : C(n) + t) : `${t} ${S1(o)} ${C(n)}`; }); return t; };
  const chain = (ops, x) => { const out = []; ops.forEach(o => { out.push(eqn(x, o)); x = app([o], x); }); return out.join(', then '); };
  /* the table glued into the words ("In2468Out79"): its columns, read with the rule; A: what the answer names */
  function tableOf(T, ops, ok) {
    const m = /(In(?:put)?|[A-Z][a-z]+)((?:QR ?)?\d[\d]*)(Out(?:put)?|[A-Z][a-z]+)((?:(?:QR ?)?\d+)*)/.exec(T); if (!m || !ops || !ops.length || /Term|Step|Input|Column/.test(m[1]) && !/^Input$/.test(m[1])) return null; if (/^Out/.test(m[1])) return null; const a = m[2].replace(/\D/g, ''), b = m[4].replace(/\D/g, ''), inv = W4.inverse(ops); let best = null;
    const go = (i, j, L) => { if (best || L.length > 5) return; if (i === a.length && j === b.length) { if (L.length > 1) best = L; return; }
      for (let k = 1; k <= 3 && i + k <= a.length; k++) { const x = +a.slice(i, i + k); if (a[i] === '0' && k > 1 || L.length && L[L.length - 1].gi && x === L[L.length - 1].i) break; const y = app(ops, x), t = String(y); if (b.startsWith(t, j)) go(i + k, j + t.length, L.concat({ i: x, o: y, gi: 1, go: 1 })); if (best) return; if (ok(y)) go(i + k, j, L.concat({ i: x, o: y, gi: 1 })); if (best) return; }
      for (let k = 1; k <= 3 && j + k <= b.length; k++) { const y = +b.slice(j, j + k), x = app(inv, y); if (ok(x)) go(i, j + k, L.concat({ i: x, o: y, go: 1 })); if (best) return; } };
    go(0, 0, []); return best && { cols: best, la: [m[1], m[3]] };
  }
  function planRule(N, I) {
    if (!I.claim) { const m = /([A-Z][a-z]+) says,?:? ?[“"]([^”"]+)[”"]/.exec(I.text) || /([A-Z][a-z]+) says (the rule is [^.]+)\./.exec(I.text); if (m) I = Object.assign({}, I, { claim: { who: m[1], say: m[2] } }); }
    const T = I.text, Q = I.low, A = I.answer, howT = I.how.join(' ; '), An = I.exact ? I.ans : I.ans.concat(TK.numsIn(howT), TK.numsIn(howT.replace(/(\d)\.(?=\d)/g, '$1. '))), ok = v => typeof v === 'number' && An.some(a => same(a, v)), { y, o, g, a } = SM, st = [], cur = {}; MON = /QR/.test(T); let ops = N.ops && N.ops.length ? N.ops : null;
    const has = v => { const t = C(v).replace(/,/g, ''); return new RegExp('(^|[^\\d.])' + t.replace('.', '\\.') + (t.includes('.') ? '0*' : '') + '(?![\\d]|\\.\\d)').test(T.replace(/(\d),(?=\d{3})/g, '$1')); }, push = (say, d, mo) => { const D = JSON.parse(JSON.stringify(Object.assign(cur, d))); st.push({ say, run: S => { S.dm = JSON.parse(JSON.stringify(D)); }, mo }); };
    const vs = ((I.exact ? A : A + ' ' + howT.replace(/true or false/gi, '')).match(/\b(true|false|yes|no)\b/gi) || []), asks = /true.{0,30}false|yes.{0,12}no\b/i.test(T), V = asks && vs.length ? CAP(vs[0].toLowerCase()) : null, many = asks && (T.match(/True\s*False/g) || []).length > 1 || vs.length > 2 && new Set(vs.map(x => x.toLowerCase())).size > 1; if (many) return null;
    const fin = (kind, l, v) => ({ kind, eq: d => EQT(l, v, d), steps: st }), end = (say, why, echo, d, mo) => push(say + SM.end(why, echo), d, q => { if (mo) mo(q); q.fade(els('[data-res]')); }), optL = I.exact && /^[a-f]\)/.test(A) ? A.match(/\b[a-f](?=\))/g) : null, opt = optL && optL[0], cir = opt ? ` Circle ${optL.map(a).join(' and ')}.` : '', optOK = v => !opt || I.opts.some(z => z.id.toLowerCase() === opt && TK.numsIn(z.t).some(n => same(n, v)));
    // is what somebody says right? '' when nobody asks; null when the numbers do not agree with the answer
    const says = v => { if (!V) return ''; const n = I.claim && TK.numsIn(I.claim.say), L = n && n.length ? n[n.length - 1] : /= (\d[\d,]*)\. circle/.test(Q) ? +/= (\d[\d,]*)\. circle/.exec(Q)[1].replace(/,/g, '') : null; if (L != null) { if (/true|yes/i.test(V) !== (typeof v === 'number' && same(L, v))) return null; } else return null; return ` So it is ${a(V)}.`; };
    const FL = t => t.replace(/\s/g, '').replace(/−/g, '-'), LET = ops && ('abcdefghijklmnopqrstuvwxyz'.split('').find(c => new RegExp('(^|[^\\d])' + FL(sym(ops, c)).replace(/[+()\-]/g, '\\$&') + '(?![\\d])').test(FL(T.replace(/([.=])/g, ' $1 ')))) || (/(?:number, |what is |find |solve )([a-z])\b(?! when)/.exec(T) || [])[1]) || null;

    /* 2 machines: the same output? */
    const two = [...T.matchAll(/Input(\d+)((?:[×÷+−] ?\d+)+)Output/g)].map(m => ({ x: +m[1], ops: W4.parseRule(m[2]) })); if (two.length === 2 && two.every(t => t.ops.length) && V) {
      const v = two.map(t => app(t.ops, t.x)), yes = same(v[0], v[1]); if (yes !== /yes|true/i.test(V) || !v.every(ok)) return null; const mk = (k, d) => ({ in: C(two[k].x), ms: two[k].ops.map(OP), out: d ? C(v[k]) : '?', calc: d ? two[k].ops.map((q, i) => eqn(app(two[k].ops.slice(0, i), two[k].x), q)) : [], on: d === 1 ? two[k].ops.map((q, i) => i) : [] });
      push(`Both machines start with ${y(C(two[0].x))}. Do the first machine, then the next one.`, { k: 'm', rows: [mk(0), mk(1)] }, q => q.appear(els('[data-in]'), { gap: 400 })); [0, 1].forEach(k => push(`${k ? 'Bottom' : 'Top'}: ${chain(two[k].ops, two[k].x)}. The output is ${(k ? g : o)(C(v[k]))}.`, { rows: [mk(0, k ? 2 : 1), mk(1, k ? 1 : 0)] }, q => { two[k].ops.forEach((z, i) => { q.ring(els(`[data-m="${k}-${i}"]`)); q.appear(els(`[data-calc="${k}-${i}"]`)); }); q.appear(els(`[data-out="${k}"]`)); }));
      const oneX = yes && two[0].ops.every(z => z[0] === '×') ? two[0].ops.reduce((p, z) => p * z[1], 1) : 0; end(`${C(v[0])} and ${C(v[1])} are ${yes ? 'the same' : 'different'}. The answer is ${a(V)}.${oneX ? ` One step: ${a('× ' + C(oneX))}.` : ''}`, oneX ? `Both machines multiply by ${C(oneX)}.` : yes ? 'Both machines end on the same number.' : 'A different order can change the output.', yes ? 'The outputs are <b>the same</b>.' : 'The outputs are <b>different</b>.', { rows: [mk(0, 2), mk(1, 2)], res: `${C(v[0])} and ${C(v[1])}: ${yes ? 'the same' : 'different'}` }, q => q.ring(els('[data-out]'))); return fin('same output', 'Same?', V);
    }
    /* one step for 2 steps */
    const pr = [...T.matchAll(/([×÷+−] ?\d+) then ([×÷+−] ?\d+) =/g)].map(m => W4.parseRule(m[1] + ' ' + m[2])); if (pr.length > 1 && /one step/.test(Q)) {
      const one = pr.map(p => { const [[o1, n1], [o2, n2]] = p, m1 = /[×÷]/.test(o1), m2 = /[×÷]/.test(o2); if (m1 !== m2) return null; if (m1) { const f = (o1 === '×' ? n1 : 1 / n1) * (o2 === '×' ? n2 : 1 / n2); return f >= 1 ? ['×', W4.r3(f)] : ['÷', W4.r3(1 / f)]; } const d = (o1 === '+' ? n1 : -n1) + (o2 === '+' ? n2 : -n2); return d >= 0 ? ['+', d] : ['-', -d]; }); if (one.some(z => !z || !A.includes(OP(z))) || pr.length > 4) return null; const x = 4, row = (p, i, d) => ({ in: C(x), ms: p.map(OP), out: d ? C(app(p, x)) : '?', calc: d ? p.map((z, j) => eqn(app(p.slice(0, j), x), z)) : [] });
      push(`Pick an easy input: ${y('4')}. See what each machine does.`, { k: 'm', rows: pr.map((p, i) => row(p, i)) }, q => q.appear(els('[data-in]'), { gap: 300 })); pr.forEach((p, i) => { const last = i === pr.length - 1, say = `${C(x)} goes to ${C(app(p, x))}. ${C(x)} ${OP(one[i])} = ${C(app(p, x))}, so one step is ${last ? a(OP(one[i])) : o(OP(one[i]))}.`, d = { rows: pr.map((r, j) => row(r, j, j <= i)) }, mo = q => { q.appear(els(`[data-calc^="${i}-"]`), { gap: 350 }); q.appear(els(`[data-out="${i}"]`)); }; if (last) end(say, 'One step gives the same output.', `<b>${one.map(OP).join('</b>, <b>')}</b>.`, Object.assign(d, { res: 'One step: ' + one.map(OP).join(';  ') }), mo); else push(say, d, mo); }); return fin('one step', 'One step', one.map(OP).join('; '));
    }

    /* weeks and days: count in 7s */
    if (/weeks/.test(Q) && ops && ops.length === 1 && ops[0][1] === 7) {
      const D = +(/(\d+) days/.exec(Q) || [])[1], k = Math.floor(D / 7), r = D % 7; if (!D || k < 2 || k > 9 || !(ok(k) && (!r || ok(r)) || !I.exact && /by 7/.test(howT))) return null; const S = Array.from({ length: k }, (_, i) => C(7 * (i + 1))), lab = S.map((_, i) => `${i + 1}`), res = `${k} weeks${r ? ` and ${r} days` : ''}`; if (V && I.claim && /true|yes/i.test(V)) return null;
      const h = Math.ceil(k / 2); push(`1 week has ${y('7')} days. Count in 7s to get close to ${y(C(D))}.`, { k: 'q', s: S.map((x, i) => i ? '?' : x), n: 1, op: '+ 7', lab, arcs: [], hi: [0] }, q => q.ring(els('[data-b="0"]'))); push(`${S.slice(0, h).join(', ')} ...`, { s: S.map((x, i) => i < h ? x : '?'), arcs: S.map((_, i) => i).slice(1, h) }, q => S.slice(1, h).forEach((_, i) => { q.draw(els(`[data-arc="${i + 1}"]`)); q.appear(els(`[data-b="${i + 1}"]`)); }));
      push(`${S.slice(h).join(', ')}. That is ${o(k + ' weeks')}. One more 7 is too many.`, { s: S, arcs: S.map((_, i) => i).slice(1) }, q => S.slice(h).forEach((_, i) => { q.draw(els(`[data-arc="${h + i}"]`)); q.appear(els(`[data-b="${h + i}"]`)); }));
      end(`${C(D)} − ${7 * k} = ${r}. So ${C(D)} days = ${a(res)}.${V ? ` The answer is ${a(V)}.` : ''}`, 'The days left over are less than 1 week.', `<b>${res}</b>.`, { res: `${C(D)} days = ${res}`, hi: [k - 1] }, q => q.ring(els(`[data-b="${k - 1}"]`))); return fin('weeks', C(D) + ' days', res);
    }
    /* a pattern: count on by the rule. The outs are the next numbers, or the squares of step 1, 2, 3 ... */
    const num1 = v => typeof v === 'number', shapes = /step/.test(Q) && ops && N.ins.length > 2 && N.ins.every((v, i) => v === i + 1) && /square|circle|dots?\b/.test(Q), S0 = shapes ? N.ins.map(v => app(ops, v)) : ops && ops.length === 1 && N.outs.length && N.ins.every(num1) && N.ins.every((v, i) => i === N.ins.length - 1 || same(app(ops, v), N.ins[i + 1])) && N.ins.length > 1 && !N.hide && (N.outs.some(v => num1(v)) || N.ins.length > 2 && /each time/.test(Q) && same(app(ops, N.ins[0]), N.ins[1])) ? N.ins.concat(app(ops, N.ins[N.ins.length - 1])) : null;
    if (S0 && !/round/.test(Q)) {
      let S = S0.slice(); const d = shapes ? W4.r3(S[1] - S[0]) : 0, op = shapes ? ['+', d] : ops[0]; if (shapes && S.some((v, i) => i && !same(v - S[i - 1], d))) return null; const dig = T.replace(/,/g, ''), ex = T.replace(/(\d),(?=\d{3})/g, '$1'); if (!shapes && !/multiples/.test(Q) && !has(S[0]) && !new RegExp('(^|[^\\d])' + S.slice(0, 2).join('')).test(dig)) { const j = S.findIndex(v => has(v)); if (j > 0) S = S.slice(j); }
      const list = [S.map(C).join('').replace(/,/g, '')]; let n = 0; for (let k = S.length; k > 1 && !n; k--) if (new RegExp('(^|[^\\d])' + S.slice(0, k).join('') + '(?!\\d)').test(dig) || ex.includes(S.slice(0, k).join(', '))) n = k; void list; if (!n) { const j = S.findIndex(v => has(v)); n = 1; void j; }
      const between = /between (\d+) and (\d+)/.exec(Q), tgt = +(/(?:will|exactly|have) (?:qr )?(\d+)/.exec(Q) || [])[1] || null, wst = +(/which step has (\d+)/.exec(Q) || [])[1] || null, stepN = shapes && +(/(?:in|draw|does|how many (?:squares )?in) step (\d+)|step (\d+) has ___|step (\d+) has squares/.exec(Q) || []).slice(1).find(Boolean) || 0;
      while (shapes && S.length < Math.min(9, stepN || 0)) S.push(S[S.length - 1] + d); if (wst) while (S.length < 9 && S[S.length - 1] < wst) S.push(S[S.length - 1] + d); if (tgt && !/find/.test(Q)) while (S.length < 10 && (op[0] === '+' && S[S.length - 1] < tgt)) S.push(app([op], S[S.length - 1]));
      // the terms in the middle that the problem leaves out ("48, 45, __, 39")
      const given = S.map((v, i) => i < n || I.exact && !ok(v) && dig.includes(String(v)) && i < S.length - 1); let e = -1; S.forEach((v, i) => { if (!given[i] && (ok(v) || !A)) e = i; }); if (wst) e = S.indexOf(wst); if (tgt && V) e = S.findIndex(v => op[0] === '+' ? v >= tgt : v <= tgt); if (stepN && S[stepN - 1] != null && ok(S[stepN - 1])) e = stepN - 1; if (!A && !howT) e = n; if (e < n && !(e >= 0 && !given[e]) || e < 1) return null; S = S.slice(0, e + 1); const giv = given.slice(0, e + 1), ask = S.map((_, i) => i).filter(i => !giv[i]); if (!ask.length || S.length > 10 || (I.exact && !tgt && !wst && !ask.every(i => ok(S[i])) && !(stepN || opt || ok(S[e])))) return null;
      const lab = shapes ? S.map((_, i) => (S.length > 6 ? '' : 'Step ') + (i + 1)) : /(\d)(st|nd|rd|th) number/.test(Q) ? S.map((_, i) => `${i + 1}`) : null, OPt = OP(op), rn = /find the (rule|pattern)|find the missing|the rule is\s*$/.test(Q), told = /add|subtract|multiply|count (on|back) in|each time/.test(Q.replace(/\(.*?\)/g, '')) && !rn, G = giv.map((q, i) => q ? i : -1).filter(i => i >= 0), show = L => S.map((v, i) => L.includes(i) ? C(v) : '?'); let sh = G.slice();
      const adj = G.filter(i => G.includes(i + 1)); push(told || !adj.length ? `${shapes ? 'Step 1 has' : 'Start with'} ${y(C(S[0]))}. The rule is ${o(VERB(op))}.` : `Look at the jumps. ${adj.slice(0, 2).map(i => `${C(S[i])} to ${C(S[i + 1])} is ${OPt}`).join('. ')}. The rule is ${o(VERB(op))}.`, { k: 'q', s: show(sh), n: 99, op: OPt, lab, arcs: adj.map(i => i + 1), hi: G }, q => { q.appear(G.map(i => els(`[data-b="${i}"]`)[0]), { gap: 220 }); q.draw(els('[data-arc]'), { gap: 300 }); });
      const mx = 4, per = Math.ceil(ask.length / mx), ch = []; for (let i = 0; i < ask.length; i += per) ch.push(ask.slice(i, i + per)); const vals = ask.map(i => C(S[i]));
      let label = shapes ? (wst ? 'Step' : ask.length === 1 || stepN ? `Step ${e + 1}` : 'Squares') : ask.length > 1 ? 'Numbers' : 'Next', val = shapes && wst ? String(e + 1) : ask.length === 1 || stepN || lab && opt ? C(S[e]) : vals.join(', '), extra = ''; if (between) label = 'Multiples'; if (lab && opt && !shapes) label = `Number ${e + 1}`; if (/perimeter/.test(Q)) { label = 'Perimeter'; val = C(S[e]); extra = ` The perimeter is ${a(val)}.`; } if (rn) extra = ` The rule is ${a(VERB(op))}.`; const nx0 = tgt && V ? S[e] : null;
      if (tgt && V) { const inn = same(S[e], tgt); if (inn !== /yes|true/i.test(V)) return null; extra = inn ? ` Yes, ${a(C(tgt))} is there.` : ` It jumps past ${C(tgt)}. The answer is ${a('No')}.`; label = `${C(tgt)}?`; val = V; } else if (V) return null; if (lab && !shapes && !opt) return null; if (wst) extra = ` It is ${a('step ' + (e + 1))}.`;
      if (shapes && !wst && (ask.length === 1 || stepN)) extra = ` Step ${e + 1} has ${a(C(S[e]))}.`; ch.forEach((L, k) => { const last = k === ch.length - 1; sh = sh.concat(L); const say = L.map(i => `${C(S[i - 1])} ${OPt} = ${last && !extra ? a(C(S[i])) : o(C(S[i]))}`).join(', ') + '.', dd = { s: show(sh), new: ask, arcs: [...new Set((cur.arcs || []).concat(L, L.map(i => i + 1).filter(i => giv[i])))], hi: [L[0] - 1] }, mo = q => L.forEach(i => { q.draw(els(`[data-arc="${i}"]`)); q.fade(els(`[data-al="${i}"]`), { with: true }); q.appear(els(`[data-b="${i}"]`)); });
        if (last) end(say + extra + cir, nx0 != null && !same(nx0, tgt) ? `${C(tgt)} is between ${C(S[e - 1])} and ${C(S[e])}.` : `We ${VERB(op)} each time.`, tgt && V ? `<b>${V}</b>. ${C(S[e - 1])}, then ${C(S[e])}.` : `The rule: <b>${VERB(op)}</b>.`, Object.assign(dd, { res: rn ? `Rule: ${VERB(op)}` : label === 'Step' ? `Step ${e + 1}` : `${label}${/\?$/.test(label) ? '' : ':'} ${val}` }), mo); else push(say, dd, mo); });
      return st.length > 6 ? null : fin('pattern', label === 'Step' ? 'Step number' : label, val);
    }

    /* a formula, an expression or an equation: the letter goes in the machine */
    const wantF = /write (a|the) (formula|equation)|new height|expression:|write an expression|formula for/.test(Q) || N.ins[0] !== '?' && /^[a-z]$/.test(String(N.ins[0])); if (wantF && ops && ops.length < 4 && !/circle the formula/.test(Q)) {
      const flat = t => t.replace(/\s/g, '').replace(/−/g, '-'), src = flat(I.exact ? A : A + ';' + howT), L = [/^[a-z]$/.test(String(N.ins[0])) ? N.ins[0] : '', ...(src.match(/[a-z]/g) || [])].filter(Boolean).find(c => src.includes(flat(sym(ops, c)).replace(/×/g, '')) || !I.exact && new RegExp('\\d×?' + c + '\\b').test(src)); if (!L || V) return null; const E = sym(ops, L), eqO = /equation/.test(Q) && num1(N.outs[0]) ? N.outs[0] : null, lhs = (/\b([a-z]) =\s*(?:qr)?\s*(?:$|[a-z] =)/.exec(Q) || /formula for (?:the )?[a-z ]*\(?([a-z])\)?\b/.exec(Q) || [])[1]; if (/equation/.test(Q) && eqO == null) return null; const full = eqO != null ? `${E} = ${C(eqO)}` : E;
      const wh = +(new RegExp(`when ${L} = (\\d+)`).exec(Q) || [])[1], solve = eqO != null && /solve|find [a-z]\b/.test(Q); if (!solve) {
        const mk = (k, z) => ({ in: L, ms: ops.map(OP), out: z ? E : '?', calc: ops.map((q, i) => i < k ? sym(ops.slice(0, i + 1), L) : ''), on: [k - 1] }); push(`We do not know the number. Use the letter ${y(L)}. Put it in the machine.`, { k: 'm', rows: [mk(0)] }, q => q.ring(els('[data-in]')));
        ops.forEach((q0, i) => { const last = i === ops.length - 1 && !wh, was = sym(ops.slice(0, i), L), now = sym(ops.slice(0, i + 1), L), say = `${CAP(VERB(q0))}. ${q0[0] === '×' ? `${C(q0[1])} times ${was} is ` : 'Now it is '}${last && eqO == null ? a(now) : o(now)}.`, d = { rows: [mk(i + 1, i === ops.length - 1)] }, mo = q => { q.ring(els(`[data-m="0-${i}"]`)); q.appear(els(`[data-calc="0-${i}"]`)); if (i === ops.length - 1) q.appear(els('[data-out]')); };
          if (last) end(say + (eqO != null ? ` The answer is ${C(eqO)}: ${a(full)}.` : lhs && lhs !== L ? ` So ${lhs} = ${a(E)}.` : ''), ops[0][0] === '×' ? `${C(ops[0][1])}${L} means ${C(ops[0][1])} times ${L}.` : `The letter ${L} stands for a number.`, `<b>${lhs && lhs !== L && eqO == null ? lhs + ' = ' : ''}${full}</b>.`, Object.assign(d, { res: (lhs && lhs !== L && eqO == null ? lhs + ' = ' : '') + full }), mo); else push(say, d, mo); });
        if (wh) { const v = app(ops, wh); if (!ok(v)) return null; end(`Now ${L} is ${y(C(wh))}: ${chain(ops, wh)}. So ${lhs || 'it'} = ${a(C(v))}.`, 'Put the number in place of the letter.', `<b>${lhs ? lhs + ' = ' : ''}${E}</b>, then <b>${C(v)}</b>.`, { rows: [{ in: C(wh), ms: ops.map(OP), out: C(v), calc: ops.map((z, i) => eqn(app(ops.slice(0, i), wh), z)), on: [] }], res: `${E} = ${C(v)}` }, q => { q.appear(els('[data-in]')); q.appear(els('[data-calc]'), { gap: 350 }); q.appear(els('[data-out]')); }); return fin('formula', lhs || 'Answer', `${E}; ${C(v)}`); }
        return fin('formula', eqO != null ? 'Equation' : lhs && lhs !== L ? lhs : /formula/.test(Q) ? 'Formula' : 'Expression', full); }
    }

    /* two patterns: each B term is ? times the A term */
    if (/times (the|its) |each (y|b term|a term|add)|compare (the )?(columns|a column)|times\s*$/.test(Q) && ops && ops.length === 1 && ops[0][0] === '×' && !/missing|corresponding term in/.test(Q) && !/^Add \d+:/.test(A) || /pairs? .*times/.test(Q) && ops) {
      const n = ops[0][1]; let L = N.ins.filter(v => num1(v) && v > 0); if (L.length < 3 && L.length) L = [1, 2, 3].map(k => k * L[0]); L = L.slice(0, 4); if (L.length < 2 || !(new RegExp(`\\b${n} times|times ${n}\\b|× ${n}\\b|${n} times`).test(A + ' ' + (I.exact ? '' : howT)))) return null; const add = +(/^Add (\d+)/.exec(A) || [])[1], xy = /each y|x and y|x:/.test(Q), la = xy ? ['x', 'y'] : ['A', 'B'], outs = L.map(v => v * n), last = +(/\((\d+), (\d+)\) on/.exec(Q) || [])[2] ? +(/\((\d+), (\d+)\) on/.exec(Q))[1] : 0; if (add) return null;
      const nmA = /each (add \d+) term is.*the (add \d+) term/.exec(SM.lower(A)) || /each (add \d+) term is.*the (add \d+) term/.exec(Q); let big = la[1], sm = la[0]; if (/each a term/.test(Q) && !xy) { big = 'A'; sm = 'B'; } if (nmA) { big = CAP(nmA[1]); sm = CAP(nmA[2]); if (+big.slice(4) < +sm.slice(4)) [big, sm] = [sm, big]; } if (/claim/.test('') || V && !xy && !/no|false/i.test(V)) return null;
      push(`Look down 1 column. ${sm} is ${y(C(L[0]))}. ${big} is ${y(C(outs[0]))}.`, { k: 't', la: [sm, big], ins: L.map(C), outs: outs.map(C), op: '?', hi: [0] }, q => { q.appear(els('[data-ci], [data-co]'), { gap: 90 }); q.ring(els('[data-ci="0"], [data-co="0"]')); }); push(`${C(L[0])} times what is ${C(outs[0])}? ${C(L[0])} × ${n} = ${o(C(outs[0]))}.`, { op: `× ${n}`, ar: [0] }, q => { q.draw(els('[data-ar="0"] path')); q.appear(els('[data-op]')); });
      push(`Check the other columns. ${L.slice(1).map(v => `${C(v)} × ${n} = ${C(v * n)}`).join(', ')}.`, { hi: L.map((_, i) => i).slice(1), ar: L.map((_, i) => i) }, q => L.slice(1).forEach((_, i) => { q.fade(els(`[data-ar="${i + 1}"]`)); q.ring(els(`[data-co="${i + 1}"]`)); }));
      end(`Each ${big} number is ${a(n + ' times')} the ${sm} number.${last ? ` ${C(last)} × ${n} = ${C(last * n)}.` : ''}${V ? ` The answer is ${a(V)}.` : ''}`, 'Every column has the same rule.', `<b>${big}</b> is <b>${n} times</b> ${sm}.`, { hi: [], res: `${big} = ${n} × ${sm}` }, q => q.ring(els('[data-op]'))); return fin('times', 'Rule', `× ${n}`);
    }

    const tb = tableOf(T, ops, ok), onlyQ = N.ins.length === 1 && N.ins[0] === '?';
    /* work backwards: the output is given, the input is not */
    if (!tb && ops && N.ins.length === 1) {
      let O = num1(N.outs[0]) ? N.outs[0] : null; if (O == null) { const m = /Output ?(\d[\d,.]*\d|\d)/i.exec(T) || /OUT ?(\d+)\s*$/.exec(T); if (m) O = +m[1].replace(/,/g, ''); } const x0 = N.ins[0]; if (!onlyQ && num1(x0) && !has(x0) && ok(x0) && O == null && has(app(ops, x0))) O = app(ops, x0);
      if ((onlyQ || O != null && num1(x0) && !has(x0)) && O != null) {
        const inv = W4.inverse(ops), x = app(inv, O); if (!ok(x) || V) return null; const m = ops.length, IV = inv.slice().reverse().map(OP), E = LET && !/output/i.test(Q) ? `${sym(ops, LET)} = ${C(O)}` : '', mid = []; let v = O; inv.forEach(z => { mid.unshift(eqn(v, z)); v = app([z], v); });
        const row = (k, z) => ({ back: 1, in: z ? C(x) : '?', ms: ops.map(OP), out: C(O), inv: IV.map((t, i) => i >= m - k ? t : ''), calc: mid.map((t, i) => i >= m - (z ? m : k - 1) ? t : ''), on: k ? [m - k] : [] }); push(E ? `Put the letter ${LET} in the machine: ${y(C(O))} comes out. Find ${LET}.` : `The output is ${y(C(O))}. We need the input. Start at the end and go back.`, { k: 'm', rows: [row(0)] }, q => q.ring(els('[data-out]')));
        if (m === 1) push(`The machine does ${OP(ops[0])}. To go back, do ${o(OP(inv[0]))}.`, { rows: [row(1)] }, q => { q.draw(els('[data-ar] path')); q.appear(els('[data-inv]')); }); v = O;
        inv.forEach((z, k) => { const nx = app([z], v), last = k === m - 1, i = m - 1 - k, r = last ? Object.assign(row(m, 1), { on: [0] }) : Object.assign(row(k + 1), { calc: mid.map((t, j) => j >= i ? t : '') }), say = `${m > 1 ? `Undo ${OP(ops[i])}: ` : ''}${C(v)} ${OP(z)} = ${last ? a(C(nx)) : o(C(nx))}.`, mo = q => { if (m > 1) { q.draw(els(`[data-ar="${i}"] path`)); q.appear(els(`[data-inv="${i}"]`)); } q.appear(els(`[data-calc="0-${i}"]`)); if (last) q.appear(els('[data-in]')); };
          if (last) end(`${say} ${E ? `${LET} = ${a(C(x))}` : `The input is ${a(C(x))}`}.${cir}`, m > 1 ? 'Undo the last machine first.' : UND[ops[0][0]], E ? `${LET} is <b>${C(x)}</b>.` : `Input <b>${C(x)}</b>, output <b>${C(O)}</b>.`, { rows: [r], res: `Check: ${C(x)} ${ops.map(OP).join(' ')} = ${C(O)}` }, mo); else push(say, { rows: [r] }, mo); v = nx; }); return fin('backwards', E ? LET : 'Input', C(x));
      }
      if (onlyQ) return null;
    }

    /* the columns: given or not */
    const strict = v => has(v) || new RegExp(`(^|\\D)${String(v).replace('.', '\\.')}`).test(T); let cols, la = ['In', 'Out'], said = /rule is,? "?(add|subtract|multiply|divide)|rule:\s*(add|sub|mult|div)/.test(Q) && !I.claim, addX = /^Add \d+:/.test(A), find = !said && !addX && (!ops || /find (the|each) rule(?! in an)|what is the rule|write the rule|missing function|rule: *(yes|$)/.test(Q) || N.hide);
    const clR = I.claim && W4.parseRule(SM.lower(I.claim.say).replace(/^.*rule is,? */, '').replace(/multiply by /, '× ').replace(/divide by /, '÷ ').replace(/add /, '+ ').replace(/subtract /, '- ').replace(/[^\d.×÷+ -]/g, '')), claimR = clR && clR.length === 1 && /rule is/i.test(I.claim.say) ? clR[0] : null; if (/another rule/.test(Q) || /who is correct|find every pair/.test(Q)) {
      const m = /Input(\d+)Output(\d+)/.exec(T), an = m && [['×', m[2] / m[1]], ['+', m[2] - m[1]], ['÷', m[1] / m[2]]].filter(z => z[1] > 0 && A.replace(/ /g, '').includes(OP(z).replace(/ /g, ''))), c1 = claimR; if (!/another rule/.test(Q) || !m || !c1 || !an.length || same(app([c1], +m[1]), +m[2]) !== true) return null; const z = an.find(k => k[0] !== c1[0]); if (!z) return null; const x = +m[1], v = +m[2], r = (o1, d) => ({ in: C(x), ms: [OP(o1)], out: C(v), calc: d ? [eqn(x, o1)] : [], on: d ? [0] : [] });
      push(`${y(C(x))} goes in. ${y(C(v))} comes out. Check ${OP(c1)}: ${o(eqn(x, c1))}. It works.`, { k: 'm', rows: [r(c1, 1)] }, q => { q.ring(els('[data-in]')); q.appear(els('[data-calc]')); }); end(`Now try to multiply. ${eqn(x, z)}. Another rule is ${a(OP(z))}.`, 'One pair can fit 2 rules.', `<b>${OP(z)}</b> works too.`, { rows: [r(c1, 1), r(z, 1)], res: `${OP(c1)} or ${OP(z)}` }, q => { q.fade(els('[data-m="1-0"], [data-in="1"], [data-out="1"]')); q.appear(els('[data-calc="1-0"]')); }); return fin('another rule', 'Another rule', OP(z));
    }
    if (tb) { cols = tb.cols; la = tb.la.map(t => /^In/.test(t) ? 'In' : /^Out/.test(t) ? 'Out' : t); } else cols = N.ins.map((v, i) => { const w = N.outs[i], gi = num1(v), go = num1(w); if (!gi && !go) return null; if (!ops) return gi && go ? { i: v, o: w, gi: 1, go: 1 } : null; return { i: gi ? v : app(W4.inverse(ops), w), o: go ? w : app(ops, v), gi: gi ? 1 : 0, go: go ? 1 : 0 }; }).filter(Boolean);
    if (!ops) { // the rule itself is the question
      const p = cols.filter(c => c.gi && c.go); if (!p.length) return null; const c = p.map(z => [z.i, z.o]), cand = [['×', c[0][1] / c[0][0]], ['+', c[0][1] - c[0][0]], ['-', c[0][0] - c[0][1]], ['÷', c[0][0] / c[0][1]]].filter(z => z[1] > 0 && same(W4.r3(z[1]), z[1]) && !(z[0] === '×' && z[1] < 1) && c.every(q => same(app([z], q[0]), q[1]))); const want = cand.find(z => SM.lower(A).replace(/\s/g, '').includes(SM.lower(OP(z)).replace(/\s/g, ''))); if (!want) return null; ops = [want]; }
    const un = c => !(c.gi && c.go);
    const dg = T.replace(/\D/g, ''); if (find && N.hide && cols.length === 1 && un(cols[0]) && !/rule/.test(Q)) find = false; if (!tb) { cols.forEach(c => { if (c.gi && !c.go && !ok(c.o)) { c.drop = !(has(c.o) && has(c.i)) && !(/number line|table/.test(Q) && dg.includes(String(c.o)) && dg.includes(String(c.i))); c.go = 1; } }); cols = cols.filter(c => !c.drop && !(c.gi && !has(c.i) && !strict(c.i) && !ok(c.i) && !dg.includes(String(c.i)) && !(ok(c.o) && /square represents/.test(Q)))); }
    if (!tb && !I.opts.length && !/pairs/.test(Q)) { const gv = cols.filter(c => c.gi && !c.go && has(c.o) && c.i !== c.o && !(I.exact && ok(c.o) && !I.claim)); if (gv.length && gv.length < cols.filter(un).length) gv.forEach(c => { c.go = 1; }); }
    if (/double number line/.test(Q) && !new RegExp('00' + cols[0].i).test(T)) return null; if (!cols.length) return null; const U = cols.filter(un), G = cols.filter(c => !un(c)); if (U.some(c => !ok(c.gi ? c.o : c.i))) return null; if (cols.length > 6) return null;
    const cap = tb ? null : cols.map(c => { const m = new RegExp(`(?:^|[^\\d.])${C(c.i)}(?:\\.?0)? ?(?:g |mL |kg |cm |m |L )?([a-z]{3,})`).exec(T); return m && /^(ticket|book|pen|sticker|notebook|egg|juice|pencil|bottle|people|cups?)/.test(m[1]) ? m[1] : new RegExp(`QR ?${C(c.i)}`).test(T) ? 'QR' : m && !/^(use|uses|cost|costs|goes|comes|each|time|times|and|then|to|from|into|the|for|is|has|are|out|people)$/.test(m[1]) ? m[1] : m && m[1] === 'people' ? 'people' : ''; });
    /* scale: "2 red to 8 red is × 4. Do the same to 3." One column shows the rule */
    const sc = !tb && !find && G.length >= 1 && U.length && ops.length === 1 && /[×÷]/.test(ops[0][0]) && !/×|÷/.test(T.replace(/\d+ ?[×÷].*?=/g, '')) ? G[0] : null, idx = c => cols.indexOf(c), OT = OPS2(ops), base = d => Object.assign({ k: 't', la: sc || !tb && !find && /ratio|recipe|scale|people|for every|cost|same as/.test(Q) ? ['Now', 'New'] : la, cap, ins: cols.map(c => c.gi ? C(c.i) : '?'), outs: cols.map(c => c.go ? C(c.o) : '?'), op: OT, ar: [], up: [], ni: [], no: [] }, d), D = {}; Object.assign(D, base({}));
    // a price for 1: "3 juices cost QR 2.40. Find 5."
    if (!find && ops.length === 1 && ops[0][0] === '×' && ops[0][1] % 1 && /cost/.test(Q)) { const k = cols.find(c => has(c.o) && c.i > 1), t = cols.find(c => c !== k && c.i > 1 && ok(c.o)), nn = k && (new RegExp(`${k.i} ([a-z]+?)s? cost`).exec(Q) || [])[1]; if (!k || !t || !nn) return null; const u = ops[0][1], B = (z, w) => ({ k: 't', la: [CAP(nn) + 's', 'QR'], ins: [C(k.i), '1', C(t.i)], outs: [C(k.o), z ? C(u) : '?', w ? C(t.o) : '?'], op: z ? OP(ops[0]) : '?', no: [1, 2], ar: z ? [0, 1, 2] : [0], hi: [w ? 2 : z ? 1 : 0] });
      push(`${C(k.i)} ${nn}s cost ${y('QR ' + C(k.o))}. First find the cost of 1 ${nn}.`, B(), q => q.ring(els('[data-ci="0"], [data-co="0"]'))); push(`${C(k.o)} ÷ ${C(k.i)} = ${o(C(u))}. 1 ${nn} costs QR ${C(u)}.`, B(1), q => q.appear(els('[data-co="1"]'))); end(`${C(t.i)} ${nn}s: ${eqn(t.i, ops[0])}. They cost ${a('QR ' + C(t.o))}.`, `Every ${nn} costs the same.`, `<b>QR ${C(t.o)}</b>.`, Object.assign(B(1, 1), { res: `${C(t.i)} ${nn}s: QR ${C(t.o)}` }), q => { q.draw(els('[data-ar="2"] path')); q.appear(els('[data-co="2"]')); }); return fin('price for 1', 'Cost', 'QR ' + C(t.o)); }
    if (!U.length && !find) return null;
    if (U.length === 1 && cols.length === 1 && !find && U[0].gi) { // one number through the machines
      const x = U[0].i, v = U[0].o, say = says(v); if (say == null || !optOK(v)) return null; const L = (new RegExp(`\\b([a-z]) (?:=|is) ${C(x)}\\b|when ([a-z]) = ${C(x)}\\b`).exec(T) || []).slice(1).find(Boolean); const und = ops.length === 2 && same(app(ops, x), x) && /inverse|undo/.test(Q) ? OP(ops[1]) : '', ex = (/(?:value of|find) (\d*[a-z](?: [+−] \w+)?)\s*(?:\.|$)/i.exec(T) || [])[1], nOp = t => (t.match(/ [+−] /g) || []).length; if (L && ex && ex.includes(L) && nOp(ex) !== nOp(sym(ops, L))) return null; const eq2 = (w, z) => (L && z[0] === '×' || T.includes(`${C(z[1])} × ${C(w)}`)) && z[0] === '×' ? `${C(z[1])} × ${C(w)} = ${C(app([z], w))}` : eqn(w, z); const cube = /³/.test(T) && ops.length === 2 && ops.every(z => z[0] === '×' && z[1] === x), dbl = ops.length > 1 && ops.every(z => z[0] === '×' && z[1] === 2);
      const row = (k, z) => ({ in: C(x), ms: ops.map(OP), out: z ? C(v) : '?', calc: ops.map((q, i) => i < k ? eq2(app(ops.slice(0, i), x), q) : ''), on: k ? [k - 1] : [] }), lh = und ? 'Undo ' + OP(ops[0]) : L ? (/(?:[Ff]ind|value of|and) ([a-zA-Z]) when/.exec(T) || [])[1] || (ex && ex.includes(L) && ex.length > 1 ? ex : sym(ops, L)) : cube ? `${C(x)}³` : /QR/.test(T) && /pay|cost/.test(Q) ? 'QR' : 'Output';
      push(L ? `${L} is ${y(C(x))}. Put ${C(x)} in place of ${L}.` : cube ? `${C(x)}³ means ${C(x)} × ${C(x)} × ${C(x)}. Start with ${y(C(x))}.` : `Put ${y(C(x))} in the machine. The rule is ${o(OT)}.`, { k: 'm', rows: [row(0)] }, q => q.move(els('[data-in]')[0], { dx: -160, dy: 0 })); let w = x;
      ops.forEach((z, k) => { const nx = app([z], w), last = k === ops.length - 1, s1 = `${k ? 'Then ' + VERB(z) : CAP(VERB(z))}: ${eq2(w, z).replace(/[^ ]+$/, '')}${last && !und ? a(C(nx)) : o(C(nx))}.`, mo = q => { q.ring(els(`[data-m="0-${k}"]`)); q.appear(els(`[data-calc="0-${k}"]`)); if (last) q.move(els('[data-out]')[0], { from: els(`[data-m="0-${k}"]`)[0] }); };
        if (last) end(`${s1}${und ? ` We are back at ${C(x)}. ${a(und)} undoes ${OP(ops[0])}.` : lh === 'Output' ? ` The output is ${a(C(v))}.` : ''}${say}${cir}`, und ? UND[ops[0][0]] : cube ? 'The small 3 means multiply 3 of them.' : dbl ? `${ops.length === 2 ? '× 4 is double, double' : '× 8 is double, double, double'}.` : L && ops[0][0] === '×' ? `${C(ops[0][1])}${L} means ${C(ops[0][1])} times ${L}.` : ops.length > 1 ? 'Do the machines in order.' : `The rule is ${VERB(ops[0])}.`, und ? `<b>${und}</b> undoes <b>${OP(ops[0])}</b>.` : lh === 'Output' ? `Input <b>${C(x)}</b>, output <b>${C(v)}</b>.` : `<b>${lh} ${lh === 'QR' ? '' : '= '}${C(v)}</b>.`, { rows: [row(k + 1, 1)], res: und ? `${und} undoes ${OP(ops[0])}` : `${lh}${lh === 'QR' ? ' ' : lh === 'Output' ? ': ' : ' = '}${C(v)}` }, mo); else push(s1, { rows: [row(k + 1)] }, mo); w = nx; }); return fin('apply', lh === 'QR' ? 'Cost' : lh, und || (lh === 'QR' ? 'QR ' : '') + C(v));
    }
    let vd = ''; if (V) { if (find && claimR) { const w = G.find(c => !same(app([claimR], c.i), c.o)); if (/no|false/i.test(V) !== !!w) return null; } else if (/no|false/i.test(V) && I.claim && U.length && !/has \d/.test(Q) && !TK.numsIn(I.claim.say).some(n => same(n, U[U.length - 1].o)) && !/turned|scale drawing/.test(Q) && !I.claim.say.includes(':')) vd = ` So the answer is ${a(V)}.`; else return null; } const prs = /ordered pair|write the pairs/.test(Q) && !find; if (prs) D.la = ['x', 'y']; if (/for every .*term|corresponding term/.test(Q)) D.la = ['A', 'B']; const upd = d => Object.assign(D, d), snap = d => JSON.parse(JSON.stringify(upd(d))), one = ops.length === 1 ? ops[0] : null; let wrong = '';
    if (find) {
      if (!G.length || !one) return null; const c0 = G[0], alt = claimR && !same(app([claimR], (G[1] || G[0]).i), (G[1] || G[0]).o) ? claimR : [['+', c0.o - c0.i], ['×', c0.o / c0.i], ['-', c0.i - c0.o]].find(z => z[0] !== one[0] && z[1] > 0 && z[1] % 1 === 0 && !(one[0] === '-' && z[0] === '×') && same(W4.r3(z[1]), z[1]) && G[1] && !same(app([z], G[1].i), G[1].o));
      push(`Look at 1 column. ${C(c0.i)} goes in. ${C(c0.o)} comes out.`, snap({ op: '?', hi: [idx(c0)] }), q => { q.appear(els('[data-ci], [data-co]'), { gap: 90 }); q.ring(els(`[data-ci="${idx(c0)}"], [data-co="${idx(c0)}"]`)); }); if (alt) { wrong = 1; push(claimR === alt ? `Check what ${I.claim.who} says: ${VERB(alt)}. ${eqn((G[1] || G[0]).i, alt)}, not ${C((G[1] || G[0]).o)}. No.` : `Try ${VERB(alt)}: ${eqn(c0.i, alt)}. Check: ${eqn(G[1].i, alt)}, not ${C(G[1].o)}. No.`, snap({ op: OP(alt), hi: [idx(G[1] || G[0])] }), q => { q.appear(els('[data-op]')); q.ring(els(`[data-co="${idx(G[1] || G[0])}"]`)); }); }
      const ck = G.slice(alt ? 0 : 1, 3), rl = `${alt ? 'Try' : 'Try'} ${VERB(one)}: ${(alt ? G.slice(0, 2) : [c0].concat(ck)).map(c => eqn(c.i, one)).join(', ')}. ${G.length > 1 ? 'It works.' : ''}`, dd = { op: OP(one), hi: G.map(idx), ar: G.map(idx) }, mv = q => { q.appear(els('[data-op]')); G.forEach(c => { q.fade(els(`[data-ar="${idx(c)}"]`)); q.ring(els(`[data-co="${idx(c)}"]`)); }); };
      const saysR = SM.lower(A + ' ' + (I.exact ? '' : howT)); if (I.exact && !U.length && !saysR.includes(VERB(one)) && !saysR.replace(/ /g, '').includes(SM.lower(OP(one)).replace(/ /g, ''))) return null;
      if (!U.length) { push(rl, snap(dd), mv); end(`The rule is ${a(VERB(one))}.${V ? ` The answer is ${a(V)}.` : ''}${cir}`, G.length > 1 ? 'It works for every column.' : `${eqn(c0.i, one)}.`, `The rule is <b>${VERB(one)}</b>.`, snap({ hi: [], res: `Rule: ${OP(one)}` }), q => q.ring(els('[data-op]'))); return fin('find the rule', 'Rule', OP(one)); } push(rl, snap(dd), mv);
    } else if (sc) { push(`${cap && cap[idx(sc)] ? `${C(sc.i)} ${cap[idx(sc)]} to ${C(sc.o)}` : `${C(sc.i)} to ${C(sc.o)}`}. What is the rule?`, snap({ op: '?', hi: [idx(sc)] }), q => { q.ring(els(`[data-ci="${idx(sc)}"], [data-co="${idx(sc)}"]`)); q.draw(els('[data-ar] path')); }); push(`${eqn(sc.i, one)}. So we ${VERB(one)}.`, snap({ op: OP(one), ar: [idx(sc)] }), q => q.appear(els('[data-op]')));
    } else push(`The rule is ${o(ops.map(VERB).join(', then '))}. Do it to every number.`, snap({}), q => q.ring(els('[data-op]')));
    const room = 6 - st.length, per = Math.ceil(U.length / Math.max(1, room)), ch = []; for (let i = 0; i < U.length; i += per) ch.push(U.slice(i, i + per)); const inv = W4.inverse(ops), vals = prs ? cols.map(c => `(${C(c.i)}, ${C(c.o)})`) : cols.filter(un).map(c => C(c.gi ? c.o : c.i));
    ch.forEach((L, k) => { const last = k === ch.length - 1; L.forEach(c => { const i = idx(c); if (c.gi) { D.outs[i] = C(c.o); D.no.push(i); } else { D.ins[i] = C(c.i); D.ni.push(i); D.up.push(i); } D.ar.push(i); }); const say = L.map(c => c.gi ? `${prs ? `x is ${C(c.i)}. y is ` : ''}${ops.length > 1 ? chain(ops, c.i) : `${C(c.i)} ${OP(one)} = ${last ? a(C(c.o)) : o(C(c.o))}`}${prs ? `. The pair is ${last ? a(`(${C(c.i)}, ${C(c.o)})`) : o(`(${C(c.i)}, ${C(c.o)})`)}` : ''}` : `Go back from ${C(c.o)}: ${chain(inv, c.o)}`).join('. ') + '.', mo = q => L.forEach(c => { const i = idx(c); q.ring(els(`[data-c${c.gi ? 'i' : 'o'}="${i}"]`)); q.draw(els(`[data-ar="${i}"] path`)); q.appear(els(`[data-c${c.gi ? 'o' : 'i'}="${i}"]`)); }), d = snap({ hi: L.map(idx) });
      if (last) { d.res = (find ? `Rule: ${OP(one)}.  ` : '') + vals.join(', '); end(`${say}${find ? ` The rule is ${a(VERB(one))}.` : ''}${addX ? ` B goes up by ${C(U[1].o - U[0].o)}. The rule for B is ${a('add ' + C(U[1].o - U[0].o))}.` : ''}${V && find ? ` The answer is ${a(V)}.` : vd}${cir}`, prs ? 'x is the first number. y is the second.' : sc ? `Do the same to ${cols.length > 2 ? 'every number' : 'both numbers'}: ${OP(one)}.` : 'The same rule works in every column.', find ? `The rule is <b>${VERB(one)}</b>.` : sc && vals.length === 1 ? `The answer is <b>${vals[0]}</b>.` : `<b>${vals.join('</b>, <b>')}</b>.`, d, mo); delete cur.res; } else push(say, d, mo); });
    void wrong; return fin(find ? 'find the rule' : sc ? 'scale' : 'table', find || addX ? 'Rule' : prs ? 'Pairs' : U.length > 1 ? 'Numbers' : U[0].gi ? 'New number' : 'In', find ? `${OP(one)}; ${vals.join(', ')}` : addX ? 'add ' + C(U[1].o - U[0].o) : vals.join(', '));
  }
  const NV = v => { if (v == null || v === '' || W4.isQ(v)) return '?'; const n = num(v, NaN); return Number.isFinite(n) ? n : String(v); };
  // the problem on the page, for Try it: its output when the set-up leaves both ends open; does it ask for the rule?
  const pageI = () => { try { const el = TK.probEl && TK.probEl(); return el && SM ? SM.info({ text: TK.textOf(el) }) : null; } catch (e) { return null; } };
  window.AwsajRule = { asks: () => { const I = pageI(); return !!I && /find the rule(?! in an)|what is the rule|missing function/.test(I.low) && !/rule is (add|sub|mult|div)/.test(I.low); }, draw: drawRule, plan: planRule, tableOf, demo: (ctx, N, P) => { const I = SM.info(P); return SM.demo(ctx, planRule({ ops: N.ops, ins: N.ins.map(NV), outs: N.outs.map(NV), hide: N.hide }, I)); } };

  const def = {
    key: 'functionmachine', title: 'Function machine', icon: '⚙', place: 'band', kit: 'Table', headH: 0, winId: 'p-functionmachine', ctrlAt: 'under', fluid: 'both',
    winW: (ctx, AW) => Math.min(AW * 0.62, 900),
    init(cfg) {
      const rules = (Array.isArray(cfg.rules) ? cfg.rules : cfg.rules != null ? [cfg.rules] : cfg.rule != null ? [cfg.rule] : ['× 3']).slice(0, 3).map(String);
      const s = { inp: cfg.input != null ? cfg.input : 4, rules, out: cfg.output != null ? cfg.output : '?', answer: cfg.answer != null ? cfg.answer : null, answers: Array.isArray(cfg.answers) ? cfg.answers : null, hr: {}, rev: {} };
      if (W4.isQ(s.inp) && W4.isQ(s.out)) { const I = pageI(), m = I && (/output ?(\d+(?:\.\d+)?)/.exec(I.low)); if (m) s.out = +m[1]; }
      const V = vals(s); if (!V.iq) s.rev.in = true; if (!V.oq) s.rev.out = true; rules.forEach((r, i) => { if (!V.rq[i]) s.rev['r' + i] = true; });
      return s;
    },
    fix(ctx) { ctx.s.hr = ctx.s.hr || {}; },
    // In, the rules and Out are all on the picture (a "?" until shown): no readings
    read: () => [],
    // the part under the picture's buttons: the picked one, else In (or Out when In is the "?")
    pick(ctx) { const s = ctx.s, sel = ctx.sel || {}; if (sel.box) return sel.box; if (sel.m != null && sel.m < s.rules.length) return 'm' + sel.m; return vals(s).iq ? 'out' : 'in'; },
    hid(ctx, k) { if (k[0] === 'm') { const i = +k.slice(1); return hidR(ctx.s, i) && !ctx.shown('r' + i); } return !ctx.shown(k); },
    controls(ctx) {
      const s = ctx.s, V = vals(s), k = this.pick(ctx), hid = this.hid(ctx, k), keep = () => { ctx.sel = k[0] === 'm' ? { m: +k.slice(1) } : { box: k }; };
      const out = [];
      if (k[0] === 'm') {
        const i = +k.slice(1), o = opOf(s.rules[i]);
        if (!hid && o) {
          const setR = (op, n) => { keep(); s.rules[i] = op + ' ' + fmt(n); delete s.hr[i]; this.fresh(s); };
          out.push({ t: 'seg', k: 'op', label: 'Machine ' + (i + 1), val: o[0], opts: OPS, pick: v => setR(v, (v === '÷' || v === '×') && !o[1] ? 1 : o[1]) },
            { t: 'step', k: 'rn', label: 'Number', val: o[1], min: o[0] === '÷' || o[0] === '×' ? 1 : 0, max: 100, inc: () => setR(o[0], o[1] + 1), dec: () => setR(o[0], o[1] - 1) });
        }
        out.push(hid ? { t: 'btn', k: 'show', label: 'Show the rule', html: 'Show', ic: 'eye', pri: true, run: () => { keep(); s.rev['r' + i] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide the rule (?)', html: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.hr[i] = 1; s.rev['r' + i] = false; s.all = false; } });
      } else {
        const back = k === 'out', n = N(back ? V.outV : V.inV);
        if (!hid && n != null) out.push({ t: 'step', k: k, label: back ? 'Out' : 'In', val: n, min: 0, max: 1000,
          inc: () => { keep(); this.setIO(s, back, W4.r3(n + 1)); }, dec: () => { keep(); this.setIO(s, back, W4.r3(n - 1)); } });
        out.push(hid ? { t: 'btn', k: 'show', label: 'Show ' + (back ? 'Out' : 'In'), html: 'Show', ic: 'eye', pri: true, run: () => { keep(); s.rev[k] = true; } }
          : { t: 'btn', k: 'hide', label: 'Hide ' + (back ? 'Out' : 'In') + ' (?)', html: 'Hide (?)', ic: 'eyeoff', run: () => { keep(); s.rev[k] = false; s.all = false; } });
      }
      const allHid = s.rules.every((r, i) => hidR(s, i) && !ctx.shown('r' + i));
      out.push({ t: 'step', k: 'mach', label: 'Machines', val: s.rules.length, min: 1, max: 3, opt: true,
        inc: () => { s.rules.push('+ 1'); s.rev['r' + (s.rules.length - 1)] = true; this.fresh(s); },
        dec: () => { const j = s.rules.length - 1; s.rules.pop(); delete s.hr[j]; delete s.rev['r' + j]; if (ctx.sel && ctx.sel.m === j) ctx.sel = null; this.fresh(s); } },
        { t: 'btn', k: 'hideall', label: allHid ? 'Show every rule' : 'Hide every rule', ic: allHid ? 'eye' : 'eyeoff', opt: true,
          run: () => { s.rules.forEach((r, i) => { if (allHid) s.rev['r' + i] = true; else { if (!W4.isQ(r)) s.hr[i] = 1; s.rev['r' + i] = false; } }); if (!allHid) s.all = false; } });
      return out;
    },
    // a changed rule: the end that was worked out becomes a "?" again (predict, then check)
    fresh(s) { s.answer = s.answers = null; if (!W4.isQ(s.inp) && N(s.inp) != null) { s.out = '?'; s.rev.out = false; } else if (N(s.out) != null) { s.inp = '?'; s.rev.in = false; } },
    setIO(s, back, v) { s.answer = s.answers = null; if (back) { s.out = v; s.inp = '?'; s.rev.out = true; s.rev.in = false; } else { s.inp = v; s.out = '?'; s.rev.in = true; s.rev.out = false; } },
    // what the model shows (tools_touch_test): In, each rule and Out when on show
    shows(ctx) {
      const s = ctx.s, V = vals(s), out = [];
      if (!this.hid(ctx, 'in')) out.push(V.inV);
      s.rules.forEach((r, i) => { if (!hidR(s, i) || ctx.shown('r' + i)) out.push(V.rV[i]); });
      if (!this.hid(ctx, 'out')) out.push(V.outV);
      return out;
    },
    // a given In or Out that is the problem's answer becomes the "?"
    hideAnswer(cfg, A) {
      const q = v => v != null && !W4.isQ(v) && A.hit(v);
      if (q(cfg.output)) { if (cfg.answer == null) cfg.answer = cfg.output; cfg.output = '?'; }
      else if (q(cfg.input)) { if (cfg.answer == null) cfg.answer = cfg.input; cfg.input = '?'; }
      return cfg;
    },
    demo(ctx, P) { const s = JSON.parse(ctx.start || 'null'); if (!s || !SM) return null; const ops = s.rules.map(r => W4.isQ(r) ? null : W4.parseRule(r)); return window.AwsajRule.demo(ctx, { ops: ops.every(o => o && o.length) ? [].concat(...ops) : null, ins: [s.inp], outs: [s.out], hide: false }, P); },
    // Show steps (Tim, 4 Dec): one box a step, lit: In, then each machine with the number so far (6 × 2 = 12), then Out;
    // backwards (In the "?"): Out, each machine undone, the last one first, then In; a hidden rule: In, Out, then the rule
    steps(ctx) {
      const s = ctx.s, V = vals(s), ops = s.rules.map(r => W4.isQ(r) ? null : W4.parseRule(r));
      const BX = k => `[data-box="${k}"] rect`, M = i => `[data-m="${i}"] .w4-mach`, showR = S => s.rules.forEach((r, i) => { S.rev['r' + i] = true; });
      const ri = V.rq.findIndex(Boolean);
      if (ri >= 0 || !ops.every(o => o && o.length)) {
        return [{ say: `In is ${V.inV}.`, hi: BX('in'), run: S => { S.rev.in = true; } },
          { say: `Out is ${V.outV}. What does the machine do?`, hi: BX('out'), run: S => { S.rev.out = true; } },
          { say: `The rule is ${V.rV.join(', then ')}.`, hi: s.rules.map((r, i) => M(i)), run: showR }];
      }
      const out = [], f = x => fmt(W4.r3(x));
      if (V.iq) {
        let v = N(V.outV); if (v == null) return [];
        out.push({ say: `Out is ${V.outV}. Undo each machine, the last one first.`, hi: BX('out'), run: S => { S.rev.out = true; showR(S); } });
        for (let i = ops.length - 1; i >= 0; i--) { const inv = W4.inverse(ops[i]), w = W4.applyRule(inv, v); out.push({ say: `Undo ${V.rV[i]}: ${f(v)} ${W4.opTxt(inv)} = ${f(w)}.`, hi: M(i), run: null }); v = w; }
        out.push({ say: `In is ${V.inV}.`, hi: BX('in'), run: S => { S.rev.in = true; } });
        return out;
      }
      let v = N(V.inV); if (v == null) return [];
      out.push({ say: `Put ${V.inV} in.`, hi: BX('in'), run: S => { S.rev.in = true; showR(S); } });
      ops.forEach((o, i) => { const w = W4.applyRule(o, v); out.push({ say: `${f(v)} ${W4.opTxt(o)} = ${f(w)}.`, hi: M(i), run: null }); v = w; });
      out.push({ say: `Out is ${V.outV}.`, hi: BX('out'), run: S => { S.rev.out = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s, V = vals(s); return { input: V.inV, rules: V.rV, output: V.outV, shown: Object.keys(s.rev).filter(k => s.rev[k]).sort(), hidden: Object.keys(s.hr).map(Number), coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawRule(ctx, ctx.s.dm);
      const { s, v } = ctx, V = vals(s), pk = this.pick(ctx), rm = ctx.room();
      // the layout that draws biggest in this room (one row, or Out under the last machine), then taller boxes to fill it
      const set = (L, bh) => { ['_L', '_bh'].forEach((k, j) => Object.defineProperty(s, k, { value: j ? bh : L, writable: true, configurable: true, enumerable: false })); return geo(s); };
      const ok = rm.w > 40 && rm.h > 40, kOf = G => Math.min(rm.w / G.W, rm.h / G.H);
      const L = ok && s.rules.length > 1 && kOf(set(true, BH0)) > kOf(set(false, BH0)) * 1.05;
      let G = set(L, BH0);
      if (ok) { const Ht = G.W * rm.h / rm.w; if (Ht > G.H) G = set(L, Math.min(L ? 170 : 220, BH0 + (Ht - G.H) / (L ? 2 : 1))); }
      const BH = G.BH, MH = G.MH, CY = G.cy, kz = Math.min(1.5, BH / BH0);
      const box = (key, x, y, val, q, cls, lab, side) => { const on = !this.hid(ctx, key), t = on ? val : '?', c = s.col[key];
        return (side ? W4.txt(x - 14, y, lab, 26, 'w4-lab', 'end') : W4.txt(x + BW / 2, y - BH / 2 - 24, lab, 26, 'w4-lab')) + `<g data-box="${key}"><rect class="w4-io ${cls}${pk === key ? ' hi' : ''}${!on ? ' q' : ''}" x="${x}" y="${y - BH / 2}" width="${BW}" height="${BH}" rx="16"${c ? ` style="fill:${c}"` : ''}/>` +
          W4.txt(x + BW / 2, y + 2, t, W4.fitSize(t, BW - 16, 52 * kz), q ? (on ? 'w4-tok' : 'w4-tq') : on ? 'w4-t' : 'w4-tq') + '</g>'; };
      let g = box('in', 20, CY, V.inV, V.iq, 'w4-rin', 'IN');
      s.rules.forEach((r, i) => {
        const x = G.mx(i), on = !hidR(s, i) || ctx.shown('r' + i), t = on ? V.rV[i] : '?', c = s.col['m' + i];
        g += W2.arrow(x - AG + 6, CY, x - 6, CY, { w: 5, head: 18 });
        g += `<g data-m="${i}"><rect class="w4-mach${pk === 'm' + i ? ' hi' : ''}${on ? '' : ' q'}" x="${x}" y="${CY - MH / 2}" width="${G.MW}" height="${MH}" rx="20"${c ? ` style="fill:${c}"` : ''}/>` +
          `<circle class="w4-gear" cx="${x + 22}" cy="${CY - MH / 2 + 22}" r="9"/><circle class="w4-gear" cx="${x + G.MW - 22}" cy="${CY + MH / 2 - 22}" r="9"/>` +
          W4.txt(x + G.MW / 2, CY + 2, t, W4.fitSize(t, G.MW - 30, 48 * kz), on ? (W4.isQ(s.rules[i]) ? 'w4-tok' : 'w4-t') : 'w4-tq') + '</g>';
      });
      if (G.L) { const ax = G.ox + BW / 2; g += W2.arrow(ax, CY + MH / 2 + 6, ax, G.oy - BH / 2 - 6, { w: 5, head: 18 }); }
      else g += W2.arrow(G.ox - AG + 6, CY, G.ox - 6, CY, { w: 5, head: 18 });
      g += box('out', G.ox, G.oy, V.outV, V.oq, 'w4-rout', 'OUT', G.L);
      v.box.innerHTML = `<svg viewBox="0 0 ${G.W} ${G.H}" xmlns="${NS}" role="img" aria-label="Function machine">${g}</svg>`;
      size(ctx, G.W, G.H);
    },
    run(ctx, back) {
      const s = ctx.s, V = vals(s), key = back ? 'in' : 'out';
      if (!this.hid(ctx, key)) { ctx.toast(back ? 'In: ' + V.inV : 'Out: ' + V.outV); return false; }
      s.rev[key] = true; ctx.toast(`In ${V.inV}, out ${V.outV}`);
    },
    parts: '[data-box], [data-m]',
    partLabel: (ctx, el) => el.dataset.box ? (el.dataset.box === 'in' ? 'The In number' : 'The Out number') : 'Machine ' + (+el.dataset.m + 1),
    part(ctx, el) { const c = el.closest && el.closest('.wyt [data-box], .wyt [data-m]'); return c ? (c.dataset.box || 'm' + c.dataset.m) : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^(in|out|m[0-2])$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a "?" shows; else the box or machine is picked (its buttons under the picture)
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const b = el.closest && el.closest('[data-box]'), m = el.closest && el.closest('[data-m]');
      if (b) { const k = b.dataset.box; if (this.hid(ctx, k)) return ctx.act(() => { s.rev[k] = true; ctx.sel = { box: k }; }); ctx.sel = { box: k }; return ctx.draw(); }
      if (m) { const i = +m.dataset.m; if (hidR(s, i) && !ctx.shown('r' + i)) return ctx.act(() => { s.rev['r' + i] = true; ctx.sel = { m: i }; }); ctx.sel = { m: i }; return ctx.draw(); }
    },
    mount(ctx) {
      const inM = p => { const G = geo(ctx.s); for (let i = 0; i < G.n; i++) { const x = G.mx(i); if (p[0] > x - 20 && p[0] < x + G.MW + 20 && p[1] > G.cy - G.MH / 2 - 20 && p[1] < G.cy + G.MH / 2 + 20) return true; } return false; };
      W1.gestures(ctx, {
        grab: el => { const b = el.closest && el.closest('[data-box]'); return b && !this.hid(ctx, b.dataset.box) ? { k: b.dataset.box } : null; },
        over: (ref, p) => inM(p) ? { text: ref.k === 'in' ? 'Put it in' : 'Run it backwards', go: true } : { text: 'Drag into a machine' },
        drop: (ref, p) => { if (!inM(p)) return ctx.draw(); ctx.act(() => this.run(ctx, ref.k === 'out')); },
        noRing: () => true,
      });
    },
    boxC(ctx, k) { const G = geo(ctx.s); return P2S(ctx, (k === 'in' ? 20 : G.ox) + BW / 2, k === 'in' ? G.cy : G.oy); },
    machC(ctx, i) { const G = geo(ctx.s); return P2S(ctx, G.mx(i) + G.MW / 2, G.cy); },
    help: [
      { demo: 'drag', say: 'Drag the In number into the machine. Out comes the answer.', show: ctx => ({ pts: [def.boxC(ctx, 'in'), def.machC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a ? to show it.', show: ctx => ({ tap: true, pts: [def.boxC(ctx, 'out')] }) },
      { demo: 'tap', say: 'Tap a machine, then change its rule with the buttons under the picture.', show: ctx => ({ tap: true, pts: [def.machC(ctx, 0)] }) },
      { demo: 'step', say: 'Use In − and + to put in a new number.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-cc="in"][data-cd="1"]')] }) },
    ],
    tips: ['Predict first: "4 goes in, × 3 then + 2. What comes out?" Then drag In into the machine.',
      'Hide the rule (tap the machine, then Hide) and show In and Out: students find the rule.',
      'Run it backwards: tap Out and use Out − / +; In becomes a ? to find (the inverse operations).',
      'The gear adds a machine for two-step rules, or hides every rule.'],
    coach: [
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, 20, G.cy - G.BH / 2, BW, G.BH); }, say: 'Drag the In number into the machine.', side: 'below' },
      { at: ctx => { const G = geo(ctx.s); return R2S(ctx, G.mx(0), G.cy - G.MH / 2, G.MW, G.MH); }, say: 'Tap the machine to change its rule.', side: 'below' },
      HELPBTN],
    vals,
  };
  TK.define(def);
})();
