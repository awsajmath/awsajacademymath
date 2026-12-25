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
  const nm = name => { const n = (lc(name) || 'pitcher').replace(/^jug$/, 'pitcher'); return /^(tall|wide|small|big)$/.test(n) ? n + ' glass' : n; };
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
    if (o.lv > 0 || an) g += `<g data-w="1"><rect x="${x0}" y="${wy}" width="${w}" height="${y1 - wy + 2}" fill="${WATER}">${A('y', wy0, wy)}${A('height', y1 - wy0 + 2, y1 - wy + 2)}</rect>` +
      `<rect x="${x0}" y="${wy - 2}" width="${w}" height="4" fill="${SURF}">${A('y', wy0 - 2, wy - 2)}</rect></g>`;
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

  /* ---------------- Show me for the problem's own question (Tim, 22 Dec): count the cups, which holds more, 2 or 3 of the
     same container, cups that are not full, rows of full cups. The plan above taught "half the jug holds" for "the cups are
     not full" and gave 1 jug's cups for 2 jugs. Null when the set-up cannot give the answer. */
  const SM = window.AwsajSM;
  function fitPlan(s0, I) {
    const Q = SM.lower(I.text.replace(/([a-z])([A-Z])/g, '$1 $2')), all = SM.lower(I.answer + ' ' + I.how.join(' ')), { y, o, g, a } = SM, C = s0.cups, N = esc(s0.name), U = pl(s0, 2), has = v => new RegExp(`(^|[^\\d])${v}($|[^\\d])`).test(all);
    const T = a => ({ hint: 'Tap the cup to pour it in.', hidden: true, ...a }), hdr = (h, r, u) => d => `<span class="eq-op">${esc(h)}</span>${EQ.a(r, d)}${u ? `<span class="eq-op">${esc(u)}</span>` : ''}`, st = (say, D) => ({ say, D });
    const cnt = (p, q) => Array.from({ length: q - p + 1 }, (_, k) => p + k).join(', '), col = (x, m) => Object.assign({ name: s0.name, n: C, f: 1, on: 0, from: 1 }, x, m || {});
    let m;
    if (/which glass is full/.test(Q)) return null;
    if (/rows of full cups/.test(Q)) {
      if (!/\ba and c\b/.test(all)) return null; const R = X => ({ rows: [{ t: 'A', f: 1 }, { t: 'B', f: 0.5 }, { t: 'C', f: 1 }], n: C, ...X });
      return T({ kind: 'rows', eq: hdr('Full rows:', 'A and C'), steps: [st(`A ${y('full')} cup has juice up to the top.`, R({})), st(`Look at the ${o('top')} of the cups in each row.`, R({ tops: 1 })), st(`Row B has room. It is not full. Rows ${a('A')} and ${a('C')} are full.` + EQ.end('Every cup in the row must be full.', `${B('A and C')} are full.`), R({ tops: 1, win: [0, 2] }))] });
    }
    if (/cups are not full/.test(all + ' ' + Q) || s0.half) {
      if (!/not full|full\? no|circle (?:false|no)/.test(all)) return null; const no = /is \w+ right|yes ?no/.test(Q), r = no ? 'No' : 'False', who = (/([A-Z][a-z]+) says/.exec(I.text.replace(/([a-z])([A-Z])/g, '$1 $2')) || [])[1]; if (!new RegExp(r, 'i').test(all)) return null; m = /is (\d+) cups?/.exec(Q); if (m && +m[1] !== C) return null;
      const D = X => ({ cols: [col({ f: 0.6 })], ...X });
      return T({ kind: 'not full', eq: hdr(who && no ? "Right?" : who ? `${who} is right:` : `${C} cups?`, r), steps: [st(`${who ? `${esc(who)} says the ${N} holds` : `Does the ${N} hold`} ${y(`${C} ${pl(s0, C)}`)}${who ? '' : '?'}. Look at the cups.`.replace('?.', '?'), D({})), st(`Look at the ${o('top')} of each cup. There is room.`, D({ tops: 1 })), st(`The cups are ${a('not full')}. So ${no ? `${esc(who || 'it')} is not right: ${a('No')}` : `it is ${a('False')}`}.` + EQ.end('We count full cups to find capacity.', 'Each cup must be full.'), D({ tops: 1, ring: 1 }))] });
    }
    if (/is the \w+ full/.test(Q)) {
      if (!/\byes\b/.test(all) || C !== 1) return null; const D = X => ({ cols: [col({ n: 0, lv: 1 })], ...X });
      return T({ kind: 'full', eq: hdr('Is it full?', 'Yes'), steps: [st(`Look at the ${o('top')} of the ${N}.`, D({ line: 1 })), st(`The water is at the top. ${a('Yes')}, it is full.` + EQ.end('Full means no room at the top.', `The ${N} is ${B('full')}.`), D({ line: 1, win: 0 }))] });
    }
    if (s0.cmp) {
      const lt = /a ?= ?b|(^| )ab( |$)/.test(Q), H = [C, s0.cmp.cups], w = H[0] > H[1] ? 0 : 1, nm2 = [s0.name, s0.cmp.name], L = lt ? ['A', 'B'] : nm2; if (H[0] === H[1]) return null; if (lt ? !new RegExp(`(^|circle )${'ab'[w]}\\b`).test(SM.lower(I.answer) || all) : !all.includes(nm2[w])) return null; const The = i => lt ? L[i] : `the ${esc(L[i])}`, D = (p, q, X) => ({ cols: [0, 1].map(i => ({ name: nm2[i], t: L[i], n: H[i], f: 1, on: [p, q][i], from: 1 })), ...X });
      return T({ kind: 'compare', hint: 'Tap a container. Then tap the cup to pour.', eq: hdr(lt ? 'Holds more:' : 'More:', L[w]), steps: [st(`Fill ${The(0)}. Count the ${U}: ${o(H[0])}.`, D(1, 0, { mv: 0 })), st(`Fill ${The(1)}. Count the ${U}: ${g(H[1])}.`, D(1, 1, { mv: 1 })), st(`${H[w]} is more than ${H[1 - w]}. ${cap(The(w)).replace(esc(L[w]), a(L[w]))} holds more.` + EQ.end(`More ${U} fill it.`, `${B(H[w])} is more than ${B(H[1 - w])}.`), D(1, 1, { win: w }))] });
    }
    if (s0.rep > 1) {
      const n = s0.rep, tot = n * C, into = (/fill a (\w+)\. how many \w+ fill the \1/.exec(Q) || [])[1], ns = /s$/.test(s0.name) ? s0.name + 'es' : s0.name + 's'; if (!has(tot)) return null; const D = (k, X) => ({ cols: Array.from({ length: n }, (_, i) => col({ on: i < k ? 1 : 0, hide: i >= k, from: i * C + 1 })), ...X });
      return T({ kind: 'more than 1', eq: hdr(into ? `${cap(into)}:` : `${n} ${ns}:`, tot, U), steps: Array.from({ length: n }, (_, i) => { const k = i + 1, z = k * C, last = k === n, on = C <= 5 && n < 3 ? cnt(i * C + 1, z) : Array.from({ length: k }, (_, q) => (q + 1) * C).join(', '); return st(i === 0 ? `1 ${N} holds ${y(`${C} ${U}`)}.` : `${last && n > 2 ? 'The last' : '1 more'} ${N}: ${o(`${C} more`)}. ${C <= 5 && n < 3 ? 'Count on' : `Count in ${C}s`}: ${on}.${last ? ` It is ${a(`${z} ${U}`)}.` : ''}` + (last ? EQ.end(into ? `${n} ${ns} fill the ${into}.` : `Each ${N} holds the same.`, `${Array.from({ length: n }, () => C).join(' and ')} make ${B(tot)}.`) : ''), D(k, { mv: i, tot: last ? tot : 0 })); }) });
    }
    if (!has(C) || C > 10) return null;
    const D = (on, X) => ({ cols: [col({ on, ...(X && X.k ? { k: X.k } : {}) })], ...X }), fin = `The ${N} is full. It holds ${a(`${C} ${pl(s0, C)}`)}.` + EQ.end(`Full ${U} tell us how much it holds.`, `${B(C)} ${pl(s0, C)} fill the ${N}.`);
    return T({ kind: 'count', eq: hdr(`${cap(s0.name)}:`, C, pl(s0, C)), steps: [st(`Look at the ${y(U)}. Each cup is full.`, D(0)), C > 5 ? st(`Pour the top row. Count: ${o(cnt(1, 5))}.`, D(1, { k: 5, mv: 0 })) : null, st(`${C > 5 ? `Count on: ${cnt(6, C)}` : `Pour and count: ${cnt(1, C)}`}. ${fin}`, D(1, { mv: 0, was: C > 5 ? 5 : 0, win: 0 }))].filter(Boolean) });
  }
  // the clean picture: containers on top, the cups that fill each one under it, numbered as they go in
  function dmPic(D) {
    const T = (t, x, yy, fs, c, an) => `<text x="${x}" y="${yy}" text-anchor="${an || 'middle'}" dominant-baseline="central" font-size="${fs}" font-weight="800" fill="${c || INK}">${esc(t)}</text>`, dash = (x, yy, w) => `<line data-top="1" x1="${x}" y1="${yy}" x2="${x + w}" y2="${yy}" stroke="${C_OB}" stroke-width="6"/>`;
    let g = '', H = 0;
    if (D.rows) {
      const z = 96; H = 372; D.rows.forEach((r, i) => { const yy = 8 + i * 122, on = (D.win || []).includes(i); g += `<g data-row="${i}">${on ? `<rect x="92" y="${yy - 4}" width="${D.n * 120 + 84}" height="114" rx="16" fill="none" stroke="${BLUE}" stroke-width="6"/>` : ''}${T(r.t, 134, yy + 54, 44, on ? BLUE : INK)}`; for (let k = 0; k < D.n; k++) { const x = 176 + k * 120; g += cupIcon(x, yy, z, r.f, null, false) + (D.tops ? dash(x + 2, yy + 11, z - 4) : ''); } g += '</g>'; });
      return { g, H };
    }
    const n = D.cols.length, cw = 640 / n, mx = Math.max(1, ...D.cols.map(c => c.n)), per = n === 1 ? 5 : n === 2 ? (mx > 5 ? 5 : Math.max(2, mx)) : 3, one = n === 1, gap = Math.min(78, (cw - 24) / per), z = gap - 8, rows = Math.ceil(mx / per), hb = mx ? 208 : 300, base = hb + 10, cy0 = base + (D.cols.some(c => c.t) || !one ? 54 : 22);
    D.cols.forEach((c, i) => {
      const [, fw, fh, deco] = shp(c.name), k = Math.min((one ? 300 : cw * 0.5) / (170 * fw), hb / (170 * fh) / (1 + (TOPF[deco] || 0))) * (D.cols.length === 2 && c.t && c.n < mx ? Math.max(0.55, Math.sqrt(c.n / mx)) : 1), w = 170 * fw * k, h = 170 * fh * k, cx = cw * i + cw / 2, win = D.win === i, cnt = c.on ? (c.k || c.n) : 0, lv = c.lv != null ? c.lv : c.n ? cnt / c.n : 0;
      g += `<g data-col="${i}">${cont({ cx, base, w, h, deco, lv, st: win ? BLUE : INK, sw: win ? 8 : 5 })}${c.t ? T(c.t, cx, base + 28, 32, win ? BLUE : INK) : !one ? T(`${i + 1}`, cx, base + 28, 28) : ''}`;
      if (D.line) g += `<line data-ln="1" x1="${cx - w / 2 - 50}" y1="${base - h}" x2="${cx + w / 2 + 50}" y2="${base - h}" stroke="${C_OB}" stroke-width="7" stroke-dasharray="16 10"/>`;
      g += '</g>';
      if (!c.hide) for (let q = 0; q < c.n; q++) { const r = Math.floor(q / per), nr = Math.min(per, c.n - r * per), x = cx - (c.n > per ? per : nr) * gap / 2 + (q % per) * gap + 4, yy = cy0 + r * (gap + 4), num = q < cnt; g += `<g data-cup="${i}" data-q="${q}">${cupIcon(x, yy, z, c.f, num ? c.from + q : null, D.tot && c.from + q === D.tot || win && !c.t && q === c.n - 1)}${D.tops ? dash(x + 1, yy + z * 0.12, z - 2) : ''}</g>`; }
    });
    if (D.ring) { const w = D.cols[0].n > per ? per * gap : D.cols[0].n * gap; g += `<rect data-ring="1" x="${320 - w / 2 - 10}" y="${cy0 - 8}" width="${w + 20}" height="${rows * (gap + 4) + 10}" rx="16" fill="none" stroke="${BLUE}" stroke-width="6"/>`; }
    const top = Math.max(0, Math.min(...D.cols.map(c => { const [, fw, fh, deco] = shp(c.name), k = Math.min((one ? 300 : cw * 0.5) / (170 * fw), hb / (170 * fh) / (1 + (TOPF[deco] || 0))); return base - 170 * fh * k * (1 + (TOPF[deco] || 0)); })) - 10);
    return { g, y: top, H: mx ? cy0 + rows * (gap + 4) + 8 : base + 12 };
  }
  // cups go in one by one while the water rises with them; lines and rings draw; the answer lights up
  const dmMo = D => (q, svg) => {
    const F = t => [...svg.querySelectorAll(t)];
    if (D.rows) return D.win ? q.draw(F('[data-row] > rect'), { ms: 900 }) : D.tops ? q.draw(F('[data-top]'), { gap: 120, ms: 400 }) : q.light(F('[data-row="0"] rect'));
    if (D.mv != null) { const c = D.cols[D.mv], n = c.k || c.n, w0 = D.was || 0, cu = F(`[data-cup="${D.mv}"]`).filter(e => +e.dataset.q >= w0 && +e.dataset.q < n), wa = F(`[data-col="${D.mv}"] [data-w]`)[0]; q.appear(cu, { gap: 520 }); if (wa) { wa.style.transformBox = 'fill-box'; wa.style.transformOrigin = '50% 100%'; q.to(wa, [{ transform: `scaleY(${w0 / n || 0.02})` }, { transform: 'scaleY(1)' }], { ms: Math.max(900, cu.length * 520), with: true }); } return q; }
    if (D.ring) return q.draw(F('[data-ring]'), { ms: 900 }); if (D.tops) return q.draw(F('[data-top]'), { gap: 200, ms: 450 }); if (D.win != null) return q.light(F(`[data-col="${D.win}"]`)); if (D.line) return q.draw(F('[data-ln]'), { ms: 900 }); return q.light(F('[data-cup]'));
  };

  /* Try it: pour 1 cup at a time until it is full, tap the one that holds more, tap the rows that are full */
  function drawDm(ctx, D) { const { g, H: H1, y = 0 } = dmPic(D), H = Math.round(H1 - y); ctx.v.box.innerHTML = `<svg viewBox="0 ${Math.round(y)} 640 ${H}" xmlns="${NS}" role="img" aria-label="Containers and cups">${g}</svg>`; ctx._lv = null; return size(ctx, 640, H); }
  function tryOf(p, Y, s0) {
    const S = p.steps, U = s0.unit; let filled = 0;
    return S.map((x, i) => { const B = x.D, A = i ? S[i - 1].D : null, last = i === S.length - 1;
      if (B.cols && B.mv != null && /^(count|compare)$/.test(p.kind)) { const k = B.mv, c = B.cols[k], n = c.k || c.n, w = B.was || 0;
        if (p.kind === 'compare' && (filled || c.n < 2)) return { ask: `${x.say.replace(/<[^>]+>/g, '').split(/\. /)[0].replace(/\.$/, '')}. Count the ${pl(s0, 2)}. How many? [[${c.n}]]` }; if (filled) return undefined;
        filled = 1; const f = w, tail = last ? ` How many ${pl(s0, 2)} fill it? [[${c.n}]]` : ''; if (c.n > 1 && c.n <= 10) return Y.step({ ask: `${p.kind === 'compare' ? `Fill ${/^[A-D]$/.test(c.t || '') ? c.t : 'the ' + c.name}. ` : n < c.n ? `Pour in ${n} ${pl(s0, 2)}. ` : `Fill the ${c.name}. `}Tap + for each ${U}.${tail}`, want: n, from: f, max: Math.min(c.n, n + 1), low: n < c.n ? 'Pour in more.' : 'It is not full yet.', plusL: `Pour in 1 ${U}`, minusL: `Take 1 ${U} back`, D: v => ({ ...B, win: null, mv: null, cols: B.cols.map((q, j) => j === k ? { ...q, on: v ? 1 : 0, k: v } : q) }) }); }
      if (last && A && B.cols && B.cols.length > 1 && B.win != null && A.win == null && p.kind === 'compare') { const q = Y.which(x.say, 1); if (q) return Y.pick({ ask: q, at: '[data-col]', key: 'col', want: [B.win], D: A, hint: `Look at how many ${pl(s0, 2)} go in.` }); }
      if (last && A && B.rows && B.win && B.win.length < B.rows.length) return Y.pick({ ask: 'Which rows are full? Tap them.', at: '[data-row]', key: 'row', many: 1, want: B.win, D: A, hint: 'Look at the top of each cup.' });
      return undefined; });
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
    demo(ctx, Pb) {
      const s0 = JSON.parse(ctx.start || 'null'); if (!s0) return null;
      if (SM && SM.demo && Pb && (Pb.text || Pb.answer || Pb.note)) { let p = null; try { p = fitPlan(s0, SM.info(Pb)); } catch (e) { p = null; } if (!p) return p; p.steps = p.steps.filter(Boolean); const q = { kind: p.kind, steps: p.steps.slice() }, Y = window.AwsajTry, pl = SM.demo(ctx, Object.assign(p, { steps: p.steps.map(x => ({ say: x.say, run: S => { S.dm = x.D; }, mo: dmMo(x.D) })) })); return pl && Y ? Y.on(ctx, pl, q, tryOf(q, Y, s0), { names: s0.cmp ? [s0.name, s0.cmp.name] : [] }) : pl; }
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
      if (window.AwsajTry && window.AwsajTry.draw(ctx, drawDm)) return;      // Try it: the student's turn
      if (ctx.s.dm && ctx.mode === 'show') { const { g, H: H1, y = 0 } = dmPic(ctx.s.dm), H = Math.round(H1 - y); ctx.v.box.innerHTML = `<svg viewBox="0 ${Math.round(y)} 640 ${H}" xmlns="${NS}" role="img" aria-label="Containers and cups">${g}</svg>`; ctx._lv = null; return size(ctx, 640, H); }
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
  TK.define(def); if (window.AwsajTask) window.AwsajTask.hook(def);   // the set-up's own task (tk/scale.js)
  window.LESSON_TOOLS_EXTRA = Object.assign(window.LESSON_TOOLS_EXTRA || {}, { pourfill: ['🥛 Fill with cups', c => TK.open('pourfill', c)] });
})();
