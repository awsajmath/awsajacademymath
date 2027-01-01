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
    let g = back + (o.lit ? `<path d="${body}" fill="none" stroke="#f2c14b" stroke-width="${sw + 14}" stroke-linejoin="round"/>` : '') + `<path d="${body}Z" fill="${GLASS}"/>`;
    g += `<clipPath id="${id}"><path d="${body}Z"/></clipPath><g clip-path="url(#${id})">`;
    if (o.lv > 0 || an) g += `<rect x="${x0}" y="${wy}" width="${w}" height="${y1 - wy + 2}" fill="${WATER}">${A('y', wy0, wy)}${A('height', y1 - wy0 + 2, y1 - wy + 2)}</rect>` +
      `<rect x="${x0}" y="${wy - 2}" width="${w}" height="4" fill="${SURF}">${A('y', wy0 - 2, wy - 2)}</rect>`;
    (o.marks || []).forEach(f => { const yy = y1 - f * h; g += `<line x1="${x0}" y1="${yy}" x2="${x1}" y2="${yy}" stroke="#fff" stroke-width="2" opacity=".9"/>`; });
    g += (o.inner || '') + '</g>';
    g += `<path d="${body}" fill="none" stroke="${st}" stroke-width="${sw}" stroke-linejoin="round"/>` + front;
    return g;
  }
  // the color of the slide's cups or stones: the same shape in one color, 2 times or more
  let SCK = '', SCC = '';
  function slideScoop(k) {
    const S = window.AwsajSlide; let R = null; try { R = S && S.read && S.read(); } catch (e) { R = null; } if (!R) return ''; if (SCK === R.key + k && SCK) return SCC; SCK = R.key + k; SCC = '';
    try { const N = {}, liq = isLiquid(k), add = (q, c) => { const z = N[q + c] = N[q + c] || { c, n: 0 }; z.n++; }; R.S.forEach(v => { if (liq) { const P = S.pieces(v), mx = Math.max(0, ...P.map(g => g.h)); P.forEach(g => { if (g.n && g.n !== 'gray' && g.h < mx * .7) add(g.sig, g.c); }); } else v.querySelectorAll('ellipse, path, rect').forEach(e => { const c = S.solid(e); if (c && S.light(c) > .3 && S.light(c) < .92) add(e.tagName, c); }); });
      const L = Object.values(N).filter(z => z.n > 1); if (L.length === 1) SCC = L[0].c; } catch (e) { SCC = ''; } return SCC;
  }
  // the scoop's picture in a box x, y, s: in the slide's color, else orange (the thing that goes in)
  function scoopPic(kind, x, y, s, f) {
    const k = lc(kind), sc = slideScoop(k), ed = sc ? INK : C_OB; if (sc) f = sc;
    if (/stone|rock|pebble/.test(k)) return `<ellipse cx="${x + s / 2}" cy="${y + s * 0.6}" rx="${s * 0.42}" ry="${s * 0.3}" fill="${f || C_O}" stroke="${ed}" stroke-width="3"/>`;
    if (/brick|block/.test(k)) return `<rect x="${x + s * 0.08}" y="${y + s * 0.32}" width="${s * 0.84}" height="${s * 0.46}" rx="4" fill="${f || C_O}" stroke="${ed}" stroke-width="3"/>`;
    if (/cone|acorn/.test(k)) return `<path d="M${x + s / 2} ${y + s * 0.1} C${x + s * 0.95} ${y + s * 0.35} ${x + s * 0.8} ${y + s * 0.95} ${x + s / 2} ${y + s * 0.95} C${x + s * 0.2} ${y + s * 0.95} ${x + s * 0.05} ${y + s * 0.35} ${x + s / 2} ${y + s * 0.1}Z" fill="${f || C_O}" stroke="${ed}" stroke-width="3"/>` +
      `<path d="M${x + s * 0.25} ${y + s * 0.45} L${x + s / 2} ${y + s * 0.6} L${x + s * 0.75} ${y + s * 0.45} M${x + s * 0.25} ${y + s * 0.68} L${x + s / 2} ${y + s * 0.82} L${x + s * 0.75} ${y + s * 0.68}" fill="none" stroke="${ed}" stroke-width="2.5"/>`;
    const t = `M${x + s * 0.1} ${y + s * 0.12} L${x + s * 0.2} ${y + s} H${x + s * 0.8} L${x + s * 0.9} ${y + s * 0.12}Z`;
    return `<path d="${t}" fill="${f || C_O}" stroke="${ed}" stroke-width="3" stroke-linejoin="round"/>`;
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
  const lab = (s, i) => { if (s.C[i].t) return s.C[i].t; const n = s.C[i].name, same = s.C.filter(c => c.name === n).length > 1; return same ? POS(s.C.length)[i] + ' ' + n : n; };
  const allSame = s => s.C.every(c => c.name === s.C[0].name);
  const word = v => v >= 0.97 ? 'full' : v <= 0.03 ? 'empty' : null;

  const W0 = 640, BASE = 380;
  function layout(s) {
    const n = s.C.length, items = [];
    if (s.mode === 'pour') {
      const R = s.C.map(c => { const [, , w, h, deco] = shp(c.name); return { w, h: s.even ? 150 : h, deco }; });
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
      return { eq: d => `<span class="eq-op">Holds ${most}:</span>${EQ.a(A, d)}`, steps, hint: `Tap a container. Then tap the ${U}.`, hidden: true };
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
        if (cb > ca) steps.push({ say: `The ${esc(Bn)} is not full. The ${SP('a', An)} holds less.` + EQ.end(`All the ${esc(An)}'s water fits, with room left over.`, `The ${B(An)} holds less.`), run: S => { S.arrow = null; } });
        else steps.push({ say: `The ${esc(Bn)} is full. Water is left in the ${esc(An)}. The ${SP('a', Bn)} holds less.` + EQ.end(`Not all the water fits in the ${esc(Bn)}.`, `The ${B(Bn)} holds less.`), run: S => { S.arrow = null; } });
      } else if (cb > ca) steps.push({ say: `The ${esc(Bn)} is not full. The ${SP('a', Bn)} holds more.` + EQ.end(`The ${esc(An)}'s water fits. The ${esc(Bn)} still has room.`, `The ${B(Bn)} holds more.`), run: S => { S.arrow = null; } });
      else steps.push({ say: `The ${esc(Bn)} is full. Water is left in the ${esc(An)}. The ${SP('a', An)} holds more.` + EQ.end(`Not all the water fits in the ${esc(Bn)}.`, `The ${B(An)} holds more.`), run: S => { S.arrow = null; } });
      return { eq: d => `<span class="eq-op">Holds ${lo ? 'less' : 'more'}:</span>${EQ.a(big, d)}`, steps, hint: 'Drag one container onto the other to pour.', hidden: true };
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
  /* ---------------- Show me in the problem's own words (Tim, 22 Dec): the letters A, B, C of the slide, the word more or
     less, <, > or =, an order, nearly full, a claim. The plan above asked "Which glass has more water?" on all of them.
     Null when the set-up's containers cannot give the problem's answer. */
  const SM = window.AwsajSM;
  function fitPlan(s0, I) {
    const T = I.text.replace(/([a-z])([A-Z])/g, '$1 $2').replace(/\s+/g, ' '), Q = ` ${SM.lower(T)} `, all = SM.lower(I.answer + ' ' + I.how.join(' ')), A = SM.lower(I.exact ? I.answer : I.how.join(' ')), { y, o, g, a } = SM;
    let C = s0.C, n = C.length; const lt = /(^|[^A-Za-z])A ?B/.test(T) || /(glass|bottle|(?:jug|pitcher)) [ab]\b|a is nearly/.test(Q), nL = /(^|[^A-Za-z])ABCD/.test(T) ? 4 : /(^|[^A-Za-z])ABC/.test(T) ? 3 : lt ? 2 : n;
    if (lt) C.forEach((c, i) => { c.t = 'ABC'[i]; });
    const nmQ = (/\b(glass|cup|bottle|(?:jug|pitcher))\b/.exec(Q) || [])[1], N = i => lt ? 'ABC'[i] : lab(s0, i), th = nmQ || C[0].name, ths = plw(th), lv = C.map(c => c.lv), scoop = s0.mode === 'scoops';
    const okI = xs => { const p = [...(I.exact ? A : Q).matchAll(/\b(left|middle|right)\b/g)].map(m => m[1]); if (p.length && !/left (over|in)/.test(A)) return p.every(z => xs.includes({ left: 0, middle: n === 3 ? 1 : -1, right: n - 1 }[z])); const L = I.exact ? [...I.answer.split('(')[0].matchAll(/(^|[^A-Za-z])([ABCD])(?![A-Za-z'])/g)].map(m => m[2]) : (/(?:circle|write) ([ABCD])\b/i.exec(I.how.join(' ')) || []).slice(1).map(z => z.toUpperCase()); return !lt || !L.length || L.length === xs.length && xs.every(i => L.includes('ABC'[i])); };
    const st = (say, f) => ({ say, run: S => { S.C.forEach((c, i) => { if (lt && !c.t) c.t = 'ABC'[i]; }); S.lit = []; S.tops = 0; S.line = null; S.win = null; S.re = 0; f && f(S); } }), all0 = S => S.C.map((_, i) => i), hdr = (h, r) => d => `<span class="eq-op">${esc(h)}</span>${EQ.a(r, d)}`;
    const look = st(`Look at the ${y('water')}${n > 1 ? ` in each ${esc(th)}` : ''}.`, S => { S.lit = all0(S); }), top = st(`Look at the ${o('top')} of the water.`, S => { S.tops = 1; }), P = (h, r, steps, k) => ({ kind: k || 'water', eq: hdr(h, r), steps, hint: n > 1 ? 'Drag one onto another to pour. Tap the one you pick.' : 'Tap it.', hidden: true });
    const fin = (say, why, echo, xs) => st(say + EQ.end(why, echo), S => { S.tops = 1; S.win = xs || []; });
    const wd = v => v >= 0.97 ? 'full' : v <= 0.03 ? 'empty' : Math.abs(v - 0.5) < 0.08 ? 'half full' : v > 0.7 ? 'nearly full' : v < 0.3 ? 'nearly empty' : '', WH = { full: 'The water is at the top.', empty: 'There is no water in it.', 'half full': 'The water is halfway up.', 'nearly full': 'The water is close to the top.', 'nearly empty': 'There is only a little water.' };
    const TF = /true ?false|true or false/.test(Q), isF = /\bfalse\b/.test(all) && !/\btrue\b/.test(all); let m;
    if (/real cup/.test(Q)) return null;
    // how can we check: pour
    if (/how can \w+ check/.test(Q)) { if (n !== 2 || !/pour one into the other/.test(A)) return null; return { kind: 'check', eq: hdr('Check:', 'pour one into the other'), hidden: true, hint: 'Drag one onto the other to pour.', steps: [st(`The 2 containers are ${y('not')} the same shape. Looking is not enough.`, S => { S.lit = [0, 1]; }), st(`${o('Pour')} one into the other.`, S => { S.C[0].lv = S.C[0].lv || 0.6; S.C[1].lv = 0; pourAB(S, 0, 1); S.arrow = [0, 1]; }), st(`See where the water stops. To check, ${a('pour one into the other')}.` + EQ.end('The water shows which one has more or holds more.', `${B('Pour')} to check.`), S => { S.arrow = null; })] }; }
    if (scoop) {
      const H = C.map(c => c.holds), U = s0.scoop;
      if ((m = /is the (\w+) full\?/.exec(Q))) { const h = H[0]; if (n !== 1 || h < 3 || !/\bno\b/.test(A)) return null; return { kind: 'full', eq: hdr('Is it full?', 'No'), hidden: true, hint: `Tap the ${U}.`, steps: [st(`Look in the ${y(m[1])}.`, S => { S.C[0].n = h - 2; }), st(`Look at the ${o('top')}. There is room.`, S => { S.C[0].n = h - 2; S.line = 1; }), st(`${a('No')}. It is not full. More ${esc(plw(U))} can go in.` + EQ.end('Full means up to the top.', `There is room, so it is ${B('not full')}.`), S => { S.C[0].n = h - 2; S.line = 1; })] }; }
      // count the cups, then <, > or =
      if (/write <, > or =/.test(Q) && n === 2) { const r = H[0] < H[1] ? '<' : H[0] > H[1] ? '>' : '='; if (!all.includes(r)) return null; return { kind: 'compare', eq: d => `${EQ.g('A')}${EQ.a(r, d)}${EQ.g('B')}`, hidden: true, hint: `Tap a container. Then tap the ${U}.`, steps: [0, 1].map(i => st(`Fill ${'AB'[i]}. Count the ${esc(plw(U))}: ${(i ? g : o)(H[i])}.`, S => { S.C[i].n = H[i]; S.lit = [i]; })).concat(st(`${H[0]} is ${r === '=' ? 'equal to' : r === '<' ? 'less than' : 'more than'} ${H[1]}. Write ${a(`${H[0]} ${r} ${H[1]}`)}.` + EQ.end(r === '=' ? 'The same number of cups is the same capacity.' : 'More cups means more capacity.', `${B(H[0])} is ${r === '=' ? 'equal to' : r === '<' ? 'less than' : 'more than'} ${B(H[1])}.`), S => { S.win = r === '=' ? [0, 1] : [r === '<' ? 1 : 0]; })) }; }
      if (/in order/.test(Q)) { const O = H.map((_, i) => i).sort((p, q) => H[p] - H[q]), r = O.map(N).join(', '); if (n < 3 || new Set(H).size < n || !O.every((i, j) => !j || all.indexOf(lc(C[O[j - 1]].name)) < all.indexOf(lc(C[i].name)))) return null; return { kind: 'order', eq: hdr('In order:', r), hidden: true, hint: `Tap a container. Then tap the ${U}.`, steps: C.map((c, i) => st(`Fill the ${esc(N(i))}. Count the ${esc(plw(U))}: ${y(H[i])}.`, S => { S.C[i].n = H[i]; S.lit = [i]; })).concat(st(`${O.map(i => H[i]).join(', ')}. The least comes first: ${a(r)}.` + EQ.end('Fewer cups means it holds less.', O.map(i => B(N(i))).join(', ') + '.'), S => { const X = S.C.slice(); S.C = O.map(i => X[i]); S.re = 1; S.win = []; })) }; }
      if ((m = /how many \w+(?: \w+)?(?: of water)? fill the ((?:\w+ )?\w+)\?/.exec(Q)) && n > 1) { const i = C.findIndex(c => c.name === m[1]); if (i < 0) return null; const Z = JSON.parse(JSON.stringify(s0)); Z.C = [Z.C[i]]; const p = plan(Z), f = p.steps[0].run; p.steps[0].run = S => { S.C = [S.C[i]]; S.tgt = 0; f(S); }; return p; }
      if (/greatest capacity|biggest/.test(Q) && n < 3) return null;
      const p = plan(s0); if (!p) return null; const mx = /smaller|less/.test(Q) || LESS(s0.ask) ? Math.min(...H) : Math.max(...H); if (n > 1 && !okI([H.indexOf(mx)])) return null; if (n > 1 && !lt && I.exact && !/pour|fill/.test(Q) && !A.includes(lc(C[H.indexOf(mx)].name).split(' ')[0])) return null;
      const last = p.steps[p.steps.length - 1]; if (/b holds the same as a/.test(Q)) { last.say = last.say.replace('<div', ` So draw ${SM.a(`${H[0]} cups`)} for B. <div`); if (!last.say.includes('for B')) last.say = `A holds ${H[0]} cups. B holds the same. Draw ${a(`${H[0]} cups`)} for B.` + EQ.end('The same capacity means the same number of cups.', `${B(H[0])} cups for A. ${B(H[0])} cups for B.`); p.eq = hdr('B holds', `${H[0]} cups`); }
      if (/tall one always/.test(Q)) { if (!isF || H[1] <= H[0]) return null; last.say = `${H[1]} is more than ${H[0]}. B is shorter, but B holds more. ${a('False')}.` + EQ.end('Count the cups. Do not look only at how tall it is.', `The tall one does ${B('not')} always hold more.`); p.eq = hdr('Tall always holds more:', 'False'); const f = last.run; last.run = S => { f(S); S.win = [1]; }; }
      return p;
    }
    // more or less, <, >, = with 2 the same
    if (n === 2 && allSame(s0)) {
      m = /\b([ab]) has (?:more |less )?water than (?:\w+ )?([ab])\b/.exec(Q) || /volume in ([ab]) is more less than/.exec(Q);
      if (m && /draw the water in glass ([ab])/.test(Q)) { const t = 'ab'.indexOf(/draw the water in glass ([ab])/.exec(Q)[1]), k = 1 - t, low = lv[t] < lv[k], r = `${low ? 'lower' : 'higher'} than ${N(k)}`; if (!A.includes(low ? 'lower' : 'higher')) return null; return P(`Water in ${N(t)}:`, r, [st(`Look at the water in ${y(N(k))}.`, S => { S.C[t].lv = 0; S.lit = [k]; }), st(`${N(k)} has ${low ? 'more' : 'less'} water. So ${N(t)} has ${o(low ? 'less' : 'more')}.`, S => { S.C[t].lv = 0; S.line = lv[k]; }), st(`Draw the water in ${N(t)} ${a(low ? 'lower' : 'higher')} than in ${N(k)}.` + EQ.end(`${low ? 'Lower' : 'Higher'} water is ${low ? 'less' : 'more'} water.`, `${N(t)} has ${B(low ? 'less' : 'more')} water.`), S => { S.C[t].lv = lv[t]; S.line = lv[k]; S.win = [t]; })], 'draw'); }
      if (m) { const p = 'ab'.indexOf(m[1]), w = lv[p] > lv[1 - p] ? 'more' : 'less'; if (!new RegExp(`\\b${w}\\b`).test(A)) return null; return P(`${N(p)} has`, w, [look, top, fin(`The water in ${N(p)} is ${w === 'more' ? 'higher' : 'lower'}. ${N(p)} has ${a(w)} water than ${N(1 - p)}.`, `The ${ths} are the same size, so higher water is more.`, `${N(p)} has ${B(w)} water than ${N(1 - p)}.`, [p])], 'compare'); }
      if (/write <, > or =/.test(Q)) { const r = lv[0] < lv[1] ? '<' : lv[0] > lv[1] ? '>' : '='; if (!all.includes(r)) return null; const Z = S => S.C.forEach((c, i) => { c.t = 'AB'[i]; }), X = [look, top, fin(`The water in A is ${r === '=' ? 'at the same height as in' : r === '<' ? 'lower than in' : 'higher than in'} B. Write ${a(`A ${r} B`)}.`, r === '=' ? 'The same height is the same amount.' : 'Higher water is more water.', `A ${r === '=' ? 'is equal to' : r === '<' ? 'is less than' : 'is more than'} B.`, r === '=' ? [0, 1] : [r === '<' ? 1 : 0])].map(x => ({ say: x.say, run: S => { Z(S); x.run(S); } })); const p = P('', '', X, 'compare'); p.eq = d => `${EQ.g('A')}${EQ.a(r, d)}${EQ.g('B')}`; return p; }
    }
    if (n === 2 && !allSame(s0)) {
      if ((m = /([ab]) is wider/.exec(all)) && /same water/.test(Q)) { const w = 'ab'.indexOf(m[1]); if (!isF || !/wide/.test(C[w].name) || lv[0] !== lv[1]) return null; const eqH = S => { S.even = 1; }; return P('The same water:', 'False', [st(`Look at the ${o('top')} of the water. It is at the same height.`, S => { eqH(S); S.tops = 1; }), st(`Now look at how wide each one is. ${g(N(w))} is ${g('wider')}.`, S => { eqH(S); S.lit = [w]; }), st(`${N(w)} is wider, so ${a(N(w))} has more water. ${a('False')}.` + EQ.end('Look at how high and how wide.', `${B(N(w))} has more water.`), S => { eqH(S); S.win = [w]; })], 'claim'); }
      if (/cannot both be nearly full/.test(Q)) { if (!isF || lv.some(v => wd(v) !== 'nearly full')) return null; return P('Cannot both be nearly full:', 'False', [look, top, fin(`The water in both is close to the top. Both are ${a('nearly full')}. ${a('False')}.`, 'We look at the water, not at the shape.', `Both are ${B('nearly full')}.`, [0, 1])], 'claim'); }
      if (/bigger, so it has more water/.test(Q)) { if (!isF || lv[0] || !lv[1]) return null; const gl = S => { S.C[1].t = lt ? 'B: glass' : 'glass'; if (lt) S.C[0].t = 'A: pitcher'; }; return P('The pitcher has more:', 'False', [st(`The pitcher is ${y('bigger')}. But look at the water.`, S => { gl(S); S.lit = [0, 1]; }), st(`The pitcher is ${o('empty')}. It has no water.`, S => { gl(S); S.lit = [0]; }), st(`The ${a('glass')} has water, so it has more. ${a('False')}.` + EQ.end('A big container can be empty.', `The ${B('glass')} has more water.`), S => { gl(S); S.win = [1]; })], 'claim'); }
      if (/is the \w+ full\?|glass is full/.test(Q)) return null;
    }
    // 1 container: the word, or draw the water
    if (n === 1) {
      const t = S => { S.C[0].t = th; }, v = lv[0]; m = /make the glass (nearly full|nearly empty|half full)|(to the top)/.exec(Q);
      if (m) { const w = m[2] ? 'full' : m[1], to = { full: 1, 'nearly full': 0.85, 'nearly empty': 0.15, 'half full': 0.5 }[w], tx = { full: 'to the top', 'nearly full': 'close to the top', 'nearly empty': 'close to the bottom', 'half full': 'halfway up' }[w]; return P(`${cap1(w)}:`, tx, [st(`The ${esc(th)} is ${y('empty')}.`, S => { t(S); S.C[0].lv = 0; }), st(`Find the ${o(w === 'nearly empty' ? 'bottom' : w === 'half full' ? 'middle' : 'top')} of the ${esc(th)}.`, S => { t(S); S.C[0].lv = 0; S.line = w === 'nearly empty' ? 0.02 : w === 'half full' ? 0.5 : 0.99; }), st(`${/color/.test(Q) ? 'Color' : 'Draw'} the water ${a(tx)}. Now it is ${a(w)}.` + EQ.end(w === 'full' ? 'Full means no room at the top.' : w === 'nearly full' ? 'Leave a little room at the top.' : w === 'half full' ? 'Halfway is the middle.' : 'Only a little water.', `The ${esc(th)} is ${B(w)}.`), S => { t(S); S.C[0].lv = to; S.win = [0]; })], 'draw'); }
      const w = wd(v); if (!w || !all.includes(w) || /nearly|half/.test(A) !== /nearly|half/.test(w)) return null;
      return P(`The ${th} is`, w, [st(look.say, S => { t(S); S.lit = [0]; }), /nearly|half/.test(w) ? st(`Find the ${o('middle')}. Is the water at, above or below it?`, S => { t(S); S.line = 0.5; }) : st(top.say, S => { t(S); S.tops = 1; }), st(`${WH[w]} The ${esc(th)} is ${a(w)}.` + EQ.end(w === 'full' ? 'Full means no room at the top.' : w === 'empty' ? 'Empty means no water at all.' : w === 'half full' ? 'The water and the space are the same.' : w === 'nearly full' ? 'Nearly full is close to full.' : 'Nearly empty is close to empty.', `The ${esc(th)} is ${B(w)}.`), S => { t(S); S.win = [0]; })]);
    }
    if (n === 3 && allSame(s0) && (m = /a (<|>|=) b true ?false a (<|>|=) c/.exec(Q))) { const f = (p, r, q) => r === '<' ? p < q : r === '>' ? p > q : p === q, x = f(lv[0], m[1], lv[1]), z = f(lv[0], m[2], lv[2]), t = v => v ? 'True' : 'False', hh = (p, q) => p < q ? 'lower' : p > q ? 'higher' : 'at the same height'; if (!new RegExp(`a ${m[1]} b ${t(x)}\\. a ${m[2]} c ${t(z)}`, 'i').test(A)) return null; return P('1st, 2nd:', `${t(x)}, ${t(z)}`, [top, st(`Look at A and B. The water in A is ${o(hh(lv[0], lv[1]))}.`, S => { S.tops = 1; S.lit = [0, 1]; }), st(`Look at A and C. The water in A is ${g(hh(lv[0], lv[2]))}.`, S => { S.tops = 1; S.lit = [0, 2]; }), fin(`A ${m[1]} B is ${a(t(x))}. A ${m[2]} C is ${a(t(z))}.`, 'Higher water is more. The same height is equal.', `The 1st is ${B(t(x))}. The 2nd is ${B(t(z))}.`, null)], 'claim'); }
    if (n === 3 && allSame(s0) && /order from least/.test(Q)) { const O = [0, 1, 2].sort((p, q) => lv[p] - lv[q]), r = O.map(N).join(', '); if (!(I.answer + I.how.join(' ')).includes(r)) return null; return P('In order:', r, [look, top, st(`Put the lowest water first: ${a(r)}.` + EQ.end('Lower water is less water.', `${B(N(O[0]))} has the least.`), S => { const X = S.C.slice(); S.C = O.map(i => X[i]); S.re = 1; S.win = []; S.tops = 1; })], 'order'); }
    if (nL > n) return null;
    // the most, the least, more juice, nearly full, full, empty
    if (allSame(s0)) { const lo = /least water/.test(Q), W = /most water|least water|more juice|has more\?/.test(Q), k = W ? null : (/(nearly empty|nearly full|half full|\bempty\b|\bfull\b)/.exec(Q) || [])[1];
      if (/full\?.*empty\?/.test(Q)) { const p = lv.findIndex(v => wd(v) === 'full'), q = lv.findIndex(v => wd(v) === 'empty'); if (n !== 2 || p < 0 || q < 0) return null; return P('Full, empty:', `${lt ? N(p) : POS(2)[p]}, ${lt ? N(q) : POS(2)[q]}`, [look, top, fin(`The ${a(N(p))} has water to the top. It is ${a('full')}. The ${a(N(q))} has no water. It is ${a('empty')}.`, 'Full is up to the top. Empty is no water.', `One is ${B('full')}. One is ${B('empty')}.`, [p, q])]); }
      if (W) { const z = lo ? Math.min(...lv) : Math.max(...lv), xs = lv.map((_, i) => i).filter(i => lv[i] === z), w = lo ? 'the least' : n > 2 ? 'the most' : 'more', j = /juice/.test(Q) ? 'juice' : 'water', r = lt ? `${cap1(th)} ${a(N(xs[0]))}` : `The ${a(N(xs[0]))}`; if (xs.length > 1 || !okI(xs)) return null; return P(`${cap1(w.replace('the ', ''))} ${j}:`, N(xs[0]), [look, top, fin(`${r} has the ${n > 2 ? (lo ? 'lowest' : 'highest') : 'higher'} ${j}. It has ${a(w)} ${j}.`, lo ? 'Lower water is less water.' : `Higher ${j} is more ${j}.`, `${B(N(xs[0]))} has ${w}.`, xs)], 'compare'); }
      if (k) { const xs = lv.map((_, i) => i).filter(i => wd(lv[i]) === k); if (!xs.length || xs.length > 1 && !/all/.test(Q) || !okI(xs)) return null; const r = xs.map(N).join(' and '); return P(`${cap1(k)}:`, r, [look, top, fin(`${WH[k]} ${lt ? `${cap1(xs.length > 1 ? ths : th)} ` : 'The '}${a(r)} ${xs.length > 1 ? 'are' : 'is'} ${a(k)}.`, `We look at the water, not at the ${esc(th)}.`, `${lt ? '' : 'The '}${B(r)} ${xs.length > 1 ? 'are' : 'is'} ${k}.`, xs)]); } }
    const p = plan(s0); if (!p) return null; const w = ansOf(s0, p); if (w >= 0 && !okI([w]) || s0.ask === 'full' && !allSame(s0)) return null; return p;
  }
  const ansOf = (s, p) => { const m = p.steps[p.steps.length - 1].say.match(/<span class="dm-a">([^<]*)<\/span>/); return m ? s.C.findIndex((_, i) => esc(lab(s, i)) === m[1]) : -1; };
  // "the A" reads wrong: A
  const noThe = p => { p.steps.forEach(x => { x.say = x.say.replace(/\b[Tt]he ((?:<[^>]+>)?[ABC](?=[ .,<'’]))/g, '$1'); }); return p; };
  // the things that a step shows move: numbered cups come in one by one, the top of the water is drawn, the answer lights up
  function moMove(q, svg, ctx) {
    const s = ctx.s, F = t => [...svg.querySelectorAll(t)], li = s.lit || [];
    if (s.arrow) return q.draw(F('[data-pa]'), { ms: 900 }); if (s.line != null && !s.win) return q.draw(F('[data-ln]'), { ms: 900 }); if (s.win && s.win.length) return q.light(F('[data-c]').filter(e => s.win.includes(+e.dataset.c)));
    if (s.mode === 'scoops' && (li.length === 1 || s.C.length === 1)) { const b = F(`[data-c="${li.length ? li[0] : 0}"] [data-bd]`); return q.appear(s.C.length === 1 && b.length > 1 ? b.slice(1) : b, { gap: 350 }); }
    if (s.tops) return q.draw(F('[data-top]'), { ms: 700 }); return q.light(li.length ? F('[data-c]').filter(e => li.includes(+e.dataset.c)) : F('[data-c]'));
  }
  // the answer container (from the set-up as it opened): its index, or -1
  const ansIdx = ctx => {
    if (ctx._aiK === ctx.start) return ctx._ai;
    ctx._aiK = ctx.start; ctx._ai = -1;
    const s = JSON.parse(ctx.start || 'null'), p = s && plan(s); if (!p) return -1;
    const last = p.steps[p.steps.length - 1].say, m = last.match(/<span class="dm-a">([^<]*)<\/span>/); if (!m) return -1;
    const t = m[1]; ctx._ai = s.C.findIndex((_, i) => esc(lab(s, i)) === t); return ctx._ai;
  };

  /* Try it: pour 1 cup at a time until it is full, tap the one that holds more or has more water, tap them in order. The
     pictures are the states of the steps, run one after the other from the start */
  const KEEP = ['C', 'lit', 'tops', 'line', 'win', 'arrow', 're', 'even'];
  function drawSt(ctx, D) { const cm = ctx.s.cm; KEEP.forEach(k => { delete ctx.s[k]; }); Object.assign(ctx.s, JSON.parse(JSON.stringify(D))); ctx.s.cm = null; ctx._tp = 1; try { def.draw(ctx); } finally { ctx._tp = 0; ctx.s.cm = cm; } }
  function tryOf(s0, pl, Y) {
    const S = JSON.parse(JSON.stringify(s0)), snap = () => { const o = {}; KEEP.forEach(k => { if (S[k] !== undefined) o[k] = JSON.parse(JSON.stringify(S[k])); }); return o; }, Z = pl.steps.map(x => { x.run(S); return snap(); }), bare = h => h.replace(/<[^>]+>/g, ''), nmW = z => z.toLowerCase().replace(/^the /, '').trim(); let filled = 0;
    return pl.steps.map((x, i) => { const B = Z[i], A = i ? Z[i - 1] : JSON.parse(JSON.stringify({ C: s0.C })), h = window.AwsajCount.ends(x.say), say = bare(h), U = s0.scoop;
      if (s0.mode === 'scoops' && B.C.length === A.C.length) { const k = B.C.findIndex((c, q) => c.n > (A.C[q].n || 0)), c = B.C[k]; if (k >= 0 && c.n === c.holds && c.n > 1 && c.n <= 12 && /Count|Keep|Fill/.test(say)) { if (filled++) return { ask: `${say.split(/\. /)[0].replace(/\.$/, '')}. Count the ${pl2(U)}. How many? [[${c.n}]]` };
        return Y.step({ ask: `${B.C.length > 1 ? say.split(/\. /)[0].replace(/\.$/, '') + ' to the top' : `Keep ${s0.liquid ? 'pouring' : 'going'}. Stop when ${/^[A-D]$/.test(c.t || c.name) ? '' : 'the '}${c.t || c.name} is full`}. Tap + for each ${U}.`, want: c.n, from: A.C[k].n || 0, max: c.n, low: 'It is not full yet.', plusL: `1 more ${U}`, minusL: `Take 1 ${U} back`, D: v => { const o = JSON.parse(JSON.stringify(B)); o.C[k].n = v; return o; } }); } }
      if (B.re && !A.re && A.C.length > 2 && s0.mode === 'pour') { const W = B.C.map(c => A.C.findIndex(q => q.name === c.name && q.t === c.t && q.lv === c.lv)); if (W.every(q => q >= 0) && new Set(W).size === W.length) return Y.pick({ ask: `Tap them in order. ${/highest/.test(say) ? 'The most' : 'The least'} water goes first.`, at: '[data-c]', key: 'c', seq: 1, want: W, D: { ...A, lit: [] }, hint: 'Look at the top of the water.' }); }
      const an = [...h.matchAll(/<span class="dm-a">([^<]*)<\/span>/g)].map(m => nmW(m[1])), W = (B.win && B.win.length ? B.win : B.C.map((c, k) => an.some(a => a && (a === nmW(c.name || '') || a === nmW(c.t || '') || a === 'abcd'[k])) ? k : -1).filter(k => k >= 0));
      if (i && W.length && W.length < B.C.length && !(A.win || []).length && !B.re && !/claim|draw/.test(pl.kind || '') && !/[<>=]/.test(say)) { const q = Y.which(x.say, W.length); if (q) return Y.pick({ ask: q, at: '[data-c]', key: 'c', want: W, D: { ...A, lit: [], arrow: null }, hint: s0.mode === 'scoops' ? `Look at how many ${pl2(U)} go in.` : A.arrow ? 'Was there still room?' : 'Look at the top of the water.' }); }
      return undefined; });
  }
  const pl2 = u => pl(u, 2);
  const def = {
    key: 'pour', title: 'Pour and compare', icon: '🫗', place: 'tab', kit: 'Dial', headH: 0, winId: 'p-pour', ctrlAt: 'under',
    winW: (ctx, AW) => Math.min(AW * 0.55, 900),
    init(cfg) {
      const s = parse(cfg); try { const t = String(TK.textOf(TK.probEl()) || '').replace(/([a-z])([A-Z])/g, '$1 $2'); if (/(^|[^A-Za-z])A ?B|[Gg]lass A\b|[Bb]ottle A\b|[Jj]ug [AB]\b/.test(t)) s.C.forEach((c, i) => { c.t = 'ABC'[i]; }); } catch (e) { /* no problem on screen */ }
      return s;
    },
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
    demo(ctx, Pb) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null; if (!SM || !SM.demo || !Pb || !(Pb.text || Pb.answer || Pb.note)) return plan(s0);
      let p = null; try { p = fitPlan(s0, SM.info(Pb)); } catch (e) { p = null; } if (!p) return null; if (!p.kind) p.kind = s0.mode !== 'scoops' ? 'pour to compare' : s0.C.length > 1 && /holds (?:the )?(?:more|most|less|least)|>B holds/i.test(p.eq(false)) ? 'holds more' : 'count the cups'; const L = s0.C.map(c => c.t || null);
      p = noThe(p); p.steps = p.steps.filter(Boolean); const pl = SM.demo(ctx, Object.assign(p, { steps: p.steps.map(x => ({ say: x.say, run: S => { S.C.forEach((c, i) => { if (L[i] && S.C.length === L.length && !c.t) c.t = L[i]; }); x.run && x.run(S); }, mo: moMove })) })), Y = window.AwsajTry;
      if (!pl || !Y) return pl; let T = []; try { T = tryOf(s0, pl, Y); } catch (e) { console.warn('try', e); } return Y.on(ctx, pl, { kind: p.kind, steps: pl.steps.map(x => ({ say: x.say })) }, T, { names: s0.C.map(c => c.name) });
    },
    draw(ctx) {
      if (window.AwsajTry && window.AwsajTry.draw(ctx, drawSt)) return;      // Try it: the student's turn
      const s = ctx.s, L = layout(s), W = L.W, show = ctx.mode === 'show' || ctx._tp, prev = ctx._lv, now = [];
      const ai = s.all ? ansIdx(ctx) : -1, wordAns = s.all && s.mode === 'pour' && s.C.length === 1;
      const top = Math.min(...L.items.map(it => it.base - it.h * (it.deco === 'neck' ? 1.4 : it.deco === 'bail' ? 1.32 : 1.08))) - 20;
      const Y0 = Math.max(0, Math.min(200, top - (s.arrow || ctx._arrow ? 70 : 0))), Y1 = BASE + 56, H = Y1 - Y0;
      let g = `<rect x="0" y="${Y0}" width="${W}" height="${H}" fill="#fff"/><line x1="16" y1="${BASE}" x2="${W - 16}" y2="${BASE}" stroke="#c9b48f" stroke-width="6" stroke-linecap="round"/>`;
      L.items.forEach((it, i) => {
        const c = s.C[i], lv = s.mode === 'scoops' ? c.n / c.holds : c.lv; now.push(lv);
        const isA = s.win ? s.win.includes(i) : ai === i || wordAns, pk = !show && s.pick === i, tg = !show && s.mode === 'scoops' && s.C.length > 1 && s.tgt === i;
        const pkOk = pk && ansIdx(ctx) === i;
        let inner = '', marks = [];
        if (s.mode === 'scoops') {
          const bh = it.h / c.holds, x0 = it.cx - it.w / 2;
          for (let k = 1; k <= c.n; k++) {
            const yb = it.base - k * bh, ycen = yb + bh / 2, last = k === c.n && c.n === c.holds && s.all && s.C.length === 1;
            const isz = Math.min(bh * 1.3, it.w * 0.62); if (!s.liquid) inner += scoopPic(s.scoop, it.cx + it.w * 0.1 - isz / 2, ycen - isz * 0.6, isz, '#f5c9a0');
            else if (k < c.n) marks.push(k / c.holds);
            const rr = Math.min(15, bh * 0.42);
            inner += `<g data-bd="${k}"><circle cx="${x0 + rr + 8}" cy="${ycen}" r="${rr}" fill="${last ? '#fff' : C_O}" stroke="${last ? BLUE : C_OB}" stroke-width="${last ? 4 : 2.5}"/><text x="${x0 + rr + 8}" y="${ycen + rr * 0.38}" text-anchor="middle" font-size="${rr * 1.1}" font-weight="800" fill="${last ? BLUE : INK}">${k}</text></g>`;
          }
        }
        g += `<g data-c="${i}"><rect x="${it.cx - it.w / 2 - 24}" y="${it.base - it.h - 30}" width="${it.w + 48}" height="${it.h + 74}" fill="transparent"/>`;
        if (tg) g += `<rect x="${it.cx - it.w / 2 - 18}" y="${it.base - it.h - 18}" width="${it.w + 36}" height="${it.h + 30}" rx="16" fill="none" stroke="${C_OB}" stroke-width="3" stroke-dasharray="10 7"/>`;
        if (pk) g += `<rect x="${it.cx - it.w / 2 - 18}" y="${it.base - it.h - 18}" width="${it.w + 36}" height="${it.h + 30}" rx="16" fill="none" stroke="${pkOk ? BLUE : INK}" stroke-width="4" stroke-dasharray="${pkOk ? '' : '10 7'}"/>`;
        g += cont(Object.assign({}, it, { lv: s.mode === 'scoops' && !s.liquid ? 0 : lv, lv0: prev && !s.re && prev[i] != null && prev.length === s.C.length ? (s.mode === 'scoops' && !s.liquid ? 0 : prev[i]) : null, st: isA ? BLUE : INK, sw: isA ? 7 : 5, lit: (s.lit || []).includes(i), marks, inner }));
        g += `<text x="${it.cx}" y="${BASE + 38}" text-anchor="middle" font-size="28" font-weight="800" fill="${isA && !wordAns ? BLUE : INK}">${esc(c.t || c.name)}</text>${s.tops ? `<line data-top="${i}" x1="${it.cx - it.w / 2 - 14}" y1="${it.base - lv * it.h}" x2="${it.cx + it.w / 2 + 14}" y2="${it.base - lv * it.h}" stroke="${C_OB}" stroke-width="7"/>` : ''}</g>`;
      });
      if (s.line != null) { const it = L.items[0], yy = it.base - s.line * it.h; g += `<line data-ln="1" x1="${L.items[0].cx - it.w / 2 - 30}" y1="${yy}" x2="${L.items[L.items.length - 1].cx + it.w / 2 + 30}" y2="${yy}" stroke="#1e8a4c" stroke-width="7" stroke-dasharray="16 10"/>`; }
      // the pour: an orange arrow from one container to the other (a Show me step, or just after a drag)
      const ar = s.arrow || ctx._arrow;
      if (ar && L.items[ar[0]] && L.items[ar[1]]) {
        const A = L.items[ar[0]], Bi = L.items[ar[1]], ya = A.base - A.h - 14, yb = Bi.base - Bi.h - 14, ym = Math.min(ya, yb) - 60, dir = Bi.cx > A.cx ? 1 : -1;
        const fade = !s.arrow ? `<animate attributeName="opacity" values="1;1;0" keyTimes="0;.6;1" dur="1.6s" fill="freeze"/>` : '';
        g += `<g pointer-events="none">${fade}<path data-pa="1" d="M${A.cx} ${ya} Q${(A.cx + Bi.cx) / 2} ${ym} ${Bi.cx - dir * 10} ${yb - 6}" fill="none" stroke="${C_OB}" stroke-width="7" stroke-linecap="round"/>` +
          `<path d="${TK.util.jumpHead(A.cx, ya, (A.cx + Bi.cx) / 2, ym, Bi.cx - dir * 10, yb - 6, 7, 12)}" fill="${C_OB}"/></g>`;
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
  TK.define(def); if (window.AwsajTask) window.AwsajTask.hook(def);   // the set-up's own task (tk/scale.js)
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { pour: ['🫗 Pour and compare', c => TK.open('pour', c)] });
})();
/* picture cards by name (match and compare, sort circles): a thing that only the scale draws (melon, can, bucket, bag, balloon) shows its
   picture, not a word card */
(function () {
  'use strict';
  const T = window.AwsajThing, A = window.AwsajThings; if (!T || !A || T._things) return; T._things = 1; const f0 = T.svg;
  T.svg = function (n, x, y, z) { const h = f0(n, x, y, z), g = /<text/.test(h) && A[String(n).toLowerCase()]; if (!g) return h; if (typeof g === 'string') return `<svg x="${x - z / 2}" y="${y - z / 2}" width="${z}" height="${z}" viewBox="0 0 100 100" overflow="visible">${g}</svg>`; const q = z / Math.max(g[0], g[1]); return `<g transform="translate(${x - g[0] * q / 2} ${y - g[1] * q / 2}) scale(${q})">${g[2]}</g>`; };
})();
