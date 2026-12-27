/* Kit tool: patternmaker (Pattern maker). Key and set-up keys as before: { k: 'patternmaker', pattern: 'AB' | 'AAB' | 'ABB' |
   'ABC' | 'AABB' (letters A-E), items: 'shapes' | 'colors' | 'shape' | 'objects', repeats (1-8), blanks (0-8 boxes to fill),
   mistake: 5 (the 5th item is wrong: find it), label }.
   On the shared touch frame (TOOLS_PLAN, 4 Dec): no pop-ups. Tap a thing in the tray = put it in the next empty ? box (or drag
   it into a box: the box says if it fits); tap a filled box = empty it; tap an empty ? box = show what goes there (tap it
   again = hide it); tap a thing in the row = change it to the next thing (to fix the mistake). Under the picture: ? boxes
   − / +; the pattern unit (a ? to show). Behind the gear: Repeats − / +, the pattern AB | AAB | ABB | ABC | AABB | ABCD, the
   things (shapes, cubes, one color, pictures), Empty the boxes. Show steps: say the pattern, fix the mistake, each box in
   turn, then the part that repeats. */
(function () {
  'use strict';
  const TK = window.AwsajTK, W1 = window.AwsajW1, W3 = window.AwsajW3; if (!TK || !W1 || !W3) return;
  const { esc, clamp, int, NS, P2S, HELPBTN, elC, size } = TK.util;
  const PS0 = 92;
  const T2 = () => window.AwsajTools2 || {};
  const SETS = () => T2().PSETS || { shapes: [['circle', 'red'], ['square', 'blue'], ['triangle', 'yellow'], ['star', 'green'], ['heart', 'purple']] };
  const letters = p => String(p || 'AB').toUpperCase().replace(/[^A-E]/g, '').split('').map(ch => ch.charCodeAt(0) - 65);
  let COL = {};      // the colors of the problem's own picture: { circle: 'yellow' } (set-up field cols), used in every drawing
  const shape = (s, v, c, x, y, sz) => { COL = s.cols || {}; if (s.th && s.th[v] && !c) return thing(s.th[v], x, y, sz * .86); const it = SETS()[s.set][v % SETS()[s.set].length]; return T2().pshape ? T2().pshape(it[0], c || it[1], x, y, sz) : `<circle cx="${x}" cy="${y}" r="${sz * 0.4}" fill="${c || '#e5484d'}"/>`; };
  const NAME = (s, v) => { if (s.th && s.th[v]) return s.th[v] + (HEX[s.th[v]] && s.th[v] !== 'orange' ? ' one' : ''); const it = SETS()[s.set][v % SETS()[s.set].length]; return s.set === 'colors' || s.set === 'shape' ? (s.set === 'colors' ? it[1] + ' cube' : it[0]) : it[1] + ' ' + it[0]; };
  /* ------------------------------------------------------------- the things a pattern problem names, drawn by name: "red cube", "big acorn", "cuboid",
     "stone", "clap", "up". Shared with the action pattern: window.AwsajThing = { svg(name, x, y, size), parse(words) } */
  const SM = window.AwsajSM, INK = '#22303c', BLUE = '#1857b8', HEX = { red: '#e5484d', blue: '#3b7dd8', green: '#2fb36b', yellow: '#f5c518', orange: '#f28c28', purple: '#9b59b6', pink: '#ec7fb0', brown: '#a9713d', white: '#fff', black: '#444' };
  const ST = `stroke="${INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"`, SH = { circle: 'red', square: 'blue', triangle: 'yellow', rectangle: 'green', star: 'yellow', heart: 'red', pentagon: 'orange', hexagon: 'purple' };
  const SOLID = ['cube', 'cuboid', 'rectangular prism', 'sphere', 'cylinder', 'cone', 'pyramid', 'square pyramid', 'triangular prism'], ACTS = ['clap', 'stamp', 'tap', 'jump', 'drum', 'bell', 'tap head'];
  const OWN = {
    feather: `<path d="M22 88C24 50 48 14 84 10C88 44 66 74 34 78Z" fill="#9fd3f0" ${ST}/><path d="M12 96L70 26" ${ST}/>`, palm: `<path d="M46 94Q44 60 54 38" stroke="#a9713d" stroke-width="12" fill="none"/><path d="M54 38Q30 14 8 36Q32 30 54 38Q36 44 26 66Q46 50 54 38Q66 48 78 66Q74 44 54 38Q78 26 94 40Q80 14 54 38Q50 18 40 10Q58 14 54 38" fill="#2fb36b" ${ST}/>`,
    ring: `<circle cx="50" cy="50" r="36" fill="#fff" stroke="#e5484d" stroke-width="9"/>`, up: `<path d="M50 8L86 48H64V92H36V48H14Z" fill="#f28c28" ${ST}/>`, down: `<path d="M50 92L86 52H64V8H36V52H14Z" fill="#3b7dd8" ${ST}/>`, arrow: `<path d="M92 50L56 14V36H8V64H56V86Z" fill="#f28c28" ${ST}/>`,
    moon: `<path d="M62 10A42 42 0 1 0 90 66A34 34 0 1 1 62 10Z" fill="#f5c518" ${ST}/>`,
    block: `<rect x="10" y="10" width="80" height="80" rx="5" fill="#2fb36b" ${ST}/>`, stone: `<path d="M10 66C10 44 28 28 50 28S92 46 90 68C88 82 14 84 10 66Z" fill="#9aa4ae" ${ST}/>` };
  const SIZE = /^(big|small|large|long|short)$/, ALI = { dot: 'red circle', tin: 'cylinder', can: 'cylinder', bead: 'circle', 'up arrow': 'up', stomp: 'stamp', hop: 'jump', head: 'tap head', foot: 'stamp', 'palm tree': 'palm', cuboid: 'cuboid' };
  const PK = 'apple banana pear orange strawberry date fish duck cat dog cow frog sheep camel bird car ball teddy star flower leaf shell stone stick feather acorn pinecone palm button cup spoon cookie counter bun sock shoe key block bell drum clap stamp jump tap head arrow up down ring dot moon heart hexagon pentagon'.split(' ').concat(Object.keys(SH), SOLID.filter(k => !/ /.test(k)), ['prism']);
  const single = w => PK.includes(w) || HEX[w] || SIZE.test(w) ? w : w === 'leaves' ? 'leaf' : w === 'strawberries' ? 'strawberry' : /s$/.test(w) && PK.includes(w.slice(0, -1)) ? w.slice(0, -1) : '';
  // glued picture labels ("applepearapplepear") come apart into the things' names
  const glued = w => { const out = []; let r = w; while (r) { const k = PK.concat(Object.keys(HEX)).filter(q => r.startsWith(q)).sort((a, b) => b.length - a.length)[0]; if (!k) return null; out.push(k); r = r.slice(k.length); } return out.length > 1 ? out : null; };
  /* the runs of things in some words: [["shell", "stone", "shell"], ...]; a run ends at any other word */
  function runs(t) {
    const out = []; let cur = [], pre = []; const flush = () => { if (pre.length && pre.some(p => HEX[p])) cur.push(pre.join(' ')); pre = []; if (cur.length) out.push(cur); cur = []; };
    (String(t).replace(/(^|[.?!:”\d]\s*)circle (?=[a-z\d])/gi, '$1. ').toLowerCase().replace(/rectangular prism/g, 'cuboid').replace(/pointing (up|down)/g, '').match(/[a-z]+|[.,:;?!·“”"()]|\d+/g) || []).forEach(w => {
      if (w === ',' || w === 'and' || w === 'then') { if (pre.some(p => HEX[p])) { cur.push(pre.join(' ')); } pre = []; return; } if (w === 'a' || w === 'an' || w === 'the' || w === 'cube' && pre.length && 0) return;
      const g = !single(w) && w.length > 5 && glued(w); if (g) { flush(); out.push(g); return; }
      const k = single(w); if (!k) { flush(); return; }
      if (HEX[k] && pre.some(p => HEX[p])) { cur.push(pre.join(' ')); pre = [k]; return; } if ((HEX[k] && k !== 'orange') || SIZE.test(k)) { pre.push(k); return; }
      cur.push(pre.concat(k).join(' ')); pre = [];
    }); flush(); return out;
  }
  function thing(name, x, y, z) {
    let w = String(name).toLowerCase(); const dn = / (up|down)$/.exec(w); if (dn) { const g = thing(w.slice(0, dn.index), x, y, z); return dn[1] === 'down' ? `<g transform="rotate(180 ${x} ${y})">${g}</g>` : g; }      // "triangle down"
    const own = COL[w] && w; if (COL[w]) w = COL[w][0] === '=' ? COL[w].slice(1) : COL[w] + ' ' + w; if (w === 'ball' || w === 'big ball' || w === 'small ball') w = 'yellow ' + w;      // the balls on the slides are yellow
    let size = 1, col = ''; const at = (g, vb) => `<svg x="${x - z * size / 2}" y="${y - z * size / 2}" width="${z * size}" height="${z * size}" viewBox="${vb || '0 0 100 100'}" overflow="visible">${g}</svg>`;
    w = w.replace(/^(big|large|small|long|short) /, (m, q) => { size = /small|short/.test(q) ? .58 : 1; return ''; }); const c = w.split(' ')[0]; if (HEX[c] && w !== 'orange') { col = c; w = w.slice(c.length).trim(); } w = w.replace(/^(big|large|small) /, (m, q) => { size = q === 'small' ? .58 : 1; return ''; });
    const SL = window.AwsajSlide, hue = () => (SL && (SL.shapeCol(w, SL.PAINT[col]) || SL.PAINT[col])) || HEX[col]; if (!w) { const q = SL && SL.oneOf(col); if (q) return at(q); }      // a red counter, as on the slide
    if (!w) return at(`<rect x="8" y="8" width="84" height="84" rx="8" fill="${HEX[col]}" ${ST}/><rect x="34" y="34" width="32" height="32" fill="rgba(255,255,255,.4)"/>`); if (ALI[w]) { const q = ALI[w].split(' '); w = q.length > 1 && HEX[q[0]] ? (col = col || q[0], q[1]) : ALI[w]; }
    if (w === 'cube' && col && own !== 'cube') return at(`<rect x="8" y="8" width="84" height="84" rx="8" fill="${HEX[col]}" ${ST}/><rect x="34" y="34" width="32" height="32" fill="rgba(255,255,255,.4)"/>`);
    const sa = SL && ((SOLID.includes(w) || w === 'prism') && SL.solid(w === 'prism' ? 'cuboid' : w, HEX[col]) || SL.art(w, HEX[col])); if (sa) return at(sa);      // the slides' own drawing
    if (OWN[w]) return at(col ? OWN[w].replace(/fill="#[0-9a-f]{6}"/, `fill="${HEX[col]}"`) : OWN[w]); if (SOLID.includes(w) || w === 'prism' || w === 'rectangle' || w === 'pentagon' || w === 'hexagon') { const f = window.AwsajSorterArt, g = f && f(w === 'prism' ? 'cuboid' : (col || SH[w] ? (col || SH[w]) + ' ' : '') + w); if (g) return at(g); }
    if (SH[w] && w !== 'star' || w === 'star') { const p = T2().pshape; if (p) return p(w, (SL && SL.shapeCol(w, SL.PAINT[col])) || (col ? hue() : SH[w]), x, y, z * size); }
    const A = window.AwsajActs; if (A && A.has(w)) return at(A.svg(w)); const M = window.AwsajMLPics, P1 = window.AwsajP1; if (M && M.has(w)) return M.pic(w, HEX[col], x - z * size / 2, y - z * size / 2, z * size); if (P1 && P1.hasKind(w)) return P1.pic(w, HEX[col] || P1.kindCol(w), x - z * size / 2, y - z * size / 2, z * size);
    return at(`<rect x="4" y="22" width="92" height="56" rx="10" fill="#fff3c4" ${ST}/><text x="50" y="52" font-size="${Math.min(34, 150 / Math.max(3, w.length))}" font-weight="800" fill="${INK}" text-anchor="middle" dominant-baseline="middle">${esc(w)}</text>`);
  }
  window.AwsajThing = { svg: (...q) => { COL = {}; return thing(...q); }, runs, known: w => runs(w).length === 1 && runs(w)[0].length === 1 };

  /* what the problem says about its pattern: { th: [name of each letter], m: things given, next: [names], sure } or null */
  function readP(cfg, I) {
    const u = letters(cfg.pat), L = u.length, K = [...new Set(u)], A = I.answer, how = I.exact ? [] : I.how, T = I.text.replace(/\?\s*[AB]+C?\b/g, ' ? '), note = !I.exact && /\?|\./.test(T) ? T.split(/[?.]/).pop() : '', src = [A].concat(how, [T]), all = src.flatMap(runs);
    const fit = r => { if (r.length < K.length) return null; const m = {}, used = {}; for (let i = 0; i < r.length; i++) { const k = u[i % L]; if (m[k] == null) { if (used[r[i]]) return null; m[k] = r[i]; used[r[i]] = 1; } else if (m[k] !== r[i]) return null; } return K.every(k => m[k] != null) ? m : null; };
    let map = null, len = 0; const tr = runs(T); tr.concat(all).some(r => { const f = fit(r); if (f && r.length > 1) { map = f; if (tr.includes(r) && r.length > L) len = r.length; return true; } return false; });
    // the next things: the last ones the answer (or the note, or the how-to) names
    const nq = (T.match(/(\?+)\s*$/) || T.match(/(\?\?+)/) || [])[1], cnt = +(/next (\d)/.exec(T) || [])[1] || (nq && nq.length > 1 ? nq.length : /continue the pattern/i.test(T) && I.exact ? Math.min(4, (runs(A)[0] || [1]).length) : 1); let nx = null;
    const cand = I.exact ? [A] : [note].concat(/what comes next[^.:]*: ([^.]*)/i.exec(how.join(' ')) ? [/what comes next[^.:]*: ([^.]*)/i.exec(how.join(' '))[1]] : [], how.filter(h => !/^(point and )?say:?.*,.*,/i.test(h)).reverse().map(h => h.replace(/^.*?(what comes after|after)\b[^.]*\.?/i, '')));
    for (const c of cand) { const r = runs(c.replace(/.*next:/, '').replace(/^.*(?:cards?|option) /, '')); if (r.length) { nx = r[0]; break; } }
    const last = (/last (?:shape|one)?\s*(?:is|was) (?:a )?([a-z ]+)/i.exec(how.join('. ')) || /after ([a-z]+) comes/i.exec(how.join('. ')) || /comes after ([a-z]+)/i.exec(how.join('. ')) || /^\W*([A-Z][a-z]+) was last/.exec(how.join('. ')) || [])[1];
    if (nx && map && Object.values(map).every(w => HEX[w])) nx = nx.map(w => HEX[w.split(' ')[0]] ? w.split(' ')[0] : w); // "the blue counter" is blue
    return { u, L, K, map, len, nx: nx && nx.slice(0, Math.max(cnt, 1)), cnt, last: last && (runs(last)[0] || [])[0] };
  }
  /* the things of each letter: the ones the problem names, the rest from the set-up's own things */
  function things(s, I) {
    if (s.things) { const R0 = readP(s, I); return { th: s.things, g: s.len || s.row.length, sure: true, cnt: s.next || R0.cnt, own: 1, nx: null, guess: 0, named: s.things.length }; }      // the set-up says what is in the problem's own picture
    const R = readP(s, I); if (s.len) R.len = s.len; const kn = Object.values(R.map || {}).concat(R.nx || []), cls = !kn.length ? s.set : kn.every(w => HEX[w]) ? 'colors' : kn.every(w => SH[w.split(' ').pop()] || SOLID.includes(w)) ? 'shapes' : 'objects', base = s.names && !kn.length ? s.names : (cls === 'colors' ? ['red', 'blue', 'yellow', 'green', 'purple'] : cls === 'objects' ? ['apple', 'banana', 'star', 'flower', 'fish'] : ['circle', 'square', 'triangle', 'star', 'heart']); let m = R.map, sure = !!R.map, n0 = s.row.length, g = R.len || n0;
    const nextOk = n => !R.nx || R.nx.every((w, i) => m[R.u[(n + i) % R.L]] === w);
    if (!m) { m = {}; if (R.nx) { let n = n0; const set = k => { m = {}; R.nx.forEach((w, i) => { m[R.u[(k + i) % R.L]] = w; }); if (R.last) m[R.u[(k - 1) % R.L]] = m[R.u[(k - 1) % R.L]] || R.last; const v = Object.values(m); return new Set(v).size === v.length && nextOk(k); }; if (!set(n) && !set(n = n0 + 1)) return null; g = n; sure = true; } }
    else if (R.nx && !nextOk(g)) { const c = [n0, n0 + 1, n0 + 2, n0 - 1].find(q => q >= R.L && nextOk(q)); if (c) g = c; else R.bad = 1; }
    const L = Object.values(m), miss = R.K.filter(k => m[k] == null); miss.forEach(k => { m[k] = base.find(w => !Object.values(m).includes(w)); });
    const big = Object.values(m).map(w => /^big (.*)/.exec(w)).find(Boolean); if (big) { R.K.forEach(k => { if (m[k] === big[1]) m[k] = 'small ' + big[1]; }); if (R.nx) R.nx = R.nx.map(w => w === big[1] ? 'small ' + w : w); }
    const th = []; R.K.forEach(k => { th[k] = m[k]; }); return { th, g, sure, cnt: R.cnt, bad: R.bad, guess: miss.length, nx: R.nx, named: L.length };
  }

  /* ------------------------------------------------------------- Show me. S.dm: { row: [names], q: [names or null for a ? box], lit, loops: [[from, to]], bad, num, arrow, res, copy: [names] } */
  let NOW = null; const els = q => NOW ? [...NOW.querySelectorAll(q)] : [], tw = (t, z) => String(t).length * z * 0.56, TX = (x, y, t, z, c) => `<text x="${x}" y="${y}" font-size="${z}" font-weight="800" fill="${c || INK}" text-anchor="middle" dominant-baseline="middle">${esc(t)}</text>`;
  function drawDm(ctx, D) {
    COL = ctx.s && ctx.s.cols || {};
    const rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, on = rm.w > 40 && rm.h > 40, W = 900, H = on ? Math.max(380, Math.min(1050, W * rm.h / rm.w)) : 600, fz = on ? Math.max(26, Math.min(42, 17 * W / rm.w)) : 27, rh = fz * 2.5, g = [], n = Math.max(D.max || 0, D.row.length + (D.q || []).length), U = D.L || 2, nl = D.num ? fz * 1.4 : 0, rows2 = D.copy != null || D.two ? 2 : 1;
    let best = null; for (let p = Math.max(U, 2); p <= n + U; p++) { if (p < n && (p % U || rows2 > 1)) continue; const R = Math.ceil(n / p), z = Math.min((W - 30) / Math.min(p, n), (H - rh - 14) / (R * rows2) - nl - 14, 170); if (!best || z > best.z + 2) best = { p, R, z }; }
    const key = n + '|' + U + '|' + rows2 + '|' + rm.w, was = ctx._pmp; if (was && was.key === key && was.p !== best.p) { const R = Math.ceil(n / was.p), z1 = Math.min((W - 30) / Math.min(was.p, n), (H - rh - 14) / (R * rows2) - nl - 14, 170); if (z1 > best.z * .8) best = { p: was.p, R, z: z1 }; } ctx._pmp = { key, p: best.p }; // the rows stay as they are from step to step
    const { p, R, z } = best, rg = Math.min(46, (H - rh - R * rows2 * (z + nl)) / (R * rows2 + 1)), top = (H - rh - (R * rows2 * (z + nl) + (R * rows2 - 1) * Math.max(8, rg))) / 2 + z / 2, w0 = (W - Math.min(p, n) * z) / 2, XY = (i, c) => [w0 + (i % p + .5) * z, top + (Math.floor(i / p) * rows2 + (c || 0)) * (z + nl + Math.max(8, rg))];
    (D.loops || []).forEach((l, j) => { for (let a = l[0]; a < l[1];) { const b = Math.min(l[1], (Math.floor(a / p) + 1) * p), A = XY(a), B = XY(b - 1); g.push(`<rect data-loop="${j}" x="${A[0] - z * .48}" y="${A[1] - z * .5}" width="${B[0] - A[0] + z * .96}" height="${z}" rx="${z * .2}" fill="${j ? '#eef4fd' : '#fff3c4'}" stroke="${j ? BLUE : '#d4a514'}" stroke-width="6"/>`); a = b; } });
    const item = (w, i, c) => { const [x, y] = XY(i, c); return `<g data-${c ? 'cp' : 'pi'}="${i}">${(D.lit || []).includes(i) && !c ? `<rect x="${x - z * .45}" y="${y - z * .47}" width="${z * .9}" height="${z * .94}" rx="14" fill="#fff3c4" stroke="#d4a514" stroke-width="5"/>` : ''}${thing(w, x, y, z * .82)}</g>${D.bad === i && !c ? `<circle data-bad="1" cx="${x}" cy="${y}" r="${z * .48}" fill="none" stroke="${BLUE}" stroke-width="8"/>` : ''}`; };
    D.row.forEach((w, i) => { g.push(item(w, i)); if (D.num) { const [x, y] = XY(i); g.push(`<g data-num="${i}">${TX(x, y + z / 2 + nl * .5, D.lab ? D.lab[i] : i + 1, fz * 1.15, D.bad === i ? BLUE : INK)}</g>`); } });
    (D.q || []).forEach((w, k) => { const i = D.row.length + k, [x, y] = XY(i); g.push(`<rect data-qb="${k}" x="${x - z * .43}" y="${y - z * .43}" width="${z * .86}" height="${z * .86}" rx="14" fill="#fff" stroke="${BLUE}" stroke-width="6"${w ? '' : ' stroke-dasharray="12 9"'}/>${w ? `<g data-qt="${k}">${thing(w, x, y, z * .7)}</g>` : TX(x, y + 2, '?', z * .5, BLUE)}`); if (D.num) g.push(`<g data-num="${i}">${TX(x, y + z / 2 + nl * .5, i + 1, fz * 1.15)}</g>`); });
    (D.copy || []).forEach((w, i) => g.push(item(w, i, 1)));
    if (D.res) { const t = D.res, zz = Math.min(fz * 1.5, (W - 60) / Math.max(1, tw(t, 1))), bw = Math.min(W - 16, tw(t, zz) + 56); g.push(`<g data-res="1"><rect x="${W / 2 - bw / 2}" y="${H - rh + 6}" width="${bw}" height="${rh - 14}" rx="16" fill="#fff" stroke="${BLUE}" stroke-width="5"/>${TX(W / 2, H - rh / 2 + 1, t, zz, BLUE)}</g>`); }
    ctx._cells = { XY, z };
    ctx.v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Pattern">${g.join('')}</svg>`; NOW = ctx.v.box.querySelector('svg'); size(ctx, W, H);
  }
  const LST = L => L.join(', '), CAP = t => t.charAt(0).toUpperCase() + t.slice(1), EQT = (t, v, d) => `${TK.EQ.op(t)}${TK.EQ.op('=')}${TK.EQ.a(v, d)}`, ORD = n => n + (n % 10 === 1 && n % 100 !== 11 ? 'st' : n % 10 === 2 && n % 100 !== 12 ? 'nd' : n % 10 === 3 && n % 100 !== 13 ? 'rd' : 'th');
  const US = t => String(t).replace(/\bcuboid/g, 'rectangular prism').replace(/\bCuboid/g, 'Rectangular prism');   // US name on screen (the picture's key stays 'cuboid')
  function planOf(s, I) {
    const P = planKey(s, I); if (!P || !P.steps) return P;
    P.steps.forEach(x => { x.say = US(x.say); const run = x.run; if (run) x.run = S => { run(S); if (S.dm && S.dm.res) S.dm.res = US(S.dm.res); }; });
    const eq = P.eq; if (typeof eq === 'function') P.eq = d => US(eq(d)); return P;
  }
  function planKey(s, I) {
    const Q = I.low, A = SM.lower(I.answer), near = A + (I.exact ? '' : ' ' + SM.lower(I.how.join(' '))), T = things(s, I); if (!T) return null; const { y, o, a } = SM, u = letters(s.pat), L = u.length, nm = i => T.th[u[i % L]], unit = Array.from({ length: L }, (_, i) => nm(i)), st = [], cur = {}, rep = unit.length === 2 && unit[0] === unit[1] ? null : unit;
    if (!rep || /gap|turn|match the same pattern/.test(Q)) return null; const seq = n => Array.from({ length: n }, (_, i) => nm(i)), push = (say, d, mo) => { const D = JSON.parse(JSON.stringify(Object.assign(cur, d))); st.push({ say, run: S => { S.dm = JSON.parse(JSON.stringify(D)); }, mo }); };
    const RU = LST(unit), oR = RU.length > 26 ? `<b>${RU}</b>` : o(RU), loops = n => Array.from({ length: Math.floor(n / L) }, (_, r) => [r * L, r * L + L]), end = (say, why, echo, d, mo) => push(say + SM.end(why, echo), d, q => { if (mo) mo(q); q.fade(els('[data-res]')); }), it = i => els(`[data-pi="${i}"]`)[0], chip = t => t.length > 24 ? `<b>${t}</b>` : y(t), chipA = t => t.length > 26 ? `<b>${t}</b>` : a(t), // a chip does not wrap: long lists are bold words
      ringAll = (q, L1) => q.ring(L1.map(it).filter(Boolean), { gap: 260 });
    const say1 = (n, more) => push(`Say the pattern: ${chip(LST(seq(Math.min(n, 8))))}${n > 8 ? ' ...' : '.'}`, Object.assign({ row: seq(n), L }, more || {}), q => q.appear(els('[data-pi]'), { gap: 220 }));
    const say2 = n => push(`Find the part that repeats: ${oR}.`, { loops: loops(n) }, q => q.draw(els('[data-loop]'), { gap: 350 })); const fin = (kind, eq) => ({ kind, eq: d => EQT(eq[0], eq[1], d), steps: st }), an = w => HEX[w] || (window.AwsajActs && window.AwsajActs.has(w)) || !(SH[w.split(' ').pop()] || SOLID.includes(w) || window.AwsajP1 && window.AwsajP1.hasKind(w)) ? w : (/^[aeiou]/.test(w) ? 'an ' : 'a ') + w, whole = n => LST(seq(Math.max(L, Math.floor(Math.min(n, 8) / L) * L))), WHY = 'The same part comes again and again.', ECH = L < 5 ? `<b>${unit.slice(0, 7).join(', ')}</b>, again and again.` : 'The same part comes <b>again</b>.';
    const n0 = s.row.length, okU = !I.exact || T.sure;
    /* the 10th shape; count to the 4th */
    const nth = Q.match(/(\d+)(?:st|nd|rd|th) (shape|one|thing|color)/); if (nth) {
      const N = +nth[1]; if (N > 18 || N < 2) return null; const w0 = runs(T.nx ? LST(T.nx) : I.answer)[0]; if (!T.sure) return null; const X = nm(N - 1); if (!w0 || !near.includes(X.split(' ').pop())) return null; const m = Math.min(n0, N - 1), full = n0 >= N;
      push(`Say the pattern. Say the number of each one.`, { row: seq(full ? n0 : m), L, num: 1, q: full ? [] : Array(N - m).fill(null) }, q => q.appear(els('[data-pi], [data-num]'), { gap: 120 })); push(`Find the part that repeats: ${oR}. It has ${L}.`, { loops: loops(m) }, q => q.draw(els('[data-loop]'), { gap: 300 }));
      if (!full) push(`Keep going to ${y(String(N))}. ${N - m > 1 ? 'Fill the boxes in order.' : 'Which part is it in?'}`, N - m > 1 ? { q: Array.from({ length: N - m }, (_, i) => i === N - m - 1 ? null : nm(m + i)) } : {}, q => N - m > 1 ? q.appear(els('[data-qt]'), { gap: 300 }) : q.ring(els('[data-qb]')));
      end(`The ${ORD(N)} one is the ${a(X)}.`, `The repeat has ${L} things. We counted to ${N}.`, `The ${ORD(N)} is the <b>${X}</b>.`, Object.assign({ res: `${ORD(N)}: ${X}` }, full ? { bad: N - 1 } : { q: Array.from({ length: N - m }, (_, i) => nm(m + i)) }), q => full ? q.ring([it(N - 1)]) : q.appear(els(`[data-qt="${N - m - 1}"]`))); return fin('the nth', [ORD(N), X]);
    }
    /* find the mistake */
    if (/mistake/.test(Q) || /is (it|this) a (repeating )?pattern/.test(Q) && s.mis != null) {
      let k = s.mis; const pl = +(/(\d+)(?:st|nd|rd|th)|place (\d+)/.exec(near) || []).slice(1).find(Boolean); if (k == null && pl) k = pl - 1; if (k == null) return null; if (pl && pl !== k + 1 || /missing/.test(A)) return null; const all = /A\W*B\W*C\W*D\W*E/.test(I.text), lt = String.fromCharCode(65 + k); if (I.exact && /^[a-f]:/.test(A) && A[0].toUpperCase() !== lt) return null;
      const bw = runs(I.answer).flat().find(w => w !== nm(k) && !unit.includes(w) && (!unit.every(z => HEX[z]) || HEX[w])) || (/pyramid/.test(A) && !unit.includes('pyramid') ? 'pyramid' : unit.find(w => w !== nm(k))), n = s.len || n0, row = seq(n); row[k] = bw; if (I.exact && !T.sure && runs(I.answer).length) return null; const lab = all ? Array.from({ length: n }, (_, i) => String.fromCharCode(65 + i)) : null, nmk = all ? lt : `number ${k + 1}`, isQ = /is (it|this)/.test(Q); if (isQ && !/^no|not a pattern|bottom/.test(near)) return null;
      const g0 = Math.floor(k / L); push(`Say the pattern: ${chip(LST(row.slice(0, Math.min(8, k))))} ...`, { row, L, num: 1, lab }, q => q.appear(els('[data-pi], [data-num]'), { gap: 110 })); push(`The part that repeats is ${oR}.`, { loops: loops(g0 * L) }, q => q.draw(els('[data-loop]'), { gap: 350 }));
      push(`Check the next ones. After ${row[k - 1] || 'the start'} we need ${an(nm(k)).replace(nm(k), '')}${o(nm(k))}.`, { lit: [k - 1, k].filter(i => i >= 0) }, q => ringAll(q, Array.from({ length: k - g0 * L + 1 }, (_, i) => g0 * L + i)));
      end(isQ ? `${CAP(nmk)} is ${an(bw)}, not ${an(nm(k))}. ${a('No')}, it does not repeat.` : `The mistake is ${a(nmk)}. It is ${an(bw)}, not ${an(nm(k))}.`, 'It breaks the part that repeats.', `It should be ${an(nm(k)).replace(nm(k), '')}<b>${nm(k)}</b>.`, { bad: k, lit: [], res: isQ ? 'No: the pattern breaks here' : `Mistake: ${nmk}` }, q => q.draw(els('[data-bad]'))); return fin('mistake', isQ ? ['Is it a pattern?', 'No'] : ['Mistake', all ? lt : ORD(k + 1)]);
    }
    /* what comes next */
    if (/next|comes after|keep going|continue the|\?\s*$/.test(Q) && !/rule is|find the (rule|repeat)|same rule/.test(Q) && (s.bl.length || s.names) || /, \?$/.test(Q)) {
      if (I.exact && !T.sure || T.bad) return null; if (!T.sure && I.exact) return null; const m = T.g, c = Math.min(4, T.cnt), nx = Array.from({ length: c }, (_, i) => nm(m + i)); if (T.own ? 0 : I.exact ? !T.nx || T.nx.some((w, i) => w !== nx[i]) : T.nx && T.nx.some((w, i) => i < c && w !== nx[i])) return null; const done = m % L;
      say1(m, { q: Array(c).fill(null) }); say2(m); push(done ? `The repeat starts again: ${y(LST(unit.slice(0, done)))}. ${CAP(unit.slice(0, done).pop())} is number ${done} of ${L}.` : `The last repeat is full. So we start again from the first one.`, { lit: done ? Array.from({ length: done }, (_, i) => m - done + i) : [0] }, q => q.ring((done ? Array.from({ length: done }, (_, i) => m - done + i) : [0]).map(it)));
      end(`${c > 1 ? `The next ${c} are` : 'Next is'} ${nx.map(a).join(', ')}.`, `The part that repeats is ${RU}.`, c > 1 ? `Next: <b>${LST(nx)}</b>.` : `<b>${CAP(nx[0])}</b> comes next.`, { q: nx, lit: [], res: 'Next: ' + LST(nx) }, q => q.appear(els('[data-qt]'), { gap: 450 })); return fin('next', ['Next', LST(nx)]);
    }
    /* copy a pattern; keep a rule going; make a pattern */
    if (/copy|same pattern|same tower|same rule|under it|make (a|an|your)|color (a |the |your )|necklace|bracelet|show (each|the) repeat|then it repeats|choose|draw the (same|repeat)|show my pattern|cubes the same/.test(Q) && !/circle the|find the (repeat|rule|part)/.test(Q)) {
      const free = /own|choose|any|your rule|use 2 colors|find [23] colors|same rule/.test(Q + near); if (I.exact && !T.sure && !free) return null; const cop = /copy|same pattern|same tower|under it|cubes the same/.test(Q) && !free, m = Math.max(2 * L, Math.min(n0 + (cop ? 0 : s.bl.length), 12)), R = Math.floor(m / L); let M = R * L; const tim = +(/(\d) times/.exec(Q) || [])[1], RR = tim || R, MM = RR * L; if (MM > 16) return null;
      if (cop) { M = L > 2 ? 2 * L : Math.min(M, 6); say1(M, { two: 1 }); say2(M); push(`Copy 1 repeat: ${oR}.`, { copy: seq(L) }, q => q.appear(els('[data-cp]'), { gap: 350 })); end(`Copy it again. The pattern is ${chipA(whole(M))}${M > 8 ? ', again and again' : ''}.`, 'The 2 rows match, one under one.', ECH, { copy: seq(M), res: 'The same pattern' }, q => q.appear(els('[data-cp]').slice(L), { gap: 220 })); return fin('copy', ['Repeat', RU]); }
      push(`${free ? `Choose ${unit.length === new Set(unit).size ? L : new Set(unit).size} different things. This is our rule: ` : 'The part that repeats is '}${oR}.`, { row: seq(L), L, max: MM, loops: [[0, L]] }, q => { q.appear(els('[data-pi]'), { gap: 350 }); q.draw(els('[data-loop]')); }); push(`Do it again: ${oR}. That is 2 times.`, { row: seq(2 * L), loops: loops(2 * L) }, q => { q.appear(els('[data-pi]').slice(L), { gap: 350 }); q.draw(els('[data-loop="1"]')); }); if (RR > 2) push(`Keep going. Now we have it ${RR} times.`, { row: seq(MM), loops: loops(MM) }, q => { q.appear(els('[data-pi]').slice(2 * L), { gap: 200 }); q.draw(els('[data-loop]').slice(2), { gap: 200 }); });
      end(`The pattern is ${chipA(whole(MM))}${MM > 8 ? ', again and again' : ''}.${free ? ' Yours can be different.' : ''}`, WHY, ECH, { loops: loops(MM), res: `${CAP(RU)}, ${RR} times` }, q => q.light(els('[data-pi]'))); return fin('make', ['Repeat', RU]);
    }
    /* the part that repeats, the rule, is it a pattern? */
    if (/repeat|rule|find the pattern|circle the pattern|is it a pattern|pattern in|sound pattern/.test(Q)) {
      if (I.exact && !T.sure) return null; const isQ = /is it a pattern|is this a (repeating )?pattern/.test(Q); if (isQ && /^no/.test(near)) return null; const m = Math.max(2 * L, s.len || Math.min(n0 + s.bl.length, 12)), M = Math.floor(m / L) * L; if (runs(I.text).some(r => r.length === L && LST(r) !== RU && r.length > 2 && !T.own && I.exact && !A.includes(LST(r)) && !A.includes(RU))) return null;
      say1(M); push(`It starts with ${y(unit[0])}. Look for where it all starts again.`, { lit: [0, L] }, q => ringAll(q, [0, L])); push(`Draw a loop around each part: ${oR}.`, { lit: [], loops: loops(M) }, q => q.draw(els('[data-loop]'), { gap: 420 }));
      end(isQ ? `${a('Yes')}, it is a pattern. ${CAP(RU)} repeats.` : `The part that repeats is ${a(RU)}.`, WHY, ECH, { res: (isQ ? 'Yes: ' : 'Repeats: ') + RU }, q => q.light(els('[data-loop="0"]'))); return fin('repeat', isQ ? ['Is it a pattern?', 'Yes'] : ['Repeats', RU]);
    }
    void okU; return null;
  }
  // shared with the action pattern: s = { pat, set, names, row, bl, mis }, names = its actions, used when the problem names no things
  window.AwsajPattern = { demo: (ctx, s, P) => SM.demo(ctx, planOf(s, SM.info(P))), draw: drawDm, thingsOf: s => { const I = pageI(), T = I && things(s, I); return T && T.sure ? T.th : null; } };
  // the page's own problem, for Try it: its things on the row and in the tray
  const pageI = () => { try { const el = TK.probEl && TK.probEl(); return el && SM ? SM.info({ text: TK.textOf(el) }) : null; } catch (e) { return null; } };
  function unitOf(s) {
    const r = s.row; for (let L = 1; L <= r.length / 2; L++) if (r.every((v, i) => v === r[i % L])) return r.slice(0, L).map(v => String.fromCharCode(65 + v)).join('');
    return '';
  }
  const def = {
    key: 'patternmaker', title: 'Pattern maker', icon: '🔺', place: 'band', kit: 'Cards', ctrlAt: 'under', fluid: 'both', headH: 0, winId: 'p-patternmaker',
    winW: (ctx, AW) => Math.min(AW * 0.6, 900),
    init(cfg) {
      const s = { set: SETS()[cfg.items] ? cfg.items : 'shapes', pat: String(cfg.pattern || 'AB').toUpperCase(), reps: clamp(int(cfg.repeats, 3), 1, 8), nb: clamp(int(cfg.blanks, 2), 0, 8), mistake: cfg.mistake != null ? int(cfg.mistake, 0) : 0, cols: cfg.cols || null, len: int(cfg.len, 0), things: Array.isArray(cfg.things) ? cfg.things.map(String) : null, next: int(cfg.next, 0) };
      if (s.next) s.nb = s.next;
      this.build(s); const I = pageI(); if (I) { try { const T = things(s, I); if (T && T.sure) s.th = T.th.map(x => x || null); } catch (e) { /* the set-up's own things */ } }
      return s;
    },
    build(s) {
      const u = letters(s.pat); if (!u.length) u.push(0, 1);
      s.row = []; for (let r = 0; r < s.reps; r++) u.forEach(x => s.row.push(x)); if (s.len) s.row = Array.from({ length: s.len }, (_, i) => u[i % u.length]);
      s.bl = []; for (let i = 0; i < s.nb; i++) s.bl.push({ w: u[(s.row.length + i) % u.length], g: null });
      s.mis = null;
      if (s.mistake) { const k = clamp(s.mistake - 1, 0, s.row.length - 1); s.row[k] = (s.row[k] + 1) % Math.max(2, Math.max(...u) + 1); s.mis = k; }
      return s;
    },
    read: ctx => [{ k: 'u', label: 'The pattern unit', val: unitOf(ctx.s) || 'no repeat yet', big: true }],
    controls(ctx) {
      const s = ctx.s, re = o => { def.build(Object.assign(s, o, { mistake: 0, len: 0 })); s.rev = {}; ctx.sel = null; };
      return [
        { t: 'step', k: 'nb', label: '? boxes', val: s.bl.length, min: 0, max: 8,
          inc: () => { if (s.row.length + s.bl.length >= 18) { ctx.toast('Up to 18 things'); return false; } const u = letters(s.pat); s.bl.push({ w: u[(s.row.length + s.bl.length) % u.length], g: null }); s.nb = s.bl.length; },
          dec: () => { if (!s.bl.length) return false; s.bl.pop(); s.nb = s.bl.length; delete s.rev['b' + s.bl.length]; ctx.sel = null; } },
        { t: 'step', k: 'reps', label: 'Repeats', val: s.reps, min: 1, max: 8, opt: true, inc: () => re({ reps: s.reps + 1 }), dec: () => re({ reps: s.reps - 1 }) },
        { t: 'seg', k: 'pat', label: 'Pattern', val: s.pat, opt: true, opts: ['AB', 'AAB', 'ABB', 'ABC', 'AABB', 'ABCD'].map(x => [x, x]), pick: v => re({ pat: String(v), th: null, things: null }) },
        { t: 'seg', k: 'set', label: 'Things', val: s.set, opt: true, opts: [['shapes', 'Shapes'], ['colors', 'Cubes'], ['shape', 'One color'], ['objects', 'Pictures']].filter(o => SETS()[o[0]]), pick: v => { s.set = v; s.th = null; s.things = null; } },
        { t: 'btn', k: 'empty', label: 'Empty the boxes', ic: 'trash', opt: true, dis: !s.bl.some((b, k) => b.g != null || s.rev['b' + k]), why: 'The boxes are empty',
          run: () => { s.bl.forEach((b, k) => { b.g = null; s.rev['b' + k] = false; }); s.all = false; } },
      ];
    },
    // what the model shows (tools_touch_test): the pattern unit when shown (the things are pictures, not numbers)
    shows(ctx) { return ctx.shown('u') ? [unitOf(ctx.s) || 'no repeat yet'] : []; },
    demo(ctx, P) { const s0 = JSON.parse(ctx.start || 'null'); return s0 && SM ? SM.demo(ctx, planOf(s0, SM.info(P))) : null; },
    // Show steps (Tim, 4 Dec): one repeat of the pattern a step (the later ones together), lit, with how many repeats so
    // far; the mistake lit and fixed; one ? box a step (2 a step when there are many), lit, with what goes there; the last
    // step lights the part that repeats
    steps(ctx) {
      const s = ctx.s, u = letters(s.pat), out = [], L = u.length, reps = Math.floor(s.row.length / L), IT = i => `[data-it="${i}"] > rect.w3-hit`, BX = k => `[data-bl="${k}"] > rect.pm-box`;
      const nm = is => { const t = is.map(i => NAME(s, s.row[i] === u[i % L] ? s.row[i] : u[i % L])).join(', '); return t[0].toUpperCase() + t.slice(1); };
      const grp = [[0, 1]]; if (reps > 1) { if (reps <= 3) for (let r = 1; r < reps; r++) grp.push([r, r + 1]); else grp.push([1, 2], [2, reps]); }
      grp.forEach(([r0, r1]) => {
        const is = []; for (let i = r0 * L; i < r1 * L; i++) is.push(i);
        out.push({ say: r0 === 0 ? `${nm(is)}. That is ${s.pat} once.` : r1 - r0 > 1 ? `${r1 - r0} more times. ${s.pat} ${r1} times so far.` : `${nm(is)}. ${s.pat} again: ${r1} times so far.`, hi: is.map(IT), run: null });
      });
      if (s.mis != null && s.row[s.mis] !== u[s.mis % L]) { const k = s.mis, w = u[k % L];
        out.push({ say: `Thing ${k + 1} does not fit. It should be a ${NAME(s, w)}.`, hi: IT(k), run: S => { S.row[k] = w; } }); }
      const open = s.bl.map((b, k) => k).filter(k => !ctx.shown('b' + k)), per = open.length > 4 ? 2 : 1;
      for (let j = 0; j < open.length; j += per) {
        const ks = open.slice(j, j + per);
        out.push({ say: ks.map(k => `Box ${k + 1}: a ${NAME(s, s.bl[k].w)}`).join('. ') + '.', hi: ks.map(BX), run: S => ks.forEach(k => { S.rev['b' + k] = true; }) });
      }
      out.push({ say: `The part that repeats is ${s.pat}.`, hi: u.map((x, i) => IT(i)), run: S => { S.rev.u = true; } });
      return out;
    },
    summary: ctx => { const s = ctx.s; return { pattern: s.pat, set: s.set, row: s.row.slice(), blanks: s.bl.map(b => b.g), want: s.bl.map(b => b.w), shown: s.bl.map((b, k) => ctx.shown('b' + k)), right: s.bl.filter(b => b.g === b.w).length, unit: unitOf(s), mistake: s.mis, coloured: Object.keys(s.col).length, ink: s.ink.length }; },
    // the row and the tray as close as they can be, the drawing as wide as the wider of them (no wide empty margin); the
    // row wraps into rows (at a whole pattern unit when it can) when that draws the things bigger in the room (fluid: 'both')
    geo(s, per, ps0) {
      const n = s.row.length + s.bl.length, p = Math.max(1, Math.min(n, per || s._per || n)), R = Math.ceil(n / p), PS = ps0 || s._ps || PS0;
      const sz = clamp(Math.floor(880 / Math.max(p, 6)), 48, 132), N = this.trayN(s), tw = N * (PS + 18) + 18;
      const W = Math.max(p * sz, tw) + 12, Y = sz / 2 + 6, TY = 6 + R * sz + 22 + 14 + PS / 2;
      return { n, p, R, sz, PS, W, Y, TY, H: TY + PS / 2 + 16, x0: (W - p * sz) / 2, px0: (W - tw) / 2 + 18,
        at: i => [(W - p * sz) / 2 + (i % p) * sz + sz / 2, Y + Math.floor(i / p) * sz] };
    },
    // how many things in a row for this room: the biggest things
    fit(ctx) {
      const s = ctx.s, n = s.row.length + s.bl.length, rm = ctx.room ? ctx.room() : { w: 0, h: 0 }, u = Math.max(1, letters(s.pat).length);
      let best = n, tp = PS0;
      if (rm.w > 40 && rm.h > 40 && n > 3) {
        const k = p => { const G = this.geo(s, p, PS0); return Math.min(rm.w / G.W, rm.h / G.H) * G.sz; };
        const ps = []; for (let p = Math.ceil(n / 3); p <= n; p++) ps.push([p, k(p)]);
        // rows of whole pattern units (AAB / AAB) when the things come out at least 80% as big: the unit lines up
        const top = Math.max(...ps.map(q => q[1])), by = (a, b) => b[1] - a[1];
        best = (ps.filter(q => (q[0] % u === 0 || q[0] === n) && q[1] >= top * 0.8).sort(by)[0] || ps.filter(q => q[1] >= top * 0.97).sort(by)[0])[0];
        // and the tray's things bigger while the room has height to spare (the row's things stay as big)
        const k0 = k(best), kp = q => { const G = this.geo(s, best, q); return Math.min(rm.w / G.W, rm.h / G.H) * G.sz; };
        tp = [128, 116, 104].find(q => kp(q) >= k0 * 0.99) || PS0;
      }
      Object.defineProperty(s, '_per', { value: best, writable: true, configurable: true, enumerable: false });
      Object.defineProperty(s, '_ps', { value: tp, writable: true, configurable: true, enumerable: false });
    },
    trayN: s => Math.min(SETS()[s.set].length, Math.max(...letters(s.pat), 1) + 2),
    draw(ctx) {
      if (ctx.s.dm && ctx.mode === 'show') return drawDm(ctx, ctx.s.dm);
      this.fit(ctx);
      const { s, v } = ctx, G = this.geo(s), sel = ctx.sel || {}, { W, H, TY } = G;
      let g = '';
      s.row.forEach((x, i) => { const [cx, Y] = G.at(i); g += `<g data-it="${i}"><rect class="w3-hit${sel.it === i ? ' sel' : ''}" x="${cx - G.sz / 2 + 2}" y="${Y - G.sz / 2}" width="${G.sz - 4}" height="${G.sz}" rx="12"/>${shape(s, x, s.col['p' + i], cx, Y, G.sz * 0.92)}</g>`; });
      s.bl.forEach((b, k) => {
        const i = s.row.length + k, [cx, Y] = G.at(i), on = ctx.shown('b' + k), show = on ? b.w : b.g, ok = b.g != null && b.g === b.w;
        g += `<g data-bl="${k}"><rect class="pm-box${on ? ' on' : ok ? ' ok' : b.g != null ? ' no' : ''}${sel.bl === k ? ' hi' : ''}" x="${cx - G.sz * 0.44}" y="${Y - G.sz * 0.44}" width="${G.sz * 0.88}" height="${G.sz * 0.88}" rx="12"/>` +
          (show != null ? shape(s, show, null, cx, Y, G.sz * 0.8) : `<text class="pm-q" x="${cx}" y="${Y + 2}" font-size="${G.sz * 0.5}" text-anchor="middle" dominant-baseline="middle">?</text>`) + '</g>';
      });
      const N = this.trayN(s), ps = G.PS, px0 = G.px0;
      g += `<rect class="sc-tray" x="${px0 - 18}" y="${TY - ps / 2 - 14}" width="${N * (ps + 18) + 18}" height="${ps + 28}" rx="16"/>`;
      for (let k = 0; k < N; k++) { const x = px0 + k * (ps + 18) + ps / 2; g += `<g data-tray="${k}"><rect class="pm-ti${sel.tray === k ? ' hi' : ''}" x="${x - ps / 2}" y="${TY - ps / 2}" width="${ps}" height="${ps}" rx="14"/>${shape(s, k, null, x, TY, ps * 0.85)}</g>`; }
      v.box.innerHTML = `<svg viewBox="0 0 ${W} ${H}" xmlns="${NS}" role="img" aria-label="Pattern">${g}</svg>`;
      size(ctx, W, H);
    },
    trayX(s, k) { const G = this.geo(s); return G.px0 + k * (G.PS + 18) + G.PS / 2; },
    fill(ctx, k, v) { const b = ctx.s.bl[k]; b.g = v; ctx.toast(v === b.w ? 'Yes! It fits the pattern' : 'Look again: say the pattern out loud'); },
    nextBlank: s => s.bl.findIndex(b => b.g == null),
    parts: '[data-it], [data-bl], [data-tray]',
    partLabel: (ctx, el) => el.dataset.it != null ? 'A ' + NAME(ctx.s, ctx.s.row[+el.dataset.it]) : el.dataset.bl != null ? 'Box ' + (+el.dataset.bl + 1) : 'A ' + NAME(ctx.s, +el.dataset.tray) + ' in the tray',
    part(ctx, el) { const g = el.closest && el.closest('.wyt [data-it]'); return g ? 'p' + g.dataset.it : null; },
    getCol: (ctx, id) => ctx.s.col[id] || null,
    setCol(ctx, id, c) { if (!/^p\d+$/.test(id)) return; if (c) ctx.s.col[id] = c; else delete ctx.s.col[id]; },
    // a tap acts at once (no pop-up): a tray thing goes in the next empty box; a filled box empties; an empty ? box shows
    // what goes there (tap it again: it hides); a thing in the row changes to the next thing
    tap(ctx, el) {
      TK.closePops(); const s = ctx.s;
      const c = q => el.closest && el.closest(q), bl = c('[data-bl]'), it = c('[data-it]'), tr = c('[data-tray]');
      if (bl) { const k = +bl.dataset.bl, b = s.bl[k], on = ctx.shown('b' + k);
        return ctx.act(() => { ctx.sel = { bl: k }; if (on) { s.rev['b' + k] = false; s.all = false; b.g = null; } else if (b.g != null) b.g = null; else s.rev['b' + k] = true; }); }
      if (it) { const i = +it.dataset.it; return ctx.act(() => { ctx.sel = { it: i }; s.row[i] = (s.row[i] + 1) % this.trayN(s); if (s.mis === i && unitOf(s)) ctx.toast('Fixed: the pattern repeats now'); }); }
      if (tr) { const v = +tr.dataset.tray, k = this.nextBlank(s); if (k < 0) { ctx.toast(s.bl.length ? 'Every box is filled' : 'Add a ? box first'); return; } return ctx.act(() => { ctx.sel = { bl: k }; this.fill(ctx, k, v); }); }
    },
    blankAt(ctx, p) { const s = ctx.s, G = this.geo(s); let b = -1, d0 = G.sz * 0.7; s.bl.forEach((_, k) => { const q = G.at(s.row.length + k), d = Math.max(Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1])); if (d < d0) { d0 = d; b = k; } }); return b; },
    mount(ctx) {
      W1.gestures(ctx, {
        grab: el => { const t = el.closest && el.closest('[data-tray]'); return t ? { v: +t.dataset.tray } : null; },
        over: (ref, p) => this.blankAt(ctx, p) >= 0 ? { text: 'Put it here', go: true } : null,
        drop: (ref, p) => { const k = this.blankAt(ctx, p); if (k < 0) return ctx.draw(); ctx.act(() => this.fill(ctx, k, ref.v)); },
        noRing: () => true,
      });
    },
    blC(ctx, k) { const s = ctx.s, G = this.geo(s), q = G.at(s.row.length + k); return P2S(ctx, q[0], q[1]); },
    trayC(ctx, k) { return P2S(ctx, this.trayX(ctx.s, k), this.geo(ctx.s).TY); },
    help: [
      { demo: 'drag', say: 'Drag a thing from the tray into a ? box.', show: ctx => ({ pts: [def.trayC(ctx, ctx.s.bl.length ? ctx.s.bl[0].w : 0), ctx.s.bl.length ? def.blC(ctx, 0) : def.trayC(ctx, 1)] }) },
      { demo: 'tap', say: 'Or tap a thing in the tray: it goes in the next box. Tap a ? box to show it.', show: ctx => ({ tap: true, pts: [ctx.s.bl.length ? def.blC(ctx, 0) : def.trayC(ctx, 0)] }) },
      { demo: 'tap', say: 'Tap a thing in the pattern to change it.', show: ctx => { const q = def.geo(ctx.s).at(0); return { tap: true, pts: [P2S(ctx, q[0], q[1])] }; } },
      { demo: 'field', say: 'Tap the ? under the pattern to see the pattern unit.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="u"]')] }) },
    ],
    tips: ['Say the pattern together before filling a box: "red, blue, red, blue, ..."',
      'Find the mistake: set a mistake (from the problem) and ask which one does not fit; tap it to fix it.',
      'The pattern unit is the part that repeats (AB, AAB): show it under the pattern once students have said it.',
      'The gear has the pattern (AB, AAB, ...), the things and Empty the boxes.'],
    coach: [{ at: ctx => { const p = def.trayC(ctx, 0); return p && { left: p[0] - 46, top: p[1] - 46, right: p[0] + 46, bottom: p[1] + 46, width: 92, height: 92 }; }, say: 'Drag a thing into the ? box.', side: 'right' }, HELPBTN],
    unitOf,
  };
  if (window.AwsajWork) window.AwsajWork.tool(def);   // the set-up field `work` (tk/cube.js)
/*TRY*/
  /* ---------------- Try it, one step at a time (AwsajDataTap, tk/tally.js), the same for the action pattern (tk/m_actionpattern.js): tap the part
     that repeats, tap where it starts again, tap what comes next, put the copy in by tapping, tap the one that does not fit */
  if (window.AwsajDataTap) window.AwsajPattern.tryIt = c => {
    const AT = window.AwsajDataTap, { D, P, say, i, n, k: kind } = c, R = D.row || [], L = D.L || 2, m = R.length, N = [...Array(m).keys()], cand = L0 => L0.map(j => ({ id: j, q: `[data-pi="${j}"]` })), last = i === n - 1, uniq = [...new Set(R.concat((D.q || []).filter(Boolean)))], S = AT.sents(c.html.replace(/<span class="dm-whyl[\s\S]*$/, '')), done = c.m > 0;
    const G = () => c.ctx._cells, run = (a, b, r) => { const p = [G().XY(a, r), G().XY(b, r)], z = G().z; return p[0][1] === p[1][1] ? [p[0][0] - z / 2, p[0][1] - z / 2, p[1][0] - p[0][0] + z, z] : [p[0][0] - z / 2, p[0][1] - z / 2, z, z]; };
    if (/^(Find the part that repeats|Draw a loop around each part)/.test(say) && L < 6 && m >= 2 * L) { const ask = 'Which part repeats? Tap each thing in it, 1 time.'; return { ask, cand: cand(N), ans: N.slice(0, L), ok: pk => { const a = pk.map(Number).sort((x, y) => x - y); if (a.length !== L) return false; if (a.some((x, j) => j && x !== a[j - 1] + 1)) return false; return a[0] % L === 0; }, hint: pk => { const a = pk.map(Number).sort((x, y) => x - y); return a.some((x, j) => j && x !== a[j - 1] + 1) ? 'Tap things next to each other.' : a[0] % L ? 'Start with the first one.' : a.length < L ? 'The part is longer. Tap more.' : 'You have more than 1 part. Tap a thing again to take it off.'; }, dm: Object.assign({}, P, { lit: [] }) }; }
    if (/^It starts with .*starts again\.$/.test(say) && (D.lit || []).length > 1) return { ask: `${S[0]} Where does it all start again? Tap it.`, cand: cand(N.slice(1)), ans: N.filter(j => j && j % L === 0), any: true, hint: 'Say the pattern. Listen for the first part to come again.' };
    if (/^The last repeat is full\./.test(say)) return { ask: 'Look at the last part. Is it full? [[Yes|No:Yes]]' };
    if (/^Say the pattern/.test(say) || /^The part that repeats is/.test(say) && !last || /^The repeat starts again/.test(say)) return false;
    if (kind === 'next' && last && D.q && D.q.length) {
      if (D.q.length === 1 && c.m < 2) { const a = N.slice(0, L), g = a.filter(j => R[j] === D.q[0]); if (g.length && g.length < L) return { ask: 'What comes next? Tap it in the first part.', cand: cand(a), ans: g, any: true, hint: 'Say the pattern to the end. What do you say next?', dm: Object.assign({}, P, { lit: [] }) }; }
      const us = z => z.map(v => v && US(v)), w = us(D.q).join(', '), U = us(R.slice(0, L)), alt = [1, 2, 0].map(s => D.q.map((_, j) => U[(m + s + j) % L]).join(', ')).concat(us(D.q).reverse().join(', ')), O = [...new Set([w].concat(alt))].slice(0, 3); if (O.length > 1) return { ask: `${D.q.length > 1 ? `The next ${D.q.length} are` : 'Next is'} [[${AT.rnd(O).map(AT.esc).join('|')}:${AT.esc(w)}]].`, dm: null };
    }
    if (D.bad != null && last) return { ask: 'Which one does not fit? Tap it.', cand: cand(N), ans: [D.bad], hint: 'Say the part that repeats. Point to each one.', dm: Object.assign({}, P, { lit: [] }) };
    if (/^Check the next ones/.test(say)) { const x = /need (?:an? )?(.*?)\.$/.exec(say), O = uniq.filter(Boolean).map(US); if (x && O.includes(x[1]) && O.length > 1) return { ask: `${say.slice(0, say.length - x[1].length - 1)}[[${AT.rnd(O).map(AT.esc).join('|')}:${AT.esc(x[1])}]].`, hint: 'Look at the first part.' }; return false; }
    if (/^Copy 1 repeat/.test(say) && L < 8) return { ask: 'Copy the part, 1 time. Tap to put in 1 thing at a time.', add: { to: L, max: L + 2, set: (E, q) => { E.copy = N.slice(0, q).map(j => R[j]); }, at: () => run(0, Math.min(m, L + 1) - 1, 1) }, dm: P, hint: 'Put in each thing of the part, 1 time.' };
    if (/^Do it again/.test(say) && L < 8 && (P.row || []).length === L) return { ask: 'Do the part again. Tap to put in 1 thing at a time.', add: { to: L, max: L + 1, set: (E, q) => { E.row = P.row.concat(N.slice(0, q).map(j => P.row[j % L])); E.loops = q >= L ? [[0, L], [L, 2 * L]] : [[0, L]]; }, at: () => run(L, 2 * L - 1, 0) }, dm: Object.assign({}, P, { max: Math.max(P.max || 0, 2 * L + 1) }), hint: 'We need the part 2 times.' };
    if (last && (/^(Copy it again|The part that repeats is|The pattern is|Yes, it is)/.test(say) && done)) return false;
    if (/^Keep going/.test(say)) return null;
    const q = AT.words(c.html, (w, a) => { if (!a) return null; const t = w.replace(/^(the|an?) /i, ''), p = w.slice(0, w.length - t.length), O = uniq.filter(Boolean); return O.includes(t) && O.length > 1 ? AT.rnd(O).slice(0, 4).map(z => p + z) : null; }); return q ? { ask: q } : null;
  };
  if (window.AwsajDataTap) window.AwsajDataTap.tool(def, c => window.AwsajPattern.tryIt(c));
/*END TRY*/
  TK.define(def);
})();

/* The pattern maker's `work` kinds (AwsajWork, tk/cube.js):
     cloth  { design: 'stripes' | 'check', fill: stripes to color, own }   the 2 colors that take turns on a cloth, named or finished
     seq    { row: [things], unit: n, blanks, ask: 'next' | 'gap' | 'mistake' | 'missing' | 'is' | 'rule' | 'own' | 'turns', opts, i }   a row of things
            as the slide draws it: the part that repeats is marked, then what does not fit or what comes next; a thing may be 'arrow@90' (turned) */
(function () {
  'use strict';
  const K = window.AwsajWork; if (!K) return;
  const { add, HEX, INK, BLUE, GREEN, RED, GREY, y, o, g, a, end, range, W, E, ands, cap, txt, T, box, line, ring, fit } = K;
  const pic0 = K.pic; K.pic = (nm, z) => { const m = String(nm).match(/^(tri|arrow)@(\d+)$/); if (!m) return pic0(nm, z); return `<g transform="rotate(${m[2]}) scale(${z / 100})">${m[1] === 'tri' ? `<path d="M-36 -36V36H36Z" fill="${HEX.g}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>` : `<path d="M0 -42L32 -6H14V42H-14V-6H-32Z" fill="${HEX.r}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>`}</g>`; };
  add('cloth', w => { const s = w.design === 'stripes', nm = s ? 'striped' : 'check', c = s ? ['red', 'white'] : ['yellow', 'white'], f = +w.fill || 0, st = [];
    if (f) { st.push({ say: `Look at the stripes we have: ${y('red, white, red, white')}.`, d: { n: 2 } }, { say: `Red comes again after each white. Color the next stripe ${o('red')}.`, d: { n: 3 } }); if (f > 2) st.push({ say: `Leave 1 white. Then ${o('red')} again.`, d: { n: 1 + f } }); st.push({ say: `Keep going to the end: ${a('red, white')} all the way.` + end('Red and white take turns.', 'The pattern is <b>red, white</b>.'), d: { n: 2 + f, ok: 1 } }); }
    else st.push({ say: `Start on the left. The first ${s ? 'stripe' : 'square'} is ${y(c[0])}. The next is ${o(c[1])}.`, d: { m: 2 } }, { say: `Look at the next ones: ${y(c[0])}, ${o(c[1])}, ${y(c[0])}, ${o(c[1])}. The colors take turns.`, d: { m: 6 } }, { say: `${s ? 'Long lines' : 'Little squares'} that come again and again: a ${a(nm)} pattern.` + end(`${cap(c[0])}, ${c[1]} comes again and again.`, `This is a <b>${nm}</b> pattern.`), d: { m: 6, ok: 1 } });
    return { ans: f || w.own ? null : nm, eq: d => f ? `${W('The stripes:')}${E.a('red, white, red, white', d)}` : `${W('This is a')}${E.a(nm, d)}${W('pattern')}`, steps: st, pic(d, X, H) { const out = [], N = f ? (2 + f) * 2 - 1 : 10, ww = 900, sw = ww / N, h = H * .62, y0 = H * .4; out.push(box('bg', 500, y0, ww, h, { f: '#fff', w: 7, rx: 8 }));
      if (s) range(N, i => { if (i % 2) return; const on = !f || i / 2 < d.n; out.push({ id: `s${i}${on ? 'c' : ''}`, x: 50 + (i + .5) * sw, y: y0, in: on && f && i / 2 >= 2 ? 'drop' : 'fade', g: `<rect x="${-sw / 2 + 2}" y="${-h / 2 + 4}" width="${sw - 4}" height="${h - 8}" fill="${on ? HEX.r : '#eef1f4'}"${on ? '' : ' stroke="#8a97a5" stroke-width="3" stroke-dasharray="10 8"'}/>` }); });
      else { const rr = Math.max(3, Math.round(h / sw)), rh = h / rr; range(N, i => range(rr, j => { if ((i + j) % 2 === 0) out.push({ id: `q${i}_${j}`, x: 50 + (i + .5) * sw, y: y0 - h / 2 + (j + .5) * rh, in: 'fade', g: `<rect x="${-sw / 2}" y="${-rh / 2}" width="${sw}" height="${rh}" fill="${HEX.y}"/>` }); })); }
      const ly = y0 + h / 2 + 44, m = f ? (d.ok ? N : (d.n - 1) * 2 + 1) : d.m; range(m, i => { const col = i % 2 ? '#fff' : HEX[c[0][0]]; out.push({ id: 'l' + i, x: 50 + (i + .5) * sw, y: ly, g: `<circle r="${Math.min(24, sw * .34)}" fill="${col}" stroke="${INK}" stroke-width="4"/>`, in: 'pop' }); }); if (d.ok) range(Math.floor(Math.min(m, N) / 2), i => out.push(line('u' + i, 50 + (2 * i + .2) * sw, ly + 40, 50 + (2 * i + 1.8) * sw, ly + 40, BLUE, 8))); return out; } }; });
  add('seq', w => { const R = w.row, n = R.length, A = w.ask, u = w.unit || 2, U = R.slice(0, u), bl = w.blanks || 0, st = [], uw = ands(U.map(t => y(t))), all = n + (A === 'missing' ? 0 : bl), F = R.concat(range(bl, i => R[(n + i) % u])); let eq, ans = null, fin = [];
    const J = L => L.map(t => t.replace(/^(\w+) cube$/, '$1')).join(', ');
    if (A === 'gap' || A === 'next') { const nx = F.slice(n); st.push({ say: `Say the pattern: ${y(J(R.slice(0, u)))}, ${y(J(R.slice(u, 2 * u)))}.`, d: { m: 0 } }, { say: `The part that repeats is ${o(J(U))}. Mark each one.`, d: { m: Math.floor(n / u) } }, { say: `Then ${bl > 4 ? `${a(J(U))} comes again and again, to the end` : `${a(J(nx))} comes again`}.${w.opts ? ` Circle ${a(w.opts)}.` : ''}` + end('The same part comes again.', `Next: <b>${J(bl > 4 ? U : nx)}</b>.`), d: { m: Math.floor(n / u), f: bl, ok: 1 } }); eq = d => `${W('Next:')}${E.a(J(bl > 4 ? U : nx) + (bl > 4 ? ' ...' : ''), d)}`; ans = w.opts || null; }
    else if (A === 'rule') { st.push({ say: `The rule is ${y(J(U))}. We see it only 1 time.`, d: { m: 1 } }, { say: `Is it a pattern? ${o('Not yet')}. A pattern repeats. Do the rule again.`, d: { m: 1 } }, { say: `Put ${a(J(U))} again. Now it repeats.` + end('A pattern does the same part again.', `Again: <b>${J(U)}</b>.`), d: { m: 2, f: bl, ok: 1 } }); eq = d => `${W('Do it again:')}${E.a(J(U), d)}`; }
    else if (A === 'is') { const k = R.findIndex((t, i) => t !== R[i % u]); st.push({ say: `It starts ${y(J(U))}. Does that part come again and again?`, d: { m: 1 } }, { say: `Check each one. After ${R[k - 1]} there must be ${o(R[k % u])}. Here is ${o(R[k])}.`, d: { m: Math.floor(k / u), x: k } }, { say: `${cap(R[k - 1])}, ${R[k]} breaks it. Is it a repeating pattern? ${a('No')}.` + end('A repeating pattern never changes its part.', 'This is <b>not</b> a repeating pattern.'), d: { m: Math.floor(k / u), x: k, ok: 1 } }); eq = d => `${W('Repeating pattern?')}${E.a('No', d)}`; ans = 'No'; }
    else if (A === 'mistake') { const k = w.i - 1, rt = U[k % u]; st.push({ say: `The part that repeats is ${y(J(U))}. Say it for each one.`, d: { m: 1 } }, { say: `Check: ${range(k, i => J([R[i]])).join(', ')}. Next must be ${o(J([rt]))}.`, d: { m: Math.floor(k / u), x: k } }, { say: `But it is ${J([R[k]])}. This is ${a('the mistake')}. Change it to ${a(J([rt]))}.` + end('One wrong cube breaks the pattern.', `It must be <b>${J([rt])}</b>.`), d: { m: Math.floor(n / u), x: k, fix: 1, ok: 1 } }); eq = d => `${W('The mistake: it must be')}${E.a(J([rt]), d)}`; }
    else if (A === 'missing') { const k = w.i, t = R[k % u] === U[k % u] ? U[k % u] : U[k % u]; st.push({ say: `The part that repeats is ${y(J(U))}. Mark each one.`, d: { m: 2 } }, { say: `Look here: ${o(J([R[k - 1], R[k]]))}. 2 the same, side by side. That is the mistake.`, d: { m: 2, tw: k } }, { say: `A ${a(J([t]))} is missing between them. Put it in.` + end(`After ${J([R[k - 1]])} comes ${J([t])}.`, `The <b>${J([t])}</b> is missing.`), d: { m: 3, ins: k, ok: 1 } }); eq = d => `${W('Missing:')}${E.a(J([t]), d)}`; fin = [k, t]; }
    else if (A === 'turns') { const dirs = w.row.concat(w.next).filter(t => /^arrow/.test(t)).map(t => ['up', 'right', 'down', 'left'][(+(t.split('@')[1] || 0) / 90) % 4]), dn = dirs[dirs.length - 1], dl = dirs.slice(0, -1).join(', '); const af = /^arrow/.test(w.next[0]), tri = `Look only at the triangles. Each one makes a ${o('quarter turn')}. Turn it again.`, arr = `Look only at the arrows: ${g(dl)}. Turn it again: ${g(dn)}.`, two = (t, r, j) => af ? r + j + t : t + j + r;      // the one that comes first, first
      st.push({ say: `There are 2 things: ${two(y('a triangle'), y('an arrow'), ' and ')}. They take turns.`, d: {} }, { say: af ? arr : tri, d: { f: 1, t: 0 } }, { say: af ? tri : arr, d: { f: 2, t: 1 } }, { say: `Next: ${two(a('the triangle turned again'), a('an arrow pointing ' + dn), ', then ')}.` + end('Each shape makes the same turn each time.', two('Triangle turns.', `Arrow points <b>${dn}</b>.`, ' ')), d: { f: 2, ok: 1 } }); eq = d => `${W('Next:')}${E.a(two('turned triangle', 'arrow ' + dn, ', '), d)}`; }
    else { st.push({ say: `Choose 2 things: ${y(U[0])} and ${o(U[1])}. This is one way.`, d: { h: u, m: 0 } }, { say: `Draw them again: ${y(U[0])}, ${o(U[1])}.`, d: { h: 2 * u, m: 1 } }, { say: `And again: ${a(J(U))}. The part repeats.` + end('The same part comes again and again.', `My pattern is <b>${J(U)}</b>.`), d: { h: n, m: Math.floor(n / u), ok: 1 } }); eq = d => `${W('My pattern:')}${E.a(J(U), d)}`; }
    if (w.lead) st[0].say = w.lead + ' ' + st[0].say;
    return { ans, eq, steps: st, pic(d, X, H) { const out = [], N = d.ins ? n + 1 : all, q = Math.min(170, 950 / (A === 'missing' ? n + 1 : N)), yy = H * .42, x = i => 500 + (i - (N - 1) / 2) * q; const FF = A === 'turns' ? w.row.concat(w.next) : F, ix = d.ins ? i => x(i < d.ins ? i : i + 1) : x;
      range(d.h != null ? d.h : n, i => { const bad = d.x === i; if (!(d.fix && bad)) out.push({ id: 't' + i, x: ix(i), y: yy, g: K.pic(FF[i], q * .84), in: 'pop' }); else out.push({ id: 'fx', x: ix(i), y: yy, g: K.pic(U[i % u], q * .84), in: 'drop' }); }); if (d.ins) out.push({ id: 'in', x: x(d.ins), y: yy, g: K.pic(fin[1], q * .84), in: 'drop' }, ring('ir', x(d.ins), yy, q * .98, q * 1.06));
      if (d.h != null) range(n - d.h, i => out.push(box('h' + (d.h + i), x(d.h + i), yy, q * .84, q * .84, { c: GREY, d: 1, w: 3 })));
      range(bl, i => { if (i < (d.f || 0)) out.push({ id: 'f' + i, x: x(n + i), y: yy, g: K.pic(FF[n + i], q * .84), in: 'drop' }); else out.push(box('q' + i, x(n + i), yy, q * .84, q * .84, { c: GREY, d: 1, w: 4 }), T('qq' + i, x(n + i), yy, '?', 56, GREY, { in: 'fade' })); }); if (d.ok && bl && !w.next) out.push(ring('r', (x(n) + x(all - 1)) / 2, yy, bl * q + 8, q * 1.06));
      range(d.m || 0, k => { if ((k + 1) * u <= N) out.push(line('u' + k + (d.ok || ''), x(k * u) - q * .4, yy + q * .62, x(k * u + u - 1) + q * .4, yy + q * .62, k % 2 ? GREEN : BLUE, 9)); }); if (A === 'mistake' && d.x != null || A === 'is' && d.x) out.push(ring('x', x(d.x), yy, q * .98, q * 1.04, d.fix ? BLUE : RED)); if (A === 'is' && d.ok) out.push(T('br', x(d.x), yy - q * .5 - 44, 'breaks it', 46, RED)); if (d.tw) out.push(ring('x', (x(d.tw - 1) + x(d.tw)) / 2, yy, q * 2, q * 1.06, RED));
      if (d.t != null) range(3, i => { const k = i * 2 + d.t; if (k <= n + d.t) out.push(ring('o' + k, x(k), yy, q * .96, q * .96, d.t ? GREEN : '#e0701a')); if (i) out.push({ id: 'ar' + k, x: x(k) - q, y: yy - q * .78, g: `<path d="M${-q * .7} 22Q0 -30 ${q * .7} 22M${q * .7 - 24} 14L${q * .7} 22L${q * .7 + 6} -6" fill="none" stroke="${d.t ? GREEN : '#e0701a'}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`, in: 'draw' }); }); return out; } }; });
})();
