/* Kit tool: pourfill (Fill with cups). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). Home tool for the look: tk/jug.js.
   What it does: one big empty container (yellow outline) in the middle, one orange cup on the left. Each pour of the cup raises
   the water by the same share (1 / cups) and a numbered tally cup appears under the container, until it is full. It never
   overflows.
   Why it was made: 85 lesson set-ups (2 lessons) name pourfill, and the jug tool has no "count the cups that fill it".
   Set-ups (as the lessons write them):
     { container: 'jug', cups: 4, unit: 'cup', answer: 4 }                 how many cups fill it
     { ..., half: true }                                                    fill to the dashed half line (odd: "1 and a half")
     { ..., repeat: 2 }                                                     fill it again: still the same number of cups
     { ..., compare: { container: 'cup', cups: 1 } }                        two containers, two tallies: which holds more?
   Touch (Try it): tap (or drag) the orange cup = it tips, the water rises one share, a numbered tally cup appears. Full (or at
   the half line): it stops. Two containers: tap a container to pour into it. Repeat: tap the full container to empty it and
   fill it again. Show me: pour 1 cup, keep pouring and count, full: the number of cups in blue; Why and Class echo. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const WATER = '#bfeef5', SURF = '#5cc6d6', GLASS = '#f7fbfe';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const cap = w => String(w).charAt(0).toUpperCase() + String(w).slice(1);
  const EQ = TK.EQ;
  let UID = 0;

  /* ---------------- containers (shape by name: width and height factors, a decoration) */
  const SHP = [['tall', 0.55, 1.5, ''], ['wide', 1.5, 0.75, ''], ['bottle', 0.8, 1.15, 'neck'], ['bucket', 1.05, 1, 'bail'], ['tank', 1.3, 1.1, 'tap'],
    ['pot', 1.4, 0.85, 'pot'], ['jug', 0.95, 1.15, 'jug'], ['pitcher', 0.95, 1.15, 'jug'], ['mug', 0.85, 0.85, 'mug'], ['cup', 0.85, 0.85, 'mug'],
    ['big', 1.2, 1.15, ''], ['small', 0.75, 0.85, ''], ['glass', 0.8, 1.05, ''], ['bowl', 1.4, 0.7, '']];
  const shp = name => { const n = lc(name); return SHP.find(r => n.includes(r[0])) || ['', 1, 1, '']; };
  const nm = name => { const n = lc(name) || 'jug'; return /^(tall|wide|small|big)$/.test(n) ? n + ' glass' : n; };
  // one container: o = { cx, base, w, h, deco, lv, lv0 (the level before: the water rises to lv), st, sw, marks, half, lit }
  function cont(o) {
    const x0 = o.cx - o.w / 2, x1 = o.cx + o.w / 2, y0 = o.base - o.h, y1 = o.base, w = o.w, h = o.h, r = Math.min(18, w * 0.15), cx = o.cx, st = o.st || INK, sw = o.sw || 5;
    const body = `M${x0} ${y0} V${y1 - r} Q${x0} ${y1} ${x0 + r} ${y1} H${x1 - r} Q${x1} ${y1} ${x1} ${y1 - r} V${y0}`, id = 'pfc' + (++UID);
    let back = '', front = '';
    const line = (d, c, wd) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${wd}" stroke-linecap="round" stroke-linejoin="round"/>`;
    if (o.deco === 'mug' || o.deco === 'jug') front += line(`M${x1} ${y0 + h * 0.16} c${w * 0.42} 0 ${w * 0.42} ${h * 0.58} 0 ${h * 0.58}`, st, 9);
    if (o.deco === 'jug') back += `<path d="M${x0} ${y0 + 28} L${x0 - w * 0.17} ${y0 - 6} L${x0 + w * 0.12} ${y0}Z" fill="${GLASS}" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round"/>`;
    if (o.deco === 'neck') front += line(`M${x0} ${y0} Q${x0} ${y0 - h * 0.13} ${cx - w * 0.2} ${y0 - h * 0.19} V${y0 - h * 0.32} M${x1} ${y0} Q${x1} ${y0 - h * 0.13} ${cx + w * 0.2} ${y0 - h * 0.19} V${y0 - h * 0.32}`, st, sw) +
      `<rect x="${cx - w * 0.24}" y="${y0 - h * 0.38}" width="${w * 0.48}" height="${h * 0.07}" rx="4" fill="#9aa5b1" stroke="${st}" stroke-width="3"/>`;
    if (o.deco === 'bail') back += line(`M${x0 + 4} ${y0 + 8} Q${cx} ${y0 - h * 0.55} ${x1 - 4} ${y0 + 8}`, '#8a93a0', 5), front += line(`M${x0 - 6} ${y0} H${x1 + 6}`, st, sw + 3);
    if (o.deco === 'pot') front += line(`M${x0} ${y0 + h * 0.16} h${-w * 0.12} M${x1} ${y0 + h * 0.16} h${w * 0.12}`, st, 11) + line(`M${x0 - 8} ${y0} H${x1 + 8}`, st, sw + 2);
    if (o.deco === 'tap') front += `<rect x="${x1}" y="${y1 - h * 0.2}" width="${Math.max(14, w * 0.09)}" height="${Math.max(12, h * 0.07)}" rx="3" fill="#9aa5b1" stroke="${st}" stroke-width="3"/>`;
    const wy = y1 - o.lv * h, wy0 = y1 - (o.lv0 == null ? o.lv : o.lv0) * h, an = Math.abs(wy - wy0) > 0.5;
    const A = (att, a, b) => an ? `<animate attributeName="${att}" from="${a}" to="${b}" dur="0.7s" fill="freeze"/>` : '';
    let g = back + `<path d="${body}Z" fill="${o.lit ? C_Y : GLASS}" opacity="${o.lit ? 0.5 : 1}"/><path d="${body}Z" fill="${GLASS}" opacity="${o.lit ? 0.5 : 0}"/>`;
    g += `<clipPath id="${id}"><path d="${body}Z"/></clipPath><g clip-path="url(#${id})">`;
    if (o.lv > 0 || an) g += `<rect x="${x0}" y="${wy}" width="${w}" height="${y1 - wy + 2}" fill="${WATER}">${A('y', wy0, wy)}${A('height', y1 - wy0 + 2, y1 - wy + 2)}</rect>` +
      `<rect x="${x0}" y="${wy - 2}" width="${w}" height="4" fill="${SURF}">${A('y', wy0 - 2, wy - 2)}</rect>`;
    // the shares already poured: faint lines (each pour raises the water the same)
    (o.marks || []).forEach(f => { const yy = y1 - f * h; g += `<line x1="${x0}" y1="${yy}" x2="${x1}" y2="${yy}" stroke="#fff" stroke-width="2" opacity=".9"/>`; });
    g += '</g>';
    if (o.half) g += `<line x1="${x0 - 14}" y1="${y1 - h / 2}" x2="${x1 + 14}" y2="${y1 - h / 2}" stroke="${o.halfLit ? C_OB : INK}" stroke-width="${o.halfLit ? 5 : 3}" stroke-dasharray="12 8"/>` +
      `<text x="${x0 + 10}" y="${y1 - h / 2 - 10}" text-anchor="start" font-size="24" font-weight="800" fill="${o.halfLit ? C_OB : GREY}">half</text>`;
    g += `<path d="${body}" fill="none" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round"/>` + front;
    return g;
  }
  // a small cup (the orange scoop or a tally cup): x, y top-left, s size; f: how full (1, 0.5)
  function cupIcon(x, y, s, f, n, ans) {
    const t = `M${x + s * 0.1} ${y + s * 0.12} L${x + s * 0.2} ${y + s} H${x + s * 0.8} L${x + s * 0.9} ${y + s * 0.12}Z`, id = 'pfk' + (++UID);
    let g = `<path d="${t}" fill="#fff"/><clipPath id="${id}"><path d="${t}"/></clipPath><rect clip-path="url(#${id})" x="${x}" y="${y + s * 0.12 + s * 0.88 * (1 - f)}" width="${s}" height="${s}" fill="${C_O}"/>`;
    g += `<path d="${t}" fill="none" stroke="${C_OB}" stroke-width="3" stroke-linejoin="round"/>`;
    if (n != null) g += `<text x="${x + s / 2}" y="${y + s * 0.72}" text-anchor="middle" font-size="${s * 0.46}" font-weight="800" fill="${ans ? BLUE : INK}">${esc(n)}</text>`;
    if (ans) g += `<path d="${t}" fill="none" stroke="${BLUE}" stroke-width="5" stroke-linejoin="round"/>`;
    return g;
  }

  /* ---------------- the set-up */
  function parse(cfg) {
    const c = cfg || {}, cups = Math.max(1, Math.min(20, Math.round(+c.cups || 4)));
    const s = { name: nm(c.container), cups, unit: lc(c.unit) || 'cup', half: !!c.half, rep: Math.max(1, Math.min(3, Math.round(+c.repeat || 1))), cmp: null, p: [[]], done: 0, tgt: 0 };
    if (c.compare && typeof c.compare === 'object') { s.cmp = { name: nm(c.compare.container), cups: Math.max(1, Math.min(20, Math.round(+c.compare.cups || 1))) }; s.p = [[], []]; s.half = false; s.rep = 1; }
    if (c.answer != null && +c.answer !== cups && !s.cmp) s.warn = 'answer ' + c.answer + ' is not cups ' + cups;
    return s;
  }
  const capOf = (s, i) => i ? s.cmp.cups : s.cups;
  const nameOf = (s, i) => i ? s.cmp.name : s.name;
  const lim = (s, i) => s.half ? capOf(s, i) : capOf(s, i) * 2;             // in half cups
  const sum = a => a.reduce((t, x) => t + x, 0);
  const pl = (s, n) => n === 1 ? s.unit : s.unit === 'cup' ? 'cups' : s.unit + 's';
  // half of the cups, in words: "3", "1 and a half", "half a"
  const halfW = c => c % 2 ? (c === 1 ? '½' : `${(c - 1) / 2} and a half`) : String(c / 2);
  const ansOf = s => {
    if (s.cmp) return s.cups === s.cmp.cups ? null : s.cups > s.cmp.cups ? s.name : s.cmp.name;
    return s.half ? halfW(s.cups) : String(s.cups);
  };
  function pour(s, i) {
    const cur = sum(s.p[i]), L = lim(s, i);
    if (cur >= L) return false;
    s.p[i].push(Math.min(2, L - cur)); return true;
  }

  const W = 640, TOPF = { neck: 0.4, bail: 0.32, jug: 0.08 };
  function layout(s) {
    if (!s.cmp) {
      const [, fw, fh, deco] = shp(s.name), b = 250, k = Math.min(270 / (b * fw), 300 / (b * fh) / (1 + (TOPF[deco] || 0)), 1.3);
      return [{ cx: 410, base: 380, w: b * fw * k, h: b * fh * k, deco }];
    }
    const mx = Math.max(s.cups, s.cmp.cups);
    const R = [0, 1].map(i => { const [, fw, fh, deco] = shp(nameOf(s, i)), sc = Math.max(0.36, Math.sqrt(capOf(s, i) / mx)), b = 240 * sc; return { w: b * fw, h: b * fh, deco }; });
    const k = Math.min(1.2, ...R.map(r => Math.min(200 / r.w, 280 / r.h / (1 + (TOPF[r.deco] || 0)))));
    return R.map((r, i) => ({ cx: i ? 520 : 270, base: 380, w: r.w * k, h: r.h * k, deco: r.deco }));
  }

  const def = {
    key: 'pourfill', title: 'Fill with cups', icon: '🥛', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-pourfill', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 860),
    init(cfg) { return parse(cfg); },
    fix(ctx) { const s = ctx.s; s.p = s.p || [[]]; s.done = s.done || 0; s.tgt = s.tgt || 0; },
    hideAnswer(cfg) { const c = Object.assign({}, cfg); delete c.answer; return c; },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink' && k !== 'col') s[k] = n[k]; }); s.all = false; ctx._lv = null; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = [];
      s.p.forEach(a => a.forEach((x, k) => out.push(x === 1 ? 'half' : String(k + 1))));
      if (s.all) { const a = ansOf(s); if (a) out.push(a); }
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null;
      const ans = ansOf(s0); if (ans == null) return null;
      const C = s0.cups, N = s0.name, U = s0.unit, full = c => Array.from({ length: c }, () => 2), count = c => Array.from({ length: c }, (_, k) => k + 1).join(', ');
      const steps = [];
      if (s0.cmp) {
        const C2 = s0.cmp.cups, N2 = s0.cmp.name, big = C > C2 ? [N, C, C2] : [N2, C2, C];
        steps.push({ say: `Fill the ${esc(N)}. Count the ${pl(s0, 2)}: ${SP('y', C)}.`, run: S => { S.p[0] = full(C); S.lit = 0; } });
        steps.push({ say: `Fill the ${esc(N2)}. Count the ${pl(s0, 2)}: ${SP('y', C2)}.`, run: S => { S.p[1] = full(C2); S.lit = 1; } });
        steps.push({ say: `${big[1]} is more than ${big[2]}. The ${SP('a', big[0])} holds more.` + EQ.end(`More ${pl(s0, 2)} fill the ${esc(big[0])}.`, `${B(C)} ${pl(s0, C)}. ${B(C2)} ${pl(s0, C2)}. The ${B(big[0])} holds more.`), run: S => { S.lit = -1; } });
        return { eq: d => `<span class="eq-op">Which holds more?</span>${EQ.a(ans, d)}`, steps, hint: 'Tap a container. Then tap the cup to pour.', hidden: true };
      }
      if (s0.half) {
        const half = Array.from({ length: Math.floor(C / 2) }, () => 2).concat(C % 2 ? [1] : []);
        const cnt = (C >= 2 ? count(Math.floor(C / 2)) : '') + (C % 2 ? (C >= 2 ? ', and a half' : 'half a cup') : '');
        steps.push({ say: `Find the half line on the ${esc(N)}.`, run: S => { S.halfLit = true; } });
        steps.push({ say: `Pour and count: ${cnt}.`, run: S => { S.p[0] = half; } });
        const unitW = C === 1 ? 'cup' : pl(s0, 2);
        steps.push({ say: `Stop at the half line. Half the ${esc(N)} holds ${SP('a', ans)} ${unitW}.` +
          EQ.end(`The ${esc(N)} holds ${C} ${pl(s0, C)}. Half of ${C} is ${esc(ans)}.`, `Half of ${B(C)} is ${B(ans)}.`), run: S => { S.halfLit = false; } });
        return { eq: d => `<span class="eq-op">Half the ${esc(N)} holds</span>${EQ.a(ans, d)}<span class="eq-op">${esc(unitW)}.</span>`, steps, hint: 'Tap the cup to pour. Stop at the half line.', hidden: true };
      }
      const why = `We count the ${pl(s0, 2)} that fill it.`, echo = C === 1 ? `${B(1)} ${esc(U)} fills the ${esc(N)}.` : C <= 7 ? `${count(C)}. ${B(C)} ${pl(s0, C)} fill the ${esc(N)}.` : `${B(C)} ${pl(s0, C)} fill the ${esc(N)}.`;
      steps.push({ say: `Pour 1 ${esc(U)} into the ${esc(N)}.`, run: S => { S.p[0] = [2]; } });
      if (C > 1) steps.push({ say: `Keep pouring. Count: ${count(C)}.`, run: S => { S.p[0] = full(C); } });
      if (s0.rep > 1) {
        steps.push({ say: `The ${esc(N)} is full: ${SP('y', C)} ${pl(s0, C)}. Empty it.`, run: S => { S.p[0] = []; S.done = 1; } });
        steps.push({ say: `Fill it again${s0.rep > 2 ? ', and again' : ''}. Still ${SP('a', C)} ${pl(s0, C)}.` + EQ.end(`The ${esc(N)} holds the same each time.`, `Every time, ${B(C)} ${pl(s0, C)} fill the ${esc(N)}.`), run: S => { S.p[0] = full(C); S.done = s0.rep - 1; } });
      } else steps.push({ say: `The ${esc(N)} is full. It holds ${SP('a', C)} ${pl(s0, C)}.` + EQ.end(why, echo), run: S => { S.p[0] = full(C); } });
      return { eq: d => `<span class="eq-op">The ${esc(N)} holds</span>${EQ.a(C, d)}<span class="eq-op">${esc(pl(s0, C))}.</span>`, steps, hint: s0.rep > 1 ? 'Tap the cup to pour. Full: tap the container to empty it.' : 'Tap the cup to pour it in.', hidden: true };
    },
    draw(ctx) {
      const s = ctx.s, Ls = layout(s), prev = ctx._lv || null, lvNow = [], show = ctx.mode === 'show';
      const ans = ansOf(s), done = !!s.all;
      const rowsMax = s.cmp ? Math.ceil(Math.max(s.cups, s.cmp.cups) / 5) : s.rep;
      const Y1 = (s.cmp ? 432 + rowsMax * 58 : 432 + rowsMax * 74) + 4;
      const Y0 = Math.max(0, Math.min(150, ...Ls.map(L => L.base - L.h * (1 + (TOPF[L.deco] || 0)) - 16))), H = Y1 - Y0;
      let g = `<rect x="0" y="${Y0}" width="${W}" height="${H}" fill="#fff"/><line x1="20" y1="380" x2="${W - 20}" y2="380" stroke="#c9b48f" stroke-width="6" stroke-linecap="round"/>`;
      Ls.forEach((L, i) => {
        const a = s.p[i] || [], tot = sum(a), lv = tot / (capOf(s, i) * 2); lvNow.push(lv);
        const marks = []; let acc = 0; a.forEach(x => { acc += x; if (acc < capOf(s, i) * 2) marks.push(acc / (capOf(s, i) * 2)); });
        const isAns = done && s.cmp && ans === nameOf(s, i), tg = s.cmp && !show && s.tgt === i, lit = s.lit === i;
        const st = isAns ? BLUE : C_YB;
        g += `<g data-c="${i}"><rect x="${L.cx - L.w / 2 - 30}" y="${L.base - L.h * 1.4 - 10}" width="${L.w + 60}" height="${L.h * 1.4 + 50}" fill="transparent"/>`;
        if (tg) g += `<rect x="${L.cx - L.w / 2 - 22}" y="${L.base - L.h - 22}" width="${L.w + 44}" height="${L.h + 34}" rx="18" fill="none" stroke="${C_OB}" stroke-width="3" stroke-dasharray="10 7"/>`;
        g += cont(Object.assign({}, L, { lv, lv0: prev && prev[i] != null ? prev[i] : lv, st, sw: isAns ? 7 : 6, marks, half: s.half && !i, halfLit: s.halfLit, lit }));
        g += `<text x="${L.cx}" y="${L.base + 36}" text-anchor="middle" font-size="28" font-weight="800" fill="${isAns ? BLUE : INK}">${esc(nameOf(s, i))}</text></g>`;
        // the tally cups: one per pour, numbered (a half pour: a half cup); repeat: one row per fill
        if (!s.cmp) {
          const rows = [];
          for (let r = 0; r < s.done; r++) rows.push({ a: Array.from({ length: s.cups }, () => 2), old: true });
          rows.push({ a });
          rows.forEach((R, r) => {
            const n = R.a.length, gap = Math.min(64, (W - 60) / Math.max(1, n)), sz = gap - 8, x0 = Math.max(40, Math.min(W - 20 - n * gap, L.cx - n * gap / 2)), y = 432 + r * 74;
            if (s.rep > 1 && n) g += `<text x="${x0 - 10}" y="${y + 32}" text-anchor="end" font-size="20" font-weight="800" fill="${GREY}">${r + 1}.</text>`;
            g += `<g opacity="${R.old ? 0.6 : 1}">` + R.a.map((x, k) => cupIcon(x0 + k * gap + (gap - sz) / 2, y, sz, x === 1 ? 0.5 : 1, x === 1 ? '½' : k + 1, done && !R.old && k === n - 1)).join('') + '</g>';
          });
        } else {
          const sz = 46, gap = 52;
          a.forEach((x, k) => { const row = Math.floor(k / 5), col = k % 5, nr = Math.min(5, a.length - row * 5); g += cupIcon(L.cx - nr * gap / 2 + col * gap + (gap - sz) / 2, 432 + row * 58, sz, 1, k + 1, false); });
        }
      });
      // the orange cup (the scoop): tips when it pours
      const t0 = Ls[s.cmp ? s.tgt : 0], sx = s.cmp ? 34 : Math.max(30, Math.min(150, t0.cx - t0.w / 2 - 150)), sy = Math.max(Y0 + 30, 380 - Math.max(...Ls.map(L => L.h)) - 10), tip = ctx._tip && !show;
      ctx._tip = false;
      const rot = tip ? `<animateTransform attributeName="transform" type="rotate" values="0 ${sx + 45} ${sy + 45};70 ${sx + 45} ${sy + 45};70 ${sx + 45} ${sy + 45};0 ${sx + 45} ${sy + 45}" keyTimes="0;.3;.7;1" dur="0.9s"/>` : '';
      g += `<g data-scoop="1"><rect x="${sx - 24}" y="${sy - 24}" width="138" height="170" rx="16" fill="${show ? 'transparent' : '#fff7ef'}" stroke="${show ? 'none' : C_OB}" stroke-width="2" stroke-dasharray="6 6"/><g>${rot}${cupIcon(sx, sy, 90, 1, null, false)}</g>` +
        `<text x="${sx + 45}" y="${sy + 128}" text-anchor="middle" font-size="24" font-weight="800" fill="${C_OB}">1 ${esc(s.unit)}</text></g>`;
      ctx._lv = lvNow;
      ctx.v.box.innerHTML = `<svg viewBox="0 ${Y0} ${W} ${H}" xmlns="${NS}" role="img" aria-label="Fill the ${esc(s.name)} with cups">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-scoop], [data-c]',
    partLabel: (ctx, el) => el.dataset.scoop ? 'Tap: pour one cup' : 'The ' + nameOf(ctx.s, +el.dataset.c),
    pourIn(ctx, i) {
      const s = ctx.s, cur = sum(s.p[i]), L = lim(s, i);
      if (cur >= L) { ctx.toast(s.half ? 'Stop at the half line.' : s.rep > 1 && s.done < s.rep - 1 ? 'It is full. Tap it to empty it.' : 'It is full.'); return; }
      ctx._tip = true;
      ctx.act(() => { pour(s, i); });
      if (sum(s.p[i]) >= L) ctx.toast(s.half ? `Half: ${halfW(capOf(s, i))} ${capOf(s, i) === 1 ? 'cup' : pl(s, 2)}.` : `Full! ${capOf(s, i)} ${pl(s, capOf(s, i))}.`);
    },
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = x => el.closest && el.closest(x);
      if (q('[data-scoop]')) return def.pourIn(ctx, s.cmp ? s.tgt : 0);
      const c = q('[data-c]'); if (!c) return;
      const i = +c.dataset.c;
      if (s.cmp) { if (s.tgt !== i) return ctx.act(() => { s.tgt = i; }); return def.pourIn(ctx, i); }
      if (s.rep > 1 && sum(s.p[0]) >= lim(s, 0) && s.done < s.rep - 1) return ctx.act(() => { s.done++; s.p[0] = []; });
      def.pourIn(ctx, 0);
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const which = p => { const s = ctx.s; if (!s.cmp) return 0; return p[0] > 395 ? 1 : 0; };
      window.AwsajW1.gestures(ctx, {
        grab: el => el.closest && el.closest('[data-scoop]') ? { sc: 1 } : null,
        over: (ref, p) => ({ text: `Pour into the ${nameOf(ctx.s, which(p))}`, go: true }),
        drop: (ref, p) => { const s = ctx.s, i = which(p); if (s.cmp) s.tgt = i; def.pourIn(ctx, i); },
        noRing: () => true,
      });
    },
    summary: ctx => ({ name: ctx.s.name, cups: ctx.s.cups, poured: ctx.s.p.map(sum) }),
    help: [{ demo: 'tap', say: 'Tap the orange cup to pour it in. Count the cups.', show: () => ({ tap: true, pts: [] }) }],
    tips: ['Ask "How many cups will fill it?" before pouring. Then count together.', 'Each cup raises the water the same amount.'],
    coach: [HELPBTN],
    parse, ansOf,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { pourfill: ['🥛 Fill with cups', c => TK.open('pourfill', c)] });
})();
