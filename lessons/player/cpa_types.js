/* cpa_types: Make it and See it per problem type (L6). One template per type from
   /mnt/project-files/large/L6/types/CATALOG.md; each reads the problem's own numbers and gives its Make it and See it
   steps, each with its own picture. A problem no template reads keeps the lines from its Concrete/visual card.
   Look: Tim's approved /mnt/project-files/large/L6/q/steps-make-see-write.png (given numbers in colored boxes: the first
   red, the second blue; moves in gold; the answer is never shaded).
   Types built: make-10-to-add (add or subtract across a 10). */
(function () {
  'use strict';
  if (window.AwsajCPATypes) return;
  const RED = '#d62828', BLUE = '#1565C0', GOLD = '#C98A00', INK = '#222', MUTE = '#9AA4B2', SEE = '#6A1B9A';
  const T = [];   // the templates, tried in order: {id, match(text, ctx) -> {make:[{text,pic}], see:[...]} | null}

  /* ---------------------------------------------------------------- drawing helpers (SVG strings) */
  const svg = (w, h, body) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" class="cpa-svg" role="img">${body}</svg>`;
  const txt = (x, y, s, o) => { o = o || {}; return `<text x="${x}" y="${y}" font-family="Lexend,Andika,sans-serif" font-size="${o.size || 26}" font-weight="${o.w || 700}" fill="${o.fill || INK}" text-anchor="${o.anchor || 'middle'}" dominant-baseline="middle">${s}</text>`; };
  const box = (x, y, s, col, size) => { const w = Math.max(44, String(s).length * 20 + 20); size = size || 30;
    return `<rect x="${x - w / 2}" y="${y - 24}" width="${w}" height="48" rx="6" fill="${col === RED ? '#FDECEC' : col === BLUE ? '#E8F0FB' : '#fff'}" stroke="${col}" stroke-width="3"/>` + txt(x, y + 1, s, { fill: col, size }); };
  const C = 52;   // a ten frame cell
  // a ten frame at (x, y): cells filled by fill(i) -> {c: color, ring: bool, ghost: bool} or null
  function frame(x, y, fill) {
    let s = '';
    for (let i = 0; i < 10; i++) { const cx = x + (i % 5) * C, cy = y + Math.floor(i / 5) * C, f = fill(i);
      s += `<rect x="${cx}" y="${cy}" width="${C}" height="${C}" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`;
      if (!f) continue;
      if (f.ghost) s += `<circle cx="${cx + C / 2}" cy="${cy + C / 2}" r="${C * .36}" fill="#EEF4FF" stroke="${BLUE}" stroke-width="2" stroke-dasharray="4 3"/>`;
      else if (f.gone) s += `<circle cx="${cx + C / 2}" cy="${cy + C / 2}" r="${C * .36}" fill="#fff" stroke="${MUTE}" stroke-width="2" stroke-dasharray="4 3"/><path d="M${cx + 12} ${cy + 12}L${cx + C - 12} ${cy + C - 12}M${cx + C - 12} ${cy + 12}L${cx + 12} ${cy + C - 12}" stroke="${f.old ? MUTE : GOLD}" stroke-width="4" stroke-linecap="round"/>`;
      else s += `<circle cx="${cx + C / 2}" cy="${cy + C / 2}" r="${C * .36}" fill="${f.c}" stroke="${f.ring ? GOLD : INK}" stroke-width="${f.ring ? 4 : 1.6}"/>`;
    }
    return s;
  }
  const cellC = (x, y, i) => [x + (i % 5) * C + C / 2, y + Math.floor(i / 5) * C + C / 2];
  const arrow = (x1, y1, x2, y2) => `<path d="M${x1} ${y1}L${x2} ${y2}" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>`;
  const defs = `<defs><marker id="cpaAh" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="${GOLD}"/></marker></defs>`;
  // tens rods (for a start number past 10): n rods of 10 cubes, drawn left of the frames
  function rods(x, y, n) { let s = ''; for (let r = 0; r < n; r++) { const rx = x + r * 40; s += `<rect x="${rx}" y="${y}" width="32" height="${C * 2}" rx="3" fill="${RED}" stroke="${INK}" stroke-width="2"/>`;
    for (let k = 1; k < 10; k++) s += `<line x1="${rx}" x2="${rx + 32}" y1="${y + k * C * .2}" y2="${y + k * C * .2}" stroke="#fff" stroke-width="1.4"/>`; } return s; }
  // a number line from lo to hi with jumps [{from, to, label, now}], marks {n: color} and the given / answer numbers
  function line(lo, hi, jumps, marks, opts) {
    opts = opts || {};
    const W = 560, x0 = 30, step = (W - 60) / (hi - lo), X = n => x0 + (n - lo) * step, Y = 150;
    let s = defs + `<line x1="${x0 - 14}" x2="${W - 16}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    for (let n = lo; n <= hi; n++) { s += `<line x1="${X(n)}" x2="${X(n)}" y1="${Y - 9}" y2="${Y + 9}" stroke="${INK}" stroke-width="2"/>`;
      const m = marks[n];
      if (m === 'box') s += `<rect x="${X(n) - 22}" y="${Y + 16}" width="44" height="36" rx="5" fill="#fff" stroke="${INK}" stroke-width="2.6"/>` + txt(X(n), Y + 35, n, { size: 22 });
      else if (m) s += `<rect x="${X(n) - 20}" y="${Y + 16}" width="40" height="36" rx="5" fill="${m === RED ? '#FDECEC' : '#E8F0FB'}" stroke="${m}" stroke-width="2.6"/>` + txt(X(n), Y + 35, n, { size: 22, fill: m });
      else if (m === undefined && opts.ans === n) s += txt(X(n), Y + 35, n, { size: 26, w: 800, fill: BLUE });
      else s += txt(X(n), Y + 35, n, { size: 22, w: 500, fill: '#444' }); }
    jumps.forEach(j => { const a = X(j.from), b = X(j.to), h = 34 + Math.abs(b - a) * .25, col = j.now ? GOLD : MUTE, mx = (a + b) / 2;
      s += `<path d="M${a} ${Y - 6}Q${mx} ${Y - 6 - h * 2} ${b} ${Y - 6}" fill="none" stroke="${col}" stroke-width="${j.now ? 4 : 3}" ${j.now ? 'marker-end="url(#cpaAh)"' : ''}/>`;
      s += `<rect x="${mx - 30}" y="${Y - 6 - h - 30}" width="60" height="30" rx="7" fill="${j.now ? '#FFE08A' : '#EEF1F5'}" stroke="${col}" stroke-width="2"/>` + txt(mx, Y - 6 - h - 15, j.label, { size: 21, fill: j.now ? '#6E4300' : '#5F6B7A' }); });
    (opts.under || []).forEach(u => { s += txt(X(u.at), Y + 74, u.text, { size: 21, w: u.now ? 700 : 500, fill: u.now ? '#6E4300' : '#5F6B7A' }); });
    return svg(W, 240, s);
  }

  /* ---------------------------------------------------------------- make-10-to-add: add or subtract across a 10 */
  // the problem's sum: "Find 7 + 6", "Make 10 to add 8 + 5", "Find 14 − 6", "Find 13 − 7 on the number line"
  const SUM = /(?:^|\b(?:Find|add|Add|works out|finds)\s+)(\d{1,2})\s*([+−-])\s*(\d{1,2})(?!\d)(?!\s*=)/;
  T.push({ id: 'make-10-to-add', match(t) {
    const m = SUM.exec(t); if (!m) return null;
    const a = +m[1], op = m[2] === '+' ? '+' : '−', b = +m[3];
    if (op === '+') {
      const u = a % 10, T10 = a - u + 10, n = 10 - u, r = b - n; if (!u || r <= 0 || b > 10) return null;   // must cross a ten
      const big = a > 10, tens = Math.floor(a / 10), LX = 50, RX = big ? LX + 50 : 0, FX = big ? RX + tens * 40 + 30 : 120, H = 2 * C;
      const AX = big ? LX : FX - 50;   // the given number's box: before the rods (it names rods + frame), else before the frame
      // the blue to move: one under each empty cell when there is one (straight arrows), the rest after
      const empty = Array.from({ length: n }, (_, k) => u + k), pick = [];
      empty.forEach(e => { const c = e % 5; if (c < b && !pick.includes(c)) pick.push(c); else pick.push(-1); });
      for (let k = 0; k < n; k++) if (pick[k] < 0) { let j = b - 1; while (pick.includes(j)) j--; pick[k] = j; }
      const lab = (x, y, s, col) => box(x, y, s, col);
      const both = (moved) => {   // top frame: a's ones in red (+ the moved blue); lower frame: b's blue
        const top = frame(FX, 20, i => i < u ? { c: RED } : i < u + n && moved ? { c: BLUE } : null);
        const bot = frame(FX, 20 + H + 70, i => moved ? (i < r ? { c: BLUE } : null) : i < b ? { c: BLUE, ring: i >= r && i < b && false } : null);
        return { top, bot };
      };
      const pic1 = () => { const { top, bot } = both(false);
        return svg(FX + 5 * C + 150, 2 * H + 110, (big ? rods(RX, 20, tens) + txt(RX + tens * 20 - 4, H + 46, `${tens} ten${tens > 1 ? 's' : ''}`, { size: 24, w: 700 }) : '') + lab(AX, 20 + H / 2, a, RED) + top + lab(FX - 50, 20 + H + 70 + H / 2, b, BLUE) + bot); };
      const pic2 = () => { let s = defs + (big ? rods(RX, 20, tens) + txt(RX + tens * 20 - 4, H + 46, `${tens} ten${tens > 1 ? 's' : ''}`, { size: 24, w: 700 }) : '') + lab(AX, 20 + H / 2, a, RED);
        s += frame(FX, 20, i => i < u ? { c: RED } : i < u + n ? { ghost: true } : null);
        s += lab(FX - 50, 20 + H + 70 + H / 2, b, BLUE);
        s += frame(FX, 20 + H + 70, i => i < b ? { c: BLUE, ring: pick.includes(i) } : null);
        for (let k = 0; k < n; k++) { const [x1, y1] = cellC(FX, 20 + H + 70, pick[k]), [x2, y2] = cellC(FX, 20, u + k); s += arrow(x1, y1 - C * .42, x2, y2 + C * .45); }
        s += txt(FX + 5 * C + 16, 20 + H * .75, `${n} empty`, { anchor: 'start', fill: GOLD, size: 26 }) + txt(FX + 5 * C + 16, 20 + H + 70 + C * .5, `move ${n}`, { anchor: 'start', fill: GOLD, size: 26 });
        return svg(FX + 5 * C + 150, 2 * H + 110, s); };
      const lo = Math.max(0, a - 2), hi = T10 + r + 2;
      const see1 = () => line(lo, hi, [{ from: a, to: T10, label: '+' + n, now: true }], { [a]: RED, [T10]: 'box' }, { under: [{ at: (a + T10) / 2, text: `make ${T10}`, now: true }] });
      const see2 = () => line(lo, hi, [{ from: a, to: T10, label: '+' + n }, { from: T10, to: T10 + r, label: '+' + r, now: true }], { [a]: RED, [T10]: 'box' }, { ans: T10 + r, under: [{ at: (a + T10) / 2, text: `make ${T10}` }, { at: T10 + r / 2, text: `${r} more`, now: true }] });
      const what = big ? `Make ${a}: ${tens} ten${tens > 1 ? 's' : ''} and ${u}. Put ${b} blue.` : `Put ${a} red in one frame. Put ${b} blue in the other.`;
      return { type: 'make-10-to-add',
        make: [{ text: what, pic: pic1 }, { text: `Move ${n} blue into the ${n} empty cells.`, pic: pic2 }],
        see: [{ text: `Jump ${n} from ${a} to ${T10}.`, pic: see1 }, { text: `Jump ${r} more: ${T10} to ${T10 + r}.`, pic: see2 }] };
    }
    // subtract across a 10: take the ones to get to the ten, then the rest from the full ten
    const u = a % 10, T10 = a - u, r = b - u; if (a < 11 || !u || r <= 0 || b > 10) return null;
    const tens = Math.floor(a / 10), H = 2 * C, FX = 130 + (tens > 1 ? (tens - 1) * 26 : 0);
    const lab = (x, y, s, col) => box(x, y, s, col);
    const draw = (stage) => {   // stage 0: a counters; 1: the u ones taken; 2: r more taken from the full ten
      let s = defs + (tens > 1 ? rods(20, 20 + H + 40, tens - 1) : '') + lab(FX - 60, 20 + H + 20, a, RED);
      s += frame(FX, 20, i => stage >= 2 && i >= 10 - r ? { gone: true } : { c: RED });
      s += frame(FX, 20 + H + 40, i => i < u ? (stage >= 1 ? { gone: true, old: stage >= 2 } : { c: RED }) : null);
      if (stage === 1) s += txt(FX + 5 * C + 16, 20 + H + 40 + C * .5, `take ${u}`, { anchor: 'start', fill: GOLD, size: 26 }) + txt(FX + 5 * C + 16, 20 + C, `${T10} left`, { anchor: 'start', fill: INK, size: 26 });
      if (stage === 2) s += txt(FX + 5 * C + 16, 20 + C * .5, `${T10 - r} left`, { anchor: 'start', fill: INK, size: 26 }) + txt(FX + 5 * C + 16, 20 + C * 1.5, `take ${r} more`, { anchor: 'start', fill: GOLD, size: 26 })
        + txt(FX + 5 * C + 16, 20 + H + 40 + C * .5, `take ${u}`, { anchor: 'start', fill: MUTE, size: 26 }) + txt(FX + 5 * C + 16, 20 + H + 40 + C * 1.5, `${u} + ${r} =`, { anchor: 'start', fill: INK, size: 26 }) + box(FX + 5 * C + 130, 20 + H + 40 + C * 1.5, b, BLUE, 26);
      return svg(FX + 5 * C + 190, 2 * H + 80, s); };
    const lo = T10 - r - 2, hi = a + 2;
    const see1 = () => line(lo, hi, [{ from: a, to: T10, label: '−' + u, now: true }], { [a]: RED, [T10]: 'box' }, { under: [{ at: (a + T10) / 2, text: `back to ${T10}`, now: true }] });
    const see2 = () => line(lo, hi, [{ from: a, to: T10, label: '−' + u }, { from: T10, to: T10 - r, label: '−' + r, now: true }], { [a]: RED, [T10]: 'box' }, { ans: T10 - r, under: [{ at: (a + T10) / 2, text: `back to ${T10}` }, { at: T10 - r / 2, text: `back ${r} more`, now: true }] });
    return { type: 'make-10-to-add',
      make: [{ text: `Make ${a}: a full ten and ${u} more.`, pic: () => draw(0) },
        { text: `Take away the ${u}. ${T10} are left.`, pic: () => draw(1) },
        { text: `${b} is ${u} and ${r}. Take ${r} more.`, pic: () => draw(2) }],
      see: [{ text: `Jump back ${u} from ${a} to ${T10}.`, pic: see1 }, { text: `Jump back ${r} more: ${T10} to ${T10 - r}.`, pic: see2 }] };
  } });


  /* ---------------------------------------------------------------- number-bonds: part-whole, find a part or the whole (K to G2, to 20)
     Make it: counters on ten frames, the known part turned red (find a part), or the two parts pushed together (find
     the whole). See it: the part-whole (cherry) model with the unknown as a gold ?. K: See it is point to the picture. */
  const YEL = '#F2B705';
  function bondFrames(n, col) {   // n counters on ten frames (one or two), col(i) -> color
    const fr = n > 10 ? 2 : 1; let s = '';
    for (let f = 0; f < fr; f++) s += frame(20 + f * (5 * C + 24), 20, i => { const k = f * 10 + i; return k < n ? { c: col(k) } : null; });
    return svg(40 + fr * 5 * C + (fr - 1) * 24, 2 * C + 40, s);
  }
  function pwPic(w, a, b, ask, red) {  // whole w, parts a (left) and b (right); ask: 'a' | 'b' | 'w' shows a gold ?; red: the known red part ('a' | 'b')
    red = red || 'a'; const R = 54, cx = 250, P = [[cx, 76, w, 'w', '#E8F0FB', 'whole'], [120, 260, a, 'a', red === 'a' ? '#FDECEC' : '#FFE07A', 'part'], [380, 260, b, 'b', red === 'b' ? '#FDECEC' : '#FFE07A', 'part']];
    let s = `<line x1="${cx}" y1="${76 + R}" x2="120" y2="${260 - R}" stroke="${INK}" stroke-width="3"/><line x1="${cx}" y1="${76 + R}" x2="380" y2="${260 - R}" stroke="${INK}" stroke-width="3"/>`;
    for (const [x, y, v, k, bg, lab] of P) { const q = k === ask;
      s += `<circle cx="${x}" cy="${y}" r="${R}" fill="${q ? '#FFF8E1' : bg}" stroke="${q ? GOLD : INK}" stroke-width="${q ? 4 : 3}"/>` + txt(x, y + 2, q ? '?' : v, { size: 44, w: 800, fill: q ? GOLD : k === red ? RED : k === 'w' ? INK : '#6E4300' })
        + (k === 'w' ? txt(x + R + 14, y, lab, { size: 20, w: 600, fill: '#5F6B7A', anchor: 'start' }) : txt(x, y + R + 22, lab, { size: 20, w: 600, fill: '#5F6B7A' })); }
    return svg(520, 350, s);
  }
  T.push({ id: 'number-bonds', match(t) {
    const G = String((window.LESSON || {}).grade || '').toUpperCase(); if (!/^(K|G1|G2)$/.test(G)) return null;
    if (/[×÷]|\d\s*of\b|\d\s*\/\s*\d|fact famil/i.test(t)) return null;   // fractions of, fact families: other types
    const many = (t.match(/=/g) || []).length > 1;   // several facts in one problem: no one model
    let w = null, a = null, b = null, m, left = false;   // left: the unknown part is written first (_ + 8 = 10)   // find a part: w and a known; find the whole: a and b known
    if ((m = /parts are (\d+) and (\d+)/i.exec(t)) || (m = /(\d+) is a part\.? (\d+) is a part/i.exec(t)) || (m = /(\d+) [a-z]+ and (\d+) [a-z]+\. How many in all/i.exec(t))) { a = +m[1]; b = +m[2]; }
    else if ((m = /whole is (\d+)\.? (?:One |The )?(?:one )?part is (\d+)/i.exec(t)) || (m = /whole is (\d+)\.? (\d+) is a part/i.exec(t))) { w = +m[1]; a = +m[2]; }
    else if ((m = /(\d+) and make (\d+)/i.exec(t))) { w = +m[2]; a = +m[1]; }
    else if (many) return null;
    else if ((m = /(?:^|[^\d+=] )(\d+) \+ = (\d+)(?! *[+−\d])/.exec(t)) || (m = /(?:^|[^\d] )\+ (\d+) = (\d+)/.exec(t))) { w = +m[2]; a = +m[1]; left = !/(\d+) \+ = /.test(m[0]); }
    else if ((m = /(\d+) = \+ (\d+)/.exec(t)) || (m = /(\d+) = (\d+) \+(?! *\d)/.exec(t))) { w = +m[1]; a = +m[2]; left = / = \+ /.test(m[0]); }
    else return null;
    const K = G === 'K';
    if (w != null) { if (!(w <= 20 && a < w && a >= 0)) return null; const r = w - a;
      return { type: 'number-bonds',
        make: [{ text: `Count out ${w} counters.`, pic: () => bondFrames(w, () => YEL) },
          { text: `Turn ${a} counter${a === 1 ? '' : 's'} red.`, pic: () => bondFrames(w, i => i < a ? RED : YEL) }],
        see: [{ text: K ? `Point to the whole, ${w}. Point to the part, ${a}.` : `Draw a part-whole model. Whole ${w}, part ${a}.`, pic: () => left ? pwPic(w, r, a, 'a', 'b') : pwPic(w, a, r, 'b') }] };
    }
    if (!(a + b <= 20)) return null;
    return { type: 'number-bonds',
      make: [{ text: `Put ${a} red and ${b} yellow counters.`, pic: () => bondFrames(a + b, i => i < a ? RED : YEL) },
        { text: 'Push them together. Count them all.', pic: () => bondFrames(a + b, i => i < a ? RED : YEL) }],
      see: [{ text: K ? `Point to the parts, ${a} and ${b}.` : `Draw a part-whole model. Parts ${a} and ${b}.`, pic: () => pwPic(a + b, a, b, 'w') }] };
  } });

  /* ---------------------------------------------------------------- times-table-array: multiply and divide facts
     Make it: counters in rows (a rows of b); division deals onto plates (shared equally into n) or rings groups of n
     (n in each, fit in, groups of n): L5 decision Q3. See it: the dot array counted row by row, or the grid split where
     the lesson teaches the split; a division bar or jumps of n on a number line. Warm-up and Check facts (quick):
     See it is a skip count on a number line, one numbered jump per group (L5 decision Q2). */
  const DOT = (cx, cy, r, col, ring) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col}" stroke="${ring ? GOLD : INK}" stroke-width="${ring ? 3 : 1.4}"/>`;
  function arrayPic(a, b, o) {   // a rows of b; o: {split: k rows, shown: rows drawn, counts: running totals, col}
    o = o || {}; const r = Math.max(8, Math.min(22, 300 / Math.max(a, b) / 2.3)), g = r * 2.5, x0 = 150, y0 = 56, W = x0 + b * g + 230, H = y0 + a * g + (o.split ? 30 : 0) + 30;
    let s = txt(x0 + (b - 1) * g / 2, 22, `${b} in each row`, { size: 22, fill: BLUE });
    const dot = (cx, cy, col) => o.sketch ? `<circle cx="${cx}" cy="${cy}" r="${r * .62}" fill="${col}"/>` : DOT(cx, cy, r, col);
    for (let i = 0; i < a; i++) { const y = y0 + i * g + (o.split && i >= o.split ? 30 : 0), shown = o.shown == null || i < o.shown;
      for (let j = 0; j < b; j++) s += shown ? dot(x0 + j * g, y, o.split && i >= o.split ? (o.sketch ? '#C98A00' : '#F2B705') : (o.sketch ? '#3A3F47' : RED)) : '';
      if (o.counts && shown) s += txt(x0 + b * g + 30, y, (i + 1) * b, { anchor: 'start', size: 24, w: i === a - 1 ? 800 : 600, fill: i === a - 1 ? BLUE : '#5F6B7A' }); }
    if (o.split && o.sketch) { const yl = y0 + o.split * g - g / 2 + 15; s += `<line x1="${x0 - r - 10}" x2="${x0 + (b - 1) * g + r + 10}" y1="${yl}" y2="${yl}" stroke="${INK}" stroke-width="4"/>`; }
    else if (o.split) { const yl = y0 + o.split * g - g / 2 + 15; s += `<rect x="${x0 - r - 8}" y="${yl - 6}" width="${(b - 1) * g + 2 * r + 16}" height="12" rx="2" fill="#E9D3A6" stroke="${INK}" stroke-width="1.5"/>`; }
    if (o.split) { s += txt(x0 - r - 20, y0 + (o.split - 1) * g / 2, `${o.split} rows`, { anchor: 'end', fill: o.sketch ? '#3A3F47' : RED, size: 24 }) + txt(x0 - r - 20, y0 + o.split * g + 30 + (a - o.split - 1) * g / 2, `${a - o.split} rows`, { anchor: 'end', fill: '#8E5B00', size: 24 }); }
    else s += box(x0 - r - 48, y0 + (a - 1) * g / 2, a, RED, 26) + txt(x0 - r - 48, y0 + (a - 1) * g / 2 + 36, a === 1 ? 'row' : 'rows', { size: 18, w: 500 });
    return svg(W, H, s);
  }
  function platesPic(c, b, dealt) {   // c counters dealt onto b plates (dealt: how many dealt so far)
    const q = c / b, cols = Math.min(b, 6), pw = 110, ph = 90, rows = Math.ceil(b / cols), W = 40 + cols * (pw + 20), H = 60 + rows * (ph + 30) + 70;
    let s = box(60, 30, c, RED, 26) + txt(110, 31, 'counters', { anchor: 'start', size: 20, w: 500 });
    for (let p = 0; p < b; p++) { const px = 40 + (p % cols) * (pw + 20), py = 70 + Math.floor(p / cols) * (ph + 30), n = Math.min(q, Math.floor(dealt / b) + (p < dealt % b ? 1 : 0));
      s += `<ellipse cx="${px + pw / 2}" cy="${py + ph / 2}" rx="${pw / 2}" ry="${ph / 2}" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`;
      for (let k = 0; k < n; k++) { const per = Math.ceil(Math.sqrt(q)), cx = px + pw / 2 + ((k % per) - (per - 1) / 2) * 22, cy = py + ph / 2 + (Math.floor(k / per) - (Math.ceil(q / per) - 1) / 2) * 22; s += DOT(cx, cy, 9, RED); } }
    s += txt(W / 2, H - 22, `${b} plates`, { size: 22, fill: INK });
    return svg(W, H, s);
  }
  function loosePic(c) {          // c loose counters in a pile, not grouped yet
    const per = Math.min(c, 8), W = 60 + per * 26, H = 70 + Math.ceil(c / per) * 26 + 20;
    let s = box(60, 30, c, RED, 26) + txt(110, 31, 'counters', { anchor: 'start', size: 20, w: 500 });
    for (let k = 0; k < c; k++) s += DOT(40 + (k % per) * 26 + (Math.floor(k / per) % 2) * 8, 76 + Math.floor(k / per) * 26, 9, RED);
    return svg(Math.max(W, 220), H, s);
  }
  function groupsPic(c, b) {     // c counters ringed in groups of b
    const q = c / b, per = Math.min(q, 6), gw = Math.max(70, Math.min(b, 5) * 22 + 20), gh = Math.ceil(b / 5) * 22 + 24, W = 40 + per * (gw + 16), H = 70 + Math.ceil(q / per) * (gh + 16) + 50;
    let s = box(60, 30, c, RED, 26) + txt(110, 31, 'counters', { anchor: 'start', size: 20, w: 500 });
    for (let gI = 0; gI < q; gI++) { const gx = 30 + (gI % per) * (gw + 16), gy = 66 + Math.floor(gI / per) * (gh + 16);
      s += `<rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" rx="${gh / 2}" fill="none" stroke="${GOLD}" stroke-width="3.5"/>`;
      for (let k = 0; k < b; k++) s += DOT(gx + 21 + (k % 5) * 22, gy + 23 + Math.floor(k / 5) * 22, 9, RED); }
    s += txt(W / 2, H - 22, `groups of ${b}`, { size: 22, fill: INK });
    return svg(W, H, s);
  }
  function jumpsPic(n, b, now, o) {   // n jumps of b from 0, numbered (skip count). o.total: the end is the given total, o.count: count the jumps
    o = o || {}; const blueEnd = now && !o.total, end = n * b, W = 600, x0 = 30, X = v => x0 + v * (W - 60) / end, Y = 150; let s = defs + `<line x1="${x0 - 10}" x2="${W - 16}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    for (let k = 0; k <= n; k++) { const v = k * b; s += `<line x1="${X(v)}" x2="${X(v)}" y1="${Y - 9}" y2="${Y + 9}" stroke="${INK}" stroke-width="2"/>` + txt(X(v), Y + 32, v, { size: n > 10 ? 15 : 20, w: k === n && blueEnd ? 800 : 500, fill: k === n && blueEnd ? BLUE : '#444' }); }
    for (let k = 0; k < n; k++) { const a = X(k * b), c = X((k + 1) * b), mx = (a + c) / 2, h = Math.min(40, (c - a) * .55);
      s += `<path d="M${a} ${Y - 6}Q${mx} ${Y - 6 - h * 2} ${c} ${Y - 6}" fill="none" stroke="${now ? GOLD : MUTE}" stroke-width="3"/>` + txt(mx, Y - 14 - h, k + 1, { size: 20, w: o.count ? 800 : 600, fill: o.count ? BLUE : now ? '#6E4300' : '#5F6B7A' }); }
    if (o.count) s += txt(W / 2, 30, `${n} jumps`, { size: 26, w: 800, fill: BLUE });
    return svg(W, 210, s);
  }
  function barPic(c, b) {        // a bar of c split into b equal parts
    const W = 600, x0 = 30, w = W - 60, pw = w / b, q = c / b; let s = `<line x1="${x0}" x2="${x0 + w}" y1="40" y2="40" stroke="${INK}" stroke-width="2"/>` + box(x0 + w / 2, 30, c, RED, 24);
    for (let k = 0; k < b; k++) s += `<rect x="${x0 + k * pw}" y="70" width="${pw}" height="70" fill="#fff" stroke="${INK}" stroke-width="2.4"/>` + '';
    s += txt(x0 + w / 2, 170, `${b} equal parts`, { size: 22, fill: INK });
    return svg(W, 200, s);
  }
  const FACT = /(\d{1,3})\s*([×÷])\s*(\d{1,2})(?!\d)\s*=?/g;
  T.push({ id: 'times-table-array', match(t, ctx) {
    const facts = [...t.matchAll(FACT)].map(m => ({ a: +m[1], op: m[2], b: +m[3], i: m.index, end: m.index + m[0].length }));
    if (!facts.length) return null;
    const find = /Find\s+(\d{1,3})\s*([×÷])\s*(\d{1,2})/.exec(t);
    let f = find ? { a: +find[1], op: find[2], b: +find[3] } : null;
    const rowsOf = /(\d{1,2}) rows of (\d{1,2})/.exec(t), groupsOf = /(\d{1,2}) groups of (\d{1,2})/.exec(t);
    if (!f && rowsOf) f = { a: +rowsOf[1], op: '×', b: +rowsOf[2] };
    if (!f && groupsOf && !/÷/.test(t)) f = { a: +groupsOf[1], op: '×', b: +groupsOf[2] };
    if (!f) { const open = facts.filter(x => !/^\s*\d/.test(t.slice(x.end))); f = open.length ? open[open.length - 1] : facts[0]; }   // the fact still to find (no answer after =)
    const quick = ctx.mode === 'quick';
    if (f.op === '×') {
      const a = f.a, b = f.b; if (a < 1 || b < 1 || a > 12 || b > 12) return null;
      if (quick) return { type: 'times-table-array', make: [], see: [{ text: `Make ${a} jumps of ${b}.`, pic: () => jumpsPic(a, b, true, { total: true }) }] };
      const sp = /Split \d+ rows of \d+ into (\d+) rows and (\d+) rows/.exec(t), k = sp ? +sp[1] : 0;
      const make = [{ text: a === 1 ? `Make 1 row of ${b} counters.` : `Make ${a} rows of ${b} counters.`, pic: () => arrayPic(a, b) }];
      if (k && k < a) make.push({ text: `Lay a ruler under row ${k}.`, pic: () => arrayPic(a, b, { split: k }) });
      const see = k && k < a ? [{ text: `Draw the dots. Draw a line after row ${k}.`, pic: () => arrayPic(a, b, { split: k, sketch: true }) }]
        : a === 1 ? [{ text: `Draw 1 row of ${b} dots.`, pic: () => arrayPic(a, b, { counts: true, sketch: true }) }]
        : [{ text: `Draw ${a} rows of ${b} dots.`, pic: () => arrayPic(a, b, { sketch: true }) }, { text: `Count in ${b}s, row by row.`, pic: () => arrayPic(a, b, { counts: true, sketch: true }) }];
      return { type: 'times-table-array', make, see };
    }
    // division c ÷ b
    const c = f.a, b = f.b; if (!b || c % b || c / b > 12 || b > 12) return null; const q = c / b;
    if (quick) return { type: 'times-table-array', make: [], see: [{ text: `Count up in ${b}s to ${c}.`, pic: () => jumpsPic(q, b, true, { total: true, count: true }) }] };
    const share = /\bshare|shared|equal (teams|groups|parts)|equally|between|onto/i.test(t) && !/\b\d+ (\w+ )?(go |fit )?in each\b|groups of \d|fill/i.test(t);
    if (share) return { type: 'times-table-array',
      make: [{ text: `Count out ${c} counters.`, pic: () => loosePic(c) }, { text: `Deal them onto ${b} plates, one at a time.`, pic: () => platesPic(c, b, c) }],
      see: [{ text: `Draw a bar. Split it into ${b} equal parts.`, pic: () => barPic(c, b) }] };
    return { type: 'times-table-array',
      make: [{ text: `Count out ${c} counters.`, pic: () => loosePic(c) }, { text: `Make groups of ${b}.`, pic: () => groupsPic(c, b) }],
      see: [{ text: `Count up in ${b}s to ${c}.`, pic: () => jumpsPic(q, b, true, { total: true }) }, { text: `Count the jumps.`, pic: () => jumpsPic(q, b, false, { total: true, count: true }) }] };
  } });

  /* ---------------------------------------------------------------- API */
  // the problem's own words (no answers, no buttons), as text
  function words(el) {
    const c = el.cloneNode(true); c.querySelectorAll('.ps-layer, .cpa-pill, .cpa-chips, .answer, .kd, .bar, .badge, button, svg, .pm, style, script').forEach(x => x.remove());
    c.querySelectorAll('div, p, br, li, .jbox').forEach(x => x.after(' '));
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  const nb = t => t.replace(/(\d) (?=[a-z])/g, '$1\u00a0').replace(/([ \u00a0])(to|from|the|back) (?=\d)/g, '$1$2\u00a0').replace(/(\d)\s(?=\d+\.$)/, '$1\u00a0');
  function forProblem(el, ctx) {
    const t = words(el);
    for (const tp of T) { try { const r = tp.match(t, ctx || {}); if (r) { r.make.concat(r.see).forEach(x => { x.text = nb(x.text); }); return r; } } catch (e) { console.warn('cpa type', tp.id, e); } }
    return null;
  }
  window.AwsajCPATypes = { forProblem, words, ids: T.map(x => x.id) };
})();
