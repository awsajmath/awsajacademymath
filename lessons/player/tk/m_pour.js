/* Kit tool: pour (Pour and compare). New tool (Job 3, 13 Dec; design: Fable 5.2 brief). Home tool for the look: tk/jug.js.
   What it does: 1 to 3 containers on one shelf. Pour mode: drag one container onto another and the water moves (the total is
   kept; the level comes from the amount, not the height, so a tall glass and a wide glass differ). Scoops mode: fill each
   container one scoop at a time (a cup of water, a stone, a brick, a pine cone); each scoop is one equal share with a numbered
   badge, so the class counts how many fill it and which holds more.
   Why it was made: 553 lesson set-ups (21 lessons) name pour, and the jug tool only shows levels.
   Set-ups (as the lessons write them):
     { containers: ['cup', 'bucket'], levels: [1, 0], mode: 'pour', ask: 'more' | 'full' | 'empty' }   (ask may be missing)
     { containers: ['bucket', 'bottle'], mode: 'scoops', holds: [8, 5], scoop: 'cup' | 'stone' | 'brick' | 'pine cone', ask }
     (scoops: the levels are ignored, the containers start empty)
   Touch (Try it): pour mode: drag a container onto another = it pours; tap a container = pick it as the answer. Scoops: tap
   (or drag) the scoop = one scoop goes into the picked container (tap a container to pick it); it stops when full.
   Show me: which holds more (pour one into the other, or count the scoops), how many scoops fill it, which one is full or
   empty, which glass has more water (same glasses only). Null: no ask and different containers (unless one is full and one empty: then pour), equal levels or holds. */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK) return;
  const { esc, NS, HELPBTN, size } = TK.util;
  const BLUE = '#1857b8', INK = '#1d2733', GREY = '#8a93a0', C_Y = '#fde68a', C_YB = '#d4a514', C_O = '#ffd8b5', C_OB = '#e07a1f';
  const WATER = '#bfeef5', SURF = '#5cc6d6', GLASS = '#f7fbfe';
  const SP = (c, x) => `<span class="dm-${c}">${esc(x)}</span>`;
  const B = x => `<b>${esc(x)}</b>`;
  const lc = w => String(w == null ? '' : w).trim().toLowerCase();
  const EQ = TK.EQ;
  const r3 = v => Math.round(v * 1000) / 1000;
  const plw = w => /(s|sh|ch|x)$/.test(w) ? w + 'es' : w + 's';
  const pl = (w, n) => n === 1 ? w : plw(w);
  const list = n => n <= 8 ? Array.from({ length: n }, (_, k) => k + 1).join(', ') : '1, 2, 3, ... ' + n;
  let UID = 0;

  /* ---------------- containers (shape by name) */
  const SHP = [['tall', 0.6, 85, 270, ''], ['wide', 1.4, 230, 135, ''], ['bottle', 0.8, 100, 175, 'neck'], ['bucket', 1.2, 190, 215, 'bail'], ['tank', 1.4, 250, 260, 'tap'],
    ['pot', 1.35, 210, 150, 'pot'], ['jug', 1, 150, 215, 'jug'], ['pitcher', 1, 150, 215, 'jug'], ['mug', 0.85, 110, 105, 'mug'], ['cup', 0.85, 110, 105, 'mug'],
    ['big', 1.15, 140, 185, ''], ['small', 0.8, 85, 120, ''], ['glass', 0.85, 95, 150, ''], ['bowl', 1.4, 200, 110, '']];
  // "big cup" / "small bottle": the container's own shape, drawn bigger or smaller (18 Dec: both drew the same size)
  const SZ = n => /\b(big|large|giant)\b/.test(n) ? 1.3 : /\b(small|little|tiny)\b/.test(n) ? 0.7 : 1;
  const shp = name => {
    const n = lc(name), own = SHP.find(r => r[0] !== 'big' && r[0] !== 'small' && n.includes(r[0]));
    if (!own) return SHP.find(r => n.includes(r[0])) || ['', 1, 120, 150, ''];
    const f = SZ(n); return f === 1 ? own : [own[0], own[1] * f, own[2] * f, own[3] * f, own[4]];
  };
  const LESS = a => /^(less|least|fewer|fewest|smaller|smallest)$/.test(a);
  const nm = name => { const n = lc(name) || 'glass'; return /^(tall|wide|small|big)$/.test(n) ? n + ' glass' : n; };
  const EXT = { mug: [0, 0.42], jug: [0.18, 0.42], pot: [0.14, 0.14], bail: [0.05, 0.05], tap: [0, 0.1] };
  function cont(o) {
    const x0 = o.cx - o.w / 2, x1 = o.cx + o.w / 2, y0 = o.base - o.h, y1 = o.base, w = o.w, h = o.h, r = Math.min(18, w * 0.15), cx = o.cx, st = o.st || INK, sw = o.sw || 5;
    const body = `M${x0} ${y0} V${y1 - r} Q${x0} ${y1} ${x0 + r} ${y1} H${x1 - r} Q${x1} ${y1} ${x1} ${y1 - r} V${y0}`, id = 'poc' + (++UID);
    let back = '', front = '';
    const line = (d, c, wd) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${wd}" stroke-linecap="round" stroke-linejoin="round"/>`;
    const hs = Math.min(h * 0.58, 120), hw = Math.min(w * 0.42, 60);
    if (o.deco === 'mug' || o.deco === 'jug') front += line(`M${x1} ${y0 + h * 0.16} c${hw} 0 ${hw} ${hs} 0 ${hs}`, st, 9);
    if (o.deco === 'jug') back += `<path d="M${x0} ${y0 + 28} L${x0 - w * 0.17} ${y0 - 6} L${x0 + w * 0.12} ${y0}Z" fill="${GLASS}" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round"/>`;
    if (o.deco === 'neck') front += line(`M${x0} ${y0} Q${x0} ${y0 - h * 0.13} ${cx - w * 0.2} ${y0 - h * 0.19} V${y0 - h * 0.32} M${x1} ${y0} Q${x1} ${y0 - h * 0.13} ${cx + w * 0.2} ${y0 - h * 0.19} V${y0 - h * 0.32}`, st, sw) +
      `<rect x="${cx - w * 0.24}" y="${y0 - h * 0.38}" width="${w * 0.48}" height="${h * 0.07}" rx="4" fill="#9aa5b1" stroke="${st}" stroke-width="3"/>`;
    if (o.deco === 'bail') back += line(`M${x0 + 4} ${y0 + 8} Q${cx} ${y0 - h * 0.55} ${x1 - 4} ${y0 + 8}`, '#8a93a0', 5), front += line(`M${x0 - 6} ${y0} H${x1 + 6}`, st, sw + 3);
    if (o.deco === 'pot') front += line(`M${x0} ${y0 + h * 0.16} h${-w * 0.12} M${x1} ${y0 + h * 0.16} h${w * 0.12}`, st, 11) + line(`M${x0 - 8} ${y0} H${x1 + 8}`, st, sw + 2);
    if (o.deco === 'tap') front += `<rect x="${x1}" y="${y1 - h * 0.2}" width="${Math.max(14, w * 0.09)}" height="${Math.max(12, h * 0.07)}" rx="3" fill="#9aa5b1" stroke="${st}" stroke-width="3"/>`;
    const wy = y1 - o.lv * h, wy0 = y1 - (o.lv0 == null ? o.lv : o.lv0) * h, an = Math.abs(wy - wy0) > 0.5;
    const A = (att, a, b) => an ? `<animate attributeName="${att}" from="${a}" to="${b}" dur="0.7s" fill="freeze"/>` : '';
    let g = back + `<path d="${body}Z" fill="${o.lit ? '#fff6d6' : GLASS}"/>`;
    g += `<clipPath id="${id}"><path d="${body}Z"/></clipPath><g clip-path="url(#${id})">`;
    if (o.lv > 0 || an) g += `<rect x="${x0}" y="${wy}" width="${w}" height="${y1 - wy + 2}" fill="${WATER}">${A('y', wy0, wy)}${A('height', y1 - wy0 + 2, y1 - wy + 2)}</rect>` +
      `<rect x="${x0}" y="${wy - 2}" width="${w}" height="4" fill="${SURF}">${A('y', wy0 - 2, wy - 2)}</rect>`;
    (o.marks || []).forEach(f => { const yy = y1 - f * h; g += `<line x1="${x0}" y1="${yy}" x2="${x1}" y2="${yy}" stroke="#fff" stroke-width="2" opacity=".9"/>`; });
    g += (o.inner || '') + '</g>';
    g += `<path d="${body}" fill="none" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round"/>` + front;
    return g;
  }
  // the scoop's picture in a box x, y, s (orange: the thing that goes in)
  function scoopPic(kind, x, y, s, f) {
    const k = lc(kind);
    if (/stone|rock|pebble/.test(k)) return `<ellipse cx="${x + s / 2}" cy="${y + s * 0.6}" rx="${s * 0.42}" ry="${s * 0.3}" fill="${f || C_O}" stroke="${C_OB}" stroke-width="3"/>`;
    if (/brick|block/.test(k)) return `<rect x="${x + s * 0.08}" y="${y + s * 0.32}" width="${s * 0.84}" height="${s * 0.46}" rx="4" fill="${f || C_O}" stroke="${C_OB}" stroke-width="3"/>`;
    if (/cone|acorn/.test(k)) return `<path d="M${x + s / 2} ${y + s * 0.1} C${x + s * 0.95} ${y + s * 0.35} ${x + s * 0.8} ${y + s * 0.95} ${x + s / 2} ${y + s * 0.95} C${x + s * 0.2} ${y + s * 0.95} ${x + s * 0.05} ${y + s * 0.35} ${x + s / 2} ${y + s * 0.1}Z" fill="${f || C_O}" stroke="${C_OB}" stroke-width="3"/>` +
      `<path d="M${x + s * 0.25} ${y + s * 0.45} L${x + s / 2} ${y + s * 0.6} L${x + s * 0.75} ${y + s * 0.45} M${x + s * 0.25} ${y + s * 0.68} L${x + s / 2} ${y + s * 0.82} L${x + s * 0.75} ${y + s * 0.68}" fill="none" stroke="${C_OB}" stroke-width="2.5"/>`;
    const t = `M${x + s * 0.1} ${y + s * 0.12} L${x + s * 0.2} ${y + s} H${x + s * 0.8} L${x + s * 0.9} ${y + s * 0.12}Z`;
    return `<path d="${t}" fill="${f || C_O}" stroke="${C_OB}" stroke-width="3" stroke-linejoin="round"/>`;
  }
  const isLiquid = k => !/stone|rock|pebble|brick|block|cone|acorn/.test(lc(k));

  /* ---------------- the set-up */
  function parse(cfg) {
    const c = cfg || {}, names = (Array.isArray(c.containers) ? c.containers : ['glass', 'glass']).slice(0, 3).map(String);
    if (!names.length) names.push('glass');
    const scoops = lc(c.mode) === 'scoops' || (Array.isArray(c.holds) && lc(c.mode) !== 'pour');
    const lv = Array.isArray(c.levels) ? c.levels : [], ho = Array.isArray(c.holds) ? c.holds : [];
    const scoop = lc(c.scoop) || 'cup';
    const C = names.map((n, i) => {
      let name = nm(n); const holds = Math.max(1, Math.min(12, Math.round(+ho[i] || +ho[0] || 4)));
      if (scoops && names.length === 1 && lc(name) === scoop && holds > 1) name = 'big ' + name;
      return { name, lv: scoops ? 0 : Math.max(0, Math.min(1, +lv[i] || 0)), holds, n: 0 };
    });
    return { mode: scoops ? 'scoops' : 'pour', C, ask: lc(c.ask), scoop, liquid: isLiquid(scoop), pick: -1, tgt: 0, lit: [], arrow: null };
  }
  const POS = n => n === 2 ? ['left', 'right'] : ['left', 'middle', 'right'];
  const lab = (s, i) => { const n = s.C[i].name, same = s.C.filter(c => c.name === n).length > 1; return same ? POS(s.C.length)[i] + ' ' + n : n; };
  const allSame = s => s.C.every(c => c.name === s.C[0].name);
  const word = v => v >= 0.97 ? 'full' : v <= 0.03 ? 'empty' : null;

  const W0 = 640, BASE = 380;
  function layout(s) {
    const n = s.C.length, items = [];
    if (s.mode === 'pour') {
      const R = s.C.map(c => { const [, , w, h, deco] = shp(c.name); return { w, h, deco }; });
      const tot = R.reduce((t, r) => t + r.w * (1 + (EXT[r.deco] || [0, 0])[0] + (EXT[r.deco] || [0, 0])[1]), 0) + 70 * (n - 1);
      const k = Math.min(n === 1 ? 1.6 : 1.5, 680 / tot, 300 / Math.max(...R.map(r => r.h * (r.deco === 'neck' ? 1.4 : r.deco === 'bail' ? 1.3 : 1)))), W = Math.max(460, tot * k + 80);
      let x = (W - tot * k) / 2;
      R.forEach(r => { const e = EXT[r.deco] || [0, 0]; x += r.w * k * e[0]; items.push({ cx: x + r.w * k / 2, base: BASE, w: r.w * k, h: r.h * k, deco: r.deco }); x += r.w * k * (1 + e[1]) + 70; });
      return { W, items };
    }
    // scoops: the same area per scoop in every container (equal shares), one band a scoop
    const R = s.C.map(c => { const [, f, , , deco] = shp(c.name); return { w: (n > 2 ? 125 : 150) * f, deco, holds: c.holds }; });
    const K = Math.min(...R.map(r => Math.min(280 * r.w / r.holds, 70 * r.w)));
    const tot = R.reduce((t, r) => t + r.w * (1 + (EXT[r.deco] || [0, 0])[0] + (EXT[r.deco] || [0, 0])[1]), 0) + 70 * (n - 1);
    const W = Math.max(W0, 190 + tot + 40);
    let x = 190 + (W - 190 - 30 - tot) / 2;
    R.forEach(r => { const e = EXT[r.deco] || [0, 0]; x += r.w * e[0]; items.push({ cx: x + r.w / 2, base: BASE, w: r.w, h: K * r.holds / r.w, deco: r.deco }); x += r.w * (1 + e[1]) + 70; });
    return { W, items };
  }
  const capOf = (L, i) => L.items[i].w * L.items[i].h;
  function pourAB(s, a, b) {
    const L = layout(s), ca = capOf(L, a), cb = capOf(L, b), vol = s.C[a].lv * ca, room = (1 - s.C[b].lv) * cb, mv = Math.min(vol, room);
    if (mv <= 1e-6) return false;
    s.C[a].lv = r3(Math.max(0, s.C[a].lv - mv / ca)); s.C[b].lv = r3(Math.min(1, s.C[b].lv + mv / cb));
    return true;
  }

  /* ---------------- Show me plans */
  function plan(s0) {
    const C = s0.C, n = C.length, U = s0.scoop, fit = s0.liquid ? 'Pour' : 'Put';
    if (s0.mode === 'scoops') {
      if (n === 1) {
        const H = C[0].holds, N = C[0].name, steps = [];
        steps.push({ say: `${fit} 1 ${esc(U)} into the ${esc(N)}.`, run: S => { S.C[0].n = 1; } });
        if (H > 1) steps.push({ say: `Keep ${s0.liquid ? 'pouring' : 'going'}. Count: ${list(H)}.`, run: S => { S.C[0].n = H; } });
        const echo = H === 1 ? `${B(1)} ${esc(U)} fills the ${esc(N)}.` : H <= 6 ? `${list(H)}. ${B(H)} ${esc(plw(U))} fill the ${esc(N)}.` : `${B(H)} ${esc(plw(U))} fill the ${esc(N)}.`;
        steps.push({ say: `The ${esc(N)} is full. It holds ${SP('a', H)} ${esc(pl(U, H))}.` + EQ.end(`We count the ${esc(plw(U))} that fill it.`, echo), run: S => { S.C[0].n = H; } });
        return { eq: d => `<span class="eq-op">The ${esc(N)} holds</span>${EQ.a(H, d)}<span class="eq-op">${esc(pl(U, H))}.</span>`, steps, hint: `Tap the ${U} to ${s0.liquid ? 'pour it in' : 'put it in'}. Count.`, hidden: true };
      }
      const hs = C.map(c => c.holds), lo = LESS(s0.ask), mx = lo ? Math.min(...hs) : Math.max(...hs);
      if (hs.filter(h => h === mx).length > 1) return null;
      const ai = hs.indexOf(mx), A = lab(s0, ai), most = lo ? (n > 2 ? 'the least' : 'less') : (n > 2 ? 'the most' : 'more'), steps = [];
      C.forEach((c, i) => steps.push({ say: `Fill the ${esc(lab(s0, i))}. Count the ${esc(plw(U))}: ${SP('y', c.holds)}.`, run: S => { S.C[i].n = c.holds; S.lit = [i]; } }));
      const other = hs.filter((_, i) => i !== ai), cmpS = n === 2 ? `${mx} is ${lo ? 'less' : 'more'} than ${other[0]}.` : `${mx} is the ${lo ? 'least' : 'most'}.`;
      steps.push({ say: `${cmpS} The ${SP('a', A)} holds ${most}.` + EQ.end(lo ? `Fewer ${esc(plw(U))} fill the ${esc(A)}.` : `More ${esc(plw(U))} go in the ${esc(A)}.`, hs.map(h => `${B(h)} ${esc(pl(U, h))}.`).join(' ') + ` The ${B(A)} holds ${most}.`), run: S => { S.lit = []; } });
      return { eq: d => `<span class="eq-op">Which holds ${most}?</span>${EQ.a(A, d)}`, steps, hint: `Tap a container. Then tap the ${U}.`, hidden: true };
    }
    const L = layout(s0), ask = s0.ask;
    // no ask, two different containers, one full and one empty: pour one into the other (which holds more?)
    const pair = !ask && n === 2 && !allSame(s0) && C.some(c => word(c.lv) === 'full') && C.some(c => word(c.lv) === 'empty');
    const lo = LESS(ask);
    const fa = C.findIndex(c => word(c.lv) === 'full'), fb = C.findIndex((c, i) => i !== fa && word(c.lv) === 'empty');
    // "less" with the same glasses and no full/empty pair: which has less water (below)
    if ((ask === 'more' || ask === 'most' || lo || pair) && !(lo && allSame(s0) && (n !== 2 || fa < 0 || fb < 0))) {
      if (n !== 2) return null;
      const a = fa, b = fb;
      if (a < 0 || b < 0) return null;
      const ca = capOf(L, a), cb = capOf(L, b); if (Math.abs(ca - cb) < 1) return null;
      const An = lab(s0, a), Bn = lab(s0, b), big = lo ? (cb > ca ? An : Bn) : (cb > ca ? Bn : An), steps = [];
      steps.push({ say: `The ${esc(An)} is full. The ${esc(Bn)} is empty.`, run: S => { S.lit = [a]; } });
      steps.push({ say: `Pour the ${esc(An)} into the ${esc(Bn)}.`, run: S => { pourAB(S, a, b); S.lit = []; S.arrow = [a, b]; } });
      if (lo) {
        if (cb > ca) steps.push({ say: `The ${esc(Bn)} is not full. The ${SP('a', An)} holds less.` + EQ.end(`All the ${esc(An)}'s water fits, with room left over.`, `Room left in the ${esc(Bn)}. The ${B(An)} holds less.`), run: S => { S.arrow = null; } });
        else steps.push({ say: `The ${esc(Bn)} is full. Water is left in the ${esc(An)}. The ${SP('a', Bn)} holds less.` + EQ.end(`Not all the water fits in the ${esc(Bn)}.`, `Water is left over. The ${B(Bn)} holds less.`), run: S => { S.arrow = null; } });
      } else if (cb > ca) steps.push({ say: `The ${esc(Bn)} is not full. The ${SP('a', Bn)} holds more.` + EQ.end(`The ${esc(An)}'s water fits. The ${esc(Bn)} still has room.`, `Room left in the ${esc(Bn)}. The ${B(Bn)} holds more.`), run: S => { S.arrow = null; } });
      else steps.push({ say: `The ${esc(Bn)} is full. Water is left in the ${esc(An)}. The ${SP('a', An)} holds more.` + EQ.end(`Not all the water fits in the ${esc(Bn)}.`, `Water is left over. The ${B(An)} holds more.`), run: S => { S.arrow = null; } });
      return { eq: d => `<span class="eq-op">Which holds ${lo ? 'less' : 'more'}?</span>${EQ.a(big, d)}`, steps, hint: 'Drag one container onto the other to pour.', hidden: true };
    }
    if (ask === 'full' || ask === 'empty') {
      if (n === 1) {
        const w = word(C[0].lv), N = C[0].name; if (!w) return null;
        const steps = [{ say: `Look at the water in the ${esc(N)}.`, run: S => { S.lit = [0]; } },
          w === 'full' ? { say: `The water is at the top. The ${esc(N)} is ${SP('a', 'full')}.` + EQ.end('The water reaches the top.', `Water to the top. The ${esc(N)} is ${B('full')}.`), run: S => { S.lit = []; } }
            : { say: `There is no water. The ${esc(N)} is ${SP('a', 'empty')}.` + EQ.end('There is no water in it.', `No water. The ${esc(N)} is ${B('empty')}.`), run: S => { S.lit = []; } }];
        return { eq: d => `<span class="eq-op">The ${esc(N)} is</span>${EQ.a(w, d)}`, steps, hint: 'Drag it onto the shelf to pour it out. Tap it.', hidden: true };
      }
      const hits = C.map((c, i) => word(c.lv) === ask ? i : -1).filter(i => i >= 0); if (hits.length !== 1) return null;
      const i = hits[0], A = lab(s0, i), one = allSame(s0) ? C[0].name : 'one';
      const steps = [{ say: `Look at the water in each ${esc(one)}.`, run: S => { S.lit = S.C.map((_, k) => k); } },
        ask === 'full' ? { say: `The ${SP('a', A)} has water to the top. It is full.` + EQ.end('Full means water to the top.', `Water to the top means ${B('full')}.`), run: S => { S.lit = []; } }
          : { say: `The ${SP('a', A)} has no water. It is empty.` + EQ.end('Empty means no water.', `No water means ${B('empty')}.`), run: S => { S.lit = []; } }];
      return { eq: d => `<span class="eq-op">Which ${esc(one)} is ${ask}?</span>${EQ.a(A, d)}`, steps, hint: 'Tap the one you pick. Drag one onto another to pour.', hidden: true };
    }
    // no ask: the same containers with different water: which has more water?
    if (n < 2 || !allSame(s0)) return null;
    const lv = C.map(c => c.lv), mx = lo ? Math.min(...lv) : Math.max(...lv); if (lv.filter(v => Math.abs(v - mx) < 0.02).length > 1) return null;
    const i = lv.indexOf(mx), A = lab(s0, i), N = C[0].name, more = lo ? (n > 2 ? 'the least' : 'less') : (n > 2 ? 'the most' : 'more');
    const hi = lo ? (n > 2 ? 'lowest' : 'lower') : (n > 2 ? 'highest' : 'higher');
    const steps = [{ say: `The ${esc(plw(N))} are the same size. Look at the water.`, run: S => { S.lit = S.C.map((_, k) => k); } },
      { say: `The water is ${hi} in the ${SP('a', A)}. It has ${more} water.` + EQ.end(`Same size ${esc(plw(N))}: ${lo ? 'lower water means less' : 'higher water means more'}.`, `Same ${esc(plw(N))}. ${cap1(lo ? 'lower' : 'higher')} water. ${cap1(more)} water.`), run: S => { S.lit = []; } }];
    return { eq: d => `<span class="eq-op">Which ${esc(N)} has ${more} water?</span>${EQ.a(A, d)}`, steps, hint: 'Drag one onto another to pour. Tap the one you pick.', hidden: true };
  }
  const cap1 = w => w.charAt(0).toUpperCase() + w.slice(1);
  // the answer container (from the set-up as it opened): its index, or -1
  const ansIdx = ctx => {
    if (ctx._aiK === ctx.start) return ctx._ai;
    ctx._aiK = ctx.start; ctx._ai = -1;
    const s = JSON.parse(ctx.start || 'null'), p = s && plan(s); if (!p) return -1;
    const last = p.steps[p.steps.length - 1].say, m = last.match(/<span class="dm-a">([^<]*)<\/span>/); if (!m) return -1;
    const t = m[1]; ctx._ai = s.C.findIndex((_, i) => esc(lab(s, i)) === t); return ctx._ai;
  };

  const def = {
    key: 'pour', title: 'Pour and compare', icon: '🫗', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-pour', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 900),
    init(cfg) { return parse(cfg); },
    fix(ctx) { const s = ctx.s; s.lit = s.lit || []; if (s.pick == null) s.pick = -1; s.tgt = s.tgt || 0; },
    hideAnswer(cfg) { return Object.assign({}, cfg); },
    read() { return []; },
    controls(ctx) {
      const s = ctx.s;
      return [{ t: 'btn', k: 'clear', label: 'Start again', ic: 'rotate-ccw', clear: true, run: () => { const n = JSON.parse(ctx.start || 'null'); if (n) Object.keys(n).forEach(k => { if (k !== 'ink' && k !== 'col') s[k] = n[k]; }); s.all = false; } }];
    },
    shows(ctx) {
      const s = ctx.s, out = s.C.map(c => c.name);
      if (s.mode === 'scoops') s.C.forEach(c => { for (let k = 1; k <= c.n; k++) out.push(String(k)); });
      return out;
    },
    steps(ctx) { const p = def.demo(ctx, {}); return p ? p.steps.map(x => ({ say: x.say.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(), run: x.run })) : []; },
    demo(ctx) { const s0 = JSON.parse(ctx.start || 'null'); return s0 ? plan(s0) : null; },
    draw(ctx) {
      const s = ctx.s, L = layout(s), W = L.W, show = ctx.mode === 'show', prev = ctx._lv, now = [];
      const ai = s.all ? ansIdx(ctx) : -1, wordAns = s.all && s.mode === 'pour' && s.C.length === 1;
      const top = Math.min(...L.items.map(it => it.base - it.h * (it.deco === 'neck' ? 1.4 : it.deco === 'bail' ? 1.32 : 1.08))) - 20;
      const Y0 = Math.max(0, Math.min(200, top - (s.arrow || ctx._arrow ? 70 : 0))), Y1 = BASE + 56, H = Y1 - Y0;
      let g = `<rect x="0" y="${Y0}" width="${W}" height="${H}" fill="#fff"/><line x1="16" y1="${BASE}" x2="${W - 16}" y2="${BASE}" stroke="#c9b48f" stroke-width="6" stroke-linecap="round"/>`;
      L.items.forEach((it, i) => {
        const c = s.C[i], lv = s.mode === 'scoops' ? c.n / c.holds : c.lv; now.push(lv);
        const isA = ai === i || wordAns, pk = !show && s.pick === i, tg = !show && s.mode === 'scoops' && s.C.length > 1 && s.tgt === i;
        const pkOk = pk && ansIdx(ctx) === i;
        let inner = '', marks = [];
        if (s.mode === 'scoops') {
          const bh = it.h / c.holds, x0 = it.cx - it.w / 2;
          for (let k = 1; k <= c.n; k++) {
            const yb = it.base - k * bh, ycen = yb + bh / 2, last = k === c.n && c.n === c.holds && s.all && s.C.length === 1;
            const isz = Math.min(bh * 1.3, it.w * 0.62); if (!s.liquid) inner += scoopPic(s.scoop, it.cx + it.w * 0.1 - isz / 2, ycen - isz * 0.6, isz, '#f5c9a0');
            else if (k < c.n) marks.push(k / c.holds);
            const rr = Math.min(15, bh * 0.42);
            inner += `<circle cx="${x0 + rr + 8}" cy="${ycen}" r="${rr}" fill="${last ? '#fff' : C_O}" stroke="${last ? BLUE : C_OB}" stroke-width="${last ? 4 : 2.5}"/><text x="${x0 + rr + 8}" y="${ycen + rr * 0.38}" text-anchor="middle" font-size="${rr * 1.1}" font-weight="800" fill="${last ? BLUE : INK}">${k}</text>`;
          }
        }
        g += `<g data-c="${i}"><rect x="${it.cx - it.w / 2 - 24}" y="${it.base - it.h - 30}" width="${it.w + 48}" height="${it.h + 74}" fill="transparent"/>`;
        if (tg) g += `<rect x="${it.cx - it.w / 2 - 18}" y="${it.base - it.h - 18}" width="${it.w + 36}" height="${it.h + 30}" rx="16" fill="none" stroke="${C_OB}" stroke-width="3" stroke-dasharray="10 7"/>`;
        if (pk) g += `<rect x="${it.cx - it.w / 2 - 18}" y="${it.base - it.h - 18}" width="${it.w + 36}" height="${it.h + 30}" rx="16" fill="none" stroke="${pkOk ? BLUE : INK}" stroke-width="4" stroke-dasharray="${pkOk ? '' : '10 7'}"/>`;
        g += cont(Object.assign({}, it, { lv: s.mode === 'scoops' && !s.liquid ? 0 : lv, lv0: prev && prev[i] != null && prev.length === s.C.length ? (s.mode === 'scoops' && !s.liquid ? 0 : prev[i]) : null, st: isA ? BLUE : INK, sw: isA ? 7 : 5, lit: (s.lit || []).includes(i), marks, inner }));
        g += `<text x="${it.cx}" y="${BASE + 38}" text-anchor="middle" font-size="28" font-weight="800" fill="${isA && !wordAns ? BLUE : INK}">${esc(c.name)}</text></g>`;
      });
      // the pour: an orange arrow from one container to the other (a Show me step, or just after a drag)
      const ar = s.arrow || ctx._arrow;
      if (ar && L.items[ar[0]] && L.items[ar[1]]) {
        const A = L.items[ar[0]], Bi = L.items[ar[1]], ya = A.base - A.h - 14, yb = Bi.base - Bi.h - 14, ym = Math.min(ya, yb) - 60, dir = Bi.cx > A.cx ? 1 : -1;
        const fade = !s.arrow ? `<animate attributeName="opacity" values="1;1;0" keyTimes="0;.6;1" dur="1.6s" fill="freeze"/>` : '';
        g += `<g pointer-events="none">${fade}<path d="M${A.cx} ${ya} Q${(A.cx + Bi.cx) / 2} ${ym} ${Bi.cx - dir * 10} ${yb - 6}" fill="none" stroke="${C_OB}" stroke-width="7" stroke-linecap="round"/>` +
          `<path d="M${Bi.cx} ${yb + 4} l${-dir * 6 - 12} -20 l${dir * 26} 2z" fill="${C_OB}"/></g>`;
      }
      ctx._arrow = null;
      // the scoop (scoops mode): on the left, tap or drag it
      if (s.mode === 'scoops') {
        const sx = 40, sy = BASE - 190, tip = ctx._tip && !show; ctx._tip = false;
        const rot = tip ? `<animateTransform attributeName="transform" type="rotate" values="0 ${sx + 50} ${sy + 50};60 ${sx + 50} ${sy + 50};60 ${sx + 50} ${sy + 50};0 ${sx + 50} ${sy + 50}" keyTimes="0;.3;.7;1" dur="0.9s"/>` : '';
        g += `<g data-scoop="1"><rect x="${sx - 22}" y="${sy - 22}" width="144" height="180" rx="16" fill="${show ? 'transparent' : '#fff7ef'}" stroke="${show ? 'none' : C_OB}" stroke-width="2" stroke-dasharray="6 6"/><g>${rot}${scoopPic(s.scoop, sx, sy, 100)}</g>` +
          `<text x="${sx + 50}" y="${sy + 140}" text-anchor="middle" font-size="24" font-weight="800" fill="${C_OB}">1 ${esc(s.scoop)}</text></g>`;
      }
      ctx._lv = now;
      ctx.v.box.innerHTML = `<svg viewBox="0 ${Y0} ${W} ${H}" xmlns="${NS}" role="img" aria-label="Containers: ${esc(s.C.map(c => c.name).join(', '))}">${g}</svg>`;
      size(ctx, W, H);
    },
    parts: '[data-scoop], [data-c]',
    partLabel: (ctx, el) => el.dataset.scoop ? 'Tap: put one in' : 'The ' + lab(ctx.s, +el.dataset.c),
    scoopIn(ctx, i) {
      const s = ctx.s; let t = i;
      if (s.C[t].n >= s.C[t].holds) { if (i !== s.tgt) return ctx.toast('It is full.'); t = s.C.findIndex(c => c.n < c.holds); if (t < 0) return ctx.toast('They are all full.'); }
      ctx._tip = true;
      ctx.act(() => { s.tgt = t; s.C[t].n++; });
      const c = s.C[t]; if (c.n >= c.holds) ctx.toast(`Full! ${c.holds} ${pl(s.scoop, c.holds)}.`);
    },
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s, q = x => el.closest && el.closest(x);
      if (s.mode === 'scoops') {
        if (q('[data-scoop]')) return def.scoopIn(ctx, s.tgt);
        const c = q('[data-c]'); if (c) { const i = +c.dataset.c; if (s.C.length === 1 || s.tgt === i) return def.scoopIn(ctx, i); return ctx.act(() => { s.tgt = i; }); }
        return;
      }
      const c = q('[data-c]'); if (!c) return;
      const i = +c.dataset.c;
      if (s.C.length === 1) { const w = word(s.C[0].lv); return ctx.toast(`The ${s.C[0].name} is ${w || (s.C[0].lv > 0.5 ? 'more than half full' : 'less than half full')}.`); }
      ctx.act(() => { s.pick = s.pick === i ? -1 : i; });
      const a = ansIdx(ctx);
      if (s.pick === i && a >= 0) ctx.toast(a === i ? 'Yes!' : 'Look again.');
    },
    mount(ctx) {
      if (!window.AwsajW1 || !window.AwsajW1.gestures) return;
      const at = p => { const L = layout(ctx.s); let b = -1, bd = 1e9; L.items.forEach((it, i) => { const d = Math.abs(p[0] - it.cx) - it.w / 2; if (d < bd) { bd = d; b = i; } }); return bd < 60 ? b : -1; };
      window.AwsajW1.gestures(ctx, {
        grab: el => { const s = ctx.s; if (el.closest && el.closest('[data-scoop]')) return s.mode === 'scoops' ? { sc: 1 } : null; const c = el.closest && el.closest('[data-c]'); return c && s.mode === 'pour' ? { i: +c.dataset.c } : null; },
        over: (ref, p) => { const s = ctx.s, j = at(p); if (ref.sc) return j >= 0 ? { text: `Into the ${lab(s, j)}`, go: true } : null; if (s.C.length === 1) return { text: 'Pour it out', go: true }; return j >= 0 && j !== ref.i ? { text: `Pour into the ${lab(s, j)}`, go: true } : null; },
        drop: (ref, p) => {
          const s = ctx.s, j = at(p);
          if (ref.sc) { if (j < 0) return ctx.draw(); if (s.C.length > 1) s.tgt = j; return def.scoopIn(ctx, j); }
          if (s.C.length === 1) { if (s.C[0].lv <= 0) { ctx.toast('It is empty.'); return ctx.draw(); } return ctx.act(() => { s.C[0].lv = 0; }); }
          if (j < 0 || j === ref.i) return ctx.draw();
          if (s.C[ref.i].lv <= 0.001) { ctx.toast('It is empty.'); return ctx.draw(); }
          if (s.C[j].lv >= 0.999) { ctx.toast('It is full.'); return ctx.draw(); }
          ctx._arrow = [ref.i, j];
          ctx.act(() => pourAB(s, ref.i, j));
        },
        noRing: () => true,
      });
    },
    summary: ctx => ({ mode: ctx.s.mode, levels: ctx.s.C.map(c => c.lv), scoops: ctx.s.C.map(c => c.n), pick: ctx.s.pick }),
    help: [{ demo: 'drag', say: 'Drag a container onto another to pour. Tap one to pick it.', show: () => ({ pts: [] }) }],
    tips: ['Ask "Which holds more? How can we find out?" Pour, or count the scoops.', 'Say "holds more", not "is bigger": a tall glass can hold less.'],
    coach: [HELPBTN],
    parse, plan,
  };
  TK.define(def);
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { pour: ['🫗 Pour and compare', c => TK.open('pour', c)] });
})();
