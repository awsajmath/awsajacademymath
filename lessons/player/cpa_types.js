/* cpa_types: Make it and See it per problem type (L6). One template per type from
   /mnt/project-files/large/L6/types/CATALOG.md; each reads the problem's own numbers and gives its Make it and See it
   steps, each with its own picture. A problem no template reads keeps the lines from its Concrete/visual card.
   Look: Tim's approved /mnt/project-files/large/L6/q/steps-make-see-write.png (given numbers in colored boxes: the first
   red, the second blue; moves in gold; the answer is never shaded).
   Types built: make-10-to-add, number-bonds, times-table-array, count-sequence, shapes-2d, fraction-of-shape, add-sub-one-place, rounding, quick-fact, time-durations, fraction-of-set, count-money, powers-of-10, number-line-position, count-objects, factors-multiples-primes, convert-units, compare-measures, tens-ones, fraction-decimal-percent, compare-multi-digit, place-value-3-4-digit, divide-by-1-digit, perimeter, area-rectangles, decimal-place-value, tell-time, money-calculation, coordinates, add-sub-fractions, read-scales, bar-model-word-problem, missing-angles, measure-length, shapes-3d, pictogram-tally, identify-angles, compare-small, equal-groups. */
(function () {
  'use strict';
  if (window.AwsajCPATypes) return;
  const RED = '#d62828', BLUE = '#1565C0', GOLD = '#C98A00', INK = '#222', MUTE = '#9AA4B2', SEE = '#6A1B9A';
  const T = [];   // the templates, tried in order: {id, match(text, ctx) -> {make:[{text,pic}], see:[...]} | null}
  // held back: a problem whose template is listed here gets no type at all (the card's own Make it / See it shows, as an untyped problem)
  // and no later template may claim it. times-table-array comes off this list when its Write it (Tim's other session) lands.
  const HOLD = new Set(['times-table-array']);

  /* ---------------------------------------------------------------- drawing helpers (SVG strings) */
  const svg = (w, h, body) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" class="cpa-svg" role="img">${body}</svg>`;
  const svgV = (w, y0, h, body) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 ${y0} ${w} ${h}" width="${w}" height="${h}" class="cpa-svg" role="img">${body}</svg>`;   // cropped: the view starts at y0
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
  // not part of a longer expression: no other operator and number after it (8 + 5 + 2, 12 − 6 ÷ 2), no decimal (12 − 3.6)
  const SUM = /(?:^|\b(?:Find|add|Add|works out|finds)\s+)(?<![\d.]\s*[+−×÷*\/-]?\s*)(\d{1,2})(?!\.\d)\s*([+−-])\s*(\d{1,2})(?!\d)(?!\.\d)(?!\s*=)(?!\s*[+−×÷*\/-]\s*\d)/;
  T.push({ id: 'make-10-to-add', match(t) {
    if (/columns|base 10|exchange/i.test(t)) return null;   // the card teaches columns or exchange, not make 10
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
        make: [{ text: what, pic: pic1 }, { text: `Move ${n} blue into the ${n} empty cell${n === 1 ? '' : 's'}.`, pic: pic2 }],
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
      make: [{ text: tens > 1 ? `Make ${a}: ${tens} tens and ${u}. Put 1 ten in a ten frame.` : `Make ${a}: a full ten and ${u} more.`, pic: () => draw(0) },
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
      make: [{ text: `Put ${a} red and ${b} yellow counter${b === 1 ? '' : 's'}.`, pic: () => bondFrames(a + b, i => i < a ? RED : YEL) },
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
    s += txt(W / 2, H - 22, `${b} plate${b === 1 ? '' : 's'}`, { size: 22, fill: INK });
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
    s += txt(x0 + w / 2, 170, `${b} equal part${b === 1 ? '' : 's'}`, { size: 22, fill: INK });
    return svg(W, 200, s);
  }
  const FACT = /(\d{1,3})\s*([×÷])\s*(\d{1,2})(?!\d)\s*=?/g;
  T.push({ id: 'times-table-array', match(t, ctx) {
    if (/\d\s*\/\s*\d/.test(t)) return null;   // a fraction (3/8 × 4) is not a times table fact
    if (/\b(?<!scale )factors?\b|common multiple/i.test(t)) return null;   // factor and common multiple problems are factors-multiples-primes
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
      if (quick) return { type: 'times-table-array', make: [], see: [{ text: `Make ${a} jump${a === 1 ? '' : 's'} of ${b}.`, pic: () => jumpsPic(a, b, true, { total: true }) }] };
      const sp = /Split \d+ rows of \d+ into (\d+) rows and (\d+) rows/.exec(t), k = sp ? +sp[1] : 0;
      const cs = b === 1 ? 'counter' : 'counters', ds = b === 1 ? 'dot' : 'dots';
      const make = [{ text: a === 1 ? `Make 1 row of ${b} ${cs}.` : `Make ${a} rows of ${b} ${cs}.`, pic: () => arrayPic(a, b) }];
      if (k && k < a) make.push({ text: `Lay a ruler under row ${k}.`, pic: () => arrayPic(a, b, { split: k }) });
      const see = k && k < a ? [{ text: `Draw the dots. Draw a line after row ${k}.`, pic: () => arrayPic(a, b, { split: k, sketch: true }) }]
        : a === 1 ? [{ text: `Draw 1 row of ${b} ${ds}.`, pic: () => arrayPic(a, b, { counts: true, sketch: true }) }]
        : [{ text: `Draw ${a} rows of ${b} ${ds}.`, pic: () => arrayPic(a, b, { sketch: true }) }, { text: `Count in ${b}s, row by row.`, pic: () => arrayPic(a, b, { counts: true, sketch: true }) }];
      return { type: 'times-table-array', make, see };
    }
    // division c ÷ b
    const c = f.a, b = f.b; if (!b || c % b || c / b > 12 || b > 12) return null; const q = c / b;
    if (quick) return { type: 'times-table-array', make: [], see: [{ text: `Count up in ${b}s to ${c}.`, pic: () => jumpsPic(q, b, true, { total: true, count: true }) }] };
    const share = /\bshare|shared|equal (teams|groups|parts)|equally|between|onto/i.test(t) && !/\b\d+ (\w+ )?(go |fit )?in each\b|groups of \d|fill/i.test(t);
    if (share) return { type: 'times-table-array',
      make: [{ text: `Count out ${c} counters.`, pic: () => loosePic(c) }, { text: `Deal them onto ${b} plate${b === 1 ? '' : 's'}, one at a time.`, pic: () => platesPic(c, b, c) }],
      see: [{ text: b === 1 ? 'Draw a bar. Keep it as 1 whole part.' : `Draw a bar. Split it into ${b} equal parts.`, pic: () => barPic(c, b) }] };
    return { type: 'times-table-array',
      make: [{ text: `Count out ${c} counters.`, pic: () => loosePic(c) }, { text: `Make groups of ${b}.`, pic: () => groupsPic(c, b) }],
      see: [{ text: `Count up in ${b}s to ${c}.`, pic: () => jumpsPic(q, b, true, { total: true }) }, { text: `Count the jumps.`, pic: () => jumpsPic(q, b, false, { total: true, count: true }) }] };
  } });

  /* ---------------------------------------------------------------- count-sequence: count on, count back, skip count (K-G5)
     Make it: cube towers of the step, added (or taken away) one tower at a time; counting on in 1s: a counter moved
     along a number track. See it: the number track with the jumps, given numbers plain, the gaps filled in blue last.
     The numbers come from the problem, else from its guide lines (ctx.card.tp); no numbers: the method alone. */
  const NUMS = s => (String(s).replace(/(\d),(\d{3})/g, '$1$2').match(/\d+/g) || []).map(Number);
  const fmt = v => Math.abs(v) >= 1000 ? v.toLocaleString('en-US') : String(v);
  function runsOf(s, step) {         // every list "a, b, c" (2 or more) with one difference (step if known), and the gaps after it
    const out = [];
    for (const m of String(s).replace(/(\d),(\d{3})\b/g, '$1$2').matchAll(/(?:\d+\s*,\s*)+\d+((?:\s*,\s*)*)/g)) {
      const v = m[0].replace(/[\s,]+$/, '').split(',').map(x => +x.trim()), d = v[1] - v[0];
      if (!d || v.some((x, i) => i && x - v[i - 1] !== d) || (step && Math.abs(d) !== step)) continue;
      if (v.length < 3 && !step) continue;
      out.push({ v, d, gaps: (m[1].match(/,/g) || []).length }); }
    return out.sort((x, y) => y.v.length - x.v.length);
  }
  function unitPic(step, x, base, col, gone) {   // one unit of the step standing on base: ten rod (10 cubes), hundreds flat, thousands cube, else a bar
    const st = gone ? MUTE : INK, dash = gone ? 'stroke-dasharray="5 4"' : '';
    if (step === 10) { let s = ''; for (let c = 0; c < 10; c++) s += `<rect x="${x + 11}" y="${base - 16 * (c + 1)}" width="24" height="16" fill="${col}" stroke="${st}" stroke-width="1.4" ${dash}/>`; return s; }
    if (step === 100) { let s = `<rect x="${x}" y="${base - 46}" width="46" height="46" fill="${col}" stroke="${st}" stroke-width="2" ${dash}/>`;
      for (let c = 1; c < 10; c++) s += `<path d="M${x + c * 4.6} ${base - 46}V${base}M${x} ${base - c * 4.6}H${x + 46}" stroke="${gone ? MUTE : '#0D3C78'}" stroke-width="0.8"/>`; return s; }
    if (step === 1000) { const w = 38, d = 10, y = base - w;
      return `<rect x="${x}" y="${y}" width="${w}" height="${w}" fill="${col}" stroke="${st}" stroke-width="2" ${dash}/>` +
        `<path d="M${x} ${y}L${x + d} ${y - d}H${x + w + d}L${x + w} ${y}Z" fill="${gone ? '#fff' : '#4F8AD6'}" stroke="${st}" stroke-width="2" ${dash}/>` +
        `<path d="M${x + w} ${y}L${x + w + d} ${y - d}V${base - d}L${x + w} ${base}Z" fill="${gone ? '#fff' : '#0D47A1'}" stroke="${st}" stroke-width="2" ${dash}/>`; }
    return `<rect x="${x + 8}" y="${base - 150}" width="30" height="150" rx="3" fill="${col}" stroke="${st}" stroke-width="2" ${dash}/>`;
  }
  function towersPic(step, k, start, o) {   // start (a box) then k towers of step, each with its running total
    o = o || {}; const big = step >= 10, cw = 24, ch = 24, tw = big ? 52 : 46, gap = 18, sx = start ? 130 : 30;
    const uh = step === 10 ? 160 : step === 100 ? 46 : step === 1000 ? 48 : 150;
    const H = big ? uh + 150 : Math.min(12, step) * ch + 120, W = sx + k * (tw + gap) + 50, base = H - 60; let s = '';
    if (start) s += box(72, H - 90, fmt(start), RED, 24) + txt(72, H - 50, 'start', { size: 18, w: 500, fill: '#5F6B7A' });
    if (big && step !== 10) s += txt(sx - 6, base - uh - 30, `each = ${fmt(step)}`, { size: 18, w: 600, fill: '#5F6B7A', anchor: 'start' });
    for (let t = 0; t < k; t++) { const x = sx + t * (tw + gap), gone = o.back && t >= k - (o.gone || 0), col = gone ? '#fff' : t === k - 1 && o.now ? '#F2B705' : BLUE;
      if (big) s += unitPic(step, x, base, col, gone);
      else for (let c = 0; c < step; c++) s += `<rect x="${x + 11}" y="${H - 84 - c * ch}" width="${cw}" height="${ch}" fill="${col}" stroke="${gone ? MUTE : INK}" stroke-width="1.6" ${gone ? 'stroke-dasharray="4 3"' : ''}/>`;
      const v = o.vals ? o.vals[t] : null; if (v != null) s += txt(x + 23, H - 34, fmt(v), { size: v >= 1000 ? 18 : 22, w: 700, fill: gone ? MUTE : INK });
      if (gone) { const top = big ? base - uh : H - 84 - (step - 1) * ch, bot = big ? base : H - 60;
        s += `<path d="M${x + 4} ${top}L${x + 44} ${bot}M${x + 44} ${top}L${x + 4} ${bot}" stroke="${GOLD}" stroke-width="4" stroke-linecap="round"/>`; } }
    if (o.dots) s += txt(W - 26, H - 60, '...', { size: 30 });
    return svg(W, H, s);
  }
  function trackPic(vals, given, o) {   // a number track: vals in boxes, given[i] true = shown; o.fill: gaps in blue, o.step: jumps
    o = o || {}; const n = vals.length, bw = Math.max(58, Math.max(...vals.map(v => fmt(v).length)) * 17 + 18), W = n * bw + 60 + (o.more ? 50 : 0), Y = 110;
    let s = defs;
    vals.forEach((v, i) => { const x = 30 + i * bw, gap = !given[i];
      s += `<rect x="${x}" y="${Y}" width="${bw}" height="60" fill="${gap && o.fill ? '#E8F0FB' : '#fff'}" stroke="${INK}" stroke-width="2.4"/>`;
      if (!gap) s += txt(x + bw / 2, Y + 31, fmt(v), { size: 26, w: 700 }); else if (o.fill) s += txt(x + bw / 2, Y + 31, fmt(v), { size: 28, w: 800, fill: BLUE });
      if (o.step && i < n - 1) { const a = x + bw / 2, b = a + bw; s += `<path d="M${a} ${Y - 4}Q${a + bw / 2} ${Y - 56} ${b - 4} ${Y - 6}" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>` + txt(a + bw / 2, Y - 50, o.step, { size: 18, fill: '#6E4300' }); } });
    if (o.more) s += txt(n * bw + 58, Y + 31, '...', { size: 30 });
    return svg(W, 200, s);
  }
  function counterTrack(lo, hi, at, o) {   // a number track lo..hi with a counter on at (o.path: numbers already said)
    o = o || {}; const n = hi - lo + 1, bw = Math.max(50, fmt(hi).length * 16 + 18), W = n * bw + 60; let s = defs;
    for (let i = 0; i < n; i++) { const v = lo + i, x = 30 + i * bw, said = o.path && o.path.includes(v);
      s += `<rect x="${x}" y="90" width="${bw}" height="60" fill="${said ? '#E8F0FB' : '#fff'}" stroke="${INK}" stroke-width="2.4"/>` + txt(x + bw / 2, 121, fmt(v), { size: 24, w: said ? 800 : 600, fill: said && v !== at ? BLUE : INK });
      if (v === at) s += `<circle cx="${x + bw / 2}" cy="54" r="20" fill="${RED}" stroke="${INK}" stroke-width="2"/><path d="M${x + bw / 2} 76L${x + bw / 2} 88" stroke="${INK}" stroke-width="3"/>`; }
    return svg(W, 180, s);
  }
  function stairPic(seq, shown) {   // one cube tower per number (counting in 1s within 10): taller or shorter by 1 cube each time
    const n = seq.length, ch = 24, tw = 46, gap = 16, top = Math.max(...seq), H = top * ch + 90, W = 30 + n * (tw + gap) + 20; let s = '';
    seq.forEach((v, t) => { const x = 30 + t * (tw + gap), on = t < shown;
      for (let c = 0; c < v; c++) s += `<rect x="${x + 11}" y="${H - 84 - c * ch}" width="24" height="${ch}" fill="${on ? BLUE : '#fff'}" stroke="${on ? INK : MUTE}" stroke-width="1.6" ${on ? '' : 'stroke-dasharray="4 3"'}/>`;
      s += txt(x + 23, H - 34, fmt(v), { size: 22, w: 700, fill: on ? INK : BLUE }); });
    return svg(W, H, s);
  }
  const UNIT = s => s === 10 ? ['tens rods', 'rod'] : s === 100 ? ['hundreds flats', 'flat'] : s === 1000 ? ['thousands cubes', 'big cube'] : s >= 10 ? [`bundles of ${s}`, 'bundle'] : [`towers of ${s} cubes`, 'tower'];
  T.push({ id: 'count-sequence', match(t, ctx) {
    ctx = ctx || {}; const card = ctx.card || {}, tp = card.tp || '';
    if (/[×÷%]|\d\s*\/\s*\d|\d\s*[+−-]\s*\d|fraction|half|halves|third|fourth|quarter|fifth|sixth|seventh|eighth|ninth|tenth|decimal|\d\.\d|zero|negative|−\d|-\d|dh\b|dirham|riyal|QR|coin|note|\$|¢|cent|o'clock|minute|hour|clock|\bcm\b|\bkg\b|\bm\b|\bml\b|\bl\b|shape|side|vert|face|edge|more than|less than|groups? of ten|tens and|ones|odd|even|multiple/i.test(t + ' ' + tp)) return null;
    if (/arrow|scale|axis|line goes|\bbar\b|graph|plot|chart|fingers|from the (left|right)/i.test(t)) return null;
    if (/are counted|count only/i.test(t)) return null;   // counting a set of objects (count-objects)
    if (/\b(day|days|month|months|week|place|monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|pattern counting)\b/i.test(t)) return null;
    if (!/\d/.test(t) && !/number|track/i.test(t)) return null;
    const lid = String((window.LESSON || {}).id || ''); if (/add|subtract|addition|subtraction|graph|chart|measure|mass|time|money/i.test(lid) && !/count/i.test(lid)) return null;
    const cue = /\bcount(s|ing)? (on|back|up|down|forwards?|backwards?|in [\d,]+s|from)|\bskip count|\bin [\d,]+s\b|number track|comes (after|before)|\b(after|before) \d+\b|missing numbers?|next (number|\d+ numbers)/i;
    if (!cue.test(t)) return null;
    const stepOf = s => { const m = /\bin ([\d,]+)s\b/i.exec(s); return m ? +m[1].replace(/,/g, '') : 0; };
    const towersTaught = /\btowers?\b|\bcubes?\b/i.test(tp + ' ' + (card.make || []).join(' '));
    // "Before 31: After 47:", "the number before 44 and the number after 32", "What comes after 8?": 1 box back or 1 box on
    const BA = []; for (const m of t.matchAll(/\b(before|after)\s+(\d{1,3})\b(?!\s*,\s*\d)/gi)) { const it = { b: /^b/i.test(m[1]), n: +m[2] }; if (!BA.some(x => x.b === it.b && x.n === it.n)) BA.push(it); }
    const baSkip = /\b(is|are) (after|before) \d|\b(\d+|two|three|four) numbers (before|after)\b|(?:^|\s)1\.\s.*\s2\.\s/i.test(t);   // "Rami's number is after 13" (any bigger number), "the 2 numbers before 20", a track to fill first
    if (BA.length && !baSkip && !stepOf(t) && !runsOf(t, 0).length && BA.every(x => !x.b || x.n >= 1) && !(/\bback(wards?)?\b/i.test(t) && BA.some(x => !x.b))) {   // "counting back, after 40 comes": not 1 box on
      const a = BA[0], to = a.b ? a.n - 1 : a.n + 1, nm = x => `${x.b ? 'before' : 'after'} ${fmt(x.n)}`, cap = x => x[0].toUpperCase() + x.slice(1), rest = BA.slice(1).map(nm);
      const lo = Math.max(0, a.n - 3), hi = Math.max(lo + 6, a.n + 3), tw = towersTaught && BA.every(x => x.n <= 10 && (!x.b || x.n >= 2));
      const mk = tw ? [{ text: `Make a tower of ${a.n} cube${a.n === 1 ? '' : 's'}.`, pic: () => stairPic([a.n], 1) }, { text: a.b ? `${cap(nm(a))}: take 1 cube off.` : `${cap(nm(a))}: add 1 cube.` }]
        : [{ text: `Put a counter on ${fmt(a.n)} on a number track.`, pic: () => counterTrack(lo, hi, a.n) }, { text: `${cap(nm(a))}: move it ${a.b ? 'back' : 'on'} 1 box.` }];
      if (rest.length) mk.push({ text: `Do ${rest.join(' and ')} the same way.` });
      const v = []; for (let x = Math.max(0, a.n - 2); x <= Math.max(0, a.n - 2) + 4; x++) v.push(x);
      const sv = [{ text: `Look at the number track. ${cap(nm(a))} is 1 box ${a.b ? 'back' : 'on'}.`, pic: () => trackPic(v, v.map(x => x !== to)) }];
      if (rest.length) sv.push({ text: `Do ${rest.join(' and ')} the same way. Before is 1 box back. After is 1 box on.` });
      if (ctx.mode === 'quick') return { type: 'count-sequence', make: [], see: sv.slice(-1) };
      return { type: 'count-sequence', make: mk, see: sv };
    }
    let step = stepOf(t) || stepOf(tp);
    const both2 = /forwards? and backwards?|\bon,? (then|and) back|on\. then count back/i.test(t);
    const back = !both2 && /\bback|backwards?|before\b|\bdown\b/i.test(t) && !(/before/i.test(t) && /after/i.test(t));
    let runs = runsOf(t, step); let fromT = runs.length > 0; if (!runs.length) runs = runsOf([tp].concat(card.make || [], card.see || []).join(' . '), step).filter(r => r.v.length >= 3);
    if (!step) step = runs.length ? Math.abs(runs[0].d) : /count(s|ing)? (on|up|forwards?|backwards?|back|from)|after|before/i.test(t) ? 1 : 0;
    if (!step || step > 1000) return null;
    runs = runs.filter(r => Math.abs(r.d) === step);
    // a guide line run that counts up in a step from a multiple of it (150, 200 ... 350) counts from the first step: 50, 100 ... 350
    if (!fromT) runs = runs.map(r => { if (r.d > 0 && r.v[0] > step && r.v[0] % step === 0 && r.v[0] / step - 1 + r.v.length <= 10) { const pre = []; for (let x = step; x < r.v[0]; x += step) pre.push(x); return { ...r, v: pre.concat(r.v) }; } return r; });
    const K = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase() === 'K';
    const shownN = NUMS(t);
    // one run per direction asked for; a run from the problem itself gets its gaps added (the answers)
    const pick = dir => { const r = runs.find(x => Math.sign(x.d) === dir); if (!r) return null; let v = r.v.slice();
      if (fromT && r.gaps && runs[0] === r) for (let g = 0; g < Math.min(r.gaps, 6); g++) v.push(v[v.length - 1] + r.d);
      else if (fromT && v.length < 3) v.push(v[v.length - 1] + r.d);
      return v; };
    const dirs = both2 ? [1, -1] : [back ? -1 : 1];
    const startM = /\b(?:from|Start at|starts at|after|before) ([\d,]+)/i.exec(t), start0 = startM ? +startM[1].replace(/,/g, '') : null;
    let seqs = dirs.map(dd => pick(dd)).filter(Boolean).map(v => start0 != null && v[0] !== start0 && v[0] - (v[1] - v[0]) === start0 ? [start0].concat(v) : v)
      .map(v => !fromT && start0 != null && v.indexOf(start0) > 0 && v.length - v.indexOf(start0) >= 2 ? v.slice(v.indexOf(start0)) : v);   // "counts on from 3": a guide run 1, 2, 3 ... starts at 3
    // "Start at 5. Count on to 10": the problem's own start and end beat a guide-line run; only the start is given
    const endM = /\b(?:on to|up to|back to|down to|to|until) ([\d,]+)\b/i.exec(t), end0 = endM ? +endM[1].replace(/,/g, '') : null;
    let onlyFirst = false;
    if (start0 != null && end0 != null && end0 !== start0 && (end0 - start0) % step === 0 && Math.abs(end0 - start0) / step <= 12 && (!fromT || !seqs.length || !seqs[0].includes(start0))) {
      const d = end0 > start0 ? step : -step, v = []; for (let x = start0; d > 0 ? x <= end0 : x >= end0; x += d) v.push(x);
      seqs = [v]; fromT = true; onlyFirst = true;
    } else if (start0 != null && !fromT && seqs.length && !seqs[0].includes(start0)) seqs = [];
    const givenOf = v => { const g = onlyFirst ? v.map((x, i) => !i) : v.map(x => shownN.includes(x)); if (!g.some(Boolean)) g[0] = true; if (fromT && g.every(Boolean)) g[g.length - 1] = false; return g; };
    const make = [], see = [], [units, one] = UNIT(step);
    const seq = seqs[0] || null, sgn = d => (d < 0 ? '−' : '+') + fmt(step), word = back ? 'back' : 'on';
    const jump = d => K ? `Jump ${d < 0 ? 'back' : 'on'} ${fmt(step)} each time.` : `Jump ${sgn(d)} each time.`;
    const say = v => (v.length > 6 ? v.slice(0, 3).map(fmt).join(', ') + ' ... ' + fmt(v[v.length - 1]) : v.map(fmt).join(', ')) + '.';
    // Make it says only the numbers the problem gives (the first ones, up to the first gap), never a missing number
    const sayG = v => { const g = givenOf(v); let k = 0; while (k < v.length && g[k]) k++;
      if (k >= v.length) return 'Say ' + say(v); return k > 1 || shownN.includes(v[0]) ? `Say ${v.slice(0, Math.max(1, k)).map(fmt).join(', ')}, then keep going.` : 'Say each number as you go.'; };
    if (step === 1 && seq && towersTaught && Math.max(...seq) <= 10 && Math.min(...seq) >= 1) {
      const g0 = givenOf(seq); let known = 0; while (known < seq.length && g0[known]) known++; known = Math.max(1, known);
      const more = seq[1] > seq[0] ? 'more' : 'less', kn = seq.slice(0, known).map(fmt);
      make.push({ text: known === 1 ? `Make a tower of ${kn[0]} cube${seq[0] === 1 ? '' : 's'}.` : `Make towers of ${kn.join(', ')} cubes.`, pic: () => stairPic(seq.slice(0, known), known) },
        { text: `Make the next towers, 1 cube ${more} each. ${sayG(seq)}`, pic: () => stairPic(seq, known) });
    } else if (step === 1) {
      const gv = seq ? givenOf(seq) : null, gap = gv ? gv.indexOf(false) : -1, a = seq ? (fromT && gap > 0 ? seq[gap - 1] : seq[0]) : start0, z = seq ? seq[seq.length - 1] : null;
      if (a != null && z != null) { const lo = Math.min(a, z), hi = Math.max(a, z);
        make.push({ text: `Put a counter on ${fmt(a)} on a number track.`, pic: () => counterTrack(lo, hi, a) },
          { text: `Move it ${seq[1] < seq[0] ? 'back' : 'on'} 1 box at a time. ${sayG(seq.slice(seq.indexOf(a)))}`, pic: () => counterTrack(lo, hi, z, { path: seq }) }); }
      else if (a != null) make.push({ text: `Put a counter on ${fmt(a)} on a number track. Move it ${word} 1 box at a time.`, pic: () => counterTrack(Math.max(0, a - 3), a + 3, a) });
      else make.push({ text: `Put a counter on the start number. Move it ${word} 1 box at a time.`, pic: () => counterTrack(1, 6, 1) });
    } else if (seq) {
      const up = seq[1] > seq[0], lo = up ? seq[0] : seq[seq.length - 1], k = Math.min(seq.length, 8);
      // towers: up from lo (forward) or down from the start (back); a start box holds what is under the first tower
      // counting back from a small number of units (6,000 = 6 big cubes): make it all from units, no start box
      const whole = !up && seq[0] % step === 0 && seq[0] / step <= 10, kk = whole ? seq[0] / step : k;
      const top = up ? lo + step * (kk - 1) : seq[0], base = top - step * kk, sb = base > 0 ? base : 0, vals = Array.from({ length: kk }, (_, i) => sb + step * (i + 1));
      if (base < 0) return null;
      if (up) make.push({ text: sb ? `Start at ${fmt(sb)}. Use ${k} ${units}.` : `Use ${k} ${units}.`, pic: () => towersPic(step, k, sb, {}) },
        { text: `Add 1 ${one} at a time. ${sayG(seq)}`, pic: () => towersPic(step, k, sb, { vals, now: true, dots: seq.length > k }) });
      else make.push({ text: `Make ${fmt(seq[0])}${sb ? `: start at ${fmt(sb)}, then ${kk} ${one}s of ${fmt(step)}` : ` with ${kk} ${one}${kk > 1 ? 's' : ''} of ${fmt(step)}`}.`, pic: () => towersPic(step, kk, sb, { vals }) },
        { text: `Take away 1 ${one} at a time. ${sayG(seq)}`, pic: () => towersPic(step, kk, sb, { vals, back: true, gone: Math.min(whole && seq[seq.length - 1] === 0 ? kk : kk - 1, whole ? seq.length - 1 : 2) }) });
    } else {
      const vals = [step, 2 * step, 3 * step];
      if (back) make.push({ text: `Make a number with ${units}.`, pic: () => towersPic(step, 3, 0, { vals }) },
        { text: `Take away 1 ${one} at a time. Count back in ${fmt(step)}s.`, pic: () => towersPic(step, 3, 0, { vals, back: true, gone: 1 }) });
      else make.push({ text: `Use ${units}.`, pic: () => towersPic(step, 3, 0, {}) },
        { text: `Add 1 ${one} at a time. Count in ${fmt(step)}s.`, pic: () => towersPic(step, 3, 0, { vals, now: true, dots: true }) });
    }
    const backToo = both2 && seqs.length === 1;   // "Count on. Then count back." with no back run to read: count back in its own steps
    if (both2) make.push({ text: step === 1 ? (make.length && /tower/.test(make[0].text) ? 'Then make each tower 1 cube less. Say each number.' : 'Then move it back 1 box at a time. Say each number.') : `Then take away 1 ${one} at a time. Say each number.` });
    if (seqs.length) {
      seqs.forEach((v, j) => { const given = givenOf(v), nGap = given.filter(x => !x).length;
        const fillW = K ? 'Write the missing numbers.' : nGap === 1 ? 'Fill the gap.' : 'Fill the gaps.', trackT = /track|number line/i.test(t);
        const lead = seqs.length > 1 ? (j ? 'Then count back. ' : 'Count on first. ') : '';
        if (!fromT) { if (!j) see.push({ text: `${K || trackT ? 'Look at the' : 'Draw a'} number track. ${jump(v[1] - v[0])} Say the numbers.`, pic: () => trackPic(v, v.map(() => true), { step: sgn(v[1] - v[0]) }) });
          else see.push({ text: `Then count back. ${jump(v[1] - v[0])} Say the numbers.` }); return; }
        if (!j && !onlyFirst) see.push({ text: K ? `Look at the number track. Say the numbers.` : trackT ? `Look at the number track. Find the numbers you know.` : `Draw a number track. Write the numbers you know.`, pic: () => trackPic(v, given) });
        see.push({ text: onlyFirst ? `Start at ${fmt(v[0])}. ${jump(v[1] - v[0])} Say ${say(v)}` : `${lead}${jump(v[1] - v[0])} ${fillW}`, pic: () => trackPic(v, given, { fill: true, step: sgn(v[1] - v[0]) }) }); });
    } else {
      const v = back ? [5 * step, 4 * step, 3 * step] : [step, 2 * step, 3 * step];
      see.push({ text: `Count ${word} in ${fmt(step)}s on a number track. ${jump(back ? -1 : 1)}`, pic: () => trackPic(v, v.map(() => true), { step: sgn(back ? -1 : 1), more: true }) });
    }
    if (backToo) see.push({ text: `Then count back. ${jump(-1)} ${K ? 'Write the missing numbers.' : 'Fill the gaps.'}` });
    if (ctx.mode === 'quick') return { type: 'count-sequence', make: [], see: see.slice(-1) };
    return { type: 'count-sequence', make, see };
  } });

  /* ---------------------------------------------------------------- shapes-2d: name, sort and describe 2D shapes (sides, vertices, right angles, parallel, perpendicular)
     Make it: paper shapes, straws or geostrips, a geoboard, a folded paper right angle corner. See it: the shape with each side
     numbered (or each vertex dotted), right angles boxed, parallel sides marked with arrows. The shape comes from the problem's words. */
  const SH = [   // name, sides (0 = circle), words that find it
    ['circle', 0, /\b(?:a|the|each|this|that|is|all|of|one)\s+circles?\b|\bcircles\b/i], ['triangle', 3, /\btriangles?\b/i], ['square', 4, /\bsquares?\b(?! (cm|m|mm|km|units?|centimet|met|feet|inch))/i], ['rectangle', 4, /\brectangles?\b/i],
    ['rhombus', 4, /\brhomb(us|i|uses)\b/i], ['parallelogram', 4, /\bparallelograms?\b/i], ['trapezoid', 4, /\btrapez(ium|iums|ia|oid|oids)\b/i], ['kite', 4, /\bkites?\b/i],
    ['quadrilateral', 4, /\bquadrilaterals?\b/i], ['pentagon', 5, /\bpentagons?\b/i], ['hexagon', 6, /\bhexagons?\b/i], ['heptagon', 7, /\bheptagons?\b/i],
    ['octagon', 8, /\boctagons?\b/i], ['nonagon', 9, /\bnonagons?\b/i], ['decagon', 10, /\bdecagons?\b/i]];
  function shapePts(name, n, cx, cy, r) {
    const P = { square: [[-1, -1], [1, -1], [1, 1], [-1, 1]], rectangle: [[-1.35, -.8], [1.35, -.8], [1.35, .8], [-1.35, .8]], rhombus: [[0, -1.15], [.8, 0], [0, 1.15], [-.8, 0]],
      parallelogram: [[-.75, -.8], [1.35, -.8], [.75, .8], [-1.35, .8]], trapezoid: [[-.65, -.8], [.65, -.8], [1.35, .8], [-1.35, .8]], kite: [[0, -1.1], [.75, -.35], [0, 1.15], [-.75, -.35]],
      quadrilateral: [[-1.1, -.6], [.9, -1], [1.2, .9], [-.8, .7]] }[name];
    if (P) return P.map(([x, y]) => [cx + x * r, cy + y * r]);
    return Array.from({ length: n }, (_, i) => { const a = -Math.PI / 2 + (i + (n === 4 ? .5 : 0)) * 2 * Math.PI / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
  }
  const STICK = ['#d62828', '#1565C0', '#2E7D32', '#C98A00', '#6A1B9A', '#00838F', '#AD1457', '#5D4037', '#EF6C00', '#455A64'];
  const TICKS = { square: [1, 1, 1, 1], rhombus: [1, 1, 1, 1], rectangle: [1, 2, 1, 2], parallelogram: [1, 2, 1, 2], kite: [1, 2, 2, 1] };
  function shapePic(name, n, o) {   // o: sides (number each side), verts (dot each vertex; nonum: no numbers), sticks (each side its own color; mono: one color; eq: equal sides one color),
    // right, par, ticks (equal sides), label, geo (peg board: corners on pegs), trace (finger arrow round a circle)
    o = o || {}; const W = 300, H = o.label ? 276 : 246, cx = 150, cy = 123, r = 84; let s = '';
    const pegs = () => { let z = ''; for (let gx = 30; gx <= 270; gx += 30) for (let gy = 33; gy <= 213; gy += 30) z += `<circle cx="${gx}" cy="${gy}" r="4" fill="#6B7685"/>`; return z; };
    if (!n) { s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#E8F0FB" stroke="${INK}" stroke-width="3"/>`;
      if (o.trace) s += `<path d="M${cx + r + 14} ${cy}A${r + 14} ${r + 14} 0 1 1 ${cx} ${cy - r - 14}" fill="none" stroke="${SEE}" stroke-width="4"/><path d="M${cx - 12} ${cy - r - 24}L${cx + 2} ${cy - r - 14}L${cx - 12} ${cy - r - 4}" fill="none" stroke="${SEE}" stroke-width="4"/>`;
      if (o.label) s += txt(cx, H - 22, o.label, { size: 24 }); return svg(W, H, s); }
    let p = shapePts(name, n, cx, cy, o.geo ? (name === 'square' ? 30 : 66) : r);
    if (o.geo) p = p.map(([x, y]) => [30 + Math.round((x - 30) / 30) * 30, 33 + Math.round((y - 33) / 30) * 30]);
    s += `<polygon points="${p.map(q => q.join(',')).join(' ')}" fill="#E8F0FB" stroke="${INK}" stroke-width="3" stroke-linejoin="round"/>`;
    if (o.geo) s += pegs() + p.map(a => `<circle cx="${a[0]}" cy="${a[1]}" r="7" fill="${GOLD}" stroke="${INK}" stroke-width="1.5"/>`).join('');
    const tk = TICKS[name];
    p.forEach((a, i) => { const b = p[(i + 1) % n], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dx = mx - cx, dy = my - cy, L = Math.hypot(dx, dy) || 1;
      if (o.sticks) s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${o.mono ? '#8D6E63' : o.eq && tk ? [RED, BLUE][tk[i] - 1] : STICK[i % STICK.length]}" stroke-width="9" stroke-linecap="round"/>`;
      if (o.ticks && tk) { const ux = (b[0] - a[0]) / Math.hypot(b[0] - a[0], b[1] - a[1]), uy = (b[1] - a[1]) / Math.hypot(b[0] - a[0], b[1] - a[1]);
        for (let t = 0; t < tk[i]; t++) { const ox = mx + ux * (t - (tk[i] - 1) / 2) * 9, oy = my + uy * (t - (tk[i] - 1) / 2) * 9; s += `<line x1="${ox - uy * 10}" y1="${oy + ux * 10}" x2="${ox + uy * 10}" y2="${oy - ux * 10}" stroke="${SEE}" stroke-width="3.5"/>`; } }
      if (o.sides) { const k = o.geo ? 22 : 26; s += `<circle cx="${mx + dx / L * k}" cy="${my + dy / L * k}" r="16" fill="#fff" stroke="${GOLD}" stroke-width="2.5"/>` + txt(mx + dx / L * k, my + dy / L * k + 1, i + 1, { size: 20, fill: '#6E4300' }); } });
    if (o.right) p.forEach((a, i) => { const b = p[(i + 1) % n], z = p[(i + n - 1) % n], u = [b[0] - a[0], b[1] - a[1]], v = [z[0] - a[0], z[1] - a[1]];
      if (Math.abs(u[0] * v[0] + u[1] * v[1]) > 1) return; const lu = Math.hypot(...u), lv = Math.hypot(...v), k = 20;
      const q1 = [a[0] + u[0] / lu * k, a[1] + u[1] / lu * k], q3 = [a[0] + v[0] / lv * k, a[1] + v[1] / lv * k], q2 = [q1[0] + v[0] / lv * k, q1[1] + v[1] / lv * k];
      s += `<path d="M${q1.join(' ')}L${q2.join(' ')}L${q3.join(' ')}" fill="none" stroke="${RED}" stroke-width="3"/>`; });
    if (o.par) { const seen = []; p.forEach((a, i) => { const b = p[(i + 1) % n], d = Math.atan2(b[1] - a[1], b[0] - a[0]);
      p.forEach((c, j) => { if (j <= i) return; const e = p[(j + 1) % n], f = Math.atan2(e[1] - c[1], e[0] - c[0]);
        if (Math.abs(Math.sin(d - f)) < .02 && seen.length < 2) seen.push([i, j]); }); });
      seen.forEach((pr, k) => pr.forEach(i => { const a = p[i], b = p[(i + 1) % n], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, ang0 = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI, ang = ((ang0 % 180) + 180) % 180 - (((ang0 % 180) + 180) % 180 > 100 ? 180 : 0);
        const ux = Math.cos(ang * Math.PI / 180), uy = Math.sin(ang * Math.PI / 180);
        for (let t = 0; t <= k; t++) s += `<path d="M-10 -10L3 0L-10 10" transform="translate(${mx + ux * (t - k / 2) * 16} ${my + uy * (t - k / 2) * 16}) rotate(${ang})" fill="none" stroke="${SEE}" stroke-width="3.5"/>`; })); }
    if (o.verts) p.forEach((a, i) => { const dx = a[0] - cx, dy = a[1] - cy, L = Math.hypot(dx, dy) || 1;
      s += `<circle cx="${a[0]}" cy="${a[1]}" r="10" fill="${o.nonum ? GOLD : RED}" stroke="${INK}" stroke-width="1.6"/>` + (o.nonum ? '' : txt(a[0] + dx / L * 28, a[1] + dy / L * 28, i + 1, { size: 20, fill: RED })); });
    if (o.label) s += txt(cx, H - 22, o.label, { size: 24 });
    return svg(W, H, s);
  }
  function linesPic(kind, lab) {   // two straws: parallel (never meet) or perpendicular (a right angle where they meet)
    let s = '';
    if (kind === 'par') s += `<line x1="40" y1="70" x2="260" y2="70" stroke="${RED}" stroke-width="10" stroke-linecap="round"/><line x1="40" y1="150" x2="260" y2="150" stroke="${BLUE}" stroke-width="10" stroke-linecap="round"/>` +
      [60, 240].map(x => `<path d="M${x} 82V138M${x - 7} 90L${x} 82L${x + 7} 90M${x - 7} 130L${x} 138L${x + 7} 130" fill="none" stroke="${SEE}" stroke-width="3"/>`).join('') + txt(150, 110, lab || 'same gap', { size: 22, w: 700 });
    else s += `<line x1="60" y1="170" x2="260" y2="170" stroke="${RED}" stroke-width="10" stroke-linecap="round"/><line x1="60" y1="170" x2="60" y2="30" stroke="${BLUE}" stroke-width="10" stroke-linecap="round"/>` +
      `<path d="M60 140H90V170" fill="none" stroke="${GOLD}" stroke-width="4"/>` + txt(170, 110, lab || 'right angle', { size: 20, w: 600, fill: '#6E4300' });
    return svg(300, 210, s);
  }
  function hoopsPic(a, b) {   // two sorting hoops, each with the shapes that go in it
    let s = '';
    [[a, 82], [b, 252]].forEach(([g, x]) => { s += `<ellipse cx="${x}" cy="128" rx="74" ry="86" fill="none" stroke="${MUTE}" stroke-width="3"/>` + txt(x, 22, g.title, { size: 18, w: 700 });
      g.items.forEach((it, k) => { const y = g.items.length > 1 ? 92 + k * 72 : 128, p = shapePts(it[0], it[1], x, y, 30);
        s += it[1] ? `<polygon points="${p.map(q => q.join(',')).join(' ')}" fill="#E8F0FB" stroke="${INK}" stroke-width="2.5"/>` : `<circle cx="${x}" cy="${y}" r="30" fill="#E8F0FB" stroke="${INK}" stroke-width="2.5"/>`; }); });
    return svg(334, 222, s);
  }
  T.push({ id: 'shapes-2d', match(t, ctx) {
    ctx = ctx || {};
    t = t.replace(/([a-z])([b-h]\) ?[a-z])/g, '$1; $2');   // "a) triangleb) square": split the options
    if (/°|degree|perimeter|\barea\b|\bcm\b|\bmm\b|\bm\b|symmetr|reflect|half|halves|quarter|fraction|equal parts|turn|rotat|clockwise|pattern|\b(cube|cuboid|cylinder|cone|sphere|pyramid|prism|face|faces|edge|edges)\b|\d\s*[+−×÷-]\s*\d|=|coordinate|translat|angle [a-z]\b|acute|obtuse|reflex|estimate/i.test(t)) return null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-').replace(/^(pk|k|g\d)-/, '');   // ids look like G2_Fractions_on_a_number_line
    if (/angle|perimeter|area|symmetr|fraction|half|quarter|turn|coordinat/i.test(lid) && !/shape|polygon|triangle|quadrilateral|parallel|perpendicular|right-angle/i.test(lid)) return null;
    if (!/^Shapes?/.test(t) && /\b3-?d\b|position|movement|direction|compose|decompos|combine|copy|pattern|partition|quarter|half|fraction|pictogram|graph|chart|perimeter|scale|similar|area|angles-in|reflection|symmetr|pie|square-num|cube-num|hundredth|pounds|dollar|quadrant|translat|ordinal|ratio|take-away|taken-away/i.test(lid)) return null;
    if (/\bparts?\b|shaded|\bfills?\b|no gaps|\b(color|colour) \d+|\b\d+ (circles|squares|triangles|rectangles)\b|\(\d+, ?\d+\)|number of squares|squares? (long|wide|tall|high)|what comes next|\bcount the (triangles|squares|rectangles|circles|shapes)\b|\bin the (hexagon|square|rectangle|shape|circle)|hundred square|square numbers?|small squares?|quadrant|\bsplit\b|\bQR\b|\$|¢|\bchange\b|\bbuys?\b|\bcosts?\b|\bcircles? \d+\b|squares (from|to|between)|\bratio\b|empty circles?|circle how many/i.test(t)) return null;
    const K = /^(K|PK)$/i.test(String(ctx.grade || (window.LESSON || {}).grade || ''));
    if (/\bwhy (this|it|the shape) is not an? /i.test(t)) return null;   // "Explain why this is not a triangle": the answer is about the card's picture
    // a shape to draw that is NOT a named one ("It is not a square or a rectangle", "a rectangle that is not a square"): the named one is not drawn
    const NEG = /\bnot (?:an? )?(\w+)(?:,? or (?:an? )?(\w+))?/gi, isDraw = /\b(draw|make)\b/i.test(t);
    const negW = isDraw ? [...t.matchAll(NEG)].flatMap(m => [m[1], m[2]]).filter(Boolean) : [], notN = SH.some(x => negW.some(w => x[2].test(w)));
    if (notN && /(?:^|\s)1\.\s.*\s2\.\s/.test(t)) return null;   // "1. Draw 2 quadrilaterals. 2. Draw 2 shapes that are not quadrilaterals"
    const tPos = notN ? t.replace(NEG, ' ') : t;
    const names = SH.filter(x => x[2].test(tPos)).sort((a, b) => tPos.search(a[2]) - tPos.search(b[2]));
    const nS = /\b(\d+) (straight )?sides\b/i.exec(t), bySides = !names.length && nS ? SH.find(x => x[1] === +nS[1] && x[0] !== 'square') : null;
    if (bySides) names.push(notN ? [bySides[0], bySides[1], null, true] : bySides);   // "It is not a square": draw a 4-sided shape, don't name one
    if (notN && !names.length) return null;   // "Draw a shape that is not a triangle": any other shape; no one shape to make
    const cardT = [(ctx.card || {}).tp || ''].concat((ctx.card || {}).make || [], (ctx.card || {}).see || []).join(' . ');
    const cn = !names.length ? /\b(?:count the (?:counters|straws|sides|dots|vertices)|stop at the dot|it has|has)\D{0,6}(\d+)\b|\b(\d+) (?:sides|vertices|corners)\b/i.exec(cardT) : null;
    const cnN = cn ? +(cn[1] || cn[2]) : 0, byCard = cnN >= 3 && cnN <= 10 ? SH.find(x => x[1] === cnN && !['square', 'rectangle', 'rhombus', 'parallelogram', 'trapezoid', 'kite'].includes(x[0])) : null;
    const plain = byCard ? [byCard[0], cnN, null, true] : null;   // [name, sides, -, unnamed]: draw it, don't name it
    const choose = names.length >= 2 && !/\bsort\b|\bgroup\b/i.test(t);   // a choice between names: don't give the answer away
    const gN = choose && names.every(x => x[1] === 4) ? new RegExp(`\\b(?:it is|it's|this is|so it is|is) an? (${names.map(x => x[0]).join('|')})\\b`, 'i').exec(cardT) : null;   // the guide names the shape on the card
    const ex = choose ? (names.every(x => x[1] === 4) ? (gN ? [gN[1].toLowerCase(), 4, null, true] : SH.find(x => x[0] === 'quadrilateral')) : null) : null;
    const nC = choose && nS ? SH.find(x => x[1] === +nS[1] && x[0] !== 'square') : null;   // "A shape has 6 sides. Circle: pentagon, hexagon, triangle": draw it, don't name it
    const one = choose ? (nC ? [nC[0], nC[1], null, true] : ex) : names[0] || plain || null, doubt = choose || /\bnot\b|true|false|tiny says|says|agree|explain|\?|is this|right\b/i.test(t);
    const sides = /\bsides?\b/i.test(t), verts = /\bvert(ex|ices)\b|\bcorners?\b/i.test(t), vw = /corner/i.test(t) || K ? 'corner' : 'vertex', vws = vw === 'corner' ? 'corners' : 'vertices';
    const drawFirst = /^\W*(draw|finish|complete)\b/i.test(t) && !/\bcount\b/i.test(t), par = /\bparallel\b/i.test(t), perp = /\bperpendicular\b/i.test(t), right = /right angle/i.test(t), sort = /\bsort\b|\bgroup\b/i.test(t), draw = /\bdraw\b|\bmake\b|geoboard|\bdots?\b|grid/i.test(t);
    if (!names.length && !(par || perp || (right && /shape|polygon|side/i.test(t)) || (sides || verts) && /shape|polygon/i.test(t))) return null;
    if (!names.length && !/shape|polygon|line|side/i.test(t) && !(par || perp)) return null;
    const make = [], see = [], nm = one && !one[3] ? one[0] : 'shape', n = one ? one[1] : 0, an = /^[aeiou]/.test(nm) ? 'an' : 'a';
    // the count is the answer ("How many sides?", "Count the sides of the hexagon.", a blank before "sides"): count it, don't say it
    const blankN = /(?:^|[.?!:]\s+|\b(?:has|have|and)\s+)(?:straight\s+)?(?:sides|vertices|corners)\b/i.test(t);
    const hideN = !nS && ((one && one[3]) || blankN || /how many|count the (?:\w+ )?(?:sides|vertices|corners)\b|_{2,}/i.test(t));   // "ShapeCount the sides": no word break before Count
    // what makes it that shape (K to G2 say square corners; G3+ say right angles when the lesson does)
    const GR = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), cw = /^G[3-5]$/.test(GR) && /right angle/i.test(t + ' ' + cardT) ? 'right angles' : 'square corners';
    const PROP = { square: `4 equal sides and 4 ${cw}`, rectangle: `4 sides and 4 ${cw}`, rhombus: '4 equal sides', parallelogram: '2 pairs of parallel sides', kite: '2 pairs of equal sides next to each other', trapezoid: '1 pair of parallel sides' };
    const shN = one ? one[0] : 'pentagon', P = (o) => () => shapePic(shN, one ? n : 5, o);
    const g1 = /^(G1)$/i.test(String(ctx.grade || (window.LESSON || {}).grade || '')), vw1 = vw === 'vertex' && g1 ? 'vertex (corner)' : vw;
    const pl = x => x === 'rhombus' ? 'rhombuses' : x + 's';
    if (par || perp) {
      if (par) make.push({ text: 'Lay 2 straws side by side. Does the gap stay the same all along?', pic: () => linesPic('par') });
      if (perp) make.push({ text: 'Make an L with 2 straws. Does a paper corner fit where they meet?', pic: () => linesPic('perp') });
      const lines = !names.length && /\blines?\b/i.test(t);
      if (lines) see.push({ text: par ? 'Look at the gap at each end of the lines. Is it the same?' : 'Look where the lines meet. Is it a right angle?', pic: () => linesPic(par ? 'par' : 'perp', par ? 'same?' : 'right angle?') });
      else { const sh = one && n ? shN : 'rectangle', sn = one && n ? n : 4;
        see.push({ text: `Look at each pair of sides.${par ? ' Mark parallel sides with arrows.' : ''}${perp ? ' Mark a right angle with a small square.' : ''}`, pic: () => shapePic(sh, sn, { par, right: perp }) }); }
    } else if (sort && names.length !== 1) {
      const A = names.length >= 2 ? names[0] : SH[1], B = names.length >= 2 ? names[1] : SH[3];
      const ttl = X => names.length >= 2 ? pl(X[0]) : X[1] ? `${X[1]} sides` : 'no sides';   // the problem's own words on the hoops
      make.push({ text: 'Count the sides of each paper shape with your finger.', pic: () => shapePic(A[0], A[1], { sides: !!A[1] }) },
        { text: 'Put shapes with the same number of sides together.', pic: () => hoopsPic({ title: ttl(A), items: [A.slice(0, 2), A.slice(0, 2)] }, { title: ttl(B), items: [B.slice(0, 2), B.slice(0, 2)] }) });
      see.push({ text: 'Draw 2 hoops. Draw each shape in its hoop.', pic: () => hoopsPic({ title: ttl(A), items: [A.slice(0, 2)] }, { title: ttl(B), items: [B.slice(0, 2)] }) });
    } else if (choose && ex) {
      make.push({ text: 'Fit a paper corner in each corner. Does it fit?', pic: P({ right: true }) },
        { text: 'Lay a ruler on each side. Which sides are the same length?', pic: P({ sticks: true, eq: true }) });
      see.push({ text: 'Mark each right angle with a small square.', pic: P({ right: true }) },
        { text: 'Mark equal sides with the same tick. Use the marks to name it.', pic: P({ right: true, ticks: true }) });
    } else if (one && !n) {
      make.push({ text: 'Run your finger around a paper circle. It is one curved line.', pic: P({ trace: true }) });
      see.push({ text: 'A circle has no straight sides and no corners.', pic: P(doubt ? {} : { label: 'circle' }) });
    } else if (right) {
      make.push({ text: 'Fold a paper corner to make a right angle.', pic: () => linesPic('perp') },
        { text: `Fit it in each corner of the ${nm}. Does it fit exactly?`, pic: P({ right: true }) });
      see.push({ text: 'Mark each right angle with a small square.', pic: P({ right: true }) });
    } else if (drawFirst || (draw && !verts && !sides)) {
      make.push({ text: `Make ${an} ${nm} on a geoboard with a rubber band.`, pic: P({ geo: true }) });
      const cnt = /sides/i.test(t) && /vertices|corners/i.test(t) ? `sides and the ${vws}` : verts ? vws : 'sides';
      see.push({ text: `Draw it with a ruler, dot to dot.${hideN ? ` Count the ${cnt}.` : one && !one[3] ? ` ${an[0].toUpperCase() + an.slice(1)} ${nm} has ${PROP[nm] || `${n} straight sides`}.` : one && nS ? ` It has ${n} straight sides.` : ''}`, pic: P({ geo: true, sides: !!one && !hideN }) });
    } else if (verts && !sides) {
      make.push({ text: `Make ${an} ${nm} with straws. Put a counter on each ${vw1}.`, pic: P({ sticks: true, mono: true, verts: true, nonum: true }) });
      see.push({ text: `Draw a dot on each ${vw}. Count the dots.${one && !hideN ? ` ${n} ${vws}.` : ''}`, pic: P({ verts: true }) });
    } else {
      make.push({ text: `Make ${an} ${nm} with ${one && !hideN ? n + ' ' : ''}straws, one for each side.`, pic: P({ sticks: true }) });
      if (verts) make.push({ text: `Put a counter on each ${vw1}.`, pic: P({ sticks: true, mono: true, verts: true, nonum: true }) });
      see.push({ text: `Number each side as you count it.${one && !hideN ? ` ${n} sides.` : ''}`, pic: P({ sides: true }) });
      if (one && !one[3] && !sides && !verts && !doubt) see.push({ text: `${PROP[nm] || `${n} straight sides`}: it is ${an} ${nm}.`, pic: P({ sides: true, label: nm, right: nm === 'square' || nm === 'rectangle', ticks: !!PROP[nm] && nm !== 'trapezoid' }) });
    }
    if (ctx.mode === 'quick') return { type: 'shapes-2d', make: [], see: see.slice(-1) };
    return { type: 'shapes-2d', make, see };
  } });

  /* ---------------------------------------------------------------- fraction-of-shape: equal parts, halves to tenths of a shape (name, shade, split, check equal, make 1 whole)
     Make it: a paper shape folded into equal parts, then shaded. See it: the shape split into equal parts, numbered, the shaded parts ticked.
     The parts and the shaded parts come from the card's own picture when it is one simple shape, else from the words. */
  const FW = { half: 2, halves: 2, third: 3, thirds: 3, fourth: 4, fourths: 4, quarter: 4, quarters: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, seventh: 7, sevenths: 7,
    eighth: 8, eighths: 8, ninth: 9, ninths: 9, tenth: 10, tenths: 10, twelfth: 12, twelfths: 12 };
  const NW = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, a: 1 };
  const FNAME = d => ({ 2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 7: 'sevenths', 8: 'eighths', 9: 'ninths', 10: 'tenths', 12: 'twelfths' })[d] || `${d}ths`;
  const SHADE = '#7FB3E0', GREEN = '#2E7D32';
  function cardParts(el) {   // {shape, d, n, equal, cols, rows} from the card's picture when it is one simple shape
    if (!el || !el.querySelectorAll) return null;
    let root = el;   // a You Do list row keeps its picture in the matching pop-up template
    if (el.matches && el.matches('.ylist > li')) { const sec = el.closest('section'), lis = [...el.parentElement.children].filter(x => x.tagName.toLowerCase() === 'li'), tp = sec ? [...sec.querySelectorAll('template.ypop')][lis.indexOf(el)] : null; if (tp && tp.content) root = tp.content; }
    const svgs = [...root.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer')));
    if (svgs.length !== 1 || svgs[0].querySelector('svg, text, image')) return null;
    const g = svgs[0], A = (x, k) => x.getAttribute(k), on = x => { const f = (A(x, 'fill') || '').toLowerCase(); return f && !/^(none|white|#fff|#ffffff|transparent)$/.test(f); };
    const stroked = x => A(x, 'stroke') && !/^(white|#fff|#ffffff|none)$/i.test(A(x, 'stroke')) && A(x, 'stroke-width') !== '0';
    const circ = [...g.querySelectorAll('circle')], lines = [...g.querySelectorAll('line')];
    const pieces = [...g.querySelectorAll('rect, polygon, path')].filter(x => !x.hasAttribute('data-whole') && (stroked(x) || (x.tagName.toLowerCase() === 'path' && circ.length === 1)) && !(x.tagName.toLowerCase() === 'rect' && /^none$/i.test(A(x, 'fill') || '')));
    if (circ.length === 1) {   // a circle cut by lines from its center, or pie slices
      const cx = A(circ[0], 'cx'), cy = A(circ[0], 'cy'), spokes = lines.filter(l => A(l, 'x1') === cx && A(l, 'y1') === cy).length;
      const sl = pieces.filter(x => x.tagName.toLowerCase() === 'path'), d = spokes >= 2 ? spokes : sl.length;
      if (d < 2 || pieces.some(x => x.tagName.toLowerCase() !== 'path')) return null;
      return { shape: 'circle', d, n: sl.filter(on).length, equal: true }; }
    if (circ.length || lines.length || pieces.length < 2 || pieces.length > 12) return null;
    const tags = new Set(pieces.map(x => x.tagName.toLowerCase())), n = pieces.filter(on).length, d = pieces.length;
    if (tags.size === 1 && tags.has('rect')) {
      const num = (x, k) => +A(x, k), xs = new Set(pieces.map(x => num(x, 'x'))), ys = new Set(pieces.map(x => num(x, 'y')));
      const ar = pieces.map(x => num(x, 'width') * num(x, 'height')), equal = Math.max(...ar) - Math.min(...ar) < 1;
      if (xs.size * ys.size !== d && !(ys.size === 1 || xs.size === 1)) return null;
      const cols = ys.size === 1 ? d : xs.size === 1 ? 1 : xs.size, rows = d / cols;
      const W = Math.max(...pieces.map(x => num(x, 'x') + num(x, 'width'))) - Math.min(...xs), H = Math.max(...pieces.map(x => num(x, 'y') + num(x, 'height'))) - Math.min(...ys);
      return { shape: rows > 1 || Math.abs(W - H) < 2 ? (Math.abs(W - H) < 2 ? 'square' : 'rectangle') : W > 2.2 * H ? 'bar' : 'rectangle', d, n, equal, cols, rows }; }
    if (tags.size === 1 && tags.has('polygon') && pieces.every(x => (A(x, 'points') || '').trim().split(/\s+/).length === 3) && (d === 2 || d === 4)) return { shape: 'triangle', d, n, equal: true };
    return null;
  }
  function fracPic(shape, d, n, o) {   // o: nums (number every part), ticks (tick the shaded parts), fold (dashed fold lines, no part lines), unshade, extra (more parts shaded lighter)
    o = o || {}; const W = 300, H = shape === 'bar' ? 130 : 230; let s = '';
    const fillK = k => k < n && !o.unshade ? SHADE : k < n + (o.extra || 0) ? '#CFE3F5' : '#fff';
    const rr = d >= 7 ? 10 : 14, ring = o.nums || o.rings;   // rings: empty circles for the student to number; nums: numbered
    const mark = (k, x, y) => (ring ? `<circle cx="${x}" cy="${y}" r="${rr}" fill="#fff" stroke="${GOLD}" stroke-width="2.5"/>` : '') + (o.nums ? txt(x, y + 1, k + 1, { size: d >= 7 ? 13 : 17, fill: '#6E4300' }) : '') +
      (o.ticks && k < n ? `<path d="M${x - 10} ${y + (ring ? rr + 15 : 0)}l7 8l14 -16" fill="none" stroke="#1B5E20" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>` : '');
    const edge = o.fold ? `stroke="${INK}" stroke-width="3" stroke-dasharray="9 6"` : `stroke="${INK}" stroke-width="3"`;
    if (shape === 'circle') { const cx = 150, cy = 115, r = 95;
      for (let k = 0; k < d; k++) { const a0 = -Math.PI / 2 + k * 2 * Math.PI / d, a1 = a0 + 2 * Math.PI / d, big = d === 1 ? 1 : 0;
        s += d === 1 ? `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fillK(k)}"/>` : `<path d="M${cx} ${cy}L${cx + r * Math.cos(a0)} ${cy + r * Math.sin(a0)}A${r} ${r} 0 ${big} 1 ${cx + r * Math.cos(a1)} ${cy + r * Math.sin(a1)}Z" fill="${fillK(k)}"/>`; }
      if (d > 1) for (let k = 0; k < d; k++) { const a = -Math.PI / 2 + k * 2 * Math.PI / d; s += `<line x1="${cx}" y1="${cy}" x2="${cx + r * Math.cos(a)}" y2="${cy + r * Math.sin(a)}" ${edge}/>`; }
      s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
      for (let k = 0; k < d; k++) { const a = -Math.PI / 2 + (k + .5) * 2 * Math.PI / d; s += mark(k, cx + r * .58 * Math.cos(a), cy + r * .58 * Math.sin(a)); }
      return svg(W, H, s); }
    if (shape === 'triangle' && d === 4) { const P = [[150, 18], [270, 212], [30, 212]], M = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], ab = M(P[0], P[1]), bc = M(P[1], P[2]), ca = M(P[2], P[0]);
      const tri = [[P[0], ab, ca], [ab, P[1], bc], [ca, bc, P[2]], [ab, bc, ca]], pt = q => q.map(z => z.join(' ')).join(' ');
      tri.forEach((q, k) => { s += `<polygon points="${pt(q)}" fill="${fillK(k)}"/>`; });
      s += `<polygon points="${pt([ab, bc, ca])}" fill="none" ${edge}/><polygon points="${pt(P)}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
      tri.forEach((q, k) => mark && (s += mark(k, (q[0][0] + q[1][0] + q[2][0]) / 3, (q[0][1] + q[1][1] + q[2][1]) / 3 + 6)));
      return svg(W, H, s); }
    if (shape === 'triangle' && d === 2) { s += `<path d="M150 18L270 212H150Z" fill="${fillK(1)}"/><path d="M150 18L30 212H150Z" fill="${fillK(0)}"/><path d="M150 18L270 212H30Z" fill="none" stroke="${INK}" stroke-width="3.5"/><line x1="150" y1="18" x2="150" y2="212" ${edge}/>` + mark(0, 112, 150) + mark(1, 188, 150);
      return svg(W, H, s); }
    let x0 = 20, y0 = 15, w = 260, h = shape === 'bar' ? (d > 8 ? 70 : 100) : shape === 'square' ? 200 : 150; if (shape === 'square') x0 = 50, w = 200; if (shape === 'rectangle') y0 = 40;
    const grid = o.cols && o.rows > 1 ? [o.cols, o.rows] : shape === 'square' && d === 4 ? [2, 2] : [d, 1], cw = w / grid[0], ch = h / grid[1];
    for (let k = 0; k < d; k++) { const i = k % grid[0], j = Math.floor(k / grid[0]); s += `<rect x="${x0 + i * cw}" y="${y0 + j * ch}" width="${cw}" height="${ch}" fill="${fillK(k)}"/>`; }
    for (let i = 1; i < grid[0]; i++) s += `<line x1="${x0 + i * cw}" y1="${y0}" x2="${x0 + i * cw}" y2="${y0 + h}" ${edge}/>`;
    for (let j = 1; j < grid[1]; j++) s += `<line x1="${x0}" y1="${y0 + j * ch}" x2="${x0 + w}" y2="${y0 + j * ch}" ${edge}/>`;
    s += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    for (let k = 0; k < d; k++) { const i = k % grid[0], j = Math.floor(k / grid[0]); s += mark(k, x0 + (i + .5) * cw, y0 + (j + .5) * ch - (o.ticks && ring ? 14 : 0)); }
    return svg(W, shape === 'rectangle' ? 230 : H, s);
  }
  function eqPic() {   // equal parts match when one is laid on the other; unequal parts do not
    let s = `<rect x="15" y="40" width="60" height="110" fill="${SHADE}" stroke="${INK}" stroke-width="3"/><rect x="75" y="40" width="60" height="110" fill="#fff" stroke="${INK}" stroke-width="3"/>` +
      `<path d="M50 175l8 9l16 -18" fill="none" stroke="${GREEN}" stroke-width="5" stroke-linecap="round"/>` + txt(75, 24, 'same size', { size: 17 });
    s += `<rect x="165" y="40" width="35" height="110" fill="${SHADE}" stroke="${INK}" stroke-width="3"/><rect x="200" y="40" width="85" height="110" fill="#fff" stroke="${INK}" stroke-width="3"/>` +
      `<path d="M215 168l18 18M233 168l-18 18" stroke="${RED}" stroke-width="5" stroke-linecap="round"/>` + txt(225, 24, 'not the same size', { size: 17 });
    return svg(300, 200, s);
  }
  T.push({ id: 'fraction-of-shape', match(t, ctx) {
    ctx = ctx || {};
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-').replace(/^(pk|k|g\d)-/, ''), review = /^Fractions/.test(t);   // a "Fractions" warm-up in another unit is still a shape fraction
    if (/quantit|of-a-set|set-of|amount|number-line|decimal|percent|place-value|tenths|hundredths|thousandths|measure|scale|capacit|mass|length|ratio|pie-chart|count-in-fractions|area-of|improper|mixed|symmetr|money|multiply|divide|parts-and-whole|equivalen|simplif/i.test(lid)) return null;
    if (!review && /time|clock|past|o-clock|turn|angle|minutes/i.test(lid)) return null;
    if (!review && /(^|-)(compose|recompose)(-|$)|^sort-|read-and-write|numbers-to|estimate-area/i.test(lid)) return null;   // half circles that make a shape, sorting, place value, area: not a fraction of a shape
    if (/[+−×÷<>%=]|\d\s*-\s*\d|\bof \d+\b(?! (equal )?parts)|\d+ (cubes|counters|apples|sweets|stars|balls|children|cars|pens|beads|dots|sticks|grapes|strawberries|cookies|people)|plates?|share|groups?|o'clock|past|minutes?|hours?|clock|turn|number line|decimal|\d\.\d|percent|hundred square|hundredths?|equivalent|simplif|same amount|greater|smaller|larger|less than|more than|compare|order|symmetr|other half|mirror|whole is \d|parts? (is|are) \d|\bcm\b|\bmm\b|inch|squares? in each|count the squares|\badd(s|ed|ing)?\b|\bsum\b|subtract|take away|non-unit|unit fraction|count (on|back|in)|missing fraction|\bintervals?\b|is equal to|lit(er|re)s?\b|\bjugs?\b|\bml\b|\bkg\b|\bweigh|split (each|every)|each (half|third|fourth|part) into|circle all the ones|\bpoint\b|\bscale\b|who .* more|is left|\beats?\b|\bate\b|how much more|\bcovers?\b|draw the whole|mistake|can only|is not a fraction|\$/i.test(t.replace(/= ?1 whole/gi, ''))) return null;
    const FK = Object.keys(FW).join('|'), frWord = new RegExp(`\\b(${FK})\\b`, 'i');
    if (!/shad|colou?r|equal parts|\bparts?\b|\d+\/\d+|frac|split|\bcut\b|\bfold/i.test(t) && !frWord.test(t)) return null;
    if (!/shad|colou?r|shape|circle|square|rectangle|triangle|\bbar\b|strip|pizza|cake|sandwich|paper|parts?\b|split|\bcut\b|\bfold|whole/i.test(t)) return null;
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), young = /^(PK|K|G1)$/.test(G), big = /^(G3|G4|G5)$/.test(G);
    // the fraction in the words; never from a list of answer choices
    const opts = /\b[a-d]\)|(^|[\s.a-z])[A-D]\.\s|\bor\b[^.?]*\b(half|halves|third|thirds|fourth|fourths)\b|halves, thirds/.test(t);
    const fr = [...t.matchAll(/(\d+)\/(\d+)/g)].map(m => [+m[1], +m[2]]);
    const fw = opts ? [] : [...t.matchAll(new RegExp(`\\b(one|two|three|four|five|six|seven|eight|nine|ten|a|\\d+)\\s+(${FK})\\b`, 'gi'))].map(m => [NW[m[1].toLowerCase()] || +m[1], FW[m[2].toLowerCase()]]);
    const nOf = /\b(\d+|one|two|three|four|five|six|seven|eight|nine) of (?:the )?(\d+) (?:equal )?parts\b/i.exec(t);
    const intoN = /\binto (\d+|two|three|four|five|six|eight|ten) (?:equal )?parts\b/i.exec(t) || (!opts && /\binto (halves|thirds|fourths|quarters|fifths|sixths|eighths|tenths)\b/i.exec(t));
    const eqN = /\b(\d+) equal parts\b/i.exec(t), shN = /\b(\d+) (?:parts? )?(?:are|is) shaded\b/i.exec(t), half = !opts && /\b(in half|half of|one half|a half)\b/i.test(t);
    const nv = x => +x || NW[String(x).toLowerCase()] || FW[String(x).toLowerCase()] || 0;
    let tf = fr.length === 1 && !opts ? fr[0] : fw.length === 1 ? fw[0] : nOf ? [nv(nOf[1]), +nOf[2]] : intoN ? [0, nv(intoN[1])] : eqN ? [shN ? +shN[1] : 0, +eqN[1]] : half && !fw.length ? [1, 2] : null;
    if (!tf && !opts && /\bhalf\b/i.test(t) && !/halves|thirds|fourths|quarters/i.test(t)) tf = [1, 2];
    const cp = cardParts(ctx.el);
    const asf = ctx.el && ctx.el.querySelectorAll ? [...ctx.el.querySelectorAll('.answer .sfrac')] : [], af = asf.length === 1 ? [+asf[0].querySelector('.fn').textContent, +asf[0].querySelector('.fd').textContent] : null;
    const t0 = t.replace(/^\W*(\d\.\s*)?/, ''), yn = /\b(yes|no|true|false)\W*$|circle (yes|true)|\bequal\W+(not equal|unequal)/i.test(t);
    const kind = /^(shade|colou?r|split|draw|fold|cut)/i.test(t0) ? (/^(shade|colou?r)/i.test(t0) ? (/shade more|make (1|one) whole/i.test(t) ? 'whole' : 'shade') : 'split')
      : /how many (equal )?parts|how many (halves|thirds|fourths|quarters)|halves, thirds/i.test(t) && !yn ? 'parts'
      : /shade more|make (1|one) whole|all the parts are shaded|= ?1 whole/i.test(t) ? 'whole'
      : yn || /are (the |they |all the )?(\d+ |two |three |four )?parts equal|equal or (not|unequal)|\bunequal\b|not equal|parts? (that are|are) equal|\bequal parts\?|split into (halves|thirds|fourths)\?|\bis (it )?(one|a|an|\d+) (half|third|fourth|quarter|fifth|sixth|eighth|tenth)|\b(show|shows) (one|a|three|two|\d+)|cut in half\?|\bsays\b|\bright\?|which (shape|circle|square|rectangle|bar)s?|circle (all )?the (shape|bar|square|circle|rectangle|cake|pizza)s?/i.test(t) ? 'check'
      : /shaded|how much|what fraction|which fraction|write the fraction|what is it called|out of/i.test(t) ? 'name' : '';
    if (!kind) return null;
    if (kind === 'split' && /not equal|unequal/i.test(t)) return null;   // drawing parts that are NOT equal: no folding model
    let d = 0, n = 0;
    if (kind === 'shade' || kind === 'split' || kind === 'whole') { if (tf) [n, d] = tf; if (cp && (!d || cp.d === d)) { d = cp.d; if (kind === 'whole') n = cp.n; } if (kind === 'whole' && !n && tf) n = tf[0]; if (/all the parts are shaded/i.test(t)) n = d; }
    else if (cp) { d = cp.d; n = cp.n; } else if (af) [n, d] = af; else if (kind !== 'check' && !opts && tf) [n, d] = tf;
    if (!d && (kind === 'name' || kind === 'parts')) { const pw = /\b(?:shaded|the) (halves|thirds|fourths|quarters|fifths|sixths|eighths|tenths)\b/i.exec(t); if (pw) d = FW[pw[1].toLowerCase()]; }
    if (kind !== 'check' && (d < 2 || d > 12)) return null;
    if ((kind === 'name' || kind === 'parts') && !cp && !af) return null;   // the card's picture is the only source for what is shaded
    if (n > d) return null;
    // the shape: the card's words first ("Circle" as a verb does not count), then its picture
    const tw = t.replace(/(^|[.!?:★]\s*)circle\b/gi, '$1').replace(/\bcircle (yes|no|true|false|it|the|all|a|one|which|your|equal|not)\b/gi, '');
    const said = (/\bcircles?\b|pizza|cake|\bpie\b/i.test(tw) && 'circle') || (/\bsquare\b/i.test(tw) && 'square') || (/\brectangle\b|sandwich|chocolate/i.test(tw) && 'rectangle') || (/\btriangle\b/i.test(tw) && 'triangle') || (/\bbar\b|\bstrip\b/i.test(tw) && 'bar') || '';
    const sw = said || (cp && cp.shape) || '';
    const shp = !sw ? '' : sw === 'triangle' && d !== 2 && d !== 4 ? 'bar' : sw, go = cp && cp.rows > 1 && cp.d === d && (!said || said === cp.shape) ? { cols: cp.cols, rows: cp.rows } : {};
    const word = shp ? { circle: 'circle', square: 'square', rectangle: 'rectangle', triangle: 'triangle', bar: 'strip' }[shp] : '';
    const paper = word ? `a paper ${word}` : 'a paper copy of the shape', canFold = shp && shp !== 'circle' ? [2, 4, 8].includes(d) : [2, 4, 8].includes(d) && shp === 'circle';
    const pic = o => shp ? () => fracPic(shp, d, n, Object.assign({}, go, o)) : undefined;
    const verb = /colou?r/i.test(t) && !/shad/i.test(t) ? 'Color' : 'Shade', vl = verb.toLowerCase();
    const one = { 2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 8: 'eighth', 10: 'tenth' };
    const make = [], see = [];
    const foldTo = dd => canFold || !word ? `Fold ${paper} ${dd === 2 ? 'in half' : `into ${dd} equal parts`}. Match the edges.` : `Use ${paper} marked in ${dd} equal parts.`;
    if (kind === 'check') {
      make.push({ text: 'Cut out the parts from a paper copy. Put one part on top of another. Do they match?', pic: () => eqPic() });
      const fr2 = /half|halves|third|fourth|quarter|fifth|sixth|eighth|tenth|\d\/\d/i.test(t);
      if (/\barea\b/i.test(t)) see.push({ text: 'Count the small squares in each part. Equal parts have the same number of squares.' });
      else if (!/\b(not|un)equal\b|equal or/i.test(t) && tf && tf[1] >= 2 && tf[1] <= 12 && tf[0] >= 1 && tf[0] <= tf[1] && (tf[0] > 1 || one[tf[1]])) { const [tn, td] = tf, nm = tn === 1 ? `1 ${one[td]}` : `${tn} ${FNAME(td)}`, sh = shp && !(shp === 'triangle' && td !== 2 && td !== 4) ? shp : 'bar';
        see.push({ text: `${nm} ${tn === 1 ? 'looks' : 'look'} like this: ${td} equal parts, ${tn} shaded. Does the shape on the card match?`, pic: () => fracPic(sh, td, tn, { nums: true, ticks: true }) }); }
      else see.push({ text: `Number the parts. Are they all the same size?${fr2 ? ' A fraction needs equal parts.' : ''}` });
    } else if (kind === 'split') {
      make.push({ text: foldTo(d), pic: shp ? () => fracPic(shp, d, 0, Object.assign({ fold: true }, go)) : undefined });
      see.push({ text: `Draw a line on ${d === 2 ? 'the fold' : 'each fold'}. Check: ${d} equal parts.`, pic: shp ? () => fracPic(shp, d, 0, Object.assign({ nums: true }, go)) : undefined });
      if (n && /shad|colou?r/i.test(t)) see.push({ text: `${verb} ${n} of the ${d} parts.`, pic: pic({}) });
    } else if (kind === 'shade') {
      if (!n) return null;
      make.push({ text: `${canFold || !word ? `Fold ${paper} into ${d} equal parts.` : `Use ${paper} marked in ${d} equal parts.`} ${verb} ${n}.`, pic: pic({ fold: canFold }) });
      see.push({ text: `${d} equal parts are ${FNAME(d)}. ${verb} ${n} of them${n > 1 ? `, counting 1 to ${n}` : ''}.`, pic: pic({ nums: true, ticks: true }) });
    } else if (kind === 'whole') {
      make.push({ text: `${canFold || !word ? `Fold ${paper} into equal parts.` : `Use ${paper} marked in equal parts.`} ${verb} every part.`, pic: shp ? () => fracPic(shp, d, d, Object.assign({ fold: canFold }, go)) : undefined });
      if (n && n < d) see.push({ text: `Count the parts that are not ${vl === 'color' ? 'colored' : 'shaded'}. ${verb} them to make 1 whole.`, pic: shp ? () => fracPic(shp, d, n, Object.assign({ rings: true, extra: d - n }, go)) : undefined });
      else see.push({ text: `All the parts ${vl === 'color' ? 'colored' : 'shaded'} is 1 whole.`, pic: shp ? () => fracPic(shp, d, d, Object.assign({ rings: true }, go)) : undefined });
    } else {   // name the fraction, or count the parts: the numbers are the answer, so no step or picture says them
      const notSh = /not shaded|unshaded|not colou?red/i.test(t);
      make.push({ text: `${canFold ? `Fold ${paper} into equal parts, like the card.` : `Use fraction pieces to build the shape on the card.`}${kind === 'name' ? ` ${verb} the same parts.` : ''}`, pic: pic({ fold: canFold, rings: false }) });
      see.push({ text: 'Count the equal parts. Write a number in each ring as you count.', pic: pic({ rings: true }) });
      if (kind === 'name') { const chk = notSh ? 'Put a check on each part that is NOT shaded. Count the checks.' : 'Put a check on each shaded part. Count the checks.';
        if (young) see.push({ text: chk });
        else if (big) { see.push({ text: chk }); see.push({ text: `Top number (numerator): the ${notSh ? 'parts not shaded' : 'shaded parts'}. Bottom number (denominator): all the equal parts.` }); }
        else see.push({ text: `${chk} ${notSh ? 'Parts not shaded' : 'Shaded parts'} go on top, all the equal parts below.` }); }
      else if (notSh) see.push({ text: 'Put a check on each part that is NOT shaded. Count the checks.' });   // "How many thirds are not shaded?"
    }
    if (ctx.mode === 'quick') return { type: 'fraction-of-shape', make: [], see: see.slice(-1) };
    return { type: 'fraction-of-shape', make, see };
  } });
  /* ---------------------------------------------------------------- add-sub-one-place: 1, 10, 100, 1,000 more or less; add or subtract 1s, 10s, 100s, 1,000s
     Make it: cubes (K, to 20), base ten (K-G1, and G2 when the card says base 10), else place value counters at any size:
     make the start number, then add or take away counters in ONE column (exchange when a column goes past 9 or runs out).
     See it: a number line with the jumps (the end box empty), then the place value chart with the changing column shaded.
     No step and no picture says the answer number. */
  const PLC = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands'];
  const PL1 = ['one', 'ten', 'hundred', 'thousand', 'ten thousand', 'hundred thousand'];
  const PHD = ['O', 'T', 'H', 'Th', 'TTh', 'HTh'];
  const PCOL = ['#d62828', '#C98A00', '#2E7D32', '#1565C0', '#6A1B9A', '#00838F'];
  const PBG = ['#FDECEC', '#FFF6DA', '#E7F4E8', '#E8F0FB', '#F3E8F8', '#E0F4F5'];
  const dgt = (v, n) => Array.from({ length: n }, (_, k) => Math.floor(v / 10 ** k) % 10);
  const ndig = v => Math.max(1, String(Math.abs(v)).length);
  const onePlace = v => { v = Math.abs(v); if (!v) return null; const k = ndig(v) - 1, m = v / 10 ** k; return Number.isInteger(m) && m >= 1 && m <= 9 ? { k, m } : null; };
  const pnum = s => +String(s).replace(/,/g, '');
  // the column counts after an exchange for take away: borrow from the next column that has one; returns {d, ex: [places that gave 1]}
  function borrow(a, k, m, n) {
    const d = dgt(a, n), ex = []; if (d[k] >= m) return { d, ex };
    let j = k + 1; while (j < n && !d[j]) j++; if (j >= n) return null;
    for (let i = j; i > k; i--) { d[i] -= 1; d[i - 1] += 10; ex.push(i); }
    return { d, ex };
  }
  // the place value chart with counters (or base ten blocks): cnt[k] items in column k; o.add {k, m}: the last m are new (gold ring);
  // o.gone {k, m}: the last m crossed out; o.ring k: a dashed ring round 10 items, with an arrow to the next column; o.gave [places]: "1 exchanged"
  function pvPic(cnt, o) {
    o = o || {}; const n = cnt.length, blk = !!o.blocks;
    const cw0 = n >= 5 ? 50 : 38, L = k => blk ? (k === 0 ? { w: 30, h: 30, c: 2 } : k === 1 ? { w: 20, h: 104, c: 5 } : { w: 44, h: 44, c: 2 }) : { w: cw0, h: cw0, c: 2 };
    const bw = k => { const l = L(k); return l.c * l.w; }, bh = k => { const l = L(k); return Math.ceil(10 / l.c) * l.h; };
    const ncol = k => Math.max(1, Math.ceil(cnt[k] / 10)), CW = k => Math.max(112, ncol(k) * (bw(k) + 14) + 18);
    const rowsH = k => { const l = L(k), r = Math.min(Math.ceil(Math.min(cnt[k], 10) / l.c), Math.ceil(10 / l.c)); return Math.max(r, 1) * l.h; };
    const lab = o.add || o.gone || (o.gave && o.gave.length), top = 46, inner = Math.max(...cnt.map((_, k) => rowsH(k))) + 22 + (lab ? 30 : 0), H = top + inner + (o.ring != null ? 40 : 8);
    const xs = []; let x = 10; for (let k = n - 1; k >= 0; k--) { xs[k] = x; x += CW(k); } const W = x + 10;
    let s = defs;
    for (let k = n - 1; k >= 0; k--) {
      const x0 = xs[k], w = CW(k), l = L(k);
      s += `<rect x="${x0}" y="${top}" width="${w}" height="${inner}" fill="${o.shade === k ? '#FFF3C4' : '#fff'}" stroke="${INK}" stroke-width="2"/>` +
        `<rect x="${x0}" y="${top - 38}" width="${w}" height="38" fill="${PBG[k]}" stroke="${INK}" stroke-width="2"/>` + txt(x0 + w / 2, top - 18, PHD[k], { size: 22, fill: PCOL[k] });
      const nb = ncol(k), gx = x0 + (w - (nb * bw(k) + (nb - 1) * 14)) / 2;
      for (let i = 0; i < cnt[k]; i++) {
        const b = Math.floor(i / 10), j = i % 10, cx = gx + b * (bw(k) + 14) + (j % l.c) * l.w, cy = top + 12 + Math.floor(j / l.c) * l.h;
        const isNew = o.add && o.add.k === k && i >= cnt[k] - o.add.m, gone = o.gone && o.gone.k === k && i >= cnt[k] - o.gone.m;
        const fill = gone ? '#fff' : blk ? '#7FB2E5' : PCOL[k], st = gone ? MUTE : isNew ? GOLD : INK, sw = isNew ? 4 : 1.6, dash = gone ? 'stroke-dasharray="4 3"' : '';
        if (blk) {
          if (k === 0) s += `<rect x="${cx + 2}" y="${cy + 2}" width="${l.w - 4}" height="${l.h - 4}" fill="${fill}" stroke="${st}" stroke-width="${sw}" ${dash}/>`;
          else if (k === 1) { s += `<rect x="${cx + 2}" y="${cy + 2}" width="${l.w - 4}" height="${l.h - 4}" fill="${fill}" stroke="${st}" stroke-width="${sw}" ${dash}/>`;
            for (let c = 1; c < 10; c++) s += `<line x1="${cx + 2}" x2="${cx + l.w - 2}" y1="${cy + 2 + c * (l.h - 4) / 10}" y2="${cy + 2 + c * (l.h - 4) / 10}" stroke="${gone ? MUTE : '#0D3C78'}" stroke-width="0.8"/>`; }
          else { s += `<rect x="${cx + 2}" y="${cy + 2}" width="${l.w - 4}" height="${l.h - 4}" fill="${fill}" stroke="${st}" stroke-width="${sw}" ${dash}/>`;
            for (let c = 1; c < 10; c++) s += `<path d="M${cx + 2 + c * 4} ${cy + 2}V${cy + l.h - 2}M${cx + 2} ${cy + 2 + c * 4}H${cx + l.w - 2}" stroke="${gone ? MUTE : '#0D3C78'}" stroke-width="0.6"/>`; }
        } else {
          const r = l.w / 2 - 3, lab = fmt(10 ** k), fs = lab.length <= 2 ? 15 : lab.length <= 3 ? 12 : lab.length <= 5 ? (n >= 5 ? 12 : 9) : 10;
          s += `<circle cx="${cx + l.w / 2}" cy="${cy + l.h / 2}" r="${r}" fill="${fill}" stroke="${st}" stroke-width="${sw}" ${dash}/>` + (gone ? '' : txt(cx + l.w / 2, cy + l.h / 2 + 1, lab, { size: fs, fill: '#fff' }));
        }
        if (gone) s += `<path d="M${cx + 4} ${cy + 4}L${cx + l.w - 4} ${cy + l.h - 4}M${cx + l.w - 4} ${cy + 4}L${cx + 4} ${cy + l.h - 4}" stroke="${GOLD}" stroke-width="4" stroke-linecap="round"/>`;
      }
      if (o.add && o.add.k === k) s += txt(x0 + w / 2, top + inner - 14, `${o.add.m} more`, { size: 18, fill: '#6E4300' });
      if (o.gone && o.gone.k === k) s += txt(x0 + w / 2, top + inner - 14, `take ${o.gone.m}`, { size: 18, fill: '#6E4300' });
      if (o.gave && o.gave.includes(k)) s += txt(x0 + w / 2, top + inner - 14, '1 exchanged', { size: 15, fill: '#6E4300' });
      if (o.ring === k && cnt[k] >= 10) { const bx = gx - 6, by = top + 6, rw = bw(k) + 12, rh = bh(k) + 12;
        s += `<rect x="${bx}" y="${by}" width="${rw}" height="${rh}" rx="10" fill="none" stroke="${GOLD}" stroke-width="3.5" stroke-dasharray="8 5"/>`;
        if (k + 1 < n) { const tx = xs[k + 1] + CW(k + 1) / 2; s += `<path d="M${bx + 10} ${by + rh}Q${(bx + tx) / 2} ${H - 4} ${tx} ${top + inner - 30}" fill="none" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>` + txt((bx + tx) / 2, H - 14, '10 → 1', { size: 17, fill: '#6E4300' }); } }
    }
    return svg(W, H, s);
  }
  // cubes in a train (K, up to 20): a cubes, o.add new ones ringed gold, o.gone the last crossed out
  function cubesPic(a, o) {
    o = o || {}; const rd = !!o.round, tot = a + (o.add || 0), c = 40, per = 10, rows = Math.ceil(Math.max(tot, 1) / per), W = Math.min(tot, per) * c + 40, H = rows * (c + 14) + 30; let s = '';
    for (let i = 0; i < tot; i++) { const x = 20 + (i % per) * c, y = 18 + Math.floor(i / per) * (c + 14), nw = i >= a, gone = o.gone && i >= tot - o.gone;
      s += `<rect x="${x}" y="${y}" width="${c - 4}" height="${c - 4}" rx="${rd ? (c - 4) / 2 : 3}" fill="${gone ? '#fff' : nw ? '#F2B705' : '#4F8AD6'}" stroke="${gone ? MUTE : nw ? GOLD : INK}" stroke-width="${nw ? 4 : 1.8}" ${gone ? 'stroke-dasharray="4 3"' : ''}/>`;
      if (gone) s += `<path d="M${x + 7} ${y + 7}L${x + c - 11} ${y + c - 11}M${x + c - 11} ${y + 7}L${x + 7} ${y + c - 11}" stroke="${GOLD}" stroke-width="4" stroke-linecap="round"/>`; }
    return svg(Math.max(W, 200), H, s);
  }
  // a number track (K): the start in a red box, the end box empty, a jump to each next box
  function kTrackPic(a, ds, o) {
    o = o || {}; ds = [].concat(ds); const ends = ds.map(d => a + d), lo = Math.max(0, Math.min(a, ...ends) - 2), hi = Math.max(a, ...ends) + 2, n = hi - lo + 1, bw = Math.max(80, fmt(hi).length * 16 + 22), W = n * bw + 40, Y = 96;
    let s = defs;
    for (let v = lo; v <= hi; v++) { const x = 20 + (v - lo) * bw, st = v === a, en = ends.includes(v);
      s += `<rect x="${x}" y="${Y}" width="${bw}" height="58" fill="${st ? '#FDECEC' : '#fff'}" stroke="${st ? RED : en ? GOLD : INK}" stroke-width="${st || en ? 4 : 2.2}"/>`;
      if (o.counter === v) s += `<circle cx="${x + bw / 2}" cy="${Y + 29}" r="24" fill="${BLUE}" stroke="${INK}" stroke-width="2"/>`;
      if (!en) s += txt(x + bw / 2, Y + 30, v, { size: 26, w: st ? 800 : 600, fill: o.counter === v ? '#fff' : st ? RED : INK }); }
    if (o.still) return svg(W, 176, s);
    ds.forEach(d => { const b = a + d, sg = Math.sign(d); for (let v = a; v !== b; v += sg) { const xa = 20 + (v - lo) * bw + bw / 2, xb = xa + sg * bw;
      s += `<path d="M${xa} ${Y - 4}Q${(xa + xb) / 2} ${Y - 60} ${xb} ${Y - 6}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>` + txt((xa + xb) / 2, Y - 52, sg > 0 ? '+1' : '−1', { size: 22, fill: '#6E4300' }); } });
    return svg(W, 176, s);
  }
  // a number line from a with jumps; legs: [[d1, d2 ...], ...] each from a; the end of each leg is an empty box (the answer)
  function jumpLinePic(a, legs, o) {
    o = o || {}; const pts = [a]; legs.forEach(g => { let v = a; g.forEach(d => { v += d; pts.push(v); }); });
    const bw0 = Math.max(64, fmt(Math.max(...pts)).length * 15 + 20), lo = Math.min(...pts), hi = Math.max(...pts), W = 600, x0 = Math.max(70, bw0 / 2 + 46), x1 = W - x0, X = v => hi === lo ? (x0 + x1) / 2 : x0 + (v - lo) / (hi - lo) * (x1 - x0), Y = 160;
    const bwid = Math.max(64, fmt(hi).length * 15 + 20);
    let s = defs + `<line x1="${x0 - 40}" x2="${x1 + 40}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    s += `<path d="M${x0 - 40} ${Y}l10 -8M${x0 - 40} ${Y}l10 8M${x1 + 40} ${Y}l-10 -8M${x1 + 40} ${Y}l-10 8" stroke="${INK}" stroke-width="3"/>`;
    legs.forEach(g => { let v = a; g.forEach((d, i) => { const b = v + d, xa = X(v), xb = X(b), mx = (xa + xb) / 2, h = 30 + Math.min(60, Math.abs(xb - xa) * .35), lab = (d > 0 ? '+' : '−') + fmt(Math.abs(d));
      s += `<line x1="${xb}" x2="${xb}" y1="${Y - 10}" y2="${Y + 10}" stroke="${INK}" stroke-width="2.4"/>`;
      s += `<path d="M${xa} ${Y - 6}Q${mx} ${Y - 6 - h * 2} ${xb} ${Y - 6}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`;
      const lw = lab.length * 11 + 16; if (Math.abs(xb - xa) >= lw - 6 || g.length <= 3) s += `<rect x="${mx - lw / 2}" y="${Y - 6 - h - 28}" width="${lw}" height="26" rx="7" fill="#FFE08A" stroke="${GOLD}" stroke-width="2"/>` + txt(mx, Y - 6 - h - 15, lab, { size: 17, fill: '#6E4300' });
      if (i < g.length - 1 && o.mid && o.mid.includes(b)) s += txt(xb, Y + 34, fmt(b), { size: 20, w: 600, fill: '#5F6B7A' });
      v = b; if (i === g.length - 1) s += `<rect x="${xb - bwid / 2}" y="${Y + 18}" width="${bwid}" height="40" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>`; }); });
    if (legs.length === 1 && legs[0].length > 3 && legs[0].every(d => d === legs[0][0])) { const g = legs[0], mx = (X(a) + X(a + g.reduce((p, q) => p + q, 0))) / 2, lab = `${g.length} jumps of ${(g[0] > 0 ? '+' : '−') + fmt(Math.abs(g[0]))}`;
      s += txt(mx, 24, lab, { size: 20, fill: '#6E4300' }); }
    s += `<line x1="${X(a)}" x2="${X(a)}" y1="${Y - 12}" y2="${Y + 12}" stroke="${INK}" stroke-width="3"/>` + box(X(a), Y + 38, fmt(a), RED, 22);
    return svg(W, 244, s);
  }
  // the digits of a in a place value chart: column k shaded, the change written under it (+2 or −3); o.too: the next column dashed (it changes too)
  function digitsPic(a, n, k, ch, o) {
    o = o || {}; const cw = 110, W = n * cw + 40, d = dgt(a, n); let s = '';
    for (let i = n - 1, c = 0; i >= 0; i--, c++) { const x = 20 + c * cw, on = i === k, too = o.too && o.too.includes(i);
      s += `<rect x="${x}" y="14" width="${cw}" height="40" fill="${PBG[i]}" stroke="${INK}" stroke-width="2"/>` + txt(x + cw / 2, 35, PHD[i], { size: 22, fill: PCOL[i] });
      s += `<rect x="${x}" y="54" width="${cw}" height="70" fill="${on ? '#FFE08A' : too ? '#FFF6DA' : '#fff'}" stroke="${on ? GOLD : INK}" stroke-width="${on ? 4 : 2}" ${too ? 'stroke-dasharray="7 5"' : ''}/>` + txt(x + cw / 2, 90, d[i], { size: 40, w: 800, fill: on ? '#6E4300' : INK });
      if (on) s += txt(x + cw / 2, 152, ch, { size: 28, w: 800, fill: '#6E4300' }); }
    return svg(Math.max(W, 220), 176, s);
  }
  const ASP_CORE = /^(1-more|1-less|1-more-and-1-less|1-more-1-less|add-or-subtract-1-or-2|10-more-10-less|add-and-subtract-1s|add-and-subtract-10s|add-and-subtract-100s|find-1-10-or-100-more-or-less|add-10s-across-a-100|subtract-10s-across-a-100|add-and-subtract-1s-10s-100s-and-1000s|find-1-10-100-1000-more-or-less|10-100-1000-10000-100000-more-or-less)$/;
  T.push({ id: 'add-sub-one-place', match(t, ctx) {
    ctx = ctx || {}; const card = ctx.card || {};
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-').replace(/^(pk|k|g\d)-/, ''), core = ASP_CORE.test(lid);
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), K = G === 'K', young = /^(K|G1)$/.test(G);
    if (/[×÷%°<>]|\d\s*\/\s*\d|\d\.\d|fraction|decimal|negative|round|estimate/i.test(t)) return null;
    if (!core && (/\b(dh|dirhams?|riyals?|QR|dollars?|cents?|pounds?|minutes?|hours?|seconds?|days?|cm|mm|m|km|kg|g|ml|l|liters?|litres?|meters?|metres?|grams?|degrees?)\b|[$¢£]/i.test(t) ||
      /negative|fraction|decimal|money|dollar|time|clock|length|mass|capacit|volume|angle|coordinat|translation|measure|temperature/i.test(lid))) return null;
    const N = '(\\d{1,3}(?:,\\d{3})+|\\d+)';
    if (/(^|[^\d,])\d{5,}/.test(t)) return null;   // run-together numbers (a list printed with no gaps)
    const ops = [], push = (a, d, why, sw) => { if (a < 0 || a > 999999 || a + d < 0 || ops.some(o => o.a === a && o.d === d)) return; const p = onePlace(d); if (!p) return; ops.push({ a, d, k: p.k, m: p.m, why, sw: !!sw }); };
    // "10 more than 32", "1,000, 100, 10 and 1 more and less than 3,615", "10 less and 10 more than 32"
    const ML = new RegExp(`\\b(${N}(?:,? (?:and )?${N})*) (more|less)(?: and (?:${N} )?(more|less))? than ${N}(?![\\d,]*\\d)`, 'g');
    for (const mm of t.matchAll(ML)) { const all = [...mm[1].matchAll(new RegExp(N, 'g'))].map(x => pnum(x[1])), x = pnum(mm[mm.length - 1]), dirs = [mm[mm.length - 4], mm[mm.length - 2]].filter(Boolean);
      const both = new RegExp(`${N} (more|less) and ${N} (more|less) than`).exec(mm[0]);
      if (both) { push(x, (both[2] === 'more' ? 1 : -1) * pnum(both[1]), 'ml'); push(x, (both[4] === 'more' ? 1 : -1) * pnum(both[3]), 'ml'); continue; }
      dirs.forEach(dr => all.forEach(v => push(x, (dr === 'more' ? 1 : -1) * v, 'ml'))); }
    for (const mm of t.matchAll(new RegExp(`\\bfor ${N}\\.((?:\\s*${N} (?:more|less) is\\b[^.]*\\.?)+)`, 'g'))) {
      const x = pnum(mm[1]); for (const q of mm[2].matchAll(new RegExp(`${N} (more|less) is`, 'g'))) push(x, (q[2] === 'more' ? 1 : -1) * pnum(q[1]), 'ml'); }
    if (core) {
      // "342 + 20", "8,039 − 30", "60 + 927"; never a sum with a missing number
      for (const e of t.matchAll(new RegExp(`(^|[^\\d,?])${N}\\s*([+−])\\s*${N}(?![\\d,]*\\d|\\s*\\?|\\s*[+−])`, 'g'))) {
        if (/[+−]\s*$/.test(t.slice(0, e.index + e[1].length))) continue;   // the tail of a chain (400 + 70 + 3)
        let a = pnum(e[2]), b = pnum(e[4]), sw = false; const sg = e[3] === '+' ? 1 : -1;
        if (sg > 0 && !onePlace(b) && onePlace(a)) { [a, b] = [b, a]; sw = true; }
        else if (sg > 0 && onePlace(a) && onePlace(b) && a < b) { [a, b] = [b, a]; sw = true; }
        push(a, sg * b, 'eq', sw); }
      const st = new RegExp(`Start at ${N}\\. Count (on|back) (\\d)\\b`).exec(t); if (st) push(pnum(st[1]), (st[2] === 'on' ? 1 : -1) * +st[3], 'st');
      const kk = /\b(\d+) [a-z]+(?: [a-z]+)?\. (?:Add (\d) more|Take (\d) (?:away|off))/.exec(t); if (kk) push(+kk[1], kk[2] ? +kk[2] : -kk[3], 'kk');
    }
    // the ones: only a 1 more / 1 less may cross a ten (crossing with 2 to 9 ones is make 10); a fact like 6 + 3 is not this type after K
    let use = ops.filter(o => { const n0 = Math.max(ndig(o.a), ndig(o.a + o.d)), d0 = dgt(o.a, n0)[o.k] + (o.d > 0 ? o.m : -o.m);
      if (o.k === 0 && o.m > 1 && (d0 > 9 || d0 < 0)) return false;
      if (!K && o.a < 10 && o.a + o.d < 10) return false;
      if (!core && o.k === 0 && o.m > 1) return false;   // 2 more than 10: a fact, not one place
      if (o.k > 0 && (d0 > 9 || d0 < 0) && !core && o.m > 1) return false;
      return true; });
    if (!use.length) return null;
    const many = use.length, allSame = use.every(o => o.a === use[0].a), useAll = use.slice();
    // a list of facts from one number: the first one written (a "1,000, 100, 10 and 1 more and less than" list: the biggest place)
    if (many > 2 && allSame) { const top = use.every(q => q.why === 'eq') ? use[0] : use.reduce((p, q) => q.k > p.k ? q : p), opp = use.find(q => q.k === top.k && q.d === -top.d); use = opp ? [top, opp] : [top]; }
    else use = use.slice(0, 2);
    const o0 = use[0], same = use.length > 1 && use[1].a === o0.a;
    const opName = o => o.sw ? `${fmt(o.m * 10 ** o.k)} + ${fmt(o.a)}` : `${fmt(o.a)} ${o.d > 0 ? '+' : '−'} ${fmt(o.m * 10 ** o.k)}`;   // the problem's own order
    const rest = many > 2 && !allSame ? useAll.slice(2) : [];
    const andL = a => a.length > 1 ? `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}` : a[0];   // the other facts in a list of different numbers
    // a two-step story ("1. 295 + 400 = 2. − 100 ="): step 2 starts where step 1 ends (never said); declined when step 2 is a missing number or needs an exchange
    let two = null;
    const m2 = /(?:^|\s)1\.\s/.test(t) ? new RegExp(`\\s2\\.\\s*([+−])\\s*${N}\\s*=`).exec(t) : null;
    if (/(?:^|\s)1\.\s/.test(t) && new RegExp(`\\s2\\.\\s*${N}\\s*[+−]\\s*=`).test(t)) return null;   // step 2 is a missing number from step 1's answer
    if (m2) { if (use.length !== 1) return null;
      const r = o0.a + o0.d, d2 = (m2[1] === '+' ? 1 : -1) * pnum(m2[2]), p2 = onePlace(d2); if (!p2 || r + d2 < 0) return null;
      const c2 = dgt(r, Math.max(ndig(r), ndig(r + d2)))[p2.k] + (d2 > 0 ? p2.m : -p2.m); if (c2 > 9 || c2 < 0) return null;   // no exchange in step 2
      two = { a: r, d: d2, k: p2.k, m: p2.m }; }
    const vmax = Math.max(...ops.map(o => Math.max(o.a, o.a + o.d))), say = /\bcounters?\b/i.test(t) ? 'counters' : 'cubes';
    const small = K && vmax <= 20 && o0.k === 0, cardBase = /base ?(10|ten)|\brods?\b|\bflats?\b/i.test(t + ' ' + (card.tp || '') + ' ' + (card.make || []).join(' '));
    const blocks = !small && vmax < 1000 && (young || (G === 'G2' && cardBase && !/\bcounters\b/i.test(t)));
    const changeQ = /(digits?|places?|columns?) (that )?(change|changed|stay)|which (digit|column|place)|increase or decrease|only the tens|tens ones digit|places that change/i.test(t);
    const unitW = (k, m) => blocks ? (k === 0 ? (m > 1 ? 'cubes' : 'cube') : k === 1 ? `ten rod${m > 1 ? 's' : ''}` : `hundred flat${m > 1 ? 's' : ''}`) : `counter${m > 1 ? 's' : ''}`;
    const make = [], see = [];
    const nOf = o => Math.max(ndig(o.a), ndig(o.a + o.d), o.k + 1, 2);
    const parts = v => { const n = ndig(v), d = dgt(v, n), w = []; for (let k = n - 1; k >= 0; k--) if (d[k]) w.push(`${d[k]} ${d[k] === 1 ? PL1[k] : PLC[k]}`); return w; };
    // Make it
    const pcs = (k, c) => blocks ? (k === 0 ? (c > 1 ? 'cubes' : 'cube') : k === 1 ? `ten rod${c > 1 ? 's' : ''}` : k === 2 ? `hundred flat${c > 1 ? 's' : ''}` : (c > 1 ? PLC[k] : PL1[k])) : (c > 1 ? PLC[k] : PL1[k]);
    const track = K && (/\btrack\b/i.test(t) || /\btrack\b/i.test((card.tp || '') + ' ' + (card.make || []).join(' ')) && !/\b(cubes?|counters?|dots?|number line)\b/i.test(t));
    const makeOp = (o, first) => {
      const n = nOf(o), d = dgt(o.a, n), col = o.d > 0 ? d[o.k] + o.m : d[o.k] - o.m;
      if (track && o.k === 0 && Math.max(o.a, o.a + o.d) <= 50) {
        make.push({ text: `${first ? `Put a counter on ${o.a}` : `Put the counter back on ${o.a}`} on the number track.`, pic: () => kTrackPic(o.a, [o.d], { counter: o.a, still: true }) });
        make.push({ text: `Move the counter ${o.d > 0 ? 'on' : 'back'} ${o.m} box${o.m > 1 ? 'es' : ''}, one at a time.`, pic: () => kTrackPic(o.a, [o.d], { counter: o.a + o.d }) });
        return;
      }
      if (small) {
        const rd = say === 'counters', one = rd ? 'counter' : 'cube', row = o.a > 10 ? `: a row of 10 and ${o.a - 10} more` : '';
        if (first) make.push({ text: !o.a ? `Start with no ${say}.` : rd ? `Put out ${o.a} counter${o.a === 1 ? '' : 's'}${row}.` : o.a > 10 ? `Make ${o.a} cubes${row}.` : `Make a train of ${o.a} cube${o.a === 1 ? '' : 's'}.`, pic: () => cubesPic(o.a, { round: rd }) });
        else make.push({ text: rd ? `Put out ${o.a} counters again.` : `Make ${o.a} cubes again.` });
        if (o.d > 0) make.push({ text: `Add ${o.m} more ${one}${o.m > 1 ? 's' : ''}. Count them all.`, pic: () => cubesPic(o.a, { add: o.m, round: rd }) });
        else make.push({ text: `Take ${o.m} ${one}${o.m > 1 ? 's' : ''} away. Count the ${say} left.`, pic: () => cubesPic(o.a, { gone: o.m, round: rd }) });
        return;
      }
      const tool = blocks ? 'base ten' : 'place value counters', pw = parts(o.a);
      if (first) make.push({ text: `Make ${fmt(o.a)} with ${tool}${pw.length > 1 ? `: ${pw.join(', ').replace(/, ([^,]*)$/, ' and $1')}` : ''}.`, pic: () => pvPic(d, { blocks }) });
      else make.push({ text: `Make ${fmt(o.a)} again.` });
      const where = `${o.d > 0 ? 'to' : 'from'} the ${PLC[o.k]}`;
      if (o.d > 0) {   // one step per action: add, then each exchange with its own picture
        const c2 = d.slice(); c2[o.k] += o.m;
        make.push({ text: `Add ${o.m} ${unitW(o.k, o.m)} ${where}.`, pic: () => pvPic(c2, { blocks, add: { k: o.k, m: o.m } }) });
        let c = c2.slice(), j = o.k;
        while (j + 1 < n && c[j] >= 10) { const cc = c.slice(), jj = j;
          make.push({ text: `${jj === o.k ? `Now there are 10 ${PLC[jj]} or more` : `Now there are 10 ${PLC[jj]}`}. Exchange 10 ${pcs(jj, 10)} for 1 ${pcs(jj + 1, 1)}.`, pic: () => pvPic(cc, { blocks, ring: jj }) });
          c[j] -= 10; c[j + 1] += 1; j++; }
      } else {   // each exchange its own step, then take away
        const br = borrow(o.a, o.k, o.m, n); if (!br) return;
        let c = d.slice();
        br.ex.forEach((i, x) => { c[i] -= 1; c[i - 1] += 10; const cc = c.slice();
          let pre = '';
          if (!x) { const none = []; for (let z = o.k + 1; z < i; z++) none.push(PLC[z]);
            pre = `There are ${d[o.k] ? 'not enough' : 'no'} ${PLC[o.k]}${none.length ? ` and no ${none.join(' or ')}` : ''}. `; }
          make.push({ text: `${pre}Exchange 1 ${pcs(i, 1)} for 10 ${pcs(i - 1, 10)}.`, pic: () => pvPic(cc, { blocks, gave: [i] }) }); });
        make.push({ text: `Take ${o.m} ${unitW(o.k, o.m)} away ${where}.`, pic: () => pvPic(br.d, { blocks, gone: { k: o.k, m: o.m } }) });
      }
    };
    makeOp(o0, true);
    if (two) { const n2 = Math.max(ndig(two.a), ndig(two.a + two.d), nOf(o0));
      make.push({ text: two.d > 0 ? `Step 2: add ${two.m} ${unitW(two.k, two.m)} to the ${PLC[two.k]}.` : `Step 2: take ${two.m} ${unitW(two.k, two.m)} away from the ${PLC[two.k]}.`,
        pic: () => two.d > 0 ? pvPic(dgt(two.a + two.d, n2), { blocks, add: { k: two.k, m: two.m } }) : pvPic(dgt(two.a, n2), { blocks, gone: { k: two.k, m: two.m } }) }); }
    if (same) makeOp(use[1], false);
    else if (use.length > 1) make.push({ text: `Do ${andL([use[1], ...rest].map(opName))} the same way.` });
    if (many > 2 && allSame) { const left = many - use.length, nw = ['', 'one', 'two', 'three', 'four', 'five', 'six'][left] || left;
      make.push({ text: ops.every(q => q.why === 'ml') && new Set(ops.map(q => q.k)).size >= 3 ? 'Do the same in each of the other columns, one at a time.' : `Do the other ${nw} the same way.` }); }
    // See it: the jumps, then the column that changes
    const legOf = o => { const n = nOf(o), dd = dgt(o.a, n), col = o.d > 0 ? dd[o.k] + o.m : dd[o.k] - o.m, u = 10 ** o.k, sg = Math.sign(o.d);
      if (o.k > 0 && o.m > 1 && (col > 9 || col < 0) && (core && /across|jump|split|number line/i.test(lid + ' ' + t) || o.m > 5)) {   // jump to the next hundred (or thousand) first
        const big = 10 ** (o.k + 1), to0 = sg > 0 ? (Math.floor(o.a / big) + 1) * big - o.a : o.a - Math.floor((o.a - 1) / big) * big, to = sg > 0 ? Math.ceil(to0 / u) * u : Math.floor(to0 / u) * u;
        if (to > 0 && to < o.m * u) return [sg * to, sg * (o.m * u - to)]; }
      return Array.from({ length: o.m }, () => sg * u); };
    const sgn = v => (v > 0 ? '+' : '−') + fmt(Math.abs(v)), isSplit = (o, g) => g.length === 2 && Math.abs(g[0]) !== 10 ** o.k;
    const midOf = (o, g) => { const v = o.a + g[0]; return isSplit(o, g) && v % 10 ** (o.k + 1) === 0 ? v : null; };
    const jw = (o, g) => {
      if (isSplit(o, g)) { const mid = midOf(o, g); return mid != null ? `Jump ${sgn(g[0])} to ${fmt(mid)}. Then jump ${sgn(g[1])}.` : g[0] > 0 ? `Jump ${sgn(g[0])} past ${fmt((Math.floor(o.a / 10 ** (o.k + 1)) + 1) * 10 ** (o.k + 1))}. Then jump ${sgn(g[1])}.` : `Jump ${sgn(g[0])} first. Then jump ${sgn(g[1])} past ${fmt(Math.floor((o.a - 1) / 10 ** (o.k + 1)) * 10 ** (o.k + 1))}.`; }
      return K ? `Jump ${o.d > 0 ? 'on' : 'back'} ${o.m}.` : `Draw ${o.m === 1 ? 'a jump' : `${o.m} jumps`} of ${sgn(Math.sign(o.d) * 10 ** o.k)}.`; };
    const saysLine = /number line/i.test(t), kTrack = o => K && o.k === 0 && Math.max(o.a, o.a + o.d) <= 50 && !saysLine;
    const lineWord = o => kTrack(o) ? 'Look at the number track.' : saysLine ? 'Look at the number line.' : 'Draw a number line.';
    const onLine = o => kTrack(o) ? 'On the number track' : saysLine ? 'On the number line' : 'On a number line';
    const linePic = (o, gs, ds) => kTrack(o) ? () => kTrackPic(o.a, ds || [o.d]) : () => jumpLinePic(o.a, gs, { mid: gs.map(g => midOf(o, g)).filter(v => v != null) });
    if (same) { const g0 = legOf(o0), g1 = legOf(use[1]);
      see.push({ text: `${onLine(o0)}, start at ${fmt(o0.a)}. ${jw(o0, g0)}`, pic: linePic(o0, [g0], [o0.d]) });
      see.push({ text: `Go back to ${fmt(o0.a)}. ${jw(use[1], g1)}`, pic: linePic(o0, [g0, g1], [o0.d, use[1].d]) }); }
    else use.forEach(o => { const g = legOf(o); see.push({ text: `${use.length > 1 ? `${opName(o)}: ` : lineWord(o) + ' '}${o.sw ? `${use.length > 1 ? 'start' : 'Start'} at ${fmt(o.a)}, the bigger number` : 'Start at ' + fmt(o.a)}. ${jw(o, g)}`, pic: linePic(o, [g]) }); });
    if (rest.length) see.push({ text: `Do ${andL(rest.map(opName))} the same way.` });
    if (two) { const g0 = legOf(o0), g2 = legOf(two);
      see.push({ text: `Step 2: from where you stopped, ${jw(two, g2).replace(/^Draw/, 'draw').replace(/^Jump/, 'jump')}`, pic: () => jumpLinePic(o0.a, [g0.concat(g2)]) }); }
    if (!small && !K && vmax >= 10) {
      const n = nOf(o0), dd = dgt(o0.a, n), col = o0.d > 0 ? dd[o0.k] + o0.m : dd[o0.k] - o0.m, ex = col > 9 || col < 0;
      const dr = dgt(o0.a + o0.d, n), too = dd.map((v, i) => i !== o0.k && v !== dr[i] ? i : -1).filter(i => i >= 0).sort((x, y) => x - y);
      const tooW = too.map(i => PLC[i]), tooS = tooW.length > 1 ? `${tooW.slice(0, -1).join(', ')} and ${tooW[tooW.length - 1]} digits change` : `${tooW[0]} digit changes`;
      const o1 = same && use[1].k === o0.k && Math.sign(use[1].d) !== Math.sign(o0.d) ? use[1] : null, pm = o1 && o1.m === o0.m;
      const sg1 = o => (o.d > 0 ? '+' : '−') + o.m, unit = o => `${o.m} ${o.m === 1 ? PL1[o.k] : PLC[o.k]}`, verb = o => o.d > 0 ? 'Add' : 'take away';
      const ch = pm ? `±${o0.m}` : o1 ? `${sg1(o0)}, ${sg1(o1)}` : sg1(o0);
      let tx = `Look at the ${PLC[o0.k]} column. ` + (pm ? `Add ${unit(o0)} or take away ${unit(o0)} there.` : `${o0.d > 0 ? 'Add' : 'Take away'} ${unit(o0)} there.`) + (o1 && !pm ? ` Then ${o1.d > 0 ? 'add' : 'take away'} ${unit(o1)} there.` : '');
      if (changeQ) tx += ' Which other digits change?';
      else if (ex && too.length) tx += o0.d > 0 ? ` The ${PLC[o0.k]} go past 9, so the ${tooS} too.` : ` There are ${dd[o0.k] ? 'not enough' : 'no'} ${PLC[o0.k]}, so the ${tooS} too.`;
      else if (o1) { const c1 = dd[o1.k] + (o1.d > 0 ? o1.m : -o1.m); tx += c1 > 9 || c1 < 0 ? ` ${o1.d > 0 ? 'Adding' : 'Taking away'} needs an exchange, so other digits change too.` : ' The other digits stay the same.'; }
      else tx += ' The other digits stay the same.';
      if (two) tx += ` Step 2: ${two.d > 0 ? 'add' : 'take away'} ${unit(two)} in the ${PLC[two.k]} column.`;
      see.push({ text: tx, pic: () => digitsPic(o0.a, n, o0.k, ch, { too: ex && !changeQ ? too : [] }) });
    }
    if (ctx.mode === 'quick') { const last = see[see.length - 1];
      if (same && see.length === 2) { const g0 = legOf(o0), g1 = legOf(use[1]), j1 = jw(use[1], g1);
        return { type: 'add-sub-one-place', make: [], see: [{ text: `${onLine(o0)}, start at ${fmt(o0.a)}. ${jw(o0, g0).replace(/\.$/, '')}. Go back and ${j1[0].toLowerCase() + j1.slice(1)}`, pic: last.pic }] }; }
      return { type: 'add-sub-one-place', make: [], see: [last] }; }
    return { type: 'add-sub-one-place', make, see };
  } });

  /* ---------------------------------------------------------------- rounding: round a number to the nearest 10, 100, 1,000 ... whole number, tenth (G2-G5)
     Follows the Write it engine (probsteps.js roundModel: circle the place, underline the decider, the Rounding mountain,
     the number line with halfway as the check). Make it: a paper strip number line between the two multiples, folded in
     half at halfway, a counter on the number. See it: the number line with the two ends and halfway marked, then the
     number on it, and the question "Is it nearer A or B?" (the cards: "86 is between 80 and 90. It is after halfway.").
     No step and no picture says the rounded number: no arrow to the nearer end. */
  const RN_PLACE = { '10': 1, '100': 2, '1000': 3, '10000': 4, '100000': 5, '1000000': 6, ten: 1, hundred: 2, thousand: 3, 'ten thousand': 4, 'hundred thousand': 5, million: 6,
    'whole number': 0, whole: 0, one: 0, riyal: 0, dollar: 0, tenth: -1, hundredth: -2, tenths: -1, hundredths: -2 };
  const RN_P = '(1,?000,?000|100,?000|10,?000|1,?000|100|10|million|ten thousand|hundred thousand|hundredths?|tenths?|ten|hundred|thousand|whole number|whole|one|riyal|dollar)(?![\\d,]*\\d)(?![a-z])';
  const RN_N = '((?:QR\\s*|\\$\\s?)?(?:\\d{1,3}(?:,\\d{3})+|\\d+)(?:\\.\\d+)?)';
  const rnPlace = s => { s = String(s).toLowerCase().replace(/,/g, ''); return RN_PLACE[s] != null ? RN_PLACE[s] : null; };
  const rnName = e => ({ '-2': 'hundredth', '-1': 'tenth', 0: 'whole number', 1: '10', 2: '100', 3: '1,000', 4: '10,000', 5: '100,000', 6: '1,000,000' })[e];
  // one number to round to 10^e: its two ends, halfway and how to print them; null when there is nothing to round
  // unit: 'qrdh' (QR 5 and 20 dh, read as 5.20 riyals) or 'dh' (146 dh); the words then say riyals and dirhams
  function rnItem(raw, e, unit) {
    raw = String(raw).trim(); const pre = /^QR/i.test(raw) ? 'QR ' : /^\$/.test(raw) ? '$' : '', s = raw.replace(/^(QR\s*|\$\s?)/i, '').replace(/,/g, '');
    if (!/^\d+(\.\d+)?$/.test(s)) return null;
    const dp = (s.split('.')[1] || '').length, n = +s, top = s.split('.')[0].length - 1;
    if (e - 1 < -dp || e > top + 1) return null;                  // no digit after the place, or a place far past the number
    const u = 10 ** e, lo = Math.floor(n / u + 1e-9) * u; if (Math.abs(lo - n) < 1e-9) return null;   // already a multiple: nothing to decide
    const d = (v, k) => { const [i, r] = v.toFixed(k).split('.'); return fmt(+i) + (r ? '.' + r : ''); };   // 3,086.15: the comma stays
    const hi = lo + u, mid = lo + u / 2, f = v => pre + (e >= 0 ? fmt(Math.round(v)) : d(v, 1 - e)), fm = v => pre + (e >= 1 ? fmt(Math.round(v)) : d(v, pre && e === 0 ? 2 : 1 - e));
    const it = { raw, pre, n, e, u, lo, hi, mid, dp, shown: pre + s.replace(/^(\d+)/, m => fmt(+m)), loS: f(lo), hiS: f(hi), midS: fm(mid), half: Math.abs(n - mid) < 1e-9 };
    if (unit === 'qrdh') {   // QR 5 and 20 dh: pictures "QR 5 and 20 dh", words "5 riyals and 20 dirhams"
      const qd = v => { const r = Math.round(v * 100), a = Math.floor(r / 100), b = r % 100; return b ? [`QR ${a} and ${b} dh`, `${a} ${a === 1 ? 'riyal' : 'riyals'} and ${b} dirhams`] : [`QR ${a}`, `${a} ${a === 1 ? 'riyal' : 'riyals'}`]; };
      [['shown', n], ['loS', lo], ['hiS', hi], ['midS', mid]].forEach(([k, v]) => { const [p, w] = qd(v); it[k] = p; it[k + 'W'] = w; });
    } else if (unit === 'dh') [['shown', n], ['loS', lo], ['hiS', hi], ['midS', mid]].forEach(([k, v]) => { it[k] = fmt(Math.round(v)) + ' dh'; it[k + 'W'] = fmt(Math.round(v)) + ' dirhams'; });
    else ['shown', 'loS', 'hiS', 'midS'].forEach(k => { it[k + 'W'] = it[k]; });
    return it;
  }
  // the rounding tasks in the words: [{raw, e}] in order, or null (not a plain rounding: estimating, which numbers round to, true or false ...)
  function rnTasks(t) {
    t = t.replace(/−/g, '-');
    if (!/\bround/i.test(t)) return null;
    let unit = null;   // money in riyals and dirhams: "Round QR 5 and 20 dh to the nearest riyal", "Round 146 dh to the nearest 10 dirhams"
    if (/QR\s*\d+ and \d{1,2} dh\b/.test(t)) { t = t.replace(/QR\s*(\d+) and (\d{1,2}) dh\b/g, (m, a, b) => `QR ${a}.${b.padStart(2, '0')}`); unit = 'qrdh'; }
    else if (/\d dh to the nearest \d+ dirhams\b/.test(t)) { t = t.replace(/(\d+) dh to the nearest (\d+) dirhams\b/g, '$1 to the nearest $2'); unit = 'dh'; }
    const r = rnTasks0(t); return r && r.map(x => Object.assign(x, { unit }));
  }
  function rnTasks0(t) {
    if (/estimat|\bfirst\b|then add|by rounding|\d\s*[+\-×÷x*]\s*\d|true or false|\bright\?|\bcorrect\?|\bsays?\b|\bexplain|\bwrong\b|rounded to(?! the| \d decimal)|that rounds?\b|\b(a|which) number\b|\bcircle (all )?(the )?numbers?|could|smallest|greatest|largest|\?\s*\d|\d\?|cannot|digits? (that )?can|°|degrees?|minutes?|hours?|\(nearest|rounds (down|up) to|\bgets\b/i.test(t)) return null;
    const PL = `(?:(?:the )?nearest (?:${RN_P}(?:(?:, | and | or |, and )(?:the )?(?:nearest )?${RN_P})*)|(1|2|one|two) decimal places?)`;
    const placesOf = s => { const m = new RegExp(`(1|2|one|two) decimal place`, 'i').exec(s); if (m && !/nearest/i.test(s)) return [-({ 1: 1, one: 1, 2: 2, two: 2 })[m[1].toLowerCase()]];
      return [...s.replace(/^.*?nearest /i, '').matchAll(new RegExp(RN_P, 'gi'))].map(x => rnPlace(x[1])); };
    const out = [];
    // "Round 73 to the nearest 10", "Round 44 and 250 to the nearest 100", "Round 2,755 to the nearest 10, 100 and 1,000", "Round 3.72 to 1 decimal place"
    for (const m of t.matchAll(new RegExp(`\\bRound ${RN_N}((?:,? and ${'(?:' + RN_N.slice(1)})*) to (${PL})`, 'gi'))) {
      const ns = [m[1]].concat([...m[2].matchAll(new RegExp(RN_N, 'g'))].map(x => x[1])), es = placesOf(m[3]);
      ns.forEach(raw => es.forEach(e => out.push({ raw, e })));
      // "Round 4,996 to the nearest 100 and 2,006 to the nearest 1,000": a second number with its own place
      const after = t.slice(m.index + m[0].length), mm = new RegExp(`^,? and ${RN_N} to (${PL})`, 'i').exec(after);
      if (mm) placesOf(mm[2]).forEach(e => out.push({ raw: mm[1], e })); }
    // "Round 547,639. to the nearest 10: to the nearest 100:", "Round 38,472. nearest 100: nearest 1,000:", "Nearest hundred: Nearest thousand:"
    const lp = new RegExp(`\\bRound ${RN_N}\\.((?:\\s*(?:to )?(?:the )?nearest ${RN_P}\\s*:)+)`, 'i').exec(t);
    if (!out.length && lp) { const es = [...lp[2].matchAll(new RegExp(RN_P, 'gi'))].map(x => rnPlace(x[1])); if (es.every(e => e != null)) es.forEach(e => out.push({ raw: lp[1], e })); }
    // "Then to the nearest 100."
    if (out.length) { for (const m of t.matchAll(new RegExp(`\\bThen (?:round it )?to (${PL})`, 'gi'))) placesOf(m[1]).forEach(e => out.push({ raw: out[0].raw, e })); return out; }
    // "Round each number to the nearest 10. 34 → 145 → 898 →", "Round to the nearest whole number. 4.2 rounds to 13.7 rounds to"
    const g = new RegExp(`\\bRound (?:each number |these numbers |the numbers |it |the [a-z]+(?: [a-z]+){0,3} )?(?:to )?(${PL})`, 'i').exec(t); if (!g) return null;
    const es = placesOf(g[1]); if (es.length !== 1 || es[0] == null) return null;
    const before = t.slice(0, g.index), after = t.slice(g.index + g[0].length);
    if (/[a-d]\)/.test(after)) return null;
    let ns = [...after.matchAll(new RegExp(`${RN_N}\\s*(?:rounds to|→|:)`, 'g'))].map(x => x[1]);
    if (!ns.length) ns = [...(before + ' ' + after).matchAll(new RegExp(RN_N, 'g'))].map(x => x[1]).filter(x => !/^\d$/.test(x) || +x > 0);
    ns = [...new Set(ns)];
    if (!ns.length || ns.length > 6 || (ns.length > 1 && !/\beach\b|\bthese\b|\bthe numbers\b|rounds to .*rounds to|→.*→|:.*:/i.test(t))) return null;
    return ns.map(raw => ({ raw, e: es[0] }));
  }
  // a paper strip (o.strip) or a number line from lo to hi: 10 small steps, halfway (o.mid), the number (o.at); no arrow
  // o.cap: a small caption "each mark is 1,000" (G4-G5)
  function rnLine(x, o) {
    o = o || {}; const W = 640, L0 = Math.max(60, Math.max(x.loS.length, x.hiS.length) * 8 + 16), R0 = W - L0, Y = o.strip ? 110 : 120, X = v => L0 + (v - x.lo) / (x.hi - x.lo) * (R0 - L0);
    let s = '';
    if (o.strip) { s += `<rect x="${L0 - 30}" y="${Y - 34}" width="${R0 - L0 + 60}" height="68" rx="4" fill="#FFF8E1" stroke="#B08900" stroke-width="2.4"/>`;
      s += `<line x1="${L0}" x2="${R0}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`; }
    else s += `<line x1="${L0 - 30}" x2="${R0 + 30}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3.5"/><path d="M${L0 - 30} ${Y}l10 -8M${L0 - 30} ${Y}l10 8M${R0 + 30} ${Y}l-10 -8M${R0 + 30} ${Y}l-10 8" stroke="${INK}" stroke-width="3"/>`;
    for (let i = 1; i < 10; i++) { const xx = L0 + i * (R0 - L0) / 10; s += `<line x1="${xx}" x2="${xx}" y1="${Y - 9}" y2="${Y + 9}" stroke="${INK}" stroke-width="2"/>`; }
    const ends = [L0, R0].map(xx => `<line x1="${xx}" x2="${xx}" y1="${Y - 24}" y2="${Y + 24}" stroke="${INK}" stroke-width="3.5"/>`).join('');
    const LY = o.strip ? Y + 58 : Y + 46, lab = (xx, str, col) => txt(xx, LY, str, { size: 26, w: 800, fill: col || INK });
    s += lab(L0, x.loS) + lab(R0, x.hiS);
    if (o.cap) { const st = x.u / 10, c = st >= 1 ? fmt(Math.round(st)) : String(+st.toFixed(4)); s += txt(12, 18, `each mark is ${x.pre === 'QR ' && st < 1 ? Math.round(st * 100) + ' dh' : c}`, { size: 17, w: 600, fill: '#5B6770', anchor: 'start' }); }
    if (o.mid) { const xm = X(x.mid);
      s += `<line x1="${xm}" x2="${xm}" y1="${Y - 52}" y2="${Y + 22}" stroke="${SEE}" stroke-width="3.5" stroke-dasharray="7 5"/>` + txt(xm, Y - 66, (o.strip ? 'fold: ' : 'halfway ') + x.midS, { size: 21, fill: SEE }); }
    let drop = false;
    if (o.at) { const xn = X(x.n), lw = x.shown.length * 14 + 18, ew = str => str.length * 16,
        near = Math.abs(xn - L0) < (lw + ew(x.loS)) / 2 + 12 || Math.abs(xn - R0) < (lw + ew(x.hiS)) / 2 + 12 || (o.mid && Math.abs(xn - X(x.mid)) < 50);
      drop = near;
      s += `<circle cx="${xn}" cy="${Y}" r="13" fill="#E07B00" stroke="#fff" stroke-width="3"/>`;
      const ly = near ? LY + 46 : LY; s += `<rect x="${xn - lw / 2}" y="${ly - 20}" width="${lw}" height="40" rx="6" fill="#FFF1E0" stroke="#E07B00" stroke-width="2.4"/>` + txt(xn, ly + 1, x.shown, { size: 24, fill: '#B35500' }); }
    s += ends;   // the end ticks over the counter, so a counter near an end never hides it
    return svg(W, drop ? 256 : o.at ? 240 : 200, s);
  }
  T.push({ id: 'rounding', match(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();   // "RoundingRound 467 to the nearest 10.": the Warm-up strand tag is glued on
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), cap = /^G[45]$/.test(G);
    const tasks = rnTasks(t);
    if (!tasks || !tasks.length) {   // "Estimate 4,616 + 7,475. Round to the nearest 1,000.": round each number, then add or subtract
      const t2 = t.replace(/−/g, '-');
      let em = new RegExp(`\\bEstimate ${RN_N}\\s*([+-])\\s*${RN_N}\\.?\\s*(?:Round |Estimate )?to the nearest ${RN_P}`, 'i').exec(t2), A = 1, OP = 2, B = 3, P = 4, chk = false;
      if (!em) { em = new RegExp(`^[\\s★]*(?:1\\.\\s*)?Find ${RN_N}\\s*([+-])\\s*${RN_N}\\.\\s*(?:2\\.\\s*)?Estimate to check\\.\\s*Round to the nearest ${RN_P}\\.?\\s*$`, 'i').exec(t2); chk = !!em; }   // "1. Find 2,348 + 3,519. 2. Estimate to check. Round to the nearest 1,000."
      if (!em) { em = new RegExp(`^\\s*Round to the nearest ${RN_P}\\.\\s*Estimate ${RN_N}\\s*([+-])\\s*${RN_N}\\.?\\s*$`, 'i').exec(t2); if (em) { P = 1; A = 2; OP = 3; B = 4; } }   // "Round to the nearest 10. Estimate 49 + 32."
      if (!em || /\bsays?\b|true or false|which|whose|circle/i.test(t)) return null;
      const e = rnPlace(em[P]), a = rnItem(em[A], e), b = rnItem(em[B], e); if (e == null || !a || !b) return null;
      const op = em[OP] === '+' ? 'Add' : 'Subtract', q = y => y.half ? `${y.shownW} is right on halfway.` : `Is ${y.shownW} nearer ${y.loSW} or ${y.hiSW}?`;
      const make = [{ text: `Make a paper strip from ${a.loSW} to ${a.hiSW}. Fold it in half.`, pic: () => rnLine(a, { strip: true, mid: true, cap }) },
        { text: a.half ? `Put a counter on ${a.shownW}. It is right on the fold.` : `Put a counter on ${a.shownW}. Is it before or after the fold?`, pic: () => rnLine(a, { strip: true, mid: true, at: true, cap }) },
        { text: `Make a strip from ${b.loSW} to ${b.hiSW} for ${b.shownW} the same way.`, pic: () => rnLine(b, { strip: true, mid: true, at: true, cap }) }];
      const see = [{ text: `On a number line from ${a.loSW} to ${a.hiSW}, halfway is ${a.midSW}. ${q(a)}`, pic: () => rnLine(a, { mid: true, at: true }) },
        { text: `On a number line from ${b.loSW} to ${b.hiSW}, halfway is ${b.midSW}. ${q(b)}`, pic: () => rnLine(b, { mid: true, at: true }) },
        { text: chk ? `${op} the two rounded numbers. That is the estimate. Is your answer near it?` : `${op} the two rounded numbers. That is the estimate.` }];
      if (ctx.mode === 'quick') return { type: 'rounding', make: [], see: see.slice(0, 1) };
      return { type: 'rounding', make, see };
    }
    const its = tasks.map(q => rnItem(q.raw, q.e, q.unit)); if (!its.length || its.some(x => !x)) return null;
    const x = its[0];
    const make = [], see = [];
    make.push({ text: `Make a paper strip number line from ${x.loSW} to ${x.hiSW}.`, pic: () => rnLine(x, { strip: true, cap }) });
    make.push({ text: `Fold it in half. The fold is halfway: ${x.midSW}.`, pic: () => rnLine(x, { strip: true, mid: true, cap }) });
    make.push({ text: x.half ? `Put a counter on ${x.shownW}. It is right on the fold.` : `Put a counter on ${x.shownW}. Is it before or after the fold?`, pic: () => rnLine(x, { strip: true, mid: true, at: true, cap }) });
    see.push({ text: `${x.shownW} is between ${x.loSW} and ${x.hiSW}. Draw a number line. Mark halfway: ${x.midSW}.`, pic: () => rnLine(x, { mid: true }) });
    const nr = /\bcloser\b/i.test(t) ? 'closer to' : 'nearer';
    const onHalf = `It is right on halfway. Which way does halfway go?`;
    see.push({ text: x.half ? `Mark ${x.shownW}. ${onHalf}` : `Mark ${x.shownW}. Is it before or after halfway? Is it ${nr} ${x.loSW} or ${x.hiSW}?`, pic: () => rnLine(x, { mid: true, at: true }) });
    const rest = its.slice(1);
    if (rest.length) {
      const list = arr => arr.length > 1 ? `${arr.slice(0, -1).join(', ')} and ${arr[arr.length - 1]}` : arr[0], pn = e => `the nearest ${rnName(e)}`;
      const sameN = rest.every(y => y.raw === x.raw);
      if (sameN) {   // "Now round 62 to the nearest 100. Make a new strip."
        const ps = list(rest.map(y => rnName(y.e))), m1 = rest.length > 1 ? ' for each' : '';
        make.push({ text: `Now round ${x.shownW} to the nearest ${ps}. Make a new strip${m1}.` });
        see.push({ text: `Now round ${x.shownW} to the nearest ${ps}. Draw a new number line${m1}.` });
      } else {       // "Do the same for 1,705 and 7,511 to the nearest 1,000."
        const allE = rest.every(y => y.e === rest[0].e), tx = rest.every(y => y.e === x.e) ? `Do the same for ${list(rest.map(y => y.shownW))}.`
          : allE ? `Do the same for ${list(rest.map(y => y.shownW))} to ${pn(rest[0].e)}.` : `Do the same for ${list(rest.map(y => `${y.shownW} to ${pn(y.e)}`))}.`;
        make.push({ text: tx }); see.push({ text: tx });
      }
    }
    if (ctx.mode === 'quick') return { type: 'rounding', make: [], see: [{ text: `On a number line from ${x.loSW} to ${x.hiSW}, halfway is ${x.midSW}. ${x.half ? `${x.shownW} is right on halfway. Which way does halfway go?` : `Is ${x.shownW} ${nr} ${x.loSW} or ${x.hiSW}?`}`, pic: () => rnLine(x, { mid: true, at: true }) }] };
    return { type: 'rounding', make, see };
  } });

  /* ---------------------------------------------------------------- quick-fact: one + or − fact in a Warm-up or Check box (K-G5)
     Mode 'quick' only: See it + Write it, no Make it (Tim). Times and division facts are times-table-array (skip count).
     Facts within 20: K points to the counters on ten frames; G1+ sees ten frames (no ten crossed), or a number line that
     makes 10 or goes back to 10 (a ten crossed). Tens facts (40 + 30, 100 − 70, 3,000 + 1,000): counters of 10, 100 or
     1,000 with "Think 4 + 3". The answer is never drawn or written; the end of a jump is an empty box. */
  const QF_N = '(\\d{1,2}(?:,\\d{3})+|\\d{1,5})';
  const QF = new RegExp(`^(.*?)${QF_N}\\s*([+−-])\\s*${QF_N}\\s*=\\s*(?:\\?|_+|\\[\\s*\\])?\\s*\\.?$`);
  // the given numbers down the left of a picture: [[text, color]]; red and blue get a box, gold (take away) plain
  const qfLW = labs => labs ? Math.max(...labs.map(([v]) => Math.max(44, String(v).length * 20 + 20))) : 0;   // the label column's width
  const qfLabs = (labs, y0, dy) => { const cx = 14 + qfLW(labs) / 2; return labs.map(([v, c], i) => c === GOLD ? txt(cx, y0 + i * dy, v, { size: 28, fill: '#6E4300' }) : box(cx, y0 + i * dy, v, c, 28)).join(''); };
  // n counters (up to 20) on one or two ten frames, col(i) -> {c} | {gone}; labs: the given numbers at the left
  function qfFrames(n, col, labs) {
    const fr = n > 10 ? 2 : 1, x0 = labs ? qfLW(labs) + 44 : 20; let s = labs ? qfLabs(labs, 20 + C / 2, C) : '';
    for (let f = 0; f < fr; f++) s += frame(x0 + f * (5 * C + 30), 20, i => { const k = f * 10 + i; return k < n ? col(k) : null; });
    return qfBig(svg(x0 + 20 + fr * 5 * C + (fr - 1) * 30, 2 * C + 40, s));
  }
  // a short picture (one ten frame, a short row of counters) drawn about 1.4x bigger, so it fills its half (to 640 wide)
  const qfBig = p => { const m = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(p), w = +m[1], h = +m[2]; if (w > 460) return p;
    const k = Math.min(1.4, 640 / w); return p.replace(/ width="[\d.]+" height="[\d.]+"/, ` width="${Math.round(w * k)}" height="${Math.round(h * k)}"`); };
  // m place value counters of P (rows of 10); o.add n more in blue (gold ring) or o.gone the last n crossed out; labs as above
  function qfCounters(P, m, o, labs) {
    o = o || {}; const lab = fmt(P), wide = lab.length >= 5, tot = m + (o.add || 0), r = wide ? 34 : 29, g = wide ? 78 : 68, per = 10, rows = Math.ceil(tot / per), x0 = labs ? qfLW(labs) + 36 : 20, W = x0 + 20 + Math.min(tot, per) * g, H = Math.max(30 + rows * g, labs ? 40 + labs.length * 60 : 0);
    const fs = lab.length <= 2 ? 22 : lab.length <= 3 ? 19 : 14, xd = Math.round(r * .59); let s = labs ? qfLabs(labs, 15 + g / 2, 60) : '';
    for (let i = 0; i < tot; i++) { const cx = x0 + g / 2 + (i % per) * g, cy = 15 + g / 2 + Math.floor(i / per) * g, nw = i >= m, gone = o.gone && i >= m - o.gone;
      s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${gone ? '#fff' : nw ? BLUE : RED}" stroke="${gone ? MUTE : nw ? GOLD : INK}" stroke-width="${nw ? 4 : 1.6}" ${gone ? 'stroke-dasharray="4 3"' : ''}/>`;
      s += gone ? `<path d="M${cx - xd} ${cy - xd}L${cx + xd} ${cy + xd}M${cx + xd} ${cy - xd}L${cx - xd} ${cy + xd}" stroke="${GOLD}" stroke-width="4.5" stroke-linecap="round"/>` : txt(cx, cy + 1, lab, { size: fs, fill: '#fff' }); }
    return qfBig(svg(Math.max(W, 200), H, s));
  }
  // the start number the card's guide lines name for a + b, or null
  function qfStart(card, a, b) {
    card = card || {}; const c = [card.tp || ''].concat(card.make || [], card.see || []).join(' '), ok = v => (v === a || v === b) && a !== b ? v : null;
    let m = /\bStart at (\d+)\b/i.exec(c); if (m && ok(+m[1]) != null) return +m[1];
    m = /\bMake 10:\s*(\d+)\s*(?:\+|and)\s*\d/i.exec(c); if (m && ok(+m[1]) != null) return +m[1];
    m = /\bMove (\d+)(?: counters?)? (?:over )?to fill the first\b/i.exec(c); if (m && ok(10 - m[1]) != null) return 10 - m[1];
    m = /\b(\d+) needs (\d+) to make 10\b/i.exec(c); if (m && ok(+m[1]) != null) return +m[1];
    m = /\b(?:Show|Put) (\d+)(?: red)?(?: counters)? (?:in|on) (?:a|one|the first) ten frame\b/i.exec(c); if (m && ok(+m[1]) != null) return +m[1];
    return null;
  }
  T.push({ id: 'quick-fact', match(t, ctx) {
    ctx = ctx || {}; if (ctx.mode !== 'quick') return null;
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();   // "Add facts8 + 7 =": the strand tag is glued on
    if (/column|written|estimate|round|\d\s*\/\s*\d|\d\.\d|[×÷()%°]/i.test(t + ' ' + tag)) return null;
    const m = QF.exec(t); if (!m) return null;
    const pre = m[1], a = pnum(m[2]), op = m[3] === '+' ? '+' : '−', b = pnum(m[4]);
    if (/[+−=<>]/.test(pre)) return null;
    if ((pre.match(/\d[\d,]*/g) || []).some(x => pnum(x) !== a && pnum(x) !== b)) return null;   // other numbers in the words: not one fact
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), K = G === 'K';
    const res = op === '+' ? a + b : a - b; if (res < 0) return null;
    const see = (text, pic) => ({ type: 'quick-fact', make: [], see: [{ text, pic }] });
    // tens facts: both numbers are whole tens (or hundreds, thousands) and the fact in those units is within 20
    if (Math.max(a, b, res) > 20) {
      let P = 10; while (a % (P * 10) === 0 && b % (P * 10) === 0 && P < 10000 && (a || b)) P *= 10;
      if (a % P || b % P || !a || !b) return null;
      const ma = a / P, mb = b / P; if (Math.max(ma, mb, res / P) > 20) return null;
      const u = { 10: ['ten', 'tens'], 100: ['hundred', 'hundreds'], 1000: ['thousand', 'thousands'], 10000: ['ten thousand', 'ten thousands'] }[P], un = v => `${v} ${v === 1 ? u[0] : u[1]}`;
      const tx = /\bcount on\b/i.test(pre) && op === '+' ? `${fmt(a)} is ${un(ma)}. Count on ${un(mb)}.` : /\bcount back\b/i.test(pre) && op === '−' ? `${fmt(a)} is ${un(ma)}. Count back ${un(mb)}.`
        : `${fmt(a)} is ${un(ma)}. ${fmt(b)} is ${un(mb)}. Think ${ma}\u00a0${op}\u00a0${mb}.`;   // "Count on 1,000: 3,000 + 1,000 =": the card counts on
      return see(tx, () => op === '+' ? qfCounters(P, ma, { add: mb }, [[fmt(a), RED], ['+' + fmt(b), BLUE]]) : qfCounters(P, ma, { gone: mb }, [[fmt(a), RED], ['−' + fmt(b), GOLD]]));
    }
    // facts within 20
    if (op === '+') {
      if (!a || !b) { const v = a || b; return see(`0 means none. ${K ? 'Point to the' : 'Look at the'} ${v}. Nothing joins.`, () => qfFrames(v, () => ({ c: RED }), [[v, RED], ['+0', BLUE]])); }
      const both = () => qfFrames(a + b, i => ({ c: i < a ? RED : BLUE }), [[a, RED], ['+' + b, BLUE]]), bigFirst = () => qfFrames(a + b, i => ({ c: i < Math.max(a, b) ? RED : BLUE }), [[Math.max(a, b), RED], ['+' + Math.min(a, b), BLUE]]);   // G1+: the start number (the bigger) in red
      if (K) return see(`Point to the ${a} red ${a === 1 ? 'counter' : 'counters'}. Point to the ${b} blue ${b === 1 ? 'counter' : 'counters'}. Count them all.`, both);
      // the start: the bigger number (Tim, 6 Dec), unless the card's own lines start somewhere else ("Start at 3",
      // "Make 10: 7 + 3", "Move 5 to fill the first frame", "8 needs 2 to make 10", "Show 3 in a ten frame")
      const cs = qfStart(ctx.card, a, b), big = cs != null ? cs : Math.max(a, b), sm = a + b - big, first = big === Math.max(a, b) && a < b ? `, the bigger number` : '';
      const startFirst = cs == null ? bigFirst : () => qfFrames(a + b, i => ({ c: i < big ? RED : BLUE }), [[big, RED], ['+' + sm, BLUE]]);
      if (a + b <= 10) return see(`Look at the ten frame. Start at ${big}${first}. Count on ${sm}.`, startFirst);
      if (big < 10) { const n = 10 - big, r = sm - n;   // make 10
        return see(`Start at ${big}${first}. Jump ${n} to make 10. Then jump ${r} more.`, () => jumpLinePic(big, [[n, r]], { mid: [10] })); }
      if (big === 10) return see(`One full ten and ${sm} more.`, bigFirst);
      const uu = big - 10; return see(`${big} is 10 and ${uu}. Think ${uu}\u00a0+\u00a0${sm}.`, bigFirst);
    }
    if (!b) return see(`0 means none. ${K ? 'Point to the' : 'Look at the'} ${a}. Nothing is taken away.`, () => qfFrames(a, () => ({ c: RED }), [[a, RED], ['−0', GOLD]]));
    const gone = () => qfFrames(a, i => i >= a - b ? { gone: true } : { c: RED }, [[a, RED], ['−' + b, GOLD]]);
    if (K) return see(`Point to the ${a} ${a === 1 ? 'counter' : 'counters'}. ${b} ${b === 1 ? 'goes' : 'go'} away. Count the ones left.`, gone);
    if (a <= 10) return see(`Look at the ten frame. Take away ${b}. Count what is left.`, gone);
    const u = a - 10;
    if (b > 10) return see(`Start at ${a}. Jump back 10 to ${a - 10}. Then jump back ${b - 10} more.`, () => jumpLinePic(a, [[-10, -(b - 10)].filter(Boolean)], { mid: [a - 10] }));
    if (b === 10) return see(`Take away the full ten.`, () => qfFrames(a, i => i < 10 ? { gone: true } : { c: RED }, [[a, RED], ['−10', GOLD]]));
    if (b <= u) return see(`${a} is 10 and ${u}. Think ${u}\u00a0−\u00a0${b}.`, gone);
    if (!u) return see(`Start at ${a}. Jump back ${b}.`, () => jumpLinePic(a, [[-b]]));
    return see(`Start at ${a}. Jump back ${u} to 10. Then jump back ${b - u} more.`, () => jumpLinePic(a, [[-u, -(b - u)]], { mid: [10] }));
  } });
  /* ---------------------------------------------------------------- time-durations: durations, start and end times, units of time, the 24-hour clock (K-G5)
     Kinds: dur (from A to B: how long), end (A and a duration: the end time), start (the end and a duration: the start
     time), conv (change units: 3 minutes to seconds, 75 seconds to minutes and seconds, 1 week = days, half an hour),
     h24 (to and from the 24-hour clock). Make it: a geared clock turned in jumps (to the o'clock first, as the cards
     teach), cups of 60 / towers of 24 / calendar rows of 7, the day line strip 0 to 24. See it: a time line with the
     jumps (the unknown end is an empty box, the jumps to find are empty boxes), a bar model of the units, the day line.
     No step or picture gives the answer. Tell the time, a.m. or p.m., calendars, compare and order stay with other types. */
  const TD_T = /\b([01]?\d|2[0-3]):([0-5]\d)(?:\s*([ap])\.?m\.?)?/gi;
  const TD_U = { second: 's', seconds: 's', minute: 'min', minutes: 'min', min: 'min', hour: 'h', hours: 'h', h: 'h', day: 'd', days: 'd', week: 'w', weeks: 'w', month: 'mo', months: 'mo', year: 'y', years: 'y' };
  const TD_NAME = { s: ['second', 'seconds'], min: ['minute', 'minutes'], h: ['hour', 'hours'], d: ['day', 'days'], w: ['week', 'weeks'], mo: ['month', 'months'], y: ['year', 'years'] };
  const TD_PAIR = { 'min>s': 60, 'h>min': 60, 'd>h': 24, 'w>d': 7, 'y>mo': 12 };
  const tdUn = (v, u) => `${v} ${v === 1 ? TD_NAME[u][0] : TD_NAME[u][1]}`;
  // a time in the words: {t: minutes after midnight, h, m, ap, z (24-hour style)}
  function tdTimes(t) { return [...t.matchAll(TD_T)].map(x => { const h = +x[1], m = +x[2], ap = x[3] ? x[3].toLowerCase() : '', z = /^0\d/.test(x[1]) || h >= 13 || h === 0;
    return { h, m, ap, z, raw: x[0], at: x.index, t: (ap === 'p' && h < 12 ? h + 12 : ap === 'a' && h === 12 ? 0 : h) * 60 + m }; }); }
  // a duration in the words, in minutes (1 hour and 23 minutes, 45 minutes, 6 hours 30 minutes, three-quarters of an hour)
  function tdDur(t) {
    let m = /\b(\d+)\s*(?:hours?|h)\b,?\s*(?:and\s*)?(\d+)\s*(?:minutes?|min)\b/i.exec(t); if (m) return { v: +m[1] * 60 + +m[2], h: +m[1], m: +m[2] };
    m = /\b(\d+)\s*(?:hours?)\b/i.exec(t); const mm = /\b(\d+)\s*(?:minutes?|min)\b/i.exec(t);
    if (m && !mm) return { v: +m[1] * 60, h: +m[1], m: 0 };
    if (mm && !m) return { v: +mm[1], h: 0, m: +mm[1] };
    if (m || mm) return null;
    if (/three[- ]quarters of an hour/i.test(t)) return { v: 45, h: 0, m: 45 }; if (/half an hour/i.test(t)) return { v: 30, h: 0, m: 30 }; if (/quarter of an hour/i.test(t)) return { v: 15, h: 0, m: 15 };
    return null;
  }
  // print a time the way the problem prints it (24-hour 09:54 or 12-hour 4:10)
  const tdF = (v, z) => { v = ((v % 1440) + 1440) % 1440; const h = Math.floor(v / 60), m = v % 60, mm = String(m).padStart(2, '0');
    return z ? `${String(h).padStart(2, '0')}:${mm}` : `${h % 12 || 12}:${mm}`; };
  // a geared clock shows 12-hour time: "1:50 (13:50 is 1:50 in the afternoon)"
  const tdSet = (v, z) => { if (!z) return tdF(v, false); const h = Math.floor((((v % 1440) + 1440) % 1440) / 60), part = h < 1 ? 'at night' : h < 12 ? 'in the morning' : h < 18 ? 'in the afternoon' : 'in the evening';
    return `${tdF(v, false)} (${tdF(v, true)} is ${tdF(v, false)} ${part})`; };
  const tdJ = v => v >= 60 ? (v % 60 ? `${Math.floor(v / 60)} h ${v % 60} min` : `${v / 60} h`) : `${v} min`;
  // the stops from a to b (minutes), as the cards jump: to the next o'clock, whole hours, then the minutes left
  function tdStops(a, b) {
    const s = [a]; let v = a;
    if (Math.floor(a / 60) === Math.floor(b / 60) || (b % 60 === 0 && b - a < 60)) { const nt = a + 10 - a % 10; if (a % 10 && b % 60 && b - nt >= 5) s.push(nt); s.push(b); return s; }
    if (v % 60) { v += 60 - v % 60; s.push(v); }
    const hrs = Math.floor((b - v) / 60); if (hrs) { v += hrs * 60; if (v !== b) s.push(v); }
    if (s[s.length - 1] !== b) s.push(b);
    return s;
  }
  // a time line through the stops (minutes); o.known: [i] stops shown, others an empty box; o.lab(i) the jump label or '' (empty box); o.z
  function tdLine(stops, o) {
    o = o || {}; const n = stops.length - 1, W = 640, x0 = 70, x1 = W - 70, tot = stops[n] - stops[0], seg = [];
    for (let i = 0; i < n; i++) seg.push(stops[i + 1] - stops[i]);
    const minW = 120, free = (x1 - x0) - minW * n, X = [x0]; seg.forEach((d, i) => X.push(X[i] + minW + Math.max(0, free) * d / (tot || 1)));
    const Y = 150; let s = defs + `<line x1="${x0 - 40}" x2="${x1 + 40}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    stops.forEach((v, i) => { s += `<line x1="${X[i]}" x2="${X[i]}" y1="${Y - 12}" y2="${Y + 12}" stroke="${INK}" stroke-width="3"/>`;
      const lab = tdF(v, o.z), w = lab.length * 15 + 22, show = !o.hide || !o.hide.includes(i);
      if (!show) s += `<rect x="${X[i] - w / 2}" y="${Y + 18}" width="${w}" height="40" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>`;
      else if (i === o.red) s += box(X[i], Y + 40, lab, RED, 22);
      else s += txt(X[i], Y + 38, lab, { size: 22, w: i === 0 || i === n ? 800 : 600, fill: i === 0 || i === n ? INK : '#5F6B7A' }); });
    if (!o.noJ) seg.forEach((d, i) => { const back = o.back, a = back ? X[i + 1] : X[i], b = back ? X[i] : X[i + 1], mx = (a + b) / 2, h = 34 + Math.min(40, Math.abs(b - a) * .15), L = o.lab ? o.lab(i, d) : '';
      s += `<path d="M${a} ${Y - 8}Q${mx} ${Y - 8 - h * 2} ${b} ${Y - 8}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`;
      const lw = L ? L.length * 12 + 20 : 56; s += `<rect x="${mx - lw / 2}" y="${Y - 8 - h - 30}" width="${lw}" height="30" rx="7" fill="${L ? '#FFE08A' : '#fff'}" stroke="${GOLD}" stroke-width="2"/>` + (L ? txt(mx, Y - 8 - h - 15, L, { size: 19, fill: '#6E4300' }) : ''); });
    return o.noJ ? svgV(W, 110, 120, s) : svg(W, 240, s);   // no jumps: the empty top is cropped
  }
  // a clock face at h:m; o.arc [from, to] minutes of the long hand (gold, along the rim); o.shade [from, to]; o.noHands; o.turn (a small arrow by the long hand)
  function tdClock(h, m, o) {
    o = o || {}; const cx = 170, cy = 160, R = 120, P = (mn, r) => [cx + r * Math.sin(mn / 60 * 2 * Math.PI), cy - r * Math.cos(mn / 60 * 2 * Math.PI)];
    let s = defs;
    if (o.shade) { const [a, b] = o.shade, [ax, ay] = P(a, R), [bx, by] = P(b, R); s += `<path d="M${cx} ${cy}L${ax} ${ay}A${R} ${R} 0 ${b - a > 30 ? 1 : 0} 1 ${bx} ${by}Z" fill="#FFE08A" opacity=".8"/>`; }
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="${o.shade ? 'none' : '#fff'}" stroke="${INK}" stroke-width="5"/>`;
    for (let i = 0; i < 60; i++) { const [ax, ay] = P(i, R - 3), [bx, by] = P(i, R - (i % 5 ? 10 : 18)); s += `<line x1="${ax}" y1="${ay}" x2="${bx}" y2="${by}" stroke="${INK}" stroke-width="${i % 5 ? 1.5 : 3}"/>`; }
    for (let k = 1; k <= 12; k++) { const [x, y] = P(k * 5, R - 32); s += txt(x, y + 1, k, { size: 24 }); }
    if (o.arc) { const [a, b] = o.arc; if (b - a >= 60) s += `<circle cx="${cx}" cy="${cy}" r="${R + 14}" fill="none" stroke="${GOLD}" stroke-width="5"/>`;
      const a2 = a % 60, b2 = a2 + ((b - a) % 60 || (b > a ? 0 : 0)); if ((b - a) % 60) { const [ax, ay] = P(a2, R + 14), [bx, by] = P(b2, R + 14); s += `<path d="M${ax} ${ay}A${R + 14} ${R + 14} 0 ${b2 - a2 > 30 ? 1 : 0} 1 ${bx} ${by}" fill="none" stroke="${GOLD}" stroke-width="5" marker-end="url(#cpaAh)"/>`; } }
    if (o.turn) { const [ax, ay] = P(m + 2, R + 14), [bx, by] = P(m + 7, R + 14); s += `<path d="M${ax} ${ay}A${R + 14} ${R + 14} 0 0 ${o.turn < 0 ? 0 : 1} ${bx} ${by}" fill="none" stroke="${GOLD}" stroke-width="5" marker-end="url(#cpaAh)"/>`;
      if (o.turn < 0) s = s.replace(/<path d="M([\d.]+) ([\d.]+)A([\d.]+) ([\d.]+) 0 0 0 ([\d.]+) ([\d.]+)"/, (q, a1, a2, r1, r2, b1, b2) => `<path d="M${b1} ${b2}A${r1} ${r2} 0 0 0 ${a1} ${a2}"`); }
    if (o.hourOnly) { const [hx, hy] = P(0, R * .42); s += `<line x1="${cx}" y1="${cy}" x2="${hx}" y2="${hy}" stroke="${BLUE}" stroke-width="10" stroke-linecap="round"/>`;
      s += `<circle cx="${cx}" cy="${cy}" r="${R + 14}" fill="none" stroke="${GOLD}" stroke-width="5"/><circle cx="${cx}" cy="${cy}" r="${R + 26}" fill="none" stroke="${GOLD}" stroke-width="5" stroke-dasharray="14 8"/>`; }
    else if (!o.noHands) { const [hx, hy] = P(((h % 12) + m / 60) * 5, R * .5), [mx, my] = P(m, R * .64);
      s += `<line x1="${cx}" y1="${cy}" x2="${hx}" y2="${hy}" stroke="${BLUE}" stroke-width="10" stroke-linecap="round"/><line x1="${cx}" y1="${cy}" x2="${mx}" y2="${my}" stroke="${RED}" stroke-width="6" stroke-linecap="round"/>`; }
    if (o.sec) { const [sx, sy] = P(0, R * .85); s += `<line x1="${cx}" y1="${cy}" x2="${sx}" y2="${sy}" stroke="${RED}" stroke-width="3"/>`; }
    s += `<circle cx="${cx}" cy="${cy}" r="8" fill="${INK}"/>`;
    if (o.cap) s += txt(cx, 312, o.cap, { size: 22, fill: '#6E4300' });
    return qfBig(svg(340, o.cap ? 330 : 310, s));
  }
  // a bar model: parts [{v, lab, dash}], the total over a brace (lab or '?')
  function tdBar(parts, top) {
    const W = 640, x0 = 20, x1 = W - 20, tot = parts.reduce((p, q) => p + q.w, 0); let x = x0, s = '';
    s += `<path d="M${x0} 70V56H${x1}V70" fill="none" stroke="${INK}" stroke-width="2.5"/>` + txt(W / 2, 34, top, { size: 24, fill: top === '?' ? INK : INK });
    parts.forEach(p => { const w = (x1 - x0) * p.w / tot; s += `<rect x="${x}" y="80" width="${w}" height="64" fill="${p.dash ? '#fff' : '#E3F2E1'}" stroke="${INK}" stroke-width="2.5" ${p.dash ? 'stroke-dasharray="8 6"' : ''}/>`;
      if (p.lab) s += txt(x + w / 2, 113, p.lab, { size: w < 60 ? 15 : w < 90 ? 18 : 22 }); x += w; });
    return svg(W, 160, s);
  }
  // cups of 6 ten rods (60 in each), n cups, the label under each; o.rods / o.cubes more beside them (1 hour and 20 minutes)
  function tdCups(n, lab, o) {
    o = o || {}; const k = Math.min(n, 6), g = 118, xr = 20 + k * g, W = Math.max(260, xr + (o.rods || 0) * 22 + (o.cubes ? 40 : 0) + 20); let s = '';
    for (let i = 0; i < k; i++) { const x = 20 + i * g; s += `<path d="M${x} 20H${x + 100}L${x + 88} 150H${x + 12}Z" fill="#FFF8E1" stroke="#B08900" stroke-width="3"/>`;
      for (let r = 0; r < 6; r++) { const rx = x + 17 + r * 11; s += `<rect x="${rx}" y="40" width="9" height="90" rx="2" fill="${RED}" stroke="${INK}" stroke-width="1.2"/>`; }
      s += txt(x + 50, 172, lab, { size: 22 }); }
    for (let r = 0; r < (o.rods || 0); r++) { const rx = xr + 6 + r * 22; s += `<rect x="${rx}" y="40" width="16" height="110" rx="2" fill="${BLUE}" stroke="${INK}" stroke-width="1.4"/>`;
      for (let q = 1; q < 10; q++) s += `<line x1="${rx}" x2="${rx + 16}" y1="${40 + q * 11}" y2="${40 + q * 11}" stroke="#fff" stroke-width="1.2"/>`; }
    for (let c = 0; c < (o.cubes || 0); c++) s += `<rect x="${xr + 10 + (o.rods || 0) * 22}" y="${139 - c * 12}" width="11" height="11" fill="${BLUE}" stroke="${INK}" stroke-width="1.2"/>`;
    if (o.rods || o.cubes) s += txt(xr + ((o.rods || 0) * 22 + (o.cubes ? 24 : 0)) / 2 + 6, 172, o.extraLab, { size: 22, fill: BLUE });
    return svg(W * 1.5, 285, `<g transform="scale(1.5)">${s}</g>`);   // drawn big: the rods must be easy to count
  }
  // towers of 24 cubes (2 ten rods and 4 cubes: red 10, blue 10, gold 4), the label under each
  function tdTowers(n, o) {
    o = o || {}; const k = Math.min(n, 12), g = 52, W = Math.max(260, 30 + k * g + ((o.rods || 0) * 22) + (o.cubes ? 30 : 0)), c = 9; let s = '';
    for (let i = 0; i < k; i++) { const x = 24 + i * g; for (let q = 0; q < 24; q++) s += `<rect x="${x}" y="${238 - (q + 1) * c}" width="26" height="${c}" fill="${q < 10 ? RED : q < 20 ? BLUE : GOLD}" stroke="${INK}" stroke-width="1"/>`;
      s += txt(x + 13, 258, '24', { size: 18 }); }
    return k > 6 ? svg(W, 274, s) : svg(W * 1.5, 411, `<g transform="scale(1.5)">${s}</g>`);
  }
  // a row of k empty boxes (7 days in a week, 12 months in a year), unnumbered
  function tdRow(k, cap) {
    const w = k > 7 ? 46 : 70, W = 40 + k * (w + 6); let s = '';
    for (let i = 0; i < k; i++) s += `<rect x="${20 + i * (w + 6)}" y="20" width="${w}" height="${w}" rx="6" fill="${i % 2 ? '#E8F0FB' : '#FFF8E1'}" stroke="${INK}" stroke-width="2.4"/>`;
    if (cap) s += txt(W / 2, w + 46, cap, { size: 22, fill: '#6E4300' });
    return qfBig(svg(W, w + (cap ? 66 : 40), s));
  }
  // the day line strip 0 to 24 (noon at 12), the a.m. half and the p.m. half; o.at, o.jump (+12 or −12), the end an empty box;
  // o.halves: "12 hours" over each half and the 24 end an empty box (1 day = hours). a.m. and p.m. sit in the bands above the line.
  function tdDay(o) {
    const W = 640, x0 = 40, x1 = W - 40, X = v => x0 + v / 24 * (x1 - x0), Y = 190, end = o.at != null && o.jump ? o.at + o.jump : null; let s = defs;
    s += `<rect x="${x0}" y="${Y - 62}" width="${(x1 - x0) / 2}" height="88" fill="#FFF8E1"/><rect x="${X(12)}" y="${Y - 62}" width="${(x1 - x0) / 2}" height="88" fill="#E8F0FB"/>`;
    const lx = [o.at, end].some(v => v != null && Math.abs(v - 6) < 3) ? [X(1.6), X(13.6)] : [X(6), X(18)];
    if (!o.halves) s += txt(lx[0], Y - 40, 'a.m.', { size: 22, fill: '#8A6D00' }) + txt(o.at != null && Math.abs(o.at - 18) < 3 || end != null && Math.abs(end - 18) < 3 ? X(13.6) : lx[1], Y - 40, 'p.m.', { size: 22, fill: BLUE });
    else { s += txt(X(6), Y - 40, '12 hours (a.m.)', { size: 20, fill: '#8A6D00' }) + txt(X(18), Y - 40, '12 hours (p.m.)', { size: 20, fill: BLUE }); }
    s += `<line x1="${x0}" x2="${x1}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    for (let v = 0; v <= 24; v++) { const big = v % 6 === 0; s += `<line x1="${X(v)}" x2="${X(v)}" y1="${Y - (big ? 14 : 8)}" y2="${Y + (big ? 14 : 8)}" stroke="${INK}" stroke-width="${big ? 3 : 1.8}"/>`;
      const near = [o.at, end].some(q => q != null && Math.abs(q - v) < 2.5);
      if (big && !near && !(o.halves && v === 24)) s += txt(X(v), Y + 34, v === 12 ? '12 noon' : v, { size: 17, w: 600, fill: '#5F6B7A' }); }
    if (o.halves) s += `<rect x="${X(24) - 26}" y="${Y + 18}" width="52" height="38" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>`;
    if (o.at != null) { s += box(X(o.at), Y + 36, o.atLab || o.at, RED, 20);
      if (o.jump) { const a = X(o.at), bb = X(end), mx = (a + bb) / 2; s += `<path d="M${a} ${Y - 10}Q${mx} ${Y - 170} ${bb} ${Y - 10}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`;
        s += `<rect x="${mx - 34}" y="${Y - 126}" width="68" height="30" rx="7" fill="#FFE08A" stroke="${GOLD}" stroke-width="2"/>` + txt(mx, Y - 111, (o.jump > 0 ? '+' : '−') + '12 h', { size: 19, fill: '#6E4300' });
        s += `<rect x="${bb - 26}" y="${Y + 18}" width="52" height="38" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>`; } }
    if (o.cap) s += txt(W / 2, Y + 84, o.cap, { size: 22, fill: '#6E4300' });
    const y0 = o.jump ? 40 : Y - 76, y1 = Y + (o.cap ? 104 : 64) + 20;
    return svgV(W, y0, y1 - y0, s);
  }
  // change units of time: n big units (and extra small ones) to small units, or n small units to big units (and the rest)
  function tdConv(n, from, to, extra, mixed) {
    if (!from || !to || from === to) return null;
    const up = TD_PAIR[`${from}>${to}`], down = TD_PAIR[`${to}>${from}`];
    if (up) {   // big unit to small: n groups of f (and the extra)
      if (mixed || n > 12) return null;
      const f = up, cup = f === 60 ? `Make ${n} ${n === 1 ? 'cup' : 'cups'} with 6 ten rods in ${n === 1 ? 'it' : 'each'} (60 in ${n === 1 ? 'it' : 'each cup'}).` : f === 24 ? `Make ${n} ${n === 1 ? 'tower' : 'towers'} of 24 cubes (2 ten rods and 4 cubes${n === 1 ? '' : ' in each'}).` : f === 7 ? `Use a calendar. Each row is 1 week: 7 days. Count ${n} ${n === 1 ? 'row' : 'rows'}.` : `Make ${n} ${n === 1 ? 'group' : 'groups'} of 12 counters: 12 months in each.`;
      const key = `${from}>${to}`;
      if (n === 1 && !extra) {   // a fact: 1 hour = 60 minutes
        if (key === 'min>s' || key === 'h>min') { const ck = () => tdClock(12, 0, { arc: [0, 60], noHands: key === 'min>s', sec: key === 'min>s' });
          return { make: [{ text: key === 'min>s' ? 'Watch the second hand of a clock go round once.' : 'Set a clock to 12 o’clock. Turn the long hand round once.', pic: ck }],
            see: [{ text: key === 'min>s' ? 'The second hand goes round once in 1 minute. Count in 5s round the clock.' : 'The long hand goes round once in 1 hour. Count in 5s round the clock.', pic: ck }] }; }
        if (key === 'd>h') return { make: [{ text: 'Set a clock to 12 o’clock. Turn the hour hand round 2 times.', pic: () => tdClock(12, 0, { hourOnly: true }) }],
          see: [{ text: 'Draw the day line: the a.m. half and the p.m. half. Each half is 12 hours. Think 12 + 12.', pic: () => tdDay({ halves: true, cap: '12 + 12' }) }] };
        if (f === 7) return { make: [{ text: 'Use a calendar. Point to one row: 1 week. Count the days.', pic: () => tdRow(7) }], see: [{ text: 'Draw 1 box for each day: Sunday, Monday ... Saturday. Count the boxes.', pic: () => tdRow(7) }] };
        if (f === 12) return { make: [{ text: 'Use a calendar. Turn the pages from January to December. Count the months.', pic: () => tdRow(12) }], see: [{ text: 'Draw 1 box for each month: January, February ... December. Count the boxes.', pic: () => tdRow(12) }] };
      }
      const parts = []; for (let i = 0; i < n; i++) parts.push({ w: f, lab: `${f}` }); if (extra) parts.push({ w: extra, lab: `${extra}` });
      const rodT = v => v % 10 ? (v > 10 ? `${Math.floor(v / 10)} ten ${v >= 20 ? 'rods' : 'rod'} and ${v % 10} ${v % 10 === 1 ? 'cube' : 'cubes'}` : `${v} cubes`) : `${v / 10} ten ${v === 10 ? 'rod' : 'rods'}`;
      const nm = TD_NAME[to][1], xo = { rods: Math.floor(extra / 10), cubes: extra % 10, extraLab: `${extra}` };
      const pic = f === 60 && n <= 6 ? () => tdCups(n, '60', extra ? xo : {}) : f === 24 && !extra ? () => tdTowers(n) : null;
      const mk = [{ text: cup + (extra ? ` Put ${rodT(extra)} (${extra}) next to ${n === 1 ? 'it' : 'them'}.` : '') }, { text: n === 1 && extra ? `Start at ${f}. Count on ${extra}.` : `Count in ${f}s${extra ? `, then add ${extra}` : ''}.` }];
      if (pic) mk[0].pic = pic;
      const see = [{ text: `1 ${TD_NAME[from][0]} is ${f} ${nm}. Draw ${n} ${n === 1 ? 'bar' : 'bars'} of ${f}${extra ? ` and a part of ${extra}` : ''}.`, pic: () => tdBar(parts, `? ${nm}`) },
        { text: `Find the total: ${n === 1 ? f : `${n} groups of ${f}`}${extra ? ` and ${extra} more` : ''}.` }];
      return { make: mk, see };
    }
    if (down) {   // small unit to big: how many groups of f (and what is left)
      const f = down; if (n <= f || n > f * 60) return null;
      const left = n % f; if (left && !mixed) return null;
      const big = TD_NAME[to], small = TD_NAME[from];
      const parts = [{ w: f, lab: `${f}` }, { w: n - f, lab: '', dash: true }];
      const counters = n >= 100 && n % 10 === 0 && f % 10 === 0 ? `Take ${n / 10} ten rods (${n}). Make groups of ${f / 10} rods (${f}): each group is 1 ${big[0]}.` : `Count out ${n} cubes (${small[1]}). Make strips of ${f}: each strip is 1 ${big[0]}.`;
      const gw = /strips/.test(counters) ? 'strips' : 'groups', mk = [{ text: counters }, { text: left ? `Count the ${gw}. Count the ${small[1]} left over.` : `Count the ${gw}.` }];
      const see = [{ text: `Draw a bar of ${n}. 1 ${big[0]} is ${f} ${small[1]}: cut off ${f}.`, pic: () => tdBar(parts, `${n} ${small[1]}`) },
        { text: left ? `How many ${f}s fit in ${n}? How many ${small[1]} are left?` : `How many ${f}s make ${n}? That is the number of ${big[1]}.` }];
      return { make: mk, see };
    }
    return null;
  }
  T.push({ id: 'time-durations', match(t, ctx) {
    ctx = ctx || {}; const quick = ctx.mode === 'quick', G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), lowG = /^(K|G?[123])$/.test(G);
    if (/true or false|\bcircle\b|explain|<, >|\bcompare\b|\border\b|\bsays?\b|\bright\?|\bcorrect\?|which (is|one|train|bus)|timetable|\bnext bus\b|from the [A-Z][a-z]+ to|\bfastest|\bfaster\b|\blonger\b|\bshorter\b|\bwho\b|\bcosts?\b|QR|\$/i.test(t)) return null;
    const tm = tdTimes(t), D = tdDur(t), out = (make, see) => ({ type: 'time-durations', make: quick ? [] : make, see: quick ? see.slice(0, 1) : see });
    // ---- the 24-hour clock: "Write 18:10 as a 12-hour time", "Write 8:45 p.m. on the 24-hour clock", "3:15 p.m. on the 24-hour clock?", "15:40 = p.m."
    if (tm.length === 1 && !D) {
      const x = tm[0], mm = String(x.m).padStart(2, '0');
      if (/12-hour time|=\s*(a\.m\.|p\.m\.)\s*$|\bp\.m\.\s*$/i.test(t) && x.z && !x.ap) {   // 24 to 12
        const pm = x.h >= 12, big = x.h >= 13;
        const hs = x.raw.split(':')[0], see = [{ text: x.h === 0 ? `Find 00 on the day line. It is midnight, the start of the day.` : `Find ${hs} on the day line. Is it before or after 12 noon?`, pic: () => tdDay({ at: x.h, atLab: hs }) }];
        if (big) see.push({ text: `${x.h} is 13 or more. Jump back 12 hours. The minutes stay ${mm}.`, pic: () => tdDay({ at: x.h, atLab: x.h, jump: -12 }) });
        else see.push({ text: x.h === 0 ? `Midnight is 12 on a 12-hour clock. What are the minutes?` : `${hs} is less than 13. The hour stays. The minutes stay ${mm}.` });
        const make = [{ text: `Put a finger on ${hs} on the day line strip.`, pic: () => tdDay({ at: x.h, atLab: hs }) }];
        if (big) make.push({ text: `Count back 12 hours. Where do you land?` });
        return out(make, see.filter(y => y));
      }
      if (/24-hour clock/i.test(t) && x.ap) {   // 12 to 24
        const pm = x.ap === 'p', h = x.h % 12;
        const see = [{ text: `Find ${x.h}:${mm} ${pm ? 'p.m.' : 'a.m.'} on the day line. It is ${pm ? 'after 12 noon' : x.h === 12 ? 'just after midnight: the hour is 00' : 'before 12 noon'}.`, pic: () => tdDay({ at: pm ? 12 + h : h, atLab: pm ? `${x.h} p.m.` : `${x.h} a.m.` }) }];
        if (pm && x.h !== 12) see.push({ text: `It is p.m. Count on 12 hours from ${x.h}. The minutes stay ${mm}.`, pic: () => tdDay({ at: h, atLab: `${x.h}`, jump: 12 }) });
        else see.push({ text: pm ? `12 noon is 12 on the 24-hour clock. The minutes stay ${mm}.` : x.h === 12 ? `Write 00 for the hour. The minutes stay ${mm}. Use 2 digits for the hour.` : `It is a.m. The hour stays ${x.h}. Use 2 digits for the hour.` });
        const make = [{ text: `Put a finger on ${x.h} ${pm ? 'p.m.' : 'a.m.'} on the day line strip.`, pic: () => tdDay({ at: pm ? 12 + h : h, atLab: `${x.h} ${pm ? 'p.m.' : 'a.m.'}` }) }];
        if (pm && x.h !== 12) make.push({ text: `Add 12 cubes to ${x.h} cubes. Count them.` });
        return out(make, see);
      }
    }
    const z = tm.some(x => x.z);
    // ---- duration: from A to B
    if (tm.length === 2 && !D && /how long|duration|\bis\s*(h(our)?|minutes?|min)\b|minutes from|\bminutes\.?\s*$|\blasts\b/i.test(t) && !/later|end time|start time/i.test(t)) {
      let [A, B] = tm; let a = A.t, b = B.t; if (!A.ap && !B.ap && !z && b <= a) b += 720; if (b <= a) b += 1440; if (b - a > 12 * 60) return null;
      const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), hrsFirst = b - a >= 60 && (/hours-and-minutes/.test(lid) || /hours? first/i.test(((ctx.card || {}).tp) || ''));
      const st = hrsFirst ? (() => { const q = [a], hh = Math.floor((b - a) / 60); if (hh) q.push(a + hh * 60); if (q[q.length - 1] !== b) q.push(b); return q; })() : tdStops(a, b), lab = st.map(v => tdF(v, z)), mid = lab.slice(1, -1);
      const make = [{ text: `Set a geared clock to ${tdSet(a, z)}.`, pic: () => tdClock(Math.floor(a / 60), a % 60) }];
      for (let i = 1; i < st.length; i++) make.push({ text: `${i === 1 ? 'Turn' : 'Keep turning'} the long hand to ${tdF(st[i], false)}. Count the ${st[i] - st[i - 1] >= 60 ? 'hours' : 'minutes'}.`, pic: () => tdClock(Math.floor(st[i] / 60), st[i] % 60, { arc: [st[i - 1] % 60, st[i - 1] % 60 + st[i] - st[i - 1]] }) });
      const see = [{ text: `Draw a time line: ${lab.join(', ')}.`, pic: () => tdLine(st, { z, red: 0, noJ: true }) },
        { text: st.length > 2 ? `How long is each jump? Write it on the jump. Then add the jumps.` : `How long is the jump? Count on from ${lab[0]} to ${lab[1]}.`, pic: () => tdLine(st, { z, red: 0 }) }];
      if (quick) return out([], [{ text: `Draw a time line: ${lab.join(', ')}. How long is each jump?`, pic: () => tdLine(st, { z, red: 0 }) }]);
      return out(make, see);
    }
    // ---- end time (A and a duration) or start time (the end and a duration)
    if (tm.length === 1 && D && D.v > 0 && D.v < 12 * 60) {
      const x = tm[0], isStart = /\bearly\b|\bbefore\b|start time|\bstarts? at\s*(a\.m\.|p\.m\.)?\s*\.?$|find (when|the time) .*(start|left|leave)/i.test(t) || /\b(ends|gets there|arrives) at\b/i.test(t.slice(0, x.at + 20)) && /\bstart/i.test(t);
      const isEnd = !isStart && /end time|\bends?\b|later|arriv|=\s*$|comes out|\bit is\s*\.?$|find the time/i.test(t);
      if (!isStart && !isEnd) return null;
      const a = x.t, sg = isStart ? -1 : 1, st = [a]; let v = a;
      if (D.h) { v += sg * D.h * 60; st.push(v); }
      let mleft = D.m;
      if (mleft) { const toO = sg > 0 ? (60 - v % 60) % 60 : v % 60; if (toO && toO < mleft) { v += sg * toO; st.push(v); mleft -= toO; } v += sg * mleft; st.push(v); }
      const lab = st.map(q => tdF(q, z)), jl = [], legs = []; for (let i = 1; i < st.length; i++) { const d = Math.abs(st[i] - st[i - 1]); legs.push(d); jl.push((sg > 0 ? '+' : '−') + tdJ(d)); }
      const make = [{ text: `Set a geared clock to ${tdSet(a, z)}.`, pic: () => tdClock(Math.floor(a / 60), a % 60, { turn: sg }) }];
      legs.forEach((d, i) => { const w = d >= 60 ? tdUn(d / 60, 'h') : `${d} ${i ? 'more ' : ''}minutes`, last = i === legs.length - 1;
        const q = st[i + 1], step = { text: `${i ? 'Then turn it' : 'Turn the long hand'} ${isStart ? 'back' : 'on'} ${w}.${last ? ' Read the clock.' : ''}` };
        if (!last && !isStart) step.pic = () => tdClock(Math.floor(q / 60), q % 60, { arc: [st[i] % 60, st[i] % 60 + d] });   // a stop on the way (never the end)
        make.push(step); });
      // the line drawn left to right: for a start time, the end is on the right and the start (the answer) on the left
      const order = isStart ? st.slice().reverse() : st, hide = isStart ? [0] : [st.length - 1], red = isStart ? st.length - 1 : 0;
      const L = i => jl[isStart ? st.length - 2 - i : i];
      const see = [{ text: `Draw a time line. Mark ${lab[0]}${st.length > 2 && st.slice(1, -1).some(q => q % 60 === 0) ? ' and the o’clock' : ''}.`, pic: () => tdLine(order, { z, red, hide, noJ: true }) },
        { text: `${jl.length > 1 ? `Draw the jumps ${isStart ? 'back' : 'on'} from ${lab[0]}: ${jl.join(', ')}` : `Draw a jump of ${jl[0]} from ${lab[0]}`}. Where do you land?`, pic: () => tdLine(order, { z, red, hide, lab: L, back: isStart }) }];
      if (/12-hour time/i.test(t)) see.push({ text: 'Then write that time as a 12-hour time.' }); else if (/24-hour clock/i.test(t)) see.push({ text: 'Then write that time on the 24-hour clock.' });
      if (quick) return out([], [see[1]]);
      return out(make, see);
    }
    // ---- units of time
    if (tm.length) return null;
    const N = '(\\d+|one|a|an)', U = '(seconds?|minutes?|hours?|days?|weeks?|months?|years?)', nv = s => /^(one|a|an)$/i.test(s) ? 1 : +s;
    let m, from, to, n, extra = 0, mixed = false;
    // half an hour, a quarter of an hour, three quarters of an hour (in minutes)
    if ((m = /minutes (?:are )?in (half an hour|a quarter of an hour|three[- ]quarters of an hour)/i.exec(t)) || (m = /^(?:Time)?(half an hour|a quarter of an hour|three[- ]quarters of an hour) = minutes\.?$/i.exec(t))) {
      const f = /three/i.test(m[1]) ? 45 : /quarter/i.test(m[1]) ? 15 : 30, nm = m[1].toLowerCase();   // "a quarter of an hour", "half an hour"
      const make = [{ text: `Set a clock to 12 o’clock.`, pic: () => tdClock(12, 0) }, { text: `Turn the long hand ${f === 30 ? 'half way round' : f === 15 ? 'a quarter of the way round' : 'three quarters of the way round'}. Count in 5s as it moves.`, pic: () => tdClock(12, 0, { shade: [0, f], noHands: true }) }];
      const see = [{ text: `Draw a clock. Shade ${nm}. Count the 5s in the shaded part.`, pic: () => tdClock(12, 0, { shade: [0, f], noHands: true }) }];
      return out(make, see);
    }
    // two facts in one problem: "Complete. 1 day = hours 1 week = days", "6 weeks = days 60 months = years": both, one after the other
    const segs = [...t.matchAll(new RegExp(`\\b${N} ${U} = ${U}\\b`, 'gi'))];
    if (segs.length === 2 && !t.replace(/^.*?Complete\.\s*/i, '').replace(segs[0][0], '').replace(segs[1][0], '').trim()) {
      const r = segs.map(g => tdConv(nv(g[1]), TD_U[g[2].toLowerCase()], TD_U[g[3].toLowerCase()], 0, false));
      if (r.some(x => !x)) return null;
      const nx = (st, g) => st.map((y, i) => i ? y : Object.assign({}, y, { text: `Now ${g[0]}. ${y.text}` }));
      return out(r[0].make.concat(nx(r[1].make, segs[1])), r[0].see.concat(nx(r[1].see, segs[1])));
    }
    // "Convert 3 minutes to seconds", "Change 2 minutes and 17 seconds to seconds", "Change 75 seconds to minutes and seconds"
    if ((m = new RegExp(`\\b(?:Convert|Change) ${N} ${U}(?: and (\\d+) ${U})? (?:in)?to ${U}(?: and ${U})?`, 'i').exec(t))) { n = nv(m[1]); from = TD_U[m[2].toLowerCase()]; if (m[3]) { extra = +m[3]; if (TD_U[m[4].toLowerCase()] !== TD_U[m[5].toLowerCase()]) return null; } to = TD_U[m[5].toLowerCase()]; mixed = !!m[6]; }
    // "3 weeks = days", "1 week = days", "48 hours = days", "52 days = weeks and days", "2 days = hours"
    else if ((m = new RegExp(`(?:^|[^\\d])${N} ${U} = (?:_+ |\\? )?${U}(?: and (?:_+ )?${U})?\\s*\\.?$`, 'i').exec(t.replace(/^.*?(?:Complete\.|Time|[?.])\s*(?=\d)/, ''))) || (m = new RegExp(`^(?:Time)?${N} ${U} = ${U}$`, 'i').exec(t))) { n = nv(m[1]); from = TD_U[m[2].toLowerCase()]; to = TD_U[m[3].toLowerCase()]; mixed = !!m[4]; }
    // "How many minutes in 1 hour?", "How many weeks and days are in 52 days?", "Find the hours in 2 days.", "Write the seconds in 1 minute."
    else if ((m = new RegExp(`\\b(?:How many|Find the|Write the) ${U}(?: and ${U})? (?:are )?in ${N} ${U}\\b`, 'i').exec(t))) { to = TD_U[m[1].toLowerCase()]; mixed = !!m[2]; n = nv(m[3]); from = TD_U[m[4].toLowerCase()]; }
    // "1 hour and 20 minutes. How many minutes?"
    else if ((m = new RegExp(`^(?:★+ )?(\\d+) (hours?|minutes?) and (\\d+) (minutes?|seconds?)\\. How many \\4\\?`, 'i').exec(t))) { n = +m[1]; from = TD_U[m[2].toLowerCase()]; extra = +m[3]; to = TD_U[m[4].toLowerCase()]; }
    else return null;
    if ((t.match(/\d+/g) || []).length > 3) return null;
    const r = tdConv(n, from, to, extra, mixed);
    return r ? out(r.make, r.see) : null;
  } });
  /* ---------------------------------------------------------------- fraction-of-set: a fraction or percent of an amount, and the whole from a part (K-G5)
     Kinds: part ("Find 3/4 of 12", "A fourth of 16 is", "1/2 of 84", "25% of 80", "24 dates ... eats 3/8 of the dates")
     and whole ("2/5 of a number is 6", "Half of a number is 5", "A fourth is 2. How many in all?", "1/3 of = 6",
     "50% of a number is 250"). Make it: counters shared onto plates one at a time (one plate per part), the parts asked
     ringed; big amounts in place value counters (the tens first, then the ones); 10 cups for 10% steps. See it: a bar for
     the amount in equal parts, the parts asked shaded, "?" where the answer goes. The sharing is shown in progress
     (1 on each plate and the rest still to share), so no picture gives the answer. */
  const FS_W = { half: 2, halves: 2, third: 3, thirds: 3, fourth: 4, fourths: 4, quarter: 4, quarters: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, seventh: 7, sevenths: 7, eighth: 8, eighths: 8, ninth: 9, ninths: 9, tenth: 10, tenths: 10, twelfth: 12, twelfths: 12 };
  const FS_NUM = { a: 1, an: 1, one: 1, two: 2, three: 3, four: 4, five: 5 };
  const FS_NAME = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['fourth', 'fourths'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 7: ['seventh', 'sevenths'], 8: ['eighth', 'eighths'], 9: ['ninth', 'ninths'], 10: ['tenth', 'tenths'], 12: ['twelfth', 'twelfths'] };
  const FS_F = '(?:(\\d+)\\s*/\\s*(\\d+)|(\\d+)\\s*%|(?:(a|an|one|two|three|four|five|\\d)\\s+)?(half|halves|thirds?|fourths?|quarters?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?))';
  // the fraction in a match from FS_F at index i: {a, b, pct, s (as printed)}
  function fsFrac(m, i) {
    if (m[i]) return { a: +m[i], b: +m[i + 1], s: `${m[i]}/${m[i + 1]}` };
    if (m[i + 2]) { const p = +m[i + 2]; let a, b; if (p === 50) { a = 1; b = 2; } else if (p % 10 === 0) { a = p / 10; b = 10; } else if (100 % p === 0) { a = 1; b = 100 / p; } else if (p % 25 === 0) { a = p / 25; b = 4; } else return null; return { a, b, pct: p, s: `${p}%` }; }
    const w = m[i + 4].toLowerCase(), b = FS_W[w], a = m[i + 3] ? (FS_NUM[m[i + 3].toLowerCase()] || +m[i + 3]) : 1; if (!b) return null;
    return { a, b, s: `${m[i + 3] ? m[i + 3] + ' ' : ''}${w}`.replace(/^(a|an) /i, 'a ') };
  }
  const fsNm = f => f.pct ? `${f.pct}%` : f.a === 1 ? `1 ${FS_NAME[f.b][0]}` : `${f.a} ${FS_NAME[f.b][1]}`;
  // b plates (2 rows past 5) or cups (o.cup); o.n counters on each plate, o.pile counters still to share (rows of 6, 10 past 36), o.ring the first k plates ringed, o.lab text on each plate
  function fsPlates(b, o) {
    o = o || {}; const per = Math.min(b, 5), rows = Math.ceil(b / 5), pw = 112, ph = o.cup ? 96 : 70, gx = 126, pr = o.pile > 36 ? 10 : 6, pileW = o.pile ? Math.min(o.pile, pr) * 26 + 30 : 0;
    const W = Math.max(260, pileW + 20 + per * gx + 24), y0 = 20; let s = '';
    if (o.pile) { for (let i = 0; i < o.pile; i++) s += `<circle cx="${24 + (i % pr) * 26}" cy="${y0 + 14 + Math.floor(i / pr) * 26}" r="11" fill="${RED}" stroke="${INK}" stroke-width="1.4"/>`; }
    const H = Math.max(y0 + rows * (ph + 26) + 10, o.pile ? y0 + 34 + Math.ceil(o.pile / pr) * 26 : 0);
    for (let k = 0; k < b; k++) { const cx = pileW + 20 + (k % 5) * gx + pw / 2, cy = y0 + Math.floor(k / 5) * (ph + 26) + ph / 2, rg = o.ring && k < o.ring;
      if (o.cup) s += `<path d="M${cx - 50} ${cy - ph / 2}H${cx + 50}L${cx + 40} ${cy + ph / 2}H${cx - 40}Z" fill="#FFF8E1" stroke="${rg ? GOLD : '#B08900'}" stroke-width="${rg ? 5 : 2.6}"/>`;
      else s += `<ellipse cx="${cx}" cy="${cy}" rx="${pw / 2}" ry="${ph / 2}" fill="#F3F5F8" stroke="${rg ? GOLD : '#9AA4B2'}" stroke-width="${rg ? 5 : 2.5}"/><ellipse cx="${cx}" cy="${cy}" rx="${pw / 2 - 12}" ry="${ph / 2 - 10}" fill="none" stroke="#C9D1DB" stroke-width="1.5"/>`;
      const n = o.n || 0; for (let i = 0; i < n; i++) s += `<circle cx="${cx - (Math.min(n, 4) - 1) * 12 + (i % 4) * 24}" cy="${cy - (Math.ceil(n / 4) - 1) * 11 + Math.floor(i / 4) * 22}" r="10" fill="${RED}" stroke="${INK}" stroke-width="1.4"/>`;
      const lb = typeof o.lab === 'function' ? o.lab(k) : o.lab; if (lb) s += txt(cx, cy + 1, lb, { size: 24, fill: lb === '?' ? '#5F6B7A' : INK }); }
    return qfBig(svg(W, H, s));
  }
  // K-G1 See it: N dots shared into b drawn circles (equal groups); o.deal: the first round dealt (1 dot in each circle, a line from each); o.ring the first k circles
  function fsDots(N, b, o) {
    o = o || {}; const pr = Math.min(N, 10), W = Math.max(40 + pr * 34, 40 + b * 130), cw = 116, gx = (W - 40) / b; let s = '';
    for (let i = 0; i < N; i++) { const x = 37 + (i % pr) * 34, y = 30 + Math.floor(i / pr) * 34, dealt = o.deal && i < b;
      s += `<circle cx="${x}" cy="${y}" r="12" fill="${dealt ? '#fff' : RED}" stroke="${dealt ? MUTE : INK}" stroke-width="1.6" ${dealt ? 'stroke-dasharray="3 3"' : ''}/>`; }
    const cy = 60 + Math.ceil(N / pr) * 34 + 60;
    for (let k = 0; k < b; k++) { const cx = 20 + gx * (k + .5), rg = o.ring && k < o.ring;
      s += `<ellipse cx="${cx}" cy="${cy}" rx="${cw / 2}" ry="50" fill="#fff" stroke="${rg ? GOLD : INK}" stroke-width="${rg ? 5 : 2.6}"/>`;
      if (o.deal) { const fx = 37 + (k % pr) * 34, fy = 30 + Math.floor(k / pr) * 34; s += `<path d="M${fx} ${fy + 12}L${cx} ${cy - 12}" stroke="${GOLD}" stroke-width="2.5" stroke-dasharray="6 4"/><circle cx="${cx}" cy="${cy}" r="12" fill="${RED}" stroke="${INK}" stroke-width="1.6"/>`; }
      if (o.lab) s += txt(cx, cy + 1, o.lab, { size: 26, fill: '#5F6B7A' }); }
    return qfBig(svg(W, cy + 66, s));
  }
  // a bar in b equal parts: o.shade the first k parts, o.top the label over the whole, o.over the label over the shaded parts, o.under(k) under each part, o.in(k) in each part
  function fsBar(b, o) {
    o = o || {}; const W = 640, x0 = 20, x1 = W - 20, pw = (x1 - x0) / b, top = o.over ? 96 : 60; let s = '';
    s += `<path d="M${x0} ${top - 8}V${top - 20}H${x1}V${top - 8}" fill="none" stroke="${INK}" stroke-width="2.5"/>` + txt(W / 2, top - 38, o.top, { size: 24 });
    if (o.over) { const xe = x0 + pw * o.shade; s += `<path d="M${x0} ${top + 4}V${top - 4}H${xe}V${top + 4}" fill="none" stroke="${GOLD}" stroke-width="3"/>`; }
    const by = top + 12; if (o.over) { s = s.replace(/<path d="M20 (\d+)V(\d+)H620V\1"/, () => `<path d="M${x0} ${top - 56}V${top - 68}H${x1}V${top - 56}"`).replace(txt(W / 2, top - 38, o.top, { size: 24 }), txt(W / 2, top - 84, o.top, { size: 24 }));
      s += txt(x0 + pw * o.shade / 2, top - 20, o.over, { size: 22, fill: '#6E4300' }); }
    for (let k = 0; k < b; k++) { const x = x0 + k * pw, sh = o.shade && k < o.shade;
      s += `<rect x="${x}" y="${by}" width="${pw}" height="64" fill="${sh ? '#FFE08A' : '#fff'}" stroke="${INK}" stroke-width="2.5"/>`;
      const it = o.in ? o.in(k) : ''; if (it) s += txt(x + pw / 2, by + 33, it, { size: pw < 60 ? 16 : 22, fill: it === '?' ? '#5F6B7A' : INK });
      const u = o.under ? o.under(k) : ''; if (u) s += txt(x + pw / 2, by + 92, u, { size: pw < 60 ? 13 : 18, w: 600, fill: '#5F6B7A' }); }
    return svg(W, by + (o.under ? 120 : 80), s);
  }
  T.push({ id: 'fraction-of-set', match(t, ctx) {
    ctx = ctx || {}; const quick = ctx.mode === 'quick', G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), low = /^(K|G?1)$/.test(G), cap = x => x.charAt(0).toUpperCase() + x.slice(1);
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    if (/digit|place-value|powers-of-10|tenths|hundredths/.test(lid) && /\b(1\/10|one[- ]tenth|1 tenth)\b/i.test(t)) return null;   // 1 tenth of 600 in a place value lesson: powers of 10
    if (/size of|halfway|arrow|of an? (liter|litre|meter|metre|kilogram|kilometer|mile|hour|day|week|year|pizza|cake)\b|\+|\d\s*\/\s*\d+\s*×|×\s*\d+\s*\/\s*\d|\bnot\b|true or false|\bcircle\b|explain|agree|\bsays?\b|which is (more|greater|less)|\bgreater\b|\bmore than\b|\bleft\b|\brest\b|\bremain|\bdecimal|\bshaded\b|\bshape\b|area|square cm|triangle|rectangle|\bline\b|\bpie\b|\bchart\b|\btable\b|\d\.\d|\bratio\b|\bdiscount|\bincrease|\bdecrease|\bsale\b/i.test(t)) return null;
    const fm = [...t.matchAll(new RegExp(FS_F + '\\s+(?:of|is)\\b', 'gi'))]; if (!fm.length) return null;
    // one fraction; "Find 3/4 of 28. 1/4 of 28 = 3/4 of 28 =" (1 part first, same denominator) uses the biggest
    const fr = fm.map(m => fsFrac(m, 1)); if (fr.some(g => !g || g.b !== fr[0].b || !g.pct !== !fr[0].pct)) return null;
    const f0 = fr.reduce((p, q) => q.a > p.a ? q : p); if (f0.b < 2 || f0.a >= f0.b || f0.b > 10) return null;
    if (fr.some(g => g.a !== f0.a && g.a !== 1)) return null;
    const num = s => +String(s).replace(/,/g, ''), N_ = '(\\d{1,3}(?:,\\d{3})+|\\d+)', f = f0, fs = fsNm(f), fp = f.pct ? `${f.pct}%` : f.a === 1 && !/\//.test(f.s) ? f.s : `${f.a}/${f.b}`;
    const nums = [...t.replace(/\bbase 10\b/gi, ' ').replace(new RegExp(FS_F, 'gi'), ' ').matchAll(/\d{1,3}(?:,\d{3})+|\d+/g)].map(x => num(x[0])).filter(v => v > 0);
    const out = (make, see) => ({ type: 'fraction-of-set', make: quick ? [] : make, see: quick ? see.slice(0, 1) : see });
    const partW = f.pct ? k => `${f.pct / f.a}%` : low ? () => '' : () => `1/${f.b}`;
    const cardTx = [ctx.card && ctx.card.tp, ...((ctx.card && ctx.card.make) || []), ...((ctx.card && ctx.card.see) || [])].join(' ');
    const dots = G === 'K' || (low && !/\bbar\b/i.test(t + ' ' + cardTx));   // K, and G1 unless the card uses a bar: dots shared into circles
    const pl = f.pct ? ['cup', 'cups'] : ['plate', 'plates'];
    function fsWhole(P) {
      if (P % f.a) return null;
      const make = [], see = [], big = P > 30 || f.b > 10 || !!f.pct;
      if (f.a === 1) make.push({ text: big ? `Get ${f.b} ${pl[1]}. Make ${fmt(P)} in 1 ${pl[0]} with place value counters: that is ${fs}.` : `Get ${f.b} plates. Put ${P} ${P === 1 ? 'counter' : 'counters'} on 1 plate: that is ${fs}.`, pic: () => fsPlates(f.b, { cup: !!f.pct, ring: 1, lab: k => k ? '?' : fmt(P) }) });
      else make.push({ text: big ? `Get ${f.b} ${pl[1]}. Share ${fmt(P)} into ${f.a} of them with place value counters: that is ${fs}.` : `Get ${f.b} plates. Share ${P} counters onto ${f.a} plates: that is ${fs}.`, pic: () => fsPlates(f.b, { cup: !!f.pct, ring: f.a, lab: k => k < f.a ? '' : '?' }) });
      const ot = f.b - f.a; make.push({ text: `Each ${pl[0]} holds the same. Fill the other ${ot === 1 ? pl[0] : `${ot} ${pl[1]}`} the same way.` }, { text: 'Count all of them. That is the whole.' });
      see.push({ text: `Draw a bar in ${f.b} equal parts. ${f.a === 1 ? '1 part' : `${f.a} parts`} ${f.a === 1 ? 'is' : 'are'} ${fmt(P)}.`, pic: () => fsBar(f.b, { shade: f.a, over: f.a === 1 ? '' : fmt(P), top: 'whole = ?', under: partW, in: k => f.a === 1 && k === 0 ? fmt(P) : '' }) });
      see.push({ text: f.a === 1 ? `Each part is ${fmt(P)}. How much ${f.b === 2 ? 'are both parts' : `are all ${f.b} parts`}?` : `Find 1 part: ${fmt(P)} ÷ ${f.a}. Then find all ${f.b} parts.` });
      return out(make, see);
    }
    // share N into b groups with place value counters, the biggest place first: one step per place, and an exchange step only
    // when a place does not share equally (8 tens into 4: no exchange; 3 hundreds into 5: exchange 3 hundreds for 30 tens)
    function fsShare(N, b, into, b10) {
      const PL = b10 ? [['cube', 'cubes'], ['ten rod', 'ten rods']] : [['one', 'ones'], ['ten', 'tens'], ['hundred', 'hundreds'], ['thousand', 'thousands'], ['ten thousand', 'ten thousands'], ['hundred thousand', 'hundred thousands']];
      const ds = String(N).split('').map(Number), st = []; let carry = 0;
      ds.forEach((d, i) => { const pi = ds.length - 1 - i, v = d + carry * 10, nm = PL[pi] || PL[PL.length - 1], lo = PL[pi - 1];
        if (!v) { carry = 0; return; }
        if (v >= b) st.push({ text: `Share the ${v} ${v === 1 ? nm[0] : nm[1]} into the ${into}, 1 at a time.` });
        const r = v % b; carry = r;
        if (r && lo) st.push({ text: v < b ? `${v} ${v === 1 ? nm[0] : nm[1]} cannot be shared equally into ${b}. Exchange ${v === 1 ? `1 ${nm[0]}` : `${v} ${nm[1]}`} for ${v * 10} ${lo[1]}.` : `${r} ${r === 1 ? nm[0] : nm[1]} ${r === 1 ? 'is' : 'are'} left. Exchange ${r === 1 ? 'it' : 'them'} for ${r * 10} ${lo[1]}.` });
      });
      return st;
    }
    // ---- the whole from a part: "2/5 of a number is 6", "Half of a number is 5", "A fourth is 2. How many in all?", "1/3 of = 6", "50% of a number is 250"
    let m = new RegExp(`${FS_F}\\s+(?:of (?:a number|the (?:number|whole|race|bottle|money)|=)\\s*(?:is|=)?|is)\\s*${N_}\\b`, 'i').exec(t);
    if (m && (/\b(a number|whole|in all|how many in all|find the number|what is the number|of\s*=)/i.test(t) || /\bof\s*=\s*\d/.test(t))) {
      if (new RegExp(`${FS_F}\\s+of\\s+${N_}(?![\\d,])`, 'i').test(t)) return null;   // a part and then a whole: two tasks
      const P = num(m[6]); if (nums.some(v => ![P, 1, f.a, f.b, P / f.a, f.pct].includes(v))) return null;   // other numbers: only the steps (1 part: 6 ÷ 2, × 5)
      return fsWhole(P);
    }
    // ---- a part of an amount: "Find 3/4 of 12", "A fourth of 16 is", "25% of 80", "eats 3/8 of the dates"
    m = new RegExp(`${FS_F}\\s+of\\s+${N_}(?![\\d,])`, 'i').exec(t);
    let N = m ? num(m[6]) : null;
    if (!m) { if (!/\bof (the|them|it|her|his|their|a)\b/i.test(t)) return null; const u = [...new Set(nums)]; if (u.length !== 1) return null; N = u[0]; if (!/how many|how much|how long|how far|find|what is/i.test(t)) return null;
      // "Sara has run 2/3 of a race. She has run 3,000 m. How long is the race?": the number is the part; find the whole
      if (/how long is the|how much .* (full|whole)|how many .* there were|find the (whole|length)|in all|altogether/i.test(t) && !new RegExp(`\\b(?:has|have|had|is|are|holds?)\\s+${N_}\\b[^.]*\\.[^.]*${FS_F}\\s+of`, 'i').test(t)) return fsWhole(N); }
    else if (new Set(nums.filter(v => v !== N)).size && !(new RegExp(`=\\s*${N_}?\\s*$`).test(t) && nums.filter(v => v !== N).every(v => v === N / f.b || v === N / f.b * f.a))) {
      // "1/5 of 20 = 2/5 of 20 =" is fine; other numbers (12 ÷ 4 =, Each part holds tens) are fine when they come from N and b
      if (nums.filter(v => v !== N).some(v => v !== f.b && v !== f.a && v !== N / f.b)) return null; }
    if (!N || N % f.b || N > 100000) return null;
    const each = N / f.b, small = !f.pct && (N <= 40 || N / f.b <= 10), unit = f.a === 1, NN = fmt(N);
    const g3 = !/^(K|G?[12])$/.test(G), addW = g3 ? `${f.a} × 1 part` : `add ${f.a} parts`;
    const halve2 = f.b === 4 && unit && /find-a-quarter/.test(lid) && /halve,? then halve|halve (it )?(again|twice)|half again/i.test(t + ' ' + cardTx);   // "Halve, then halve again"
    const make = [];
    if (halve2 && small) {
      make.push({ text: `Take ${N} counters. Share them onto 2 plates, 1 at a time.`, pic: () => fsPlates(2, { pile: N }) });
      make.push({ text: `Now share the counters on each plate onto 2 small plates.` });
      make.push({ text: `Count the counters on 1 small plate. That is a fourth.` });
    } else if (small) {
      make.push({ text: `Take ${N} counters. Get ${f.b} plates: 1 plate for each ${FS_NAME[f.b][0]}.`, pic: () => fsPlates(f.b, { pile: N }) });
      make.push({ text: `Share the counters onto the plates, 1 at a time, until none are left.`, pic: () => fsPlates(f.b, { n: 1, pile: N - f.b }) });
      make.push({ text: unit ? `Count the counters on 1 plate.` : `Ring ${f.a} plates. Count the counters on them.`, pic: unit ? null : () => fsPlates(f.b, { ring: f.a, lab: k => k < f.a ? '?' : '' }) });
    } else if (f.pct) {
      make.push({ text: `Get ${f.b} cups: each cup is ${f.pct / f.a}%.`, pic: () => fsPlates(f.b, { cup: true, lab: `${f.pct / f.a}%` }) });
      make.push({ text: `Make ${NN} with place value counters.` });
      make.push(...fsShare(N, f.b, `${f.b} cups`));
      make.push({ text: unit ? `Count what is in 1 cup.` : `Ring ${f.a} cups. Count what is in them.`, pic: unit ? null : () => fsPlates(f.b, { cup: true, ring: f.a, lab: k => k < f.a ? '?' : '' }) });
    } else {
      const b10 = /base 10/i.test(t) && N < 100;   // the card says base 10: ten rods and cubes
      make.push({ text: b10 ? `Make ${NN} with ten rods and cubes. Get ${f.b} plates.` : `Make ${NN} with place value counters. Get ${f.b} plates.`, pic: () => fsPlates(f.b, {}) });
      make.push(...fsShare(N, f.b, `${f.b} plates`, b10));
      make.push({ text: unit ? `Count what is on 1 plate.` : `Ring ${f.a} plates. Count what is on them.`, pic: unit ? null : () => fsPlates(f.b, { ring: f.a, lab: k => k < f.a ? '?' : '' }) });
    }
    const see = [];
    if (dots && N <= 40 && !halve2) {   // K-G1: dots shared into drawn circles (the cards' equal groups)
      see.push({ text: `Draw ${N} dots. Draw ${f.b} circles.`, pic: () => fsDots(N, f.b, {}) });
      see.push({ text: unit ? `Share the dots into the circles, 1 at a time. Count the dots in 1 circle.` : `Share the dots into the circles, 1 at a time. Ring ${f.a} circles. Count their dots.`, pic: () => fsDots(N, f.b, { deal: true, ring: unit ? 0 : f.a }) });
    } else if (halve2) {
      see.push({ text: `Draw a bar for ${NN}. Draw a line in the middle: 2 halves.`, pic: () => fsBar(2, { top: NN }) });
      see.push({ text: `Draw a line in each half. How many in 1 small part?`, pic: () => fsBar(4, { top: NN, shade: 1, in: k => k ? '' : '?' }) });
    } else {
      see.push({ text: `Draw a bar for ${NN}. Split it into ${f.b} equal parts.`, pic: () => fsBar(f.b, { top: NN, under: partW }) });
      const dv = low ? `Share ${NN} into ${f.b} equal parts. How many in 1 part?` : `Find ${NN} ÷ ${f.b}.`;
      if (unit) see.push({ text: `${cap(fp)} is 1 part. ${dv}`, pic: () => fsBar(f.b, { top: NN, under: partW, shade: 1, in: k => k ? '' : '?' }) });
      else see.push({ text: `${low ? `Find 1 part: share ${NN} into ${f.b} equal parts.` : `Find 1 part: ${NN} ÷ ${f.b}.`} ${cap(fp)} is ${f.a} parts: ${addW}.`, pic: () => fsBar(f.b, { top: NN, under: partW, shade: f.a, over: '?', in: k => k ? '' : '?' }) });
    }
    if (quick) { const k2 = /^(K|G?[12])$/.test(G);
      const qt = k2 ? (unit ? `Share ${NN} into ${f.b} equal parts. How many in 1 part?` : `Share ${NN} into ${f.b} equal parts. How many in ${f.a} parts?`)
        : `Draw a bar for ${NN} in ${f.b} equal parts. ${cap(fp)} is ${unit ? '1 part' : `${f.a} parts`}. Find ${NN} ÷ ${f.b}${unit ? '' : ' first'}.`;
      return out([], [{ text: qt, pic: see[1].pic }]); }
    return out(make, see);
  } });
  /* ---------------------------------------------------------------- count-money: count and make amounts of money (K-G5)
     Qatari riyals: notes QR 1, 5, 10, 50, 100, 200, 500; coins 1, 5, 10, 25, 50 dh (100 dh = QR 1). The words say
     "riyals" and "dirhams"; "QR" and "dh" stand only beside an amount. Kinds: total (how much money: the money is in the
     words or in the card's picture), howmany (how many 25 dh coins make QR 1), make (coins or notes that make 35 dh).
     Make it (always, K-G5: play money is the model): take the play money, put it in a row biggest first, touch and count
     on (notes first, then the coins in dirhams). See it: the money drawn biggest first with a box under each one for the
     total so far (only the first box filled); a number line of equal jumps for howmany; an empty bar to fill for make.
     No step and no picture shows the total. */
  const CM_NOTE = { 1: '#7B3FB5', 5: '#D9822B', 10: '#2E8B3E', 50: '#2F6DB5', 100: '#1D8A8A', 200: '#B8860B', 500: '#8E3B5A' };
  const CM_W = { a: 1, an: 1, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
  const cmN = s => CM_W[String(s).toLowerCase()] || +s;
  const cmIsCoin = v => [1, 5, 10, 25, 50].includes(v), cmIsNote = q => !!CM_NOTE[q];
  // an item: {dh: value in dirhams, note: bool}; label "QR 10" or "25 dh"
  const cmLab = it => it.note ? `QR\u00a0${it.dh / 100}` : `${it.dh}\u00a0dh`;   // non-breaking: "QR 1" and "35 dh" never split
  const cmWord = (it, n) => n > 10 ? `${n} ${it.note ? `notes of QR\u00a0${it.dh / 100}` : `coins of ${it.dh}\u00a0dh`}` : it.note ? `${n === 1 ? 'a' : CM_NUMW(n)} QR\u00a0${it.dh / 100} note${n === 1 ? '' : 's'}` : `${n === 1 ? 'a' : CM_NUMW(n)} ${it.dh}\u00a0dh coin${n === 1 ? '' : 's'}`;
  const CM_NUMW = n => ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'][n] || String(n);
  // the money listed in the words, in order, or []
  // list: the words list the money with commas ("QR 1, QR 1 and 50 dh"), so "QR 1 and 50 dh" is two items, not one amount
  function cmFromText(t, list) {
    const out = [], N = '(\\d+|a|an|one|two|three|four|five|six|seven|eight|nine|ten)';
    const re = new RegExp(`\\b${N} (?:notes? of QR ?(\\d+)|coins? of (\\d+) ?dh|QR ?(\\d+) notes?|(\\d+) ?dh coins?)|QR ?(\\d+)${list ? '' : '(?! ?and \\d+ ?dh)'}(?! notes?)\\b|\\b(\\d+) ?dh\\b|(?<!\\bthe )QR ?(\\d+) note\\b(?!s)`, 'gi');
    for (const m of t.matchAll(re)) {
      if (m[1] != null) { const n = cmN(m[1]), q = +(m[2] || m[4] || 0), c = +(m[3] || m[5] || 0);
        if (q) { if (!cmIsNote(q)) return []; for (let i = 0; i < n; i++) out.push({ dh: q * 100, note: true }); }
        else { if (!cmIsCoin(c)) return []; for (let i = 0; i < n; i++) out.push({ dh: c, note: false }); } }
      else if (m[6] != null || m[8] != null) { const q = +(m[6] || m[8]); if (!cmIsNote(q)) return []; out.push({ dh: q * 100, note: true }); }   // "QR 1" or "QR 1 note"
      else { const c = +m[7]; if (!cmIsCoin(c)) return []; out.push({ dh: c, note: false }); } }
    return out;
  }
  // the money in the card's own picture (notes are text "QR 10", coins a number then "dh"), or [] when there is none or more than one set
  function cmFromPic(el) {
    if (!el || !el.querySelectorAll) return [];
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return [];
    const ts = [...svgs[0].querySelectorAll('text')].map(x => x.textContent.trim()), out = [];
    for (let i = 0; i < ts.length; i++) {
      let m = /^QR ?(\d+)$/.exec(ts[i]); if (m) { const q = +m[1]; if (!cmIsNote(q)) return []; out.push({ dh: q * 100, note: true }); continue; }
      if (/^\d+$/.test(ts[i]) && ts[i + 1] === 'dh') { const c = +ts[i]; if (!cmIsCoin(c)) return []; out.push({ dh: c, note: false }); i++; continue; }
      if ((m = /^0\.(\d\d)$/.exec(ts[i]))) { const c = +m[1]; if (!cmIsCoin(c)) return []; out.push({ dh: c, note: false }); continue; }   // a coin written in riyals: "0.25"
      if (/^[A-D]$|^Box/.test(ts[i])) return [];   // two or more sets (A and B)
    }
    return out;
  }
  // one note or coin at (x, y) (its center); o.ring: gold ring (being counted)
  function cmItem(it, x, y, o) {
    o = o || {}; let s = '';
    if (it.note) { const q = it.dh / 100, c = CM_NOTE[q] || '#555';
      s += `<rect x="${x - 46}" y="${y - 28}" width="92" height="56" rx="6" fill="#fff" stroke="${o.ring ? GOLD : c}" stroke-width="${o.ring ? 5 : 3}"/><rect x="${x - 40}" y="${y - 22}" width="80" height="44" rx="4" fill="${c}" fill-opacity=".14"/>`;
      s += txt(x, y - 4, String(q), { size: 26, w: 800, fill: c }) + txt(x, y + 17, q === 1 ? 'riyal' : 'riyals', { size: 13, w: 600, fill: c }); }
    else { const r = it.dh >= 25 ? 32 : it.dh >= 5 ? 29 : 27;
      s += `<circle cx="${x}" cy="${y}" r="${r}" fill="#eab98a" stroke="${o.ring ? GOLD : INK}" stroke-width="${o.ring ? 5 : 2.2}"/><circle cx="${x}" cy="${y}" r="${r - 7}" fill="#fff" fill-opacity=".4" stroke="${INK}" stroke-width="1"/>`;
      s += txt(x, y - 4, String(it.dh), { size: it.dh >= 10 ? 21 : r < 28 ? 19 : 22, w: 800 }) + txt(x, y + 14, 'dh', { size: 11, w: 600 }); }
    return s;
  }
  // a row of money; o.mixed: tilted and out of order (the play money before it is sorted); o.ring(i); o.boxes: a box under each
  // for the total so far (o.first: the first box's text; o.restart: index where a new count starts, with its own first text)
  function cmRow(items, o) {
    o = o || {}; const per = Math.ceil(items.length / Math.ceil(items.length / 6)), gx = 112, rows = Math.ceil(items.length / per), rh = o.boxes ? 170 : 90, W = Math.max(300, per * gx + 60);   // at most 6 a row, rows balanced (7 is 4 + 3): the tilted note keeps off the edge
    let s = defs;
    items.forEach((it, i) => { const r = Math.floor(i / per), k = i % per, x = 30 + gx / 2 + k * gx, y = 50 + r * rh + (o.mixed ? [6, -8, 10, -4, 2, -10][i % 6] : 0);
      const rot = o.mixed ? [-8, 6, -4, 9, -6, 4][i % 6] : 0;
      if (it.sign) { s += it.sign === '=' ? txt(x, y + 2, '=', { size: 44, w: 800 }) : `<path d="M${x - 34} ${y}L${x + 30} ${y}" stroke="${GOLD}" stroke-width="5" marker-end="url(#cpaAh)"/>`; return; }   // "=" or an exchange arrow between the money
      s += `<g transform="rotate(${rot} ${x} ${y})">${cmItem(it, x, y, { ring: o.ring && o.ring(i) })}</g>`;
      if (o.boxes) { const by = y + 100, first = i === 0 || i === o.restart, lab = i === 0 ? o.first : i === o.restart ? o.first2 : '';
        s += `<rect x="${x - 37}" y="${by - 20}" width="74" height="40" rx="6" fill="#fff" stroke="${first ? INK : '#8893A0'}" stroke-width="2.4"/>` + (lab ? txt(x, by + 1, lab, { size: lab.length > 6 ? 17 : 21, w: 800 }) : '');
        if (k > 0 && i !== o.restart) s += `<path d="M${x - gx + 20} ${by - 22}Q${x - gx / 2} ${by - 52} ${x - 20} ${by - 22}" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>` + txt(x - gx / 2, by - 50, '+' + (it.note ? it.dh / 100 : it.dh), { size: 15, fill: '#6E4300' });
        else if (k === 0 && i > 0 && i !== o.restart) s += `<path d="M${x - 66} ${by}L${x - 41} ${by}" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>` + txt(x - 58, by - 18, '+' + (it.note ? it.dh / 100 : it.dh), { size: 15, fill: '#6E4300' }); } });   // a wrapped row: the count goes on
    return svg(W, 40 + rows * rh, s);
  }
  // a number line from 0 to top in jumps of st (units u: 'dh' or 'QR'); only the first jump drawn; tick labels empty but 0 and top
  function cmJumps(top, st, u) {
    const n = Math.round(top / st), W = 600, x0 = 50, X = i => x0 + i * (W - 2 * x0) / n, Y = 130, lb = v => u === 'QR' ? `QR\u00a0${v}` : `${v}\u00a0dh`;
    let s = defs + `<line x1="${x0 - 20}" x2="${W - x0 + 20}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    [0, 1, n].forEach(i => { s += `<line x1="${X(i)}" x2="${X(i)}" y1="${Y - 12}" y2="${Y + 12}" stroke="${INK}" stroke-width="${i === 0 || i === n ? 3.5 : 2.2}"/>`; });   // only 0, the first jump and the end: the jumps are not counted off the line
    s += txt(X(0), Y + 38, '0', { size: 20 }) + txt(X(n), Y + 38, lb(top), { size: 20 });   // 0, not "QR 0"
    const a = X(0), b = X(1), mx = (a + b) / 2;
    s += `<path d="M${a} ${Y - 8}Q${mx} ${Y - 70} ${b} ${Y - 8}" fill="none" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>` + txt(mx, Y - 56, '+' + st, { size: 20, fill: '#6E4300' });
    return svg(W, 200, s);
  }
  // an empty bar for an amount, with the coins (or notes) to choose from above it
  function cmBar(total, kinds) {
    const per = Math.min(kinds.length, 6), rows = Math.ceil(kinds.length / per), W = Math.max(520, per * 104 + 60), by = 30 + rows * 84; let s = '';   // at most 6 a row
    kinds.forEach((it, i) => { s += cmItem(it, 30 + 52 + (i % per) * 104, 50 + Math.floor(i / per) * 84); });
    s += `<rect x="30" y="${by}" width="${W - 60}" height="60" rx="6" fill="#fff" stroke="${INK}" stroke-width="3" stroke-dasharray="9 6"/>` + txt(W / 2, by + 30, total, { size: 26, w: 800 });
    return svg(W, by + 80, s);
  }
  // a hundreds, tens and ones chart for dirhams: cols [H, T, O] each a digit, '' (empty box) or null (blank); o.qr: the hundreds are riyals (gold, "QR 1 each")
  function cmChart(cols, o) {
    o = o || {}; const cw = 120, x0 = 40, W = x0 * 2 + cw * 3, hd = ['hundreds', 'tens', 'ones']; let s = '';
    hd.forEach((h, i) => { const x = x0 + i * cw, gold = o.qr && i === 0;
      s += `<rect x="${x}" y="20" width="${cw}" height="44" fill="${gold ? '#FFE08A' : '#EEF1F5'}" stroke="${INK}" stroke-width="2.4"/>` + txt(x + cw / 2, 43, h, { size: 19, fill: gold ? '#6E4300' : INK });
      s += `<rect x="${x}" y="64" width="${cw}" height="84" fill="${gold ? '#FFF8E1' : '#fff'}" stroke="${INK}" stroke-width="2.4"/>`;
      const c = cols[i]; if (c === '') s += `<rect x="${x + 34}" y="82" width="52" height="48" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.4" stroke-dasharray="6 4"/>`;
      else if (c != null) s += txt(x + cw / 2, 107, c, { size: 40, w: 800, fill: i === 0 ? RED : BLUE }); });
    if (o.qr) s += txt(x0 + cw / 2, 172, 'QR 1 each', { size: 18, fill: '#6E4300' }) + txt(x0 + cw * 2, 172, 'dirhams', { size: 18, fill: BLUE });
    return svg(W, o.qr ? 190 : 165, s);
  }
  T.push({ id: 'count-money', match(t, ctx) {
    const r = cmMatch(t, ctx); if (r) r.make.concat(r.see).forEach(x => { x.text = x.text.replace(/\bQR (?=\d)/g, 'QR\u00a0'); });   // "QR 1" never splits
    return r;
  } });
  function cmMatch(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();   // "MoneyHow much money? ...": the Warm-up strand tag
    t = t.replace(/^[★\s]+/, '');
    if (!/\bQR\b|\bdh\b|riyal|dirham|coins?\b|notes?\b/i.test(t)) return null;
    // ---- conversions (Tim's coordinator, 18 Dec): "How many dirhams make QR 1?", "Convert QR 3 and 65 dh to dirhams", "Convert 645 dh to riyals and dirhams"
    {
      const out = (make, see) => ({ type: 'count-money', make: ctx.mode === 'quick' ? [] : make, see: ctx.mode === 'quick' ? see.slice(0, 1) : see });
      if (/^How many (?:dirhams|dh) make (?:QR ?1|1 riyal)\??(?:\s*QR ?1 = dh)?\s*$|^QR ?1 = (?:dh)?$/i.test(t)) {
        const items = [{ dh: 100, note: true }, { sign: '=' }, { dh: 50, note: false }, { dh: 50, note: false }];
        return out([{ text: 'Put a QR 1 note next to 2 coins of 50 dh. They are worth the same.', pic: () => cmRow(items) }],
          [{ text: 'QR 1 is worth the same as 2 coins of 50 dh. Count the coins: 50 and 50 more.', pic: () => cmRow(items) }]); }
      const qd = /^QR ?(\d) and (\d{1,2}) ?dh = (?:dh)?$/i.test(t);   // "QR 5 and 8 dh = dh" (a Warm-up or Check box)
      if (/\bConvert\b/i.test(t) || qd) {
        const nums = (t.match(/\d+/g) || []).map(Number);
        let m;
        if ((/to dirhams/i.test(t) || qd) && (m = /QR ?(\d+)(?: and (\d+) ?dh)?/.exec(t))) {   // riyals (and dirhams) to dirhams
          const a = +m[1], b = +(m[2] || 0); if (a < 1 || a > 9 || b > 99 || nums.some(v => v !== a && v !== b)) return null;
          const coins = []; let r = b; [50, 25, 10, 5, 1].forEach(c => { while (r >= c) { coins.push({ dh: c, note: false }); r -= c; } });
          const items = Array.from({ length: a }, () => ({ dh: 100, note: true })).concat(coins), qs = b ? `QR ${a} and ${b} dh` : `QR ${a}`;
          const make = [{ text: `Take ${a === 1 ? 'a QR 1 note' : `${a} QR 1 notes`}${b ? ` and ${b} dh in coins` : ''}: ${qs}.`, pic: () => cmRow(items) },
            { text: `Each QR 1 note is 100 dh. Touch the notes and count in 100s.` }];
          if (b) make.push({ text: `Then count on the coins in dirhams.` });
          // one idea a step; fewer than 10 dh: say the 0 tens (second design check, 18 Dec)
          const see = [{ text: `Draw a chart: hundreds, tens and ones.`, pic: () => cmChart(['', '', '']) },
            { text: a === 1 ? `QR 1 is 100 dh. That is 1 hundred.` : `QR 1 is 100 dh, so QR ${a} is ${a} hundreds.` },
            { text: `Write ${a} in the hundreds.`, pic: () => cmChart([a, '', '']) },
            { text: !b ? `There are no dirhams. What goes in the tens and the ones?` : b < 10 ? `${b} dh is 0 tens and ${b} ones. Write them in the chart.` : `Write the ${b} dh in the tens and ones.` },
            { text: `Read the number of dirhams.` }];
          if (ctx.mode === 'quick') return { type: 'count-money', make: [], see: [{ text: a === 1 ? `QR 1 is 100 dh. That is 1 hundred. Write 1 in the hundreds.` : `QR 1 is 100 dh, so QR ${a} is ${a} hundreds. Write ${a} in the hundreds.`, pic: () => cmChart([a, '', '']) },
            { text: b < 10 ? `${b} dh is 0 tens and ${b} ones. Read the number of dirhams.` : `Write the ${b} dh in the tens and ones. Read the number of dirhams.` }] };
          return out(make, see); }
        if (/to riyals/i.test(t) && (m = /\b(\d{3,4}) ?dh\b/.exec(t))) {   // dirhams to riyals and dirhams
          const N = +m[1]; if (N < 100 || N > 999 || nums.some(v => v !== N)) return null;
          const ds = String(N).split('').map(Number);
          const make = [{ text: `Count out ${N} dh in play coins.` }, { text: `Make piles of 100 dh.` }, { text: `Exchange each pile of 100 dh for a QR 1 note.`, pic: () => cmRow([{ dh: 50, note: false }, { dh: 50, note: false }, { sign: '→' }, { dh: 100, note: true }]) },
            { text: `Count the notes. Count the dirhams left over.` }];
          const see = [{ text: `Draw a chart for ${N}: hundreds, tens and ones.`, pic: () => cmChart(ds) },
            { text: `100 dh is QR 1, so each hundred is 1 riyal. How many riyals? How many dirhams are left?`, pic: () => cmChart(ds, { qr: true }) }];
          if (/= ?dh \+ ?dh/i.test(t)) see.splice(1, 0, { text: `Split ${N} dh. Write the hundreds, then the rest.` });   // "387 dh = __ dh + __ dh = QR __ and __ dh"
          return out(make, see); }
        return null;
      }
    }
    if (/\bbuys?\b|\bleft\b|\bspends?\b|\bpays?\b|how many dirhams|there are (?:QR|\d+ ?dh)|how many (?:coins|notes)\?/i.test(t)) return null;   // a fact (100 dh in QR 1), or how many notes there are (count-objects)
    if (/true|false|\bsays?\b|who has|which|[<>]|missing|more to make|how much more|in columns|\bnow\b|gives?\b|altogether|in all\b|each box|\bconvert|costs?\b.*\bpay|change|spend|cheaper|\bcompare|order the|greater|greatest|smallest|worth (?:the )?most|worth more|worth less|odd one|is this|the value of|name each|hundred square|small square|decimal|chart|number line|=/i.test(t)) {
      if (!/^(?:Count the money|How much money)\b[^=<>]*$/i.test(t) || /true|false|says|which/i.test(t)) return null; }
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), K = G === 'K', quick = ctx.mode === 'quick';
    const fmtDh = v => v % 100 === 0 ? `QR\u00a0${v / 100}` : v > 100 ? `QR\u00a0${Math.floor(v / 100)} and ${v % 100}\u00a0dh` : `${v}\u00a0dh`;

    // howmany: "How many 25 dh coins make QR 1?", "QR 10 is worth the same as how many QR 5 notes?", "One 25 dh coin is worth the same as how many 5 dh coins?", "A ticket costs 20 dirhams. How many 10 dh coins do you need?"
    let hm = /how many (\d+) ?dh coins (?:make|do you need)|how many QR ?(\d+) notes/i.exec(t);
    if (hm && /how many/i.test(t)) {
      const small = hm[1] ? { dh: +hm[1], note: false } : { dh: +hm[2] * 100, note: true }; if (!(small.note ? cmIsNote(small.dh / 100) : cmIsCoin(small.dh))) return null;
      const rest = t.replace(hm[0], ' '), tg = cmFromText(rest.replace(/\b(\d+) dirhams\b/i, '$1 dh'));
      let top = null, topIt = null;
      const tq = /make QR ?(\d+)\b/i.exec(t), tc = /costs? (\d+) (?:dirhams|dh)/i.exec(t);
      if (tq) { top = +tq[1] * 100; topIt = cmIsNote(+tq[1]) ? { dh: top, note: true } : null; } else if (tc) { top = +tc[1]; topIt = null; }
      else if (tg.length === 1) { top = tg[0].dh; topIt = tg[0]; }
      if (!top || top <= small.dh || top % small.dh || top / small.dh > 20) return null;
      const n = top / small.dh, u = small.note ? 'QR' : 'dh', st = small.note ? small.dh / 100 : small.dh, tp = small.note ? top / 100 : top;
      const topW = topIt ? (topIt.note ? `a QR ${topIt.dh / 100} note` : `a ${topIt.dh} dh coin`) : `${top} dirhams`, topS = small.note ? `QR ${tp}` : `${tp} dh`;
      const part = Array.from({ length: Math.min(2, n - 1) }, () => small);
      const make = [
        { text: topIt ? `Put ${topW} at the top.` : tq ? `QR ${tq[1]} is ${top} dh. Write ${top} dh at the top.` : `${topS} is the cost. Write ${topS} at the top.`, pic: () => topIt ? cmRow([topIt]) : svg(300, 90, box(150, 45, topS, INK, 28)) },
        { text: `Under it, put ${small.note ? `QR ${st} notes` : `${st} dh coins`} one at a time. Count in ${st}s.`, pic: () => cmRow(part.concat([]), {}) },
        { text: `Stop when you get to ${topS}. How many ${small.note ? 'notes' : 'coins'}?` }];
      const see = [{ text: `Draw a number line from 0 to ${topS}. Draw jumps of ${st}. How many jumps make ${topS}?`, pic: () => cmJumps(tp, st, u) }];
      return { type: 'count-money', make: quick ? [] : make, see };
    }

    // make: "Circle coins that make 35 dh", "Find 2 ways to make 40 dh", "Make QR 15 in 2 ways", "Draw coins to make QR 1. Use 3 coins.", "Show 70 dh a different way"
    const mk = /\b(?:circle (?:the )?(coins|notes)(?: that)? (?:make|to make)|find (?:2|two) ways to make|make|draw (coins|notes|notes and coins) to (?:make|show)|show)\s+(QR ?\d+ and \d+ ?dh|QR ?\d+(?:\.\d\d)?|\d+ ?dh|\d+ dirhams)\b/i.exec(t);
    if (mk && !/how much money|count the|find the total|write the amount/i.test(t)) {
      if (/circle all|sets?\b/i.test(t)) return null;
      const am = mk[3]; const qd = /^QR ?(\d+) and (\d+)/i.exec(am); let total = qd ? +qd[1] * 100 + +qd[2] : /^QR/i.test(am) ? Math.round(parseFloat(am.replace(/QR ?/i, '')) * 100) : parseInt(am, 10);
      const what = (mk[1] || mk[2] || (total % 100 === 0 && total >= 100 && !/coins/i.test(t) ? 'notes' : 'coins')).toLowerCase();
      const useN = /notes/.test(what), useC = /coins/.test(what) || !useN;
      let kinds = [];
      if (useN) [500, 200, 100, 50, 10, 5, 1].forEach(q => { if (q * 100 <= total) kinds.push({ dh: q * 100, note: true }); });
      if (useC) [50, 25, 10, 5, 1].forEach(c => { if (c <= total) kinds.push({ dh: c, note: false }); });
      kinds = kinds.slice(0, 8); if (!kinds.length || !total) return null;
      const tot = fmtDh(total), two = /2 ways|two ways|different way/i.test(t), uc = /(?:use|circle|has|with) (\d+|two|three|four|five) (coins|notes)\b/i.exec(t);
      const nm = useN && !useC ? 'notes' : useC && !useN ? 'coins' : 'notes and coins';
      // "Circle coins that make 35 dh": the coins to choose from are the card's own (design check, 18 Dec)
      const circ = /^circle/i.test(mk[0]) || /^circle/i.test(t), pic = circ && useC && !useN ? cmFromPic(ctx.el).filter(x => !x.note).sort((x, y) => y.dh - x.dh) : [];
      const own = pic.length >= 2;
      if (own) kinds = pic;
      const coinsOnly = useC && !useN, one = useN && !useC ? 'note' : coinsOnly ? 'coin' : 'one';
      const make = [
        own ? { text: `Look at the coins on the card. Take the same play coins.`, pic: () => cmRow(kinds) } : { text: `Take play ${nm}: ${kinds.map(cmLab).join(', ')}.`, pic: () => cmRow(kinds) },
        { text: coinsOnly && total > 50 ? `Start with the biggest coin. Put it down.` : `Start with the biggest ${one} that is not more than ${tot}. Put it down.` },
        { text: `How much more do you need to make ${tot}?` }, { text: `Add the next ${one} that fits.` }, { text: `Stop at ${tot}.` }];
      if (/^QR ?\d+\.\d\d$/i.test(am) && total % 100) make.unshift({ text: `${am.replace(/ ?(?=\d)/, ' ')} is ${tot}.` });   // "QR 6.46 is QR 6 and 46 dh."
      if (uc) {   // "Use 3 coins": the biggest first gives too few, so exchange one coin for two smaller ones
        const want = cmN(uc[1]); let r = total, got = 0; const vals = kinds.map(x => x.dh).filter((v, i, a) => a.indexOf(v) === i);
        if (own) { kinds.forEach(x => { if (x.dh <= r) { r -= x.dh; got++; } }); } else vals.forEach(v => { while (r >= v) { r -= v; got++; } });
        if (!own && got < want) make.push({ text: `Count your ${uc[2]}. Too few? Exchange one coin for two smaller coins that make the same.` });
        else make.push({ text: `Count your ${uc[2]}. Use ${want} ${uc[2]} in all.` }); }
      const see = [{ text: `Draw a bar for ${tot}. Fill it with ${nm}, the biggest first. Count on to check.`, pic: () => cmBar(tot, kinds) }];
      if (two) see.push({ text: `Now find another way. Use smaller ${useN && !useC ? 'notes' : 'coins'} this time.` });
      return { type: 'count-money', make: quick ? [] : make, see: quick ? see.slice(0, 1) : see };
    }

    // total: how much money
    if (!/how much money|count the (?:money|coins|notes|\d+ ?dh coins|QR ?\d+ notes)|find the total|write the amount|count in \d+s\. find the total|count the coins in dirhams|count each/i.test(t)) return null;
    if (/count each|\bsets?\b|circle|\bcosts?\b/i.test(t)) return null;
    let items = cmFromText(t.replace(/\bQR\s*(?=and\b|$|\.|,)/g, ' '), /(?:QR ?\d+|\d+ ?dh), /.test(t));   // a list with commas: "QR 1, QR 1 and 50 dh" is 3 items
    if (items.length < 2) { const pi = cmFromPic(ctx.el); if (pi.length >= 2 && (!items.length || pi.every(x => x.dh === items[0].dh && x.note === items[0].note))) items = pi; }   // "Count the 5 dh coins in 5s": the coins are in the picture
    if (items.length < 2 || items.length > 12) return null;
    const sorted = items.slice().sort((a, b) => b.dh - a.dh), notes = sorted.filter(x => x.note), coins = sorted.filter(x => !x.note);
    const same = sorted.every(x => x.dh === sorted[0].dh), mixed = notes.length && coins.length, cdh = coins.reduce((a, x) => a + x.dh, 0);
    // "a QR 10 note, a QR 5 note and four 25 dh coins"
    const grp = []; sorted.forEach(it => { const g = grp[grp.length - 1]; if (g && g.it.dh === it.dh && g.it.note === it.note) g.n++; else grp.push({ it, n: 1 }); });
    const list = grp.map(g => cmWord(g.it, g.n)), listS = list.length > 1 ? `${list.slice(0, -1).join(', ')} and ${list[list.length - 1]}` : list[0];
    const inOrder = items.every((x, i) => x.dh === sorted[i].dh && x.note === sorted[i].note);
    const make = [];
    make.push({ text: `Take the play money: ${listS}.`, pic: () => cmRow(inOrder && !same ? items.slice().reverse() : items, { mixed: !same }) });   // play money comes mixed up
    if (!same) make.push({ text: `Put them in a row, the biggest first.`, pic: () => cmRow(sorted) });
    if (same) { const st = sorted[0].note ? sorted[0].dh / 100 : sorted[0].dh;
      make.push({ text: st === 1 ? `Touch each ${sorted[0].note ? 'note' : 'coin'}. Count in 1s.` : `Touch each ${sorted[0].note ? 'note' : 'coin'}. Count in ${st}s.`, pic: () => cmRow(sorted, { ring: i => i === 0 }) }); }
    else if (mixed) {
      make.push({ text: `Count the notes first. Touch each note. Count on from QR ${notes[0].dh / 100}.`, pic: () => cmRow(sorted, { ring: i => i < notes.length }) });
      make.push({ text: `Then count the coins in dirhams. Count on from ${coins[0].dh} dh.`, pic: () => cmRow(sorted, { ring: i => i >= notes.length }) });
      if (cdh >= 100) make.push({ text: `Do the coins make 100 dh? Exchange 100 dh for a QR 1 note.` });
    } else make.push({ text: `Touch each one. Count on from ${cmLab(sorted[0])}.`, pic: () => cmRow(sorted, { ring: i => i === 0 }) });
    const see = [];
    if (mixed) see.push({ text: `Draw the notes, then the coins. Biggest first.`, pic: () => cmRow(sorted) },
      { text: `Write the total so far under each note.`, pic: () => cmRow(sorted, { boxes: true, first: `QR ${notes[0].dh / 100}`, restart: notes.length, first2: `${coins[0].dh} dh` }) },
      { text: `Count the coins on their own.` });
    else see.push({ text: same ? `Draw the ${sorted[0].note ? 'notes' : 'coins'}. Count in ${sorted[0].note ? sorted[0].dh / 100 : sorted[0].dh}s. Write the total so far under each.` : `Draw the money, the biggest first. Write the total so far under each.`,
      pic: () => cmRow(sorted, { boxes: true, first: cmLab(sorted[0]) }) });
    if (mixed) see.push({ text: cdh === 100 ? `100 dh is QR 1. Add it to the riyals.` : cdh > 100 ? `Write the riyals and the dirhams. 100 dh is QR 1.` : `Write the riyals and the dirhams.` });
    if (/2 ways/i.test(t)) see.push({ text: notes.length ? `Then write it all in dirhams. QR 1 is 100 dh.` : `Then write it in riyals and dirhams. 100 dh is QR 1.` });
    if (mixed && /write the amount/i.test(t) && /decimal/i.test(String((window.LESSON || {}).id || ''))) see.push({ text: `Then write it with a point: the riyals, a point, then the dirhams in 2 digits.` });   // "Write money using decimals": QR 3.45
    if (quick) return { type: 'count-money', make: [], see: mixed ? see.slice(1, 2) : see.slice(0, 1) };
    return { type: 'count-money', make: K || true ? make : [], see };
  }

  /* ---------------------------------------------------------------- powers-of-10: multiply and divide by 10, 100, 1,000 (G1-G5)
     One or two facts "35 × 10 =", "4,300 ÷ 100 =", "3.4 × 100 =", "Divide 220 by 10". Make it: the number in place value
     counters on a place value chart, then each counter exchanged for one 10 (100, 1,000) times bigger or smaller: gold
     arrows show where each column goes, the new places are dashed and empty. See it: a place value chart with the digits of
     the number, arrows moving every digit 1, 2 or 3 places left (×) or right (÷), and empty boxes for the new digits. No step
     or picture shows the answer. Missing numbers ("÷ 10 = 36"), claims, comparing and stories with no fact are left out. */
  const P10_HD = { 6: 'M', 5: 'HTh', 4: 'TTh', 3: 'Th', 2: 'H', 1: 'T', 0: 'O', '-1': 't', '-2': 'h', '-3': 'th' };
  const P10_COL = { 6: '#5D4037', 5: '#6A1B9A', 4: '#AD1457', 3: '#1565C0', 2: '#2E7D32', 1: '#C98A00', 0: '#d62828', '-1': '#C2185B', '-2': '#00838F', '-3': '#6D4C41' };
  const P10_V = k => k >= 0 ? fmt(10 ** k) : '0.' + '0'.repeat(-k - 1) + '1';
  const P10_W = { 6: ['million', 'millions'], 5: ['hundred thousand', 'hundred thousands'], 4: ['ten thousand', 'ten thousands'], 3: ['thousand', 'thousands'], 2: ['hundred', 'hundreds'], 1: ['ten', 'tens'], 0: ['one', 'ones'], '-1': ['tenth', 'tenths'], '-2': ['hundredth', 'hundredths'], '-3': ['thousandth', 'thousandths'] };
  // digits of a number string by place: {k: digit}, and its places
  function p10Dig(s) { s = s.replace(/,/g, ''); const [i, f = ''] = s.split('.'), d = {}; const ii = i.replace(/^0+(?=\d)/, '');
    [...ii].forEach((c, j) => { d[ii.length - 1 - j] = +c; }); [...f].forEach((c, j) => { d[-1 - j] = +c; }); return d; }
  // the chart: columns hi..lo; o.cnt {k: n} counters; o.arrows k shift (gold arrows from each counter column); o.digits {k: d} top row, o.boxes: an empty row under it with arrows
  function p10Chart(hi, lo, o) {
    const cols = []; for (let k = hi; k >= lo; k--) cols.push(k);
    // 2-3 columns get wide columns; counters (r 20, 3 a row) need 130 (design check, 18 Dec)
    const ll = o.cnt ? Math.max(1, ...cols.filter(k => o.cnt[k]).map(k => P10_V(k).length)) : 1; let cr = ll >= 7 ? 25 : ll >= 6 ? 22 : 20;   // "10,000" needs a bigger counter
    // the chart is never wider than 600, so the player does not shrink it (second design check, 18 Dec): 2 counters a row from 5 columns
    let CW = cols.length <= 3 ? Math.max(108, Math.min(170, 560 / cols.length)) : cols.length > 6 ? 92 : 108; const per = cols.length >= 5 ? 2 : 3; if (o.cnt) CW = Math.max(CW, per * (2 * cr + 4) + 4);
    CW = Math.min(CW, Math.floor(560 / cols.length)); if (o.cnt) cr = Math.min(cr, Math.floor((CW - 4) / per / 2) - 2); const cg = 2 * cr + 4;
    const X0 = 20, W = X0 * 2 + cols.length * CW, xk = k => X0 + (hi - k) * CW;
    const crows = o.cnt ? Math.max(1, ...cols.map(k => Math.ceil((o.cnt[k] || 0) / per))) : 0;
    const head = 40, rowH = o.cnt ? Math.max(118, 26 + crows * cg) : 86, gap = o.boxes ? 90 : 0, big = o.arrows != null && !o.boxes && Math.abs(o.arrows) > 1;
    const H = head + rowH + (o.boxes ? gap + rowH : 0) + (o.arrows != null && !o.boxes ? 64 + (big ? 18 : 0) : 30);
    let s = defs;
    const rowAt = (y, fill) => cols.forEach(k => { s += `<rect x="${xk(k)}" y="${y}" width="${CW}" height="${rowH}" fill="${fill && fill(k) ? fill(k) : '#fff'}" stroke="${INK}" stroke-width="2"/>`; });
    cols.forEach(k => { s += `<rect x="${xk(k)}" y="10" width="${CW}" height="${head - 10}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(xk(k) + CW / 2, 26, P10_HD[k], { size: 18, fill: P10_COL[k] }); });
    rowAt(head, o.newCols ? k => o.newCols.includes(k) ? '#FFFBEA' : null : null);
    if (lo < 0) s += `<circle cx="${xk(0) + CW}" cy="${head + rowH - 14}" r="6" fill="${INK}"/>`;   // the decimal point
    if (o.newCols) o.newCols.forEach(k => { s += `<rect x="${xk(k) + 6}" y="${head + 6}" width="${CW - 12}" height="${rowH - 12}" fill="none" stroke="${GOLD}" stroke-width="2.4" stroke-dasharray="7 5"/>`; });
    if (o.cnt) cols.forEach(k => { const n = o.cnt[k] || 0, lab = P10_V(k), fs = Math.max(11, Math.min(lab.length <= 2 ? 15 : lab.length <= 3 ? 13 : lab.length <= 4 ? 12 : 11, Math.floor((2 * cr - 3) / (0.56 * lab.length))));
      for (let i = 0; i < n; i++) { const cx = xk(k) + CW / 2 + ((i % per) - (per - 1) / 2) * cg, cy = head + 26 + Math.floor(i / per) * cg;
        s += `<circle cx="${cx}" cy="${cy}" r="${cr}" fill="${P10_COL[k]}" stroke="${INK}" stroke-width="1.2"/>` + txt(cx, cy + 1, lab, { size: fs, fill: '#fff' }); } });
    if (o.digits) cols.forEach(k => { if (o.digits[k] != null) s += txt(xk(k) + CW / 2, head + rowH / 2 + 2, o.digits[k], { size: 44, w: 800, fill: INK }); });
    if (o.arrows != null) { const sh = o.arrows, y1 = o.boxes ? head + rowH - 8 : head + rowH + 6;
      const src = o.digits || o.cnt, kk = Object.keys(src).map(Number).filter(k => src[k] && (!o.only || o.only.includes(k))), mx = Math.max(...kk), mn = Math.min(...kk);
      if (o.boxes) { const low = o.from != null ? Math.min(o.from, mn) : mn;   // every digit from the first non-zero one down to the last one that moves (a 0 that lands at the ones or above moves too)
        for (let k = mx; k >= low; k--) { const a = xk(k) + CW / 2, b = xk(k + sh) + CW / 2;
        s += `<path d="M${a} ${y1}L${b} ${head + rowH + gap + 4}" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>`; } }
      else if (Math.abs(sh) === 1) kk.forEach(k => { const a = xk(k) + CW / 2, b = xk(k + sh) + CW / 2;
        s += `<path d="M${a} ${y1}Q${(a + b) / 2} ${y1 + 26} ${b} ${y1}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`; });
      else { const k0 = sh > 0 ? mn : mx, a = xk(k0) + CW / 2, b = xk(k0 + sh) + CW / 2;   // one arrow for a jump of 2 or 3 places
        s += `<path d="M${a} ${y1}Q${(a + b) / 2} ${y1 + 40} ${b} ${y1}" fill="none" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>` + txt((a + b) / 2, y1 + 50, `${Math.abs(sh)} places`, { size: 17, fill: '#6E4300' }); } }
    if (o.boxes) { const y = head + rowH + gap; rowAt(y);
      cols.forEach(k => { if (o.digits2) { if (o.digits2[k] != null) s += txt(xk(k) + CW / 2, y + rowH / 2 + 2, o.digits2[k], { size: 44, w: 800, fill: BLUE }); return; }
        if (o.bx && (k > o.bx[1] || k < o.bx[0])) return;   // boxes only where the answer has a digit (from its highest place, or the ones, down to its lowest place, or the ones)
        s += `<rect x="${xk(k) + CW / 2 - 24}" y="${y + rowH / 2 - 28}" width="48" height="56" rx="6" fill="#fff" stroke="#8893A0" stroke-width="2.4" stroke-dasharray="6 4"/>`; });
      if (lo < 0) s += `<circle cx="${xk(0) + CW}" cy="${y + rowH - 14}" r="6" fill="${INK}"/>`;
      s += txt(W - 24, head + rowH + gap / 2, o.label, { size: 24, fill: '#6E4300', anchor: 'end' }); }   // anchored 24 in from the edge: "× 1,000" is not cut off
    return svg(W, H, s);
  }
  // the lowest place that moves when the digits d move sh places (a 0 that lands at the ones or above moves too), and whether
  // empty places are left between the moved digits and the ones (then "Write 0 in each empty place up to the ones.")
  function p10Move(d, sh) {
    const nz = Object.keys(d).map(Number).filter(q => d[q]), nzMax = Math.max(...nz); let low = Math.min(...nz);
    if (sh < 0) while (d[low - 1] != null && low - 1 + sh >= 0) low--;
    return { from: low, zero: low + sh > 0 || nzMax + sh < 0 };
  }
  // the chart's columns for digits d moved sh places: [lo, hi] or null when it does not fit (M down to thousandths)
  function p10Range(d, sh) { const ks = Object.keys(d).map(Number).filter(q => d[q]); if (!ks.length) return null;
    const nzMin = Math.min(...ks), nzMax = Math.max(...ks), lo = Math.min(nzMin, nzMin + sh, 0), hi = Math.max(nzMax, nzMax + sh, 0);
    return hi > 6 || lo < -3 || hi - lo > 7 ? null : [lo, hi]; }
  // the places of the answer when the digits d move sh places: [lowest, highest], always taking in the ones (the answer boxes)
  function p10Bx(d, sh) { const ks = Object.keys(d).map(Number).filter(q => d[q]); return [Math.min(Math.min(...ks) + sh, 0), Math.max(Math.max(...ks) + sh, 0)]; }
  const p10Parts = d => { const ks = Object.keys(d).map(Number).filter(q => d[q]).sort((x, y) => y - x), ps = ks.map(q => `${d[q]} ${P10_W[q][d[q] === 1 ? 0 : 1]}`);
    return ps.length > 1 ? `${ps.slice(0, -1).join(', ')} and ${ps[ps.length - 1]}` : ps[0]; };
  // a Gattegno chart: rows hi (top) to lo, each 1 to 9 of that place; o.ring [q, v]: the number found (red ring); o.to [q, v]: an arrow down or up to an empty box
  function p10Gattegno(hi, lo, o) {
    const cw = 66, rh = 50, X0 = 16, Y0 = 14, W = X0 * 2 + 9 * cw, rows = []; for (let q = hi; q >= lo; q--) rows.push(q);
    const H = Y0 * 2 + rows.length * rh, cx = v => X0 + (v - 1) * cw + cw / 2, cy = q => Y0 + (hi - q) * rh + rh / 2;
    const lab = (q, v) => q >= 0 ? fmt(v * 10 ** q) : (v * 10 ** q).toFixed(-q);
    let s = defs;
    rows.forEach(q => { for (let v = 1; v <= 9; v++) { const x = X0 + (v - 1) * cw, y = Y0 + (hi - q) * rh, empty = (o.hide || []).some(h => h[0] === q && h[1] === v);   // the answers stay hidden
      s += `<rect x="${x}" y="${y}" width="${cw}" height="${rh}" fill="${q === 0 ? '#FFF1F1' : '#fff'}" stroke="#8893A0" stroke-width="1.6"/>`;
      if (empty) s += `<rect x="${x + 8}" y="${y + 6}" width="${cw - 20}" height="${rh - 12}" rx="5" fill="#fff" stroke="${INK}" stroke-width="2.4" stroke-dasharray="6 4"/>`;
      else { const l = lab(q, v); s += txt(x + cw / 2, y + rh / 2 + 1, l, { size: l.length > 5 ? 13 : l.length > 3 ? 16 : 19, w: 700, fill: P10_COL[q] }); } } });
    if (o.ring) s += `<rect x="${cx(o.ring[1]) - cw / 2 + 6}" y="${cy(o.ring[0]) - rh / 2 + 4}" width="${cw - 22}" height="${rh - 8}" rx="8" fill="none" stroke="${RED}" stroke-width="4"/>`;
    if (o.to) { const x = cx(o.to[1]) + cw / 2 - 7, y1 = cy(o.ring[0]), y2 = cy(o.to[0]), dn = y2 > y1;   // down the right edge of the column, clear of the ring
      s += `<path d="M${x} ${y1}L${x} ${y2 + (dn ? -6 : 6)}" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>`; }
    return svg(W, H, s);
  }
  // hundred flats (base ten): n squares of 10 by 10; plain: squares with 100 written in them (See it)
  function p10Flats(n, plain) {
    const sz = 100, gx = 124, W = Math.max(300, n * gx + 40); let s = '';
    for (let i = 0; i < n; i++) { const x = 20 + 12 + i * gx, y = 20;
      s += `<rect x="${x}" y="${y}" width="${sz}" height="${sz}" fill="${plain ? '#fff' : '#E8F5E9'}" stroke="${plain ? INK : '#2E7D32'}" stroke-width="2.6"/>`;
      if (plain) s += txt(x + sz / 2, y + sz / 2 + 2, '100', { size: 28, w: 800, fill: '#2E7D32' });
      else for (let j = 1; j < 10; j++) s += `<line x1="${x + j * 10}" x2="${x + j * 10}" y1="${y}" y2="${y + sz}" stroke="#2E7D32" stroke-width=".8"/><line x1="${x}" x2="${x + sz}" y1="${y + j * 10}" y2="${y + j * 10}" stroke="#2E7D32" stroke-width=".8"/>`; }
    return svg(W, 140, s);
  }
  // n rows of ten 0.1 counters (or bars of 10 parts); ring: a gold ring round the first column (1 of the 10 groups)
  function p10Tenths(n, ring, bars) {
    const c = 50, X0 = 30, Y0 = 20, W = X0 * 2 + 10 * c, H = Y0 * 2 + n * c; let s = '';
    for (let r = 0; r < n; r++) for (let i = 0; i < 10; i++) { const x = X0 + i * c, y = Y0 + r * c;
      if (bars) s += `<rect x="${x}" y="${y + 6}" width="${c}" height="${c - 12}" fill="#FCE4EC" stroke="${INK}" stroke-width="2"/>`;
      else s += `<circle cx="${x + c / 2}" cy="${y + c / 2}" r="20" fill="${P10_COL['-1']}" stroke="${INK}" stroke-width="1.2"/>` + txt(x + c / 2, y + c / 2 + 1, '0.1', { size: 13, fill: '#fff' }); }
    if (ring) s += `<rect x="${X0 - 4}" y="${Y0 - 2}" width="${c + 8}" height="${n * c + 4}" rx="12" fill="none" stroke="${GOLD}" stroke-width="4"/>`;
    return svg(W, H, s);
  }
  // missing numbers (the chart run backwards): "÷ 10 = 36", "× 100 = 6,500", "10 × = 580", "Find the start number. ÷ 100 = 0.594" (the start),
  // "26 × ☐ = 2,600", "332 ÷ = 0.332" (the power). undefined: not a missing number problem; null: one, but left out.
  function p10Inverse(t, ctx, N, P) {
    const tt = t.replace(/[☐□?_]+/g, ' '), PV = { '10': 1, '100': 2, '1,000': 3, '1000': 3 }, facts = [];
    // "÷ 10 = 52 ÷ 10 = 9": only blanks-first facts after the instruction, so "52 ÷ 10 =" is not a fact (second design check, 18 Dec)
    const seq = new RegExp(`(?:^|[.?!:]\\s)\\s*((?:[×÷]\\s*${P}\\s*=\\s*${N}\\s*){2,3})$`).exec(tt);
    let tail = null;   // "÷ 10 = 6.3 = 29 ÷ 10": a fact to work forward with the blank first, after the missing number
    if (seq) { for (const m of seq[1].matchAll(new RegExp(`([×÷])\\s*${P}\\s*=\\s*${N}`, 'g'))) facts.push({ a: null, op: m[1], p: m[2], r: m[3] }); }
    else {
      const fwd = [...tt.matchAll(new RegExp(`(?<![\\d.,])${N}\\s*[×÷]\\s*${P}(?![\\d,])\\s*=`, 'g'))].length + [...tt.matchAll(new RegExp(`(?<![\\d.,])${P}\\s*×\\s*${N}(?![\\d,.])\\s*=`, 'g'))].length;
      if (fwd) return undefined;   // a fact worked forward (80 ÷ 10 = 8 ÷ 10 =, 24 × 1,000 = ÷ 100 =): the forward kind or nothing
      const RX = new RegExp(`(?:(?<![\\d.,])${N}\\s*)?([×÷])\\s*(?:${P}(?![\\d,.])\\s*)?=\\s*(?:${N}(?![\\d,.]))?`, 'g');
      for (const m of tt.matchAll(RX)) facts.push({ a: m[1], op: m[2], p: m[3], r: m[4], at: m.index });
      for (const m of tt.matchAll(new RegExp(`(?<![\\d.,])${N}\\s*=\\s*([×÷])\\s*${P}(?![\\d,.])(?!\\s*=)`, 'g'))) facts.push({ a: null, op: m[2], p: m[3], r: m[1], rev: true, at: m.index });   // "0.29 = ☐ ÷ 100"
      facts.sort((x, y) => x.at - y.at);
      const tm = new RegExp(`=\\s*${N}\\s*([×÷])\\s*${P}(?![\\d,.])\\s*$`).exec(tt);
      if (tm && facts.length === 1 && !facts[0].rev && tm.index > facts[0].at) tail = { a: tm[1], op: tm[2], p: tm[3] };
    }
    if (!facts.length || !facts.some(f => !f.a || !f.p)) return undefined;
    if (facts.length > 2 || facts.some(f => !f.r || [f.a, f.p].filter(x => !x).length !== 1)) return null;   // a fact to work forward, or two blanks
    facts.forEach(f => { if (!f.p && f.op === '×' && PV[f.a.replace(/,/g, '')] && !PV[String(+f.r.replace(/,/g, '') / +f.a.replace(/,/g, ''))]) { f.p = f.a; f.a = null; f.sw = true; } });   // 10 × ☐ = 580: the start is missing (sw: written power first)
    const num = x => +String(x).replace(/,/g, ''), ok = new Set(facts.concat(tail ? [tail] : []).flatMap(f => [f.a, f.p, f.r].filter(Boolean).map(x => String(num(x)))).concat(['1', '10', '100', '1000']));
    if ((t.match(/\d[\d,]*(?:\.\d+)?/g) || []).some(x => !ok.has(String(num(x))))) return null;
    if (facts.some(f => f.p && f.op === '×' && f.p === '10' && !f.r.includes('.') && num(f.r) <= 120)) return null;   // × 10 = 80: a times-table fact
    const f = facts[0], quick = ctx.mode === 'quick', out = (make, see) => ({ type: 'powers-of-10', make: quick ? [] : make, see: quick ? see.slice(0, 1) : see });
    // the second fact, as typed on the card; "Do the same" only when it is undone the same way (second design check, 18 Dec)
    const PF = x => x.replace('1000', '1,000'), fx = g => g.sw ? `${PF(g.p)} × ☐ = ${g.r}` : g.rev ? `${g.r} = ☐ ${g.op} ${PF(g.p)}` : `${g.a || '☐'} ${g.op} ${g.p ? PF(g.p) : '☐'} = ${g.r}`;
    const dirOf = g => (g.a ? g.op === '×' : g.op === '÷') ? 'left' : 'right';   // which way the digits move to find the blank
    const more = tail ? (() => { const sh2 = tail.op === '×' ? PV[tail.p] : -PV[tail.p], out = [{ text: `Now ☐ = ${tail.a} ${tail.op} ${PF(tail.p)}.` },
        { text: `${tail.op === '×' ? 'Multiply' : 'Divide'} ${tail.a} by ${PF(tail.p)}. Each digit moves ${PV[tail.p] === 1 ? '1 place' : `${PV[tail.p]} places`} to the ${sh2 > 0 ? 'left' : 'right'}.` }];
        if (p10Move(p10Dig(tail.a), sh2).zero) out.push({ text: 'Write 0 in each empty box.' }); return out; })()
      : facts.length > 1 ? (() => { const g = facts[1], same = !g.a === !f.a && g.op === f.op, out = [];
      const zero = !g.a && p10Move(p10Dig(g.r), g.op === '÷' ? PV[g.p] : -PV[g.p]).zero, zero1 = !f.a && p10Move(p10Dig(f.r), f.op === '÷' ? PV[f.p] : -PV[f.p]).zero;
      if (same) { out.push({ text: `Do the same for ${fx(g)}.` }); if (zero && !zero1) out.push({ text: 'Write 0 in each empty box.' }); return out; }
      out.push({ text: `Now ${fx(g)}.` });
      if (!g.a) { out.push({ text: `Work backwards. ${g.op === '÷' ? 'Multiply' : 'Divide'} ${g.r} by ${PF(g.p)}.` }); if (zero) out.push({ text: 'Write 0 in each empty box.' }); }
      else out.push({ text: `${dirOf(g) !== dirOf(f) ? 'This time the digits move' : 'The digits move'} to the ${dirOf(g)}. How many places?` });
      return out; })() : null;
    if (!f.a) {   // the start is missing: undo the operation
      const k = PV[f.p], PP = f.p.replace('1000', '1,000'), sh = f.op === '÷' ? k : -k, back = f.op === '÷' ? '×' : '÷', d = p10Dig(f.r), rg = p10Range(d, sh); if (!rg) return null;
      const [lo, hi] = rg, cnt = {}; Object.keys(d).forEach(q => { if (d[q]) cnt[q] = d[q]; }); if (Object.values(cnt).some(n => n > 9)) return null;
      const newCols = Object.keys(cnt).map(Number).map(q => q + sh).filter(q => !cnt[q]), pl = k === 1 ? '1 place' : `${k} places`, dir = sh > 0 ? 'left' : 'right';
      const mv = p10Move(d, sh), chA = () => p10Chart(hi, lo, { digits: d, arrows: sh, boxes: true, label: `${back} ${PP}`, from: mv.from, bx: p10Bx(d, sh) });
      const make = [{ text: `The end number is ${f.r}. Make ${f.r} with place value counters: ${p10Parts(d)}.`, pic: () => p10Chart(hi, lo, { cnt }) },
        { text: `Work backwards. The start was ${f.op === '÷' ? 'divided' : 'multiplied'} by ${PP}, so ${f.op === '÷' ? 'multiply' : 'divide'} by ${PP}.` },
        { text: `Exchange each counter for one ${PP} times ${sh > 0 ? 'bigger' : 'smaller'}.`, pic: () => p10Chart(hi, lo, { cnt, arrows: sh, newCols }) },
        { text: `Each counter moves ${pl} to the ${dir}.` },
        { text: 'Count the new counters. That is the start number.' }];
      const see = [{ text: `Draw a place value chart. Write ${f.r}.`, pic: () => p10Chart(hi, lo, { digits: d }) },
        { text: `Undo ${f.op} ${PP} with ${back} ${PP}. Each digit moves ${pl} to the ${dir}.`, pic: chA },
        { text: 'Write the digits in their new places.' }];
      if (mv.zero) see.push({ text: 'Write 0 in each empty box.' });
      see.push({ text: `Check: does the start ${f.op} ${PP} make ${f.r}?` });
      if (quick) return { type: 'powers-of-10', make: [], see: [{ text: `Undo ${f.op} ${PP} with ${back} ${PP}. Each digit moves ${pl} to the ${dir}.`, pic: chA }] };
      if (more) { make.push(...more); see.push(...more); }
      return out(make, see);
    }
    // the power is missing: how many places did each digit move?
    const da = p10Dig(f.a), dr = p10Dig(f.r), ka = Object.keys(da).map(Number).filter(q => da[q]), kr = Object.keys(dr).map(Number).filter(q => dr[q]);
    if (!ka.length || ka.length !== kr.length) return null;
    const sh = Math.max(...kr) - Math.max(...ka); if (![1, 2, 3].includes(Math.abs(sh)) || (sh > 0) !== (f.op === '×') || ka.some(q => da[q] !== dr[q + sh])) return null;
    const lo = Math.min(...ka, ...kr, 0), hi = Math.max(...ka, ...kr, 0); if (hi > 6 || lo < -3 || hi - lo > 7) return null;
    const make = [{ text: `Make ${f.a} with place value counters: ${p10Parts(da)}.`, pic: () => p10Chart(hi, lo, { cnt: Object.fromEntries(ka.map(q => [q, da[q]])) }) },
      { text: `Exchange each counter for one 10 times ${sh > 0 ? 'bigger' : 'smaller'}.` },
      { text: `Is it ${f.r} yet? If not, do it again.` },
      { text: `Count the exchanges: 1 is ${f.op} 10, 2 is ${f.op} 100, 3 is ${f.op} 1,000.` }];
    const look = /look at the (?:place value )?chart/i.test(t), way = /\bto the\s*(?:[.☐□_]|$)/i.test(tt.replace(/to the\s+(left|right)\b/gi, ''));   // "The digits moved __ places to the __": the way is asked too
    const pic1 = () => p10Chart(hi, lo, { digits: da, boxes: true, digits2: dr, label: `${f.op} ?` });
    const see = way ? [{ text: look ? 'Look at the place value chart.' : `Draw a place value chart. Write ${f.a}, and ${f.r} under it.`, pic: pic1 },
        { text: 'Which way did each digit move? How many places?' }, { text: `1 place is ${f.op} 10, 2 places ${f.op} 100, 3 places ${f.op} 1,000.` }]
      : [{ text: look ? `Look at the place value chart: ${f.a}, and ${f.r} under it.` : `Draw a place value chart. Write ${f.a}, and ${f.r} under it.`, pic: pic1 },
        { text: `How many places did each digit move to the ${sh > 0 ? 'left' : 'right'}? 1 place is ${f.op} 10, 2 places ${f.op} 100, 3 places ${f.op} 1,000.` }];
    if (more) { make.push(...more); see.push(...more); }
    return out(make, see);
  }
  T.push({ id: 'powers-of-10', match(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '');
    const N = '(\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', P = '(10|100|1,000|1000)';
    const REJ = /true|false|\bsays?\b|\bthinks?\b|correct\?|right\?|circle|compare|[<>]|explain|agree|which|order|\bmethod|halve|half|then divide by [^1]|then multiply by [^1]|times as|of a|°|\bexponent|²|³/i;
    if (REJ.test(t)) return null;
    if (/^(K|G1|G2)$/.test(String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase())) return null;   // G1-G2: no place value counter shift chart (design check, 18 Dec)
    { const r = p10Inverse(t, ctx, N, P); if (r !== undefined) return r; }   // missing numbers: "÷ 10 = 36", "26 × ☐ = 2,600"
    const t0 = t;
    // "7 ÷ 10 = ☐ ÷ 10 = 0.8": a fact, then a missing start (second design check, 18 Dec)
    let inv2 = null; { const m = new RegExp(`(?<![\\d.,])${N}\\s*[×÷]\\s*${P}(?![\\d,])\\s*=\\s*(([×÷])\\s*${P}\\s*=\\s*${N})\\s*$`).exec(t.replace(/[☐□_]+/g, ' '));
      if (m) { inv2 = { op: m[4], p: m[5], r: m[6] }; t = t.replace(/[☐□_]+/g, ' ').slice(0, m.index + m[0].length - m[3].length - (m[0].length - m[0].trimEnd().length)).trim(); } }
    if (/missing/i.test(t0) && !inv2) return null;
    const facts = [];
    for (const m of t.matchAll(new RegExp(`(?<![\\d.,])${N}\\s*([×÷])\\s*${P}(?![\\d,])\\s*=`, 'g'))) facts.push({ a: m[1], op: m[2], p: m[3] });
    for (const m of t.matchAll(new RegExp(`(?<![\\d.,])${P}\\s*×\\s*${N}(?![\\d,.])\\s*=`, 'g'))) facts.push({ a: m[2], op: '×', p: m[1] });
    if (!facts.length) { const m = new RegExp(`\\b(Multiply|Divide) ${N} by ${P}\\b`, 'i').exec(t); if (m) facts.push({ a: m[2], op: /^m/i.test(m[1]) ? '×' : '÷', p: m[3] }); }
    if (!facts.length) { let m = new RegExp(`\\b${P} times the size of ${N}(?![\\d,])`, 'i').exec(t); if (m) facts.push({ a: m[2], op: '×', p: m[1] });   // "What is 10 times the size of 274?"
      else if ((m = new RegExp(`\\bone-tenth (?:the size )?of ${N}(?![\\d,])`, 'i').exec(t))) facts.push({ a: m[1], op: '÷', p: '10' }); }   // "What is one-tenth the size of 430?"
    if (!facts.length || facts.length > 3 || (facts.length === 3 && facts.some(g => g.a !== facts[0].a))) return null;
    // other numbers in the words (not the facts, the powers or a 1): a story or a 2-step: leave it out
    const ok = new Set(facts.flatMap(f => [f.a.replace(/,/g, ''), f.p.replace(/,/g, '')]).concat(['1', '10', '100', '1000']));
    if ((t.match(/\d[\d,]*(?:\.\d+)?/g) || []).some(x => !ok.has(x.replace(/,/g, '')))) return null;
    if (facts.length === 2 && facts[0].a === facts[1].a && facts[0].op === facts[1].op && facts[0].p === facts[1].p) facts.pop();
    if (facts.some(g => g.op === '×' && g.p === '10' && !g.a.includes('.') && +g.a <= 12)) return null;   // 8 × 10: a times-table fact
    const KP = { '10': 1, '100': 2, '1,000': 3, '1000': 3 };
    const f = facts[0], k = KP[f.p], sh = f.op === '×' ? k : -k;
    const d = p10Dig(f.a), ks = Object.keys(d).map(Number); if (!ks.length) return null;
    const nzMin = Math.min(...ks.filter(q => d[q])), nzMax = Math.max(...ks.filter(q => d[q]));
    if (!isFinite(nzMin)) return null;   // 0 × 10
    let lo = Math.min(nzMin, nzMin + sh, 0), hi = Math.max(nzMax, nzMax + sh, 0); if (hi > 6 || lo < -3 || hi - lo > 7) return null;
    { // one chart for all the facts: its columns run over every fact (design check, 18 Dec)
      let l2 = lo, h2 = hi; facts.slice(1).forEach(g => { const r = p10Range(p10Dig(g.a), g.op === '×' ? KP[g.p] : -KP[g.p]); if (r) { l2 = Math.min(l2, r[0]); h2 = Math.max(h2, r[1]); } });
      if (h2 <= 6 && l2 >= -3 && h2 - l2 <= 7) { lo = l2; hi = h2; } }
    const quick = ctx.mode === 'quick';
    const A = f.a, PP = f.p.replace('1000', '1,000'), opW = f.op === '×' ? 'bigger' : 'smaller', dir = f.op === '×' ? 'left' : 'right', pl = k === 1 ? '1 place' : `${k} places`;
    const opV = f.op === '×' ? 'Multiply' : 'Divide';
    const partS = p10Parts(d);
    const cnt = {}; ks.forEach(q => { if (d[q]) cnt[q] = d[q]; });
    if (Object.values(cnt).some(n => n > 9)) return null;
    const exW = ks.filter(q => d[q]).sort((x, y) => y - x).map(q => `each ${P10_V(q)} for a ${P10_V(q + sh)}`);
    const exS = exW.length > 1 ? `${exW.slice(0, -1).join(', ')} and ${exW[exW.length - 1]}` : exW[0];
    const newCols = []; ks.filter(q => d[q]).forEach(q => { if (!cnt[q + sh]) newCols.push(q + sh); });
    const mv = p10Move(d, sh);
    const more = facts.length > 1 ? `Do the same for ${facts.slice(1).map(g => `${g.a} ${g.op} ${g.p.replace('1000', '1,000')}`).join(' and ')}.` : null;
    // a later fact that needs a 0 the first one did not (2.4 ÷ 100, 8 ÷ 10): its own zero step (second design check, 18 Dec)
    const zMore = facts.length > 1 && !mv.zero && facts.slice(1).some(g => p10Move(p10Dig(g.a), g.op === '×' ? KP[g.p] : -KP[g.p]).zero);
    const by1 = new RegExp(`(?<![\\d.,])${A.replace(/[.]/g, '\\.')}\\s*([×÷])\\s*1(?![\\d,.])\\s*=`).exec(t);   // "123 ÷ 1 =" before the facts
    const intA = !A.includes('.'), lead = /place value chart|on the chart/i.test(t) ? 'Look at the place value chart.' : 'Draw a place value chart.';
    const chartArrows = () => p10Chart(hi, lo, { digits: d, arrows: sh, boxes: true, label: `${f.op} ${PP}`, from: mv.from, bx: p10Bx(d, sh) });
    let see = [{ text: `${lead} Write ${A}.`, pic: () => p10Chart(hi, lo, { digits: d }) },
      { text: `${opV} by ${PP}. Each digit moves ${pl} to the ${dir}.`, pic: chartArrows },
      { text: 'Write the digits in their new places.' }];
    if (/\bchain\b/i.test(t) && k > 1) {   // "Complete the chain" (÷ 10 three times): one step per link (second design check, 18 Dec)
      const m1 = p10Move(d, Math.sign(sh)), links = [];
      for (let i = 1; i <= k; i++) links.push({ text: `${i === 1 ? 'First' : 'Then'} ${f.op} 10: each digit moves 1 place to the ${dir}.`, pic: i === 1 ? () => p10Chart(hi, lo, { digits: d, arrows: Math.sign(sh), boxes: true, label: `${f.op} 10`, from: m1.from, bx: p10Bx(d, Math.sign(sh)) }) : undefined });
      see.splice(1, 1, ...links, { text: `${f.op} ${PP} is ${f.op} 10 ${k === 2 ? 'two' : 'three'} times. Each digit moves ${pl} to the ${dir}.`, pic: chartArrows }); }
    if (mv.zero) see.push({ text: 'Write 0 in each empty box.' });
    let make = [
      { text: `Make ${A} with place value counters: ${partS}.`, pic: () => p10Chart(hi, lo, { cnt }) },
      { text: `${opV} by ${PP}. Exchange ${exS}.`, pic: () => p10Chart(hi, lo, { cnt, arrows: sh, newCols }) },
      { text: `Each counter moves ${pl} to the ${dir}.` },
      { text: 'Count the new counters. What number is it?' }];
    const one = facts.length === 1 && intA;
    // ---- the card's own model (design check, 18 Dec)
    if (/Gattegno/i.test(t)) {   // "Use the Gattegno chart. What is 3 ÷ 10? What is 80 ÷ 100?": find the number, go down 1 row for ÷ 10
      const gs = facts.map(g => { const dd = p10Dig(g.a), nz = Object.keys(dd).map(Number).filter(q => dd[q]); return nz.length === 1 ? { q: nz[0], v: dd[nz[0]], m: g.op === '×' ? KP[g.p] : -KP[g.p], g } : null; });
      if (gs.some(x => !x)) return null;
      const gh = Math.max(...gs.map(x => Math.max(x.q, x.q + x.m))), gl = Math.min(...gs.map(x => Math.min(x.q, x.q + x.m))); if (gh - gl > 4 || gh > 6 || gl < -3) return null;
      see = []; const hide = gs.map(x => [x.q + x.m, x.v]);
      gs.forEach((x, i) => { const ud = x.m > 0 ? 'up' : 'down', n = Math.abs(x.m), rw = n === 1 ? '1 row' : `${n} rows`, GP = x.g.p.replace('1000', '1,000');
        see.push({ text: `${i ? 'Now find' : 'Look at the Gattegno chart. Find'} ${x.g.a}.`, pic: () => p10Gattegno(gh, gl, { ring: [x.q, x.v], hide }) });
        see.push({ text: `${x.g.op} ${GP}: go ${ud} ${rw}, in the same column. What number is in the box?`, pic: () => p10Gattegno(gh, gl, { ring: [x.q, x.v], to: [x.q + x.m, x.v], hide }) }); });
      if (more) make.push({ text: more });
      if (quick) return { type: 'powers-of-10', make: [], see: see.slice(1, 2) };
      return { type: 'powers-of-10', make, see };
    }
    if (one && f.op === '÷' && k <= 2 && nzMin >= k && (k === 1 ? /=\s*tens\b|for tens|how many tens/i : /=\s*hundreds\b|how many hundreds|exchange the thousand/i).test(t)) {   // "220 = tens": count the tens
      const up = Object.keys(cnt).map(Number).filter(q => q > k), unit = P10_W[k][1], pv = P10_V(k);
      if (up.length <= 1 && (!up.length || up[0] - 1 === k)) {
        make = [{ text: `Make ${A} with place value counters: ${partS}.`, pic: () => p10Chart(hi, lo, { cnt }) }];
        if (up.length) make.push({ text: /\b1 hundred\s*=\s*(?:[☐□_]\s*)?tens\b/i.test(t) ? `Exchange ${cnt[up[0]] === 1 ? 'the' : 'each'} ${P10_V(up[0])} for ${P10_V(up[0] - 1)}s. How many ${P10_V(up[0] - 1)}s make 1 ${P10_W[up[0]][0]}?` : `Exchange each ${P10_V(up[0])} for ten ${P10_V(up[0] - 1)}s.`, pic: () => p10Chart(hi, lo, { cnt, arrows: -1, only: up, newCols: cnt[up[0] - 1] ? [] : [up[0] - 1] }) });
        make.push({ text: `Count the ${unit}. How many ${pv}s?` }, { text: `The number of ${unit} is ${A} ÷ ${PP}.` });
        if (quick) return { type: 'powers-of-10', make: [], see: [{ text: `${A} ${f.op} ${PP}: each digit moves ${pl} to the ${dir}.`, pic: chartArrows }] };
        return { type: 'powers-of-10', make, see };
      }
    }
    if (one && f.op === '×' && k === 2 && /^[1-9]$/.test(A) && /count the hundreds/i.test(t)) {   // "Count the hundreds. 4 × 100 =": hundred flats
      make = [{ text: `Take ${A} hundred flat${A === '1' ? '' : 's'}.`, pic: () => p10Flats(+A) }, { text: 'Count them in 100s.' }, { text: `${A} hundred${A === '1' ? '' : 's'} is ${A} × 100. What number is it?` }];
      see = [{ text: `Draw ${A} square${A === '1' ? '' : 's'}. Write 100 in each.`, pic: () => p10Flats(+A, true) }, { text: 'Count in 100s.' }];
      if (quick) return { type: 'powers-of-10', make: [], see: see.slice(0, 1) };
      return { type: 'powers-of-10', make, see };
    }
    if (one && f.op === '÷' && k === 1 && /^[1-9]$/.test(A) && /each row is 1 one|1 one is 10 tenths/i.test(t)) {   // "Each row is 1 one. Find 5 ÷ 10.": rows of ten 0.1
      const n = +A, rw = n === 1 ? '1 row' : `${n} rows`;
      make = [{ text: `Make ${rw} of ten 0.1 counters. Each row is 1 one.`, pic: () => p10Tenths(n) },
        { text: 'Divide by 10: share them into 10 equal groups. Each column is 1 group.', pic: () => p10Tenths(n, true) },
        { text: 'Count the counters in 1 group. How many tenths?' }];
      see = [{ text: `Draw ${n === 1 ? 'a bar' : `${n} bars`} of 10 equal parts. Each part is 0.1.`, pic: () => p10Tenths(n, false, true) },
        { text: `Ring 1 part of ${n === 1 ? 'the bar' : 'each bar'}. That is 1 of the 10 groups. How many tenths?`, pic: () => p10Tenths(n, true, true) }];
      if (quick) return { type: 'powers-of-10', make: [], see: see.slice(1, 2) };
      return { type: 'powers-of-10', make, see };
    }
    if (more) { make.push({ text: more }); see.push({ text: more }); if (zMore) { make.push({ text: 'Write 0 in each empty place up to the ones.' }); see.push({ text: 'Write 0 in each empty box.' }); } }
    if (inv2) { const KQ = KP[inv2.p], s2 = inv2.op === '÷' ? KQ : -KQ, st = [{ text: `Now ☐ ${inv2.op} ${inv2.p.replace('1000', '1,000')} = ${inv2.r}.` }, { text: `Work backwards. ${inv2.op === '÷' ? 'Multiply' : 'Divide'} ${inv2.r} by ${inv2.p.replace('1000', '1,000')}.` }];
      if (p10Move(p10Dig(inv2.r), s2).zero) st.push({ text: 'Write 0 in each empty box.' }); make.push(...st); see.push(...st); }
    if (by1) { const w1 = `First, ${A} ${by1[1]} 1. ${by1[1] === '×' ? 'Multiplying' : 'Dividing'} by 1 does not change a number.`; make.unshift({ text: w1 }); see.unshift({ text: w1 }); }
    if (quick) return { type: 'powers-of-10', make: [], see: [{ text: `${A} ${f.op} ${PP}: each digit moves ${pl} to the ${dir}.`, pic: chartArrows }] };
    return { type: 'powers-of-10', make, see };
  } });


  /* ---------------------------------------------------------------- number-line-position: read, place, fill in or estimate whole numbers on a number line (K-G5)
     The number line comes from the card's own picture (one svg: the long line, its tick marks, the number labels, the
     arrows and the empty boxes) and the problem's words. Kinds: arrow (what number is the arrow pointing to, exact or
     estimate), fill (write the missing numbers in the card's own boxes), place (draw an arrow to 600, estimate where 45
     goes), interval (what is each interval worth, how many intervals), half (halfway or the midpoint). Make it (K-G3
     always, as the cards: a floor number line or a paper strip, a counter or a counting stick): the ends, the equal
     steps, the counter moved along. See it: its own number line with the card's labels, the intervals counted, each
     mark's value found; the unknown is an empty box and no step or picture gives the answer (an end that is a box on the
     card is a box here too). K and G1 say "jumps" unless the card says "interval". Claims (Saad says), choices, letters
     to match, "what could it be" and fractions stay out. Fable design check 18 Dec: 22 faults fixed. */
  const NL_WORD = { zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };
  const nlWords = t => t.replace(/\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:-(one|two|three|four|five|six|seven|eight|nine))?\b/gi, (q, a, b) => String(NL_WORD[a.toLowerCase()] + (b ? NL_WORD[b.toLowerCase()] : 0)))
    .replace(/\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)\b/gi, q => String(NL_WORD[q.toLowerCase()]));
  // read the card's number line: {Y, ticks [x], lab [{x, v, red}], arrows [{x, letter}], boxes [x] (under the line), boxUp [x] (over it), val(x), xv(v), step, lo, hi, snap(v)}
  function nlRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], A = (e, k) => parseFloat(e.getAttribute(k)), lines = [...S.querySelectorAll('line')];
    const hz = lines.filter(l => Math.abs(A(l, 'y1') - A(l, 'y2')) < .5).sort((a, b) => Math.abs(A(b, 'x2') - A(b, 'x1')) - Math.abs(A(a, 'x2') - A(a, 'x1')));
    if (!hz.length) return null; const M = hz[0], Y = A(M, 'y1'), L0 = Math.min(A(M, 'x1'), A(M, 'x2')), L1 = Math.max(A(M, 'x1'), A(M, 'x2'));
    if (L1 - L0 < 200 || hz.slice(1).some(l => Math.abs(A(l, 'x2') - A(l, 'x1')) > 200)) return null;   // one long line only (not a double line or a bar)
    const dark = c => !c || /^#(2|1|0|3)[0-9a-f]{2}([0-9a-f]{3})?$|^#?(222|111|000|333|black)$/i.test(c);
    const vt = lines.filter(l => Math.abs(A(l, 'x1') - A(l, 'x2')) < .5), across = l => Math.min(A(l, 'y1'), A(l, 'y2')) < Y && Math.max(A(l, 'y1'), A(l, 'y2')) > Y;
    let tk = vt.filter(l => across(l) && dark(l.getAttribute('stroke'))).map(l => ({ x: A(l, 'x1'), len: Math.abs(A(l, 'y2') - A(l, 'y1')) }));
    const marks = vt.filter(l => across(l) && !dark(l.getAttribute('stroke'))).map(l => A(l, 'x1'));
    const texts = [...S.querySelectorAll('text')].map(e => ({ x: A(e, 'x'), y: A(e, 'y'), s: e.textContent.trim(), red: !dark(e.getAttribute('fill')) }));
    const lab = texts.filter(q => q.y > Y && /^\d{1,3}(,\d{3})*$|^\d+$/.test(q.s)).map(q => ({ x: q.x, v: +q.s.replace(/,/g, ''), red: q.red }));
    if (texts.some(q => /\/|\d\.\d|[¼½¾]/.test(q.s))) return null;   // fractions and decimals: other types
    const arrows = [];   // a pointer: a 3-point polygon over the line, pointing down, with its tip in the middle (jump arrowheads on arcs are not pointers)
    [...S.querySelectorAll('polygon')].forEach(pg => { const pts = pg.getAttribute('points').trim().split(/[\s]+/).map(q => q.split(',').map(Number)); if (pts.length !== 3) return;
      const cy = pts.reduce((a, q) => a + q[1], 0) / 3; if (cy > Y - 4) return;   // the line's own end arrows sit on the line
      const tip = pts.reduce((a, q) => q[1] > a[1] ? q : a), base = pts.filter(q => q !== tip); if (base.length !== 2) return;
      if (Math.abs(base[0][1] - base[1][1]) > .6 || base[0][1] > tip[1] - 2 || Math.abs((base[0][0] + base[1][0]) / 2 - tip[0]) > 1.2) return;
      arrows.push({ x: tip[0] }); });
    texts.filter(q => /^[A-E]$/.test(q.s) && q.y < Y).forEach(q => { const a = arrows.reduce((b, r) => !b || Math.abs(r.x - q.x) < Math.abs(b.x - q.x) ? r : b, null); if (a && Math.abs(a.x - q.x) < 30) a.letter = q.s; });
    const rects = [...S.querySelectorAll('rect')], boxes = rects.filter(r => A(r, 'y') > Y).map(r => A(r, 'x') + A(r, 'width') / 2), boxUp = rects.filter(r => A(r, 'y') + A(r, 'height') < Y).map(r => A(r, 'x') + A(r, 'width') / 2);
    // short ticks between the long ones (the card's 1s between its 2s) are left out when nothing sits on them
    const mx = Math.max(...tk.map(q => q.len)), minor = tk.filter(q => q.len < mx * .75);
    if (minor.length && tk.length - minor.length >= 3) { const near = x => minor.some(q => Math.abs(q.x - x) < 3);
      if (!lab.some(q => near(q.x)) && !boxes.some(near) && !arrows.some(a => near(a.x))) tk = tk.filter(q => !minor.includes(q)); }
    const lb = lab.slice().sort((a, b) => a.x - b.x); if (lb.length < 2) return null;
    const a = lb[0], b = lb[lb.length - 1]; if (b.x - a.x < 20 || b.v <= a.v) return null;
    const k = (b.v - a.v) / (b.x - a.x), val = x => a.v + (x - a.x) * k, xv = v => a.x + (v - a.v) / k;
    if (lb.some(q => Math.abs(val(q.x) - q.v) > (b.v - a.v) * .01)) return null;
    // the step: the span over the intervals, made nice (1, 1.25, 2, 2.5 or 5 times a power of 10); the drawn x positions are rounded in the card
    const niceOf = v => { if (!(v > 0)) return null; const e = 10 ** Math.floor(Math.log10(v)); let best = null; [1, 1.25, 2, 2.5, 5, 10].forEach(c => { const q = c * e; if (!best || Math.abs(q - v) < Math.abs(best - v)) best = q; }); return Math.abs(best - v) <= v * .03 ? best : null; };
    const q0 = v => { const e = 10 ** Math.max(0, Math.floor(Math.log10(Math.max(1, (b.v - a.v) / 20)))); return Math.round(v / e) * e; };
    const fit = ticks => { const t0 = ticks.length ? q0(val(ticks[0])) : a.v, t1 = ticks.length ? q0(val(ticks[ticks.length - 1])) : b.v;
      let step = null; if (ticks.length >= 3) { step = niceOf((t1 - t0) / (ticks.length - 1)); if (!step || !Number.isInteger(step)) return null;
        if (ticks.some((x, i) => i && Math.abs(val(x) - val(ticks[i - 1]) - step) > step * .08)) return null;
        if (Math.abs(t0 + step * (ticks.length - 1) - t1) > step * .05) return null; }
      return { ticks, t0, t1, step }; };
    // a colored mark on the line (a red halfway mark) counts as a tick when it keeps the marks equal
    const dk = tk.map(q => q.x).sort((a, b) => a - b), withM = dk.concat(marks.filter(x => !dk.some(d => Math.abs(d - x) < 3))).sort((a, b) => a - b);
    const F0 = (marks.length && fit(withM)) || fit(dk); if (!F0) return null;
    const { ticks, t0, t1, step } = F0;
    const snap = v => t0 + Math.round((v - t0) / (step || 1)) * (step || 1);
    return { Y, ticks, lab, arrows, boxes, boxUp, marks, val, xv, step, lo: t0, hi: step ? t0 + step * (ticks.length - 1) : t1, snap };
  }
  // our own number line, lo to hi, marks every st; o.show [v] labels printed, o.red [v] in red boxes, o.gray (every other mark labeled in gray), o.box [v] empty boxes
  // under the line, o.arrows [{v, letter}] (red, from above), o.counts (interval numbers 1, 2, 3 ... in gold), o.half (halfway dashed), o.hl [a, b] a gold bracket over a to b, o.cap.
  // One font size for the whole line (16 px at the least); labels that would touch go on 2 rows; the ends leave room for their labels.
  function nlDraw(lo, hi, st, o) {
    o = o || {}; const W = 640, Y = 110, n = st ? Math.round((hi - lo) / st) : 1;
    const vals = []; for (let i = 0; i <= n; i++) vals.push(lo + i * (st || (hi - lo)));
    const box = new Set(o.box || []), red = new Set(o.red || []), show = new Set(o.show || []);
    const labs = vals.filter(v => !box.has(v) && (red.has(v) || show.has(v) || o.gray));
    const wOf = (v, fs) => fmt(v).length * fs * .6 + (red.has(v) ? 16 : 0), bw = v => Math.max(44, fmt(v).length * 13);
    const endW = v => box.has(v) ? bw(v) : labs.includes(v) ? wOf(v, 22) : 0;
    const x0 = Math.max(50, endW(lo) / 2 + 12), x1 = W - Math.max(50, endW(hi) / 2 + 12), sp = (x1 - x0) / n, X = v => x0 + (v - lo) / (hi - lo) * (x1 - x0);
    // one size: the biggest that lets each pair of neighbors fit, 16 to 22; if 16 does not fit, every second label drops a row
    let fs = 22; for (let i = 1; i < labs.length; i++) { const d = X(labs[i]) - X(labs[i - 1]), L = fmt(labs[i]).length + fmt(labs[i - 1]).length; fs = Math.min(fs, (d - 8) / (L * .3)); }
    fs = Math.max(16, Math.min(22, fs));
    const rw = []; labs.forEach((v, i) => { rw.push(i && !rw[i - 1] && X(v) - X(labs[i - 1]) < (wOf(v, fs) + wOf(labs[i - 1], fs)) / 2 + 6 ? 1 : 0); });   // a label that would touch the one before it drops a row
    const two = rw.some(Boolean), row = v => rw[labs.indexOf(v)] ? 28 : 0;
    let s = defs + `<line x1="${x0 - 22}" x2="${x1 + 22}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    vals.forEach((v, i) => { const end = i === 0 || i === n; s += `<line x1="${X(v)}" x2="${X(v)}" y1="${Y - (end ? 16 : 11)}" y2="${Y + (end ? 16 : 11)}" stroke="${INK}" stroke-width="${end ? 3 : 2.2}"/>`; });
    if (o.counts) for (let i = 0; i < n; i++) s += txt(X(vals[i]) + sp / 2, Y - 22, i + 1, { size: n > 12 ? 14 : 17, fill: GOLD });
    if (o.hl) { const [a, b] = o.hl; s += `<path d="M${X(a)} ${Y - 26}V${Y - 36}H${X(b)}V${Y - 26}" fill="none" stroke="${GOLD}" stroke-width="3"/>` + (o.hlLab ? txt((X(a) + X(b)) / 2, Y - 50, o.hlLab, { size: 19, fill: '#6E4300' }) : ''); }
    const under = (o.arrows || []).length > 0, lowRow = two ? 28 : 0;
    if (o.half != null) s += `<line x1="${X(o.half)}" x2="${X(o.half)}" y1="${Y - 34}" y2="${Y + 18}" stroke="${SEE}" stroke-width="3" stroke-dasharray="6 4"/>` + txt(X(o.half), under ? Y + 72 + lowRow : Y - 46, 'halfway', { size: 17, fill: SEE });
    labs.forEach(v => { const y = Y + 38 + row(v);
      if (red.has(v)) s += `<rect x="${X(v) - wOf(v, fs) / 2}" y="${y - 18}" width="${wOf(v, fs)}" height="34" rx="6" fill="#FDECEC" stroke="${RED}" stroke-width="2.4"/>` + txt(X(v), y, fmt(v), { size: fs, fill: RED });
      else if (show.has(v)) s += txt(X(v), y, fmt(v), { size: fs, w: 700 }); else s += txt(X(v), y, fmt(v), { size: fs, w: 500, fill: '#7A8594' }); });
    (o.box || []).forEach(v => { const free = st && !box.has(v - st) && !box.has(v + st) && !labs.includes(v - st) && !labs.includes(v + st), w = Math.min(bw(v), Math.max(34, free ? sp * 1.8 : sp - 6)); s += `<rect x="${X(v) - w / 2}" y="${Y + 20}" width="${w}" height="34" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`; });
    (o.arrows || []).forEach(a => { const x = X(a.v); s += `<line x1="${x}" x2="${x}" y1="${Y - 78}" y2="${Y - 16}" stroke="${RED}" stroke-width="4"/><polygon points="${x - 9},${Y - 22} ${x + 9},${Y - 22} ${x},${Y - 6}" fill="${RED}"/>`;
      if (a.box) { const w = Math.max(56, fmt(Math.round(hi)).length * 13); s += `<rect x="${x - w / 2}" y="${Y - 118}" width="${w}" height="36" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`; if (a.letter) s += txt(x - w / 2 - 16, Y - 100, a.letter, { size: 20, fill: RED }); }
      else if (a.letter) s += txt(x, Y - 90, a.letter, { size: 20, fill: RED }); });
    (o.marks || []).forEach(v => { s += `<line x1="${X(v)}" x2="${X(v)}" y1="${Y - 20}" y2="${Y + 20}" stroke="${BLUE}" stroke-width="4"/>`; });
    let bot = Y + 58 + lowRow; if (o.half != null && under) bot = Y + 84 + lowRow;
    if (o.cap) { s += txt(W / 2, bot + 14, o.cap, { size: 18, fill: '#6E4300' }); bot += 30; }
    const top = (o.arrows || []).some(a => a.box) ? Y - 124 : (o.arrows || []).some(a => a.letter) ? 0 : under ? 14 : o.hl ? Y - 66 : (o.half != null || o.counts) ? Y - 60 : Y - 32;
    return svgV(W, top, bot + 14 - top, s);
  }
  T.push({ id: 'number-line-position', match(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '');
    if (/true|false|\bsays?\b|\bthinks?\b|correct\?|right\?|\bcircle\b|\bwho\b|\bmatch\b|explain|agree|mistake|could (it|the number|each arrow|\w+['’]s number) (be|show)|what could|spills|paint|better|\bwhy\b|letters|fraction|decimal|\b(cm|mm|kg|g|ml|l|m|km)\b|°|temperature|scale|ruler|jump|add|subtract|\+|−|[<>]|\bclosest\b|\b1 (more|less)\b|points to \d|\d (more|less)\b/i.test(t)) return null;
    const NLW = /number line|arrow|interval|halfway|midpoint|the marks|missing numbers?|hidden|fill the gaps|where .* (goes|belongs?)|\b(find|write) [A-E]\b|values? of [A-E]\b|^(1\. )?complete\b|^write the number\.?$|the start is/i;
    if (!NLW.test(t)) return null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    if (/scale|negative|zero|fraction|mixed|tenth|hundredth|decimal|coordinate|quadrant|plot|measure|length|metre|meter|mass|capacity|(^|-)time(-|$)|angle|turn/.test(lid) || /double number line/i.test(t)) return null;   // scales, negatives, fractions, decimals and measures are other types
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), K = G === 'K', g13 = /^(K|G?[123])$/.test(G), quick = ctx.mode === 'quick', low = /^(K|G?1)$/.test(G), g02 = /^(K|G?[12])$/.test(G);
    const cardT = [(ctx.card || {}).tp || ''].concat((ctx.card || {}).make || [], (ctx.card || {}).see || []).join(' ');
    const IV = low && !/interval/i.test(t + ' ' + cardT) ? 'jump' : 'interval', IVs = IV + 's';   // K and G1: "jumps"
    const out = (make, see, qk) => ({ type: 'number-line-position', make: quick ? [] : make, see: quick ? (qk ? [qk] : see.slice(0, 1)) : see, full: g13 });
    const tn = nlWords(t), F = v => fmt(v);
    const halfBlank = /halfway is\s*(?:\.|$)|midpoint is\s*(?:\.|$)/i.test(t);
    // ---- halfway or the midpoint between two numbers in the words: "What is halfway between 2,000 and 3,000?", "Find the midpoint of 800 and 900."
    let m = /(?:halfway|midpoint|half way)(?: point)? (?:between|of) (\d{1,3}(?:,\d{3})+|\d+) and (\d{1,3}(?:,\d{3})+|\d+)/i.exec(tn);
    const nl = nlRead(ctx.el);
    const halfSteps = (a, b, st) => {   // the halfway steps for a to b (st: the marks to draw, or 0)
      const mid = (a + b) / 2, nh = st ? Math.round((b - a) / st) : 0, cnt = low && nh >= 2 && nh % 2 === 0;
      const make = [{ text: `Write ${F(a)} and ${F(b)} at the ends of a paper strip.`, pic: () => nlDraw(a, b, 0, { show: [a, b] }) },
        { text: `Fold it in half, so the ends meet. Put a counter on the fold.`, pic: () => nlDraw(a, b, 0, { show: [a, b], half: mid, box: [] }) }];
      const see = cnt ? [{ text: `Look at the ends: ${F(a)} and ${F(b)}.`, pic: () => nlDraw(a, b, st, { show: [a, b] }) },
          { text: `Count the marks from each end, 1 at a time. Where do they meet? Write that number in the box.`, pic: () => nlDraw(a, b, st, { show: [a, b], box: [mid] }) }]
        : [{ text: `Draw a number line from ${F(a)} to ${F(b)}. The gap is ${F(b - a)}.`, pic: () => nlDraw(a, b, 0, { show: [a, b], hl: [a, b], hlLab: F(b - a) }) },
          { text: `What is half of ${F(b - a)}? Count on that much from ${F(a)}. Halfway is ?`, pic: () => nlDraw(a, b, 0, { show: [a, b], half: mid, box: [mid] }) }];
      const qk = { text: cnt ? `Count the marks from each end of ${F(a)} to ${F(b)}. Where do they meet?` : `${F(a)} to ${F(b)}: the gap is ${F(b - a)}. What is half of ${F(b - a)}? Count on that much from ${F(a)}.`, pic: see[1].pic };
      return { make, see, qk };
    };
    if (m && !(nl && nl.arrows.length)) {
      const a = +m[1].replace(/,/g, ''), b = +m[2].replace(/,/g, ''); if (b <= a || (b - a) % 2) return null;
      const st = nl && nl.lo === a && nl.hi === b && nl.step ? nl.step : (b - a <= 20 ? 1 : 0), h = halfSteps(a, b, st);
      return out(h.make, h.see, h.qk);
    }
    if (!nl || nl.ticks.length < 2) return null;
    const { lo, hi, step } = nl, n = step ? Math.round((hi - lo) / step) : 1; if (hi <= lo || n > 20 || !Number.isInteger(lo) || !Number.isInteger(hi)) return null;
    const cs = /count in ([\d,]+)s/i.exec(t); if (cs && step && +cs[1].replace(/,/g, '') !== step) return null;   // the words and the marks must agree
    const boxV = [...new Set(nl.boxes.map(x => nl.snap(nl.val(x))))];
    const given = [...new Set(nl.lab.map(q => nl.snap(q.v)))], ends = [lo, hi];
    const kLo = given.includes(lo), kHi = given.includes(hi), first = Math.min(...given);
    const tool = K ? 'floor number line' : g13 ? (n === 10 ? 'counting stick' : 'paper strip number line') : 'paper strip number line';
    const endsTxt = kLo && kHi;
    const mk0 = n === 1 ? { text: `Write ${F(lo)} and ${F(hi)} at the ends of a paper strip. Fold it in half to find halfway.`, pic: () => nlDraw(lo, hi, 0, { show: ends, half: (lo + hi) / 2 }) }
      : K ? { text: endsTxt ? `Make a floor number line: ${F(lo)} at the start, ${F(hi)} at the end, ${n} equal jumps.` : `Make a floor number line with ${n + 1} marks. Put down cards for the numbers you can see.`, pic: () => nlDraw(lo, hi, step, { show: given }) }
      : tool === 'counting stick' ? { text: endsTxt ? `Hold a counting stick. Call one end ${F(lo)} and the other end ${F(hi)}. It has 10 equal parts.` : `Hold a counting stick. It has 10 equal parts. Name the marks you can see on the card.`, pic: () => nlDraw(lo, hi, step, { show: given }) }
      : { text: endsTxt ? `Write ${F(lo)} and ${F(hi)} at the ends of a paper strip. Mark ${n} equal parts.` : `Mark ${n} equal parts on a paper strip. Write the numbers you can see.`, pic: () => nlDraw(lo, hi, step, { show: given }) };
    const askInt = /each (?:interval|mark) is(?! worth\s*\d)(?: worth)?(?!\s*\d)|goes up in(?!\s*\d)|go up in\?|counts up in s|value of each interval|what is each interval worth|÷\s*=\s*each/i.test(t);   // the interval is asked: never say it
    const giveInt = /each (?:interval|mark) is (?:worth )?\d/i.test(t);
    const askCount = /there are\s*intervals|how many intervals|count the intervals/i.test(t);   // the number of intervals is asked: never say it
    const intSay = IV === 'jump' ? (K ? `How big is each jump?` : `How big is each jump?`) : `Find the value of 1 interval.`;
    const countStep = step && endsTxt && n > 1 ? { text: askCount ? `Count the ${IVs} from ${F(lo)} to ${F(hi)}. Touch each one as you count.` : `Count the ${IVs} from ${F(lo)} to ${F(hi)}: ${n}.${low || askInt || giveInt ? '' : ` Each interval is ${F(hi - lo)} ÷ ${n}.`}`, pic: () => nlDraw(lo, hi, step, { show: given, counts: !askCount }) } : null;
    const intStep = step && endsTxt ? { text: IV === 'jump' ? `How big is each jump? ${n} equal jumps make ${F(hi - lo)}.` : `Find the value of 1 interval: ${F(hi - lo)} ÷ ${askCount ? 'the number of intervals' : n}.`, pic: () => nlDraw(lo, hi, step, { show: given, hl: [lo, hi], hlLab: F(hi - lo) }) } : null;
    const askB = /between\s*(?:and\b|_|\.|$)|is between and|closer to\s*than/i.test(t);   // "It is between and ": the 2 marks are asked
    const inS = askInt ? `1 ${IV} at a time` : step === 1 && K ? '1 at a time' : `in ${F(step)}s`;
    const from = v => given.filter(g => g < v).reduce((a, g) => Math.max(a, g), lo);   // the nearest number the card prints before v
    const letterAsk = /\b(?:find|write) ([A-E])\b/i.exec(t);
    const fillW = /fill in|fill the gaps|hidden|complete|missing numbers?|label the marks|write the numbers? on/i;
    const placeW = /draw (an )?arrows?|where .* (goes|go|belongs?)|show where/i;
    const askStep = (askInt || askCount) && !giveInt && !nl.arrows.length && !(boxV.length && fillW.test(t)) && !placeW.test(t) && step;
    // ---- what is each interval worth / how many intervals (no arrows and no boxes)
    if (askStep) {
      if (!endsTxt) return null;
      const make = [mk0, { text: IV === 'jump' ? `Count the equal jumps. Share ${F(hi - lo)} into that many jumps.` : `Count the equal parts. Share ${F(hi - lo)} into that many parts.` }];
      const see = [{ text: askCount ? `Count the ${IVs} from ${F(lo)} to ${F(hi)}. Touch each one as you count.` : `Count the ${IVs}. Then find ${F(hi - lo)} ÷ the number of ${IVs}.`, pic: () => nlDraw(lo, hi, step, { show: given, counts: !askCount }) }];
      if (!askCount) see.unshift({ text: `Look at the ends: ${F(lo)} and ${F(hi)}. The gap is ${F(hi - lo)}.`, pic: () => nlDraw(lo, hi, step, { show: given, hl: [lo, hi], hlLab: F(hi - lo) }) });
      if (askCount && askInt) see.push({ text: `Find ${F(hi - lo)} ÷ the number of ${IVs}. That is 1 ${IV}.` });
      return out(make, see, see[see.length > 1 && !askCount ? 1 : 0]);
    }
    // ---- the arrows: read (exact) or estimate
    const arrowAsk = nl.arrows.length >= 1 && nl.arrows.length <= 3 && !/\bdraw\b/i.test(t) && (
      (/arrow/i.test(t) && /points?|pointing|number at|numbers at|at the arrow|values? of|show\b|estimate the (number|value)|what is \w+['’]s number/i.test(t)) || letterAsk || /values? of [A-E]\b/i.test(t) || /^write the number\.?$/i.test(t) || (fillW.test(t) && !boxV.length));
    if (arrowAsk) {
      let av = nl.arrows.map(a => ({ v: nl.val(a.x), letter: a.letter })).sort((a, b) => a.v - b.v);
      if (letterAsk) { av = av.filter(a => a.letter === letterAsk[1].toUpperCase()); if (av.length !== 1) return null; }
      const estW = /estimate|about|≈/i.test(t), sp = step || hi - lo;
      // each arrow: on a mark (exact), very close to a mark (estimate: which mark), halfway between 2 marks, or between 2 marks
      const A2 = av.map(a => { const sv = step ? nl.snap(a.v) : (Math.abs(a.v - lo) < Math.abs(a.v - hi) ? lo : hi), off = Math.abs(a.v - sv) / sp;
        const lo2 = step ? lo + Math.floor((a.v - lo + 1e-6) / step) * step : lo, hi2 = Math.min(hi, lo2 + sp), mid = (lo2 + hi2) / 2;
        const kind = step && off <= .02 && !estW ? 'on' : step && off <= .15 ? 'near' : Math.abs(a.v - mid) < sp * .06 ? 'half' : 'between';
        return { v: a.v, letter: a.letter, kind, sv, a: lo2, b: hi2, mid, show: kind === 'on' || kind === 'near' ? sv : Math.min(hi, Math.max(lo, a.v)) }; });
      const name = x => x.letter ? `arrow ${x.letter}` : av.length > 1 ? `the ${['first', 'second', 'third'][A2.indexOf(x)]} arrow` : 'the arrow';
      const Cap = s => s[0].toUpperCase() + s.slice(1);
      const arrows = A2.map(x => ({ v: x.show, letter: x.letter, box: !(x.kind === 'on' || x.kind === 'near') || given.includes(x.sv) }));
      const under = A2.filter(x => x.kind === 'on' || x.kind === 'near').map(x => x.sv).filter(v => !given.includes(v));   // a mark under an arrow is a box, never a label
      const unl = step ? vals0(lo, hi, step).filter(v => !given.includes(v) && !under.includes(v)) : [];
      const make = [mk0];
      A2.forEach((x, i) => { if (i > 0 && quick) return;
        make.push({ text: `Put a counter where ${name(x)} points.`, pic: () => nlDraw(lo, hi, step, { show: given, marks: [x.show] }) });
        if (i === 0) make.push({ text: x.kind === 'on' ? (askInt ? `${intSay} Then start at ${F(from(x.sv))}. Count on 1 ${IV} at a time to the counter.` : K ? `Start at ${F(from(x.sv))}. Step on each mark to the counter. Count your steps.` : `Start at ${F(from(x.sv))}. Touch each mark and count on ${inS} to the counter.`)
          : x.kind === 'near' ? `Which mark is the counter next to?` : x.kind === 'half' ? `Which 2 marks is the counter between? Is it halfway between them?` : `Which 2 marks is the counter between? Is it nearer the start or the end of that part?` }); });
      const see = [];
      if (countStep && !askB && !K && n > 2) see.push(countStep);
      if (askInt && intStep) see.push(intStep);
      if (!askInt && !askB && n > 2 && unl.length && A2.some(x => x.kind !== 'on')) see.push({ text: IV === 'jump' ? `Write the number at each mark: count on ${inS} from ${F(lo)}.` : `Write the value of each mark: count on in ${F(step)}s from ${F(lo)}.`, pic: () => nlDraw(lo, hi, step, { gray: true, show: given, box: under, arrows }) });
      A2.forEach(x => { const N = name(x), pic = () => nlDraw(lo, hi, step, { show: given, box: under, arrows });
        if (x.kind === 'on' && given.includes(x.sv)) see.push({ text: `${Cap(N)} points to a mark with a number. Read it. Write it in the box.`, pic });
        else if (x.kind === 'on') see.push({ text: av.length > 1 || x.letter ? `${Cap(N)}: start at ${F(from(x.sv))}. Count on ${inS} to its mark. Write the number in the box.` : `Start at ${F(from(x.sv))}. Count on ${inS} to the arrow. Write the number in the box.`, pic });
        else if (x.kind === 'near') see.push({ text: `${Cap(N)} is very close to a mark. Which mark? Write it in the box.`, pic });
        else if (askB || askInt) see.push({ text: x.kind === 'half' ? `Which 2 marks is ${N} between? It is halfway between them. What number is halfway?` : `Which 2 marks is ${N} between? Is it before or after halfway between them? Estimate the number.`, pic: () => nlDraw(lo, hi, step, { show: given, box: under, arrows }) });
        else if (x.kind === 'half') see.push({ text: `${Cap(N)} is halfway between ${F(x.a)} and ${F(x.b)}. What number is halfway?`, pic: () => nlDraw(lo, hi, step, { show: given.concat([x.a, x.b]).filter(v => !under.includes(v)), box: under, arrows }) });
        else if (n === 2) { const h2 = (lo + hi) / 2; see.push({ text: `The middle mark is halfway${given.includes(h2) ? '' : `: ${F(h2)}`}. Is ${N} before or after halfway? Is it near an end or near halfway? Estimate the number.`, pic: () => nlDraw(lo, hi, step, { show: given, half: h2, box: under, arrows }) }); }
        else { const nh = Math.round((x.b - x.a) / sp), mInt = Number.isInteger(x.mid) && !(g02 && !Number.isInteger(x.mid));
          see.push({ text: mInt ? `${Cap(N)} is between ${F(x.a)} and ${F(x.b)}. Halfway is ${F(x.mid)}. Is it before or after halfway? Estimate the number.` : `${Cap(N)} is between ${F(x.a)} and ${F(x.b)}. Is it nearer ${F(x.a)} or ${F(x.b)}? Estimate the number.`, pic: () => nlDraw(lo, hi, step, { show: given.concat([x.a, x.b]).filter(v => !under.includes(v)), half: mInt && nh === 1 ? x.mid : null, box: under, arrows }) }); } });
      const x0 = A2[0], qk = { text: x0.kind === 'on' ? (askInt ? `${intSay} Then count on from ${F(from(x0.sv))} to the arrow.` : `Count on ${inS} from ${F(from(x0.sv))} to the arrow.`) : x0.kind === 'near' ? `The arrow is very close to a mark. Which mark?` : x0.kind === 'half' ? `The arrow is halfway between 2 marks. What number is halfway?` : `Which 2 marks is the arrow between? Is it before or after halfway? Estimate.`, pic: () => nlDraw(lo, hi, step, { show: given, box: under, arrows }) };
      return out(make, see, qk);
    }
    // ---- fill in the missing numbers in the card's own boxes / label the marks
    if (fillW.test(t) && step && boxV.length && !nl.arrows.length) {
      const filled = nl.lab.filter(q => boxV.includes(nl.snap(q.v))).map(q => nl.snap(q.v));   // a box the card fills in (blue) is a given number
      const miss = boxV.filter(v => !filled.includes(v)).sort((a, b) => a - b); if (!miss.length) return null;
      const known = given, f0 = Math.min(...known), before = miss.filter(v => v < f0), after = miss.filter(v => v > f0);
      const make = [mk0];
      if (after.length) make.push({ text: K ? `Start at ${F(f0)}. Step on each mark and say the numbers.` : `Start at ${F(f0)}. Touch each mark and count on ${inS}. Say each number.` });
      if (before.length) make.push({ text: after.length ? (K ? `Go back to ${F(f0)}. Step back and say the numbers.` : `Go back to ${F(f0)}. Count back ${inS} to the start.`) : (K ? `Start at ${F(f0)}. Step back and say the numbers.` : `Start at ${F(f0)}. Count back ${inS} to the start.`) });
      const see = [];
      if (countStep && !K) see.push(countStep);
      if (askInt && intStep) see.push(intStep);
      const say = askInt ? `Count on from ${F(f0)}, 1 ${IV} at a time.` : step === 1 ? `Each mark is 1 more. Count on from ${F(f0)}.` : `Each ${IV} is ${F(step)}. Count on from ${F(f0)} in ${F(step)}s.`;
      if (after.length) see.push({ text: `${say} Write the number in each box.`, pic: () => nlDraw(lo, hi, step, { show: known, box: miss }) });
      if (before.length) see.push({ text: `${after.length ? 'Now go back to' : 'Start at'} ${F(f0)}. Count back ${step === 1 ? '1 at a time' : askInt ? `1 ${IV} at a time` : `in ${F(step)}s`} for the ${before.length > 1 ? 'boxes' : 'box'} before it.`, pic: after.length ? null : () => nlDraw(lo, hi, step, { show: known, box: miss }) });
      const nx = /the number (after|before) (\d{1,3}(?:,\d{3})+|\d+) is/i.exec(t);
      if (nx) see.push({ text: `The number ${nx[1]} ${nx[2]}: find ${nx[2]}. Go 1 mark ${nx[1] === 'after' ? 'on' : 'back'}.` });
      const qk = { text: `${say} Write the number in each box.`, pic: () => nlDraw(lo, hi, step, { show: known, box: miss }) };
      return out(make, see, qk);
    }
    // ---- halfway or the midpoint on the card's line: "Write the number halfway", "What is the midpoint of the number line?"
    if (/halfway|midpoint/i.test(t) && !/arrow/i.test(t) || /what is the midpoint\?/i.test(t) && /draw an arrow/i.test(t)) {
      if (/what is the end point/i.test(t) || (hi - lo) % 2) return null;
      const h = halfSteps(lo, hi, step && n % 2 === 0 ? step : (hi - lo <= 20 ? 1 : 0));
      const more = /draw an arrow to (?:about )?(\d{1,3}(?:,\d{3})+|\d+)/i.exec(tn);
      if (more) h.see.push({ text: `Then draw an arrow to about ${more[1]}. Is it before or after halfway?` });
      return out(h.make, h.see, h.qk);
    }
    // ---- place numbers: "Draw an arrow to 600", "Draw arrows to show 25, 29 and 30", "Estimate where 45 goes"
    if (/draw (an )?arrows?|where .* (goes|go|belongs?)|show where/i.test(t)) {
      const halfGiven = [...tn.matchAll(/(\d{1,3}(?:,\d{3})+|\d+) is halfway|halfway is (\d{1,3}(?:,\d{3})+|\d+)/gi)].map(q => +(q[1] || q[2]).replace(/,/g, ''));
      const textNums = (tn.replace(/\b\d+\s*÷\s*\d+\s*=?/g, ' ').match(/\d{1,3}(?:,\d{3})+|\d+/g) || []).map(x => +x.replace(/,/g, ''));
      const placeTxt = tn.split(/\.\s|(?<=\d)\s+is\b/)[0] + ' ' + (/(?:draw|show|estimate)[^.]*/i.exec(tn) || [''])[0];
      const ns = [...new Set((placeTxt.match(/\d{1,3}(?:,\d{3})+|\d+/g) || []).map(x => +x.replace(/,/g, '')))].filter(v => v > lo && v < hi && !halfGiven.includes(v));
      if (!ns.length || ns.length > 3) return null;
      const isMark = v => step && v >= lo && v <= hi && (v - lo) % step === 0;
      if (textNums.some(v => !ns.includes(v) && !given.includes(v) && !isMark(v) && v !== step && !halfGiven.includes(v) && v !== hi - lo)) return null;
      const v = ns[0], two = n === 2, est = !step || (v - lo) % step !== 0, a = step ? lo + Math.floor((v - lo) / step) * step : lo, b = step ? a + step : hi, mid = (a + b) / 2;
      const midI = Number.isInteger(mid) && !(g02 && !Number.isInteger(mid));
      const hideMid = halfBlank, hideAB = askB;
      const near = est && (v - a <= (b - a) * .15 || b - v <= (b - a) * .15);
      const make = [mk0];
      if (two && est) make.push({ text: `Find the middle mark. It is halfway. Is ${F(v)} before or after halfway?` }, { text: `Put a counter there, ${v < (lo + hi) / 2 ? 'between the start and halfway' : 'between halfway and the end'}.` });
      else { make.push({ text: est ? (hideAB ? `Find the 2 marks ${F(v)} is between. Is it nearer the first or the second?` : `Find the 2 marks ${F(v)} is between: ${F(a)} and ${F(b)}. Is ${F(v)} nearer ${F(a)} or ${F(b)}?`) : K ? `Start at ${F(from(v))}. Step on each mark to ${F(v)}.` : `Start at ${F(from(v))}. Count on ${inS} to ${F(v)}.` }, { text: `Put a counter there.` }); }
      const see = [];
      if (countStep && !(two && est)) see.push(countStep);
      if (askInt && intStep) see.push(intStep);
      if (hideMid) see.push({ text: low ? `What number is halfway? Count on from ${F(lo)} and back from ${F(hi)}, 1 at a time, until you meet. Write it in the box.` : `What number is halfway? The gap is ${F(hi - lo)}. Find half of it. Count on that much from ${F(lo)}.`, pic: () => nlDraw(lo, hi, step, { show: given.filter(q => q !== (lo + hi) / 2), box: [(lo + hi) / 2] }) });
      const more = ns.length > 1 ? ` Do the same for ${ns.slice(1).map(F).join(' and ')}.` : '';
      if (two && est) see.push({ text: `${hideMid ? 'The box is halfway.' : given.includes((lo + hi) / 2) ? `Halfway is ${F((lo + hi) / 2)}.` : 'The middle mark is halfway.'} Is ${F(v)} before or after halfway? Draw the arrow there.${more}`, pic: () => nlDraw(lo, hi, step, { show: given.filter(q => !(hideMid && q === (lo + hi) / 2)), box: hideMid ? [(lo + hi) / 2] : [], half: hideMid ? null : (lo + hi) / 2 }) });
      else see.push({ text: est ? (hideAB || askInt ? `${askInt ? 'Find the value of each mark. ' : ''}Which 2 marks is ${F(v)} between? ${v === mid ? 'Find halfway between them.' : 'Is it before or after halfway between them?'}` : v === mid ? `${F(v)} is between ${F(a)} and ${F(b)}. Find halfway between them.` : near ? `${F(v)} is between ${F(a)} and ${F(b)}. It is very close to ${F(v - a < b - v ? a : b)}.` : midI ? `${F(v)} is between ${F(a)} and ${F(b)}. Halfway is ${F(mid)}. Is ${F(v)} before or after halfway?` : `${F(v)} is between ${F(a)} and ${F(b)}. Is it nearer ${F(a)} or ${F(b)}?`) : `Count on ${inS} from ${F(from(v))} to ${F(v)}. Find its mark.`,
        pic: () => nlDraw(lo, hi, step, { show: given.concat(est && !hideAB && !askInt ? [a, b] : []), half: est && !hideAB && !askInt && !near && v !== mid && midI ? mid : null }) });
      if (!(two && est)) see.push({ text: `Draw ${ns.length > 1 ? 'an arrow' : 'the arrow'} to ${est ? 'about where ' + F(v) + ' goes' : F(v)}.${more}` });
      return out(make, see);
    }
    return null;
  } });
  const vals0 = (lo, hi, st) => { const r = []; for (let v = lo; v <= hi + 1e-9; v += st) r.push(v); return r; };

  /* ---------------------------------------------------------------- count-objects: count a set of objects to 20, count only one color, read a ten frame, count each sorted group and the total (K-G5)
     Read from the card's own picture: the shapes are grouped into objects by touching boxes; ten frames are found as a 2 x 5
     grid of equal cells (the counters are the circles in the cells); hoops (big ellipses) and trays (big filled rects) hold
     the sorted groups. Make it: counters on each object, moved onto a ten frame 1 at a time. See it: a dot for each object in
     rows of 5 (the make-10-to-add frames), each dot ticked as it is counted; sorted groups circled in their own color. */
  function coPathBox(d) {   // the box of an svg path (end and control points)
    const tk = String(d || '').match(/[a-zA-Z]|-?\d*\.?\d+(?:e-?\d+)?/g) || []; let i = 0, cmd = '', x = 0, y = 0, sx = 0, sy = 0; const xs = [], ys = [];
    const num = () => parseFloat(tk[i++]), add = (px, py) => { xs.push(px); ys.push(py); };
    while (i < tk.length) {
      if (/[a-zA-Z]/.test(tk[i])) cmd = tk[i++]; if (!cmd) break;
      const rel = cmd === cmd.toLowerCase(), C0 = cmd.toUpperCase(), bx = rel ? x : 0, by = rel ? y : 0;
      if (C0 === 'Z') { x = sx; y = sy; continue; }
      if (i >= tk.length || /[a-zA-Z]/.test(tk[i])) continue;
      if (C0 === 'M' || C0 === 'L' || C0 === 'T') { x = bx + num(); y = by + num(); add(x, y); if (C0 === 'M') { sx = x; sy = y; cmd = rel ? 'l' : 'L'; } }
      else if (C0 === 'H') { x = bx + num(); add(x, y); }
      else if (C0 === 'V') { y = by + num(); add(x, y); }
      else if (C0 === 'C') { add(bx + num(), by + num()); add(bx + num(), by + num()); x = bx + num(); y = by + num(); add(x, y); }
      else if (C0 === 'S' || C0 === 'Q') { add(bx + num(), by + num()); x = bx + num(); y = by + num(); add(x, y); }
      else if (C0 === 'A') { const rx = num(), ry = num(); num(); num(); num(); x = bx + num(); y = by + num(); add(x - rx, y - ry); add(x + rx, y + ry); }
      else i++;
    }
    return xs.length ? [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)] : null;
  }
  const coRGB = c => { c = String(c || '').trim().toLowerCase(); if (c === 'white') return [255, 255, 255]; const m = /^#([0-9a-f]{3}|[0-9a-f]{6})$/.exec(c); if (!m) return null; let h = m[1]; if (h.length === 3) h = h.replace(/./g, '$&$&'); return [0, 2, 4].map(k => parseInt(h.slice(k, k + 2), 16)); };
  function coColor(c) {   // a fill as a color word (for "Count only the red cubes")
    const v = coRGB(c); if (!v) return ''; const [r, g, b] = v.map(z => z / 255), mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, s = mx - mn;
    if (s < .15) return l > .85 ? 'white' : l < .25 ? 'black' : 'gray';
    let h = mx === r ? ((g - b) / s) % 6 : mx === g ? (b - r) / s + 2 : (r - g) / s + 4; h = (h * 60 + 360) % 360;
    if (h < 15 || h >= 335) return l > .75 ? 'pink' : 'red'; if (h < 40) return mx < .6 ? 'brown' : 'orange'; if (h < 68) return 'yellow'; if (h < 170) return 'green'; if (h < 260) return 'blue'; if (h < 300) return 'purple'; return 'pink';
  }
  const coPlain = c => { if (!c || c === 'none' || /^(white|transparent)$/i.test(c)) return true; const v = coRGB(c); return !!v && v.every(z => z >= 250); };
  function coRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], vb = String(S.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number);
    const W = vb.length === 4 ? vb[2] : parseFloat(S.getAttribute('width')) || 400, H = vb.length === 4 ? vb[3] : parseFloat(S.getAttribute('height')) || 200;
    const els = [], texts = [];
    S.querySelectorAll('rect, circle, ellipse, line, polygon, polyline, path, text').forEach(e => {
      if (e.closest('defs, marker, clipPath, mask, pattern')) return;
      const t = e.tagName.toLowerCase(), A = k => parseFloat(e.getAttribute(k)) || 0, fill = e.getAttribute('fill') || (t === 'line' || t === 'polyline' ? 'none' : '#000');
      if (t === 'text') { let x = A('x'), y = A('y'); for (let q = e.parentElement; q && q !== S; q = q.parentElement) if (q.tagName.toLowerCase() === 'svg') { const v = String(q.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number), qw = parseFloat(q.getAttribute('width')), k = v.length === 4 && qw ? qw / v[2] : 1; x = x * k + (parseFloat(q.getAttribute('x')) || 0); y = y * k + (parseFloat(q.getAttribute('y')) || 0); } texts.push({ s: e.textContent.trim(), x, y }); return; }
      let b = null;
      if (t === 'rect') b = [A('x'), A('y'), A('x') + A('width'), A('y') + A('height')];
      else if (t === 'circle') b = [A('cx') - A('r'), A('cy') - A('r'), A('cx') + A('r'), A('cy') + A('r')];
      else if (t === 'ellipse') b = [A('cx') - A('rx'), A('cy') - A('ry'), A('cx') + A('rx'), A('cy') + A('ry')];
      else if (t === 'line') b = [Math.min(A('x1'), A('x2')), Math.min(A('y1'), A('y2')), Math.max(A('x1'), A('x2')), Math.max(A('y1'), A('y2'))];
      else if (t === 'path') b = coPathBox(e.getAttribute('d'));
      else { const v = String(e.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number).filter(z => !isNaN(z)); if (v.length >= 4) { const xs = v.filter((_, k) => k % 2 === 0), ys = v.filter((_, k) => k % 2); b = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; } }
      if (b && b.every(z => isFinite(z))) {   // into the outer svg's frame: nested svgs and translate / scale groups
        for (let q = e.parentElement; q && q !== S; q = q.parentElement) {
          const tg = q.tagName.toLowerCase(); let ox = 0, oy = 0, sx = 1, sy = 1;
          if (tg === 'svg') { const v = String(q.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number), qw = parseFloat(q.getAttribute('width')), qh = parseFloat(q.getAttribute('height'));
            ox = parseFloat(q.getAttribute('x')) || 0; oy = parseFloat(q.getAttribute('y')) || 0;
            if (v.length === 4 && qw && qh) { sx = qw / v[2]; sy = qh / v[3]; ox -= v[0] * sx; oy -= v[1] * sy; } }
          else { const tr = String(q.getAttribute('transform') || ''), m1 = /translate\(\s*([-\d.]+)[\s,]*([-\d.]*)\s*\)/.exec(tr), m2 = /scale\(\s*([-\d.]+)[\s,]*([-\d.]*)\s*\)/.exec(tr);
            if (m2) { sx = +m2[1]; sy = m2[2] ? +m2[2] : sx; } if (m1) { ox = +m1[1]; oy = +(m1[2] || 0); } }
          b = [b[0] * sx + ox, b[1] * sy + oy, b[2] * sx + ox, b[3] * sy + oy];
        }
        els.push({ t, fill, b, w: b[2] - b[0], h: b[3] - b[1], e });
      }
    });
    if (!els.length) return null;
    // ten frames: plain cells of one size in a 2 x 5 (or 5 x 2) grid, side by side
    const cells = els.filter(x => x.t === 'rect' && coPlain(x.fill) && x.w > 12 && Math.abs(x.w - x.h) < .2 * x.w);
    const frames = [], used = new Set();
    cells.forEach(c0 => {
      if (used.has(c0)) return;
      const same = cells.filter(c => !used.has(c) && Math.abs(c.w - c0.w) < 1 && Math.abs(c.h - c0.h) < 1);
      const near = (c, dx, dy) => same.find(z => Math.abs(z.b[0] - (c.b[0] + dx * c0.w)) < 2 && Math.abs(z.b[1] - (c.b[1] + dy * c0.h)) < 2);
      for (const [cols, rows] of [[5, 2], [2, 5]]) {
        const g = []; for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) { const z = near(c0, k, r); if (z) g.push(z); }
        if (g.length === 10 && !near(c0, -1, 0) && !near(c0, 0, -1)) { g.forEach(z => used.add(z)); frames.push({ cells: g, cols, b: [c0.b[0], c0.b[1], c0.b[0] + cols * c0.w, c0.b[1] + rows * c0.h] }); break; }
      }
    });
    if (frames.length) {
      const fr = frames.sort((p, q) => p.b[0] - q.b[0] || p.b[1] - q.b[1]).map(f => f.cells.map(c => {   // each cell: the counter's color or null
        const k = els.find(x => (x.t === 'circle' || x.t === 'ellipse') && !coPlain(x.fill) && (x.b[0] + x.b[2]) / 2 > c.b[0] && (x.b[0] + x.b[2]) / 2 < c.b[2] && (x.b[1] + x.b[3]) / 2 > c.b[1] && (x.b[1] + x.b[3]) / 2 < c.b[3]);
        return k ? k.fill : null; }));
      const loose = els.filter(x => !used.has(x) && !frames.some(f => x.b[0] >= f.b[0] - 2 && x.b[2] <= f.b[2] + 2 && x.b[1] >= f.b[1] - 2 && x.b[3] <= f.b[3] + 2));
      return { kind: 'frame', frames: fr, loose: loose.length, texts };
    }
    // containers: hoops (big ellipses) and trays (big rects); answer boxes and tables are plain rects
    const holds = x => els.filter(y => y !== x && y.b[0] >= x.b[0] - 1 && y.b[2] <= x.b[2] + 1 && y.b[1] >= x.b[1] - 1 && y.b[3] <= x.b[3] + 1).length >= 4;
    const bigS = new Set(els.filter(x => (x.t === 'rect' || x.t === 'ellipse') && (x.w * x.h > .06 * W * H || x.w > .45 * W) && holds(x))), big = x => bigS.has(x);
    const hoops = els.filter(x => x.t === 'ellipse' && big(x)).map(x => ({ b: x.b, label: '' }));
    const trays = els.filter(x => x.t === 'rect' && big(x) && !coPlain(x.fill));
    const tableTxt = texts.find(z => /^count$/i.test(z.s));
    const parts = els.filter(x => !big(x) && !(x.t === 'rect' && coPlain(x.fill) && x.e.getAttribute('stroke') && x.w > 18 && x.h > 18 && !els.some(y => y !== x && y.b[0] >= x.b[0] && y.b[2] <= x.b[2] && y.b[1] >= x.b[1] && y.b[3] <= x.b[3] && !coPlain(y.fill))));   // drop empty answer boxes
    const cluster = parts => {   // touching shapes make one object
      const par = parts.map((_, i) => i), f = i => par[i] === i ? i : (par[i] = f(par[i])), gp = 1.5;
      for (let i = 0; i < parts.length; i++) for (let j = i + 1; j < parts.length; j++) { const p = parts[i].b, q = parts[j].b; if (p[0] - gp <= q[2] && q[0] - gp <= p[2] && p[1] - gp <= q[3] && q[1] - gp <= p[3]) par[f(i)] = f(j); }
      const cl = {}; parts.forEach((e, i) => { (cl[f(i)] = cl[f(i)] || []).push(e); });
      return Object.values(cl).map(L => {
        const b = [Math.min(...L.map(e => e.b[0])), Math.min(...L.map(e => e.b[1])), Math.max(...L.map(e => e.b[2])), Math.max(...L.map(e => e.b[3]))];
        const area = {}; L.forEach(e => { if (!coPlain(e.fill)) area[e.fill] = (area[e.fill] || 0) + e.w * e.h; });
        const top = Object.entries(area).sort((p, q) => q[1] - p[1])[0];
        return { b, x: (b[0] + b[2]) / 2, y: (b[1] + b[3]) / 2, w: b[2] - b[0], h: b[3] - b[1], fill: top ? top[0] : '#fff', n: L.length };
      });
    };
    let objs = cluster(parts);
    const tiny = objs.filter(o => o.w < 8 && o.h < 8); objs = objs.filter(o => !(o.w < 8 && o.h < 8));   // dots and specks are parts of a picture, not objects
    if (tiny.length > objs.length) return null;
    const inB = (o, b) => o.x > b[0] && o.x < b[2] && o.y > b[1] && o.y < b[3];
    let icons = [];
    if (tableTxt && trays.length) {   // the count table's icons are not objects (kept: the table's rows give the order of the kinds)
      icons = cluster(parts.filter(x => (x.t !== 'rect' || (!coPlain(x.fill) && x.w < 70 && x.h < 70)) && !trays.some(t => inB({ x: (x.b[0] + x.b[2]) / 2, y: (x.b[1] + x.b[3]) / 2 }, t.b)))).filter(o => o.w >= 8 || o.h >= 8).sort((p, q) => p.y - q.y);
      objs = objs.filter(o => trays.some(t => inB(o, t.b))); }   // the count table's icons are not objects (kept: the table's row order)
    else if (tableTxt) return null;
    if (hoops.length >= 2) {
      hoops.sort((p, q) => p.b[0] - q.b[0] || p.b[1] - q.b[1]);
      const groups = hoops.map(hp => {
        const lab = texts.filter(z => z.x > hp.b[0] - 10 && z.x < hp.b[2] + 10 && z.y < hp.b[1] + 4 && z.y > hp.b[1] - 40 && /^[a-z]+$/i.test(z.s)).sort((p, q) => q.y - p.y)[0];
        return { label: lab ? lab.s.toLowerCase() : '', objs: objs.filter(o => inB(o, hp.b)) }; });
      if (groups.some(g => !g.objs.length)) return null;
      return { kind: 'hoops', groups, objs: groups.reduce((a, g) => a.concat(g.objs), []), texts };
    }
    if (trays.length === 1) objs = objs.filter(o => inB(o, trays[0].b));
    if (!objs.length) return null;
    const med = [...objs].map(o => o.w * o.h).sort((p, q) => p - q)[objs.length >> 1];
    if (objs.some(o => o.w * o.h > 6 * med || o.w * o.h < med / 6)) return null;   // one picture, not a set of like objects
    const sig = o => `${Math.round(o.w / 6)}x${Math.round(o.h / 6)}|${coColor(o.fill)}`;
    const kinds = []; objs.sort((p, q) => Math.abs(p.y - q.y) > Math.min(p.h, q.h) / 2 ? p.y - q.y : p.x - q.x).forEach(o => { let k = kinds.find(z => z.sig === sig(o)); if (!k) kinds.push(k = { sig: sig(o), fill: o.fill, objs: [] }); k.objs.push(o); });
    return { kind: trays.length ? 'tray' : 'set', objs, kinds, texts, icons };
  }
  // dots in rows of 5 (ten frame cells, no frame): cols x rows from n; each dot {c, tick, ring, ghost, num}
  function coDots(list, o) {
    o = o || {}; const n = list.length, frames = Math.max(1, Math.ceil(n / 10)), fw = 5 * C + 22, W = Math.max(o.w || 0, frames * fw + 20);
    let s = ''; const y0 = 14, x0 = (W - frames * fw + 22) / 2;
    for (let f = 0; f < frames; f++) s += frame(x0 + f * fw, y0, i => { const d = list[f * 10 + i]; return d ? { c: d.ghost ? '#fff' : d.c, ring: d.ring, gone: false, ghost: d.ghost } : null; });
    list.forEach((d, i) => { const f = Math.floor(i / 10), [cx, cy] = cellC(x0 + f * fw, y0, i % 10);
      if (d.tick) s += `<path d="M${cx - 9} ${cy + 1}l6 7 12 -14" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M${cx - 9} ${cy + 1}l6 7 12 -14" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>`;
      if (d.num != null) s += `<circle cx="${cx}" cy="${cy}" r="12" fill="#fff" stroke="${GOLD}" stroke-width="2"/>` + txt(cx, cy + 1, d.num, { size: 17, fill: '#6E4300' }); });
    let h = y0 + 2 * C + 12;
    let VW = W;
    if (o.ans != null) { const lw = String(o.ans).length * 12.5, tw = lw + 12 + 56; VW = Math.max(W, tw + 20); const lx = (VW - tw) / 2;
      s += txt(lx + lw, h + 26, o.ans, { size: 22, w: 600, anchor: 'end' }) + `<rect x="${lx + lw + 12}" y="${h + 4}" width="56" height="44" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>`; h += 56; }
    if (VW > W) s = `<g transform="translate(${(VW - W) / 2} 0)">` + s.replace(/(<text[^>]*>[^<]*<\/text><rect[^>]*\/>)$/, '') + '</g>' + (s.match(/(<text[^>]*>[^<]*<\/text><rect[^>]*\/>)$/) || [''])[0];
    return svgV(VW, 0, h + 6, s);
  }
  // counters where the card's objects are (same layout, scaled): each {x, y, c, ghost}
  function coLoose(objs, cols) {
    const x0 = Math.min(...objs.map(o => o.x)), x1 = Math.max(...objs.map(o => o.x)), y0 = Math.min(...objs.map(o => o.y)), y1 = Math.max(...objs.map(o => o.y));
    const mind = Math.min(...objs.map((o, i) => Math.min(...objs.filter((_, j) => j !== i).map(q => Math.hypot(q.x - o.x, q.y - o.y))))) || 60;
    const k = Math.min(48 / mind, 480 / Math.max(1, x1 - x0), 200 / Math.max(1, y1 - y0)), r = Math.max(9, Math.min(18, mind * k * .38));
    const W = (x1 - x0) * k + 2 * r + 24, H = (y1 - y0) * k + 2 * r + 20; let s = '';
    objs.forEach((o, i) => { const cx = 12 + r + (o.x - x0) * k, cy = 10 + r + (o.y - y0) * k, c = cols[i];
      s += c ? `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${c}" stroke="${INK}" stroke-width="1.6"/>` : `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff" stroke="${MUTE}" stroke-width="2" stroke-dasharray="4 3"/>`; });
    return svgV(Math.max(W, 120), 0, H, s);
  }
  // sorting hoops: each group's dots in a ring of its color, with a box under each hoop when asked
  function coHoops(groups, o) {
    o = o || {}; const HW = groups.length > 2 ? 200 : 250, gap = 24, W = groups.length * HW + (groups.length - 1) * gap + 20, cols = groups.map((g, k) => g.col || [RED, BLUE, '#2E7D32'][k % 3]);
    let s = '';
    groups.forEach((g, k) => { const x0 = 10 + k * (HW + gap), cx = x0 + HW / 2, n = g.n, per = Math.min(5, Math.max(3, Math.ceil(Math.sqrt(n * 1.6)))), rows = Math.ceil(n / per), r = 15, sp = 38;
      const on = o.now == null || o.now === k, col = cols[k];
      s += `<ellipse cx="${cx}" cy="96" rx="${HW / 2 - 6}" ry="70" fill="${on ? '#FAFBFC' : '#F5F6F8'}" stroke="${on ? col : MUTE}" stroke-width="${o.now === k ? 4 : 2.4}"/>`;
      if (g.label) s += txt(cx, 14, g.label, { size: 19, w: 600, fill: on ? INK : '#5F6B7A' });
      for (let i = 0; i < n; i++) { const rw = Math.floor(i / per), inRow = Math.min(per, n - rw * per), dx = cx + (i % per - (inRow - 1) / 2) * sp, dy = 96 + (rw - (rows - 1) / 2) * sp;
        s += `<circle cx="${dx}" cy="${dy}" r="${r}" fill="${on ? col : '#C9D0DA'}" stroke="${INK}" stroke-width="1.6"/>`;
        if (o.tick && o.now === k) s += `<path d="M${dx - 7} ${dy + 1}l5 5 9 -11" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>`; }
      if (o.boxes) s += `<rect x="${cx - 26}" y="176" width="52" height="42" rx="6" fill="#fff" stroke="${o.now === k ? GOLD : INK}" stroke-width="${o.now === k ? 3.4 : 2.4}"/>`;
    });
    return svgV(W, -8, o.boxes ? 236 : 182, s);
  }
  T.push({ id: 'count-objects', match(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '');
    const t0 = t.replace(/\bten frames?\b/gi, 'frame');   // "ten frame" is not tens
    if (/true|false|\bsays?\b|\bthinks?\b|correct\?|\bwho\b|\bmatch\b|explain|mistake|\bdraw\b|\bcolou?r the\b|wrong group|more(?! is\b)|fewer|less|most|least|\bnot\b|circle (the|a|\d)|\bmakes?\b|tens?\b|\bones\b|\+|−|=|ten frames? and|\b(cm|kg|ml|m|g|l)\b|shapes?|sides?|corners?|vertices|faces?|edges?/i.test(t0)) return null;
    if (!/^(count\b|how many\b)|\bcount (the|only|each)\b|\bhow many\b/i.test(t)) return null;
    if (/\d/.test(t.replace(/(?:^|\. )\d+ (?:to|and) \d+ are counted|\b1 space is empty|\b10 and \d+ more is|\bstart at 10\b|\bfull frame is 10\b|^\d\. |\. \d\. /gi, ' '))) return null;   // other numbers in the words: a story, groups or a fact (other types)
    if (/groups? of|\b(on|in) each\b|\bcount (on|back|in|up|down)\b|\brows?\b|ratio|for every|hundreds?|\btens?\b|straws?|packs?|boxes|bundles?|minutes?|hours?|months?|days?|fingers?|hands?|weeks?|fill|jugs?|cups?|empty spaces?|groups are|dirhams?|riyals?|\bdh\b|\bQR\b/i.test(t0)) return null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const plainCount = ctx.mode === 'quick' || /^count(ing)?$/i.test(tag);   // a plain counting Warm-up or Check: the same problem in any lesson
    if (!plainCount && /money|coin|note|time|clock|minute|tally|pictogram|chart|graph|table|data|measure|length|mass|capacity|fraction|shape|3d|2d|divide|multipl|ratio|recipe|proportion|word-problem|equal|odd|even|count-in|partition|represent-numbers|thousand|hundred|place-value|tens|square|cube|array/.test(lid)) return null;
    const rd = coRead(ctx.el); if (!rd) return null;
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    const out = (make, see, qk) => ({ type: 'count-objects', make: quick ? [] : make, see: quick ? [qk || see[see.length - 1]] : see, full: /^(PK|K|G?[123])$/.test(G) });
    // the noun: "Count the crayons" -> crayons; "How many counters?" -> counters
    const nm = /count (?:all )?(?:only )?(?:the )?(?:(red|blue|yellow|green|orange|purple|pink|brown|black|white) )?([a-z]+)/i.exec(t) || /how many (?:(red|blue|yellow|green|orange|purple|pink|brown|black|white) )?([a-z]+)/i.exec(t);
    const only = nm && nm[1] ? nm[1].toLowerCase() : '';
    let noun = nm ? nm[2].toLowerCase() : 'objects'; if (/^(each|them|all|in|are|is|there|do|does|can|of)$/.test(noun)) noun = 'objects';
    const sing = noun.replace(/ies$/, 'y').replace(/(ch|sh|x|ss)es$/, '$1').replace(/s$/, '');
    const say = 'Say a number for each one.';   // no run of numbers: a run can say the answer, or a number that is not there
    const GRP = /each (group|color|colour|kind)|find the total|in all/i;   // sorted groups ("Touch each one" and "There are ... in total" are one set)
    // ---- a ten frame on the card: count its counters
    if (rd.kind === 'frame') {
      if (rd.loose > 2 || rd.frames.length > 2) return null;
      const isN = c => !only || coColor(c) === only;
      const cnt = rd.frames.map(f => f.filter(c => c && isN(c)).length), tot = cnt.reduce((a, b) => a + b, 0);
      if (!tot || GRP.test(t)) return null;
      const list = []; rd.frames.forEach(f => f.forEach(c => { if (c) list.push({ c: isN(c) ? c : '#C9D0DA' }); }));
      const raw = []; rd.frames.forEach(f => f.forEach(c => { if (c) raw.push({ c }); }));
      const full = rd.frames.length === 2 && rd.frames[0].every(c => c) && !only;
      const lab = `${only ? only + ' ' : ''}${noun}:`;
      const tk = Math.min(only ? 2 : 3, tot - 1), tickFirst = arr => { let k = 0; return arr.map(d => Object.assign({}, d, { tick: isN(d.c) && k++ < tk })); };   // real counters keep their colors; never tick them all
      const make = [{ text: `Put counters on a ten frame, the same as the card.`, pic: () => coDots(raw) },
        { text: only ? `Touch only the ${only} counters, 1 at a time. ${say}` : `Touch each counter, 1 at a time. ${say}`, pic: () => coDots(tickFirst(raw)) }];
      if (full) make[1] = { text: 'Point to the full frame and say 10. Then touch each counter on the second frame and count on.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { ring: i < 10, tick: i >= 10 && i < 10 + Math.min(2, tot - 11) }))) };
      const top = rd.frames[0].slice(0, 5).every(c => c && isN(c));
      const see = []; let qk = null;
      if (full) { see.push({ text: 'The first frame is full. A full frame is 10.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { ring: i < 10 }))) },
        { text: 'Count on from 10 along the second frame. Write how many in the box.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { tick: i >= 10 })), { ans: lab }) });
        qk = { text: 'The first frame is full: 10. Count on along the second frame. Write how many in the box.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { ring: i < 10, tick: i >= 10 })), { ans: lab }) }; }
      else if (top && !only && cnt[0] > 5 && rd.frames.length === 1) { see.push({ text: 'The top row is full: 5.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { ring: i < 5 }))) },
        { text: 'Count on from 5 along the bottom row. Write how many in the box.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { tick: i >= 5 })), { ans: lab }) });
        qk = { text: 'The top row is full: 5. Count on along the bottom row. Write how many in the box.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { ring: i < 5, tick: i >= 5 })), { ans: lab }) }; }
      else { const tw = `Tick each ${only ? only + ' ' : ''}counter as you count it.`, ticked = list.map(d => Object.assign({}, d, { tick: d.c !== '#C9D0DA' }));
        see.push({ text: tw, pic: () => coDots(ticked) }, { text: 'The last number is how many. Write it in the box.', pic: () => coDots(ticked, { ans: lab }) });
        qk = { text: `${tw} Write how many in the box.`, pic: () => coDots(ticked, { ans: lab }) }; }
      return out(make, see, qk);
    }
    // ---- sorted groups: count each group, then the total
    if (rd.kind === 'hoops' || (GRP.test(t) && rd.kinds && rd.kinds.length >= 2 && rd.kinds.length <= 3)) {
      if (!GRP.test(t)) return null;
      const dom = L => { const a = {}; L.forEach(o => { const w = coColor(o.fill); a[w] = (a[w] || 0) + 1; }); return Object.entries(a).sort((p, q) => q[1] - p[1])[0][0]; };
      let kinds = rd.kinds || [];
      if (rd.kind !== 'hoops' && rd.icons && rd.icons.length === kinds.length) {   // the card's Count table: its rows give the order
        const left = kinds.slice(), ord = [], asp = o => Math.log(Math.max(1, o.w) / Math.max(1, o.h));
        rd.icons.forEach(ic => { let best = null, bs = 1e9; left.forEach(k => { const o = k.objs[0], sc = (coColor(k.fill) === coColor(ic.fill) ? 0 : 10) + Math.abs(asp(o) - asp(ic)) + Math.abs(o.n - ic.n) * .5; if (sc < bs) { bs = sc; best = k; } }); ord.push(best); left.splice(left.indexOf(best), 1); });
        kinds = ord;
      }
      const gs = rd.kind === 'hoops' ? rd.groups.map(g => ({ label: g.label, n: g.objs.length, cn: dom(g.objs) })) : kinds.map(k => ({ label: '', n: k.objs.length, cn: coColor(k.fill) }));
      if (gs.length > 3 || gs.some(g => g.n > 10) || gs.reduce((a, g) => a + g.n, 0) > 20) return null;
      const CWORD = /^(red|blue|yellow|green|orange|purple|pink|brown|black|gray)$/;
      if (gs.every(g => !g.label && CWORD.test(g.cn)) && new Set(gs.map(g => g.cn)).size === gs.length) gs.forEach(g => { g.label = g.cn; });   // kinds of different colors: name them by color
      const CW = { red: RED, blue: BLUE, green: '#2E7D32', yellow: '#F1C40F', orange: '#EF6C00', purple: '#6A1B9A', pink: '#E91E63', brown: '#8D5A2B' };
      // dots in the objects' own colors (two kinds of one color share it); gray, white or black objects: red, blue, green
      if (gs.every(g => CW[g.cn])) gs.forEach(g => { g.col = CW[g.cn]; });
      else gs.forEach((g, k) => { g.col = CW[g.label] || null; });
      const free = [RED, BLUE, '#2E7D32'].filter(c => !gs.some(g => g.col === c)); gs.forEach(g => { if (!g.col) g.col = free.shift(); });
      const ordw = gs.length === 2 ? ['first', 'next'] : ['first', 'next', 'last'];
      const name = (g, k) => g.label ? (CWORD.test(g.label) ? `the ${g.label} ones` : `the ${g.label}`) : `the ${ordw[k]} group`;   // never named by our dot colors
      const cols = gs.map(g => g.col), all = []; gs.forEach((g, k) => { for (let i = 0; i < g.n; i++) all.push({ c: cols[k] }); });
      const tot = /total|in all/i.test(t), rest = gs.slice(1).map((g, k) => name(g, k + 1)).join(' and ');
      const make = rd.kind === 'hoops' ? [{ text: 'Make the hoops. Put a counter on each one.', pic: () => coHoops(gs) }]
        : [{ text: 'Sort them. Put each kind in its own hoop.' }, { text: 'Use a counter for each one.', pic: () => coHoops(gs) }];
      make.push({ text: `Count the counters in each hoop, 1 at a time. Start at 1 for each hoop.` });
      if (tot) make.push({ text: 'Put all the counters on ten frames. Count them all.', pic: () => coDots(all) });
      const see = gs.map((g, k) => ({ text: `Count ${name(g, k)}. Tick each dot as you count. Write the number in the box.`, pic: () => coHoops(gs, { now: k, tick: true, boxes: true }) }));
      let qk = null;
      if (tot) { see.push({ text: `Count ${name(gs[0], 0)}. Keep counting ${rest}.`, pic: () => coDots(all.map((d, i) => Object.assign({}, d, { ring: i < gs[0].n, tick: i >= gs[0].n }))) },
        { text: 'The last number is the total. Write it in the box.', pic: () => coDots(all.map(d => Object.assign({}, d, { tick: true })), { ans: 'Total:' }) });
        qk = { text: `Count ${name(gs[0], 0)}. Keep counting ${rest}. Write the total in the box.`, pic: () => coDots(all.map((d, i) => Object.assign({}, d, { ring: i < gs[0].n, tick: i >= gs[0].n })), { ans: 'Total:' }) }; }
      return out(make, see, qk);
    }
    if (GRP.test(t)) return null;
    // ---- one set (or only one color of it)
    let objs = rd.objs; if (objs.length > 20 || objs.length < 2) return null;
    if (rd.kinds.map(k => k.sig.split('|')[0]).filter((v, i, a) => a.indexOf(v) === i).length > 2) return null;   // more than 2 sizes: not one set
    if (!only && rd.kinds.length > 1 && !(rd.kinds.length === 2 && rd.kinds.every(k => coColor(k.fill) === coColor(rd.kinds[0].fill)))) {
      if (rd.kinds.map(k => coColor(k.fill)).filter((v, i, a) => a.indexOf(v) === i).length > 1) return null; }   // mixed objects with no color named: the words must say which
    const isOn = o => !only || coColor(o.fill) === only || (only === 'yellow' && coColor(o.fill) === 'orange');
    const n = objs.filter(isOn).length; if (!n) return null;
    const list = objs.map(o => ({ c: isOn(o) ? (coPlain(o.fill) ? '#F1C40F' : o.fill) : '#C9D0DA' })), on = list.filter(d => d.c !== '#C9D0DA');
    const lab = `${only ? only + ' ' : ''}${noun}:`;
    const pre = /(?:^|\. )(\d+) (to|and) (\d+) are counted/i.exec(t), done = pre ? +pre[3] : 0;
    if (done >= n && done) return null;
    const right = /from the right/i.test(t);
    const make = [{ text: only ? `Put a counter on each ${only} ${sing}. Leave the others.` : `Put a counter on each ${sing}.`, pic: () => coLoose(objs, list.map(d => d.c === '#C9D0DA' ? null : d.c)) },
      { text: 'Move the counters onto a ten frame, 1 at a time.', pic: () => coDots(on) },
      { text: `${say} The last number is how many ${only ? only + ' ' : ''}${noun}.`, pic: () => coDots(on.map((d, i) => Object.assign({}, d, { num: i < Math.min(3, n - 2) ? i + 1 : null }))) }];
    if (right) make.push({ text: 'Count them again from the other end.' });
    const ticked = list.map(d => Object.assign({}, d, { tick: d.c !== '#C9D0DA' })), tw = `Tick each ${only ? only + ' ' : ''}dot as you count.`;
    const dotW = sing === 'dot' ? 'Put the dots in rows of 5.' : `Draw a dot for each ${sing}.`;   // "Count the dots": no "a dot for each dot"
    const see = [{ text: only ? `${dotW} Color the ${only} ones.` : sing === 'dot' ? dotW : `${dotW} Put them in rows of 5.`, pic: () => coDots(list) }];
    if (done) { let k = 0; const first = list.map(d => Object.assign({}, d, { tick: d.c !== '#C9D0DA' && k++ < done }));
      see.push({ text: `${pre[1]} ${pre[2].toLowerCase()} ${done} are counted. Start at ${done}. Count on${done + 2 < n ? `: ${done + 1}, ${done + 2} ...` : '.'}`, pic: () => coDots(first) }); }
    if (n > 10 && !only) see.push({ text: 'The first frame is full: 10. Count on from 10.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { ring: i < 10 }))) });
    see.push({ text: tw, pic: () => coDots(ticked) });
    if (right) { const m = Math.min(3, n - 1); see.push({ text: 'Now count from the other end. It is the same number.', pic: () => coDots(list.map((d, i) => Object.assign({}, d, { tick: i >= list.length - m }))) }); }
    see.push({ text: 'The last number is how many. Write it in the box.', pic: () => coDots(ticked, { ans: lab }) });
    return out(make, see, { text: `${sing === 'dot' ? '' : `A dot for each ${sing}. `}${tw} Write how many in the box.`, pic: () => coDots(ticked, { ans: lab }) });
  } });

  /* ---------------------------------------------------------------- factors-multiples-primes: factors, factor pairs, multiples, common factors and multiples, primes, square and cube numbers (G2-G5)
     Follows the cards: counters made into every array (1 row, 2 rows, 3 rows ... in order, keep each way with none left
     over, stop when the pairs repeat), the factor rainbow (the factors in order on a line, each pair joined by an arc), towers
     of cubes or a number line in jumps for multiples (common multiples: two rows, the greater number first, ring the first
     number in both), two factor lists in two colors with the common ones ringed, "a prime has exactly 2 factors", square
     tiles for square numbers and interlocking cube layers for cube numbers. No step or picture gives the answer: the arrays
     are shown being dealt (part way), lists and landings are empty boxes. Claims, true or false, circle the choices, Venn
     sorts, stories and "could it be" problems stay out. */
  const FM_NUMW = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
  const fmFactors = n => { const f = []; for (let d = 1; d <= n; d++) if (n % d === 0) f.push(d); return f; };
  const fmGcd = (a, b) => b ? fmGcd(b, a % b) : a;
  // n loose counters (the counters to take), in rows of 10
  function fmPile(n, lab) {
    const per = Math.min(n, 10), r = n > 50 ? 9 : 11, g = r * 2 + 6, W = Math.max(260, 40 + per * g), H = 72 + Math.ceil(n / per) * g + 10;
    let s = box(60, 30, n, RED, 26) + txt(104, 31, lab || 'counters', { anchor: 'start', size: 20, w: 500 });
    for (let k = 0; k < n; k++) s += DOT(30 + r + (k % per) * g, 72 + r + Math.floor(k / per) * g, r, RED);
    return svg(W, H, s);
  }
  // n counters being dealt into d equal rows: k in each row so far, the rest still in the pile (no answer shown)
  function fmDeal(n, d, k) {
    const r = 11, g = 28, x0 = 120, y0 = 30, left = n - d * k, per = Math.min(10, Math.max(1, left)), px = x0 + k * g + 70;
    const W = Math.max(px + per * 20 + 30, 420), H = Math.max(y0 + d * g + 50, 70 + Math.ceil(left / per) * 20 + 40);
    let s = '';
    for (let i = 0; i < d; i++) { const y = y0 + i * g + 10; s += txt(x0 - 24, y, `row ${i + 1}`, { anchor: 'end', size: 16, w: 600, fill: '#5F6B7A' });
      for (let j = 0; j < k; j++) s += DOT(x0 + j * g, y, r, RED);
      s += `<line x1="${x0 + k * g - 8}" x2="${x0 + k * g + 30}" y1="${y}" y2="${y}" stroke="${MUTE}" stroke-width="2" stroke-dasharray="4 5"/>`; }
    s += txt(px + (per * 20) / 2, 26, 'still to share', { size: 16, w: 600, fill: '#5F6B7A' });
    for (let q = 0; q < left; q++) s += DOT(px + 8 + (q % per) * 20, 56 + Math.floor(q / per) * 20, 7.5, RED);
    return svg(W, H, s);
  }
  // the factor pairs in order: "1 × [ ] = n", "2 × [ ] = n" ... with an empty box and an empty "fits?" mark
  function fmTrials(n, ds) {
    const rh = 52, W = 480, H = 50 + ds.length * rh + 10; let s = txt(150, 24, 'rows × in each row', { size: 18, w: 600, fill: '#5F6B7A' }) + txt(400, 24, 'none left?', { size: 18, w: 600, fill: '#5F6B7A' });
    ds.forEach((d, i) => { const y = 50 + i * rh + rh / 2;
      s += txt(70, y, `${d} ×`, { size: 26, anchor: 'end', fill: RED }) + `<rect x="84" y="${y - 21}" width="64" height="42" rx="6" fill="#fff" stroke="#8893A0" stroke-width="2.4" stroke-dasharray="6 4"/>` + txt(160, y, `= ${fmt(n)}`, { size: 26, anchor: 'start' });
      s += `<rect x="384" y="${y - 16}" width="32" height="32" rx="4" fill="#fff" stroke="${INK}" stroke-width="2.2"/>`; });
    return svg(W, H, s);
  }
  // a factor rainbow: 1 and n at the ends joined by an arc, the other factors still to find (gold ?); o.col: the list color
  function fmRainbow(n, o) {
    o = o || {}; const W = 560, y = 120, col = o.col || BLUE; let s = '';
    if (o.lab) s += txt(30, 24, o.lab, { anchor: 'start', size: 20, w: 700, fill: col });
    s += `<path d="M70 ${y - 26}Q${W / 2} ${y - 120} ${W - 70} ${y - 26}" fill="none" stroke="${col}" stroke-width="4"/>`;
    s += box(70, y, 1, col, 26) + box(W - 70, y, fmt(n), col, 26);
    s += `<line x1="110" x2="${W - 110}" y1="${y}" y2="${y}" stroke="#8893A0" stroke-width="2.2" stroke-dasharray="6 6"/>`;   // no boxes: no count of the other factors is implied
    s += txt(W / 2, y + 48, 'the other factors, in order', { size: 17, w: 500, fill: '#5F6B7A' });
    return svg(W, y + 66, s);
  }
  // a number line from 0 in jumps of d: o.end (label the end, only the first jump drawn) or o.k jumps with an empty box at each landing
  function fmLine(d, o) {
    o = o || {}; const W = o.k > 8 ? 760 : 600, x0 = 40, Y = 120, end = o.end != null ? o.end : d * o.k, from = o.from || 0, X = v => x0 + (v - from) * (W - 2 * x0) / (end - from);
    let s = defs + `<line x1="${x0 - 16}" x2="${W - x0 + 16}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>` + txt(X(from), Y + 34, fmt(from), { size: 20 });
    if (o.end != null) { [from, from + d, end].forEach(v => { s += `<line x1="${X(v)}" x2="${X(v)}" y1="${Y - 12}" y2="${Y + 12}" stroke="${INK}" stroke-width="${v === from + d ? 2.2 : 3.5}"/>`; });
      s += txt(X(end), Y + 34, fmt(end), { size: 20 }) + `<path d="M${X(from)} ${Y - 8}Q${(X(from) + X(from + d)) / 2} ${Y - 64} ${X(from + d)} ${Y - 8}" fill="none" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>` + txt((X(from) + X(from + d)) / 2, Y - 54, '+' + d, { size: 20, fill: '#6E4300' });
      return svg(W, 180, s); }
    for (let i = 0; i <= o.k; i++) { const x = X(i * d); s += `<line x1="${x}" x2="${x}" y1="${Y - 12}" y2="${Y + 12}" stroke="${INK}" stroke-width="2.6"/>`;
      if (i) { const a = X((i - 1) * d), mx = (a + x) / 2; s += `<path d="M${a} ${Y - 8}Q${mx} ${Y - 56} ${x - 3} ${Y - 10}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>` + txt(mx, Y - 50, '+' + d, { size: o.k > 6 ? 16 : 18, fill: '#6E4300' });
        const bw = Math.min(48, (W - 2 * x0) / o.k - 8); s += `<rect x="${x - bw / 2}" y="${Y + 18}" width="${bw}" height="36" rx="6" fill="#fff" stroke="#8893A0" stroke-width="2.2" stroke-dasharray="6 4"/>`; } }
    return svg(W, 190, s);
  }
  // the count in ds to N: from 0, or from the tens fact 10 × d when that is more than 12 jumps
  const fmLineStep = (d, N) => { let f = Math.floor(N / (10 * d)) * 10 * d; if (f >= N) f -= 10 * d;   // the last tens fact below N: 96 in 4s starts at 20 × 4 = 80
    return N / d > 12 ? { text: `${f / d} × ${d} = ${fmt(f)}. Count on in ${d}s from ${fmt(f)} to ${fmt(N)}.`, pic: () => fmLine(d, { end: N, from: f }) }
      : { text: `Count in ${d}s on a number line to ${fmt(N)}.`, pic: () => fmLine(d, { end: N }) }; };
  // towers of d cubes (k of them), each its own color pair; the totals are not written
  function fmTowers(d, k) {
    const c = d > 12 ? 14 : 22, tw = c + 30, W = Math.max(260, 60 + k * (tw + 20)), H = 40 + d * c + 40; let s = '';
    for (let t = 0; t < k; t++) { const x = 40 + t * (tw + 20);
      for (let i = 0; i < d; i++) s += `<rect x="${x + 15}" y="${H - 40 - (i + 1) * c}" width="${c}" height="${c}" fill="${t % 2 ? BLUE : RED}" stroke="${INK}" stroke-width="1.4"/>`;
      s += txt(x + 15 + c / 2, H - 18, `${d}`, { size: 18, fill: t % 2 ? BLUE : RED }); }
    return svg(W, H, s);
  }
  // 1 tower of a cubes (red) and 1 of b cubes (blue) side by side, the totals under them
  function fmTowers2(a, b) {
    const c = Math.max(a, b) > 12 ? 14 : 22, H = 40 + Math.max(a, b) * c + 40; let s = '';
    [[a, RED, 70], [b, BLUE, 170]].forEach(([d, col, x]) => { for (let i = 0; i < d; i++) s += `<rect x="${x}" y="${H - 40 - (i + 1) * c}" width="${c}" height="${c}" fill="${col}" stroke="${INK}" stroke-width="1.4"/>`;
      s += txt(x + c / 2, H - 18, `${d}`, { size: 18, fill: col }); });
    return svg(300, H, s);
  }
  // two lists of multiples in rows of empty boxes: the greater number on top, only the first box filled
  function fmTwoRows(a, b, n) {
    const bw = 52, gap = 8, x0 = 30, W = x0 * 2 + n * (bw + gap), H = 170; let s = '';
    [[a, RED, 40], [b, BLUE, 110]].forEach(([v, col, y]) => { for (let i = 0; i < n; i++) { const x = x0 + i * (bw + gap);
      if (i === 0) s += box(x + bw / 2, y, v, col, 22); else s += `<rect x="${x}" y="${y - 22}" width="${bw}" height="44" rx="6" fill="#fff" stroke="${col}" stroke-width="2" stroke-dasharray="6 4"/>`; } });
    s += txt(W / 2, 156, `multiples of ${a} on top, multiples of ${b} under them`, { size: 17, w: 500, fill: '#5F6B7A' });
    return svg(Math.max(W, 520), H + 10, s);
  }
  // an n by n square of tiles; o.lab: label rows
  function fmSquare(n, o) {
    o = o || {}; const c = Math.max(14, Math.min(40, 320 / n)), x0 = 120, y0 = 30, W = x0 + n * c + 60, H = y0 + n * c + 40; let s = '';
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) s += `<rect x="${x0 + j * c}" y="${y0 + i * c}" width="${c}" height="${c}" fill="${i === 0 && o.row ? '#FFE08A' : '#E8F0FB'}" stroke="${BLUE}" stroke-width="1.4"/>`;
    s += box(70, y0 + n * c / 2, n, RED, 24) + txt(70, y0 + n * c / 2 + 36, 'rows', { size: 16, w: 500 }) + txt(x0 + n * c / 2, H - 14, `${n} in each row`, { size: 18, fill: BLUE });
    return svg(W, H, s);
  }
  // small squares 2 by 2, 3 by 3 ... up to m by m (try to make a square)
  function fmSquares(m) {
    const c = 12; let x = 30, s = ''; const H = 40 + m * c + 40;
    for (let n = 2; n <= m; n++) { for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) s += `<rect x="${x + j * c}" y="${30 + i * c}" width="${c}" height="${c}" fill="#E8F0FB" stroke="${BLUE}" stroke-width="1"/>`;
      s += txt(x + n * c / 2, 30 + m * c + 24, `${n} by ${n}`, { size: 15, w: 600 }); x += n * c + 30; }
    return svg(Math.max(x + 10, 300), H, s);
  }
  // a cube number: n layers of n by n cubes (o.one: the first layer only)
  function fmLayers(n, o) {
    o = o || {}; const c = Math.max(10, Math.min(26, 150 / n)), lw = n * c, k = o.one ? 1 : n, W = Math.max(300, 40 + k * (lw + 30)), H = 40 + lw + 44; let s = '';
    for (let L = 0; L < k; L++) { const x = 30 + L * (lw + 30);
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) s += `<rect x="${x + j * c}" y="${30 + i * c}" width="${c}" height="${c}" fill="${L % 2 ? '#E8F0FB' : '#FDECEC'}" stroke="${L % 2 ? BLUE : RED}" stroke-width="1.2"/>`;
      s += txt(x + lw / 2, 30 + lw + 24, `layer ${L + 1}`, { size: 16, w: 600 }); }
    return svg(W, H, s);
  }
  T.push({ id: 'factors-multiples-primes', match(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s*\b(?:Circle(?: one| Yes or No)?\.|Yes ?No|Explain(?: why| how you know)?\.)\s*/g, ' ').replace(/\s+/g, ' ').trim();
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(); if (!/^G[2-5]$/.test(G)) return null;
    let m0;
    const quick = ctx.mode === 'quick', out = (make, see, kind, q1) => ({ type: 'factors-multiples-primes', kind, make: quick ? [] : make, see: quick ? [q1 && typeof q1 === 'object' ? q1 : see[q1 || 0]] : see });
    // ---- circle from a list: "Circle all the multiples of 3: 12, 18, 20, 30.", "Circle all the multiples of 8. a) 16b) 20c) 32d) 36", "Circle the factors of 18: 4, 6, 9, 5.", "Circle the prime number: 9, 15, 17, 21"
    {
      const cm = /^(?:Circle|Ring) (?:all )?the (multiples?|factors?|prime numbers?) ?(?:of (\d{1,3}))?[.:]?\s*(.+?)\.?(?:\s+and)?\.?$/i.exec(t);
      if (cm && (!!cm[2] === !/prime/i.test(cm[1]))) {
        const lt = cm[3].trim(); let L = null;
        if (/^(?:[a-d]\)\s*\d{1,3}\s*){3,}$/.test(lt)) L = [...lt.matchAll(/[a-d]\)\s*(\d{1,3})/g)].map(x => +x[1]);
        else if (/^\d{1,3}(?:,\s*\d{1,3}){2,}$/.test(lt)) L = lt.split(/,\s*/).map(Number);
        else if (/^\d{1,3}(?:\s+\d{1,3}){2,}$/.test(lt)) L = lt.split(/\s+/).map(Number);   // "23 6 13 18 21 32" 
        if (L && L.length <= 6) {
          const ls = L.join(', ');
          if (/prime/i.test(cm[1])) {
            if (Math.max(...L) > 100) return null;
            const make = [{ text: `Take counters for each number: ${ls}.` }, { text: `Try 2 equal rows, then 3 rows, 4 rows ... Are any left over?` },
              { text: `A prime only makes 1 row of all its counters (or 1 in each row). Circle it.` }];
            const see = [{ text: `A prime number has exactly 2 factors: 1 and itself.` }, { text: `Check each number: ${ls}. Can you find a factor pair other than 1 and the number?` },
              { text: `No other factor pair? Then it is prime. Circle it.` }];
            const pl = /s$/i.test(cm[1]), q6 = L.every(v => v >= 8 && v <= 100) ? { text: `Check each number: ${ls}. Is it in the 2, 3, 5 or 7 times table? The prime ${pl ? 'numbers are' : 'number is'} in none.` } : 1;
            return out(make, see, 'circle-prime', q6);
          }
          const d = +cm[2];
          if (/multiple/i.test(cm[1])) {
            if (d < 2 || d > 15 || Math.max(...L) > 15 * d) return null;
            const top = Math.max(...L), k = Math.ceil(top / d);
            const make = [{ text: `Build towers of ${d} cubes. Put them in a line.`, pic: () => fmTowers(d, Math.min(4, k)) }, { text: `Count in ${d}s as you add each tower. Stop when you pass ${top}.` }, ...(top / d > 6 ? [{ text: `After 5 towers, keep counting in ${d}s on the number line.` }] : []),
              { text: `Check each number: ${ls}. Do you say it when you count in ${d}s? Circle it.` }];
            const see = [{ text: `Count in ${d}s on a number line.`, pic: k <= 12 ? () => fmLine(d, { k }) : undefined }, { text: `Check each number: ${ls}. Do you land on it?` },
              { text: `Circle the numbers you land on. They are multiples of ${d}.` }];
            return out(make, see, 'circle-multiples', { text: `Count in ${d}s on a number line. Which of ${ls} do you land on?`, pic: k <= 12 ? () => fmLine(d, { k }) : undefined });
          }
          if (d > 100 || L.some(v => v > d)) return null;
          const make = [{ text: `Take ${d} counters.`, pic: () => fmPile(d) }, { text: `Try each number: ${ls}. Make rows of that many counters.` },
            { text: `None left over? Then it is a factor of ${d}. Circle it.` }];
          const see = [{ text: `Try each number: ${ls}. Does a whole number fit in ${L[0]} × ☐ = ${d}?`, pic: () => fmTrials(d, L) }, { text: `It works? Then it is a factor of ${d}. Circle it.` }];
          return out(make, see, 'circle-factors', 0);
        }
      }
    }
    // ---- "Circle a common multiple of 3 and 4: 8, 12, 16."
    if ((m0 = /^(?:Circle|Ring) (?:a|the) common multiples? of (\d{1,2}) and (\d{1,2})[.:]?\s*(\d{1,3}(?:,\s*\d{1,3}){2,5})\.?$/i.exec(t))) {
      const a = +m0[1], b = +m0[2], ls = m0[3].split(/,\s*/).join(', '); if (a < 2 || b < 2 || a === b || a > 12 || b > 12) return null;
      const big = Math.max(a, b), sm = Math.min(a, b);
      const make = [{ text: `Make towers of ${big} cubes in one color and towers of ${sm} cubes in another color.`, pic: () => fmTowers2(big, sm) },
        { text: `Lay each color end to end in its own row. Count on in ${big}s along one row and in ${sm}s along the other.` }, { text: `Check each number: ${ls}. Do both rows reach it? Circle it.` }];
      const see = [{ text: `Check each number: ${ls}. Is it in the ${big} times table? Is it in the ${sm} times table?` }, { text: `Circle the number that is in both.` }];
      return out(make, see, 'circle-common-multiple', { text: `Check each number: ${ls}. Is it in the ${big} times table and the ${sm} times table? Circle it.` });
    }
    // ---- "Is 4 a common factor of 32 and 44? 32 ÷ 4 = 44 ÷ 4 ="
    if ((m0 = /^Is (\d{1,2}) a common factor of (\d{1,3}) and (\d{1,3})\??\s*(?:\2 ÷ \1 = \3 ÷ \1 =)?$/i.exec(t))) {
      const d = +m0[1], A = +m0[2], B = +m0[3]; if (d < 2 || A > 144 || B > 144 || d >= Math.min(A, B)) return null;
      const make = Math.max(A, B) > 60 ? [] : [{ text: `Make towers of ${d} cubes.`, pic: () => fmTowers(d, 2) }, { text: `Add 1 tower at a time. Count on in ${d}s. Do you get to ${A} exactly?` }, { text: `Do the same for ${B}.` }];
      const see = [Object.assign({}, fmLineStep(d, A), { text: fmLineStep(d, A).text + ` Do you land on ${A}?` }), Object.assign({}, fmLineStep(d, B), { text: fmLineStep(d, B).text + ` Do you land on ${B}?` }),
        { text: `Yes for both: ${d} is a common factor of ${A} and ${B}. No for one: it is not.` }];
      return out(make, see, 'iscommon', { text: `Count in ${d}s. Do you land on ${A}? Do you land on ${B}? Yes for both: ${d} is a common factor.` });
    }
    // ---- one array on the card: "Use the array. Complete the sentence. and are both factors of 16.", "Write the factor pair. × = 12", "Look at the array. Complete. × = 15, so and are factors of 15."
    if ((m0 = /^(?:Use the array\.(?: Complete the sentence\.)? and are both factors of (\d{1,2})|Write the factor pair\. × = (\d{1,2})|Look at the array\. Complete\. × = (\d{1,2}), so and are factors of \3)\.?$/i.exec(t))) {
      const N = +(m0[1] || m0[2] || m0[3]); if (N < 4 || N > 60) return null;
      const make = [{ text: `Make the array on the card with ${N} counters.` }, { text: `Count the rows. Count the counters in 1 row.` }];
      const see = [{ text: `Count the rows. Write the number.` }, { text: `Count the counters in 1 row. Write the number.` }, { text: `Rows × counters in each row = ${N}. Both numbers are factors of ${N}.` }];
      return out(make, see, 'array', { text: `Count the rows and the counters in 1 row. Rows × counters in each row = ${N}.` });
    }
    if (/true|false|\bsays?\b|\bthinks?\b|venn|\bsort\b|circle|which|odd one|always|sometimes|never|agree|mistake|wrong|right\?|correct\?|\bmost\b|more factors|between|could|\bbags?\b|towers?|plays?\b|swims?|\bbus\b|days?\b|\bcm\b|tiles|garden|children|scale|layers?|divisib|digit|tree|sieve|partition|\bsplit\b|÷|remainder|[<>]|number track|shaded|ringed|look at/i.test(t)) return null;
    const nums = (t.match(/\d[\d,]*/g) || []).map(x => +x.replace(/,/g, '')), only = allowed => nums.every(v => allowed.includes(v));
    const W = s => FM_NUMW[String(s).toLowerCase()] || +s;
    let m;
    // ---- square and cube numbers: "7² =", "6 squared =", "2² = 7² =", "Find 6².", "Is 25 a square number?"
    const sq = [...t.matchAll(/(?<![\d,])(\d{1,2})(?:²| squared)/g)].map(x => +x[1]), cu = [...t.matchAll(/(?<![\d,])(\d{1,2})(?:³| cubed)/g)].map(x => +x[1]);
    if ((sq.length || cu.length) && !(sq.length && cu.length)) {
      const isCube = !!cu.length, ns = [...new Set(isCube ? cu : sq)];
      if (ns.length <= 2 && ns.every(n => n >= 2 && n <= (isCube ? 10 : 12)) && only(ns) && !/=\s*\d+(?!\d*(?:[²³]| squared| cubed))/.test(t)) {   // "9² = 81" (a given answer) stays out
        const n = ns[0], sym = isCube ? '³' : '²', make = [], see = [];
        if (isCube) {
          make.push({ text: `Take interlocking cubes. Make 1 layer: ${n} rows of ${n} cubes.`, pic: () => fmLayers(n, { one: true }) },
            { text: `Make ${n} layers the same. Stack them.`, pic: () => fmLayers(n) }, { text: `Count the cubes in 1 layer. Then count on, 1 layer at a time.` });
          see.push({ text: `${n}${sym} means ${n} × ${n} × ${n}.` }, { text: `Draw ${n} layers. Each layer is ${n} rows of ${n}.`, pic: () => fmLayers(n) },
            { text: `Find ${n} × ${n} first: the cubes in 1 layer. Then multiply by ${n} for the ${n} layers.` });
        } else {
          make.push({ text: `Take square tiles. Make ${n} rows of ${n} tiles. It makes a square.`, pic: () => fmSquare(n) }, { text: `Count the tiles in ${n}s, 1 row at a time.` });
          see.push({ text: `${n}${sym} means ${n} × ${n}.` }, { text: `Draw a square: ${n} rows of ${n}.`, pic: () => fmSquare(n, { row: true }) }, { text: `Count in ${n}s, 1 row at a time.` });
        }
        if (ns.length === 2) { const n2 = ns[1]; make.push({ text: `Do the same for ${n2}${sym}.` }); see.push({ text: `Do the same for ${n2}${sym}: ${n2} × ${n2}${isCube ? ` × ${n2}` : ''}.` }); }
        return out(make, see, isCube ? 'cube' : 'square', 1);
      }
      return null;
    }
    if ((m = /^Is (\d{1,3}) a square number\??\s*(?:Complete\.\s*\1 = × = ²)?$/i.exec(t))) {
      const N = +m[1], r = Math.floor(Math.sqrt(N)); if (N < 4 || N > 144) return null;
      const make = [{ text: `Take ${N} square tiles.`, pic: () => fmPile(N, 'tiles') }, { text: `Try to make a square: 2 rows of 2, 3 rows of 3, 4 rows of 4 ...` }, { text: `Does one square use all ${N} tiles, with none left over?` }];
      const see = [{ text: `A square number is a number times itself: 1 × 1, 2 × 2, 3 × 3 ...` }, { text: `Draw squares: 2 by 2, 3 by 3 ... Count the tiles in each.`, pic: r - 1 >= 2 ? () => fmSquares(Math.min(5, r - 1)) : undefined }, { text: `Does one square make ${N}? Yes: ${N} is a square number. No: it is not.` }];
      return out(make, see, 'square', 2);
    }
    // ---- primes: "Is 5 a prime number?", "Is 51 a prime number?", "Write the factors of 25. Is 25 prime?", "Is 9 prime? 9 = ×"
    if ((m = /^(?:(?:Write|List|Find) (?:all )?the factors of (\d{1,3})\.\s*)?Is (\d{1,3}) (?:a )?prime(?: number)?\??\s*(?:Factors:|\2 = ×|1 has factors?\.|\2 has factors: and \.)?\s*$/i.exec(t)) && (!m[1] || m[1] === m[2])) {
      const N = +m[2]; if (N > 100) return null;
      if (N === 1) {
        const make = [{ text: 'Take 1 counter.' }, { text: 'How many ways can you make equal rows? Count them.' }, { text: 'A prime has exactly 2 factors: 1 and itself. Count the factors of 1.' }];
        const see = [{ text: 'A prime number has exactly 2 factors.' }, { text: 'List the factors of 1. How many are there?', pic: () => fmTrials(1, [1]) }, { text: 'Is it exactly 2?' }];
        return out(make, see, 'prime', 1);
      }
      const ds = []; for (let d = 1; d * d <= N; d++) ds.push(d);
      const make = [{ text: `Take ${N} counters.`, pic: () => fmPile(N) }, { text: `Make 1 row of all ${N}. That is 1 × ${N}.` },
        { text: N < 4 ? `Try 2 equal rows. Are any left over?` : `Try 2 equal rows, then 3 rows, 4 rows ... Are any left over?`, pic: N >= 4 ? () => fmDeal(N, 2, Math.min(2, Math.floor(N / 2) - 1) || 1) : undefined },
        { text: `Keep each way with none left over. Write the 2 numbers: they are factors.` },
        { text: `Count the factors. Exactly 2: prime. More than 2: composite.` }];
      const see = [{ text: `A prime number has exactly 2 factors: 1 and itself.` }, { text: ds.length >= 3 ? `Go in order: 1 × ☐ = ${N}, 2 × ☐ = ${N}, 3 × ☐ = ${N} ... Which ones work?` : `Go in order: ${ds.map(d => `${d} × ☐ = ${N}`).join(', ')}. Which ones work?`, pic: () => fmTrials(N, ds) },
        { text: `Write every factor of ${N} once. Count them. Is it exactly 2?` }];
      return out(make, see, 'prime', 1);
    }
    // ---- is d a factor of N?  "Is 4 a factor of 30?", "Is 6 a factor of 42? 6 × = 42"
    if ((m = /^Is (\d{1,2}) a factor of (\d{1,3})\??\s*(?:Complete\.\s*)?(?:\1 × = \2)?\s*$/i.exec(t))) {
      const d = +m[1], N = +m[2]; if (d < 1 || N > 144 || d >= N) return null;
      if (d === 1) return out(N > 60 ? [] : [{ text: `Take ${N} counters.`, pic: () => fmPile(N) }, { text: `Make rows of 1.` }, { text: `Can you use all ${N} counters, with none left over?` }],
        [{ text: `Is there a whole number for ☐ in 1 × ☐ = ${N}? Yes: 1 is a factor of ${N}. No: it is not.` }], 'isfactor', 0);
      const make = N > 60 ? [] : [{ text: `Take ${N} counters.`, pic: () => fmPile(N) }, { text: `Make rows of ${d}.` }, { text: `Can you use all ${N} counters, with none left over?` }];
      const see = [fmLineStep(d, N), { text: `Do you land on ${N}? Yes: ${d} is a factor of ${N}. No: it is not.` }];
      return out(make, see, 'isfactor', 0);
    }
    // ---- is N a multiple of d?  "Is 24 a multiple of 6?", "Is 57 a multiple of 6?"
    if ((m = /^Is (\d{1,3}) a multiple of (\d{1,2})\??\s*(?:I know because \.*|\1 = × \2)?$/i.exec(t))) {
      const N = +m[1], d = +m[2]; if (d < 2 || N > 144 || d >= N) return null;
      const make = N > 60 ? [] : [{ text: `Make towers of ${d} cubes.`, pic: () => fmTowers(d, 2) }, { text: `Add 1 tower at a time. Count on in ${d}s.` }, { text: `Do you get to ${N} exactly?` }];
      const see = [fmLineStep(d, N), { text: `Do you land on ${N}? Yes: ${N} is a multiple of ${d}. No: it is not.` }];
      return out(make, see, 'ismultiple', 0);
    }
    // ---- multiples: "Write the first 5 multiples of 6.", "Write the multiples of 4 up to 20.", "Write the first 3 multiples of 3. 6 is a multiple of 3 because 3 × = 6"
    if ((m = /^(?:Write|List) the (?:first (\d|three|four|five|six) multiples of (\d{1,2})|multiples of (\d{1,2}) up to (\d{1,3}))\.?\s*(?:,\s*)*(?:(\d+) is a multiple of \2 because \2 × = \5)?$/i.exec(t))) {
      const d = +(m[2] || m[3]), k = m[1] ? W(m[1]) : Math.floor(+m[4] / d); if (!k || k < 2 || k > 10 || d < 2 || (m[4] && +m[4] % d)) return null;
      const make = [{ text: `Make 1 tower of ${d} cubes.`, pic: () => fmTowers(d, 1) }, { text: `Add 1 more tower of ${d}. Count on in ${d}s.`, pic: () => fmTowers(d, 2) },
        { text: m[1] ? `Keep adding 1 tower at a time. Stop at ${k} towers.` : `Keep adding 1 tower at a time. Stop at ${m[4]}.` }];
      const see = [{ text: `Draw a number line. Draw ${k} jumps of ${d} from 0.`, pic: () => fmLine(d, { k }) }, { text: `Write where each jump lands.` }];
      if (m[5]) see.push({ text: `How many jumps of ${d} make ${m[5]}? That is ${d} × ☐ = ${m[5]}.` });
      return out(make, see, 'multiples', 0);
    }
    // ---- common multiples: "Find the first common multiple of 8 and 12.", "Write the first three common multiples of 3 and 6.", "Find a common multiple of 4 and 6."
    if ((m = /^(?:Find|Write|List) (?:the )?(?:(first) (?:(\w+) )?common multiples? of|common multiples of|a common multiple of|(multiples) of) (\d{1,2}) and (\d{1,2})\.?(?: List the greater number first\.)?(?: Ring the common multiples\.)?(?: \d+: \d+: Common:| \d+s: \d+s:\s*(?:,\s*)*| Common multiples: First common multiple:| First common multiple:)?$/i.exec(t)) && (!m[3] || / Ring the common multiples\.$/.test(t))) {
      let a = +m[4], b = +m[5]; const k = m[2] ? W(m[2]) : 1; if (!k || k > 5 || a < 2 || b < 2 || a === b) return null;
      if (!only([a, b])) return null;
      const big = Math.max(a, b), sm = Math.min(a, b), lcm = a * b / fmGcd(a, b), nb = Math.max(6, Math.min(10, lcm / sm + 1)); if (lcm / sm > 9) return null;
      const make = [{ text: `Make towers of ${big} cubes in one color and towers of ${sm} cubes in another color.`, pic: () => fmTowers2(big, sm) },
        { text: `Lay each color end to end in its own row. Count on in ${big}s along one row and in ${sm}s along the other.` },
        { text: k > 1 ? `Where do both rows reach the same number? Find the first ${k} times.` : m[3] ? `Where do both rows reach the same number? Find each one.` : `Where do both rows first reach the same number?` }];
      const see = [{ text: `${big} is the greater number. Write its multiples in a row first.`, pic: () => fmTwoRows(big, sm, nb) },
        { text: `Under it, write the multiples of ${sm}.` }, { text: k > 1 ? `Ring the numbers in both rows. Write the first ${k}.` : m[3] ? `Ring the numbers that are in both rows.` : m[1] ? `Ring the first number that is in both rows.` : `Ring a number that is in both rows.` }];
      return out(make, see, 'common-multiples', { text: `Write the multiples of ${big} in a row and the multiples of ${sm} under them. Ring a number in both rows.`, pic: () => fmTwoRows(big, sm, nb) });
    }
    // ---- common factors: "Find the common factors of 14 and 21.", "What is the greatest common factor of 27 and 36?"
    if ((m = /^(?:List the factors\. )?(?:(?:Find|Write|List|What are|Ring) the (greatest (?:\(biggest\) )?)?common factors? of|What is the (greatest (?:\(biggest\) )?)common factor of|(A) common factor of) (\d{1,2}) and (\d{1,2})(?: is)?\??\.?(?: Common(?: factors)?:(?: and)?)?(?: Factors of \4: Factors of \5: Common factors:)?(?: \4: \5: Greatest common factor:)?(?: \5: Common:)?$/i.exec(t))) {
      const a = +m[4], b = +m[5], gr = !!(m[1] || m[2]), one = !!m[3]; if (a < 2 || b < 2 || a === b || !only([a, b])) return null;
      const make = [{ text: `Take ${a} counters. Make every array you can: 1 row, 2 rows, 3 rows ...`, pic: () => fmDeal(a, 2, Math.min(2, Math.floor(a / 2) - 1) || 1) },
        { text: `Each number of rows that works is a factor of ${a}. Write them.` }, { text: `Do the same with ${b} counters.` },
        { text: gr ? `Put a cube on each number that worked for both. Which is the greatest?` : `Put a cube on each number that worked for both.` }];
      const see = [{ text: `List the factors of ${a} in order. Join each pair with an arc.`, pic: () => fmRainbow(a, { lab: `factors of ${a}`, col: RED }) },
        { text: `List the factors of ${b} the same way, in another color.`, pic: () => fmRainbow(b, { lab: `factors of ${b}`, col: BLUE }) },
        { text: one ? `Ring a number that is in both lists.` : `Ring each number that is in both lists.` }];
      if (gr) see.push({ text: 'Which ringed number is the greatest?' });
      return out(make, see, 'common-factors', { text: `List the factors of ${a}. List the factors of ${b}. Ring ${one ? 'a number' : 'the numbers'} in both lists.`, pic: () => fmRainbow(a, { lab: `factors of ${a}`, col: RED }) });
    }
    // ---- one factor pair: "Write a factor pair of 18: 18 = ×", "Give a factor pair of 12: × = 12", "Write the factor pair. × = 12"
    if ((m = /^(?:Write|Give) (?:a|the) factor pair(?: of (\d{1,3}))?[.:]?\s*(?:(\d{1,3}) = ×|× = (\d{1,3}))?\.?$/i.exec(t))) {
      const N = +(m[1] || m[2] || m[3]); if (!N || N < 4 || N > 100 || [m[1], m[2], m[3]].filter(Boolean).some(x => +x !== N)) return null;
      const make = [{ text: `Take ${N} counters.`, pic: () => fmPile(N) }, { text: `Try to make equal rows: 2 rows, 3 rows ...`, pic: () => fmDeal(N, 2, Math.min(2, Math.floor(N / 2) - 1) || 1) }, { text: `When there are none left over, count the rows and the counters in each row.` }];
      const see = [{ text: `Try 2 × ☐ = ${N}. Does a number fit?` }, { text: `If not, try 3 × ☐ = ${N}, then 4 × ☐ = ${N}.` }, { text: `The 2 numbers that work are a factor pair.` }];
      return out(make, see, 'pair', 0);
    }
    // ---- all the factors (or factor pairs) of N: "Find all the factors of 45.", "Find all the factor pairs of 24. 1 × = 24 2 × = 24 ...", "Complete the factor rainbow for 28.", "Fill the factor bug for 22.", "Make arrays with 21 counters. What are the factors of 21?", "Factor pairs of 30: 2 × , 3 × , 5 ×"
    if ((m = /(?:(?:Find|Write|List|Complete)(?: all)? the factors? (?:pairs )?of|factor (?:rainbow|bug) for|What are the factors of|Factor pairs of|factors of) (\d{1,3})\b/i.exec(t)) && !/common|prime|square|multiple|\band\b \d/i.test(t)) {
      const N = +m[1]; if (N < 4 || N > 100) return null;
      const small = []; for (let d = 1; d * d <= N; d++) small.push(d);
      if (!only([N, ...small, ...fmFactors(N)])) return null;   // the pairs on the card ("1 × = 24 2 × = 24") use the small factors only
      const pairs = /pair/i.test(t), bug = /factor bug/i.test(t), rainbow = /rainbow/i.test(t);
      const make = [{ text: `Take ${N} counters.`, pic: () => fmPile(N) }, { text: `Make 1 row of all ${N}.` },
        { text: `Try 2 equal rows. Deal the counters 1 at a time. Are any left over?`, pic: () => fmDeal(N, 2, Math.min(2, Math.floor(N / 2) - 1) || 1) },
        { text: `Try 3 rows, then 4 rows ... in order. Keep each way with none left over.` },
        { text: `Stop when you get a pair you already have, the other way round.` }];
      const see = [{ text: `Go in order: 1 × ☐ = ${fmt(N)}, 2 × ☐ = ${fmt(N)}, 3 × ☐ = ${fmt(N)} ... Which ones work?`, pic: () => fmTrials(N, small) },
        { text: `The table stops at ${small[small.length - 1]}. After ${small[small.length - 1]}, each pair is one you already have, the other way round.` }];
      if (bug) see.push({ text: `Write each pair on the factor bug: one number on each side.` });
      else see.push({ text: `Write the factors in order on a line. Join each pair with an arc${rainbow ? ': the factor rainbow' : ''}.`, pic: () => fmRainbow(N) });
      if (!pairs && !bug) see.push({ text: `Write each factor once.` });
      return out(make, see, pairs || bug ? 'pairs' : 'factors', 0);
    }
    return null;
  } });

  /* ---------------------------------------------------------------- convert-units: convert lengths, masses and capacities, metric and customary (G2-G5)
     Follows the cards: N meter sticks (1 kg bags, 1 L bottles, 1 cm rods, cards of 1,000 m, foot rulers ...) laid out and
     counted in 100s (1,000s, 12s ...); a bar of N parts with the small unit in each part; small to big: groups of the
     factor, or a double number line (the big unit on top, the small one below) with the answer an empty box; mixed units
     (2 km 400 m) as a bar 1,000 | 1,000 | 400; partition (316 cm) into the hundreds and the rest; 1/2 or 1/4 of a unit as a
     bar in equal parts; "650 g + ? = 1 kg" as a bar of 1,000 with the gap; metric to customary (1 inch ≈ 2.5 cm,
     5 miles ≈ 8 km) on a double number line, or a table with × k for big steps. G4-G5 decimals (3.5 m, 47,500 mm) and big
     numbers use the powers-of-10 place value chart (each digit moves 2 places). No step or picture gives the answer.
     Time (time-durations) and money (count-money) are not read here; stories, true or false, compare and claims are left out. */
  const CU_UNITS = [   // id, word pattern, label in pictures and steps (metric) or [singular, plural] (customary)
    ['mm', 'mm|millimet(?:er|re)s?'], ['cm', 'cm|centimet(?:er|re)s?'], ['km', 'km|kilomet(?:er|re)s?'], ['m', 'm|met(?:er|re)s?'],
    ['kg', 'kg|kilograms?'], ['g', 'g|grams?'], ['mL', 'm[lL]|millilit(?:er|re)s?'], ['L', 'L|lit(?:er|re)s?'],
    ['inch', 'inch(?:es)?'], ['foot', 'foot|feet|ft'], ['yard', 'yards?|yd'], ['mile', 'miles?'],
    ['oz', 'ounces?|oz'], ['lb', 'pounds?|lbs?'], ['ton', 'tons?'], ['cup', 'cups?'], ['pint', 'pints?'], ['quart', 'quarts?'], ['gallon', 'gallons?']];
  const CU_RX = CU_UNITS.map(u => u[1]).join('|');
  const cuId = w => { for (const [id, p] of CU_UNITS) if (new RegExp(`^(?:${p})$`, id === 'L' || id === 'm' || id === 'g' ? '' : 'i').test(w)) return id; return null; };
  const CU_WORD = { mm: 'millimeters', cm: 'centimeters', m: 'meters', km: 'kilometers', g: 'grams', kg: 'kilograms', mL: 'milliliters', L: 'liters', inch: 'inches', foot: 'feet', yard: 'yards', mile: 'miles', oz: 'ounces', lb: 'pounds', ton: 'tons', cup: 'cups', pint: 'pints', quart: 'quarts', gallon: 'gallons' };
  const CU_ONE = { inch: 'inch', foot: 'foot', yard: 'yard', mile: 'mile', oz: 'ounce', lb: 'pound', ton: 'ton', cup: 'cup', pint: 'pint', quart: 'quart', gallon: 'gallon' };
  const CU_METRIC = new Set(['mm', 'cm', 'm', 'km', 'g', 'kg', 'mL', 'L']);
  const CU_F = { 'km>m': 1000, 'm>cm': 100, 'cm>mm': 10, 'm>mm': 1000, 'kg>g': 1000, 'L>mL': 1000, 'foot>inch': 12, 'yard>foot': 3, 'yard>inch': 36, 'mile>foot': 5280, 'mile>yard': 1760, 'lb>oz': 16, 'ton>lb': 2000, 'gallon>quart': 4, 'quart>pint': 2, 'pint>cup': 2, 'gallon>pint': 8, 'gallon>cup': 16, 'quart>cup': 4 };
  const CU_APX = { 'inch>cm': [1, 2.5], 'kg>lb': [1, 2.2], 'mile>km': [5, 8] };   // 1 inch ≈ 2.5 cm, 5 miles ≈ 8 km (the cards' facts; a given fact in the words wins)
  // what you hold for 1 big unit: [name, plural, shape]
  const CU_OBJ = { m: ['meter stick', 'meter sticks', 'stick'], cm: ['rod', 'rods', 'rod', 1], km: ['card', 'cards', 'card', 1], kg: ['bag', 'bags', 'bag', 1], L: ['bottle', 'bottles', 'bottle', 1],
    foot: ['foot ruler', 'foot rulers', 'stick'], yard: ['yardstick', 'yardsticks', 'stick'], mile: ['card', 'cards', 'card', 1], lb: ['bag', 'bags', 'bag', 1], ton: ['card', 'cards', 'card', 1],
    gallon: ['gallon jug', 'gallon jugs', 'bottle'], quart: ['quart jug', 'quart jugs', 'bottle'], pint: ['pint jug', 'pint jugs', 'bottle'] };   // [one, many, shape, says "of 1 kg"]
  const cuNum = s => { s = String(s).trim(); const f = /^(\d+)\/(\d+)$/.exec(s); if (f) return +f[1] / +f[2]; return parseFloat(s.replace(/,/g, '')); };
  const cuFmt = v => { const r = Math.round(v * 1000) / 1000; return Number.isInteger(r) ? fmt(r) : r.toLocaleString('en-US', { maximumFractionDigits: 3 }); };
  const cuLab = (v, u) => CU_METRIC.has(u) ? `${cuFmt(v)}\u00a0${u}` : `${cuFmt(v)}\u00a0${v === 1 ? CU_ONE[u] : CU_WORD[u]}`;
  const cuU = (u, v) => CU_METRIC.has(u) ? u : v === 1 ? CU_ONE[u] : CU_WORD[u];   // the unit as the steps say it
  const cuRel = (a, b) => CU_F[`${a}>${b}`] ? { big: a, small: b, F: CU_F[`${a}>${b}`] } : CU_F[`${b}>${a}`] ? { big: b, small: a, F: CU_F[`${b}>${a}`] } : null;
  // one unit object: a ruler stick, a rod, a card, a bag or a bottle, w x h at (x, y), with its two labels
  function cuObj(shape, x, y, w, h, top, low, o) {
    o = o || {}; const dash = o.dash ? ' stroke-dasharray="7 5"' : '', fill = o.dash ? '#fff' : o.fill || '#FFF3D6', st = o.dash ? MUTE : INK; let s = '';
    if (shape === 'bag') s += `<path d="M${x + w * .18} ${y + 10}Q${x + w / 2} ${y - 4} ${x + w * .82} ${y + 10}L${x + w} ${y + h}L${x} ${y + h}Z" fill="${o.dash ? '#fff' : '#F3E3C3'}" stroke="${st}" stroke-width="2.2"${dash}/>`;
    else if (shape === 'bottle') s += `<path d="M${x + w * .36} ${y}h${w * .28}v${h * .16}l${w * .3} ${h * .14}v${h * .7}h${-w * .88}v${-h * .7}l${w * .3} ${-h * .14}z" fill="${o.dash ? '#fff' : '#DCEBFA'}" stroke="${st}" stroke-width="2.2"${dash}/>`;
    else { s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${shape === 'card' ? 8 : 3}" fill="${shape === 'card' ? (o.dash ? '#fff' : '#E8F0FB') : fill}" stroke="${st}" stroke-width="2.2"${dash}/>`;
      if ((shape === 'stick' || shape === 'rod') && !o.dash && !o.noTicks) { const sp = o.ticks || 10, mj = o.major || 5;   // sp spaces: a foot ruler 12, a yardstick 36, else 10
        for (let k = 1; k < sp; k++) s += `<line x1="${x + k * w / sp}" x2="${x + k * w / sp}" y1="${y}" y2="${y + (k % mj ? 7 : 12)}" stroke="${INK}" stroke-width="${sp > 20 ? 1 : 1.3}"/>`; } }
    const ty = shape === 'bag' || shape === 'bottle' ? y + h * .62 : y + h / 2 + 1;
    if (top) s += txt(x + w / 2, ty, top, { size: o.fs || 17, fill: o.dash ? MUTE : INK });
    if (low != null) s += txt(x + w / 2, y + h + 18, low, { size: o.fs2 || 15, w: 600, fill: o.dash ? MUTE : '#5F6B7A' });
    return s;
  }
  // a row of n objects for 1 big unit each (o.extra: a last smaller piece {top, low, frac}; o.totals: [labels] under each, '' = empty box; o.dashFrom)
  function cuObjs(n, big, small, F, o) {
    o = o || {}; const [, , shape] = CU_OBJ[big] || ['', '', 'card'], long = shape === 'stick' || shape === 'card';
    const all = n + (o.extra ? 1 : 0) + (o.dots ? 1 : 0), per = long ? Math.min(all, 4) : Math.min(all, 6), w = long ? (per <= 3 ? 150 : 128) : shape === 'rod' ? 92 : 84, h = long ? 46 : shape === 'rod' ? 34 : 78, gx = long ? 8 : 16;
    const rows = Math.ceil(all / per), rh = h + (o.totals ? 84 : 40), W = Math.max(300, 20 + per * (w + gx)), H = 18 + rows * rh;
    const tk = big === 'foot' ? { ticks: 12, major: 6 } : big === 'yard' ? { ticks: 36, major: 12 } : {};
    let s = '';
    for (let i = 0; i < all; i++) { const r = Math.floor(i / per), c = i % per, x = 10 + c * (w + gx), y = 14 + r * rh, ex = o.extra && i === n;
      if (o.dots && i === all - 1) { s += txt(x + 34, y + h / 2, '...', { size: 30, fill: MUTE }); continue; }
      const ww = ex ? Math.max(56, w * Math.min(1, o.extra.frac || .5)) : w;
      let top = ex ? o.extra.top : cuLab(1, big), low = ex ? o.extra.low : o.ask ? `? ${cuU(small, 2)}` : cuLab(F, small);
      const fs = Math.floor((ww - (shape === 'bag' ? 22 : 10)) / (0.6 * String(top).length));
      if (ex && fs < 14) { low = top; top = ''; }   // a small last piece: its label goes under it
      s += cuObj(shape, x, y, ww, h, top, low, Object.assign({ dash: o.dashFrom != null && i >= o.dashFrom, fill: ex ? '#FDECEC' : null, fs: Math.max(13, Math.min(17, fs)), noTicks: !!ex }, tk));
      if (o.totals && i < o.totals.length) { const v = o.totals[i], need = Math.max(76, String(v).length * 13 + 22), bw = Math.min(need, w + gx - 6), tfs = need > bw ? 15 : 18, bx = x + ww / 2 - bw / 2, by = y + h + 32;
        s += `<rect x="${bx}" y="${by}" width="${bw}" height="38" rx="6" fill="#fff" stroke="${v ? GOLD : INK}" stroke-width="${v ? 2.8 : 2.2}"${v ? '' : ' stroke-dasharray="6 4"'}/>`;
        if (v) s += txt(x + ww / 2, by + 20, v, { size: tfs, fill: '#6E4300' }); } }
    return svg(W, H, s);
  }
  // the fact picture: 1 big unit with the small units to count. A ruler has its true spaces (a foot 12, 1 cm 10, a yardstick 36);
  // foot rulers under a yardstick; or 2 small weights (cups, jugs) and "..." filling 1 big one
  function cuFactPic(big, small, F) {
    const rul = (x, y, w, h, sp, mj, lab) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="#FFF3D6" stroke="${INK}" stroke-width="2.2"/>`
      + Array.from({ length: sp - 1 }, (_, k) => `<line x1="${x + (k + 1) * w / sp}" x2="${x + (k + 1) * w / sp}" y1="${y}" y2="${y + ((k + 1) % mj ? 12 : 22)}" stroke="${INK}" stroke-width="1.6"/>`).join('')
      + (lab ? txt(x + w / 2, y + h - 14, lab, { size: 18 }) : '');
    if (big === 'foot' && small === 'inch') return svg(580, 90, rul(20, 14, 540, 64, 12, 6, '1 foot'));
    if (big === 'cm' && small === 'mm') return svg(480, 96, rul(40, 14, 400, 64, 10, 5, '1 cm') + txt(240, 92, 'a close look at 1 cm', { size: 14, fill: MUTE }));
    if (big === 'yard' && small === 'inch') return svg(600, 90, rul(20, 14, 560, 64, 36, 12, '1 yard'));
    if (big === 'yard' && small === 'foot') return svg(600, 160, rul(20, 14, 558, 56, 3, 1, '1 yard') + [0, 1, 2].map(i => rul(20 + i * 186, 86, 186, 56, 12, 6, '1 foot')).join(''));
    const kinds = { kg: ['weight', 'bag'], lb: ['weight', 'bag'], L: ['cup', 'bottle'], gallon: ['bottle', 'bottle'], quart: ['bottle', 'bottle'], pint: ['cup', 'bottle'] }[big];
    if (!kinds) return null;
    if (small === 'cup') kinds[0] = 'cup';
    const one = (kind, x, y, w, h, lab) => kind === 'weight' ? `<path d="M${x + w * .2} ${y + 14}h${w * .6}l${w * .2} ${h - 14}h${-w}z" fill="#C9CED6" stroke="${INK}" stroke-width="2.2"/><rect x="${x + w * .38}" y="${y}" width="${w * .24}" height="14" rx="4" fill="#C9CED6" stroke="${INK}" stroke-width="2"/>` + txt(x + w / 2, y + h * .66, lab, { size: 15 })
      : kind === 'cup' ? `<path d="M${x} ${y + 10}h${w}l${-w * .12} ${h - 10}h${-w * .76}z" fill="#DCEBFA" stroke="${INK}" stroke-width="2.2"/>` + txt(x + w / 2, y + h * .62, lab, { size: 15 })
      : cuObj(kind, x, y, w, h, lab, null, { fs: 15 });
    const sl = big === 'kg' || big === 'L' ? cuLab(100, small) : cuLab(1, small), bl = cuLab(1, big), sw = kinds[0] === 'bottle' ? 80 : 76, sh = kinds[0] === 'bottle' ? 96 : 66;
    let s = defs + one(kinds[0], 14, 120 - sh, sw, sh, sl) + one(kinds[0], 14 + sw + 14, 120 - sh, sw, sh, sl) + txt(14 + 2 * sw + 52, 96, '...', { size: 30, fill: MUTE });
    s += `<path d="M${2 * sw + 96} 86H${2 * sw + 150}" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`;
    s += one(kinds[1], 2 * sw + 166, 14, 104, 110, bl);
    return svg(2 * sw + 300, 140, s);
  }
  // a bar in parts: parts [{lab, w, shade, dash, q}] (w: share of the width), o.top: the bracket label over the whole ('' none), o.under: [label | '' box | null] under each part
  function cuBar(parts, o) {
    o = o || {}; const W = 600, x0 = 20, BW = W - 40, y = o.top ? 70 : 20, bh = 60, tw = parts.reduce((a, p) => a + (p.w || 1), 0); let s = '', x = x0;
    const lowY = y + bh + (o.under ? 60 : 0);   // where a label too big for its part goes, under the bar on a short leader line
    let low = false;
    if (o.top) s += `<path d="M${x0} ${y - 10}V${y - 26}H${x0 + BW}V${y - 10}" fill="none" stroke="${INK}" stroke-width="2.2"/>` + txt(x0 + BW / 2, y - 44, o.top, { size: 21, fill: o.top.startsWith('?') ? '#6E4300' : INK });
    parts.forEach((p, i) => { const w = BW * (p.w || 1) / tw;
      s += `<rect x="${x}" y="${y}" width="${w}" height="${bh}" fill="${p.shade ? '#FFE08A' : p.dash ? '#fff' : p.fill || '#E8F0FB'}" stroke="${p.dash ? MUTE : INK}" stroke-width="2.4"${p.dash ? ' stroke-dasharray="7 5"' : ''}/>`;
      const fsz = Math.min(20, (w - 8) / (0.6 * Math.max(3, String(p.lab || '').length)));
      if (p.lab && fsz >= 16) s += txt(x + w / 2, y + bh / 2 + 1, p.lab, { size: fsz, fill: p.q ? '#6E4300' : INK });
      else if (p.lab) { low = true; s += `<line x1="${x + w / 2}" x2="${x + w / 2}" y1="${o.under ? lowY - 10 : y + bh}" y2="${lowY + 14}" stroke="${MUTE}" stroke-width="1.6"/>` + txt(x + w / 2, lowY + 30, p.lab, { size: 16, fill: p.q ? '#6E4300' : INK, anchor: i === parts.length - 1 && x + w / 2 > W - 60 ? 'end' : 'middle' }); }
      if (o.under && o.under[i] != null) { const v = o.under[i], bw = Math.max(Math.min(w - 6, 90), 54);
        s += `<rect x="${x + w / 2 - bw / 2}" y="${y + bh + 12}" width="${bw}" height="36" rx="6" fill="#fff" stroke="${v ? GOLD : INK}" stroke-width="2.4"${v ? '' : ' stroke-dasharray="6 4"'}/>`;
        if (v) s += txt(x + w / 2, y + bh + 31, v, { size: Math.max(14, Math.min(18, fsz)), fill: '#6E4300' }); }
      x += w; });
    let H = y + bh + (o.under ? 60 : 16);
    if (low) H = lowY + 44;
    if (o.note) { s += txt(x0 + BW / 2, H + 8, o.note, { size: 18, fill: '#5F6B7A' }); H += 30; }
    return svg(W, H, s);
  }
  // a double number line: n + 1 ticks, top[i] / bot[i] labels (null: none, '': an empty box), units at the left; o.jump: a gold arc on the top line from 0 to that tick
  function cuDNL(n, top, bot, uT, uB, o) {
    o = o || {}; const W = 620, x0 = 96, x1 = W - 62, X = i => x0 + (x1 - x0) * i / n, yT = 70, yB = 150; let s = defs;
    s += txt(x0 - 22, yT, uT, { size: 18, anchor: 'end', fill: BLUE }) + txt(x0 - 22, yB, uB, { size: 18, anchor: 'end', fill: RED });
    s += `<line x1="${x0}" x2="${x1 + 14}" y1="${yT}" y2="${yT}" stroke="${INK}" stroke-width="3"/><line x1="${x0}" x2="${x1 + 14}" y1="${yB}" y2="${yB}" stroke="${INK}" stroke-width="3"/>`;
    const fs = n > 10 ? 14 : n > 6 ? 16 : 19;
    for (let i = 0; i <= n; i++) { const x = X(i);
      s += `<line x1="${x}" x2="${x}" y1="${yT - 9}" y2="${yT + 9}" stroke="${INK}" stroke-width="2"/><line x1="${x}" x2="${x}" y1="${yB - 9}" y2="${yB + 9}" stroke="${INK}" stroke-width="2"/>`;
      [[top[i], yT - 26, BLUE], [bot[i], yB + 28, RED]].forEach(([v, y, c]) => {
        if (v === '') s += `<rect x="${x - 30}" y="${y - 17}" width="60" height="34" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>`;
        else if (v != null) s += txt(x, y, v, { size: fs, fill: c }); }); }
    if (o.jump) s += `<path d="M${X(0)} ${yT - 44}Q${(X(0) + X(o.jump)) / 2} ${yT - 74} ${X(o.jump)} ${yT - 44}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`;
    return svgV(W, o.jump ? -12 : 20, o.jump ? 222 : 186, s);
  }
  // a two-row table: [a1, b1] then [a2, b2] (null: an empty box) with a × k arrow on a side; arr: 'both' (default), 'left', 'right' or 'none'
  function cuTable(a1, b1, a2, b2, uA, uB, kl, arr) {
    arr = arr || 'both'; const cx = [200, 420], y1 = 70, y2 = 170; let s = defs;
    const cell = (x, y, v, c) => v == null ? `<rect x="${x - 44}" y="${y - 24}" width="88" height="48" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>` : box(x, y, v, c, 24);
    s += txt(cx[0], 24, uA, { size: 19, fill: BLUE }) + txt(cx[1], 24, uB, { size: 19, fill: RED });
    [[a1, b1, y1], [a2, b2, y2]].forEach(([a, b, y]) => { s += cell(cx[0], y, a, BLUE) + cell(cx[1], y, b, RED); });
    if (arr === 'both' || arr === 'left') s += `<path d="M${cx[0] - 70} ${y1 + 6}Q${cx[0] - 112} ${(y1 + y2) / 2} ${cx[0] - 70} ${y2 - 6}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>` + txt(cx[0] - 118, (y1 + y2) / 2, kl, { size: 19, fill: '#6E4300', anchor: 'end' });
    if (arr === 'both' || arr === 'right') s += `<path d="M${cx[1] + 70} ${y1 + 6}Q${cx[1] + 112} ${(y1 + y2) / 2} ${cx[1] + 70} ${y2 - 6}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>` + txt(cx[1] + 118, (y1 + y2) / 2, kl, { size: 19, fill: '#6E4300', anchor: 'start' });
    return svg(620, 210, s);
  }
  // a measuring jug (or scale bowl) for 1 big unit with A small units in it
  function cuJug(A, F, small, big) {
    const W = 360, x = 110, y = 20, w = 140, h = 220, lev = y + h - h * A / F; let s = '';
    s += `<rect x="${x}" y="${lev}" width="${w}" height="${y + h - lev}" fill="#BBDDF7"/>`;
    s += `<path d="M${x} ${y}V${y + h}H${x + w}V${y}" fill="none" stroke="${INK}" stroke-width="3"/>`;
    for (let k = 1; k <= 10; k++) { const yy = y + h - h * k / 10; s += `<line x1="${x}" x2="${x + (k % 5 ? 16 : 28)}" y1="${yy}" y2="${yy}" stroke="${INK}" stroke-width="1.6"/>`;
      if (k === 10) s += txt(x - 10, yy, cuLab(1, big), { size: 16, anchor: 'end' }); }
    s += `<line x1="${x - 6}" x2="${x + w + 6}" y1="${lev}" y2="${lev}" stroke="${RED}" stroke-width="2.6"/>` + txt(x + w + 12, lev, cuLab(A, small), { size: 17, anchor: 'start', fill: RED });
    return svg(W + 40, y + h + 20, s);
  }

  T.push({ id: 'convert-units', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, ''); if (!/^[2-5]$/.test(G)) return null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s+/g, ' ').replace(/\bis about\b/gi, '≈').replace(/\s*≈\s*/g, ' ≈ ');
    t = t.replace(/\bSay: big to small, multiply\. Small to big, divide\. ?/, '');   // a chant, not a problem
    // the same conversions in other words: "1 foot is 12 inches. How many inches are 2 feet? 2 feet =", "1 km = ? m", "Omar is 4 feet 8 inches tall. Find Omar's height in inches.", "A rope is 900 cm long. ... How long is it in m? m"
    t = t.replace(/^1 (foot|yard|meter|kilogram|liter) is ([\d,]+) (\w+)\. How many \3 are ([\d,]+) (\w+)\? \4 \5 =$/, '1 $1 = $2 $3. $4 $5 = $3')
      .replace(/= \? ([a-zA-Z])/g, '= $1')
      .replace(/^[A-Z][a-z]+ is (\d+ feet \d+ inch(?:es)?) tall\. Find [A-Z][a-z]+'s height in inches\. (Use the fact: 1 foot = 12 inches\. )?inches$/, '$2$1 = inches')
      .replace(/^A [a-z]+ is ([\d,]+ (?:cm|m|mm)) long\. ((?:100 cm = 1 m|1 m = 100 cm)\. )?How long is it in (cm|m|mm)\? \3$/, '$2$1 = $3');
    if (/^Complete the table\.(?: [\d,.]+ [a-z]+ = [a-z]+)?$/i.test(t)) { const tb = cuCardTable(ctx.el), r = tb && cuRel(tb.uT, tb.uB);
      if (r && r.big === tb.uT && tb.bot.every((v, i) => v == null || v === tb.top[i] * r.F) && tb.top.every(v => Number.isInteger(v) && v <= 12)) return cuRowSteps(tb, r.F, ctx); }
    t = t.replace(/:\s*[\d,.]+\s*,\s*[\d,.]+\s*,?\s*or\s*[\d,.]+\s*\?/g, '.');   // "1 m = cm: 10, 100 or 1,000?" (the choices are not numbers to read)
    if (/true|false|\bsays?\b|correct|explain|wrong|mistake|\bcircle\b|compare|[<>]|greater|greatest|\bless\b|least|longer|shorter|heavier|lighter|farther|taller|\bwhich\b|\bwho\b|\border\b|estimate|measure|perimeter|\barea\b|speed|per hour|recipe|how far|how long|\bleft\b|in all|total|altogether|\bbuys?\b|\bcuts?\b|\bpours?\b|\blaps?\b|\bdraw\b|interval|\bmore than|\bminutes?\b|\bhours?\b|\bdays?\b|dirham|riyal|\bdh\b|\bQR\b|[+−-]\s*\d|\d\s*[+−]|\bunder\b/i.test(t) || /\buses?\b/.test(t)) {
      if (!/^(?:[A-Z][^.]*\. )?(?:[\d,]+ (?:mL|g|m|cm|mm|ml)) \+ (?:mL|g|m|cm|mm|ml) = 1 (?:L|kg|m|cm|km)\b/.test(t.replace(/^Complete\. /, ''))) return null; }
    const N = '(\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?|\\d+\\/\\d+)', U = `(${CU_RX})`, B = '(?![\\w\\u00b2])';
    const NX = `(?! ?\\d[\\d,.]* ?(?:${CU_RX})${B}(?! ?[=≈]))`;   // the answer unit, not "= m 45 cm" (a next problem "3 km = m" may follow)
    let w = ' ' + t + ' ';
    const tasks = [], given = {}, blank = (m) => { w = w.slice(0, m.index) + ' '.repeat(m[0].length) + w.slice(m.index + m[0].length); };
    const each = (rx, fn) => { let m; const re = new RegExp(rx, 'g'); const found = []; while ((m = re.exec(w))) found.push(m); found.forEach(m0 => { if (fn(m0) !== false) blank(m0); }); };
    // given facts: "1 foot = 12 inches", "1 inch ≈ 2.5 cm", "5 miles ≈ 8 km", "Each bar is 1 m"
    each(`(?<![\\d.,/])${N} ${U}${B} (=|≈) ${N} ${U}${B}`, m => { const a = cuNum(m[1]), b = cuNum(m[4]), u1 = cuId(m[2]), u2 = cuId(m[5]); if (!u1 || !u2) return false;
      if (m[3] === '≈') { given[`${u1}>${u2}`] = [a, b]; return; }
      const r = cuRel(u1, u2); if (!r) return false; if (a !== 1 && b !== 1) return false; given.f = given.f || []; given.f.push(m[0]); });
    each(`\\b[Ee]ach (?:bar|part|rod|stick|card|step) is 1 ${U}${B}`, m => !!cuId(m[1]));
    // scaffolds the card prints: "2 × 16 =", "1,000 ÷ 4 ="
    const scaf = []; each(`(?<![\\d.,])${N} ([×÷]) ${N} =`, m => { scaf.push([cuNum(m[1]), m[2], cuNum(m[3])]); });
    const add = (o, idx) => { if (!o) return false; const k = [o.kind, o.a, o.b, o.u1, o.u2, o.u3].join('|'); if (!tasks.some(x => x.key === k)) tasks.push(Object.assign(o, { key: k, idx })); };
    // mixed to small: "2 km 400 m = m"
    each(`(?<![\\d.,/])${N} ${U}${B} (?:and )?${N} ${U}${B} = ${U}${B}${NX}`, m => { const u1 = cuId(m[2]), u2 = cuId(m[4]), u3 = cuId(m[5]), r = cuRel(u1, u2);
      if (!r || r.big !== u1 || u3 !== u2) return false; return add({ kind: 'm2s', a: cuNum(m[1]), b: cuNum(m[3]), u1, u2, F: r.F }, m.index); });
    // small to mixed: "316 cm = m cm", "63 mm = cm and mm"
    each(`(?<![\\d.,/])${N} ${U}${B} = ${U}${B} (?:and )?${U}${B}${NX}`, m => { const u1 = cuId(m[2]), u2 = cuId(m[3]), u3 = cuId(m[4]), r = cuRel(u1, u2);
      if (!r || r.big !== u2 || u3 !== u1) return false; return add({ kind: 's2m', a: cuNum(m[1]), u1, u2, F: r.F }, m.index); });
    // a fraction of a unit: "1/4 L = mL", "1 half of a liter = mL"
    each(`(?<![\\d.,/])(\\d\\/\\d|1 half of an?|half of an?) ${U}${B} = ${U}${B}${NX}`, m => { const u1 = cuId(m[2]), u2 = cuId(m[3]), r = cuRel(u1, u2), fr = /\//.test(m[1]) ? m[1].split('/').map(Number) : [1, 2];
      if (!r || r.big !== u1 || ![2, 4].includes(fr[1]) || fr[0] >= fr[1]) return false; return add({ kind: 'frac', a: fr[0] / fr[1], n: fr[0], d: fr[1], u1, u2, F: r.F }, m.index); });
    // to 1 big unit: "750 mL + mL = 1 L"
    each(`(?<![\\d.,/])${N} ${U}${B} \\+ ${U}${B} = 1 ${U}${B}`, m => { const u1 = cuId(m[2]), u2 = cuId(m[3]), u3 = cuId(m[4]), r = cuRel(u1, u3);
      if (!r || u1 !== u2 || r.small !== u1 || cuNum(m[1]) >= r.F) return false; return add({ kind: 'one', a: cuNum(m[1]), u1, u2: u3, F: r.F }, m.index); });
    // the plain form: "3 m = cm", "15 miles ≈ km"
    each(`(?<![\\d.,/])${N} ${U}${B} (=|≈) ${U}${B}${NX}`, m => { const u1 = cuId(m[2]), u2 = cuId(m[4]); if (!u1 || !u2) return false; return add(cuTask(cuNum(m[1]), u1, u2, m[3] === '≈', given), m.index); });
    // the big unit missing: "km = 8,000 m", "cm = 1 m"
    each(`(?<![\\d,/] ?)(?<!\\d\\. ?)(?<=[\\s.:])${U}${B} = ${N} ${U}${B}`, m => { const u1 = cuId(m[1]), u2 = cuId(m[3]); if (!u1 || !u2) return false; return add(cuTask(cuNum(m[2]), u2, u1, false, given), m.index); });
    // in words: "Convert 3 quarts to pints.", "Find 4 cm in mm.", "Write 3,500 m in km and m."
    each(`\\b(?:[Cc]onvert|[Ff]ind|[Ww]rite) ${N} ${U}${B} (?:to|in|into) ${U}${B}(?: and ${U}${B})?`, m => { const u1 = cuId(m[2]), u2 = cuId(m[3]), u3 = m[4] ? cuId(m[4]) : null; if (!u1 || !u2) return false;
      if (u3) { const r = cuRel(u1, u2); if (!r || r.big !== u2 || u3 !== u1) return false; return add({ kind: 's2m', a: cuNum(m[1]), u1, u2, F: r.F }, m.index); }
      return add(cuTask(cuNum(m[1]), u1, u2, !cuRel(u1, u2), given), m.index); });
    each(`\\b[Tt]here are ${U}${B} in 1 ${U}${B}`, m => { const u1 = cuId(m[2]), u2 = cuId(m[1]); if (!u1 || !u2) return false; return add(cuTask(1, u1, u2, false, given), m.index); });
    each(`\\b(?:[Ff]ind )?[Hh]ow many ${U}${B} (?:are )?in 1 ${U}${B}`, m => { const u1 = cuId(m[2]), u2 = cuId(m[1]); if (!u1 || !u2) return false; return add(cuTask(1, u1, u2, false, given), m.index); });
    if (!tasks.length) return null;
    // the same number and unit said again ("Partition 316 cm.", "The road is 3 km long.") is not a new number
    tasks.forEach(k => { each(`(?<![\\d.,/])${N} ${U}${B}`, m => (cuNum(m[1]) === k.a && cuId(m[2]) === k.u1) || (k.kind === 'm2s' && cuNum(m[1]) === k.b && cuId(m[2]) === k.u2) ? undefined : false); });
    if (/\d/.test(w)) return null;   // any other number: a story, or a fact this type does not read
    tasks.sort((p, q) => p.idx - q.idx);
    if (tasks.length > 4 || tasks.some(k => !k.kind)) return null;
    for (const s0 of scaf) if (!tasks.some(k => (s0[0] === k.a && (s0[2] === k.F || (k.apx && s0[2] === k.r))) || (s0[1] === '÷' && s0[0] === k.F))) return null;   // a printed step that is not this conversion
    if (tasks.some(k => k.kind === 'one') && tasks.length > 1) return null;
    return cuSteps(tasks, t, ctx, G, lid);
  } });
  // one task from a number, its unit and the unit asked: big to small, small to big, a fact, or an approximate conversion
  function cuTask(a, u1, u2, apx, given) {
    if (!(a > 0) || u1 === u2) return null;
    const r = cuRel(u1, u2);
    if (r && !apx) { if (r.big === u1) return { kind: a === 1 ? 'fact' : 'b2s', a, u1, u2, F: r.F };
      const q = a / r.F; return { kind: 's2b', a, u1, u2, F: r.F, q }; }
    for (const [k, def] of Object.entries(CU_APX)) { const [p, s] = k.split('>'), g = given[`${p}>${s}`] || given[`${s}>${p}`] && given[`${s}>${p}`].slice().reverse() || def;
      if (u1 === p && u2 === s) return { kind: 'apx', a, u1, u2, s1: g[0], s2: g[1], fwd: true };
      if (u1 === s && u2 === p) return { kind: 'apx', a, u1: p, u2: s, s1: g[0], s2: g[1], fwd: false, b: a }; }
    return null;
  }
  // the metric ladder: the units as rungs (big at the top), the two units of the task ringed, a gold hop with × or ÷ the factor
  function cuLadder(u1, u2, big2s, P) {
    const fam = [['km', 'm', 'cm', 'mm'], ['kg', 'g'], ['L', 'mL']].find(f => f.includes(u1) && f.includes(u2)); if (!fam) return null;
    const gap = 70, y0 = 40, X = 170, Y = i => y0 + i * gap; let s = defs;
    s += `<line x1="${X - 60}" x2="${X - 60}" y1="${Y(0) - 26}" y2="${Y(fam.length - 1) + 26}" stroke="${INK}" stroke-width="3"/><line x1="${X + 60}" x2="${X + 60}" y1="${Y(0) - 26}" y2="${Y(fam.length - 1) + 26}" stroke="${INK}" stroke-width="3"/>`;
    fam.forEach((u, i) => { const on = u === u1 || u === u2; s += `<rect x="${X - 60}" y="${Y(i) - 20}" width="120" height="40" fill="${on ? '#FFF3D6' : '#fff'}" stroke="${on ? GOLD : INK}" stroke-width="${on ? 3 : 2}"/>` + txt(X, Y(i) + 1, u, { size: 20, fill: on ? '#6E4300' : INK }); });
    const a = fam.indexOf(big2s ? u1 : u2), b = fam.indexOf(big2s ? u2 : u1), ya = Y(a), yb = Y(b), mid = (ya + yb) / 2, dx = 60 + 30 * Math.abs(b - a);
    s += `<path d="M${X + 66} ${ya}Q${X + 60 + dx} ${mid} ${X + 66} ${yb}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>` + txt(X + 70 + dx * .6, mid, `${big2s ? '×' : '÷'} ${fmt(P)}`, { size: 19, fill: '#6E4300', anchor: 'start' });
    return svg(400, Y(fam.length - 1) + 40, s);
  }
  // the card's own two-row table (unit | 1 | 2 | 3 over unit | 12 | 24 | _): {uT, uB, top: [numbers], bot: [number | null]}
  function cuCardTable(el) {
    const sv = el && el.querySelector ? el.querySelector('.pvis svg, .ymini svg') : null; if (!sv) return null;
    const rects = [...sv.querySelectorAll('rect')], tx = [...sv.querySelectorAll('text')]; if (rects.length < 4 || rects.length > 16) return null;
    const ys = [...new Set(rects.map(r => r.getAttribute('y')))]; if (ys.length !== 2) return null;
    const row = y => rects.filter(r => r.getAttribute('y') === y).sort((p, q) => +p.getAttribute('x') - +q.getAttribute('x')).map(r => { const x = +r.getAttribute('x'), w = +r.getAttribute('width'), yy = +y, h = +r.getAttribute('height');
      const t0 = tx.find(t => +t.getAttribute('x') > x && +t.getAttribute('x') < x + w && +t.getAttribute('y') > yy && +t.getAttribute('y') < yy + h); return t0 ? t0.textContent.trim() : null; });
    const [r1, r2] = ys.sort((p, q) => +p - +q).map(row); if (r1.length !== r2.length || r1.length < 3) return null;
    const uT = r1[0] && cuId(r1[0]), uB = r2[0] && cuId(r2[0]); if (!uT || !uB) return null;
    const top = r1.slice(1).map(v => v == null ? NaN : cuNum(v)), bot = r2.slice(1).map(v => v == null ? null : cuNum(v));
    if (top.some(v => !(v > 0)) || bot.some(v => v != null && !(v > 0)) || !bot.some(v => v == null)) return null;
    return { uT, uB, top, bot };
  }
  // our own copy of the card's table: unit labels, given numbers, empty boxes; o.arcs: +1 over the top row, +F under the bottom row where the top goes up by 1
  function cuRow(tb, F, o) {
    o = o || {}; const n = tb.top.length, cw = Math.min(96, Math.floor(440 / n)), x0 = 140, yT = o.arcs ? 64 : 30, yB = yT + 70; let s = defs;
    [[tb.uT, yT, BLUE, '#E8F0FB'], [tb.uB, yB, RED, '#FDECEC']].forEach(([u, y, c, f]) => { s += `<rect x="8" y="${y - 24}" width="124" height="48" rx="6" fill="${f}" stroke="${c}" stroke-width="3"/>` + txt(70, y + 1, cuU(u, 2), { size: 18, fill: c }); });
    tb.top.forEach((v, i) => { const x = x0 + i * cw + cw / 2; s += box(x, yT, fmt(v), BLUE, 24);
      s += tb.bot[i] == null ? `<rect x="${x - cw / 2 + 6}" y="${yB - 24}" width="${cw - 12}" height="48" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>` : box(x, yB, fmt(tb.bot[i]), RED, 24);
      if (o.arcs && i && tb.top[i] - tb.top[i - 1] === 1) { const xa = x - cw + 10, xb = x - 10;
        s += `<path d="M${xa} ${yT - 30}Q${(xa + xb) / 2} ${yT - 56} ${xb} ${yT - 30}" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>` + txt((xa + xb) / 2, yT - 58, '+1', { size: 16, fill: '#6E4300' });
        s += `<path d="M${xa} ${yB + 30}Q${(xa + xb) / 2} ${yB + 56} ${xb} ${yB + 30}" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>` + txt((xa + xb) / 2, yB + 62, `+${fmt(F)}`, { size: 16, fill: '#6E4300' }); } });
    return svg(x0 + n * cw + 20, yB + (o.arcs ? 80 : 40), s);
  }
  // a card table to complete (feet 1 2 3 4 over inches 12 24 _ _): count on along the row
  function cuRowSteps(tb, F, ctx) {
    const big = tb.uT, small = tb.uB, o = CU_OBJ[big] || ['card', 'cards', 'card', 1], quick = ctx.mode === 'quick';
    const ph = tb.top.map((v, i) => tb.bot[i] != null ? null : i && tb.top[i] - tb.top[i - 1] === 1 ? 'add' : `Under ${fmt(v)}: ${fmt(F)} × ${fmt(v)}.`).filter(Boolean);
    const allAdd = ph.every(x => x === 'add'), fact = `1 ${cuU(big, 1)} = ${cuLab(F, small)}.`;
    const go = allAdd ? `Each step on top is 1 more ${cuU(big, 1)}. Add ${fmt(F)} ${cuU(small, 2)} each time. Fill each empty box.` : ph.map(x => x === 'add' ? `Next: add ${fmt(F)}.` : x).join(' ');
    const make = [{ text: `Take 1 ${o[0]}${o[3] ? ` of ${cuLab(1, big)}` : ''}. It is ${cuLab(F, small)}.`, pic: () => cuObjs(1, big, small, F) },
      { text: `Add 1 more ${o[0]} each time. Count on ${fmt(F)} for each one.` }];
    const see = [{ text: `Look at the table. ${fact}`, pic: () => cuRow(tb, F) }, { text: go, pic: () => cuRow(tb, F, { arcs: true }) }];
    return { type: 'convert-units', make: quick ? [] : make, see: quick ? [{ text: `${fact} ${go}`, pic: see[1].pic }] : see, full: true };
  }
  function cuSteps(tasks, t, ctx, G, lid) {
    const quick = ctx.mode === 'quick', k0 = tasks[0], gi = +G;
    const W = u => CU_WORD[u];
    const obj = u => CU_OBJ[u] || ['card', 'cards', 'card', 1];
    const take = (n, u) => { const o = obj(u); return `${n === 1 ? `1 ${o[0]}` : `${n} ${o[1]}`}${o[3] ? ` of ${cuLab(1, u)}` : ''}`; };
    const chartOK = k => CU_METRIC.has(k.u1) && CU_METRIC.has(k.u2) && [10, 100, 1000].includes(k.F) && gi >= 4;
    // a task as the problem writes it, with an empty box
    const say = k => k.kind === 'm2s' ? `${cuLab(k.a, k.u1)} ${cuLab(k.b, k.u2)} = ☐ ${cuU(k.u2, 2)}` : k.kind === 's2m' ? `${cuLab(k.a, k.u1)} = ☐ ${cuU(k.u2, 2)} ☐ ${cuU(k.u1, 2)}`
      : k.kind === 'frac' ? `${k.n}/${k.d} ${cuU(k.u1, 1)} = ☐ ${cuU(k.u2, 2)}` : k.kind === 'one' ? `${cuLab(k.a, k.u1)} + ☐ = ${cuLab(1, k.u2)}`
      : k.kind === 'apx' ? (k.fwd ? `${cuLab(k.a, k.u1)} ≈ ☐ ${cuU(k.u2, 2)}` : `${cuLab(k.b, k.u2)} ≈ ☐ ${cuU(k.u1, 2)}`) : `${cuLab(k.a, k.u1)} = ☐ ${cuU(k.u2, 2)}`;
    // ---- the place value chart (G4-G5 metric decimals and big numbers): the powers-of-10 picture
    const chart = k => {
      const big2s = k.kind === 'b2s' || k.kind === 'fact', P = k.F, sh = (big2s ? 1 : -1) * Math.round(Math.log10(P)), d = p10Dig(String(k.a)), rg = p10Range(d, sh); if (!rg) return null;
      const [lo, hi] = rg, mv = p10Move(d, sh), op = big2s ? '×' : '÷', dir = big2s ? 'left' : 'right', pl = Math.abs(sh) === 1 ? '1 place' : `${Math.abs(sh)} places`;
      const cnt = {}; Object.keys(d).forEach(q => { if (d[q]) cnt[q] = d[q]; });
      const newCols = []; Object.keys(cnt).map(Number).forEach(q => { if (!cnt[q + sh]) newCols.push(q + sh); });
      const big = big2s ? k.u1 : k.u2, small = big2s ? k.u2 : k.u1;
      const fact = `1 ${cuU(big, 1)} = ${cuLab(P, small)}. ${big2s ? `Big to small: multiply by ${fmt(P)}.` : `Small to big: divide by ${fmt(P)}.`}`;
      return { make: [{ text: fact },
        { text: `Make ${cuFmt(k.a)} with place value counters: ${p10Parts(d)}.`, pic: () => p10Chart(hi, lo, { cnt }) },
        { text: `${big2s ? 'Multiply' : 'Divide'} by ${fmt(P)}. Exchange each counter for one ${fmt(P)} times ${big2s ? 'bigger' : 'smaller'}.`, pic: () => p10Chart(hi, lo, { cnt, arrows: sh, newCols }) },
        { text: `Count the new counters. That is the number of ${W(k.u2)}.` }],
        qk: { text: `${fact} Each digit moves ${pl} to the ${dir}.`, pic: () => p10Chart(hi, lo, { digits: d, arrows: sh, boxes: true, label: `${op} ${fmt(P)}`, from: mv.from, bx: p10Bx(d, sh) }) },
        see: (/convert-metric|ladder/.test(lid + ' ' + t.toLowerCase()) && cuLadder(k.u1, k.u2, big2s, P) ? [{ text: `Find ${big} and ${small} on the ladder. ${big2s ? `${big} to ${small} is × ${fmt(P)}` : `${small} to ${big} is ÷ ${fmt(P)}`}.`, pic: () => cuLadder(k.u1, k.u2, big2s, P) }] : []).concat([{ text: fact },
          { text: `Draw a place value chart. Write ${cuFmt(k.a)}.`, pic: () => p10Chart(hi, lo, { digits: d }) },
          { text: `${big2s ? 'Multiply' : 'Divide'} by ${fmt(P)}. Each digit moves ${pl} to the ${dir}.`, pic: () => p10Chart(hi, lo, { digits: d, arrows: sh, boxes: true, label: `${op} ${fmt(P)}`, from: mv.from, bx: p10Bx(d, sh) }) }]
          .concat(mv.zero ? [{ text: 'Write 0 in each empty box.' }] : [])) };
    };
    // ---- one task's own steps
    const steps = k => {
      const up = k.kind === 's2b' || k.kind === 's2m' || k.kind === 'one', big = up ? k.u2 : k.u1, small = up ? k.u1 : k.u2, F = k.F, [o1, oN, shape] = obj(big);
      if (k.kind === 'b2s') {
        const whole = Number.isInteger(k.a);
        if (chartOK(k) && (!whole || k.a > 10 || /convert-metric|ladder/.test(lid + ' ' + t.toLowerCase()))) return chart(k);
        if (!whole || k.a > 12) return null;
        const n = k.a, run = [cuLab(F, small)].concat(n > 2 ? [cuLab(2 * F, small)] : []);
        const odd = F > 100 && ![1000, 10000].includes(F), cnt = odd ? (n === 2 ? `Add ${fmt(F)} and ${fmt(F)}` : `Add ${fmt(F)} for each ${o1}`) : `Count in ${fmt(F)}s`;   // 5,280: add, not count
        const make = [{ text: `Take ${take(n, big)}. Each one is ${cuLab(F, small)}.`, pic: () => cuObjs(n, big, small, F) },
          { text: odd ? `${cnt}.` : `Count in ${fmt(F)}s, 1 ${o1} at a time.`, pic: () => cuObjs(n, big, small, F, { totals: run.concat(Array(n - run.length).fill('')) }) }];
        const dnl = /double number line/i.test(t) && n <= 10, tbl = !dnl && /\btable\b/i.test(t);
        const tpic = arr => () => cuTable('1', cuFmt(F), fmt(n), null, cuU(big, 2), cuU(small, 2), `× ${fmt(n)}`, arr);
        const see = tbl ? [{ text: `${cuLab(1, big)} = ${cuLab(F, small)}. ${cuLab(n, big)} is ${cuLab(1, big)} × ${fmt(n)}.`, pic: tpic('left') }, { text: `Do the same to the other side: ${fmt(F)} × ${fmt(n)}.`, pic: tpic('both') }]
          : dnl ? [{ text: `Draw a double number line: ${W(big)} on top, ${W(small)} below.`, pic: () => cuDNL(n, Array.from({ length: n + 1 }, (_, i) => fmt(i)), [fmt(0), cuFmt(F)].concat(Array(n - 1).fill(null)), cuU(big, 2), cuU(small, 2)) },
            { text: `Count on in ${fmt(F)}s under each number. Stop under ${fmt(n)}.`, pic: () => cuDNL(n, Array.from({ length: n + 1 }, (_, i) => fmt(i)), Array.from({ length: n + 1 }, (_, i) => i === n ? '' : i <= Math.min(2, n - 1) ? cuFmt(i * F) : null), cuU(big, 2), cuU(small, 2)) }]
          : [{ text: `1 ${cuU(big, 1)} = ${cuLab(F, small)}. Draw a bar of ${n} parts. Write ${cuLab(F, small)} in each part.`, pic: () => cuBar(Array.from({ length: n }, () => ({ lab: cuLab(F, small) })), { top: `? ${cuU(small, 2)}` }) },
            { text: odd ? `${cnt}.` : `Count in ${fmt(F)}s along the bar.`, pic: () => cuBar(Array.from({ length: n }, () => ({ lab: cuLab(F, small) })), { top: `? ${cuU(small, 2)}`, under: run.map(x => x.replace(/\u00a0.*/, '')).concat(Array(n - run.length).fill('')) }) }];
        return { make, see, qk: { text: `1 ${cuU(big, 1)} = ${cuLab(F, small)}. ${odd ? cnt : `Count in ${fmt(F)}s ${n} times`}.`, pic: see[0].pic } };
      }
      if (k.kind === 'fact') {
        const parts = F === 1000 || F === 100 ? 10 : F === 36 ? 3 : F <= 16 ? F : 0, pv = parts ? F / parts : 0; if (!parts) return null;
        const how = { m: `Look at a meter stick. Count the centimeters in ${small === 'mm' ? '100s' : '10s'}.`, cm: 'Look at 1 cm on a ruler. Count the small spaces. Each space is 1 mm.', km: 'Walk 1 km: 10 laps of 100 m. Count the meters in 100s.',
          kg: 'Put 100 g weights on a scale, 1 at a time, until it shows 1 kg. Count in 100s.', L: 'Pour 100 mL cups into a 1 L jug until it is full. Count in 100s.',
          foot: 'Look at a foot ruler. Count the spaces. Each space is 1 inch.', yard: small === 'foot' ? 'Lay foot rulers along a yardstick. Count them.' : 'Look at a yardstick. Count the inch spaces, 1 foot at a time.',
          lb: 'Put 1 ounce weights on a scale until it shows 1 pound. Count them.', gallon: `Fill ${small}s and pour them into a gallon jug until it is full. Count them.`, quart: `Fill ${small}s and pour them into a quart jug until it is full. Count them.`, pint: 'Fill cups and pour them into a pint jug until it is full. Count them.' }[big];
        if (!how) return null;
        const bar = shade => cuBar(Array.from({ length: parts }, (_, i) => ({ lab: parts > 10 ? '' : cuLab(pv, small), shade: shade && i < shade })), { top: `${cuLab(1, big)} = ? ${cuU(small, 2)}`, note: parts > 10 ? `each part = ${cuLab(pv, small)}` : '' });
        const see = [{ text: pv === 1 ? `Draw a bar for 1 ${cuU(big, 1)}. Split it into parts of 1 ${cuU(small, 1)} each.` : `Draw a bar for 1 ${cuU(big, 1)}. Split it into ${parts} equal parts of ${cuLab(pv, small)}.`, pic: () => bar(0) },
          { text: `Count the ${W(small)} in the whole bar${pv > 1 ? `: count in ${fmt(pv)}s` : ''}.`, pic: () => bar(Math.min(2, parts - 1)) }];
        const fp = cuFactPic(big, small, F) ? () => cuFactPic(big, small, F) : big === 'm' ? () => cuObjs(1, big, small, F, { ask: true }) : undefined;
        return { make: [{ text: how, pic: fp }], see,
          qk: { text: pv === 1 ? `Think of 1 ${cuU(big, 1)} in parts of 1 ${cuU(small, 1)}. Count them.` : `Think of 1 ${cuU(big, 1)} in ${parts} equal parts of ${cuLab(pv, small)}. Count them in ${fmt(pv)}s.`, pic: () => bar(0) } };
      }
      if (k.kind === 's2b') {
        if (chartOK(k) && (!Number.isInteger(k.q) || k.q > 10 || /convert-metric|ladder/.test(lid + ' ' + t.toLowerCase()))) return chart(k);
        if (!Number.isInteger(k.q) || k.q > 10 || k.q < 1) return null;
        const q = k.q, N = k.a;
        const make = [{ text: `${cuLab(N, small)}: make groups of ${cuLab(F, small)}. Each group is 1 ${cuU(big, 1)}.`, pic: () => cuObjs(2, big, small, F, { dashFrom: 1, dots: true }) },
          { text: `How many groups? Count them.`, pic: () => cuObjs(q, big, small, F) }];
        const topL = Array.from({ length: q + 1 }, (_, i) => i === q ? '' : i <= 1 ? fmt(i) : null), botL = Array.from({ length: q + 1 }, (_, i) => cuFmt(i * F));
        const see = [{ text: `Draw a double number line: ${W(big)} on top, ${W(small)} below. 1 ${cuU(big, 1)} is over ${cuLab(F, small)}.`, pic: () => cuDNL(q, [fmt(0), fmt(1)].concat(Array(q - 1).fill(null)), [fmt(0), cuFmt(F)].concat(Array(q - 1).fill(null)), cuU(big, 2), cuU(small, 2)) },
          { text: `Count in ${fmt(F)}s below to ${cuFmt(N)}. Count the jumps on top. Write that number in the box.`, pic: () => cuDNL(q, topL, botL, cuU(big, 2), cuU(small, 2)) }];
        return { make, see, qk: { text: `How many groups of ${cuLab(F, small)} make ${cuLab(N, small)}?`, pic: () => cuBar(Array.from({ length: q }, (_, i) => ({ lab: i ? '' : cuLab(F, small), dash: i > 0 })), { top: cuLab(N, small) }) } };
      }
      if (k.kind === 'm2s') {
        if (!Number.isInteger(k.a) || k.a > 8 || k.b >= F) return null;
        const n = k.a, ex = { top: cuLab(k.b, small), low: '', frac: Math.max(.3, k.b / F) };
        const make = [{ text: `Take ${take(n, big)} and ${cuLab(k.b, small)} more.`, pic: () => cuObjs(n, big, small, F, { extra: ex }) },
          { text: `Count in ${fmt(F)}s for the ${n === 1 ? o1 : oN}. Then count on ${cuLab(k.b, small)}.` }];
        const parts = Array.from({ length: n }, () => ({ lab: cuLab(F, small) })).concat([{ lab: cuLab(k.b, small), fill: '#FDECEC', w: Math.max(.45, k.b / F) }]);
        const see = [{ text: `Draw a bar: ${n} part${n > 1 ? 's' : ''} of ${cuLab(F, small)} and 1 part of ${cuLab(k.b, small)}.`, pic: () => cuBar(parts, { top: `? ${cuU(small, 2)}` }) },
          { text: 'Add the parts.' }];
        return { make, see, qk: { text: `${cuLab(n, big)} is ${n === 1 ? '' : `${n} × `}${cuLab(F, small)}. Then add ${cuLab(k.b, small)}.`, pic: () => cuBar(parts, { top: `? ${cuU(small, 2)}` }) } };
      }
      if (k.kind === 's2m') {
        const N = k.a, q = Math.floor(N / F); if (!Number.isInteger(N) || q < 1 || q > 9 || N % F === 0) return null;
        const len = ['mm', 'cm', 'm', 'inch', 'foot', 'yard'].includes(small), ons = obj(big)[3] ? `${cuLab(1, big)} ${oN}` : oN, mass = ['g', 'oz', 'lb'].includes(small);
        const make = [{ text: small === 'm' && big === 'km' ? `Make a path ${cuLab(N, small)} long with ${ons}, 1 at a time.` : len ? `Draw a line ${cuLab(N, small)} long. Lay ${ons} along it, 1 at a time.`
            : mass ? `Take ${cuLab(N, small)} of sand. Fill ${ons}, 1 at a time.` : `Take ${cuLab(N, small)} of water. Fill ${ons}, 1 at a time.`, pic: () => cuObjs(2, big, small, F, { dashFrom: 1 }) },
          { text: len ? `How many ${ons} fit? How many ${W(small)} are left over?` : `How many full ${ons}? How many ${W(small)} are left over?` }];
        const see = [{ text: `Split ${cuLab(N, small)} into ${cuLab(F, small)} parts and the rest.`, pic: () => cuBar([{ lab: `${fmt(F)}s`, w: q }, { lab: 'the rest', fill: '#FDECEC', w: Math.max(.6, (N - q * F) / F) }], { top: cuLab(N, small), under: ['', ''] }) },
          { text: `Each ${cuLab(F, small)} is 1 ${cuU(big, 1)}. The rest stays in ${W(small)}.` }];
        return { make, see, qk: { text: `Split ${cuLab(N, small)} into ${cuLab(F, small)} parts and the rest. Each ${cuLab(F, small)} is 1 ${cuU(big, 1)}.`, pic: see[0].pic } };
      }
      if (k.kind === 'frac') {
        const d = k.d, n = k.n;
        const bar = sh => cuBar(Array.from({ length: d }, (_, i) => ({ lab: sh && i < n ? (i === 0 ? '?' : '') : '', shade: sh && i < n, q: true })), { top: `${cuLab(1, big)} = ${cuLab(F, small)}` });
        const make = [{ text: `1 ${cuU(big, 1)} is ${cuLab(F, small)}. Share it into ${d} equal parts.`, pic: () => bar(false) },
          { text: n === 1 ? 'How much is in 1 part?' : `How much is in 1 part? Then take ${n} parts.` }];
        const see = [{ text: `Draw a bar for ${cuLab(F, small)}. Split it into ${d} equal parts.`, pic: () => bar(false) },
          { text: `Find ${cuFmt(F)} ÷ ${d}. That is 1 part.${n > 1 ? ` Then find ${n} parts.` : ''}`, pic: () => bar(true) }];
        return { make, see, qk: { text: `1 ${cuU(big, 1)} = ${cuLab(F, small)}. Find ${cuFmt(F)} ÷ ${d}.${n > 1 ? ` Then ${n} parts.` : ''}`, pic: () => bar(true) } };
      }
      if (k.kind === 'one') {
        const A = k.a, rest = F - A, step = F >= 1000 ? 100 : F >= 100 ? 10 : 1;
        const cup = [100, 50, 25, 10, 5, 1].find(c => rest % c === 0);
        const mk = big === 'L' ? [{ text: `Pour ${cuLab(A, small)} into a 1 L jug.`, pic: () => cuJug(A, F, small, big) }, { text: `Add ${cup} mL cups until it reaches 1 L. Count the milliliters you add.` }]
          : big === 'kg' ? [{ text: `Put ${cuLab(A, small)} on a scale.` }, { text: `Add more until it shows 1,000 g. Count the grams you add.` }]
          : [{ text: `Lay ${cuLab(A, small)} along a ${o1}.` }, { text: `Count on to the end of it.` }];
        const see = [{ text: `Draw a bar for 1 ${cuU(big, 1)} = ${cuLab(F, small)}. Shade ${cuLab(A, small)}.`, pic: () => cuBar([{ lab: cuLab(A, small), shade: true, w: A }, { lab: '?', q: true, dash: true, w: Math.max(rest, F * .18) }], { top: cuLab(F, small) }) },
          { text: A % step ? `Count on from ${cuFmt(A)} to the next ${fmt(step)}, then in ${fmt(step)}s to ${cuFmt(F)}.` : `Count on in ${fmt(step)}s from ${cuFmt(A)} to ${cuFmt(F)}.` }];
        return { make: mk, see, qk: { text: `1 ${cuU(big, 1)} = ${cuLab(F, small)}. Count on from ${cuFmt(A)} to ${cuFmt(F)}.`, pic: see[0].pic } };
      }
      if (k.kind === 'apx') {
        const s1 = k.s1, s2 = k.s2, giv = k.fwd ? k.a : k.b, sg = k.fwd ? s1 : s2, j = giv / sg; if (!(j > 0) || j === 1 || Math.abs(j - Math.round(j * 2) / 2) > 1e-9) return null;
        const uT = cuU(k.u1, 2), uB = cuU(k.u2, 2), fact = `${cuLab(s1, k.u1)} ≈ ${cuLab(s2, k.u2)}.`;
        const strip = () => cuDNL(1, [fmt(0), cuFmt(s1)], [fmt(0), cuFmt(s2)], uT, uB);
        const make = j > 10 ? [{ text: `Make 1 strip: ${cuLab(s1, k.u1)} over ${cuLab(s2, k.u2)}.`, pic: strip },
            { text: `How many strips make ${cuLab(giv, k.fwd ? k.u1 : k.u2)}? Count in ${cuFmt(sg)}s, or divide. Each strip is ${cuLab(k.fwd ? s2 : s1, k.fwd ? k.u2 : k.u1)}.` }]
          : [{ text: `Make a paper strip: ${W(k.u1)} on top, ${W(k.u2)} below. Mark ${cuLab(s1, k.u1)} over ${cuLab(s2, k.u2)}.`, pic: strip },
          { text: j === .5 ? `Fold the strip in half. Read both sides at the fold.` : `Step along the strip until you reach ${cuLab(giv, k.fwd ? k.u1 : k.u2)}. Read the other side.` }];
        if (j > 10 || !Number.isInteger(j) || !Number.isInteger(s1) || !Number.isInteger(s2) || (/\btable\b/i.test(t) && j > 1)) {
          if (!Number.isInteger(j) && j !== .5) return null;
          const half = j === .5, kl = half ? '÷ 2' : `× ${cuFmt(j)}`, other = k.fwd ? s2 : s1;
          // the first unit (miles, inches, kilograms) on the left, as on the strip and the cards
          const pic = arr => () => k.fwd ? cuTable(cuFmt(s1), cuFmt(s2), cuFmt(giv), null, uT, uB, kl, arr) : cuTable(cuFmt(s1), cuFmt(s2), null, cuFmt(giv), uT, uB, kl, arr);
          const see = [{ text: half ? `${fact} ${cuFmt(giv)} is half of ${cuFmt(sg)}.` : sg === 1 ? `${fact} ${cuLab(giv, k.fwd ? k.u1 : k.u2)} is ${cuFmt(j)} times ${cuLab(1, k.fwd ? k.u1 : k.u2)}.` : `${fact} ${cuFmt(giv)} is ${cuFmt(sg)} × ${cuFmt(j)}.`, pic: pic(k.fwd ? 'left' : 'right') },
            { text: half ? `Do the same to the other side: find half of ${cuFmt(other)}.` : `Do the same to the other side: ${cuFmt(other)} × ${cuFmt(j)}.`, pic: pic('both') }];
          return { make, see, qk: { text: `${see[0].text} ${see[1].text}`, pic: pic('both') } };
        }
        const n = j, top = Array.from({ length: n + 1 }, (_, i) => k.fwd ? cuFmt(i * s1) : i === n ? '' : i <= 1 ? cuFmt(i * s1) : null), bot = Array.from({ length: n + 1 }, (_, i) => k.fwd ? (i === n ? '' : i <= 1 ? cuFmt(i * s2) : null) : cuFmt(i * s2));
        const see = [{ text: `Draw a double number line: ${W(k.u1)} on top, ${W(k.u2)} below. ${fact}`, pic: () => cuDNL(n, [fmt(0), cuFmt(s1)].concat(Array(n - 1).fill(null)), [fmt(0), cuFmt(s2)].concat(Array(n - 1).fill(null)), uT, uB) },
          { text: k.fwd ? `Step on ${cuFmt(s1)} at a time on top to ${cuFmt(giv)}. Step on ${cuFmt(s2)} below each time.` : `Step on ${cuFmt(s2)} at a time below to ${cuFmt(giv)}. Step on ${cuFmt(s1)} on top each time.`, pic: () => cuDNL(n, top, bot, uT, uB) }];
        return { make, see, qk: { text: `${fact} Step on to ${cuLab(giv, k.fwd ? k.u1 : k.u2)} on a double number line.`, pic: () => cuDNL(n, top, bot, uT, uB) } };
      }
      return null;
    };
    const s0 = steps(k0); if (!s0) return null;
    let make = s0.make.slice(), see = s0.see.slice();
    // later facts: one step each
    for (const k of tasks.slice(1)) {
      if (!steps(k)) return null;
      const same = k.kind === k0.kind && k.u1 === k0.u1 && k.u2 === k0.u2;
      const hint = k.kind === 'fact' ? `How many ${W(k.u2)} make 1 ${cuU(k.u1, 1)}?` : k.kind === 'b2s' && /\btable\b/i.test(t) && !/double number line/i.test(t) && Number.isInteger(k.a) && k.a <= 12 && !(chartOK(k) && /convert-metric|ladder/.test(lid + ' ' + t.toLowerCase())) ? `Find ${fmt(k.F)} × ${cuFmt(k.a)}.` : k.kind === 'b2s' ? (chartOK(k) && (!Number.isInteger(k.a) || k.a > 10) ? `Multiply by ${fmt(k.F)}.` : `Count in ${fmt(k.F)}s ${cuFmt(k.a)} times.`)
        : k.kind === 's2b' ? (chartOK(k) && (!Number.isInteger(k.q) || k.q > 10) ? `Divide by ${fmt(k.F)}.` : `How many groups of ${cuLab(k.F, k.u1)}?`)
        : k.kind === 'm2s' ? `Count in ${fmt(k.F)}s, then add ${cuLab(k.b, k.u2)}.` : k.kind === 's2m' ? `Split it into ${cuLab(k.F, k.u1)} parts and the rest.`
        : k.kind === 'frac' ? `Find ${cuFmt(k.F)} ÷ ${k.d}.` : k.kind === 'apx' ? 'Use the double number line again.' : '';
      see.push({ text: same && tasks.length === 2 ? `Do the same for ${say(k).split(' = ')[0].split(' ≈ ')[0]}.` : `Now ${say(k)}. ${hint}` });
    }
    if (/Complete the double number line/i.test(t) && see.length) see[0] = Object.assign({}, see[0], { text: see[0].text.replace(/^Draw a double number line/, 'Look at the double number line') });
    // conversions always get Make it, open (K-3 always; G4-G5 conversions, DECIDED)
    return { type: 'convert-units', make: quick ? [] : make, see: quick ? [tasks.length > 1 ? Object.assign({}, s0.qk, { text: `${s0.qk.text} Do the same for the others.` }) : s0.qk] : see, full: true };
  }


  /* ---------------------------------------------------------------- compare-measures: compare and order lengths, heights, masses, capacities and volumes (K-G5)
     Follows the cards: two things lined up from the same start line (lengths), stood on the same floor (heights), put on a
     balance (mass: down is heavier, up is lighter), filled with cups or poured into the same size cups (capacity and
     volume); amounts with units are made with cube trains, meter sticks, 1 kg bags, 100 g weights, 1 L bottles or a jug,
     changed to the same unit first when the units differ (1 m = 100 cm, reusing convert-units' facts), drawn as bars from
     one start line, then compared: one verdict for each thing, then "So ...". The words (heavier, longer, holds more ...)
     and the symbols <, > and = are the card's own. No step or picture says which one it is: the card's picture is read by
     the student (the scale's tilt, the water line, where each one ends). Claims, true or false, draw, describe words,
     full / empty words, reading a scale for its own sake, differences and stories stay out. */
  const CM_BASE = { mm: ['length', 1], cm: ['length', 10], m: ['length', 1000], km: ['length', 1e6], g: ['mass', 1], kg: ['mass', 1000], mL: ['cap', 1], L: ['cap', 1000], cup: ['cap', 0], cube: ['cube', 1] };
  const CM_QRX = /(\d{1,3}(?:,\d{3})+|\d+)\s?(mm|cm|km|m|kg|g|mL|ml|L|cups?|cubes?)(?![\w²³])/g;
  const cmU = u => u === 'ml' ? 'mL' : /^cups?$/.test(u) ? 'cup' : /^cubes?$/.test(u) ? 'cube' : u;
  // the amounts in a piece of text: [{lab, v (in mm, g or mL), u, big, small}]; mixed: "12 kg 750 g" is one amount
  function cmQty(s, mixed) {
    const tk = [...String(s).matchAll(CM_QRX)].map(m => ({ n: +m[1].replace(/,/g, ''), u: cmU(m[2]), i: m.index, e: m.index + m[0].length, raw: m[0] }));
    const out = [];
    for (let k = 0; k < tk.length; k++) { const a = tk[k], b = tk[k + 1];
      const rel = b && mixed && /^\s+$/.test(s.slice(a.e, b.i)) && CU_F[`${a.u}>${b.u}`] && b.n < CU_F[`${a.u}>${b.u}`];
      if (rel) { out.push({ lab: `${a.raw} ${b.raw}`, v: a.n * CM_BASE[a.u][1] + b.n * CM_BASE[b.u][1], u: b.u, big: a, small: b, mixed: true }); k++; }
      else out.push({ lab: a.raw, v: CM_BASE[a.u] ? a.n * (CM_BASE[a.u][1] || 1) : a.n, u: a.u, n: a.n }); }
    return out;
  }
  const cmNb = s => String(s).replace(/(\d) (?=[a-zA-Z])/g, '$1\u00a0');
  // a balance scale: o.tilt -1 left down, 0 level; o.l / o.r labels on the pans; o.rule: "down: heavier" / "up: lighter" under the pans
  function cmBalance(o) {
    o = o || {}; const W = 520, cx = W / 2, py = 120, dy = (o.tilt || 0) * 26, xl = cx - 160, xr = cx + 160, yl = py - dy, yr = py + dy;
    let s = `<polygon points="${cx - 34},230 ${cx + 34},230 ${cx + 9},${py} ${cx - 9},${py}" fill="#9AA3AD" stroke="${INK}" stroke-width="2"/>`;
    s += `<line x1="${xl}" y1="${yl}" x2="${xr}" y2="${yr}" stroke="${INK}" stroke-width="7" stroke-linecap="round"/><circle cx="${cx}" cy="${py}" r="9" fill="${INK}"/>`;
    [[xl, yl, o.l, o.rule ? (o.tilt < 0 ? 'down: heavier' : 'up: lighter') : null], [xr, yr, o.r, o.rule ? (o.tilt < 0 ? 'up: lighter' : 'down: heavier') : null]].forEach(([x, y, lab, rl]) => {
      s += `<line x1="${x}" y1="${y}" x2="${x}" y2="${y + 14}" stroke="${INK}" stroke-width="3"/><path d="M${x - 70},${y + 14} L${x + 70},${y + 14} Q${x},${y + 40} ${x - 70},${y + 14} Z" fill="#C9CCD1" stroke="${INK}" stroke-width="2"/>`;
      if (lab) s += txt(x, y - 22, cmNb(lab), { size: Math.min(22, Math.floor(260 / Math.max(6, String(lab).length))), fill: BLUE });
      if (rl) s += txt(x, y + 66, rl, { size: 20, fill: /heavier/.test(rl) ? RED : BLUE }); });
    return svg(W, 250, s);
  }
  // things lined up from one start line (red, dashed); rows [{lab, f}] (f: share of the width, or null = the end not shown: "?")
  function cmStrips(rows, o) {
    o = o || {}; const W = 600, x0 = 150, BW = W - x0 - 40, rh = 62, H = 40 + rows.length * rh + (o.foot ? 56 : 6); let s = '';   // room under the "start line" label (design check, 18 Dec)
    s += `<line x1="${x0}" x2="${x0}" y1="18" y2="${30 + rows.length * rh}" stroke="${RED}" stroke-width="3" stroke-dasharray="7 5"/>` + txt(x0, H - 34, o.foot || '', { size: 16, w: 600, fill: RED });
    const cols = [BLUE, '#2E7D32', '#EF6C00', '#6A1B9A'];
    rows.forEach((r, i) => { const y = 30 + i * rh, col = cols[i % 4];
      s += txt(x0 - 14, y + 20, cmNb(r.lab), { size: Math.min(20, Math.floor(230 / Math.max(5, String(r.lab).length))), anchor: 'end', fill: col });
      if (r.f == null) { s += `<rect x="${x0}" y="${y}" width="${BW * .55}" height="40" rx="5" fill="${col}" fill-opacity=".85" stroke="${INK}" stroke-width="2"/>`;
        s += `<rect x="${x0 + BW * .55}" y="${y}" width="${BW * .38}" height="40" rx="5" fill="#fff" stroke="${MUTE}" stroke-width="2" stroke-dasharray="6 5"/>` + txt(x0 + BW * .74, y + 21, '?', { size: 24, fill: '#6E4300' }); }
      else s += `<rect x="${x0}" y="${y}" width="${Math.max(6, BW * r.f)}" height="40" rx="5" fill="${col}" fill-opacity=".85" stroke="${INK}" stroke-width="2"/>`; });
    return svg(W, H, s);
  }
  // a place value chart with 2 numbers, one row under the other (same unit, big numbers)
  function cmPV(ns, labs) {
    const ds = ns.map(n => p10Dig(String(n))), hi = Math.max(...ds.map(d => Math.max(...Object.keys(d).map(Number)))), CW = 96, X0 = 150, head = 40, rh = 74, W = X0 + (hi + 1) * CW + 30, H = 14 + head + rh * 2 + 14; let s = '';
    for (let k = hi; k >= 0; k--) { const x = X0 + (hi - k) * CW;
      s += `<rect x="${x}" y="14" width="${CW}" height="${head - 10}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, 30, P10_HD[k], { size: 18, fill: P10_COL[k] });
      ds.forEach((d, i) => { const y = 14 + head - 10 + i * rh; s += `<rect x="${x}" y="${y}" width="${CW}" height="${rh}" fill="#fff" stroke="${INK}" stroke-width="2"/>`; if (d[k] != null) s += txt(x + CW / 2, y + rh / 2 + 2, d[k], { size: 40, w: 800, fill: i ? BLUE : RED }); }); }
    ds.forEach((d, i) => { s += txt(X0 - 14, 14 + head - 10 + i * rh + rh / 2, cmNb(labs[i] || ''), { size: 18, anchor: 'end', fill: i ? BLUE : RED }); });
    return svg(W, H, s);
  }
  // a 2-column chart (big unit | small unit) for 2 mixed amounts, one under the other
  function cmUnitChart(qs, labs) {
    const W = 460, rh = 56, H = 70 + qs.length * rh; let s = '';
    s += `<rect x="150" y="14" width="280" height="${H - 24}" rx="6" fill="#fff" stroke="${INK}" stroke-width="2"/><line x1="290" x2="290" y1="14" y2="${H - 10}" stroke="${INK}" stroke-width="2"/><line x1="150" x2="430" y1="56" y2="56" stroke="${INK}" stroke-width="2"/>`;
    s += txt(220, 36, qs[0].big.u, { size: 20 }) + txt(360, 36, qs[0].small.u, { size: 20 });
    qs.forEach((q, i) => { const y = 56 + rh / 2 + i * rh, col = i ? BLUE : RED;
      s += txt(136, y, String(labs[i]).includes(':') ? String(labs[i]).split(':')[0] : '', { size: 18, anchor: 'end', fill: col }) + txt(220, y, fmt(q.big.n), { size: 24, fill: col }) + txt(360, y, fmt(q.small.n), { size: 24, fill: col }); });
    return svg(W, H, s);
  }
  // things stood on one floor line: cols [{lab, f}] (f null: the top not shown)
  function cmTall(cols, o) {
    o = o || {}; const W = Math.max(360, 80 + cols.length * 130), Hb = 200, fy = 230; let s = `<line x1="20" x2="${W - 20}" y1="${fy}" y2="${fy}" stroke="${RED}" stroke-width="3" stroke-dasharray="7 5"/>` + txt(W - 24, fy + 50, 'the same floor', { size: 15, w: 600, fill: RED, anchor: 'end' });
    const cl = [BLUE, '#2E7D32', '#EF6C00', '#6A1B9A'];
    cols.forEach((c, i) => { const x = 60 + i * 130, col = cl[i % 4];
      if (c.f == null) { s += `<rect x="${x}" y="${fy - Hb * .5}" width="60" height="${Hb * .5}" fill="${col}" fill-opacity=".85" stroke="${INK}" stroke-width="2"/>`;
        s += `<rect x="${x}" y="${fy - Hb * .9}" width="60" height="${Hb * .4}" fill="#fff" stroke="${MUTE}" stroke-width="2" stroke-dasharray="6 5"/>` + txt(x + 30, fy - Hb * .7, '?', { size: 24, fill: '#6E4300' }); }
      else s += `<rect x="${x}" y="${fy - Hb * c.f}" width="60" height="${Hb * c.f}" fill="${col}" fill-opacity=".85" stroke="${INK}" stroke-width="2"/>`;
      s += txt(x + 30, fy + 22, cmNb(c.lab), { size: 18, fill: col }); });
    return svg(W, fy + 82, s);
  }
  // cups the same size, side by side: the water line in each still to read ("?")
  function cmCups(labs) {
    const W = Math.max(360, 60 + labs.length * 150); let s = '';
    labs.forEach((l, i) => { const x = 50 + i * 150, y = 40, w = 100, h = 150;
      s += `<path d="M${x} ${y}L${x + 10} ${y + h}H${x + w - 10}L${x + w} ${y}" fill="none" stroke="${INK}" stroke-width="3"/>`;
      s += `<line x1="${x + 4}" x2="${x + w - 4}" y1="${y + h * .45}" y2="${y + h * .45}" stroke="${BLUE}" stroke-width="2.4" stroke-dasharray="6 5"/>` + txt(x + w / 2, y + h * .45 - 16, '?', { size: 22, fill: '#6E4300' });
      s += txt(x + w / 2, y + h + 26, cmNb(l), { size: 18, fill: BLUE }); });
    return svg(W, 246, s);
  }
  // the card's own picture (its biggest drawing) for a See it step that reads it, e.g. scales A and B with their readings
  function cmCardPic(el) {
    if (!el || !el.querySelectorAll) return null;
    const area = v => { const b = /viewBox="[\d.\s-]*?([\d.]+)\s+([\d.]+)"/.exec(v.outerHTML.slice(0, 300)); return b ? +b[1] * +b[2] : 0; };
    const v = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest('svg')) && !x.closest('.answer, button, .pm, .ps-btn, .fbb')).sort((a, b) => area(b) - area(a))[0];
    if (!v) return null;
    const c = v.cloneNode(true); c.querySelectorAll('.answer, .jbox').forEach(x => x.remove()); c.setAttribute('class', ((c.getAttribute('class') || '') + ' cpa-svg').trim());
    const h = c.outerHTML; return () => h;
  }
  // what the card's picture shows for a mass: 'scales' (readouts or dials), 'weights' (labelled weights), else null
  function cmPicKind(el) {
    if (!el || !el.querySelectorAll) return null; const h = [...el.querySelectorAll('svg')].filter(x => !x.closest('.answer')).map(x => x.outerHTML).join('');
    if (/fill="#1f2d3a"/i.test(h)) return 'scales';
    if (/<circle[^>]*\br="(?:[89]\d|1\d\d)(?:\.\d+)?"/.test(h) && />\s*(?:g|kg|mL|L)\s*</.test(h)) return 'scales';
    if (/<polygon[^>]*fill="#4a4f57"/i.test(h)) return 'weights';
    return null;
  }
  // countable blocks in the card's picture (cubes in a train or tower): the most rects of one size and colour (small, not white)
  function cmBlocks(el) {
    if (!el || !el.querySelectorAll) return 0; const n = {};
    el.querySelectorAll('svg rect').forEach(r => { if (r.closest('.answer')) return; const w = +r.getAttribute('width'), h = +r.getAttribute('height'), f = String(r.getAttribute('fill') || '').toLowerCase();
      if (!(w > 6 && h > 6 && w <= 90 && h <= 90) || /^(#fff|#ffffff|white|none)$/.test(f)) return; const k = `${Math.round(w)}x${Math.round(h)}`; n[k] = (n[k] || 0) + 1; });
    return Math.max(0, ...Object.values(n));
  }
  // the balance beams on the card: [{tilt: -1 left down, 0 level, 1 right down}]
  function cmBeams(el) {
    if (!el || !el.querySelectorAll) return [];
    return [...el.querySelectorAll('svg line[stroke-width="7"]')].map(l => { const d = (+l.getAttribute('y1')) - (+l.getAttribute('y2')); return { tilt: Math.abs(d) < 1 ? 0 : d > 0 ? -1 : 1 }; });
  }
  // a key for reading any balance: down is heavier, up is lighter, level is the same (no objects tied to a side)
  function cmKey() {
    const W = 620; let s = '';
    const mini = (cx, tilt, hi, cap, col) => { const py = 70, dy = tilt * 18, xl = cx - 64, xr = cx + 64, yl = py - dy, yr = py + dy; let o = '';
      o += `<polygon points="${cx - 16},150 ${cx + 16},150 ${cx + 5},${py} ${cx - 5},${py}" fill="#9AA3AD" stroke="${INK}" stroke-width="2"/><line x1="${xl}" y1="${yl}" x2="${xr}" y2="${yr}" stroke="${INK}" stroke-width="5" stroke-linecap="round"/><circle cx="${cx}" cy="${py}" r="6" fill="${INK}"/>`;
      [[xl, yl, hi === 'l'], [xr, yr, hi === 'r']].forEach(([x, y, on]) => { o += `<line x1="${x}" y1="${y}" x2="${x}" y2="${y + 8}" stroke="${INK}" stroke-width="2.4"/><path d="M${x - 34},${y + 8} L${x + 34},${y + 8} Q${x},${y + 26} ${x - 34},${y + 8} Z" fill="${on ? col : '#C9CCD1'}" stroke="${INK}" stroke-width="2"/>`;
        const down = tilt < 0 ? hi === 'l' : hi === 'r';
        if (on) o += down ? `<line x1="${x}" y1="${y + 30}" x2="${x}" y2="${y + 50}" stroke="${col}" stroke-width="4" marker-end="url(#cmArr)"/>` : `<line x1="${x}" y1="${y - 12}" x2="${x}" y2="${y - 32}" stroke="${col}" stroke-width="4" marker-end="url(#cmArr)"/>`; });
      return o + txt(cx, 182, cap, { size: 19, fill: col }); };
    s += `<defs><marker id="cmArr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="${INK}"/></marker></defs>`;
    s += mini(105, -1, 'l', 'down: heavier', RED) + mini(310, -1, 'r', 'up: lighter', BLUE) + mini(515, 0, '', 'level: the same', '#2E7D32');
    return svg(W, 218, s);
  }
  const CM_WORDS = /^(heav(y|ier|iest)|light(er|est)?|long(er|est)?|short(er|est)?|tall(er|est)?|more|less|most|least|the same( mass)?|yes|no|true|false|[<>=]|bigger|smaller|greater|full|empty)$/i;
  T.push({ id: 'compare-measures', match(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s+/g, ' ').trim();
    t = t.replace(/\s*\bExplain(?: why)?\.\s*/, ' ').replace(/\s*\bI know because\s*\.?\s*$/, '').trim();   // the circle is the task; the reason is the So line
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), gn = G === 'K' ? 0 : +G.replace(/^G/, '');
    if (!(gn >= 0 && gn <= 5)) return null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    if (/customary/.test(lid) || /gallons?|pints?|quarts?/i.test(t)) return null;
    if (/\b[A-D]: (?:mL|L|g|kg|cm|m)\b/.test(t)) return null;   // "A: ☐ mL. B: ☐ L ☐ mL": reading the jugs first (read-scales)   // customary unit size: convert-units
    if (/true|false|\bsays?\b|\bthinks?\b|explain|\bdraw\b|words? for|\bcould\b|how much|how many|difference|\bfind\b|read the|\bmeasure (?!both)|minutes?|hours?|seconds?|\bhands?\b|clock|\btime\b|riyals?|\bdh\b|\bQR\b|money|coins?|fraction|\d\/\d|can we|half|nearly|empty|\bfull\b|level|do not start|not the same|altogether|total|[+−×÷]|price|cost|number line|unit|inch|feet|foot|yards?|perimeter|area|angle|degree|°|\bcheck\b|bigger or smaller|\bstory\b|\bwhy\b|which word|how (?:long|tall|heavy)\b|\bwho is the|between 2 marks|than .+ and (?:shorter|taller|longer|heavier|lighter) than|picture that shows|\bname with\b|\d\.\d|cuts? off|\bnow\b|\brest\b|\bleft\b|in (?:mm|cm|m|km|g|kg|mL|L)\?|blocks?\b|cm³|times\b|scale factor|table|activity|takes|distance|\w+ is \d+ more than|\bbar in\b|(?:cm|m|g|kg|mL|L) or (?:cm|m|g|kg|mL|L)\b|\b(?:centi|milli|kilo)?(?:meters?|grams?|liters?)\b|less than ?greater than|greater than ?less than/i.test(t)) return null;
    if (/^count the (?:cubes|cups)\.?$|balances cubes\.?$/i.test(t)) return null;
    const quick = ctx.mode === 'quick', el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null;
    const choices = el ? [...el.querySelectorAll('.sch, .spick')].map(x => x.textContent.replace(/\s+/g, ' ').trim()).filter(Boolean) : [];
    if (/inch|\d\/\d|[¼½¾⅓⅔⅛]|\d\.\d/i.test(choices.join(' '))) return null;
    const svgt = el ? [...el.querySelectorAll('svg text')].map(x => x.textContent.trim()).filter(Boolean) : [];
    const nsvg = el ? el.querySelectorAll('svg').length : 0;
    const card = ctx.card || {}, cardTxt = [card.tp || ''].concat(card.make || [], card.see || []).join(' ');
    const sym = /<, > or =|greater than or less than/.test(t);
    const ordM = /^Order(?: the)?(?: (?!from\b|by\b)(\w+))?(?: by (\w+))?(?: from (?:the )?(\w+) to (?:the )?(\w+)(?: water)?)?\.?(?: Write the letters\.)?(?: (?:Start with(?: the)? (\w+)))?/i.exec(t);
    const ordSt = ordM ? ((ordM[5] || ordM[3] || (/Least first/i.test(t) ? 'least' : '')) || '').toLowerCase() : '';
    // ---- the question: which attribute and which way
    const ASK = [[/heaviest/i, 'mass', 1, 'heaviest'], [/heavier|\bheavy\b/i, 'mass', 1, 'heavier'], [/lightest/i, 'mass', -1, 'lightest'], [/lighter|\blight\b/i, 'mass', -1, 'lighter'],
      [/tallest/i, 'height', 1, 'tallest'], [/taller|\btall\b/i, 'height', 1, 'taller'], [/longest/i, 'length', 1, 'longest'], [/longer|\blong\b/i, 'length', 1, 'longer'],
      [/shortest/i, 'len?', -1, 'shortest'], [/shorter|\bshort\b/i, 'len?', -1, 'shorter'],
      [/greatest capacity|hold the most/i, 'cap', 1, 'greatest capacity'], [/greater capacity|holds? more|can hold more/i, 'cap', 1, 'greater capacity'], [/smallest capacity/i, 'cap', -1, 'smallest capacity'], [/smaller capacity|holds? less/i, 'cap', -1, 'smaller capacity'],
      [/most (?:water|juice)/i, 'vol', 1, 'most water'], [/more (?:water|juice)|glass has more/i, 'vol', 1, 'more water'], [/least (?:water|juice)/i, 'vol', -1, 'least water'], [/less (?:water|juice)/i, 'vol', -1, 'less water'],
      [/greatest volume/i, 'vol', 1, 'greatest volume'], [/greater volume/i, 'vol', 1, 'greater volume']];
    const pairQ = /(heavier|longer|taller|more)\W*(?:or\W*)?(lighter|shorter|less)/i.test(t);
    const ask = pairQ ? null : ASK.find(a => a[0].test(t));
    const heightish = !/length|\blong|lines?\b|bars?\b|ribbons?|pencils?|trains?/i.test(t) && (/\btall|height|towers?\b|\btrees?\b|flowers?|plants?|buildings?|bookcase|chair|door/i.test(t) || /height/.test(lid) && !/length/.test(lid));
    let attr = ask ? (ask[1] === 'len?' ? (heightish ? 'height' : 'length') : ask[1]) : null;
    const wordCh = choices.filter(c => CM_WORDS.test(c) || /^(the same mass|taller|shorter)$/i.test(c));
    if (!attr && wordCh.length >= 2) { const w = wordCh.join(' '); attr = /heav|light|same mass/i.test(w) ? 'mass' : /tall/i.test(w) ? 'height' : /long|short/i.test(w) ? 'length' : /more|less/i.test(w) && /volume|water|juice|glass|jug|bottle/i.test(t) ? 'vol' : null; }
    if (!attr && pairQ) { const pw = /(heavier|longer|taller)\W*(?:or\W*)?(?:lighter|shorter)/i.exec(t); if (pw) attr = { heavier: 'mass', longer: 'length', taller: 'height' }[pw[1].toLowerCase()]; }
    if (!attr && /volume|water|juice|glass/i.test(t + ' ' + lid) && (sym || ordM)) attr = /g4|g5|cm³|cubes/i.test(G + t + cardTxt) && /volume/.test(lid) && gn >= 3 ? 'cubes' : 'vol';
    if (!attr && /capacity/i.test(t + ' ' + lid) && (sym || ordM)) attr = 'cap';
    if (!attr && /mass|heav/i.test(lid + t) && (sym || ordM)) attr = 'mass';
    if (!attr && /length|height|long|tall/i.test(lid + t) && (sym || ordM)) attr = /height|tall/i.test(lid + t) ? 'height' : 'length';
    if (ordM && !attr) { const w = (ordM[1] || '') + ' ' + (ordM[2] || '') + ' ' + t; attr = /mass/i.test(w) ? 'mass' : /height|tower|tall/i.test(w) ? 'height' : /length|line|bar|ribbon/i.test(w) ? 'length' : /volume|glass|water/i.test(w) ? 'vol' : /capacity/i.test(w) ? 'cap' : null; }
    // amounts written in the words (not a helper fact "1 L = mL" or "100 mm = cm")
    const tq = t.replace(/([a-zA-Z])([a-d]\))/g, '$1 $2').replace(/^Compare the .+? and 1 m\b/, '').replace(/\b\d[\d,]*\s?(?:mm|cm|km|m|kg|g|mL|ml|L) = (?:mm|cm|km|m|kg|g|mL|ml|L)\b/g, ' ').replace(/^.*?\?\s*(?=\d)/, m => /or \d/.test(m) ? ' ' : m);
    let qs = sym ? (cmQty(tq, true).length === 2 ? cmQty(tq, true) : cmQty(tq, false)) : cmQty(tq, true);
    const slots = /(?:\s,){2,}\s*$/.test(t) ? (t.match(/\s,/g) || []).length + 1 : 0;   // the answer boxes: "___, , " is 3
    if (ordM && slots && qs.length < slots && cmQty(tq, false).length === slots) qs = cmQty(tq, false);
    if (choices.length >= 2 && choices.every(c => cmQty(c, true).length === 1 && cmQty(c, true)[0].lab.length >= c.length - 1)) qs = choices.map(c => cmQty(c, true)[0]);   // the card's own choice boxes
    { const seen = new Set(); qs = qs.filter(q => { const k = q.lab; if (seen.has(k) && !sym) return false; seen.add(k); return true; }); }
    if (sym && qs.length > 2) return null;
    const helper = /\d\s?(?:mm|cm|km|m|kg|g|mL|ml|L) = (mm|cm|km|m|kg|g|mL|ml|L)\b/.exec(t);
    // the things compared (names or letters)
    let names = choices.filter(c => !CM_WORDS.test(c) && !wordCh.includes(c) && !cmQty(c).length && c.length <= 20 && !/^(A|B|C|D)$/.test(c) || /^(A|B|C|D)$/.test(c));
    const letters = [...new Set(svgt.filter(x => /^[A-D]$/.test(x)))].sort();
    if (!names.length) { let m;
      const thanS = (t.replace(/\b(heavier lighter|longer shorter|taller shorter|more less)\b/g, ' ').replace(/\s+/g, ' ').split(/(?<=\.) /).find(x => / than /.test(x)) || '');
      if ((m = /^(?:The )?(.+?) (?:is|has) (?:water )?(?:than|water than) (?:the )?(.+?)\.?$/i.exec(thanS.replace(/^(?:Complete|Circle the words?)\. /, '')))) names = [m[1].replace(/^(?:volume in|Circle the word\. )/i, '').trim(), m[2].replace(/\. .*$/, '').trim()];
      else if ((m = /^(?:The )?([A-Z]?\w+(?: [A-D])?) and (?:the )?(\w+(?: [A-D])?) (?:start|stand)/.exec(t))) names = [m[1], m[2]];
      else if ((m = /^Compare the (.+?) and (1 m)\b/i.exec(t))) names = [m[1], m[2]];
      else if (letters.length >= 2) names = letters; }
    names = names.map(n => n.replace(/^[a-d]\)\s*/, '').replace(/\s*\([^)]*\)\s*/g, ' ').trim().replace(/^(the|a)\s+/i, '').replace(/^volume in /i, '').replace(/^(Glass|Jug|Bottle|Tower) ([A-D])$/, (m0, a, b) => a.toLowerCase() + ' ' + b)).filter(n => n && n.length <= 24);
    if (names.length === 1 || names.length > 4) names = [];
    { const ln = [...t.matchAll(/\b(Line|Bar) ([A-D]) is \d/g)]; if (ln.length >= 2) names = ln.map(m => `${m[1].toLowerCase()} ${m[2]}`); }   // Line A is 40 mm. Line B is 4 cm.
    const the = n => /^[A-D]$/.test(n) ? n : /^(glass|jug|bottle|tower|bar|line) [A-D]$/i.test(n) ? n : /^[A-Z][a-z]+$/.test(n) && !/^(The)$/.test(n) ? n : /^\d/.test(n) ? n : `the ${n}`;
    const cardMake = (card.make || []).filter(x => String(x).trim()).length > 0;
    const out = (kind, make, see, qk) => ({ type: 'compare-measures', kind, make: quick || gn >= 4 && !cardMake ? [] : make, see: quick ? [qk || see[see.length - 1]] : see, full: gn <= 3 });
    const glue = arr => arr.length <= 2 ? arr.join(' and ') : arr.slice(0, -1).join(', ') + ' and ' + arr[arr.length - 1];
    const sameCh = choices.find(c => /\bthe same\b/i.test(c) && !/mass/i.test(c));
    const orSame = sameCh ? ` If they are the same, circle "${sameCh.replace(/^the/, 'the')}".` : '';
    const oneW = a => /^(more|less) /.test(a) ? `the one with ${a}` : /capacity|water|volume/.test(a) ? `the one with the ${a}` : `the ${a} one`;
    // ---- amounts with units: write <, > or =, circle one, order, all longer than ...
    const qAttr = qs.length && qs.every(q => CM_BASE[q.u]) ? CM_BASE[qs[0].u][0] : null;
    const allThan = /^Circle all (?:the )?(\w+) (longer|shorter|heavier|lighter|taller) than (.+?)\.\s*(.+)$/i.exec(t);
    if (allThan) {
      const ref = cmQty(allThan[3], true)[0]; let list = choices.length >= 3 ? choices.map(c => cmQty(c, true)[0]).filter(Boolean) : cmQty(allThan[4], true);
      if (!ref || list.length < 3 || list.some(q => CM_BASE[q.u][0] !== CM_BASE[ref.u][0])) return null;
      const w = allThan[2].toLowerCase(), all = [ref].concat(list), us = [...new Set(all.flatMap(q => q.mixed ? [q.big.u, q.small.u] : [q.u]))];
      const unit = us.reduce((a, u) => (CM_BASE[u][1] || 1) < (CM_BASE[a][1] || 1) ? u : a, us[0]);
      const conv = [...new Set(all.filter(q => q.u !== unit || q.mixed).map(q => q.mixed ? (q.small.u === unit && CU_F[`${q.big.u}>${unit}`] ? `${q.big.u}>${unit}` : null) : CU_F[`${q.u}>${unit}`] ? `${q.u}>${unit}` : null))];
      if (conv.includes(null)) return null;
      const facts = conv.map(k => { const [a, b] = k.split('>'); return `1 ${a} = ${fmt(CU_F[k])} ${b}`; });
      const inU = q => q.u === unit && !q.mixed ? cmNb(q.lab) : `${cmNb(q.lab)} (☐ ${unit})`;
      const make = gn <= 3 ? [{ text: attr === 'mass' || qAttr === 'mass' ? `Put ${cmNb(ref.lab)} of weights on one side of a balance.` : `Cut a strip ${cmNb(ref.lab)} long. Lay it on the table.` },
        { text: attr === 'mass' || qAttr === 'mass' ? `Put each mass on the other side, 1 at a time. Does that side go down?` : `Lay each length next to it from the same start. Does it go further?` }] : [];
      const see = [];
      if (facts.length) see.push({ text: `Use the same unit. ${facts.join('. ')}.${ref.u !== unit || ref.mixed ? ` Write ${cmNb(ref.lab)} in ${unit}: ☐ ${unit}.` : ''}` });
      list.forEach(q => see.push({ text: `Is ${inU(q)} ${w} than ${cmNb(ref.lab)}?` }));
      see.push({ text: `So circle each one that is ${w} than ${cmNb(ref.lab)}.` });
      return out('all-than', make, see, { text: `${facts.length ? facts.join('. ') + '. ' : ''}Check each one: is it ${w} than ${cmNb(ref.lab)}? Circle it.` });
    }
    if (qs.length >= 2 && qs.length <= 4 && qAttr && qs.every(q => CM_BASE[q.u][0] === qAttr) && (sym ? qs.length === 2 : true) && (sym || ask || ordM)) {
      const base = qAttr === 'cube' || qAttr === 'cap' && qs.every(q => q.u === 'cup') ? null : qAttr;
      const cf = (a, b) => CU_F[`${a}>${b}`] || (CU_F[`${b}>${a}`] ? 1 / CU_F[`${b}>${a}`] : 0);   // 1 a = cf b
      const fact = (a, b) => CU_F[`${a}>${b}`] ? `1 ${a} = ${fmt(CU_F[`${a}>${b}`])} ${b}` : `1 ${b} = ${fmt(CU_F[`${b}>${a}`])} ${a}`;
      // the smallest unit among them is the one to compare in, unless the card's own blank says another ("100 mm = ☐ cm": in cm)
      const units = [...new Set(qs.flatMap(q => q.mixed ? [q.big.u, q.small.u] : [q.u]))];
      let unit = units.reduce((a, u) => (CM_BASE[u][1] || 1) < (CM_BASE[a][1] || 1) ? u : a, units[0]);
      const hU = helper ? cmU(helper[1]) : null;
      if (hU && CM_BASE[hU] && CM_BASE[hU][0] === qAttr && hU !== unit && units.every(u => u === hU || cf(u, hU))) unit = hU;
      const pairChart = qs.length === 2 && qs.every(q => q.mixed) && qs[0].big.u === qs[1].big.u && qs[0].small.u === qs[1].small.u;   // "12 kg 750 g ○ 12 kg 600 g": a kg | g chart
      const sameBig = pairChart && qs[0].big.n === qs[1].big.n;
      const bigU = units.reduce((a, u) => (CM_BASE[u][1] || 1) > (CM_BASE[a][1] || 1) ? u : a, units[0]), smallU = units.reduce((a, u) => (CM_BASE[u][1] || 1) < (CM_BASE[a][1] || 1) ? u : a, units[0]);
      // unit size, not a conversion, where the card teaches it: the same number in 2 units (100 g ○ 100 kg), G1 (no conversions yet), "any kg is heavier"
      const eqNum = qs.length === 2 && !qs.some(q => q.mixed) && qs[0].n === qs[1].n && qs[0].u !== qs[1].u && !hU;
      const usz = base && !qs.some(q => q.mixed) && units.length === 2 && !pairChart && (eqNum || gn <= 1 && !hU || /\bany (?:kg|km|m|L)\b/i.test(cardTxt)) && cf(bigU, smallU) > 1;
      const need = pairChart || usz ? [] : qs.filter(q => q.mixed || q.u !== unit);
      if (need.some(q => !(q.mixed ? cf(q.big.u, unit) && (q.small.u === unit || cf(q.small.u, unit)) : cf(q.u, unit)))) return null;
      const facts = [...new Set(need.flatMap(q => q.mixed ? [q.big.u, q.small.u].filter(u => u !== unit).map(u => fact(u, unit)) : [fact(q.u, unit)]))];
      const inU = q => q.u === unit && !q.mixed ? cmNb(q.lab) : `${cmNb(q.lab)} = ☐ ${unit}`;
      const vals = qs.map(q => q.v), mx = Math.max(...vals);
      const who = q => { const i = qs.indexOf(q); return names.length === qs.length && !/^[A-D]$/.test(names[i] || 'A') ? `${the(names[i])} (${cmNb(q.lab)})` : cmNb(q.lab); };
      const labs = qs.map((q, i) => names.length === qs.length && /^[A-D]$/.test(names[i]) ? `${names[i]}: ${q.lab}` : names.length === qs.length ? `${names[i]}: ${q.lab}` : q.lab);
      const bars = () => attr === 'height' && /tall|height/i.test(t) ? cmTall(qs.map((q, i) => ({ lab: labs[i], f: null }))) : cmStrips(qs.map((q, i) => ({ lab: labs[i], f: null })), { foot: 'start' });   // the ends are left for the child: no answer shown
      // same unit, big numbers (2,500 m ○ 2,060 m; 450 g, 405 g, 540 g; 52 m ○ 25 m): place value, not a tape measure or bars
      const pvN = units.length === 1 && !qs.some(q => q.mixed) && base && (qAttr !== 'cap' || Math.max(...qs.map(q => q.n)) >= 1000) && (Math.max(...qs.map(q => q.n)) > 100 || unit === 'km' || unit === 'm' && Math.max(...qs.map(q => q.n)) > 10) && qs.every(q => Number.isInteger(q.n));
      const pvChart = () => qs.length === 2 ? cmPV(qs.map(q => q.n), labs) : null;
      const W2 = { mass: ['heavier', 'lighter'], length: ['longer', 'shorter'], height: ['taller', 'shorter'], cap: ['more', 'less'], vol: ['more', 'less'], cube: ['more', 'fewer'] }[attr === 'height' && /tall|height/i.test(t) ? 'height' : qAttr] || ['more', 'less'];
      // the card's own scales, weights or readouts come first in See it (Tim, 18 Dec: "the visual of the scales was good and we should keep it")
      const cpic = cmCardPic(el), pk = cmPicKind(el);
      const cardStep = cpic && pk ? [{ text: pk === 'scales' ? `Look at the ${qs.length} scales on the card. Read each one.` : `Look at the ${pk} on the card: ${glue(qs.map(q => cmNb(q.lab)))}.`, pic: cpic }] : [];
      // Make it (K-3 always)
      const make = [];
      const ex = qs.map(q => cmNb(q.lab));
      if (usz) make.push(qAttr === 'mass' ? { text: `Hold a 1 ${smallU} weight in one hand and a 1 ${bigU} bag in the other.` } : qAttr === 'cap' ? { text: `Fill a 1 ${bigU} bottle. Then pour 1 ${smallU} with a dropper.` } : bigU === 'm' ? { text: `Show 1 ${smallU} on a ruler. Then hold up a meter stick: 1 m.` } : { text: `Find 1 ${smallU} and 1 ${bigU} on a ruler.` },
        { text: qAttr === 'mass' ? 'Which one pulls your hand down more?' : qAttr === 'cap' ? 'Which one holds more?' : 'Which one is longer?' });
      else if (facts.length) make.push({ text: qAttr === 'length' ? `${facts.join('. ')}. ${(need[0].mixed ? need[0].big.u : need[0].u) === 'km' ? '1 km is as long as 1,000 meter sticks end to end.' : `Lay a ${need[0].mixed ? need[0].big.u === 'm' ? 'meter stick' : 'ruler' : need[0].u === 'm' ? 'meter stick' : need[0].u === 'cm' ? '1 cm cube' : 'ruler'} next to a tape measure to see it.`}` : qAttr === 'mass' ? `${facts.join('. ')}. A 1 kg bag balances ten 100 g weights.` : `${facts.join('. ')}. A 1 L bottle fills a jug to 1,000 mL.` });
      if (usz) { /* unit size: the 2 steps above */ }
      else if (qAttr === 'cube' || qs.every(q => q.u === 'cube')) make.push({ text: names.length === qs.length ? `Put ${the(names[0])} on a balance. Add cubes to the other side until it is level.` : `Make a tower of cubes for each: ${glue(ex)}.` }, { text: names.length === qs.length ? `Do the same for ${glue(names.slice(1).map(the))}. Count the cubes each time.` : `Stand the towers side by side.` });
      else if (qs.every(q => q.u === 'cup')) make.push({ text: `Put out the cups in 2 rows: ${glue(ex)}.` }, { text: `Match the cups 1 to 1. Does one row have cups left over?` });
      else if (pvN) make.push({ text: `Make each number with ${Math.max(...qs.map(q => q.n)) >= 100 ? 'place value counters' : 'ten rods and ones'}: ${glue(qs.map(q => fmt(q.n)))}.` }, { text: `Put them in rows, one under the other. Compare the biggest place first.` });
      else if (qAttr === 'length' && units.length === 1 && unit === 'cm' && mx <= 300) make.push({ text: `Make a cube train for each: ${glue(ex)}. 1 cube is 1 cm.` }, { text: `Line the trains up at the same start line.` }, { text: `Look at the other ends. Which goes further?` });
      else if (qAttr === 'length' && units.length === 1 && unit === 'm' && Math.max(...qs.map(q => q.n)) <= 10) make.push({ text: `Lay meter sticks end to end for each: ${glue(ex)}.` }, { text: `Start both rows at the same line. Which row goes further?` });
      else if (qAttr === 'length' && units.includes('km')) make.push({ text: `Write each length in ${unit}.` }, { text: `Put a sticky note for each on a number line from 0 to ${fmt(mx / CM_BASE[unit][1])} ${unit}.` });
      else if (qAttr === 'length') make.push({ text: `Find each length on a tape measure: ${glue(ex)}.` }, { text: `Which one is further along the tape?` });
      else if (qAttr === 'mass' && pairChart) make.push({ text: `Make 2 bags: ${cmNb(qs[0].big.raw)} and ${cmNb(qs[0].small.raw)} in one, ${cmNb(qs[1].big.raw)} and ${cmNb(qs[1].small.raw)} in the other.` },
        sameBig ? { text: `The ${qs[0].big.u} part is the same. Put ${cmNb(qs[0].small.raw)} of weights on one side of a balance and ${cmNb(qs[1].small.raw)} on the other. Which side goes down?` } : { text: `Count the 1 ${qs[0].big.u} bags in each: ${fmt(qs[0].big.n)} and ${fmt(qs[1].big.n)}. Which has more?` });
      else if (qAttr === 'mass' && units.length === 1 && unit === 'kg' && Math.max(...qs.map(q => q.n)) <= 10) make.push({ text: `Put 1 kg bags on a balance: ${glue(ex)}${qs.length === 2 ? ', one on each side' : ''}.` }, { text: `Which side goes down? Down is heavier.` });
      else if (qAttr === 'mass' && qs.every(q => q.v % 100 === 0) && mx <= 5000) make.push({ text: `Show each mass with 1 kg bags and 100 g weights: ${glue(ex)}.` }, { text: qs.length === 2 ? `Put them on a balance, one on each side. Which side goes down?` : `Put 2 at a time on a balance. Which side goes down?` });
      else if (qAttr === 'mass') make.push({ text: `Draw a number line from 0 to ${fmt(mx)} g. Mark each mass on it.` }, { text: `The one furthest along is the heaviest.` });
      else if (qAttr === 'cap' && units.length === 1 && unit === 'L' && Math.max(...qs.map(q => q.n)) <= 10) make.push({ text: `Fill 1 L bottles for each: ${glue(ex)}.` }, { text: `Pour each into a bucket the same size. Which water is higher?` });
      else if (qAttr === 'cap') make.push({ text: `Fill a measuring jug to each amount: ${glue(ex)}. Use a jug for each.` }, { text: `Stand the jugs side by side. Which water is higher?` });
      // See it
      const see = cardStep.slice();
      if (usz) { see.push({ text: `Look at the units. Which is ${qAttr === 'cap' ? 'more' : W2[0]}, 1 ${bigU} or 1 ${smallU}?` });
        if (eqNum) see.push({ text: `The number is the same: ${fmt(qs[0].n)}.` });
        else { qs.filter(q => q.u === smallU).forEach(q => see.push({ text: `Is ${cmNb(q.lab)} ${W2[0]} or ${W2[1]} than 1 ${bigU}?` }));
          const sm = qs.filter(q => q.u === smallU), bg = qs.filter(q => q.u === bigU);
          if (ordM && sm.length >= 2) see.push({ text: `Compare ${glue(sm.map(q => cmNb(q.lab)))}. Which is ${W2[0]}?` });
          if (ordM && bg.length >= 2) see.push({ text: `Compare ${glue(bg.map(q => cmNb(q.lab)))}. Which is ${W2[0]}?` }); } }
      else if (facts.length) see.push({ text: `Use the same unit. ${facts.join('. ')}.` }, ...need.map(q => ({ text: `Write ${inU(q).replace(/ = ☐/, ' in ' + unit + ': ☐')}.`.replace(/ in (\w+): ☐ \1\./, ` in $1: ☐ $1.`) })));
      const drawStep = () => pvN && pvChart() ? { text: `Write both in a place value chart, one under the other.`, pic: pvChart } : pvN ? { text: `Line up the digits by place value, one under the other.` } : { text: `Draw a bar for each from the same start.`, pic: base ? bars : undefined };
      if (sym) {
        if (usz) { /* the units decide */ }
        else if (pairChart) see.push({ text: `Write both in a ${qs[0].big.u} | ${qs[0].small.u} chart, one under the other.`, pic: () => cmUnitChart(qs, labs) });
        else see.push(drawStep());
        if (usz) { /* the units decide */ }
        else if (sameBig) see.push({ text: `The ${qs[0].big.u} are the same: ${cmNb(qs[0].big.raw)}. Compare the ${qs[0].small.u}: ${cmNb(qs[0].small.raw)} and ${cmNb(qs[1].small.raw)}.` });
        else if (pairChart) see.push({ text: `Compare the ${qs[0].big.u} first: ${cmNb(qs[0].big.raw)} and ${cmNb(qs[1].big.raw)}. Which is ${W2[0]}?` });
        else if (pvN) see.push({ text: `Compare the digits from the left. Which number is greater? Or are they the same?` });
        else see.push({ text: `Compare ${who(qs[0])} and ${who(qs[1])}${facts.length ? ' in ' + unit : ''}. Which is ${W2[0]}? Or are they the same?` });
        see.push({ text: `So write <, > or =. The open side faces the ${{ mass: 'heavier', length: 'longer', height: 'taller' }[qAttr] || 'greater'} one.` });
        return out('symbol', make, see, { text: usz ? `Look at the units. Which is ${qAttr === 'cap' ? 'more' : W2[0]}, 1 ${bigU} or 1 ${smallU}?${eqNum ? ' The number is the same.' : ''} Write <, > or =.` : `${facts.length ? facts.join('. ') + '. ' : ''}Compare ${glue(qs.map(who))}. Write <, > or =.`, pic: base && !usz && !pvN ? bars : undefined });
      }
      if (ordM) {
        const st = ordSt, first = st || (ask ? ask[3] : '');
        if (!first) return null;
        const opp = { shortest: attr === 'height' ? 'tallest' : 'longest', longest: 'shortest', tallest: 'shortest', lightest: 'heaviest', heaviest: 'lightest', least: 'most', most: 'least', smallest: 'greatest', greatest: 'smallest' }[first] || 'last';
        if (!usz) see.push(pvN ? { text: `Line up the digits by place value, one under the other.` } : { text: `Draw a bar for each from the same start.`, pic: base ? bars : undefined });
        see.push({ text: `Find the ${first}. Write it first.` }, { text: qs.length > 3 ? `Find the ${first} of the rest. Write it next. Keep going.` : `Find the ${first} of the other 2. Write it next.` },
          { text: `So the one left is the ${opp}. Write it last.` });
        return out('order', make, see, { text: `${facts.length ? facts.join('. ') + '. ' : ''}Compare ${glue(ex)}. Start with the ${first}.`, pic: base && !usz && !pvN ? bars : undefined });
      }
      if (ask) {
        const aw = ask[3].replace(/ capacity$/, '').replace(/ (water|volume)$/, '');
        if (!usz) see.push(drawStep());
        if (usz) { /* the units decide */ }
        else if (qs.length >= 3) see.push({ text: `Compare ${glue(qs.map(who))}. Which is the ${aw}?` });   // one line for 3 or more (design check, 18 Dec)
        else qs.forEach(q => see.push({ text: `Is ${who(q)} the ${aw} one?` }));
        see.push({ text: `So circle ${oneW(ask[3])}.${orSame}` });
        return out('pick-amount', make, see, { text: usz ? `Look at the units. Which is ${qAttr === 'cap' ? 'more' : W2[0]}, 1 ${bigU} or 1 ${smallU}?${eqNum ? ' The number is the same.' : ''}` : `${facts.length ? facts.join('. ') + '. ' : ''}Compare ${glue(qs.map(who))}. Which is ${ask[3].replace(/^greatest capacity/, 'the greatest')}?`, pic: base && !usz && !pvN ? bars : undefined });
      }
      return null;
    }
    // ---- pictures: the card shows the things (no amounts in the words)
    if (qs.length) return null;
    if (!attr) return null;
    if (sym && attr === 'cubes') {   // G4: shapes made of cubes
      if (letters.length !== 2) return null;
      const lay = /\blayers?\b/i.test(cardTxt);   // cuboids: the hidden cubes are found by layers, not counted 1 by 1
      const make = [{ text: 'Build shape A and shape B with cubes, like the card.' }, { text: lay ? 'Count the cubes in 1 layer. Count the layers.' : 'Take each cube off as you count it. Put the 2 piles side by side.' }];
      const see = (lay ? ['A', 'B'].map(n => ({ text: `Shape ${n}: count the cubes in 1 layer. Count the layers. Multiply: ☐ cubes.` })) : [{ text: 'Count the cubes in A. Write the number under it.' }, { text: 'Count the cubes in B. Write the number under it.' }])
        .concat([{ text: 'Compare the 2 numbers. Which volume is greater? Or are they the same?' }, { text: 'So write <, > or =. The open side faces the greater volume.' }]);
      return out('symbol-cubes', make, see, { text: 'Count the cubes in A and in B. Write <, > or =.' });
    }
    const two = names.length >= 2 ? names : null;
    if (sym && !two) return null;
    if (/\bmeans?\b/i.test(t)) return null;
    let m1;
    if ((m1 = /^Compare the (.+?) and 1 m\. Circle taller or shorter\.?/i.exec(t))) {
      const n = the(m1[1]);
      return out('meter', [{ text: `Stand a meter stick next to ${n} on the same floor.`, pic: () => cmTall([{ lab: m1[1], f: null }, { lab: '1 m stick', f: null }]) }, { text: `Look at the tops. Which one reaches higher?` }],
        [{ text: `Look at the card. ${n.replace(/^the/, 'The')} and the 1 m stick stand on the same floor.`, pic: () => cmTall([{ lab: m1[1], f: null }, { lab: '1 m stick', f: null }]) }, { text: `Is the top of ${n} above or below the top of the meter stick?` },
          { text: `So circle taller if it is above, shorter if it is below.` }], { text: `Is the top of ${n} above or below the top of the meter stick?` });
    }
    if ((m1 = /^Circle all the (\w+) with (more|less) (water|juice) than ([A-D])\.?\s*((?:[A-D]\s*){2,4})$/i.exec(t))) {
      const ref = m1[4], others = m1[5].trim().split(/\s+/), hi = m1[2].toLowerCase() === 'more' ? 'higher' : 'lower';
      return out('water-than', [{ text: `Pour the water from each glass into cups the same size.` }, { text: `Stand cup ${ref} next to each of the others. Is its water line ${hi}?` }],
        [{ text: `Look at the water in glass ${ref}. Draw a line across at its water line.`, pic: () => cmCups([ref].concat(others)) }].concat(others.map(o => ({ text: `Is the water line in ${o} ${hi} than in ${ref}?` })), [{ text: `So circle each glass with ${m1[2].toLowerCase()} ${m1[3]} than ${ref}.` }]),
        { text: `Compare each water line with ${ref}. Is it ${hi}?` });
    }
    if (!two && !(quick || ask || /match (?:the )?\w+/i.test(t) && (wordCh.length >= 2 || pairQ))) return null;
    const wordQ = !ask && (wordCh.length >= 2 || pairQ);
    let N = two ? two.map(the) : ['the 2 things'];
    let matchTgt = false;
    if (wordQ && !two) { const mt = /match (?:the )?(\w+)/i.exec(t); if (!mt) return null; N = [the(mt[1])]; matchTgt = true; }
    const cubeLabs = svgt.filter(x => /^\d+ cubes?$/.test(x)), scaleU = svgt.filter(x => /^(g|mL|kg|L)$/.test(x)), cmLabs = svgt.filter(x => /^\d+ (cm|m)$/.test(x));
    if (scaleU.length && svgt.length > 6) {   // a scale or a jug on the card for each one: read it first
      if (!two || two.length < 2) return null;
      const u = scaleU[0], make = [];
      if (gn <= 3) make.push({ text: attr === 'mass' ? `Put ${N[0]} on a scale. Read the pointer.` : `Pour ${N[0]} into a measuring jug. Read the water line.` }, { text: `Do the same for ${glue(N.slice(1))}.` });
      const cpic = cmCardPic(el), see = cpic ? [{ text: attr === 'mass' ? `Look at the ${N.length} scales on the card.` : `Look at the ${N.length} jugs on the card.`, pic: cpic }] : [];
      N.forEach(n => see.push({ text: attr === 'mass' ? `Read the scale for ${n}: ☐ ${u}.` : `Read the water line in ${n}: ☐ ${u}.` }));
      const sup = /est\b|most|least/.test(ask ? ask[3] : '') || N.length > 2;
      if (sym) see.push({ text: 'So write <, > or =. The open side faces the greater amount.' });
      else if (ask) see.push({ text: `So circle ${oneW(ask[3])}: the ${ask[2] > 0 ? (sup ? 'greatest' : 'greater') : (sup ? 'smallest' : 'smaller')} number.` });
      else return null;
      return out('read-and-compare', make, see, { text: `Read each one in ${u}. Compare the numbers.` });
    }
    const sayAsk = ask ? ask[3] : '';
    if (!sym && !ask && !wordQ && !ordM) return null;
    const make = [], see = [];
    const pair = two && two.length === 2;
    if (attr === 'mass') {
      const beams = cmBeams(el), cpic = cmCardPic(el);
      const onScales = two && beams.length >= 2 && beams.length === two.length && cmBlocks(el) >= 2;   // each thing balanced by cubes on its own scale
      if (two && (cubeLabs.length && cubeLabs.length === two.length || onScales)) {
        make.push({ text: `Put ${N[0]} on a balance. Add cubes to the other side until it is level.` }, { text: `Do the same for ${glue(N.slice(1))}. Count the cubes each time.` });
        if (cpic) see.push({ text: onScales ? `Look at the ${two.length} scales on the card. Each one is level.` : `Look at the cubes for each one on the card.`, pic: cpic });
        N.forEach(n => see.push({ text: onScales ? `Count the cubes that balance ${n}: ☐.` : `Count the cubes next to ${n}: ☐.` }));
        const lt = ask && ask[2] < 0;
        see.push({ text: ordM ? `So more cubes is heavier. Write the letters in order.` : wordQ ? `So more cubes is heavier, fewer cubes is lighter. Circle the word for ${N[0]}.` : lt ? `So fewer cubes is lighter. Circle the ${sayAsk} one.` : `So more cubes is heavier. Circle the ${sayAsk} one.` });
        return out('balance-cubes', make, see, { text: lt ? `Count the cubes for each one. Fewer cubes is lighter.` : `Count the cubes for each one. More cubes is heavier.` });
      }
      const beam = beams.length > 0;
      if (!beam) {   // no scale on the card: think about lifting them
        if (!quick && two && two.every(n => /^[A-D]$/.test(n))) return null;
        make.push({ text: pair ? `Hold ${N[0]} in one hand and ${N[1]} in the other.` : 'Hold one in each hand.' }, { text: 'Which one pulls your hand down more? That one is heavier.' }, { text: 'Check: put them on a balance scale. Down is heavier.', pic: () => cmBalance({ l: pair ? two[0] : '', r: pair ? two[1] : '' }) });
        if (two) N.forEach(n => see.push({ text: `Think about ${n}. Is it hard or easy to lift?` })); else see.push({ text: 'Think: which one is harder to lift? Harder to lift is heavier.' });
        if (ordM || wordQ) return null;
        see.push({ text: `So circle the ${sayAsk} one: it is ${ask && ask[2] > 0 ? 'harder' : 'easier'} to lift.` });
        return out('lift', make, see, { text: ask && ask[2] > 0 ? 'Think: which one is harder to lift? Harder to lift is heavier.' : 'Think: which one is easier to lift? Easier to lift is lighter.' });
      }
      make.push({ text: pair ? `Put ${N[0]} on one side of a balance scale and ${N[1]} on the other.` : two ? `Put 2 of them on a balance scale. Then try another 2.` : `Put the 2 things on a balance scale, one on each side.`, pic: () => cmBalance({ l: pair ? two[0] : '', r: pair ? two[1] : '' }) },
        { text: 'Let go. Which side goes down? Which side goes up?' }, { text: 'Down is heavier. Up is lighter.' });
      const level = beams.length > 0 && beams.every(b => b.tilt === 0), sameW = wordCh.some(w => /same/i.test(w));
      if (cpic && !quick) see.push({ text: 'Look at the scale on the card.', pic: cpic });
      see.push({ text: `Down is heavier. Up is lighter.${level || sameW ? ' Level is the same mass.' : ''}`, pic: cmKey });
      if (level && (matchTgt || two)) see.push({ text: `Is one side down? Or is the scale level?` });
      else if (two) N.forEach(n => see.push({ text: `Is the side with ${n} down or up?` })); else if (matchTgt) see.push({ text: `Find the side with ${N[0]}. Is it down, up or level?` }); else see.push({ text: 'Which side is down? Which side is up?' });
      see.push({ text: wordQ ? `So circle the ${matchTgt ? 'words' : 'word'} for ${N[0]}: down is heavier, up is lighter${wordCh.some(w => /same/i.test(w)) ? ', level is the same mass' : ''}.` : ordM ? 'So write the letters in order.' : `So circle the ${sayAsk} one: its side is ${ask && ask[2] > 0 ? 'down' : 'up'}.` });
      return out(wordQ ? 'balance-word' : 'balance', make, see, { text: `Look at the scale. Down is heavier. Up is lighter. Which side is ${ask && ask[2] < 0 ? 'up' : 'down'}?`, pic: cmKey });
    }
    if ((attr === 'length' || attr === 'height') && gn >= 3) return null;
    if (attr === 'length' || attr === 'height') {
      const H = attr === 'height', end = H ? 'top' : 'end', fur = H ? 'reaches higher' : 'goes further';
      const blocks = cmBlocks(el) >= 3, trains = blocks && !/\bcm\b/.test(t);   // the card's picture has cubes to count (not the teacher's words: design check, 18 Dec)
      const objs = two && !two.every(n => /^[A-D]$/.test(n)) && !/train|tower/i.test(t);   // cubes laid under a crayon, not a train of cubes
      const nItems = two ? two.length : Math.max(cmBeams(el).length, letters.length, /\b(?:3|three) (?:strings|lines|straws|strips|ribbons|pencils|towers|bars|trains)\b|\b\d+, \d+ and \d+\b/i.test(cardTxt) ? 3 : 0, /est\b/.test(sayAsk) ? 3 : 2);
      const many = two && two.length > 2 || !two && (!!ordM || nItems > 2), furQ = many ? (H ? 'reaches highest' : 'goes furthest') : fur;
      if (H) make.push({ text: pair ? `Stand ${N[0]} and ${N[1]} side by side on the same floor.` : many ? `Stand them side by side on the same floor.` : `Stand the 2 things side by side on the same floor.`, pic: () => cmTall((two || Array(nItems).fill('')).map(l => ({ lab: l, f: null }))) });
      else make.push({ text: pair ? `Lay ${N[0]} and ${N[1]} side by side${trains || /cube|train|tower/i.test(t + ' ' + cardTxt) ? '' : ' (or paper strips cut to the same lengths)'}.` : many ? `Lay them side by side.` : `Lay the 2 things side by side.` },
        { text: 'Line up one end of each at the same start line.', pic: () => cmStrips((two || Array(nItems).fill('')).map(l => ({ lab: l, f: null })), { foot: 'start line' }) });
      make.push({ text: `Look at the ${H ? 'tops' : 'other ends'}. Which one ${furQ}?` });
      const blank = two || Array(nItems).fill('');
      const rule = () => H ? cmTall(blank.map(l => ({ lab: l, f: null }))) : cmStrips(blank.map(l => ({ lab: l, f: null })), { foot: 'start line' });
      const cpic = cmCardPic(el);   // See it reads the card's own picture; the drawn start line is the Make it picture (design check, 18 Dec)
      see.push({ text: H ? 'Look at the card. They stand on the same floor.' : 'Look at the card. They start at the same line.', pic: cpic || rule });
      if (trains && two && !cmLabs.length) N.forEach(n => see.push({ text: objs ? `Count the cubes under ${n}.` : `Count the cubes in ${n}.` }));
      else if (cmLabs.length && two && cmLabs.length === two.length) N.forEach(n => see.push({ text: `Read the ${H ? 'height' : 'length'} of ${n} on the card.` }));
      else if (two) N.forEach(n => see.push({ text: `Put your finger on the ${end} of ${n}.` }));
      else see.push({ text: `Put your finger on the ${end} of each one.` });
      if (ordM) { const st = ordSt; if (!st) return null;
        see.push({ text: `Find the ${st}. Write its letter first.` }, { text: `So write the other letters in order after it.` });
        return out('line-up-order', make, see, { text: `Look at where each one ends. Start with the ${st}.`, pic: rule }); }
      see.push({ text: wordQ ? `So the one that ${fur} is ${H ? 'taller' : 'longer'}. Circle the word for ${N[0]}.` : `So circle the ${sayAsk} one: it ${ask && ask[2] > 0 ? furQ : H ? (many ? 'has the lowest top' : 'has the lower top') : (many ? 'ends nearest the start' : 'ends nearer the start')}.` });
      return out(wordQ ? 'line-up-word' : 'line-up', make, see, { text: `${H ? 'They stand on the same floor' : 'They start at the same line'}. Look at the ${H ? 'tops' : 'ends'}. Which one ${ask && ask[2] < 0 ? (H ? (many ? 'is lowest' : 'is lower') : 'ends first') : furQ}?`, pic: rule });
    }
    if (attr === 'cap') {
      const cups = /count the cups/i.test(t) || /\b(?:[2-9]|\d\d+) (?:small )?cups\b/i.test(cardTxt);   // the card counts cups (not a cup that is one of the containers: design check, 18 Dec)
      const holdW = /capacity/i.test(t) ? null : /most/i.test(t) ? 'can hold the most' : /less/i.test(t) ? 'can hold less' : 'can hold more';   // the card's words: "capacity" only where it says it
      const cpic = cmCardPic(el);
      if (cups) { make.push({ text: `Fill ${pair ? N[0] : 'each one'} with small cups of water. Count each cup.` }, { text: pair ? `Do the same for ${N[1]}.` : 'Count the cups for each one.' }, { text: 'More cups means it holds more.' });
        (two ? N : ['each one']).forEach(n => see.push({ text: `Count the cups that fill ${n}.` })); }
      else { make.push({ text: 'Fill the smaller one with water.' }, { text: 'Pour it into the other one. Is there room left? Then the other one holds more.' });   // small into big (design check, 18 Dec)
        see.push({ text: `Look at the ${two && two.length > 2 ? 'containers' : '2 containers'} on the card.`, pic: cpic || undefined }, { text: 'Which one is bigger inside? Bigger inside holds more.' }); }
      if (ordM) { const st = ordSt; if (!st) return null; see.push({ text: `So start with the ${st}. Write the letters in order.` }); }
      else see.push({ text: sym ? 'So write <, > or =. The open side faces the one that holds more.' : holdW && !cups ? `So circle the one that ${holdW}.` : `So circle the one with the ${sayAsk.replace(/^the /, '') || 'greater capacity'}.` });
      return out('capacity', make, see, { text: cups ? 'Count the cups for each one. More cups holds more.' : 'Look at the 2 containers. Which is bigger inside? Bigger holds more.' });
    }
    if (attr === 'vol' && gn >= 3 && !/water|juice|glass|jug/i.test(t)) {   // G3-G5: solids made of cubes
      if (!two || !two.every(n => /^[A-D]$/.test(n)) || !ask) return null;
      const lay = /\blayers?\b/i.test(cardTxt);
      const make = [{ text: `Build ${glue(two.map(n => 'shape ' + n))} with cubes, like the card.` }, { text: lay ? 'Count the cubes in 1 layer. Count the layers.' : 'Count the cubes in each shape. More cubes is a greater volume.' }];
      const see = two.map(n => ({ text: lay ? `Shape ${n}: count the cubes in 1 layer. Count the layers. Multiply: ☐ cm³.` : `Count the cubes in ${n}. Write ☐ cm³ under it.` }));
      see.push({ text: `So circle the shape with the ${sayAsk}: it has ${two.length === 2 ? (ask[2] > 0 ? 'more' : 'fewer') : (ask[2] > 0 ? 'the most' : 'the fewest')} cubes.` });
      return out('pick-cubes', make, see, { text: 'Count the cubes in each shape. More cubes is a greater volume.' });
    }
    if (attr === 'vol') {
      const liq = /juice/i.test(t) ? 'juice' : 'water';
      make.push({ text: pair ? `Pour the ${liq} from ${N[0]} into a cup. Pour the ${liq} from ${N[1]} into a cup the same size.` : `Pour the ${liq} from each one into cups the same size.` }, { text: `Stand the cups side by side. Which ${liq} is higher?` });
      see.push({ text: `Look at the ${liq} in each one on the card.`, pic: () => cmCups(two || ['', '']) });
      const wl = liq === 'juice' ? 'the line of the juice' : 'the water line', sup = /most|least/.test(sayAsk) || two && two.length > 2;
      if (two) N.forEach(n => see.push({ text: `Where is ${wl} in ${n}?` }));
      if (ordM) { const st = ordSt; if (!st) return null; see.push({ text: `So start with the ${st} water. Write the letters in order.` }); }
      else see.push({ text: sym ? 'So write <, > or =. The open side faces the one with more water.' : wordQ ? `So the higher water line has more water. Circle the word for ${N[0]}.` : `So circle ${oneW(liq === 'juice' ? sayAsk.replace('water', 'juice') : sayAsk)}: its line is ${ask && ask[2] > 0 ? (sup ? 'highest' : 'higher') : (sup ? 'lowest' : 'lower')}.${orSame}` });
      return out('water', make, see, { text: 'Look at the water lines. The higher line has more water.', pic: () => cmCups(two || ['', '']) });
    }
    return null;
  } });

  /* ---------------------------------------------------------------- tens-ones: 2-digit numbers as tens and ones (K-G5)
     Make (write) a number from its tens and ones ("3 tens and 4 ones", "4 ones and 2 tens", "5 tens", "2 tens and 15 ones"),
     find the tens and ones of a number ("56 = tens and ones", "34: how many tens?", "Write how many ones are in 57."),
     partition it ("Partition 47 into tens and ones", "45 = 40 + ", and flexibly "46 = 30 + "), "1 ten = ones",
     the card's own picture of ten rods and cubes or of full ten frames ("Count the tens and ones. What is the number?"),
     and number words 20 to 99 ("Write fifty-eight as a numeral.", "Write 58 in words."). Teen numbers are typed here too
     ("1 full ten frame and 5 more", "17 is 1 ten and ones."); 3- and 4-digit numbers wait for place-value-3-4-digit.
     Make it (K-G3 always, full mode): ten rods and cubes; ten frames (K-G1 only) where the problem says "ten frame" or the
     card's own picture is ten frames, never from the card's Make it / See it words alone; "Exchange 10 ones for 1 ten rod".
     See it: a stick for each ten and a dot for each one, counted in 10s then on in 1s; a tens and ones chart; a part-whole model.
     No step or picture gives the answer: count boxes after the first are empty, charts and parts are empty boxes. */
  const TO_W1 = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'], TO_T = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  const toWord = n => TO_T[Math.floor(n / 10)] + (n % 10 ? `-${TO_W1[n % 10]}` : '');
  const toFromWord = w => { const m = new RegExp(`^(${TO_T.slice(2).join('|')})(?:-(${TO_W1.slice(1).join('|')}))?$`, 'i').exec(w); return m ? TO_T.indexOf(m[1].toLowerCase()) * 10 + (m[2] ? TO_W1.indexOf(m[2].toLowerCase()) : 0) : null; };
  const toTen = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;   // "1 ten", "3 tens", "1 rod" ...
  // the card's own ten rods and cubes: tall rects (h ≈ 10 w) or columns of 10 touching squares are tens, the other squares ones
  function toB10Read(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return null;
    const S = svgs[0]; if (S.querySelector('circle, ellipse, polygon')) return null;
    // a Tens | Ones chart may hold the rods and cubes: only its two headers as text, and its wide cells are left out
    const tx = [...S.querySelectorAll('text')].map(x => x.textContent.trim()), chart = tx.length === 2 && tx[0] === 'Tens' && tx[1] === 'Ones';
    if (tx.length && !chart) return null;
    const R = [...S.querySelectorAll('rect')].map(r => ({ x: +r.getAttribute('x') || 0, y: +r.getAttribute('y') || 0, w: +r.getAttribute('width') || 0, h: +r.getAttribute('height') || 0, f: r.getAttribute('fill') || '' })).filter(r => r.w > 0 && r.h > 0 && !coPlain(r.f) && !(chart && r.w >= 100));
    if (!R.length) return null;
    let tens = 0, ones = 0; const sq = [];
    for (const r of R) { const k = r.h / r.w; if (k > 9 && k < 11) tens++; else if (k > 1 / 11 && k < 1 / 9) tens++; else if (Math.abs(r.w - r.h) < 1 && r.w >= 6 && r.w <= 60) sq.push(r); else return null; }
    const cols = {}; sq.forEach(r => { (cols[Math.round(r.x)] = cols[Math.round(r.x)] || []).push(r); });
    for (const c of Object.values(cols)) { c.sort((p, q) => p.y - q.y); let run = 1;
      const end = () => { if (run === 10) tens++; else if (run > 10) tens = NaN; else ones += run; };
      for (let i = 1; i < c.length; i++) { if (Math.abs(c[i].y - c[i - 1].y - c[i - 1].h) <= 1.5) run++; else { end(); run = 1; } } end(); }
    if (!(tens >= 0) || tens + ones === 0 || tens > 9) return null;
    return { tens, ones };
  }
  // the card's full ten frames: full frames are tens, a part-filled frame holds the ones
  function toFrameRead(el) {
    const co = coRead(el); if (!co || co.kind !== 'frame' || co.loose) return null;
    let tens = 0, ones = 0; for (const f of co.frames) { const n = f.filter(Boolean).length; if (n === 10) tens++; else ones += n; }
    return tens + ones ? { tens, ones } : null;
  }
  // a stick for each ten and a dot for each one; o.totals: labels under the sticks ('' = empty box); o.ringT: ring the first k sticks with a label; o.ringO: ring 10 dots; o.dashT: dashed from that stick
  function toSD(T, O, o) {
    o = o || {}; const sp = o.totals ? 58 : 34, x0 = o.ringT ? 30 : 20, sh = 130, y0 = o.ringT ? 46 : 16, dx0 = x0 + T * sp + (T ? 30 : 0), dr = 12, dsp = 30;
    const drows = Math.ceil(O / 5), W = Math.max(dx0 + Math.min(O, 5) * dsp + 20, 200), H = y0 + Math.max(sh, drows * dsp) + (o.totals ? 70 : 20);
    let s = defs;
    for (let i = 0; i < T; i++) { const x = x0 + i * sp, dash = o.dashT != null && i >= o.dashT;
      const gold = o.goldT != null && i === o.goldT;
      s += `<rect x="${x}" y="${y0}" width="18" height="${sh}" rx="4" fill="${dash ? '#fff' : BLUE}" stroke="${gold ? GOLD : INK}" stroke-width="${gold ? 4 : dash ? 2.4 : 2}"${dash ? ' stroke-dasharray="7 5"' : ''}/>`;
      if (o.totals && i < o.totals.length) { const v = o.totals[i], bx = x + 9 - 25;
        s += `<rect x="${bx}" y="${y0 + sh + 16}" width="50" height="38" rx="6" fill="#fff" stroke="${v ? GOLD : INK}" stroke-width="${v ? 2.8 : 2.2}"${v ? '' : ' stroke-dasharray="6 4"'}/>` + (v ? txt(x + 9, y0 + sh + 36, v, { size: 18, fill: '#6E4300' }) : ''); } }
    if (o.ringT) { const w = (o.ringT.k - 1) * sp + 18 + 20; s += `<rect x="${x0 - 10}" y="${y0 - 10}" width="${w}" height="${sh + 20}" rx="12" fill="none" stroke="${GOLD}" stroke-width="3.5"/>` + txt(x0 - 10 + w / 2, y0 - 26, o.ringT.lab, { size: 20, fill: '#6E4300' }); }
    for (let j = 0; j < O; j++) { const cx = dx0 + (j % 5) * dsp + dr, cy = y0 + Math.floor(j / 5) * dsp + dr; s += `<circle cx="${cx}" cy="${cy}" r="${dr}" fill="${RED}" stroke="${INK}" stroke-width="1.6"/>`; }
    if (o.ringO && O >= 10) s += `<rect x="${dx0 - 6}" y="${y0 - 6}" width="${5 * dsp + 2}" height="${2 * dsp + 2}" rx="12" fill="none" stroke="${GOLD}" stroke-width="3.5"/>`;
    return svg(W, H, s);
  }
  // ten rods and cubes (Make it); o.dots: 1 rod, 1 dashed rod and "..."; o.ringO: ring 10 cubes; o.dashT: rods from there dashed (to exchange)
  function toB10(T, O, o) {
    o = o || {}; const c = 20, rw = c, rh = 10 * c, sp = 34, x0 = 16, y0 = 16; let s = defs, x = x0;
    const nr = o.dots ? 2 : T;
    for (let i = 0; i < nr; i++) { const dash = (o.dots && i === 1) || (o.dashT != null && i >= o.dashT);
      s += `<rect x="${x}" y="${y0}" width="${rw}" height="${rh}" fill="${dash ? '#fff' : '#F2C300'}" stroke="${dash ? MUTE : INK}" stroke-width="2"${dash ? ' stroke-dasharray="6 4"' : ''}/>`;
      for (let k = 1; k < 10; k++) s += `<line x1="${x}" x2="${x + rw}" y1="${y0 + k * c}" y2="${y0 + k * c}" stroke="${dash ? MUTE : INK}" stroke-width="1.2"/>`;
      if (o.dashT != null && i === o.dashT) s += `<rect x="${x - 6}" y="${y0 - 6}" width="${(T - i - 1) * sp + rw + 12}" height="${rh + 12}" rx="8" fill="none" stroke="${GOLD}" stroke-width="3.5"/>`;
      x += sp; }
    if (o.dots) { s += txt(x + 14, y0 + rh / 2, '...', { size: 30, fill: MUTE }); x += 60; }
    else if (T) x += 16;
    const per = 5, cs = c + 6;
    for (let j = 0; j < O; j++) { const cx = x + (j % per) * cs, cy = y0 + rh - c - Math.floor(j / per) * cs; s += `<rect x="${cx}" y="${cy}" width="${c}" height="${c}" fill="#F2C300" stroke="${INK}" stroke-width="2"/>`; }
    if (o.ringO && O >= 10) s += `<rect x="${x - 6}" y="${y0 + rh - c - cs - 6}" width="${per * cs + 6}" height="${cs + c + 12}" rx="8" fill="none" stroke="${GOLD}" stroke-width="3.5"/>`;
    const W = Math.max(x + (O ? Math.min(O, per) * cs : 0) + 16, 160);
    if (!nr && O) { const top = y0 + rh - c - (Math.ceil(O / per) - 1) * cs - 16; return svg(W, y0 + rh + 20 - top, `<g transform="translate(0,${-top})">${s}</g>`); }
    return svg(W, y0 + rh + 20, s);
  }
  // full ten frames and a part-filled one (K-G1 cards that use ten frames); o.totals under each full frame
  function toFrames(T, O, o) {
    o = o || {}; const n = T + (O ? 1 : 0), per = n >= 3 ? 3 : 2, fw = 5 * C, fh = 2 * C, gx = 30, rh = fh + (o.totals ? 66 : 24); let s = '';
    for (let i = 0; i < n; i++) { const x = 14 + (i % per) * (fw + gx), y = 14 + Math.floor(i / per) * rh, full = i < T;
      s += frame(x, y, k => (full || k < O) ? { c: RED } : null);
      if (o.totals && full && i < o.totals.length) { const v = o.totals[i]; s += `<rect x="${x + fw / 2 - 30}" y="${y + fh + 12}" width="60" height="38" rx="6" fill="#fff" stroke="${v ? GOLD : INK}" stroke-width="${v ? 2.8 : 2.2}"${v ? '' : ' stroke-dasharray="6 4"'}/>` + (v ? txt(x + fw / 2, y + fh + 32, v, { size: 18, fill: '#6E4300' }) : ''); } }
    const W = 14 + Math.min(n, per) * (fw + gx), H = 14 + Math.ceil(n / per) * rh, out = svg(W, H, s);
    return n >= 3 ? out.replace(`width="${W}" height="${H}"`, `width="${Math.round(W * 0.68)}" height="${Math.round(H * 0.68)}"`) : out;
  }
  // a tens and ones chart: values or '' (empty box); o.top: the number or word over it
  function toChart(t, u, o) {
    o = o || {}; const W = 360, x0 = 40, cw = 140, y0 = o.top ? 64 : 14; let s = '';
    if (o.top) s += txt(W / 2, 28, o.top, { size: 26, fill: INK });
    [['Tens', t, BLUE], ['Ones', u, RED]].forEach(([h, v, col], i) => { const x = x0 + i * cw;
      s += `<rect x="${x}" y="${y0}" width="${cw}" height="40" fill="#F4F6F9" stroke="${INK}" stroke-width="2"/>` + txt(x + cw / 2, y0 + 21, h, { size: 19, fill: col });
      s += `<rect x="${x}" y="${y0 + 40}" width="${cw}" height="84" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      s += v === '' ? `<rect x="${x + cw / 2 - 28}" y="${y0 + 58}" width="56" height="48" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>` : txt(x + cw / 2, y0 + 83, v, { size: 40, fill: col }); });
    return svg(W, y0 + 140, s);
  }
  // a part-whole model: the whole on top, 2 parts below ('' = empty box)
  function toPW(wh, a, b) {
    const W = 420; let s = '';
    const node = (x, y, v, top) => v === '' ? `<rect x="${x - 40}" y="${y - 28}" width="80" height="56" rx="8" fill="#fff" stroke="${INK}" stroke-width="2.6" stroke-dasharray="7 5"/>` : `<circle cx="${x}" cy="${y}" r="40" fill="${top ? '#FFF3D6' : '#fff'}" stroke="${INK}" stroke-width="2.6"/>` + txt(x, y + 1, v, { size: 28 });
    s += `<line x1="${W / 2}" y1="70" x2="110" y2="150" stroke="${INK}" stroke-width="2.4"/><line x1="${W / 2}" y1="70" x2="${W - 110}" y2="150" stroke="${INK}" stroke-width="2.4"/>`;
    s += node(W / 2, 50, wh, true) + node(110, 170, a) + node(W - 110, 170, b);
    return svg(W, 222, s);
  }
  T.push({ id: 'tens-ones', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, '');
    if (!/^(K|[1-5])$/.test(G)) return null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s+/g, ' ').trim();
    let pre = null, m0;
    if ((m0 = /^(\d{2})\. Which digit is the (tens|ones) digit\?$/.exec(t))) pre = { k: 'decomp', N: +m0[1], ask: m0[2] };
    else if ((m0 = /^1 ten is broken into 10 ones\. Complete\. (\d{2}) = (\d0) \+ (\d)\. Break 1 ten: (\d) tens and (\d{2}) ones\. \1 = (\d0) \+$/.exec(t)) && +m0[6] === +m0[2] - 10 && +m0[4] * 10 === +m0[6] && +m0[5] === +m0[3] + 10) pre = { k: 'flex', N: +m0[1], A: [+m0[6]] };
    const tr = t.replace(/ and \d more\b/, ' and N').replace(/(\d0) \+ (?=\d{2} = )/g, '$1 + _ ');
    if (!pre && /hundred|thousand|[<>]|\b(?:true|false|says?|correct|wrong|explain|why|circle|match|compare|greater|less|more|fewer|which|who|order|riyals?|dh|QR|cm|kg|ml|km|mm|double|half|halve)\b|[×÷−]|\d\s*\+\s*\d|\bor\b/i.test(tr)) return null;
    // ten frames only at K-G1, and only when the problem says "ten frame" or the card's own picture is ten frames (never from the card's words)
    const quick = ctx.mode === 'quick', early = G === 'K' || G === '1', frames = () => early && (/ten frame/i.test(t) || (!toB10Read(ctx.el) && !!toFrameRead(ctx.el)));
    const kind = (k, o) => Object.assign({ k }, o);
    let K = pre ? kind(pre.k, pre) : null, m;
    // "3 tens and 4 ones", "4 ones and 2 tens", "= 3 tens and 9 ones", "5 tens", "1 ten = ones"
    const FILL = '(?:Count the tens and ones:? |Count (?=\\d)|Count the groups of ten\\. Count the ones\\. |Write the number\\. |Complete\\. (?:The ones come first\\. |Use the picture to help\\. )?|Count the tens\\. |How many tens\\? What number\\? )?';
    const END = '(?: in all| is ?\\.?| =| is equal to| tens? rods\\. How many\\?|\\. (?:Write the number|What number is shown|What number|What is the number|How many cubes|How many)[?.]?|\\.)?';
    if (K) { /* set above */ }
    else if ((m = /^(?:How many\? )?(?:A|(\d)) full ten frames? and (\d)(?: more)?\.(?: How many\?| Write the number\.)?$/.exec(t))) K = kind('compose', { T: +(m[1] || 1), O: +m[2], fr: true });
    else if ((m = new RegExp(`^${FILL}(?:= )?(\\d) (?:full )?tens? (?:and |, )?(\\d{1,2}) ones?${END}$`).exec(t))) K = kind('compose', { T: +m[1], O: +m[2] });
    else if ((m = new RegExp(`^${FILL}(\\d{1,2}) ones? and (\\d) tens?${END}$`).exec(t))) K = kind('compose', { T: +m[2], O: +m[1], rev: true });
    else if ((m = /^(?:How many tens\? What number\? )?(\d) full ten frames\. (?:\1 tens =|How many tens\? What number\? There are tens\. This is equal to \.)$/.exec(t))) K = kind('compose', { T: +m[1], O: 0, fr: true });
    else if ((m = new RegExp(`^${FILL}(\\d) tens?(?: rods)?${END}$`).exec(t)) && !/ones?$/.test(t)) K = kind('compose', { T: +m[1], O: 0 });
    else if (/^(?:1 ten (?:=|is equal to) ones|How many ones make 1 ten\?)$/.test(t)) K = kind('unit');
    else if (/^10 ones = ten$/.test(t)) K = kind('unit', { rev: true });
    else if ((m = /^(\d{2}) ones\. Make an exchange\. ten ones$/.exec(t)) && +m[1] >= 10 && +m[1] <= 19) K = kind('exch', { O: +m[1] });
    else if ((m = /^([1-9]0) = tens$/.exec(t))) K = kind('decomp', { N: +m[1], ask: 'tens' });
    else if ((m = /^Draw tens and ones to show (\d{2})\.(?: tens and ones| Write the parts\.)?$/.exec(t))) K = kind('decomp', { N: +m[1], ask: 'both', draw: true });
    // "56 = tens and ones", "14 = ten ones", "34: how many tens?", "Write how many ones are in 57.", "79 has tens and ones."
    else if ((m = /^(?:Complete the sentence\. )?(\d{2})(?: = | has | is )(tens?) (?:and )?ones?\.?$/.exec(t))) K = kind('decomp', { N: +m[1], ask: 'both' });
    // "17 is 1 ten and ones.", "12 has 1 ten and ones.", "14 is made of 1 full ten and ones."
    else if ((m = /^(?:Complete the sentence\. )?(?:The red frame is full: 1 ten\. )?(\d{2}) (?:has|is|is made of) (\d) (?:full )?tens? and ones?\.$/.exec(t)) && +m[2] === Math.floor(+m[1] / 10)) K = kind('decomp', { N: +m[1], ask: 'ones' });
    else if ((m = /^(\d{2}): how many (tens|ones)\?$/.exec(t)) || (m = /^Write how many (tens|ones) are in (\d{2})\.$/.exec(t))) K = kind('decomp', { N: +(/\d/.test(m[1]) ? m[1] : m[2]), ask: /\d/.test(m[1]) ? m[2] : m[1] });
    // partition: "Partition 47 into tens and ones.", "Partition 74. 74 has tens and ones. 74 = +", "45 = 40 +", "46 = 30 +", "Partition 53 in 2 ways. 53 = 50 + 53 = 40 +"
    else if ((m = /^Partition (\d{2})(?: into tens and ones)?\.(?: Write the parts\.)?(?: (?:\d0 )?is a part and is a part\.| tens and ones| \1 has tens and ones\. \1 = \+| \1 = \+)?$/.exec(t))) K = kind('part', { N: +m[1], given: (/(\d0) is a part/.exec(t) || [])[1] });
    else if ((m = /^(?:(?:Partition (\d{2}) into tens and ones|1 ten is broken into 10 ones\. Complete|Complete the part-whole model|Count the tens and ones\. Complete|Count\. Complete|Find the missing part|Partition (\d{2}) in 2 ways|(?:Break 1 ten into 10 ones\. )?Partition (\d{2}) a (?:new|different) way)\. )?(\d{2}) = (\d0) \+(?: \4 = (\d0) \+)?$/.exec(t))) {
      const N = +m[4], A = [+m[5]].concat(m[6] ? [+m[6]] : []), pN = m[1] || m[2] || m[3];
      if (pN && +pN !== N) return null;
      if (A.some(a => a >= N || a < 10 || a > Math.floor(N / 10) * 10)) return null;
      K = kind('flex', { N, A });
    }
    // number words: "Write fifty-eight as a numeral.", "fifty-eight =", "Write the numeral for forty-one.", "Write 58 in words."
    else if ((m = /^(?:Write )?(?:the numeral\. |the numeral for )?([a-z]+(?:-[a-z]+)?)(?: as a numeral\.?(?: \1 =)?| =|\.)$/i.exec(t)) && toFromWord(m[1]) != null) K = kind('w2n', { N: toFromWord(m[1]), w: m[1].toLowerCase() });
    else if ((m = /^Write (\d{2}) in words\.?$/.exec(t)) && +m[1] >= 20) K = kind('n2w', { N: +m[1] });
    // the card's picture: rods and cubes, or full ten frames
    else if (/^(?:We put the counters in ten frames\. )?(?:Count the tens and ones\.|How many tens\? (?:What number\?|How many ones\?)|Count the tens\. Count the ones\.|Count the counters\.|Ten frames\. Count the counters\.|What number is on the ten frames\?|Count\. Use the full ten frame first\.|Count the tens and the ones\.|Count the groups of ten\. Count the ones\.|Complete the sentences\.)(?: (?:What is the number\?|Write the number\.|How many\?|Complete\.|Write how many\.|The number is \.))?(?: (?:tens? (?:and )?ones?(?: The number is \.| in all)?|There are tens\. This is equal to \.|tens =|10 \+ =))?$/.test(t) && t !== 'Complete the sentences.') {
      const rd = toB10Read(ctx.el), fr = rd ? null : toFrameRead(ctx.el); if (!rd && !fr) return null;
      const r = rd || fr; if (r.tens < 1 || r.tens > 9 || r.ones > 9) return null;
      K = kind('pic', { T: r.tens, O: r.ones, fr: !!fr, ask: /tens? (?:and )?ones?(?: The number is \.| in all)?$|How many ones\?/.test(t) ? 'both' : /tens =$|There are tens\./.test(t) ? 'tn' : /10 \+ =$/.test(t) ? 'ten+' : 'number' });
    }
    if (!K) return null;
    if (K.k === 'compose' && (K.T < 1 || K.T > 9 || K.O > 19 || K.T * 10 + K.O > 99)) return null;
    if (/^(decomp|part|flex|w2n|n2w)$/.test(K.k) && !(K.N >= 10 && K.N <= 99)) return null;
    if (K.k === 'w2n' && K.N < 20) return null;
    if (K.k === 'compose' && /How many tens\?/.test(t)) K.ask = 'tn';
    return toSteps(K, quick, K.k === 'pic' ? early && K.fr : frames(), G);
  } });
  function toSteps(K, quick, fr, G) {
    let make = [], see = [], qk = null;
    const tot = n => ['10'].concat(Array(Math.max(0, n - 1)).fill(''));
    if (K.k === 'compose' || K.k === 'pic') {
      const T = K.T, O = K.O, ex = O >= 10, pic = K.k === 'pic', big = T + (O ? 1 : 0) >= 3;
      const tw = toTen(T, 'ten'), ow = toTen(O, 'one');
      const tail = () => { if (K.ask === 'both') see.push({ text: fr ? 'How many full frames? That is the tens. How many more counters? That is the ones.' : 'How many sticks? That is the tens. How many dots? That is the ones.' });
        else if (K.ask === 'tn') see.push({ text: fr ? 'How many full frames? That is the tens.' : 'How many sticks? That is the tens.' });
        else if (K.ask === 'ten+') see.push({ text: fr ? 'Count the counters in the next frame. Write that number after 10 +.' : 'Count the dots. Write that number after 10 +.' }); };
      if (fr) {
        const cnt = T === 1 ? (O ? 'The full frame is 10. Count on the counters in the next frame.' : 'The full frame is 10.') : null;
        make = [{ text: pic ? 'Take ten frames and counters. Make the same as the card.' : O ? `Fill ${T === 1 ? '1 ten frame' : `${T} ten frames`}. Put ${O} counters in the next frame.` : `Fill ${T === 1 ? '1 ten frame' : `${T} ten frames`}.`, pic: pic ? undefined : () => toFrames(T, O) },
          { text: cnt || (O ? 'Count the full frames in 10s. Then count on the ones.' : 'Count the full frames in 10s.') }];
        see = [{ text: pic ? 'Look at the ten frames on the card.' : `Draw ${T === 1 ? '1 full ten frame' : `${T} full ten frames`}${O ? ` and ${O} more` : ''}.`, pic: big ? undefined : () => toFrames(T, O) },
          { text: cnt || (O ? 'Count in 10s, 1 full frame at a time. Then count on the ones.' : 'Count in 10s, 1 full frame at a time.'), pic: () => toFrames(T, O, { totals: tot(T) }) }];
        tail();
        qk = K.ask === 'both' ? { text: 'Count the full frames. That is the tens. Count the counters in the next frame. That is the ones.', pic: () => toFrames(T, O) }
          : { text: cnt || (O ? 'Count the full frames in 10s. Then count on the ones.' : 'Count the full frames in 10s.'), pic: see[1].pic };
      } else {
        const fromFr = pic && K.fr;   // G2 up: the card shows ten frames, we use rods and sticks
        make = [{ text: pic ? (fromFr ? 'Take ten rods and cubes. Make the same number as the card.' : O ? 'Take ten rods and cubes. Make the same as the card.' : 'Take ten rods. Make the same as the card.') : O ? `Take ${toTen(T, 'ten rod')} and ${toTen(O, 'cube')}.` : `Take ${toTen(T, 'ten rod')}.`, pic: pic ? undefined : () => toB10(T, O) }];
        if (ex) make.push({ text: 'There are 10 ones or more. Exchange 10 cubes for 1 ten rod.', pic: () => toB10(T, O, { ringO: true }) });
        if (ex) make.push({ text: O > 10 ? 'Count the rods in 10s. Then count on the cubes that are left.' : 'Count the rods in 10s.', pic: () => toB10(T + 1, O - 10) });
        else make.push({ text: T === 1 ? (O ? 'The rod is 10. Count on the cubes.' : 'The rod is 10.') : O ? 'Count the rods in 10s. Then count on the cubes.' : 'Count the rods in 10s.' });
        see = [{ text: pic ? (fromFr ? 'Look at the card. Draw a stick for each full frame and a dot for each counter.' : O ? 'Look at the card. Draw a stick for each ten rod and a dot for each cube.' : 'Look at the card. Draw a stick for each ten rod.') : O ? `Draw ${T === 1 ? '1 stick' : `${T} sticks`} for ${tw} and ${O === 1 ? '1 dot' : `${O} dots`} for ${ow}.` : `Draw ${T === 1 ? '1 stick' : `${T} sticks`}, 1 for each ten.`, pic: () => toSD(T, O) }];
        if (ex) see.push({ text: 'Ring 10 dots. They make 1 more ten.', pic: () => toSD(T, O, { ringO: true }) });
        if (ex) see.push({ text: `The ring is 1 more ten. Draw it as a stick. Count the sticks in 10s.${O > 10 ? ' Then count on the dots that are left.' : ''}`, pic: () => toSD(T + 1, O - 10, { totals: tot(T + 1), goldT: T }) });
        else see.push({ text: T === 1 ? (O ? 'The stick is 10. Count on the dots.' : 'The stick is 10.') : O ? 'Count the sticks in 10s. Then count on the dots in 1s.' : 'Count in 10s, 1 stick at a time.', pic: () => toSD(T, O, { totals: tot(T) }) });
        tail();
        if (K.rev) see.push({ text: 'The ones came first in the words. Still write the tens digit first, then the ones digit.' });
        qk = ex ? { text: 'Ring 10 ones. They make 1 more ten. Count the tens in 10s.', pic: () => toSD(T, O, { ringO: true }) }
          : K.ask === 'both' ? { text: 'Count the sticks. That is the tens. Count the dots. That is the ones.', pic: () => toSD(T, O) }
          : { text: T === 1 ? (O ? 'The stick is 10. Count on the dots.' : 'The stick is 10.') : O ? 'Count the tens in 10s. Then count on the ones.' : 'Count the tens in 10s.', pic: () => toSD(T, O, { totals: tot(T) }) };
        if (G !== 'K' && !pic && !ex && O && O < 10 && !quick && !K.ask) see.push({ text: `${tw} is ${T * 10}. Write ${T * 10} and ${O} as the parts. The number is the whole.`, pic: () => toPW('', fmt(T * 10), fmt(O)) });
      }
    } else if (K.k === 'unit' && K.rev) {
      make = [{ text: 'Take 10 cubes. Snap them into a rod.', pic: () => toB10(0, 10) }, { text: 'Count the ten rods you made.' }];
      see = [{ text: 'Draw 10 dots. Ring them.', pic: () => toSD(0, 10, { ringO: true }) }, { text: 'A ring of 10 ones is a ten. Count the rings.' }];
      qk = { text: 'Ring 10 ones. Count the rings.', pic: see[0].pic };
    } else if (K.k === 'unit') {
      make = [{ text: 'Take 1 ten rod. Lay cubes along it, 1 at a time.', pic: () => toB10(1, 3) }, { text: 'Count the cubes. Stop at the end of the rod.' }];
      see = [{ text: 'Draw 1 stick for 1 ten. Split it into ones.', pic: () => toSD(1, 0) }, { text: 'Count the ones in 1 ten.' }];
      qk = { text: 'Think of 1 ten rod. Count its cubes.', pic: () => toB10(1, 0) };
    } else if (K.k === 'exch') {
      const O = K.O;
      make = [{ text: `Take ${O} cubes.`, pic: () => toB10(0, O) }, { text: 'Snap 10 cubes into a rod. Exchange them for 1 ten rod.', pic: () => toB10(0, O, { ringO: true }) }, { text: 'How many ten rods? How many cubes are left?' }];
      see = [{ text: `Draw ${O} dots.`, pic: () => toSD(0, O) }, { text: 'Ring 10 dots. They make 1 ten.', pic: () => toSD(0, O, { ringO: true }) }, { text: 'Count the dots that are not in the ring. They are the ones.' }];
      qk = { text: 'Ring 10 ones. They make 1 ten. Count the ones left.', pic: see[1].pic };
    } else if (K.k === 'decomp' || K.k === 'part') {
      const N = K.N, ask = K.ask || 'both';
      make = fr && N < 30 ? [{ text: `Count out ${N} counters. Fill a ten frame. Then start the next frame.`, pic: () => toFrames(Math.floor(N / 10), N % 10) },
        { text: ask === 'tens' ? 'How many full frames?' : ask === 'ones' ? 'How many counters are not in a full frame?' : 'How many full frames? How many more counters?' }]
        : [{ text: `Count out ${N} cubes. Snap them into rods of 10, 1 rod at a time.`, pic: () => toB10(1, 0, { dots: true }) },
        { text: ask === 'tens' ? 'How many rods of 10?' : ask === 'ones' ? 'How many cubes are left over?' : 'How many rods? How many cubes are left over?' }];
      if (K.k === 'part') {
        const rw = fr && N < 30 ? ['full frames', 'counters'] : ['rods', 'cubes'];
        see = [{ text: `Draw a part-whole model. ${N} is the whole.`, pic: () => toPW(fmt(N), K.given || '', '') }].concat(
          G !== 'K' ? [{ text: 'One part is the tens: the tens digit, then a 0. The other part is the ones digit.' }]
          : K.given ? [{ text: `${K.given} is the tens part. The other part is the ${rw[1]}.` }, { text: `Count the ${rw[1]}. Write that number.` }]
          : [{ text: `Put the ${rw[0]} in one part. Put the ${rw[1]} in the other part.` }, { text: `Count the ${rw[0]} in 10s. Write that number. Count the ${rw[1]}. Write that number.` }]);
        qk = { text: `${N} is the whole. One part is the tens, the other is the ones.`, pic: see[0].pic };
      } else if (G === 'K' && fr && N < 30) {
        see = [{ text: `Draw ${N} counters. Fill a ten frame first.`, pic: () => toFrames(Math.floor(N / 10), N % 10) },
          { text: ask === 'tens' ? 'How many full frames? That is the tens.' : ask === 'ones' ? 'Count the counters in the next frame. That is the ones.' : 'How many full frames? That is the tens. How many more counters? That is the ones.' }];
        qk = { text: ask === 'tens' ? 'Count the full frames. That is the tens.' : ask === 'ones' ? 'Count the counters in the next frame. That is the ones.' : 'Count the full frames. That is the tens. Count the counters in the next frame. That is the ones.', pic: see[0].pic };
      } else {
        see = [{ text: `Draw a tens and ones chart. Say ${N}.`, pic: () => toChart(ask === 'ones' ? fmt(Math.floor(N / 10)) : '', ask === 'tens' ? fmt(N % 10) : '', { top: fmt(N) }) },
          { text: ask === 'tens' ? 'The first digit is in the tens place. It tells how many tens.' : ask === 'ones' ? 'The last digit is in the ones place. It tells how many ones.' : 'The first digit tells the tens. The last digit tells the ones. Write each one in its place.' }];
        if (K.draw) see.push({ text: 'Draw a stick for each ten. Draw a dot for each one.' });
        qk = { text: ask === 'tens' ? `Say ${N}. Which digit is in the tens place?` : ask === 'ones' ? `Say ${N}. Which digit is in the ones place?` : `Say ${N}. The first digit tells the tens. The last digit tells the ones.`, pic: see[0].pic };
      }
    } else if (K.k === 'flex') {
      const N = K.N, T = Math.floor(N / 10), O = N % 10, A = K.A[0], a = A / 10, k = T - a;
      const left = j => j === 1 ? `1 stick is left. It is 10 ones.${O ? ' Count on the dots from 10.' : ''}` : `${j} sticks are left. Count them in 10s.${O ? ' Then count on the dots.' : ''}`;
      if (k === 0) {
        make = [{ text: `Count out ${N} cubes. Snap them into rods of 10, 1 rod at a time.`, pic: () => toB10(1, 0, { dots: true }) }, { text: `${A} is ${toTen(a, 'rod')}. How many cubes are left over?` }];
        see = [{ text: `Draw a part-whole model: ${N} is the whole, ${A} is one part.`, pic: () => toPW(fmt(N), fmt(A), '') }, { text: `${A} is the tens. The other part is the ones.` }];
      } else {
        make = [{ text: `Make ${N}: ${toTen(T, 'ten rod')}${O ? ` and ${toTen(O, 'cube')}` : ''}.`, pic: () => toB10(T, O) },
          { text: `${A} is ${toTen(a, 'ten rod')}. Exchange the other ${k === 1 ? 'ten rod' : `${k} ten rods`} for cubes.`, pic: () => toB10(T, O, { dashT: a }) },
          { text: 'Count all the cubes.' }];
        see = [{ text: `Draw a part-whole model: ${N} is the whole, ${A} is one part.`, pic: () => toPW(fmt(N), fmt(A), '') },
          { text: `Draw ${N} as sticks and dots. Ring ${toTen(a, 'stick')} for ${A}.`, pic: () => toSD(T, O, { ringT: { k: a, lab: fmt(A) } }) },
          { text: left(k), pic: () => toSD(T, O, { ringT: { k: a, lab: fmt(A) }, dashT: a }) }];
      }
      if (K.A[1]) { const B = K.A[1], b = B / 10, k2 = T - b;
        make.push({ text: `Now find what goes with ${B}. Keep ${toTen(b, 'ten rod')}.`, pic: () => toB10(T, O) },
          { text: `Exchange the other ${k2 === 1 ? 'ten rod' : `${k2} ten rods`} for cubes. Count all the cubes.`, pic: () => toB10(T, O, { dashT: b }) });
        see.push({ text: `Now find what goes with ${B}.`, pic: () => toPW(fmt(N), fmt(B), '') },
          { text: `Draw ${N} as sticks and dots. Ring ${toTen(b, 'stick')} for ${B}.`, pic: () => toSD(T, O, { ringT: { k: b, lab: fmt(B) } }) },
          { text: left(k2), pic: () => toSD(T, O, { ringT: { k: b, lab: fmt(B) }, dashT: b }) }); }
      qk = k === 0 ? { text: `${A} is the tens part of ${N}. The other part is the ones digit.`, pic: () => toPW(fmt(N), fmt(A), '') } : { text: `${A} is ${toTen(a, 'ten')}. ${N} has ${toTen(T, 'ten')} and ${toTen(O, 'one')}. Find what is left.`, pic: () => toSD(T, O, { ringT: { k: a, lab: fmt(A) } }) };
    } else if (K.k === 'w2n') {
      const N = K.N, tw = K.w.split('-')[0], ow = K.w.split('-')[1];
      make = [{ text: `Say ${K.w}. ${tw[0].toUpperCase() + tw.slice(1)} tells the tens. Take that many ten rods.` }].concat(ow ? [{ text: `${ow[0].toUpperCase() + ow.slice(1)} tells the ones. Take that many cubes.` }] : [{ text: 'There are no ones.' }]);
      see = [{ text: 'Draw a tens and ones chart.', pic: () => toChart('', '', { top: K.w }) }, { text: ow ? 'Write the tens digit, then the ones digit.' : 'Write the tens digit. Write 0 in the ones.' }];
      qk = { text: `${tw[0].toUpperCase() + tw.slice(1)} tells the tens.${ow ? ` ${ow[0].toUpperCase() + ow.slice(1)} tells the ones.` : ''} Write the digits in order.`, pic: see[0].pic };
    } else if (K.k === 'n2w') {
      const N = K.N, T = Math.floor(N / 10), O = N % 10;
      make = [{ text: `Make ${N}: ${toTen(T, 'ten rod')}${O ? ` and ${toTen(O, 'cube')}` : ''}.`, pic: () => toB10(T, O) }, { text: 'Count the rods in 10s. Say the tens word.' }];
      see = [{ text: `Write ${N} in a tens and ones chart.`, pic: () => toChart(fmt(T), fmt(O), { top: fmt(N) }) },
        { text: O ? 'Say the tens word. Then say the ones word. Write them with a hyphen between.' : 'Say the tens word. Write it.' }];
      qk = { text: O ? 'Say the tens word, then the ones word. Join them with a hyphen.' : 'Say the tens word.', pic: see[0].pic };
    }
    if (!see.length) return null;
    return { type: 'tens-ones', make: quick ? [] : make, see: quick ? [qk || see[0]] : see, full: true };
  }

  /* ---------------------------------------------------------------- fraction-decimal-percent: tenths, hundredths, halves, fourths and fifths as fractions, decimals and percents (G3-G5)
     Kinds: read (what the card's picture shows), shade (shade a given amount), convert (write a given amount another way),
     whole (the missing part to 1 whole), check (which ones are equal, true or false: one step per item, then one So line).
     Make it: a hundred square (or a tenths strip) for G3, and for G4-G5 when the card's own Make it uses objects.
     See it: the hundred square (or a bar of 10 parts) with the given amount shaded, then the tenths, hundredths and "out of 100" words.
     Percents follow the cards: tenths are 10% each, halves 50%, fourths 25%. No step and no picture says the answer:
     a picture shades only a given amount, and never writes a count. */
  const FDP_CORE = /^(g3-(tenths-as-fractions|tenths-as-decimals|hundredths-as-fractions|hundredths-as-decimals|halves-and-quarters-as-decimals|make-a-whole-with-tenths|make-a-whole-with-hundredths)|g4-(complements-to-1|equivalent-fractions-and-decimals(-tenths|-hundredths)?|equivalent-fractions-decimals-and-percentages|understand-percentages|percentages-as-fractions|percentages-as-decimals)|g5-(decimal-and-fraction-equivalents|equivalent-fractions-decimals-and-percentages|understand-percentages|fractions-to-percentages|order-fractions-decimals-and-percentages))$/;
  const FDP_ONE = { 2: 'half', 4: 'fourth', 5: 'fifth', 10: 'tenth', 20: 'twentieth', 25: 'twenty-fifth', 50: 'fiftieth', 100: 'hundredth' };
  const FDP_MANY = { 2: 'halves', 4: 'fourths', 5: 'fifths', 10: 'tenths', 20: 'twentieths', 25: 'twenty-fifths', 50: 'fiftieths', 100: 'hundredths' };
  const fdpName = (n, d) => [20, 25, 50].includes(d) ? `${n}/${d}` : `${n} ${n === 1 ? FDP_ONE[d] : FDP_MANY[d]}`;   // 20, 25 and 50: the fraction form
  // the amounts named in the words, in order: {h: hundredths, n, d, form, at, s}; o.big: also numbers of 1 or more (choices)
  function fdpVals(t, o) {
    o = o || {}; const out = [], used = [], WD = { half: 2, halves: 2, fourth: 4, fourths: 4, quarter: 4, quarters: 4, fifth: 5, fifths: 5, tenth: 10, tenths: 10, twentieth: 20, twentieths: 20, hundredth: 100, hundredths: 100 };
    const free = (a, b) => !used.some(([x, y]) => a < y && b > x);
    const push = (n, d, form, m, s) => { const a = m.index, b = a + m[0].length; if (!free(a, b)) return; used.push([a, b]);
      if (!(d in FDP_ONE) || n < 0 || n > d) { out.push(o.big && n >= d ? { big: true, at: a, s: m[0].trim() } : { bad: true, at: a, s: m[0].trim() }); return; }
      const h = n * 100 / d; if (!Number.isInteger(h)) { out.push({ bad: true, at: a, s: m[0].trim() }); return; } out.push({ h, n, d, form, at: a, s: (s || m[0]).trim() }); };
    for (const m of t.matchAll(/\b(\d) tenths? and (\d) hundredths?\b/gi)) push(+m[1] * 10 + +m[2], 100, 'mix', m);
    for (const m of t.matchAll(/\b(\d{1,3}) (?:out )?of (10|100) (?:equal |small )?(?:parts|squares)(?: (?:are|is) shaded)?/gi)) push(+m[1], +m[2], 'oo', m, `${m[1]} of ${m[2]} ${/squares/.test(m[0]) ? 'squares' : 'parts'}`);
    for (const m of t.matchAll(/\b(\d{1,3}) (?:small )?squares (?:are )?shaded\b/gi)) push(+m[1], 100, 'sq', m, `${m[1]} squares`);
    for (const m of t.matchAll(/\b(\d{1,3}) out of 100\b/gi)) push(+m[1], 100, 'oo', m);
    for (const m of t.matchAll(/\b(\d{1,2}) full columns?\b/gi)) push(+m[1] * 10, 100, 'col', m, `${m[1]} full column${m[1] === '1' ? '' : 's'}`);
    for (const m of t.matchAll(/(?<![\d.\/])(\d{1,3})\/(\d{1,3})(?![\d\/])/g)) push(+m[1], +m[2], 'frac', m);
    for (const m of t.matchAll(/\b(\d{1,3}|one|a) (halves|half|fourths?|quarters?|fifths?|tenths?|twentieths?|hundredths?)\b/gi)) push(+m[1] || 1, WD[m[2].toLowerCase()], 'word', m);
    for (const m of t.matchAll(/(?<![\d.])(\d{1,3})\s?%/g)) push(+m[1], 100, 'pct', m);
    for (const m of t.matchAll(/(?<![\d.])0\.(\d{1,2})(?!\d|\.\d)/g)) push(+m[1], m[1].length === 1 ? 10 : 100, 'dec', m);
    if (o.big) for (const m of t.matchAll(/(?<![\d.\/])\d+(?:\.\d+)?(?![\d\/%.])/g)) { const a = m.index; if (free(a, a + m[0].length) && +m[0] >= 1) { used.push([a, a + m[0].length]); out.push({ big: true, at: a, s: m[0] }); } }
    return out.sort((a, b) => a.at - b.at);
  }
  const fdpSay = v => v.big ? v.s : v.form === 'pct' ? `${v.n}%` : v.form === 'dec' || v.form === 'mix' || v.form === 'sq' || v.form === 'oo' || v.form === 'col' ? v.s : fdpName(v.n, v.d);
  const fdpBigLab = v => +v.s === 1 ? `${v.s}: 1 whole` : `${v.s}: more than 1 whole`;
  const fdpParts = d => [2, 4, 5, 20, 25, 50].includes(d) ? d : 0;
  // a hundred square: the first h squares shaded down the columns (o.parts: lines for 2, 4, 5, 20, 25 or 50 equal parts, shaded part by part);
  // o.h2: more squares in a second color; o.unit: one column and one square ringed, with their names (o.short: no third line, when the key is the unit fact);
  // o.q: a ? beside the square, pointing at the white part (it never covers a square); o.c: cell size (24)
  function fdpSq(h, o) {
    o = o || {}; const c = o.c || 24, x0 = 20, y0 = 20, S = c * 10, d = o.parts || 0, W = S + 40 + (o.unit ? 250 : 0) + (o.q ? 80 : 0), H = S + 40;
    const cell = k => { if (d === 4) { const q = Math.floor(k / 25), r = k % 25; return [(q % 2) * 5 + Math.floor(r / 5), Math.floor(q / 2) * 5 + r % 5]; }
      if (d === 25) { const q = Math.floor(k / 4), r = k % 4; return [(q % 5) * 2 + Math.floor(r / 2), Math.floor(q / 5) * 2 + r % 2]; }
      return [Math.floor(k / 10), k % 10]; };
    const on = Array(100).fill(0); for (let k = 0; k < Math.min(100, h); k++) { const [i, j] = cell(k); on[i * 10 + j] = 1; }
    if (o.h2) for (let k = h; k < Math.min(100, h + o.h2); k++) { const [i, j] = cell(k); on[i * 10 + j] = 2; }
    let s = '';
    for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) { const f = on[i * 10 + j];
      s += `<rect x="${x0 + i * c}" y="${y0 + j * c}" width="${c}" height="${c}" fill="${f === 1 ? '#7FB2E5' : f === 2 ? '#F6C64F' : '#fff'}" stroke="#9AA4B2" stroke-width="1"/>`; }
    const V = (i, w) => `<line x1="${x0 + i * c}" x2="${x0 + i * c}" y1="${y0}" y2="${y0 + S}" stroke="${INK}" stroke-width="${w}"/>`, Hl = (j, w, a, b) => `<line x1="${x0 + (a || 0) * c}" x2="${x0 + (b == null ? 10 : b) * c}" y1="${y0 + j * c}" y2="${y0 + j * c}" stroke="${INK}" stroke-width="${w}"/>`;
    for (let i = 1; i < 10; i++) s += V(i, 1.4);
    if (d === 2 || d === 4) s += V(5, 4.5);
    if (d === 4) s += Hl(5, 4.5);
    if (d === 5) for (let i = 2; i < 10; i += 2) s += V(i, 4.5);
    if (d === 20) for (let i = 1; i < 10; i++) s += V(i, 3.2) + Hl(5, 3.2);
    if (d === 25) for (let i = 2; i < 10; i += 2) s += V(i, 3.2) + Hl(i, 3.2);
    if (d === 50) for (let j = 2; j < 10; j += 2) s += Hl(j, 3);
    if (d === 50) for (let i = 1; i < 10; i++) s += V(i, 3);
    s += `<rect x="${x0}" y="${y0}" width="${S}" height="${S}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    if (o.unit) { const cx = x0 + 9 * c, ux = x0 + S + 24;
      s += `<rect x="${cx - 2}" y="${y0 - 2}" width="${c + 4}" height="${S + 4}" fill="none" stroke="${GOLD}" stroke-width="4"/>` + `<rect x="${x0 - 3}" y="${y0 + 9 * c - 3}" width="${c + 6}" height="${c + 6}" fill="none" stroke="${RED}" stroke-width="4"/>`;
      const U = o.short ? ['1 column', '= 1 tenth', '', '1 square', '= 1 hundredth', ''] : o.unit === 'pct' ? ['1 column', '= 1 tenth', '= 10%', '1 square', '= 1 hundredth', '= 1%'] : ['1 column', '= 1 tenth', '= 10 hundredths', '1 square', '= 1 hundredth', ''];
      U.forEach((u, k) => { if (u) s += txt(ux, y0 + 40 + k * 30 + (k > 2 ? 30 : 0), u, { size: 22, anchor: 'start', fill: k > 2 ? RED : '#6E4300' }); }); }
    if (o.q) { const qx = x0 + S + 50, qy = y0 + S - 30, tx = x0 + S - c / 2, ty = y0 + S - c / 2;
      s += `<line x1="${qx - 26}" y1="${qy}" x2="${tx + 4}" y2="${ty}" stroke="${GOLD}" stroke-width="3"/><circle cx="${tx}" cy="${ty}" r="4" fill="${GOLD}"/>`
        + `<circle cx="${qx}" cy="${qy}" r="26" fill="#fff" stroke="${GOLD}" stroke-width="3"/>` + txt(qx, qy + 2, '?', { size: 30, fill: '#6E4300' }); }
    return svg(W, H, s);
  }
  // a bar of 10 equal parts, the first n shaded (o.n2 more in a second color); o.lab: a label in each part; o.parts: 2 or 5 equal parts drawn thick; o.q: ? under the white parts
  function fdpBar(n, o) {
    o = o || {}; const pw = 56, x0 = 20, y0 = 36, W = pw * 10 + 40; let s = '';
    for (let k = 0; k < 10; k++) { const f = k < n ? '#7FB2E5' : o.n2 && k < n + o.n2 ? '#F6C64F' : '#fff';
      s += `<rect x="${x0 + k * pw}" y="${y0}" width="${pw}" height="70" fill="${f}" stroke="${INK}" stroke-width="2.4"/>`;
      if (o.lab) s += txt(x0 + k * pw + pw / 2, y0 + 35, o.lab, { size: o.lab.length > 3 ? 13 : 18, w: 600 }); }
    if (o.parts) for (let k = 10 / o.parts; k < 10; k += 10 / o.parts) s += `<line x1="${x0 + k * pw}" x2="${x0 + k * pw}" y1="${y0 - 6}" y2="${y0 + 76}" stroke="${INK}" stroke-width="5"/>`;
    s += `<rect x="${x0}" y="${y0}" width="${pw * 10}" height="70" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    s += `<path d="M${x0} ${y0 - 16}H${x0 + pw * 5 - 46}M${x0 + pw * 5 + 46} ${y0 - 16}H${x0 + pw * 10}M${x0} ${y0 - 24}V${y0 - 8}M${x0 + pw * 10} ${y0 - 24}V${y0 - 8}" stroke="${INK}" stroke-width="2.4"/>` + txt(x0 + pw * 5, y0 - 16, o.whole || '1 whole', { size: 18, w: 600 });
    if (o.q) s += txt(x0 + (n + (o.n2 || 0) + 10) / 2 * pw, y0 + 100, '?', { size: 28, fill: '#6E4300' });
    return svg(W, o.q ? 156 : 126, s);
  }
  // two small hundred squares side by side, each with its name under it (do they match?); a number of 1 or more is drawn as a full square and "more"
  function fdpPair(a, b) {
    const one = (v, x) => { const c = 15, hh = v.big ? 100 : v.h; let s = ''; const prt = v.big ? 0 : fdpParts(v.d);
      for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) { const k = i * 10 + j; s += `<rect x="${x + i * c}" y="${14 + j * c}" width="${c}" height="${c}" fill="${k < hh ? '#7FB2E5' : '#fff'}" stroke="#9AA4B2" stroke-width="0.8"/>`; }
      for (let i = 1; i < 10; i++) s += `<line x1="${x + i * c}" x2="${x + i * c}" y1="14" y2="${14 + 10 * c}" stroke="${INK}" stroke-width="1.2"/>`;
      if (prt === 2 || prt === 5) for (let i = 10 / prt; i < 10; i += 10 / prt) s += `<line x1="${x + i * c}" x2="${x + i * c}" y1="14" y2="${14 + 10 * c}" stroke="${INK}" stroke-width="3.5"/>`;
      return s + `<rect x="${x}" y="14" width="${10 * c}" height="${10 * c}" fill="none" stroke="${INK}" stroke-width="3"/>` + txt(x + 5 * c, 14 + 10 * c + 26, v.big ? fdpBigLab(v) : fdpSay(v), { size: v.big ? 17 : 22 }); };
    const fixA = a.d === 4 ? Object.assign({}, a) : a;
    return svg(420, 220, one(fixA, 30) + one(b, 240));
  }
  // the card's 2 bars the same length: the top one 1 whole with 0.1 in each part, the bottom one 100% (no percent is written in a part)
  function fdpBars2() {
    const pw = 52, x0 = 20, W = pw * 10 + 40; let s = '';
    [[40, '0.1'], [150, '']].forEach(([y, lab]) => { for (let k = 0; k < 10; k++) { s += `<rect x="${x0 + k * pw}" y="${y}" width="${pw}" height="56" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`; if (lab) s += txt(x0 + k * pw + pw / 2, y + 30, lab, { size: 18, w: 600 }); }
      s += `<rect x="${x0}" y="${y}" width="${pw * 10}" height="56" fill="none" stroke="${INK}" stroke-width="3.5"/>`; });
    s += txt(x0 + pw * 5, 26, '1 whole', { size: 18, w: 600 }) + txt(x0 + pw * 5, 236, '100%', { size: 20, w: 700 });
    return svg(W, 250, s);
  }
  // one amount on a small hundred square, its name under it (a choice: the given amount is drawn once, in its own step)
  function fdpOne(v) {
    const c = 15; let s = ''; const hh = v.big ? 100 : v.h, prt = v.big ? 0 : fdpParts(v.d), x = 30;
    for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) { const k = i * 10 + j; s += `<rect x="${x + i * c}" y="${14 + j * c}" width="${c}" height="${c}" fill="${k < hh ? '#7FB2E5' : '#fff'}" stroke="#9AA4B2" stroke-width="0.8"/>`; }
    for (let i = 1; i < 10; i++) s += `<line x1="${x + i * c}" x2="${x + i * c}" y1="14" y2="${14 + 10 * c}" stroke="${INK}" stroke-width="1.2"/>`;
    if (prt === 2 || prt === 5) for (let i = 10 / prt; i < 10; i += 10 / prt) s += `<line x1="${x + i * c}" x2="${x + i * c}" y1="14" y2="${14 + 10 * c}" stroke="${INK}" stroke-width="3.5"/>`;
    s += `<rect x="${x}" y="14" width="${10 * c}" height="${10 * c}" fill="none" stroke="${INK}" stroke-width="3"/>` + txt(x + 5 * c, 14 + 10 * c + 26, v.big ? fdpBigLab(v) : fdpSay(v), { size: v.big ? 17 : 22 });
    return svg(v.big ? 260 : 210, 220, s);
  }
  // up to 3 amounts side by side, each shaded on a small hundred square (o(v).parts: equal parts drawn) or a small bar of 10, its name under it
  function fdpRow(vals, o) {
    const c = 16, S = c * 10, gap = 74, W = vals.length * S + (vals.length - 1) * gap + 40; let s = '';
    vals.forEach((v, n) => { const x = 20 + n * (S + gap), q = o(v);
      if (q.bar) { const pw = S / 10; for (let k = 0; k < 10; k++) s += `<rect x="${x + k * pw}" y="60" width="${pw}" height="40" fill="${k < v.h / 10 ? '#7FB2E5' : '#fff'}" stroke="${INK}" stroke-width="1.6"/>`;
        if (q.parts) for (let k = 10 / q.parts; k < 10; k += 10 / q.parts) s += `<line x1="${x + k * pw}" x2="${x + k * pw}" y1="56" y2="104" stroke="${INK}" stroke-width="4"/>`;
        s += `<rect x="${x}" y="60" width="${S}" height="40" fill="none" stroke="${INK}" stroke-width="3"/>`; }
      else { const sq = fdpSq(v.h, { parts: q.parts }), inner = sq.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
        s += `<g transform="translate(${x - 20 * c / 24} ${14 - 20 * c / 24}) scale(${c / 24})">${inner}</g>`; }
      s += txt(x + S / 2, 14 + S + 26, fdpSay(v), { size: 22 }); });
    return svg(W, S + 66, s);
  }
  // what the card's own picture is: {sq: hundred squares, sh: shaded cells in them, bar: parts in its bars, bars: how many bars, counters (0.1 / 0.01 place value counters), frame (ten frames)}
  function fdpCard(el) {
    const out = { sq: 0, sh: 0, bar: 0, bars: 0, counters: false, c01: false, c1: false, frame: false };
    if (!el || !el.querySelectorAll) return out;
    const svs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest('svg')) && !x.closest('.answer, button, .pm, .ps-btn, .fbb'));
    const n = {}, sh = {}; let circ = 0; const tx = [];
    svs.forEach(v => { v.querySelectorAll('rect').forEach(r => { const w = Math.round(+r.getAttribute('width')), h = Math.round(+r.getAttribute('height')), f = String(r.getAttribute('fill') || '').toLowerCase();
      if (!(w > 4 && h > 4)) return; const k = `${w}x${h}`; n[k] = (n[k] || 0) + 1; if (!/^(#fff|#ffffff|white|none|)$/.test(f)) sh[k] = (sh[k] || 0) + 1; });
      circ += v.querySelectorAll('circle').length; v.querySelectorAll('text').forEach(t => tx.push(String(t.textContent || '').trim())); });
    const ks = Object.keys(n).sort((a, b) => n[b] - n[a]);
    const g = ks.find(k => n[k] >= 100 && n[k] % 100 === 0 && k.split('x')[0] === k.split('x')[1]);
    if (g) { out.sq = n[g] / 100; out.sh = sh[g] || 0; return out; }
    out.counters = circ > 0 && tx.some(t => /^0\.0?1$/.test(t)); out.c01 = tx.includes('0.01'); out.c1 = out.counters && tx.includes('1');
    if (out.counters) return out;
    const b = ks.find(k => [4, 5, 10, 20].includes(n[k]));
    if (b) { const [w, h] = b.split('x').map(Number); out.frame = n[b] % 10 === 0 && w === h && circ > 0; if (!out.frame) { out.bars = n[b] === 20 ? 2 : 1; out.bar = n[b] / out.bars; } }
    return out;
  }
  T.push({ id: 'fraction-decimal-percent', match(t, ctx) {
    ctx = ctx || {};
    const L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase();
    if (!/^G[345]$/.test(G)) return null;
    const HD = /^(Fractions and decimals|Fractions, decimals and percent(?:age)?s|Fractions|Decimals|Percentages?|Percents?)\s*(?=[A-Z0-9★])/;
    const core = FDP_CORE.test(L), warm = /^(Fractions and decimals|Fractions, decimals|Decimals|Percentages?|Percents?)\s*(?=[A-Z0-9])/.test(t);
    if (!core && !warm) return null;
    const w = t.replace(HD, '').replace(/^[^\w.]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    // the unit facts: how many tenths (hundredths) make 1 whole, 10 tenths = ? whole, 1 whole = ? hundredths
    const uf = /^how many (tenths|hundredths) make 1 whole\?$/i.exec(w) || /^1 whole = (tenths|hundredths)$/i.exec(w), uw = /^(10 tenths|100 hundredths) = whole$/i.exec(w);
    if (uf || uw) { const ten = /tenth/i.test((uf || uw)[1]);
      const st = uw ? { text: ten ? 'Draw a bar of 10 equal parts. Shade all 10 tenths. How many wholes is that?' : 'Take a hundred square. Shade all 100 hundredths. How many wholes is that?', pic: ten ? () => fdpBar(10, {}) : () => fdpSq(100, {}) }
        : { text: ten ? 'Draw a bar of 10 equal parts. It is 1 whole. Each part is 1 tenth. Count the parts.' : 'Take a hundred square. It is 1 whole. Each small square is 1 hundredth. Count the columns in 10s.', pic: ten ? () => fdpBar(0, { lab: '1 tenth' }) : () => fdpSq(0, {}) };
      return { type: 'fraction-decimal-percent', kind: 'unit', make: [], see: ctx.mode === 'quick' ? [st] : [st, { text: uw ? 'So write the number of wholes.' : `So write how many ${ten ? 'tenths' : 'hundredths'} make 1 whole.` }] }; }
    // other types: number lines, ordering and comparing, place value, money, measures, thousandths, mixed numbers, stories, simplifying
    if (/number line|\bline\b|intervals?|arrow|(?<!not in )order|smallest|greatest|largest|larger|smaller|greater|less than|more than|more or less|[<>]|place value|partition|\bQR\b|riyals?|dirhams?|\bdh\b|\bm\b|\bcm\b|\bkm\b|\bkg\b|\bm?l\b|ribbon|string|seats|students|class|cake|scored|spends?|buys?|how many more(?! to fill the ten frame)|who shades|thousandths?|0\.\d{3}|\d\.\d{3}|1,000|\b\d{4}\b|count (in|on|back)|comes next|what number|÷|×(?! number)|\d\s*-\s*\d|−(?= ?\d)(?<!100% −)|tenths of(?! the (?:bar|hundred square|square|strip)\b)|pie|chart|table|division|divide|(?<!out |complement )\bof \d+\b(?! (?:equal |small )?(?:parts|squares))|(?<!because the )denominator is|always|simplif|simplest|mixed number|(?<!\/)\b\d+ \d+\/\d+|each (hundred square|bar) is 1 whole|ways to make|half part|means \d+ out of|thinks of|hundreds\b|thirds?\b|sixths?|sevenths?|eighths?|ninths?|twelfths?|\bof the (?!bar\b|whole\b|square\b|strip\b|hundred\b)[a-z]+ (are|is)\b|straws|pencils|flowers|gives|= ?whole\b|missing part|(?<!says\b.{0,60})because|\bones\b|\b\d+ and \d+ (tenths?|hundredths?)|\b(?!10\b|100\b)\d+ equal parts|make 1 whole\?|\b\d+ (?:out )?of (?!10\b|100\b)\d+\b/i.test(w)) return null;
    if (/(?<![\d.])[1-9]\.\d/.test(w) && !/\bor\b[^?]*\?$|\b[a-d]\)|circle (all|one|it)/i.test(w)) return null;
    const cm = ((ctx.card || {}).make || []).join(' '), cs = ((ctx.card || {}).see || []).join(' ');
    const pct = /percent|%/i.test(w), quick = ctx.mode === 'quick', who = (/\b([A-Z][a-z]+) says\b/.exec(w) || [])[1];
    const objs = G === 'G3' || /hundred square|strip|fold|shade|colou?r|cover|counters?|beads?|\bbar\b|grid|squares?|cubes/i.test(cm);
    const beads = /beads?|rekenrek/i.test(w);
    const hun = /hundred square|hundredths?|\/ ?100\b|%|percent|0\.\d\d|small squares?|beads?/i.test(w) || /hundred square|small squares/i.test(cm) && !/strip|\bbar\b|ten frame/i.test(w);
    // what to write: the words first ("as a decimal"), else the empty boxes in the order they come (/100, %, a bare box)
    const tg = [];
    const addT = k => { if (!tg.includes(k)) tg.push(k); };
    for (const m of w.matchAll(/(?:as|to) (?:an? )?(decimals?|percent(?:age)?s?|fractions?|hundredths|tenths)|in words|\s*=\s*(\/ ?100\b|\/ ?10\b|\/ ?\d*|%|hundredths\b|tenths\b)|(?<=[^\d] |^)(%)|=\s*(?=$|=|[A-Z])/gi)) {
      const s = (m[1] || m[2] || m[3] || (m[0].trim() === '=' ? '=' : m[0])).toLowerCase().replace(/\s/g, '');
      if (/^decimal/.test(s) || s === '=') addT('dec'); else if (/^percent|%/.test(s)) addT('pct'); else if (/^fraction|^\/\d?$|^\/[2-9]\d?$/.test(s) && !/\/100|\/10$/.test(s)) addT('frac');
      else if (/hundredths|\/100/.test(s)) addT('hun'); else if (/tenths|\/10/.test(s)) addT('ten'); else if (/words/.test(s)) addT('words'); }
    for (const m of w.matchAll(/how many (hundredths|tenths)|what (fraction|decimal|percent(?:age)?)\b|is how many (hundredths|tenths)|write the (fraction|decimal|percent)s?\b(?! as)/gi)) { const k = (m[1] || m[2] || m[3] || m[4]).toLowerCase(); addT(k === 'hundredths' ? 'hun' : k === 'tenths' ? 'ten' : k === 'fraction' ? 'frac' : k === 'decimal' ? 'dec' : 'pct'); }
    if (/\b(3|three) ways\b/i.test(w)) (pct ? ['frac', 'dec', 'pct'] : ['ten', 'frac', 'dec']).forEach(addT);
    if (tg.includes('hun') && tg.includes('frac')) tg.splice(tg.indexOf('frac'), 1);
    const RK = { words: 0, ten: 1, hun: 1, frac: 2, dec: 3, pct: 4 };
    tg.sort((a, b) => RK[a] - RK[b]);
    const TN = { dec: 'a decimal', pct: 'a percent', frac: 'a fraction', hun: 'hundredths', ten: 'tenths', words: 'words' };
    const list = a => a.length === 1 ? a[0] : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
    const asList = a => !a.length ? '' : a.includes('words') ? list(a.map(k => k === 'words' ? 'in words' : `as ${TN[k]}`)) : `as ${list(a.map(k => TN[k]))}`, writeAs = asList(tg);
    const sqPic = (h, o) => () => fdpSq(h, o);
    const make = [], see = []; let kind = '', qText = null;
    const cardPic = cmCardPic(ctx.el), CK = fdpCard(ctx.el);
    const whos = [...new Set([...w.matchAll(/\b([A-Z][a-z]+) says\b/g)].map(m => m[1]))];
    // the amounts: drop a unit fact ("Each part is 1 tenth"), keep the given ones (each one before an empty box, after "Write", "Change", "Shade")
    if (fdpVals(w).some(v => v.bad)) return null;
    const all = fdpVals(w).filter(v => !/\b(each|every) [a-z ]{0,25}\bis\s*$/i.test(w.slice(0, v.at)));
    const ends = all.map(v => v.at + v.s.length);
    const rawEnd = v => { const m = w.slice(v.at).match(/^(\d+ tenths? and \d+ hundredths?|\d+ (?:small )?squares(?: are)? shaded|\d+ out of 100|\d+ full columns?|\d+\/\d+|\d+ \w+|\d+\s?%|0\.\d+)/i); return v.at + (m ? m[0].length : v.s.length); };
    const given = all.filter((v, i) => { const e = rawEnd(v), nx = all[i + 1], rest = w.slice(e, nx ? nx.at : w.length), before = w.slice(i ? rawEnd(all[i - 1]) : 0, v.at);
      if (/^\s*=\s*(\/|%|=|$|[A-Za-z])/.test(rest) && !/^\s*=\s*(1 whole|1\b)/.test(rest)) return true;
      if (/^\s*=\s*$/.test(rest) && nx && /^\s*=/.test(w.slice(rawEnd(nx)))) return true;
      if (/=\s*$/.test(before) && !/^\s*=\s*$/.test(before) && i) return true;
      return /^(sq|oo|col)$/.test(v.form) || /\b(write|change|shade|colou?r)\s+$/i.test(before); });
    if (!given.length) all.forEach(v => { if (/^\s+(is|are) shaded\b/i.test(w.slice(rawEnd(v)))) given.push(v); });
    void ends;
    // the key is the unit fact itself (1 tenth, 0.1, 10%, 1 hundredth, 0.01, 1%): then no step and no picture label says "1 tenth = 10%" or "= 10 hundredths"
    const unitKey = all.some(v => v.h === 10 || v.h === 1);
    const unitStep = { text: unitKey ? '1 column is 1 tenth. 1 small square is 1 hundredth.' : pct ? '1 column is 1 tenth, or 10%. 1 small square is 1 hundredth, or 1%.' : '1 column is 1 tenth. It is 10 hundredths. 1 small square is 1 hundredth.', pic: sqPic(0, { unit: pct ? 'pct' : 'dec', short: unitKey }) };
    const countStep = { text: 'Count the shaded columns in 10s. Then count the small squares in 1s.' };
    const isWhole = /\+\s*=\s*1\b|^\s*\+|\+ ?[\d.\/]+ ?= ?1\b(?![\d.\/])|\+ ?\/ ?\d+ ?= ?1\b|fills? the whole|make 1 whole|complement|not shaded|left\b.*right\b/i.test(w);
    const isTF = /\btrue\b|\bfalse\b|\bsays?\b|who is correct|\bagree\b|is .{1,30} (right|correct)\?|^is \S.{0,30} equal to/i.test(w);
    const cmpC = /complement of (0\.\d{1,2}) to 1\? Circle/i.exec(w);
    if (cmpC) {   // which choice is the complement: shade the amount, the white part is the complement, check each choice against it
      const A = fdpVals(cmpC[1])[0], ch = fdpVals(w.slice(cmpC.index + cmpC[0].length), { big: true });
      if (!A || ch.length < 2 || ch.length > 4) return null;
      kind = 'whole';
      if (objs && !quick) make.push({ text: 'Take a hundred square. It is 1 whole.', pic: sqPic(0, {}) });
      see.push({ text: `Shade ${fdpSay(A)} on a hundred square. The white part is the complement.`, pic: sqPic(A.h, { q: true }) });
      see.push({ text: 'Count the white squares: full columns in 10s, then small squares in 1s.' });
      ch.forEach(v => see.push({ text: v.big ? `${v.s} is ${+v.s === 1 ? '1 whole' : `${v.s} wholes`}. Is it the same as the white part?` : `${fdpSay(v)}: shade it. Is it the same as the white part?`, pic: () => fdpOne(v) }));
      see.push({ text: 'So circle the one that matches the white part.' });
    } else if (isWhole) {   // the missing part to 1 whole
      const segs = w.split(/=\s*1\b(?![\d\/]|\.\d)(?: whole)?/).slice(0, -1).filter(s => /\+/.test(s));
      const eqs = segs.map(s => s.replace(/^.*[.:?!”]\s+(?=\S)/, '')).map(s => ({ s, v: fdpVals(s).filter(v => !/\b(each|every) [a-z ]{0,25}\bis\s*$/i.test(s.slice(0, v.at))) }))
        .filter(e => /\+\s*$|^\s*\+|\+\s*\+|^[^+]*\+[^\d\/]*$|\+\s*\/\s*\d+\s*$|^\s*\/\s*\d+\s*\+/.test(e.s.trim() + ' ') && e.v.length && e.v.length <= 2);
      const claim = isTF ? fdpVals((/[“"]([^”"]+)[”"]/.exec(w) || [, w.split(/\?/)[0]])[1]) : [];
      if (isTF && claim.length !== 2) return null;
      const shOne = all.length === 1 && /^(shade|color)\b/i.test(w);
      if (!eqs.length) {   // the card's picture: how much is shaded, how much is not (or the beads on the left and on the right)
        const sub100 = /100% − \d+ ?%/.test(w) && CK.sq > 0;
        if (!sub100 && (!/shaded|beads?|left/i.test(w) || !cardPic || all.some(v => !/\beach\b/i.test(w.slice(Math.max(0, v.at - 30), v.at)) && !/\b(sq|col)\b/.test(v.form)))) { if (!(all.length === 1 && /sq|oo/.test(all[0].form) || shOne)) return null; }
        const g1 = all.length === 1 && /sq|oo/.test(all[0].form) || shOne ? all[0] : null;
        kind = 'whole-read'; const tenB = !sub100 && (!hun || /each (column|row) is 1 tenth/i.test(w)), rowT = /each row is 1 tenth/i.test(w);
        if (g1) {
          if (objs && !quick) make.push({ text: `Take a hundred square. Shade ${g1.h} small squares.`, pic: sqPic(0, {}) });
          see.push({ text: `Shade ${g1.h} squares on a hundred square. They are ${g1.h} out of 100.`, pic: sqPic(g1.h, { q: true }) });
          see.push({ text: 'Count the white squares: full columns in 10s, then small squares in 1s.' });
          see.push({ text: `So write the shaded part and the white part ${writeAs || 'as hundredths'}. They make 1 whole.` });
        } else if (beads) {
          if (objs && !quick) make.push({ text: 'Use a string of 100 beads. Push the same beads to the left as the card.' });
          see.push({ text: 'Look at the beads on the card. 100 beads are 1 whole.', pic: cardPic });
          see.push({ text: rowT ? 'Each row of 10 beads is 1 tenth. Count the rows on the left.' : 'Each bead is 1 hundredth. Count the beads on the left: rows of 10 in 10s, then beads in 1s.' });
          see.push({ text: rowT ? 'Count the rows on the right the same way.' : 'Count the beads on the right the same way.' });
          see.push({ text: 'So write both counts. Left and right make 1 whole.' });
        } else {
          if (objs && !quick) make.push({ text: tenB ? 'Fold a paper square into 10 strips. Shade the same strips as the card.' : 'Take a hundred square. Cover the same squares as the card with counters.' });
          see.push({ text: 'Look at the card. The square is 1 whole.', pic: cardPic });
          if (tenB) see.push({ text: 'Count the shaded strips. Each one is 1 tenth.', pic: () => fdpBar(0, { lab: pct ? '10%' : '1 tenth' }) }); else see.push(unitStep, countStep);
          see.push({ text: tenB ? 'Count the white strips the same way.' : 'Count the white squares the same way.' });
          if (sub100) see.push({ text: 'The square is 100%. 100% take away the shaded part is the white part.' });
          see.push({ text: `So write each count ${writeAs || 'as a decimal'}. Shaded and white make 1 whole.` });
        }
      } else {
        if (eqs.length > 2 || /\b(2|two) ways\b/i.test(w)) return null;
        kind = 'whole';
        const tenB = eqs.every(e => e.v.every(v => v.h % 10 === 0)) && !hun && !pct;
        if (objs && !quick) make.push(tenB ? { text: 'Take 10 counters. Each one is 1 tenth. A tenths strip is 1 whole.', pic: () => fdpBar(0, {}) } : { text: 'Take a hundred square. It is 1 whole.', pic: sqPic(0, {}) });
        eqs.forEach((e, i) => { const h1 = e.v[0].h, h2 = e.v[1] ? e.v[1].h : 0, nm = list(e.v.map(fdpSay)), lead = eqs.length > 1 ? `${nm}: ` : '';
          if (h1 + h2 >= 100) { kind = ''; return; }
          if (objs && !quick) make.push({ text: `${lead}Put counters on ${nm}. Fill the empty ${tenB ? 'parts' : 'squares'} with counters of another color.` });
          void lead;
          if (tenB) see.push({ text: `Draw a bar of 10 parts. Shade ${nm}. Count the white parts: each one is 1 tenth.`, pic: () => fdpBar(h1 / 10, { n2: h2 / 10, q: true }) });
          else see.push({ text: `Shade ${nm} on a hundred square.`, pic: sqPic(h1, { h2, q: true }) }, { text: 'Count the white squares: full columns in 10s, then small squares in 1s.' }); });
        if (!kind) return null;
        if (!tenB) see.push({ text: `${eqs.length > 1 ? 'Each white part is that many hundredths. Write each one' : 'The white part is that many hundredths. Write it'} ${tg.includes('frac') || tg.includes('hun') || eqs.some(e => e.v.some(v => v.form === 'frac')) ? 'as a fraction out of 100' : 'as a decimal'}.` });
        // the card's second line: the same bond to 100 ("75 + = 100"), or the same parts as fractions ("/100 + /100 = 1")
        const b100 = /(?<![\d.\/])(\d{1,2}) \+ = 100\b/.exec(w), fr2 = /(?<![\d\/])\/ ?(100|10) \+ \/ ?\1 = 1\b/.exec(w);
        const b10 = /(?<![\d.\/])(\d) \+ = 10\b/.exec(w);
        if (b10 && tenB) see.push({ text: `${b10[1]} + ? = 10: ${b10[1]} parts are shaded. The white parts are the missing number.` });
        if (b100) see.push({ text: `${b100[1]} + ? = 100: ${b100[1]} small squares are shaded. The white squares are the missing number.` });
        if (fr2) see.push({ text: `Then write the shaded part and the white part as fractions out of ${fr2[1]}.` });
        see.push({ text: isTF ? `So is the white part the same as ${fdpSay(claim[1])}? Then you can say if ${who || 'it'} is right.` : `So the white part is the missing part. The shaded part and the white part make 1 whole.` });
      }
    } else if (isTF || /circle (all|one|it|the)|which (decimal|percent|fraction|is|are|one)|ways to show|equal to|\bor\b[^?]*\?$/i.test(w)) {   // equal or not: one step per item, then one So line
      const qt = /[“"]([^”"]+)[”"]/.exec(w), scope = who && qt ? qt[1] : w;
      const st = [...scope.matchAll(/(?<!\+ ?)(\d+\/\d+|0\.\d+|\d+ ?%|\d+ (?:tenths?|hundredths?|fourths?|halves|half|fifths?|twentieths?))(?: = | is equal to | equal to | is )(\d+\/\d+|0\.\d+|\d+ ?%|\d+ (?:tenths?|hundredths?|fourths?|halves|half|fifths?|twentieths?))(?! ?[+\/\d])/g)]
        .map(m => [fdpVals(m[1])[0], fdpVals(m[2])[0]]);
      const nTF = (w.match(/true\s*false/gi) || []).length;
      // a chain "40/100 = 0.40 = 0.4" with one True / False: check each = in turn
      const AM = '(\\d+\\/\\d+|0\\.\\d+|\\d+ ?%)', ch3 = new RegExp(`${AM} = ${AM} = ${AM}(?! ?[+\\/\\d])`).exec(scope);
      const chain = !!(ch3 && nTF === 1 && st.length === 1);
      if (chain) st.splice(0, 1, [fdpVals(ch3[1])[0], fdpVals(ch3[2])[0]], [fdpVals(ch3[2])[0], fdpVals(ch3[3])[0]]);
      const tgt = /(?:equal to|the same as|ways to show|that equal|equal|which (?:decimal|percent|fraction) is) (\d+\/\d+|\d+ (?:tenths?|hundredths?|fourths?|halves|half|fifths?)|0\.\d+|\d+ ?%)/i.exec(w) || /^(\d+\/\d+|\d+ \w+) as an? (?:decimal|fraction|percent)\w*:/i.exec(w) || /equal to the fraction[.?] Circle it\. (\d+\/\d+)/i.exec(w);
      if (st.length && st.every(p => p[0] && p[1]) && st.length <= 3 && (!nTF || nTF === st.length || chain) && isTF) {
        kind = 'check';
        if (objs && !quick) make.push({ text: `Take a hundred square for each side of the =. Shade each amount on its own square.` });
        st.forEach(([a, b]) => see.push({ text: `${fdpSay(a)} = ${fdpSay(b)}? Shade both. Do they match?`, pic: () => fdpPair(a, b) }));
        see.push({ text: chain ? 'So circle True only when all the shading matches. Else circle False.' : st.length > 1 ? 'So circle True when the shading matches, and False when it does not.' : who ? `So the same shading means ${who} is right. Different shading means ${who} is not.` : 'So the same shading means true. Different shading means false.' });
      } else if (tgt && !isTF) {
        const T0 = fdpVals(tgt[1])[0]; if (!T0) return null;
        const ch = fdpVals(w.slice(tgt.index + tgt[0].length), { big: true });
        if (ch.length < 2 || ch.length > 5) return null;
        kind = 'check'; const p0 = { text: `Shade ${fdpSay(T0)} on a hundred square.`, pic: sqPic(T0.h, { parts: fdpParts(T0.d) }) };
        qText = { text: `Shade ${fdpSay(T0)} on a hundred square. Shade each choice too. Which one matches?`, pic: p0.pic };
        if (objs && !quick) make.push(p0); else see.push(p0);
        const wh = v => +v.s === 1 ? `${v.s} is 1 whole: the full square.` : Number.isInteger(+v.s) ? `${v.s} is ${+v.s} wholes. It is more than 1 square.` : `${v.s} is more than 1 whole. It is more than 1 square.`;
        ch.forEach(v => see.push({ text: v.big ? `${wh(v)} Is it the same as ${fdpSay(T0)}?` : `${fdpSay(v)}: shade it too. Is it the same as ${fdpSay(T0)}?`, pic: () => fdpOne(v) }));
        see.push({ text: /circle all|all the|all that/i.test(w) ? 'So circle every one that matches.' : 'So circle the one that matches.' });
      } else if (isTF && !st.length && cardPic && /shaded|shows/i.test(w)) {
        kind = 'read';   // "Saad says: 6 parts are shaded. That is 6%.": read the card, then check
      } else return null;
    } else if (/^(shade|colou?r)\b/i.test(w)) {   // shade a given amount
      const v = given[0] || all[0]; if (!v || new Set(all.map(u => u.h)).size > 2) return null;
      kind = 'shade'; const Vb = /^colou?r/i.test(w) ? 'Color' : 'Shade', tenB = v.d === 10 && !hun && !/hundred square/i.test(w) && !pct, fr = fdpParts(v.d);
      if (tenB) {
        if (objs && !quick) make.push({ text: 'Fold a paper strip into 10 equal parts. Each part is 1 tenth.', pic: () => fdpBar(0, {}) });
        see.push({ text: `Draw a bar of 10 equal parts. ${Vb} ${fdpSay(v)}: 1 part for each tenth.`, pic: () => fdpBar(0, { lab: '1 tenth' }) });
      } else {
        if (objs && !quick) make.push({ text: fr ? `${v.d <= 5 ? 'Fold' : 'Mark'} a hundred square in${v.d <= 5 ? 'to' : ''} ${v.d} equal parts.` : 'Take a hundred square. It is 1 whole: 100 small squares.', pic: sqPic(0, { parts: fr }) });
        if (fr) see.push({ text: `${fdpName(1, v.d)[0].toUpperCase() + fdpName(1, v.d).slice(1)} is 1 of ${v.d} equal parts. Shade ${v.n === 1 ? '1 part' : `${v.n} parts`}.`, pic: sqPic(0, { parts: fr }) });
        else { see.push(unitStep); see.push({ text: v.d === 100 ? `${fdpSay(v)} is ${v.n} out of 100. Shade full columns first, then small squares.` : v.d === 10 ? `Shade ${fdpSay(v)}: 1 column for each tenth.` : `Shade ${fdpSay(v)}: full columns for the tenths, then small squares for the hundredths.` }); }
      }
      see.push({ text: tg.length && /write/i.test(w) ? `So count what you shaded. Write it ${writeAs}.` : `So the shaded part shows ${fdpSay(v)}.` });
    } else if (given.length || all.length === 1 && tg.length) {   // write a given amount another way
      // a worked pair the card fills in ("10/100 = 1/10 30/100 = /10"): only the amounts with an empty box are worked
      const done = v => { const k = all.indexOf(v), nx = all[k + 1]; return !!nx && /^\s*=\s*$/.test(w.slice(rawEnd(v), nx.at)) && !given.includes(nx) && all.length > 2; };
      const items = (given.length ? given : all).filter(v => !done(v)).filter((v, i, a) => !a.slice(0, i).some(u => u.h === v.h));
      if (!items.length || items.length > 3 || !tg.length || /\+/.test(w) || tg.length === 1 && tg[0] === 'dec' && items.every(v => v.form === 'dec')) return null;
      kind = 'convert';
      // "3/10 = / = %": the fraction box before a percent is hundredths
      if (tg.includes('pct') && tg.includes('frac') && items.every(v => [2, 4, 5, 10].includes(v.d) && v.form !== 'pct')) { tg.splice(tg.indexOf('frac'), 1); if (!tg.includes('hun')) tg.unshift('hun'); }
      const nextAt = v => { const k = all.indexOf(v); return all[k + 1] ? all[k + 1].at : w.length; };
      // the one box right after an amount: what that amount is written as
      const ownT = v => { const r = w.slice(rawEnd(v), nextAt(v)); if ((r.match(/=/g) || []).length !== 1) return '';
        return /^\s*=\s*\/\s*100\b/.test(r) ? 'hun' : /^\s*=\s*\/\s*10\b/.test(r) ? 'ten' : /^\s*=\s*\//.test(r) ? 'frac' : /^\s*=\s*%/.test(r) ? 'pct' : /^\s*=\s*hundredths/.test(r) ? 'hun' : /^\s*=\s*tenths/.test(r) ? 'ten' : /^\s*=\s*$/.test(r) ? 'dec' : ''; };
      const multi = items.length > 1, perT = multi && items.every(ownT) && new Set(items.map(ownT)).size > 1;
      const say = fdpSay, cap = x => x[0].toUpperCase() + x.slice(1), shp = v => v.n === 1 ? 'the shaded part' : 'the shaded parts';
      if (CK.bars === 2 && /\bbars\b/i.test(w) && pct) {   // the card's 2 bars the same length: 0.1 in each part on top, 100% below
        if (objs && !quick) make.push({ text: 'Take 2 paper strips the same length. Fold each one into 10 equal parts.' });
        see.push({ text: 'Look at the 2 bars. They are the same length.', pic: () => fdpBars2() });
        see.push({ text: 'The top bar is 1 whole. Each part is 0.1.' });
        see.push({ text: 'The bottom bar is 100%. It has 10 equal parts. How many percent is 1 part?' });
        items.forEach(v => see.push({ text: v.form === 'pct' ? `${v.n}%: count the parts below in 10s up to ${v.n}%. Read the top bar above them.` : `${say(v)}: ${v.h / 10 === 1 ? '1 part' : `${v.h / 10} parts`} of the top bar. Count the same parts below in 10s.` }));
        see.push({ text: `So write ${list(items.map(v => `${say(v)} as ${v.form === 'pct' ? 'a decimal' : 'a percent'}`))}.` });
      } else {
      const toT = tg.includes('ten') && !tg.includes('hun') && !tg.includes('pct') && !tg.includes('dec');
      const tden = [...w.matchAll(/=\s*\/\s*(\d+)\b/g)].map(m => fdpParts(+m[1])).find(Boolean) || 0;
      const isBar = v => (v.d === 10 || tg.includes('ten') && (v.d === 2 || v.d === 5)) && !tg.includes('hun') && !tg.includes('pct') && !hun;
      const tdOf = v => tden && !fdpParts(v.d) && v.d === 100 && v.h % (100 / tden) === 0 ? tden : 0, prt = v => fdpParts(v.d) || tdOf(v);
      const fracOnly = !multi && tg.length === 1 && tg[0] === 'frac' && items[0].form === 'word' && [2, 4, 5].includes(items[0].d);
      const big = { c: 18 };   // each item of a multi-item problem gets its own square, big enough to count
      if (objs && !quick && multi) make.push({ text: `Take a ${items.every(isBar) ? 'paper strip' : 'hundred square'} for each one. Shade ${list(items.map(say))}.`, pic: () => fdpRow(items, v => ({ bar: isBar(v), parts: prt(v) })) });
      items.forEach(v => {
        const fr = fdpParts(v.d), td = tdOf(v), barT = isBar(v), lead = multi ? `${say(v)}: ` : '', one = !multi, t = ownT(v);
        if (barT) {
          const tb = tden && tden !== 10 && v.d === 10 && v.h % (100 / tden) === 0 ? tden : 0, bp = v.d === 10 ? tb : v.d;
          if (objs && !quick && one) make.push({ text: v.d === 10 ? `Fold a paper strip into 10 equal parts. Shade ${say(v)}.` : `Fold a tenths strip into ${v.d} equal parts. Shade ${v.n === 1 ? '1 part' : `${v.n} parts`}.`, pic: () => fdpBar(0, { parts: v.d === 10 ? 0 : bp }) });
          see.push({ text: v.d === 10 ? `Draw a bar of 10 parts. Shade ${say(v)}. Each part is 1 tenth.${toT ? ' Count the shaded parts.' : ''}` : `${lead}A bar of 10 tenths in ${v.d} equal parts. Count the tenths in ${shp(v)}.`, pic: () => fdpBar(v.h / 10, { parts: bp }) });
          if (tb) see.push({ text: `The bar is in ${tb} equal parts. How many of them are shaded?` });
        } else if (td) {
          if (objs && !quick && one) make.push({ text: `Shade ${say(v)} on a hundred square. Fold it into ${td} equal parts.`, pic: sqPic(0, {}) });
          see.push({ text: multi ? `${lead}how many of the ${td} equal parts are shaded?` : `Shade ${say(v)}. The square is in ${td} equal parts. How many parts are shaded?`, pic: sqPic(v.h, Object.assign({ parts: td }, one ? {} : big)) });
        } else {
          if (objs && !quick && one) make.push({ text: fr ? `${v.d <= 5 ? 'Fold' : 'Mark'} a hundred square in${v.d <= 5 ? 'to' : ''} ${v.d} equal parts. Shade ${v.n === 1 ? '1 part' : `${v.n} parts`}.` : `Shade ${say(v)} on a hundred square.`, pic: fr ? sqPic(0, { parts: fr }) : sqPic(0, {}) });
          if (fracOnly) see.push({ text: `${cap(say(v))} ${v.n === 1 ? 'is' : 'are'} ${v.n} of ${v.d} equal parts.`, pic: sqPic(v.h, { parts: fr }) });
          else if (fr) { see.push({ text: `${lead}100 squares in ${v.d} equal parts. How many squares are in each part?`, pic: sqPic(v.h, Object.assign({ parts: fr }, one ? {} : big)) });
            if (/× number|multiplied by/i.test(w)) see.push({ text: 'The squares in each part are the × number. 1 part is that many hundredths.' });
            see.push({ text: `Count the squares in ${shp(v)}.` }); }
          else if (v.d === 100 && t === 'ten') see.push({ text: `${lead}Count the full columns. Each column is 1 tenth.`, pic: one ? sqPic(v.h, { unit: 'dec', short: true }) : sqPic(v.h, big) });
          else see.push({ text: v.d === 10 && !tg.includes('hun') ? `Shade ${say(v)}: 1 column for each tenth. Count the shaded columns.` : `${lead}Count the shaded squares: full columns in 10s, then small squares in 1s.`, pic: one ? sqPic(v.h, { unit: pct ? 'pct' : 'dec', short: unitKey }) : sqPic(v.h, big) });
        }
      });
      const allBar = items.every(isBar);
      const fact = fracOnly ? '' : tden && items.some(tdOf) ? `The square is in ${tden} equal parts. Each part is 1 ${FDP_ONE[tden]}.`
        : allBar ? (toT ? '' : unitKey ? 'Tenths are out of 10.' : 'Tenths are out of 10. 1 tenth = 1/10 = 0.1.')
        : pct ? (unitKey ? 'Percent means out of 100. 1 column is 10 small squares.' : 'Percent means out of 100. 1 tenth = 0.1 = 10%. 1 hundredth = 0.01 = 1%.')
        : (unitKey ? 'Hundredths are out of 100.' : 'Hundredths are out of 100. 1 hundredth = 1/100 = 0.01.');
      if (fact) see.push(multi && items.some(v => !isBar(v) && !prt(v)) ? { text: fact, pic: sqPic(0, { unit: pct ? 'pct' : 'dec', short: unitKey }) } : { text: fact });
      if (fracOnly) see.push({ text: `So write ${items[0].n} over ${items[0].d}.` });
      else if (perT) see.push({ text: `So write ${list(items.map(v => `${say(v)} as ${TN[ownT(v)]}`))}.` });
      else see.push({ text: `So write ${multi ? 'each one' : 'it'} ${asList(tg)}.` });
      }
    } else if (!all.length && cardPic && /shaded|what fraction|what percent|write the (decimal|fraction|number|shaded)|counters show|find the percent|small squares|count the shaded|for each|beads?|how much/i.test(w)) {
      kind = 'read';
    } else return null;
    if (kind === 'read') {   // the card's picture: what is shaded (no count is said or drawn)
      const frame = /ten frame/i.test(w) || CK.frame, ctr = CK.counters && !CK.sq, multiF = frame && /\bA:.*\bB:|for each|frames\b/i.test(w);
      const tenB = CK.sq ? false : CK.bar === 10 ? true : /\bbar\b|\b10 (?:equal )?parts|10-part|strips?\b/i.test(w) && !/hundred square|small squares?/i.test(w) || !hun && /tenths?|10 equal parts|\bbar\b|strip|ten frame|columns?/i.test(w + ' ' + cm + ' ' + cs) && !/hundred square/i.test(cm);
      const eachGiven = /each part is \d+ ?%/i.test(w), eachAsk = !eachGiven && /[Ee]ach part is\s*(%|$|\.|[A-Z])/.test(w), pctBar = tenB && pct && !frame && !ctr;
      if (objs && !quick) make.push({ text: ctr ? 'Take place value counters, like the card.' : tenB ? (frame ? 'Put counters in a ten frame, like the card.' : 'Fold a paper strip into 10 equal parts, like the card. Shade the same parts.') : beads ? 'Use a string of 100 beads. Push the same beads as the card.' : 'Take a hundred square. Cover the same squares as the card with counters.' });
      see.push({ text: ctr ? 'Look at the counters on the card.' : multiF ? 'Look at the card. Each ten frame is 1 whole.' : frame ? 'Look at the ten frame on the card.' : 'Look at the card. The whole is 1.', pic: cardPic });
      if (ctr) see.push({ text: [CK.c1 ? 'Count the 1 counters.' : '', 'Count the 0.1 counters.', CK.c01 ? 'Count the 0.01 counters.' : ''].filter(Boolean).join(' ') });
      else if (frame) see.push({ text: multiF ? 'Each box is 1 tenth. Count the counters in each frame.' : 'The ten frame is 1 whole. Each box is 1 tenth. Count the counters.' });
      else if (pctBar) { if (eachGiven) see.push({ text: 'Each part is 10%. Count in 10s, one count for each shaded part.' });
        else see.push({ text: 'The bar is 100%. It has 10 equal parts. How many percent is 1 part?', pic: () => fdpBar(0, { whole: '100%' }) }, { text: 'Count in 10s, one count for each shaded part.' }); }
      else if (tenB) see.push({ text: eachAsk ? 'Count all the equal parts. Then count the shaded parts.' : '10 equal parts: each part is 1 tenth. Count the shaded parts.', pic: eachAsk ? undefined : () => fdpBar(0, { lab: '1 tenth' }) });
      else if (beads) see.push({ text: 'Each bead is 1 hundredth. Count the beads: rows of 10 in 10s, then beads in 1s.' });
      else see.push(unitStep, /not in order/i.test(w) ? { text: 'The squares are not in columns. Count the shaded squares one by one.' } : quick ? { text: 'Count the shaded columns on the card in 10s. Then count the small squares in 1s.' } : countStep);
      const chk = whos.length ? ` Then check what ${list(whos)} ${whos.length > 1 ? 'say' : 'says'}.` : '';
      see.push({ text: ctr ? (CK.c1 ? `So write the ones, the point, then the tenths${CK.c01 ? ' and the hundredths' : ''}.` : `So write 0 and the point. Then write the tenths${CK.c01 ? ' and the hundredths' : ''}.`) + (tg.includes('words') ? ' Then write it in words.' : '')
        : pctBar ? `So write the percent ${eachAsk ? 'for 1 part and for the shaded parts' : 'for the shaded parts'}.${chk}`
        : multiF ? `So write each count ${writeAs || 'in tenths'}.` : `So write the count ${writeAs || (tenB ? 'in tenths' : 'out of 100')}.${chk}` });
    }
    if (!kind || !see.length) return null;
    if (quick) {
      const keep = see.filter(x => !/^So /.test(x.text) && !/^Look at/.test(x.text)), q = keep.find(x => x.pic) || see.find(x => x.pic);
      if (qText) return { type: 'fraction-decimal-percent', kind, make: [], see: [qText] };
      let txt2 = kind === 'convert' ? (keep.length <= 3 ? keep : [keep[0], keep[keep.length - 1]]) : keep.slice(0, 2);
      if (kind === 'convert' && txt2.length > 2 && txt2.map(x => x.text).join(' ').split(' ').length > 30) txt2 = txt2.slice(0, -1);   // a long quick keeps the counting and drops the fact line
      return { type: 'fraction-decimal-percent', kind, make: [], see: [{ text: [...new Set(txt2.filter(Boolean).map(x => x.text))].join(' '), pic: q && q.pic }] };
    }
    return { type: 'fraction-decimal-percent', kind, make: objs ? make : [], see };
  } });

  /* ---------------------------------------------------------------- API */
  // the problem's own words (no answers, no buttons), as text
  /* ---------------------------------------------------------------- compare-multi-digit: compare and order numbers past 20 and decimals (K-G5)
     "Write <, > or =. 65 25" (one or more pairs), "Compare 4,751 and 4,758", "Circle the greater number", "Which is the
     greatest?", "Order from smallest to greatest", "Circle all the numbers greater than 4,500", True or False / Agree claims
     ("38 > 39", "18 is greater than 81") and "41 is less than / greater than / equal to 38" word choices. The numbers come
     from the words, the card's answer chips (read with a space between them) or the card's own place value charts.
     Numbers up to 20 are compare-small; fractions, negatives, money, measures, expressions, digit puzzles, number lines,
     "between" and stories are left out.
     Make it (K-G3 always, G4-G5 too: Tim's rule, place value counters at any size): K-G2 numbers under 100 with ten rods
     and cubes, else place value counters (1, 10, 100 ... and 0.1, 0.01, 0.001), one number under the other on a place
     value mat; then compare the counters from the biggest place.
     See it: the numbers in a place value chart, one under the other, ones (or decimal points) lined up; the places that are
     the same are grayed with "same" under them and the first place that is different is ringed in gold. One So line.
     No step or picture says which number is greater, the sign, or the order. */
  const CMD_COL = [RED, BLUE, '#2E7D32', '#EF6C00', '#6A1B9A', '#00838F'];
  const CMD_NUM = String.raw`(?<![\d,.])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?![\d,]*\d)`;
  const cmdPl = (k, n) => P10_W[k][n === 1 ? 0 : 1];
  // the problem's text with a space after each answer chip, the Warm-up tag cut off, letter labels kept apart
  function cmdWords(el) {
    if (!el || !el.cloneNode) return '';
    const c = el.cloneNode(true); c.querySelectorAll('.ps-layer, .cpa-pill, .cpa-chips, .answer, .kd, .bar, .badge, button, svg, .pm, style, script, .wtag').forEach(x => x.remove());
    c.querySelectorAll('.sfrac').forEach(f => { f.textContent = ' 1/2 '; });   // any fraction: the problem is left out
    c.querySelectorAll('div, p, br, li, .jbox, .sch, .spick, .frame > span').forEach(x => x.after(' '));
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  // the card's own place value charts (H T O headers over digits; t h th after a decimal point): one number per chart
  function cmdPVRead(el) {
    if (!el || !el.querySelectorAll) return [];
    const HD = { M: 6, HTh: 5, TTh: 4, Th: 3, H: 2, T: 1, O: 0, t: -1, h: -2, th: -3, Millions: 6, 'Hundred thousands': 5, 'Ten thousands': 4, Thousands: 3, Hundreds: 2, Tens: 1, Ones: 0, Tenths: -1, Hundredths: -2, Thousandths: -3 };
    const out = [];
    for (const S of [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')))) {
      const T = [...S.querySelectorAll('text')].map(x => { let dx = 0, dy = 0, p = x.parentElement;
        while (p && p !== S) { const m = /translate\(\s*([-\d.]+)[ ,]+([-\d.]+)?/.exec(p.getAttribute && p.getAttribute('transform') || ''); if (m) { dx += +m[1]; dy += +(m[2] || 0); } p = p.parentElement; }
        return { s: x.textContent.trim(), x: (+x.getAttribute('x') || 0) + dx, y: (+x.getAttribute('y') || 0) + dy }; }).filter(x => x.s);
      if (!T.length || !T.some(x => x.s in HD)) continue;
      if (T.some(x => !(x.s in HD) && !/^\d$/.test(x.s))) return [];   // other words or numbers in the picture: not a plain chart
      const charts = []; let cur = null;
      T.forEach(x => { if (x.s in HD) { if (!cur || cur.h.some(h => h.s === x.s)) charts.push(cur = { h: [], d: [] }); cur.h.push(x); } else if (cur) cur.d.push(x); });
      for (const ch of charts) { const rows = [...new Set(ch.d.map(z => Math.round(z.y)))].sort((a, b) => a - b);   // one number per row of digits
        for (const ry of rows) { const dig = {};
        for (const h of ch.h) { const d = ch.d.find(z => Math.abs(z.x - h.x) < 3 && Math.abs(z.y - ry) < 2 && z.y > h.y); if (d) dig[HD[h.s]] = d.s; }
        const ks = Object.keys(dig).map(Number).sort((a, b) => b - a); if (!ks.length) return [];
        for (let k = ks[0]; k >= ks[ks.length - 1]; k--) if (dig[k] == null) return [];   // a gap: not a number
        let s = ''; ks.forEach(k => { if (k === -1) s += '.'; s += dig[k]; }); if (ks[ks.length - 1] > 0) return [];
        s = s.replace(/^0+(?=\d)/, ''); out.push(s.includes('.') ? s : fmt(+s)); } } }
    return out;
  }
  const cmdV = s => +String(s).replace(/,/g, '');
  // digits by place, and the place range of a list of number strings
  function cmdPlaces(ns) { const ds = ns.map(n => p10Dig(String(n))), ks = ds.flatMap(d => Object.keys(d).map(Number)); return { ds, hi: Math.max(0, ...ks), lo: Math.min(0, ...ks) }; }
  // a place value chart with one row per number. o.mode 'dig' (digits; o.pad: gray 0 in empty decimal places), 'cnt' (place
  // value counters), 'rods' (ten rods and cubes, tens and ones only); o.ring: the place ringed in gold; o.same: places grayed
  // with "same" under them; o.labs: a label left of each row
  function cmdChart(ns, o) {
    o = o || {}; const { ds, hi, lo } = cmdPlaces(ns), cols = []; for (let k = hi; k >= lo; k--) cols.push(k);
    const labs = o.labs || [], LW = labs.some(Boolean) ? Math.max(...labs.map(l => String(l).length)) * 13 + 26 : 14, rods = o.mode === 'rods', cnt = o.mode === 'cnt';
    const base = rods ? 0 : cnt ? 104 : 96, cw = {};
    if (rods) { const mt = Math.max(1, ...ds.map(d => d[1] || 0)); cw[1] = Math.max(110, mt * 16 + 24); cw[0] = 120; }
    else { const CW = Math.min(base, Math.floor((580 - LW) / cols.length)); cols.forEach(k => { cw[k] = CW; }); }
    const xs = {}; let x = LW; cols.forEach(k => { xs[k] = x; x += cw[k]; }); const W = x + 14;
    const per = cnt ? (cols.length >= 4 || cw[cols[0]] < 96 ? 2 : 3) : 0, cr = cnt ? Math.min(cols.length >= 4 ? 16 : 13, Math.floor((cw[cols[0]] - 6) / per / 2) - 2) : 0, cg = 2 * cr + 4;   // 10,000 needs a bigger counter
    const rowH = rods ? 124 : cnt ? Math.max(70, 14 + Math.max(1, ...ds.map(d => Math.max(...cols.map(k => Math.ceil((d[k] || 0) / per))))) * cg) : 66;
    const head = 34, Y0 = o.ring != null ? 14 : 8, H = Y0 + head + ns.length * rowH + (o.same && o.same.length ? 34 : 12);
    let s = '';
    cols.forEach(k => { s += `<rect x="${xs[k]}" y="${Y0}" width="${cw[k]}" height="${head}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(xs[k] + cw[k] / 2, Y0 + head / 2 + 1, rods ? (k ? 'Tens' : 'Ones') : P10_HD[k], { size: 18, fill: P10_COL[k] }); });
    ds.forEach((d, i) => { const y = Y0 + head + i * rowH, col = CMD_COL[i % CMD_COL.length];
      cols.forEach(k => { const same = o.same && o.same.includes(k);
        s += `<rect x="${xs[k]}" y="${y}" width="${cw[k]}" height="${rowH}" fill="${same ? '#EEF1F5' : '#fff'}" stroke="${INK}" stroke-width="2"/>`;
        const v = d[k], cx = xs[k] + cw[k] / 2;
        if (o.mode === 'dig' || !o.mode) { if (v != null) s += txt(cx, y + rowH / 2 + 2, v, { size: 36, w: 800, fill: same ? '#5F6B7A' : col });
          else if (o.pad && k < 0) s += txt(cx, y + rowH / 2 + 2, 0, { size: 36, w: 600, fill: MUTE }); }
        else if (cnt) { const n = v || 0, lab = P10_V(k), fs = Math.max(9, Math.min(lab.length <= 2 ? 13 : lab.length <= 3 ? 12 : 10, Math.floor((2 * cr - 2) / (0.58 * lab.length))));
          for (let j = 0; j < n; j++) { const qx = cx + ((j % per) - (per - 1) / 2) * cg, qy = y + 8 + cr + Math.floor(j / per) * cg;
            s += `<circle cx="${qx}" cy="${qy}" r="${cr}" fill="${P10_COL[k]}" stroke="${INK}" stroke-width="1.2"/>` + txt(qx, qy + 1, lab, { size: fs, fill: '#fff' }); } }
        else if (rods) { const n = v || 0;
          if (k === 1) for (let j = 0; j < n; j++) { const rx = xs[k] + 12 + j * 16; s += `<rect x="${rx}" y="${y + 12}" width="12" height="100" fill="#F2C300" stroke="${INK}" stroke-width="1.6"/>`;
            for (let q = 1; q < 10; q++) s += `<line x1="${rx}" x2="${rx + 12}" y1="${y + 12 + q * 10}" y2="${y + 12 + q * 10}" stroke="${INK}" stroke-width=".8"/>`; }
          else for (let j = 0; j < n; j++) s += `<rect x="${xs[k] + 12 + (j % 5) * 20}" y="${y + rowH - 32 - Math.floor(j / 5) * 20}" width="16" height="16" fill="#F2C300" stroke="${INK}" stroke-width="1.6"/>`; } });
      if (lo < 0 && !rods) s += `<circle cx="${xs[0] + cw[0]}" cy="${y + rowH - 12}" r="5.5" fill="${INK}"/>`;
      if (o.ref && i === 0) s += `<line x1="${LW}" x2="${x}" y1="${y + rowH}" y2="${y + rowH}" stroke="${INK}" stroke-width="5"/>`;   // the number to compare with, set apart
      if (labs[i]) s += txt(LW - 12, y + rowH / 2 + 1, cmNb(String(labs[i])), { size: 20, anchor: 'end', fill: col }); });
    if (o.same) o.same.forEach(k => { s += txt(xs[k] + cw[k] / 2, H - 16, 'same', { size: 16, w: 600, fill: '#5F6B7A' }); });
    if (o.ring != null && xs[o.ring] != null) s += `<rect x="${xs[o.ring] + 3}" y="${Y0 - 8}" width="${cw[o.ring] - 6}" height="${head + ns.length * rowH + 16}" rx="12" fill="none" stroke="${GOLD}" stroke-width="4.5"/>`;
    return svg(W, H, s);
  }
  // the places, from the top, where the numbers' digits are all the same (a missing digit counts as 0 above the ones and
  // in decimals), and the first place where they differ (null: every place is the same)
  function cmdScan(ns) {
    const { ds, hi, lo } = cmdPlaces(ns), same = []; let first = null;
    for (let k = hi; k >= lo; k--) { const v = ds.map(d => d[k] || 0); if (v.every(z => z === v[0])) same.push(k); else { first = k; break; } }
    return { ds, hi, lo, same, first };
  }
  const cmdCap = x => x.charAt(0).toUpperCase() + x.slice(1);
  const cmdList = a => a.length > 1 ? `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}` : a[0];
  T.push({ id: 'compare-multi-digit', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const quick = ctx.mode === 'quick', low = /^(K|G?1)$/.test(G), lowG = /^(K|G?[12])$/.test(G);
    if (/fraction|negative|integer|angle|area|money|time|mass|length|capacit|volume|calculation|number-sentence|scaling|percentage/.test(L) || (!quick && /roman|prime|multiple|factor/.test(L))) return null;   // a compare Warm-up in another lesson is still read
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★<>]*/, '').replace(/^(Place value|Comparing|Compare|Ordering|Order|Decimals|Numbers?|Counting|Number line)(?=[A-Z★])/, '').replace(/^[^\w<>]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    // the card's own hints ("Hundreds: 5 and 5. The same. Tens: 3 and 1. 3 tens is more.") are not part of the problem
    w = w.replace(/\b(?:TTh|Th|H|Tens|Ones|Hundreds|Thousands|Ten thousands|Tenths|Hundredths)(?:, (?:TTh|Th|H))*(?: and (?:TTh|Th|H))?(?::| are the same\.)[^.]*\./g, ' ')
      .replace(/\b(?:The same|All the same)\./g, ' ').replace(/\b\d+ (?:tens?|ones?|hundreds?|thousands?|tenths?|hundredths?) (?:is|are) (?:more|less|greater)\./g, ' ').replace(/\s+/g, ' ').trim();
    // left out: other types and puzzles
    if (/[+×÷]|\d\s*=\s*[\d.,]+\s*=|Circle all(?! the numbers (?:that are )?(?:greater|less|more|smaller) than \d)/.test(w)) return null;   // sums anywhere (also in a reason), chains a = b = c, "greater than half a million"
    if (/\d\s*\/\s*\d|−\s?\d|(?<![\d\w])-\d|[+×÷]|\b(QR|dh|dirhams?|riyals?|cm|mm|m|km|kg|g|mL|L|ml|l|°|minutes?|hours?|seconds?|days?|years?|points?)\b|\$|number line|between|digit|cards?\b|round|estimate|tens?\b|ones?\b|hundreds\b|thousands\b|tenths?\b|hundredths?\b|make the greatest|make the smallest|explain why(?! you)|costs?|longer|shorter|heavier|taller|scored|Film|Car\b|people|children|pages|steps|km|miles|in words|value of|Write a number|and less than|and greater than|make it true/i.test(w.replace(/\b(Explain|because|how you know)\b.*$/i, ''))) return null;
    const NUM = new RegExp(CMD_NUM, 'g'), nums = s => (String(s).replace(/\b[a-dA-D]\)\s*(?:[A-D]:\s*)?/g, ' ').replace(/\b[A-D]:\s*/g, ' ').match(NUM) || []);
    const run = s => { const m = new RegExp(`((?:\\s*${CMD_NUM}\\s*(?:○|□|,(?=\\s))?)+)[\\s,.]*$`).exec(s); return m ? nums(m[1]) : []; };   // the last numbers, in a row at the end
    let kind = null, items = [], sign = '<, > or =', dir = null, claim = null, X = null, choice = '';
    const signM = /Write\s+(<,\s*>\s*or\s*=|<\s*or\s*>|>,\s*<,?\s*or\s*=|>\s*or\s*<)/.exec(w);
    const whichTrue = /Which (?:one )?is true/i.test(w);
    const tfM = whichTrue ? null : /(True or False|True\s*False|\bAgree\b|Disagree|right\?|correct\?|Yes\s*No)/i.exec(w);
    const CL = new RegExp(`(${CMD_NUM})\\s*([<>=])\\s*(${CMD_NUM})`, 'g');
    const cl = new RegExp(CL.source).exec(w) || new RegExp(`(${CMD_NUM}),? is (greater|less|more) than (${CMD_NUM})`).exec(w);
    const wordsM = [...w.matchAll(new RegExp(`(${CMD_NUM})\\s+(?:is\\s+)?less than\\s*(?:is\\s+)?greater than\\s*(?:equal to\\s*)?(${CMD_NUM})`, 'g'))];
    const ordM = /\b(?:Order|Write|Put) (?:the numbers )?(?:in order )?(?:from )?(?:the )?(smallest|greatest|least|largest)(?: number)?(?: to (?:the )?(greatest|smallest|least|largest))?/i.exec(w)
      || /\bOrder (?:the numbers )?in (ascending|descending) order/i.exec(w);
    const inOrd = new RegExp(`^Write ((?:${CMD_NUM},? )+and ${CMD_NUM}) in order\\.\\s*([<>])`).exec(w);   // "Write 49, 45 and 47 in order. < <"
    const allM = new RegExp(`Circle all the numbers (?:that are )?(greater|less|more|smaller) than (${CMD_NUM})\\.?\\s*(.*)$`, 'i').exec(w);
    const oneM = new RegExp(`Which (?:number )?is (greater|less|more|smaller) than (${CMD_NUM})\\?\\s*(.*)$`, 'i').exec(w);
    const pickM = /\b(?:Which|Circle|Write)\b[^.?]*?\b(greater|greatest|less|smaller|smallest|least|biggest|largest|bigger)\b/i.exec(w) || /^(Greatest|Smallest):/.exec(w);
    const cmp = new RegExp(`^(?:Count\\. )?Compare (${CMD_NUM}) and (${CMD_NUM})\\.`).exec(w);
    const pickDir = (word, n) => /greate|bigge|large/i.test(word) ? (n > 2 || /greatest|biggest|largest/i.test(word) ? 'greatest' : 'greater') : (n > 2 || /smallest|least/i.test(word) ? 'smallest' : 'less');
    if (tfM && cl) {
      kind = 'tf'; const a = cl[1], b = cl[3], op = cl[2] === 'greater' || cl[2] === 'more' ? '>' : cl[2] === 'less' ? '<' : cl[2];
      items = [[a, b]]; claim = /^[<>=]$/.test(cl[2]) ? `${a} ${op} ${b}` : `${a} is ${cl[2]} than ${b}`;
      const tf1 = w.search(/True\s*False/);   // more claims, each with its own True / False ("206,000 < 260,000 True False 54,321 > 543,210 True False")
      if (tf1 > cl.index) [...w.slice(tf1).matchAll(CL)].forEach(m => items.push([m[1], m[3]]));
      choice = /\bAgree\b/i.test(w) ? 'Agree or Disagree' : /\bYes\s*No\b/.test(w) ? 'Yes or No' : /True/i.test(w) ? 'True or False' : '';
    } else if (whichTrue) { const cs = [...w.matchAll(CL)]; if (cs.length < 2 || cs.some(m => m[1] !== cs[0][1] || m[3] !== cs[0][3])) return null; kind = 'which'; items = [[cs[0][1], cs[0][3]]]; }
    else if (wordsM.length) { kind = 'words'; items = wordsM.map(m => [m[1], m[2]]); }
    else if (inOrd) { const n = nums(inOrd[1]); if (n.length < 3) return null; kind = 'order'; items = [n]; dir = inOrd[2] === '<' ? 'smallest to greatest' : 'greatest to smallest'; }
    else if (ordM) { const n = run(w.slice(ordM.index + ordM[0].length).replace(/·/g, ' ')); if (n.length < 3) return null; kind = 'order'; items = [n];
      dir = /smallest|least|ascending/i.test(ordM[1]) ? 'smallest to greatest' : 'greatest to smallest'; }
    else if (allM) { const n = nums(allM[3]); if (n.length < 2) return null; kind = 'all'; X = allM[2]; items = [[X].concat(n)]; dir = /greater|more/i.test(allM[1]) ? 'greater' : 'less'; }
    else if (oneM) { const n = nums(oneM[3]); if (n.length < 2) return null; kind = 'one'; X = oneM[2]; items = [[X].concat(n)]; dir = /greater|more/i.test(oneM[1]) ? 'greater' : 'less'; }
    else if (cmp && pickM) { kind = 'pick'; items = [[cmp[1], cmp[2]]]; dir = pickDir(pickM[1], 2); }
    else if (signM || /^(?:Count\. )?(?:Count the digits\. )?Compare\.?\s*(?:Write)?/.test(w) || /Circle the sign/i.test(w)) {
      if (signM) sign = signM[1].replace(/\s+/g, ' ').replace(/,\s*/g, ', ').replace(/^>, <, or =$/, '>, < or =');
      if (/Circle the sign/i.test(w)) sign = '< or >';
      let n = run(w.replace(/○|□/g, ' '));
      if (cmp) n = [cmp[1], cmp[2]];
      if (!n.length && ctx.el) n = cmdPVRead(ctx.el);
      if (n.length < 2 || n.length % 2) return null;
      kind = 'sign'; for (let i = 0; i < n.length; i += 2) items.push([n[i], n[i + 1]]);
    } else if (pickM) {
      let n = nums(w.slice(pickM.index).replace(/\?.*$/, '')); if (n.length < 2) n = nums(w.slice(pickM.index)); if (n.length < 2) n = run(w); if (n.length < 2 && ctx.el) n = cmdPVRead(ctx.el);
      if (n.length < 2) return null; kind = 'pick'; items = [n]; dir = pickDir(pickM[1], n.length);
      choice = /Circle A or B|A or B\b/.test(w) ? 'A or B' : '';
    }
    if (!kind || !items.length) return null;
    const all = items.flat();
    if (all.some(n => !/^\d/.test(n))) return null;
    const dec = all.some(n => n.includes('.'));
    if (dec && !/^G[345]$/.test(G)) return null;
    if (!dec && all.every(n => cmdV(n) <= 20)) return null;   // to 20: compare-small
    if (all.some(n => cmdV(n) >= 10000000) || all.some(n => (n.split('.')[1] || '').length > 3)) return null;
    // the first comparison is modeled; the rest are "the same way"
    const askFirst = /first (?:different )?(?:column|place)|which (?:column|place)/i.test(w);   // the card asks for the first place that is different: never named
    const first = items[0], sc = cmdScan(first), labs = choice === 'A or B' && first.length === 2 ? ['A', 'B'] : [];
    const useRods = lowG && first.every(n => !n.includes('.') && cmdV(n) < 100);
    const pw = k => cmdPl(k, 2), plOf = k => k === 0 && !dec ? 'ones' : pw(k);
    const has = (n, k) => p10Dig(n)[k] != null;
    // the scan in words: "Thousands: 4 and 4, the same. Hundreds: 7 and 7, the same."
    const two = first.length === 2;
    const dlist = k => first.map(n => (p10Dig(n)[k] || 0));
    const sameTxt = sc.same.filter(k => k <= Math.max(...first.map(n => Math.max(...Object.keys(p10Dig(n)).map(Number))))).map((k, i) => `${i ? cmdCap(pw(k)) : `Start at the ${pw(k)}`}: ${cmdList(dlist(k).map(String))}, the same.`).join(' ');
    const none = k => { const miss = first.filter(n => !has(n, k)); return miss.length && k > 0 ? ` ${cmdList(miss)} ${miss.length > 1 ? 'have' : 'has'} no ${pw(k)}.` : ''; };
    const firstTxt = sc.first == null ? '' : (sc.same.length ? `${cmdCap(pw(sc.first))}: ` : `Start at the ${pw(sc.first)}: `) + `${cmdList(dlist(sc.first).map(String))}.${none(sc.first)}`;
    const ask = sc.first == null ? 'Is any place different?' : two ? `Which number has more ${pw(sc.first)}?` : kind === 'order' ? `Where 2 digits are the same, look at the next place.` : `Ring the ${/small|less/.test(dir || '') ? 'smallest' : 'greatest'} digit. Where 2 digits are the same, look at the next place.`;
    const padDec = dec && first.some(n => (n.split('.')[1] || '').length !== Math.max(...first.map(m => (m.split('.')[1] || '').length)));
    const shortDec = padDec ? first.filter(n => (n.split('.')[1] || '').length < Math.max(...first.map(m => (m.split('.')[1] || '').length))) : [];
    const nameList = cmdList(first);
    const chart = (o) => () => cmdChart(first, Object.assign({ mode: 'dig', pad: dec, labs }, o));
    const see = [
      { text: `Write ${nameList} in a place value chart, one under the other. ${dec ? 'Line up the decimal points.' : 'Line up the ones.'}${padDec ? ` ${cmdList(shortDec)} ${shortDec.length > 1 ? 'have' : 'has'} an empty place at the end: write 0.` : ''}`, pic: chart({}) },
      { text: `${sc.first == null ? `Compare from the left: ${cmdList(Array.from({ length: sc.hi - sc.lo + 1 }, (_, j) => pw(sc.hi - j)))}.` : `${sameTxt ? sameTxt + ' ' : ''}${firstTxt}`} ${sc.first == null ? '' : 'Ring the first place that is different.'}`.trim(), pic: chart({ ring: sc.first, same: sc.same }) }];
    const rest = items.slice(1).map(p => kind === 'words' || kind === 'sign' ? `${p[0]} and ${p[1]}` : cmdList(p));
    const restTxt = rest.length ? ` Do ${rest.join(', then ')} the same way.` : '';
    const so = kind === 'sign' ? `So ${sc.first == null ? 'is any place different?' : two ? `which number has more ${pw(sc.first)}?` : ''} Write ${sign}.${restTxt}`
      : kind === 'which' ? `So circle the one that is true.`
      : kind === 'one' ? `So circle the number ${dir} than ${X}.`
      : kind === 'tf' ? `So is "${claim}" right?${choice ? ` Circle ${choice}.` : ''}${items.length > 1 ? ` Do the other${items.length > 2 ? 's' : ''} the same way.` : ''}`
      : kind === 'words' ? `So circle the words that make it true.${restTxt}`
      : kind === 'order' ? `So write the numbers from ${dir}.`
      : kind === 'all' ? `So circle each number ${dir} than ${X}.`
      : `So circle the ${dir} number${choice ? ` (${choice})` : ''}.`;
    see.push({ text: so.replace(/\s+/g, ' ') });
    if (kind !== 'sign' && kind !== 'words' && kind !== 'tf' && kind !== 'which' && !two) see[1].text += ` ${ask}`;
    if ((kind === 'tf' || kind === 'words' || kind === 'which') && sc.first != null) see[1].text += ` ${ask}`;
    if (kind === 'all' || kind === 'one') { see[0].text = `Write ${X} and the other numbers in a place value chart, one under the other. Line up the ${dec ? 'decimal points' : 'ones'}.${padDec ? ' Write 0 in each empty place at the end.' : ''}`; see[1].text = `Compare each number with ${X}, from the left. ${sameTxt ? sameTxt + ' ' : ''}${firstTxt} Where a digit is the same as in ${X}, look at the next place.`; see[0].pic = chart({ ref: true }); see[1].pic = chart({ ref: true, ring: sc.first, same: sc.same }); }
    if (askFirst) { see[1] = { text: 'Compare from the left, one place at a time. Which place is the first one that is different?', pic: chart({}) };
      if (/^So which number has more/.test(see[2].text)) see[2].text = see[2].text.replace(/^So which number has more [a-z ]+\?/, 'So which number is greater?'); }
    if (quick && askFirst) return { type: 'compare-multi-digit', kind, make: [], see: [{ text: `Line up ${nameList} by place. Compare from the left, one place at a time.`, pic: chart({}) }] };
    if (quick) {
      const q = sc.first == null ? `Line up ${nameList} by place. Compare from the left. Is any place different?`
        : `Line up ${nameList} by place. ${sameTxt ? sameTxt + ' ' : ''}${firstTxt} ${two ? `Which has more ${pw(sc.first)}?` : ask}`;
      return { type: 'compare-multi-digit', kind, make: [], see: [{ text: q.replace(/\s+/g, ' '), pic: chart({ ring: sc.first, same: sc.same }) }] };
    }
    // Make it: ten rods and cubes (K-G2, under 100), else place value counters
    const tool = useRods ? 'ten rods and cubes' : dec ? `place value counters (1, ${Array.from({ length: -sc.lo }, (_, j) => P10_V(-1 - j)).join(', ')})` : 'place value counters';
    const mk = o => () => cmdChart(first, Object.assign({ mode: useRods ? 'rods' : 'cnt', labs: first }, o));
    const what = useRods ? (sc.first === 1 ? 'ten rods' : 'cubes') : sc.first == null ? 'counters' : `${pw(sc.first)} counters`;
    const mkN = kind === 'all' || kind === 'one' ? [X, first[1]] : first.length > 4 ? first.slice(0, 4) : first;
    if (kind === 'all' || kind === 'one' || first.length > 4) { const mk2 = o => () => cmdChart(mkN, Object.assign({ mode: useRods ? 'rods' : 'cnt', labs: mkN }, o)), s2 = cmdScan(mkN);
      return { type: 'compare-multi-digit', kind, see, make: [{ text: kind === 'all' || kind === 'one' ? `Make ${X} with ${tool}. Make ${first[1]} under it.` : `Make ${cmdList(mkN)} with ${tool}, one under the other.`, pic: mk2({}) },
        { text: `${s2.first == null ? 'Compare the counters in each place, from the left.' : `Start at the biggest place. Compare the ${useRods ? (s2.first === 1 ? 'ten rods' : 'cubes') : pw(s2.first) + ' counters'}.`} ${kind === 'all' || kind === 'one' ? `Is ${first[1]} ${dir} than ${X}? Then do the next number the same way.` : 'Then do the other numbers the same way.'}`, pic: mk2({ ring: s2.first, same: s2.same }) }] }; }
    const make = [{ text: two ? `Make ${first[0]} with ${tool}. Make ${first[1]} under it.` : `Make each number with ${tool}, one under the other: ${nameList}.`, pic: mk({}) },
      { text: sc.first == null ? `Compare the ${useRods ? 'ten rods, then the cubes' : 'counters in each place, from the left'}. Is any place different?`
        : useRods ? (sc.same.includes(1) ? `Both have ${dlist(1)[0]} ten rods. Compare the cubes. ${two ? 'Which has more cubes?' : 'Which has the most?'}` : `Compare the ten rods first. ${two ? 'Which number has more tens?' : 'Which has the most?'}`)
        : `Start at the biggest place.${sc.same.length ? ` The ${cmdList(sc.same.map(k => pw(k)))} counters are the same.` : ''} Compare the ${what}. ${two ? `Which number has more ${pw(sc.first)}?` : 'Where 2 are the same, look at the next place.'}`,
        pic: mk({ ring: sc.first, same: sc.same }) }];
    if (askFirst) make[1] = { text: `Start at the biggest place. Compare the ${useRods ? 'ten rods, then the cubes' : 'counters one place at a time'}.`, pic: mk({}) };
    if (low && useRods) make[1].text = make[1].text.replace('Compare the ten rods first.', 'Count the ten rods first.');
    return { type: 'compare-multi-digit', kind, make, see };
  } });

  /* ---------------------------------------------------------------- place-value-3-4-digit: 3- to 7-digit place value (G1-G5)
     Kinds: compose ("4 thousands, 3 hundreds, 1 ten and 5 ones. What is the number?", "Huda has 3 tens, 8 ones and 4
     hundreds."), expanded ("Partition 343. 343 = + +", "Write 762 in expanded form.", "738 = 700 + + 8"), standard
     ("8,000 + 200 + 60 + 3 =", "Write the numeral for 40 + 7 + 900.") and value ("What is the 8 in 384 worth?", "Circle the
     value of the 6 in 462.", "In 45,302, what is the 5 worth?"). Numbers from 100 to 9,999,999, whole numbers only; counts of
     10 or more (exchanges), words, pictures with no numbers in the text, digit cards, claims and stories are left out.
     Make it (always open): place value counters on a place value mat (one counter for each 1 of the digit), "No hundreds
     counters: that place is empty." See it: a place value chart; compose and standard: the given counts in their columns, an
     empty place a dashed box to write 0 in; expanded: the digits with an empty box under each digit that is not 0 for its
     value; value: the digit's column ringed. No step or picture gives the answer. */
  const PV_PL = { 'millions?': 6, 'hundred thousands?': 5, 'ten thousands?': 4, 'thousands?': 3, 'hundreds?': 2, 'tens?': 1, 'ones?': 0 };
  const pvPlace = w => { for (const [re, k] of Object.entries(PV_PL)) if (new RegExp(`^${re}$`, 'i').test(w)) return k; return null; };
  // a one-row place value chart: cells {k: digit | '' (dashed box) | null (blank)}; o.under: a dashed box under these places; o.ring
  function pvChart(hi, cells, o) {
    o = o || {}; const cols = []; for (let k = hi; k >= 0; k--) cols.push(k);
    const CW = Math.min(100, Math.floor(560 / cols.length)), X0 = 20, head = 34, rh = 70, Y0 = o.ring != null ? 14 : 8, W = X0 * 2 + cols.length * CW, xk = k => X0 + (hi - k) * CW;
    const H = Y0 + head + rh + (o.under ? 80 : 12); let s = '';
    cols.forEach(k => { const x = xk(k), v = cells[k];
      s += `<rect x="${x}" y="${Y0}" width="${CW}" height="${head}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, Y0 + head / 2 + 1, P10_HD[k], { size: 18, fill: P10_COL[k] });
      s += `<rect x="${x}" y="${Y0 + head}" width="${CW}" height="${rh}" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      if (v === '') s += `<rect x="${x + CW / 2 - 22}" y="${Y0 + head + 9}" width="44" height="52" rx="6" fill="#fff" stroke="${GOLD}" stroke-width="2.6" stroke-dasharray="6 4"/>`;
      else if (v != null) s += txt(x + CW / 2, Y0 + head + rh / 2 + 2, v, { size: 38, w: 800, fill: o.col || INK });
      if (o.under && o.under.includes(k)) { const bw = Math.min(CW - 8, 84); s += `<rect x="${x + CW / 2 - bw / 2}" y="${Y0 + head + rh + 18}" width="${bw}" height="48" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="6 4"/>`; } });
    if (o.ring != null) s += `<rect x="${xk(o.ring) + 3}" y="${Y0 - 8}" width="${CW - 6}" height="${head + rh + 16}" rx="12" fill="none" stroke="${GOLD}" stroke-width="4.5"/>`;
    return svg(W, H, s);
  }
  T.push({ id: 'place-value-3-4-digit', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^G[1-5]$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Place value|Partition(?:ing)?|Numbers?(?: to [\d,]+)?|Expanded form|Value)(?=[A-Z★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    if (/\d\s*\/\s*\d|\d\.\d|−|[×÷]|True|False|Yes\s*No|right\?|correct\?|Agree|Explain|cards?\b|in words|words?\b|Gattegno|number line|round|Circle all|Circle the 2|more than|less than|greater|smaller|fewer|\bQR\b|\bdh\b|riyals?|\b(cm|m|km|kg|g|mL|L)\b|points|candies|beads|dates|crayons|stickers|has \d+ place value counters|hidden|mixed up|not in a chart|Count in|flexib|new ways?|another way|Exchange|Compare the|times\b|one tenth|Which number has/i.test(w) || /flexib/.test(String((window.LESSON || {}).id || '').toLowerCase())) return null;
    const NUM = new RegExp(CMD_NUM, 'g'), nums = s => String(s).match(NUM) || [];
    const ok = n => !/\./.test(n) && cmdV(n) >= 100 && cmdV(n) < 10000000;
    const dig = n => p10Dig(String(n)), hiOf = n => Math.max(...Object.keys(dig(n)).map(Number));
    const pwN = (k, n) => P10_W[k][n === 1 ? 0 : 1];
    const tool = 'place value counters';
    let kind = null, items = [], ord0 = null;
    // value of a digit
    const vM = new RegExp(`(?:value of the|What is the|the) (\\d) (?:in |digit in )(${CMD_NUM})|What is the (\\d) worth in (${CMD_NUM})|In (${CMD_NUM}), what is the (\\d) worth`, 'i').exec(w);
    const vList = new RegExp(`value of the (\\d)\\.\\s*((?:${CMD_NUM}:\\s*)+)$`, 'i').exec(w);
    // compose: counts of places
    const cnts = [...w.matchAll(/\b(\d+) (millions?|hundred thousands?|ten thousands?|thousands?|hundreds?|tens?|ones?)\b/gi)];
    const chains = [...w.matchAll(new RegExp(`(?:${CMD_NUM})(?:\\s*\\+\\s*(?:${CMD_NUM}))+`, 'g'))].map(m => nums(m[0]));
    const exp = new RegExp(`(?:^|\\b(?:Partition|Write)\\s+)(${CMD_NUM})(?: in expanded form)?\\.|(${CMD_NUM}) =((?:\\s*(?:${CMD_NUM})?\\s*\\+)+\\s*(?:${CMD_NUM})?)\\s*$`).exec(w);
    if (vM || vList) {
      kind = 'value';
      if (vList) { const d = vList[1]; nums(vList[2]).forEach(n => items.push([d, n])); }
      else items.push(vM[1] ? [vM[1], vM[2]] : vM[3] ? [vM[3], vM[4]] : [vM[6], vM[5]]);
      if (items.some(([d, n]) => !ok(n) && cmdV(n) < 10) || items.some(([d, n]) => String(n).replace(/,/g, '').split(d).length !== 2)) return null;   // the digit once only
      if (items.some(([d, n]) => cmdV(n) < 100) && !items.some(([d, n]) => cmdV(n) >= 100)) return null;   // 2-digit: tens-ones
    } else if (cnts.length >= 2 && !chains.length) {
      // one or more numbers made of place counts, split at "=" ("4 thousands, 2 hundreds, 7 tens, 1 one = 6 thousands, ... =")
      const segs = w.split(/\s=\s?/).map(sg => [...sg.matchAll(/\b(\d+) (millions?|hundred thousands?|ten thousands?|thousands?|hundreds?|tens?|ones?)\b/gi)]).filter(m => m.length >= 2);
      if (!segs.length || nums(w.replace(/\b\d+ (millions?|hundred thousands?|ten thousands?|thousands?|hundreds?|tens?|ones?)\b/gi, '')).length) return null;   // another number in the problem
      ord0 = segs[0].map(m => pvPlace(m[2]));
      for (const sg of segs) { const c = {}; for (const m of sg) { const k = pvPlace(m[2]), v = +m[1]; if (k == null || v > 9 || c[k] != null) return null; c[k] = v; } items.push(c); }
      if (items.some(c => Math.max(...Object.keys(c).map(Number)) < 2)) return null;   // tens and ones only: tens-ones
      if (!/number|What|=|is\s*\.?$|Write/i.test(w)) return null;
      kind = 'compose';
    } else if (exp && !/standard form|numeral for/i.test(w)) {
      const n = exp[1] || exp[2]; if (!ok(n)) return null;
      const given = exp[3] ? nums(exp[3]) : []; const d = dig(n);
      if (given.some(g => { const gd = dig(g), ks = Object.keys(gd).map(Number).filter(k => gd[k]); return ks.length !== 1 || d[ks[0]] !== gd[ks[0]]; })) return null;   // a given part that is not one digit's value
      kind = 'expanded'; items.push(n);
    } else if (chains.length) {
      for (const ch of chains) { const ks = [];
        for (const p of ch) { const pd = dig(p), nz = Object.keys(pd).map(Number).filter(k => pd[k]); if (nz.length !== 1 || ks.includes(nz[0])) return null; ks.push(nz[0]); }
        if (Math.max(...ks) < 2) return null; items.push(ch); }
      if (nums(w).length !== items.flat().length) return null;
      kind = 'standard';
    }
    if (!kind) return null;
    const first = items[0];
    let make = [], see = [];
    if (kind === 'compose' || kind === 'standard') {
      const c = {}; if (kind === 'compose') Object.assign(c, first); else first.forEach(p => { const pd = dig(p), k = +Object.keys(pd).find(q => pd[q]); c[k] = pd[k]; });
      const hi = Math.max(...Object.keys(c).map(Number)), miss = []; for (let k = hi; k >= 0; k--) if (c[k] == null) miss.push(k);
      const zero = []; for (let k = hi; k >= 0; k--) if (c[k] === 0) zero.push(k);
      const cells = {}; for (let k = hi; k >= 0; k--) cells[k] = c[k] == null || c[k] === 0 ? '' : c[k];
      const cntN = {}; for (let k = hi; k >= 0; k--) cntN[k] = c[k] || 0;
      const order = Object.keys(c).map(Number).sort((a, b) => b - a);
      const say = kind === 'compose' ? order.map(k => `${c[k]} ${pwN(k, c[k])}`) : first.map(p => { const pd = dig(p), k = +Object.keys(pd).find(q => pd[q]); return `${p} is ${pd[k]} ${pwN(k, pd[k])}`; });
      const empt = miss.concat(zero).sort((a, b) => b - a), emptTxt = empt.length ? ` No ${cmdList(empt.map(k => pwN(k, 2)))}: write 0 there.` : '';
      const mk = o => () => cmdChart([Object.keys(cntN).sort((a, b) => b - a).map(k => cntN[k]).join('')], Object.assign({ mode: 'cnt' }, o));
      make = [{ text: kind === 'compose' ? `Put ${cmdList(say)} on a place value mat with ${tool}.` : `Make each part with ${tool}: ${cmdList(say)}.`, pic: mk({}) },
        { text: `Count the counters in each place, from the left.${empt.length ? ` The ${cmdList(empt.map(k => pwN(k, 2)))} place${empt.length > 1 ? 's are' : ' is'} empty.` : ''}`, pic: mk({}) }];
      see = [{ text: `${kind === 'compose' ? 'Write each count' : 'Write each digit'} in its place in a place value chart, biggest place on the left.${emptTxt}`, pic: () => pvChart(hi, cells, {}) },
        { text: `So read the digits from the left and write the number.${hi >= 3 ? ' Put a comma after the thousands.' : ''}${items.length > 1 ? ` Do the next one the same way.` : ''}` }];
      if (kind === 'compose' && ord0.some((k, i) => i && k > ord0[i - 1])) see[0].text = `The places are not in order. ${see[0].text}`;
    } else if (kind === 'expanded') {
      const n = first, d = dig(n), hi = hiOf(n), nz = Object.keys(d).map(Number).filter(k => d[k]).sort((a, b) => b - a), z = Object.keys(d).map(Number).filter(k => !d[k] && k < hi).sort((a, b) => b - a);
      const mk = o => () => cmdChart([n], Object.assign({ mode: 'cnt', labs: [n] }, o));
      make = [{ text: `Make ${n} with ${tool}.`, pic: mk({}) },
        { text: `Count the counters in each place. What is each group of counters worth?${z.length ? ` There are no ${cmdList(z.map(k => pwN(k, 2)))}.` : ''}`, pic: mk({}) }];
      see = [{ text: `Write ${n} in a place value chart. Under each digit, write what it is worth.${z.length ? ` A 0 is worth nothing: leave it out.` : ''}`, pic: () => pvChart(hi, d, { under: nz }) },
        { text: /part-whole/i.test(w) ? 'So write the parts in the part-whole model.' : `So write ${n} = ${nz.map(() => '☐').join(' + ')}.` }];
    } else {   // value
      const [dg, n] = first, d = dig(n), hi = hiOf(n), k = +Object.keys(d).find(q => String(d[q]) === dg);
      const mk = o => () => cmdChart([n], Object.assign({ mode: 'cnt', labs: [n] }, o));
      make = [{ text: `Make ${n} with ${tool}.`, pic: mk({}) },
        { text: `Find the ${dg} counters. Which counters are they? What are they worth together?`, pic: mk({ ring: k }) }];
      see = [{ text: `Write ${n} in a place value chart. Ring the ${dg}. Which place is it in?`, pic: () => pvChart(hi, d, { ring: k }) },
        { text: '' }];
      see[1].text = `So ${/Circle|\ba\)|\bor \d/.test(w) ? 'circle' : 'write'} the value of the ${dg}.` + (items.length > 1 ? ` Do ${cmdList(items.slice(1).map(x => x[1]))} the same way.` : '');
    }
    if (quick) return { type: 'place-value-3-4-digit', kind, make: [], see: [see[0]] };
    return { type: 'place-value-3-4-digit', kind, make, see };
  } });

  /* ---------------------------------------------------------------- divide-by-1-digit: 2- to 4-digit numbers divided by 2 to 9 (G1-G5)
     "742 ÷ 2", "Find 844 ÷ 4. Divide each part. 800 ÷ 4 = 40 ÷ 4 = 4 ÷ 4 =", "Work out 8,407 ÷ 4. Use short division.",
     "963 ÷ 3 = 884 ÷ 4 =". Times table facts (up to 12 × the divisor) stay times-table-array; stories, claims, True or False,
     choices, missing numbers and remainder puzzles are left out.
     Make it (always open): the number in place value counters, then shared into equal groups one place at a time from the
     left, 1 counter to each group at a time (shown after the first round, never finished); a column that will not share
     evenly is exchanged for 10 of the next place.
     See it: G1-G3 and partition cards: the number split into parts the divisor shares (844 = 800 + 40 + 4; 576 = 400 + 160 +
     16), each part ÷ d with an empty box; G4-G5: the short division layout with an empty box over each digit and the first
     place ringed. No step or picture gives the answer or a digit of it. */
  function dvGroups(n, d) {   // the counters of n on the left, d empty groups on the right; the first place dealt 1 to each group
    const ds = p10Dig(String(n)), hi = Math.max(...Object.keys(ds).map(Number)), cols = []; for (let k = hi; k >= 0; k--) cols.push(k);
    const cr = 12, cg = 27, per = 3, CW = per * cg + 12, X0 = 16, head = 30, rows = Math.max(1, ...cols.map(k => Math.ceil((ds[k] || 0) / per)));
    const left = ds[hi] >= d ? ds[hi] - d : ds[hi], dealt = ds[hi] >= d;
    const matH = head + 14 + rows * cg, GW = 130, GH = 56, gx = X0 + cols.length * CW + 40, H = Math.max(matH + 30, 20 + d * (GH + 10));
    let s = '';
    const coin = (x, y, k) => { const lab = P10_V(k), fs = lab.length <= 2 ? 12 : lab.length <= 3 ? 11 : 8;
      return `<circle cx="${x}" cy="${y}" r="${cr}" fill="${P10_COL[k]}" stroke="${INK}" stroke-width="1.2"/>` + txt(x, y + 1, lab, { size: fs, fill: '#fff' }); };
    cols.forEach((k, i) => { const x = X0 + i * CW, n0 = k === hi ? left : ds[k] || 0;
      s += `<rect x="${x}" y="10" width="${CW}" height="${head - 4}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, 24, P10_HD[k], { size: 16, fill: P10_COL[k] });
      s += `<rect x="${x}" y="${head + 6}" width="${CW}" height="${matH - head}" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      for (let j = 0; j < n0; j++) s += coin(x + 6 + cr + (j % per) * cg, head + 20 + cr - 6 + Math.floor(j / per) * cg, k); });
    for (let g = 0; g < d; g++) { const y = 14 + g * (GH + 10);
      s += `<ellipse cx="${gx + GW / 2}" cy="${y + GH / 2}" rx="${GW / 2}" ry="${GH / 2}" fill="#FFF8E1" stroke="${GOLD}" stroke-width="2.4"/>`;
      if (dealt) s += coin(gx + GW / 2, y + GH / 2, hi); }
    return svg(gx + GW + 16, H + 10, s);
  }
  // the short division layout: d ) n with an empty box over each digit; o.ring: the first place
  function dvShort(n, d, o) {
    o = o || {}; const s0 = String(n).replace(/,/g, ''), cw = 58, X0 = 90, Y = 120, W = X0 + s0.length * cw + 40; let s = '';
    s += txt(X0 - 34, Y, d, { size: 44, w: 800, fill: BLUE });
    s += `<path d="M${X0 - 8} ${Y + 30}Q${X0 + 6} ${Y} ${X0 - 8} ${Y - 34}L${X0 + s0.length * cw + 10} ${Y - 34}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    [...s0].forEach((c, i) => { const x = X0 + i * cw + cw / 2;
      s += txt(x, Y + 2, c, { size: 44, w: 800, fill: RED });
      s += `<rect x="${x - 22}" y="${Y - 100}" width="44" height="52" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="6 4"/>`;
      if (o.ring === i) s += `<rect x="${x - 28}" y="${Y - 108}" width="56" height="${150}" rx="12" fill="none" stroke="${GOLD}" stroke-width="4.5"/>`; });
    if (o.rem) s += txt(X0 + s0.length * cw + 26, Y - 74, 'r', { size: 30, fill: MUTE }) + `<rect x="${X0 + s0.length * cw + 40}" y="${Y - 100}" width="40" height="52" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="6 4"/>`;
    return svg(W + (o.rem ? 70 : 0), Y + 50, s);
  }
  // the number split into parts d shares: a bar of parts, each "÷ d = ☐"
  function dvParts(n, parts, d, rem) {
    const all = parts.concat(rem ? [rem] : []), W = Math.max(420, all.length * 150 + 40), pw = (W - 40) / all.length; let s = '';
    s += txt(W / 2, 30, fmt(n), { size: 30, fill: RED });
    all.forEach((p, i) => { const x = 20 + i * pw, last = rem && i === all.length - 1;
      s += `<rect x="${x}" y="56" width="${pw}" height="56" fill="${last ? '#F4F6F9' : '#FDECEC'}" stroke="${INK}" stroke-width="2"/>` + (last ? txt(x + pw / 2, 85, '?', { size: 26, fill: MUTE }) : txt(x + pw / 2, 85, fmt(p), { size: 26, fill: RED }));   // the remainder is not shown
      if (!last) s += txt(x + pw / 2 - 18, 146, `÷ ${d} =`, { size: 20, fill: BLUE }) + `<rect x="${x + pw / 2 + 16}" y="124" width="44" height="42" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="6 4"/>`;
      else s += txt(x + pw / 2, 146, 'left over', { size: 18, w: 600, fill: MUTE }); });
    return svg(W, 182, s);
  }
  T.push({ id: 'divide-by-1-digit', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), quick = ctx.mode === 'quick';
    if (!/^G[1-5]$/.test(G) || /fraction|decimal|area-model|efficient/.test(L)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Division|Divide|Short division|Long division)(?=[A-Z0-9★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    if (/\d\s*\/\s*\d|\d\.\d|×|True|False|Yes\s*No|right\?|Circle|mistake|definitely|Do not divide|greatest remainder|remainder of|a number from|Can .* be right|share|shares|\beach (?!part)|students|packs?|bottles|pieces|string|cm|groups of|Ring|triangles|sticks|Write the digit|place I write|counters|Compare|[<>◯○]|halve|efficient/i.test(w)) return null;
    const NUM = CMD_NUM, F = [...w.matchAll(new RegExp(`(${NUM})\\s*÷\\s*(\\d)(?![\\d,])`, 'g'))].map(m => ({ a: cmdV(m[1]), s: m[1], d: +m[2] }));
    if (!F.length) return null;
    const f = F[0];
    if (f.d < 2 || f.a < 20 || f.a >= 10000 || (f.a % f.d === 0 && f.a / f.d <= 12)) return null;   // facts: times-table-array
    // the card's own part facts after the first ("800 ÷ 4 = 40 ÷ 4 = 4 ÷ 4 = 844 ÷ 4 =") are hints, not more problems
    const rest = F.slice(1).filter(x => !(x.d === f.d && x.a === f.a));
    const hinted = rest.length && rest.every(x => x.d === f.d) && rest.reduce((z, x) => z + x.a, 0) === f.a;
    const more = hinted ? [] : rest;
    if (more.some(x => x.d < 2 || x.a < 20 || x.a >= 10000)) return null;
    if (nums(w.replace(new RegExp(`(${NUM})\\s*÷\\s*\\d`, 'g'), ' ').replace(/\bUse [\d,]+ = [\d,+ ]+\./, ' ')).length) return null;   // other numbers: a story or a puzzle
    function nums(s) { return String(s).match(new RegExp(NUM, 'g')) || []; }
    const n = f.a, d = f.d, ns = f.s, ds = p10Dig(String(n)), hi = Math.max(...Object.keys(ds).map(Number)), rem = n % d;
    const part = !(/^G[45]$/.test(G)) || /partition|Divide each part|parts|part-whole/i.test(w) || /partition/.test(L);
    // the parts d shares, from the biggest place: 576 ÷ 4 -> 400, 160, 16
    const parts = []; let r = n; for (let k = hi; k >= 0; k--) { const u = d * 10 ** k, p = Math.floor(r / u) * u; if (p) { parts.push(p); r -= p; } }
    if (hinted && rest.every(x => x.a % d === 0 || x === rest[rest.length - 1])) { parts.length = 0; rest.forEach(x => parts.push(x.a - (x.a % d))); }   // the card's own parts (868 = 800 + 68)
    const pl = k => P10_W[k][1], first = ds[hi] >= d ? hi : hi - 1;
    const make = [{ text: `Make ${ns} with place value counters.`, pic: () => cmdChart([ns], { mode: 'cnt' }) },
      { text: `Share the ${pl(first)}${first < hi ? ` (exchange the ${ds[hi]} ${P10_W[hi][ds[hi] === 1 ? 0 : 1]} for ${ds[hi] * 10} ${pl(hi - 1)} first)` : ''} into ${d} equal groups, 1 to each group at a time.`, pic: () => dvGroups(n, d) },
      { text: `Can you share them all? Exchange any left over for 10 of the next place. Do the same in each place, from the left. Count 1 group.${rem ? ' Some ones may be left over.' : ''}` }];
    let see;
    if (part) {
      const sp = parts.map(p => fmt(p));
      see = [{ text: parts.length === 1 && !rem ? `${ns} is ${ds[hi]} ${P10_W[hi][ds[hi] === 1 ? 0 : 1]}. Share ${ds[hi]} ${P10_W[hi][1]} into ${d} groups: how many ${P10_W[hi][1]} in each?` : `Split ${ns} into parts that ${d} shares: ${cmdList(sp)}.${rem ? ' Some is left over.' : ''}`, pic: () => dvParts(n, parts, d, rem) },
        { text: `So divide each part by ${d}. Add the answers.${rem ? ' Write what is left over as r.' : ''}${more.length ? ` Do ${cmdList(more.map(x => `${x.s} ÷ ${x.d}`))} the same way.` : ''}` }];
    } else {
      see = [{ text: `Write ${ns} ÷ ${d} as short division: ${d} outside, ${ns} inside.`, pic: () => dvShort(n, d, { rem: !!rem }) },
        { text: `Start at the left. ${first < hi ? `Can ${ds[hi]} ${P10_W[hi][ds[hi] === 1 ? 0 : 1]} be shared into ${d} groups? If not, look at ${String(n).replace(/,/g, '').slice(0, 2)} ${pl(hi - 1)}.` : `${ds[hi]} ${P10_W[hi][ds[hi] === 1 ? 0 : 1]} ÷ ${d}: how many in each group?`} Write any left over small, in front of the next digit.`, pic: () => dvShort(n, d, { ring: first < hi ? 1 : 0, rem: !!rem }) },
        { text: `So go on one place at a time and write each answer on top.${rem ? ' Write what is left at the end as r.' : ''}${more.length ? ` Do ${cmdList(more.map(x => `${x.s} ÷ ${x.d}`))} the same way.` : ''}` }];
    }
    if (quick) return { type: 'divide-by-1-digit', make: [], see: [see[0]] };
    return { type: 'divide-by-1-digit', make, see };
  } });

  /* ---------------------------------------------------------------- perimeter: the distance around a shape (G2-G5)
     Rectangles from the words ("A rectangle is 7 cm by 4 cm", "It is 9 m long and 6 m wide"), regular shapes ("An octagon
     has 8 equal sides. Each side is 4 inches.", "All the sides of the square are 6 m"), the sides written as a sum
     ("7 + 3 + 7 + 3 = cm") and the card's own picture of one shape with its sides labeled (a rectangle with 2 labels, or a
     label on every side). Missing sides, a perimeter given to find a side, grids to count, rulers to read, mixed units,
     claims, choices and drawing tasks are left out.
     Make it (always open): a string laid around the edge (geostrips, one for each side), then pulled straight: the sides
     end to end in a line with an empty box for the total. See it: the shape with every side labeled and each side its own
     color (opposite sides of a rectangle filled in), then the sides end to end; one So line. The total is never shown. */
  const PER_COL = ['#d62828', '#1565C0', '#2E7D32', '#EF6C00', '#6A1B9A', '#00838F', '#AD1457', '#5D4037', '#C98A00', '#455A64'];
  const PER_U = String.raw`(cm|mm|m|km|inches|inch|in|feet|foot|ft|yards|yd)`;
  const perU = u => ({ inch: 'inches', in: 'inches', foot: 'feet', ft: 'feet', yd: 'yards' }[u] || u);
  // the card's picture: one shape (polygon or closed path) and its side labels "6 cm"
  function perPicRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], shapes = [...S.querySelectorAll('polygon, path, rect')].filter(x => !(x.tagName.toLowerCase() === 'path' && !/z\s*$/i.test(x.getAttribute('d') || '')));
    if (shapes.length !== 1) return null;
    const sh = shapes[0], tag = sh.tagName.toLowerCase(); let V;
    if (tag === 'rect') V = 4; else { const pts = (tag === 'polygon' ? sh.getAttribute('points') : sh.getAttribute('d').replace(/[MLZ]/gi, ' ')).trim().split(/[\s,]+/).filter(Boolean); V = pts.length / 2; }
    const tx = [...S.querySelectorAll('text')].map(x => x.textContent.trim()).filter(Boolean);
    const L = tx.map(s => new RegExp(`^(\\d+) ?${PER_U}$`).exec(s));
    if (!tx.length || L.some(m => !m)) return null;
    const u = perU(L[0][2]); if (L.some(m => perU(m[2]) !== u)) return null;
    const vals = L.map(m => +m[1]);
    if (V === 4 && vals.length === 2) {
      // a rectangle: every corner square (axis lines only)
      if (tag !== 'rect') { const p = (tag === 'polygon' ? sh.getAttribute('points') : sh.getAttribute('d').replace(/[MLZ]/gi, ' ')).trim().split(/[\s,]+/).map(Number), xs = new Set(), ys = new Set();
        for (let i = 0; i < p.length; i += 2) { xs.add(Math.round(p[i])); ys.add(Math.round(p[i + 1])); } if (xs.size !== 2 || ys.size !== 2) return null; }
      return { kind: 'rect', a: vals[0], b: vals[1], u, pic: null };
    }
    if (vals.length === V && V >= 3) return { kind: 'poly', sides: vals, u, pic: cmCardPic(el) };
    return null;
  }
  // a rectangle a by b with all 4 sides labeled, each side its own color
  function perRect(a, b, u, o) {
    o = o || {}; const k = Math.min(300 / Math.max(a, b * 1.6), 34), W0 = Math.max(120, Math.min(320, a * k)), H0 = Math.max(70, Math.min(180, b * k)), X = 90, Y = 50;
    let s = '';
    const side = (x1, y1, x2, y2, c) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="8" stroke-linecap="round"/>`;
    s += `<rect x="${X}" y="${Y}" width="${W0}" height="${H0}" fill="#EEF4FB"/>`;
    s += side(X, Y, X + W0, Y, PER_COL[0]) + side(X + W0, Y, X + W0, Y + H0, PER_COL[1]) + side(X + W0, Y + H0, X, Y + H0, PER_COL[2]) + side(X, Y + H0, X, Y, PER_COL[3]);
    const lab = (x, y, v, c, anc, given) => txt(x, y, `${v} ${u}`, { size: 22, fill: c, anchor: anc, w: given ? 800 : 600 });
    s += lab(X + W0 / 2, Y - 22, a, PER_COL[0], 'middle', true) + lab(X + W0 + 14, Y + H0 / 2, b, PER_COL[1], 'start', true);
    if (o.all) s += lab(X + W0 / 2, Y + H0 + 28, a, PER_COL[2], 'middle') + lab(X - 14, Y + H0 / 2, b, PER_COL[3], 'end');
    return svg(X + W0 + 120, Y + H0 + 56, s);
  }
  // a regular shape of n sides, each side its own color, one label on each side (o.one: one label and "all equal")
  function perReg(n, v, u, o) {
    o = o || {}; const R = 110, cx = 230, cy = 150, P = Array.from({ length: n }, (_, i) => { const t = -Math.PI / 2 + (i + .5) * 2 * Math.PI / n + (n % 2 ? -Math.PI / n : 0); return [cx + R * Math.cos(t), cy + R * Math.sin(t)]; });
    let s = `<polygon points="${P.map(p => p.join(',')).join(' ')}" fill="#EEF4FB"/>`;
    P.forEach((p, i) => { const q = P[(i + 1) % n], c = PER_COL[i % PER_COL.length], mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, dx = mx - cx, dy = my - cy, dl = Math.hypot(dx, dy);
      s += `<line x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke="${c}" stroke-width="7" stroke-linecap="round"/>`;
      if (!o.one || i === 0) s += txt(mx + dx / dl * 34, my + dy / dl * 26, `${v} ${u}`, { size: n > 6 ? 16 : 19, fill: c }); });
    if (o.one) s += txt(cx, cy + 4, `${n} equal sides`, { size: 18, w: 600, fill: '#5F6B7A' });
    return svg(460, 300, s);
  }
  // the sides end to end in a straight line, an empty box for the total
  function perLine(sides, u) {
    const tot = sides.reduce((a, b) => a + b, 0), L = 470, X = 20; let s = defs, x = X;
    sides.forEach((v, i) => { const w = Math.max(28, L * v / tot), c = PER_COL[i % PER_COL.length];
      s += `<line x1="${x}" y1="70" x2="${x + w}" y2="70" stroke="${c}" stroke-width="10"/><line x1="${x + w}" y1="58" x2="${x + w}" y2="82" stroke="${INK}" stroke-width="2"/>`;
      s += txt(x + w / 2, 40, v, { size: sides.length > 8 ? 15 : 20, fill: c }); x += w; });
    s += `<line x1="${X}" y1="58" x2="${X}" y2="82" stroke="${INK}" stroke-width="2"/>`;
    s += `<path d="M${X} 104L${x} 104" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>` + `<rect x="${(X + x) / 2 - 50}" y="116" width="100" height="44" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="6 4"/>` + txt((X + x) / 2 + 70, 138, u, { size: 20, anchor: 'start', fill: '#5F6B7A' });
    return svg(Math.max(x + 30, (X + x) / 2 + 140), 176, s);
  }
  const PER_N = { triangle: 3, square: 4, pentagon: 5, hexagon: 6, heptagon: 7, octagon: 8, nonagon: 9, decagon: 10 };
  T.push({ id: 'perimeter', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), quick = ctx.mode === 'quick';
    if (!/^G[2-5]$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Perimeter|Measures?|Shape)(?=[A-Z★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    const said = /perimeter|around|Add the sides|Add all the sides|Count every side/i.test(w);
    if (!said && (quick || !/perimeter/.test(L))) return null;
    if (/missing|width\?|Find the width|Find side|How wide|one side|has a perimeter of|perimeter (?:is|of) \d|True|False|Circle|Explain|Draw|Who is right|Which|right\?|Measure|ruler|1 square|squares|grid|area|Label the sides first(?!.)|\d\s*mm\b.*\bcm\b|\bcm\b.*\d\s*mm\b|fence|left\b|cost|÷|−|Use your|has sides/i.test(w)) return null;
    let kind = null, sides = [], u = '', n = 0, a = 0, b = 0, pic = null;
    let rm = new RegExp(`(\\d+) ?${PER_U} (?:long )?(?:by|and) (\\d+) ?${PER_U}(?: wide)?`).exec(w);
    if (rm && !/ by /.test(rm[0]) && !/long and .* wide$/.test(rm[0])) rm = null;   // "2 m and 5 m" in a list of sides is not a rectangle
    const lm = new RegExp(`sides are ((?:\\d+ ?${PER_U},? (?:and )?){2,}\\d+ ?${PER_U})`, 'i').exec(w);
    const eq = new RegExp(`(?:Each side is|All (?:the )?sides(?: of the (?:square|shape))? are|with (?=\\d+ ?${PER_U} sides)|sides of) (\\d+) ?${PER_U}`, 'i').exec(w);
    const sum = /(\d+(?:\s*\+\s*\d+){2,})\s*=/.exec(w);
    const shapeW = /\b(triangle|square|pentagon|hexagon|heptagon|octagon|nonagon|decagon)\b/i.exec(w), nEq = /(\d+) equal sides/i.exec(w);
    if (rm && /rectangle|garden|rug|field|mat|playground|room|park|table|sign/i.test(w) && !/(square|triangle|pentagon|hexagon|octagon)/i.test(w.replace(/rectangle/gi, ''))) {
      if (perU(rm[2]) !== perU(rm[4])) return null; kind = 'rect'; a = +rm[1]; b = +rm[3]; u = perU(rm[2]); }
    else if (lm) { const xs = [...lm[1].matchAll(new RegExp(`(\\d+) ?${PER_U}`, 'g'))]; if (new Set(xs.map(x => perU(x[2]))).size > 1) return null;
      sides = xs.map(x => +x[1]); u = perU(xs[0][2]); kind = sides.every(x => x === sides[0]) ? 'reg' : 'sum'; if (kind === 'reg') n = sides.length; }
    else if (eq) { u = perU(eq[2]); const v = +eq[1];
      n = nEq ? +nEq[1] : shapeW ? PER_N[shapeW[1].toLowerCase()] : 0;
      if (!n && ctx.el) { const pr = perPicRead(ctx.el); if (pr && pr.kind === 'poly') n = pr.sides.length; else { const S = ctx.el.querySelector && ctx.el.querySelector('svg polygon'); if (S) n = S.getAttribute('points').trim().split(/[\s,]+/).length / 2; } }
      if (!n || n < 3 || n > 10) return null; kind = 'reg'; sides = Array(n).fill(v); }
    else if (sum && said) { sides = sum[1].split('+').map(x => +x.trim()); const um = new RegExp(`=\\s*${PER_U}\\b`).exec(w.slice(sum.index)); u = um ? perU(um[1]) : (new RegExp(`\\b${PER_U}\\b`).exec(w) || [])[1] || ''; u = u ? perU(u) : '';
      if (sides.length === 4 && sides[0] === sides[2] && sides[1] === sides[3] && sides[0] !== sides[1]) { kind = 'rect'; a = sides[0]; b = sides[1]; } else kind = sides.every(x => x === sides[0]) ? 'reg' : 'sum';
      if (kind === 'reg') n = sides.length; }
    else if (ctx.el) { const pr = perPicRead(ctx.el); if (!pr) return null; u = pr.u;
      if (pr.kind === 'rect') { kind = 'rect'; a = pr.a; b = pr.b; } else { kind = 'sum'; sides = pr.sides; pic = pr.pic; } }
    if (!kind) return null;
    if (kind === 'rect') sides = [a, b, a, b];
    if (sides.some(x => !(x > 0)) || sides.length > 10) return null;
    const uw = u ? ` ${u}` : '', U = u || 'units';
    const shapePic = o => kind === 'rect' ? () => perRect(a, b, U, o) : kind === 'reg' ? () => perReg(n, sides[0], U, o) : pic || null;
    const dbl = kind === 'rect' && (/^G[345]$/.test(G) || /double|2 ×/i.test(w));
    const say = kind === 'rect' ? `Opposite sides of a rectangle are equal. Label all 4 sides: ${a}, ${b}, ${a} and ${b}${uw}.`
      : kind === 'reg' ? `All ${n} sides are ${sides[0]}${uw}. Label each side.` : `Touch each side once and say its length: ${cmdList(sides.map(String))}${uw}.`;
    const add = kind === 'rect' ? (dbl ? `Add the sides: ${a} + ${b} + ${a} + ${b}. Or add the length and the width, then double: 2 × (${a} + ${b}).` : `Add the sides: ${a} + ${b} + ${a} + ${b}.`)
      : kind === 'reg' ? (/^G[345]$/.test(G) ? `Add the ${n} sides, or multiply: ${n} × ${sides[0]}.` : `Add the ${n} sides: ${sides.map(String).join(' + ')}.`) : `Add the sides: ${sides.join(' + ')}.`;
    const see = [{ text: say, pic: shapePic({ all: true }) || (() => perLine(sides, U)) }, { text: add, pic: () => perLine(sides, U) }, { text: `So write the perimeter${u ? ` in ${u}` : ''}.` }];
    if (quick) return { type: 'perimeter', kind, make: [], see: [see[1]] };
    const make = [{ text: kind === 'rect' || kind === 'reg' ? `Lay a geostrip along each side of the shape: ${sides.length} strips.` : 'Lay a string all the way around the edge of the shape. Start and stop at the same corner.', pic: shapePic({}) || (() => perLine(sides, U)) },
      { text: kind === 'rect' || kind === 'reg' ? 'Take the strips off. Lay them end to end in a line. How long is the line?' : 'Pull the string straight. Lay it along a ruler. How long is it?', pic: () => perLine(sides, U) }];
    return { type: 'perimeter', kind, make, see };
  } });

  /* ---------------------------------------------------------------- area-rectangles: the area of rectangles and rectilinear shapes (G2-G5)
     Rectangles from the words ("A rug is 4 m wide and 5 m long", "a 9 m by 4 m rectangle", "3 rows of 4 squares"), a
     rectangle cut out of a rectangle in the words ("A garden is 12 m long and 8 m wide. A pond in it is 4 m by 3 m"), and
     the card's own picture: squares on a grid (a full rectangle, any shape of whole squares, or 2 colored rectangles), a
     rectangle with 2 side labels, or an L shape drawn to scale with its sides labeled. Half squares, triangles,
     parallelograms, fractions and decimals, missing sides, compare and choose, claims, drawing, estimating, area models
     for multiplying and dividing, grids for moving shapes and "area and perimeter" cards are left out.
     Make it (always open): square tiles laid on the shape in rows, no gaps and no overlaps (2 colors for 2 rectangles).
     See it: the shape on a grid of squares; rows tinted, the first row picked out, or the 2 rectangles split by a dashed
     line and lettered A and B; then rows × squares in a row (G2: add the rows). One So line. The area is never shown. */
  const AR_COL = ['#BBDEFB', '#FFE0B2'], AR_EDGE = ['#1565C0', '#EF6C00'], AR_ROW = ['#DCEBFA', '#C5DCF5'];
  // whole squares: cells [{c, r, p}] drawn k px each; o.mode plain | row1 | rows | parts | dots; o.top, o.side labels;
  // o.cut [[c1, r1], [c2, r2]] a dashed line in cell units; o.legend lines under the picture; o.grid false: no cell lines
  function arDraw(cells, o) {
    o = o || {};
    const C = o.frame ? o.frame[0] : Math.max(...cells.map(q => q.c)) + 1, R = o.frame ? o.frame[1] : Math.max(...cells.map(q => q.r)) + 1;
    const k = Math.max(12, Math.min(44, 380 / C, 240 / R)), X = o.side ? 40 : 24, Y = o.top ? 52 : 24, W0 = C * k, H0 = R * k;
    const has = new Set(cells.map(q => q.c + ',' + q.r)), at = (c, r) => has.has(c + ',' + r);
    let s = '';
    cells.forEach(q => { const x = X + q.c * k, y = Y + q.r * k;
      const f = o.mode === 'parts' ? AR_COL[q.p || 0] : o.mode === 'rows' ? AR_ROW[q.r % 2] : o.mode === 'row1' ? (q.r === 0 ? '#FFF3C4' : '#EEF4FB') : '#E3F0FC';
      s += `<rect x="${x}" y="${y}" width="${k}" height="${k}" fill="${f}" stroke="${o.grid === false ? f : '#8D98A4'}" stroke-width="1.4"/>`;
      if (o.mode === 'dots') s += `<circle cx="${x + k / 2}" cy="${y + k / 2}" r="${Math.max(2.5, k * .1)}" fill="${SEE}"/>`; });
    // the outline: every cell edge on the edge of the shape (o.frame: the whole rectangle, partly tiled)
    if (o.frame) s += `<rect x="${X}" y="${Y}" width="${W0}" height="${H0}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    else cells.forEach(q => { const x = X + q.c * k, y = Y + q.r * k, e = (x1, y1, x2, y2) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${INK}" stroke-width="3.5" stroke-linecap="round"/>`;
      if (!at(q.c, q.r - 1)) s += e(x, y, x + k, y); if (!at(q.c, q.r + 1)) s += e(x, y + k, x + k, y + k);
      if (!at(q.c - 1, q.r)) s += e(x, y, x, y + k); if (!at(q.c + 1, q.r)) s += e(x + k, y, x + k, y + k); });
    if (o.mode === 'row1') { const r0 = cells.filter(q => q.r === 0), c0 = Math.min(...r0.map(q => q.c)), c1 = Math.max(...r0.map(q => q.c)) + 1;
      s += `<rect x="${X + c0 * k - 5}" y="${Y - 5}" width="${(c1 - c0) * k + 10}" height="${k + 10}" rx="8" fill="none" stroke="${GOLD}" stroke-width="4.5"/>`; }
    if (o.mode === 'rows') for (let r = 0; r < R; r++) { const rr = cells.filter(q => q.r === r); if (!rr.length) continue; const c1 = Math.max(...rr.map(q => q.c)) + 1;
      s += `<path d="M${X + c1 * k + 8} ${Y + r * k + 5}L${X + c1 * k + 16} ${Y + r * k + 5}L${X + c1 * k + 16} ${Y + (r + 1) * k - 5}L${X + c1 * k + 8} ${Y + (r + 1) * k - 5}" fill="none" stroke="${SEE}" stroke-width="3"/>`; }
    if (o.cut) s += `<line x1="${X + o.cut[0][0] * k}" y1="${Y + o.cut[0][1] * k}" x2="${X + o.cut[1][0] * k}" y2="${Y + o.cut[1][1] * k}" stroke="${SEE}" stroke-width="5" stroke-dasharray="10 7" stroke-linecap="round"/>`;
    if (o.mode === 'parts') [0, 1].forEach(p => { const pc = cells.filter(q => q.p === p); if (!pc.length) return;
      const cx = (Math.min(...pc.map(q => q.c)) + Math.max(...pc.map(q => q.c)) + 1) / 2, cy = (Math.min(...pc.map(q => q.r)) + Math.max(...pc.map(q => q.r)) + 1) / 2;
      s += `<circle cx="${X + cx * k}" cy="${Y + cy * k}" r="18" fill="#fff" stroke="${AR_EDGE[p]}" stroke-width="3"/>` + txt(X + cx * k, Y + cy * k + 1, 'AB'[p], { size: 22, fill: AR_EDGE[p] }); });
    if (o.top) s += txt(X + W0 / 2, Y - 24, o.top, { size: 22 });
    if (o.side) s += txt(X + W0 + (o.mode === 'rows' ? 30 : 14), Y + H0 / 2, o.side, { size: 22, anchor: 'start' });
    let H = Y + H0 + 20; (o.legend || []).forEach((l, i) => { s += txt(X, H + 14, l, { size: 21, anchor: 'start', fill: AR_EDGE[i] }); H += 34; });
    return svg(Math.max(X + W0 + (o.side ? 30 + o.side.length * 12 : 24) + (o.mode === 'rows' ? 16 : 0), o.legend ? 400 : 0), H + 6, s);
  }
  const arBlock = (a, b, p, dc, dr) => { const out = []; for (let r = 0; r < b; r++) for (let c = 0; c < a; c++) out.push({ c: c + (dc || 0), r: r + (dr || 0), p: p || 0 }); return out; };
  // a rectangle with a part cut out (both in the words): the cut-out hatched in a corner
  function arCut(a, b, c, d, u) {
    const k = Math.min(300 / a, 200 / b, 40), X = 90, Y = 50, W0 = a * k, H0 = b * k, w = c * k, h = d * k;
    let s = `<defs><pattern id="arHatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="10" stroke="${AR_EDGE[1]}" stroke-width="3"/></pattern></defs>`;
    s += `<rect x="${X}" y="${Y}" width="${W0}" height="${H0}" fill="${AR_COL[0]}" stroke="${INK}" stroke-width="3.5"/>`;
    s += `<rect x="${X + W0 - w}" y="${Y}" width="${w}" height="${h}" fill="#fff" stroke="${AR_EDGE[1]}" stroke-width="3" stroke-dasharray="8 5"/><rect x="${X + W0 - w}" y="${Y}" width="${w}" height="${h}" fill="url(#arHatch)" opacity=".55"/>`;
    s += txt(X + (W0 - w) / 2, Y - 22, `${a} ${u}`, { size: 22 }) + txt(X - 12, Y + H0 / 2, `${b} ${u}`, { size: 22, anchor: 'end' });
    s += txt(X + W0 - w / 2, Y + h + 22, `${c} ${u}`, { size: 19, fill: AR_EDGE[1] }) + txt(X + W0 + 12, Y + h / 2, `${d} ${u}`, { size: 19, fill: AR_EDGE[1], anchor: 'start' });
    return svg(X + W0 + 90, Y + H0 + 30, s);
  }
  const AR_U = String.raw`(cm|mm|m|km|inches|inch|in|feet|foot|ft|yards|yd)`;
  // the card's picture: squares on a grid, a rectangle with 2 labels, or an L shape drawn to scale with labeled sides
  function arPicRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], tx = [...S.querySelectorAll('text')].map(x => ({ s: x.textContent.trim(), x: +x.getAttribute('x'), y: +x.getAttribute('y') })).filter(x => x.s);
    const labs = [], lets = []; for (const t of tx) { const m = new RegExp(`^(\\d+)(?: ?${AR_U})?$`).exec(t.s); if (m) labs.push({ v: +m[1], u: m[2] ? perU(m[2]) : '', x: t.x, y: t.y }); else if (/^[AB]$/.test(t.s)) lets.push(t); else if (!/^=?\s*1 square (unit|cm|m)$/.test(t.s)) return null; }
    if (labs.length && labs.some(l => l.u !== labs[0].u)) return null;
    const u = labs.length ? labs[0].u : '';
    const lines = [...S.querySelectorAll('line')].map(l => ({ x1: +l.getAttribute('x1'), y1: +l.getAttribute('y1'), x2: +l.getAttribute('x2'), y2: +l.getAttribute('y2'), dash: !!l.getAttribute('stroke-dasharray') }));
    if (lines.some(l => Math.abs(l.x1 - l.x2) > .5 && Math.abs(l.y1 - l.y2) > .5)) return null;   // arrows
    const solid = [...S.querySelectorAll('polygon, circle, ellipse')].filter(x => !(x.tagName.toLowerCase() === 'polygon' && String(x.getAttribute('fill')).toLowerCase() === 'none'));
    if (solid.length && S.querySelectorAll('rect').length > 3) return null;   // half squares, counters
    const rects = [...S.querySelectorAll('rect')].map(r => ({ x: +r.getAttribute('x'), y: +r.getAttribute('y'), w: +r.getAttribute('width'), h: +r.getAttribute('height'), f: String(r.getAttribute('fill') || '').toLowerCase() }));
    if (rects.length === 1 && !S.querySelector('polygon') && lines.length >= 1 && !labs.length && !lets.length) {   // one rectangle ruled into rows and columns
      const r = rects[0], vx = lines.filter(l => Math.abs(l.x1 - l.x2) < .5).map(l => l.x1).sort((a, b) => a - b), hy = lines.filter(l => Math.abs(l.y1 - l.y2) < .5).map(l => l.y1).sort((a, b) => a - b);
      const even = (v, lo, len, n) => v.every((x, i) => Math.abs(x - lo - len * (i + 1) / n) < 1.5);
      const C = vx.length + 1, R = hy.length + 1; if (!even(vx, r.x, r.w, C) || !even(hy, r.y, r.h, R) || C < 2 && R < 2 || Math.abs(r.w / C - r.h / R) > 2) return null;
      return { kind: 'rows', cells: arBlock(C, R), a: C, b: R, u: '', labeled: false };
    }
    if (rects.length >= 4) {
      const sz = {}; rects.forEach(r => { if (Math.abs(r.w - r.h) < .5) sz[r.w] = (sz[r.w] || 0) + 1; });
      const k = +Object.keys(sz).sort((a, b) => sz[b] - sz[a])[0]; if (!k || sz[k] < 4) return null;
      const cells = rects.filter(r => Math.abs(r.w - k) < .5 && Math.abs(r.h - k) < .5);
      if (rects.some(r => !cells.includes(r) && r.w < k * 1.5 && r.h < k * 1.5 && !(Math.abs(r.w - r.h) < .5))) return null;   // other small pieces
      const white = f => /^(white|#fff|#ffffff|none|)$/.test(f), fills = [...new Set(cells.map(r => r.f))], col = fills.filter(f => !white(f));
      let shape = col.length ? cells.filter(r => !white(r.f)) : cells; if (col.length > 2) return null;
      const x0 = Math.min(...shape.map(r => r.x)), y0 = Math.min(...shape.map(r => r.y));
      const out = shape.map(r => ({ c: Math.round((r.x - x0) / k), r: Math.round((r.y - y0) / k), p: col.length === 2 ? col.indexOf(r.f) : 0 }));
      if (out.some(q => Math.abs(x0 + q.c * k - shape[out.indexOf(q)].x) > 1.5)) return null;
      // one piece only (joined at edges)
      const key = q => q.c + ',' + q.r, set = new Map(out.map(q => [key(q), q])), seen = new Set([key(out[0])]), st = [out[0]];
      while (st.length) { const q = st.pop(); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([dc, dr]) => { const n = set.get((q.c + dc) + ',' + (q.r + dr)); if (n && !seen.has(key(n))) { seen.add(key(n)); st.push(n); } }); }
      if (seen.size !== out.length || out.length < 2) return null;
      const C = Math.max(...out.map(q => q.c)) + 1, R = Math.max(...out.map(q => q.r)) + 1, full = out.length === C * R;
      if (col.length === 2) {
        if (lets.length) { const pAt = t => { const q = set.get(Math.floor((t.x - x0) / k) + ',' + Math.floor((t.y - y0) / k)); return q ? q.p : -1; };   // the card's letters name the parts
          const A = lets.find(t => t.s === 'A'), B = lets.find(t => t.s === 'B'); if (lets.length !== 2 || !A || !B || pAt(A) === pAt(B) || pAt(A) < 0 || pAt(B) < 0) return null;
          if (pAt(A) === 1) out.forEach(q => { q.p = 1 - q.p; }); }
        const parts = [0, 1].map(p => out.filter(q => q.p === p)), box = pc => { const c0 = Math.min(...pc.map(q => q.c)), c1 = Math.max(...pc.map(q => q.c)) + 1, r0 = Math.min(...pc.map(q => q.r)), r1 = Math.max(...pc.map(q => q.r)) + 1; return { c0, c1, r0, r1, ok: pc.length === (c1 - c0) * (r1 - r0) }; };
        const bx = parts.map(box); if (!bx.every(b => b.ok)) return null;
        const dv = new Set(bx.flatMap(b => [b.c1 - b.c0, b.r1 - b.r0]).concat([C, R])); if (labs.some(l => !dv.has(l.v))) return null;
        return { kind: 'parts', cells: out, bx, u, labeled: labs.length > 0 }; }
      if (lets.length) return null;
      if (full) { if (labs.length && labs.length !== 2) return null;
        if (labs.length === 2 && [labs[0].v, labs[1].v].sort((x, y) => x - y).join() !== [C, R].sort((x, y) => x - y).join()) return null;
        return { kind: 'rows', cells: out, a: C, b: R, u, labeled: labs.length === 2 }; }
      return labs.length ? null : { kind: 'count', cells: out, u };
    }
    const pg = [...S.querySelectorAll('polygon')]; if (pg.length !== 1 || S.querySelector('rect')) return null;
    const P = []; { const n = pg[0].getAttribute('points').trim().split(/[\s,]+/).map(Number); for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]); }
    if (P.some((p, i) => { const q = P[(i + 1) % P.length]; return Math.abs(p[0] - q[0]) > .5 && Math.abs(p[1] - q[1]) > .5; })) return null;   // square corners only
    // each label to its nearest side; the picture must be to scale
    const sides = P.map((p, i) => ({ p, q: P[(i + 1) % P.length], len: Math.hypot(P[(i + 1) % P.length][0] - p[0], P[(i + 1) % P.length][1] - p[1]) }));
    const dSeg = (l, sd) => { const dx = sd.q[0] - sd.p[0], dy = sd.q[1] - sd.p[1], t = Math.max(0, Math.min(1, ((l.x - sd.p[0]) * dx + (l.y - sd.p[1]) * dy) / (dx * dx + dy * dy))); return Math.hypot(l.x - sd.p[0] - t * dx, l.y - sd.p[1] - t * dy); };
    // try each scale a label and its nearest side give; every label then needs its own nearby side of the right length
    let sc = 0;
    for (const l0 of labs) { const s0 = sides.slice().sort((a, b) => dSeg(l0, a) - dSeg(l0, b))[0], c = s0.len / l0.v, used = new Set();
      const ok = labs.every(l => { const sd = sides.filter(x => !used.has(x) && Math.abs(x.len / c - l.v) < .12 && dSeg(l, x) < 90).sort((a, b) => dSeg(l, a) - dSeg(l, b))[0]; if (!sd) return false; used.add(sd); sd.v0 = l.v; return true; });
      if (ok) { sc = c; sides.forEach(x => { x.v = used.has(x) ? x.v0 : null; }); break; } }
    if (!sc) return null;
    const minX = Math.min(...P.map(p => p[0])), minY = Math.min(...P.map(p => p[1])), U = P.map(p => [Math.round((p[0] - minX) / sc), Math.round((p[1] - minY) / sc)]);
    if (U.some((p, i) => Math.abs(p[0] - (P[i][0] - minX) / sc) > .08 || Math.abs(p[1] - (P[i][1] - minY) / sc) > .08)) return null;
    if (P.length === 4) { if (labs.length !== 2 || lets.length || lines.length) return null;
      const C = Math.max(...U.map(p => p[0])), R = Math.max(...U.map(p => p[1])); if ([labs[0].v, labs[1].v].sort((x, y) => x - y).join() !== [C, R].sort((x, y) => x - y).join()) return null;
      return { kind: 'rect', a: C, b: R, u }; }
    if (P.length !== 6) return null;
    // an L shape: cut it at the inner corner, across or down; each rectangle needs a labeled side for its width and its height
    const lab = sides.filter(sd => sd.v != null).map(sd => ({ a: [Math.round((sd.p[0] - minX) / sc), Math.round((sd.p[1] - minY) / sc)], b: [Math.round((sd.q[0] - minX) / sc), Math.round((sd.q[1] - minY) / sc)], v: sd.v }));
    const xs = [...new Set(U.map(p => p[0]))].sort((a, b) => a - b), ys = [...new Set(U.map(p => p[1]))].sort((a, b) => a - b);
    if (xs.length !== 3 || ys.length !== 3) return null;
    const inside = (x, y) => { let c = false; for (let i = 0, j = U.length - 1; i < U.length; j = i++) { const [xi, yi] = U[i], [xj, yj] = U[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
    const known = (r, dim) => lab.some(L => { const hz = L.a[1] === L.b[1], lo = Math.min(L.a[dim === 'w' ? 0 : 1], L.b[dim === 'w' ? 0 : 1]), hi = Math.max(L.a[dim === 'w' ? 0 : 1], L.b[dim === 'w' ? 0 : 1]);
      if (dim === 'w') return hz && lo === r.x0 && hi === r.x1 && (L.a[1] === r.y0 || L.a[1] === r.y1);
      return !hz && lo === r.y0 && hi === r.y1 && (L.a[0] === r.x0 || L.a[0] === r.x1); });
    const tryCut = across => {
      const rs = []; const A = across ? ys : xs, B = across ? xs : ys;
      for (let i = 0; i < 2; i++) { const lo = A[i], hi = A[i + 1]; const cov = []; for (let j = 0; j < 2; j++) { const m = (B[j] + B[j + 1]) / 2, mm = (lo + hi) / 2; if (across ? inside(m, mm) : inside(mm, m)) cov.push(j); }
        if (!cov.length) return null; const b0 = B[Math.min(...cov)], b1 = B[Math.max(...cov) + 1]; rs.push(across ? { x0: b0, x1: b1, y0: lo, y1: hi } : { x0: lo, x1: hi, y0: b0, y1: b1 }); }
      if (!rs.every(r => known(r, 'w') && known(r, 'h'))) return null;
      return { rs, cut: across ? [[Math.min(rs[0].x0, rs[1].x0), ys[1]], [Math.max(rs[0].x1, rs[1].x1), ys[1]]] : [[xs[1], Math.min(rs[0].y0, rs[1].y0)], [xs[1], Math.max(rs[0].y1, rs[1].y1)]] };
    };
    const dl = lines.filter(l => l.dash); if (dl.length > 1 || lines.length > dl.length) return null;
    const cut = dl.length ? tryCut(Math.abs(dl[0].y1 - dl[0].y2) < .5) : tryCut(true) || tryCut(false); if (!cut) return null;
    if (lets.length) { if (lets.length !== 2) return null;   // the card's own letters name the 2 rectangles
      const inR = (t, r) => { const x = (t.x - minX) / sc, y = (t.y - minY) / sc; return x > r.x0 && x < r.x1 && y > r.y0 - .4 && y < r.y1 + .4; };
      const A = lets.find(t => t.s === 'A'), B = lets.find(t => t.s === 'B'); if (!A || !B) return null;
      if (inR(B, cut.rs[0]) && inR(A, cut.rs[1])) cut.rs.reverse(); else if (!(inR(A, cut.rs[0]) && inR(B, cut.rs[1]))) return null; }
    const cut1 = cut.cut;   // keep the shared edge only
    const sh = cut1[0][1] === cut1[1][1] ? [[Math.max(cut.rs[0].x0, cut.rs[1].x0), cut1[0][1]], [Math.min(cut.rs[0].x1, cut.rs[1].x1), cut1[0][1]]] : [[cut1[0][0], Math.max(cut.rs[0].y0, cut.rs[1].y0)], [cut1[0][0], Math.min(cut.rs[0].y1, cut.rs[1].y1)]];
    const cells = []; cut.rs.forEach((r, p) => cells.push(...arBlock(r.x1 - r.x0, r.y1 - r.y0, p, r.x0, r.y0)));
    return { kind: 'split', cells, rs: cut.rs, cut: sh, u };
  }
  const arSq = (w, u) => { const m = /\b(?:cm|mm|m|km)²/.exec(w) || /\bsquare (?:units|cm|mm|m|km|centimeters|meters|feet|inches|yards|miles)\b/.exec(w) || /\bsquares\b/.exec(w);
    return m ? m[0] : u ? `square ${u}` : 'square units'; };
  T.push({ id: 'area-rectangles', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), quick = ctx.mode === 'quick';
    if (!/^G[2-5]$/.test(G)) return null;
    if (/area-model|divide|multiply|translat|coordinat|scale|symmetr|pattern|movement|position|fraction|triangle|parallelogram|estimate|nets|compose|perimeter-on|formula/.test(L)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Area|Measures?|Measurement|Shape|Geometry)(?=[A-Z★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    if (!/\barea\b/i.test(w) && !(/Count all the squares/i.test(w) && /rectangle|area|square/.test(L))) return null;
    if (/True|False|Circle|Explain|Draw|Which|Who\b|\bsays?\b|right\?|missing|\?|Is the area|estimate|about|half squares?|triangle|parallelogram|perimeter|compare|[<>]|\border\b|same area|greater|smaller|factor|\d\/\d|\d\.\d|[½¼¾]|cost|how many tiles|another way|each area|Each shape|area model|Shade|Make a shape|Make the area|split \d|Use the split/i.test(w)) return null;
    const NU = String.raw`(\d+) ?${AR_U}`;
    const dimW = new RegExp(`${NU} (?:wide|long) and ${NU} (wide|long)`).exec(w), byW = new RegExp(`${NU} by ${NU}`).exec(w), byN = /\b(\d+) by (\d+) rectangle/.exec(w), rowsW = /(\d+) rows of (\d+) squares/.exec(w);
    let kind = null, a = 0, b = 0, u = '', pr = null, cut = null;
    const two = [...w.matchAll(new RegExp(`${NU} (?:long |wide )?(?:by|and) ${NU}(?: wide| long)?`, 'g'))];
    if (two.length === 2 && /cut out|cut-out|pond|path|grass|remaining|\bleft\b/i.test(w)) {
      const d = two.map(m => [+m[1], perU(m[2]), +m[3], perU(m[4])]); if (d.some(x => x[1] !== d[0][1] || x[3] !== d[0][1])) return null;
      [a, , b] = d[0]; u = d[0][1]; cut = [d[1][0], d[1][2]]; if (cut[0] >= a || cut[1] >= b) { if (cut[0] < b && cut[1] < a) { const t0 = a; a = b; b = t0; } else return null; } kind = 'cut'; }
    else if (two.length > 1) return null;
    else if (dimW) { if (perU(dimW[2]) !== perU(dimW[4])) return null; const first = /wide/.test(dimW[0].slice(0, dimW[0].indexOf(' and '))); a = first ? +dimW[3] : +dimW[1]; b = first ? +dimW[1] : +dimW[3]; u = perU(dimW[2]); kind = 'rect'; }
    else if (byW) { if (perU(byW[2]) !== perU(byW[4])) return null; a = +byW[1]; b = +byW[3]; u = perU(byW[2]); kind = 'rect'; }
    else if (byN && /grid/.test(w)) { a = +byN[1]; b = +byN[2]; u = (/\b(cm|m)\b grid/.exec(w) || [])[1] || ''; kind = 'rect'; }
    else if (rowsW) { a = +rowsW[2]; b = +rowsW[1]; kind = 'rows'; pr = { cells: arBlock(a, b), given: true }; }
    else if (ctx.el) { pr = arPicRead(ctx.el); if (!pr) return null; u = pr.u;
      if (pr.kind === 'rect' || pr.kind === 'rows' && pr.labeled) { kind = 'rect'; a = pr.a; b = pr.b; }
      else kind = pr.kind; }
    if (!kind) return null;
    if (kind === 'rect' && (!(a > 0 && b > 0) || a > 100 || b > 100)) return null;
    const sq = arSq(w, u), uw = u ? ` ${u}` : '', g2 = G === 'G2';
    const so = { text: sq === 'squares' ? 'So write the area: the number of squares.' : `So write the area in ${sq}.` };
    let make, see;
    if (kind === 'rect' || kind === 'rows' && pr.given) {
      const small = a <= 15 && b <= 15, cells = arBlock(a, b), lab = { top: `${a}${uw}`, side: `${b}${uw}` };
      const shape = o => small ? () => arDraw(cells, Object.assign({}, lab, o)) : () => perRect(a, b, u || 'units', {});
      const row = kind === 'rows' ? `There are ${b} rows of ${a} squares.` : `${b} rows of ${a} square${u ? ' ' + u : 's'}: ${a}${uw} along the top, ${b}${uw} down the side.`;
      const mul = g2 && b <= 6 ? `Add the rows: ${Array(b).fill(a).join(' + ')}.` : `Multiply: ${a} × ${b}.`;
      make = [{ text: `Cover the rectangle with square tiles in rows: no gaps, no overlaps.`, pic: small ? () => arDraw(cells.filter(q => q.r === 0 || q.c === 0), Object.assign({ frame: [a, b] }, lab)) : shape({}) },
        { text: 'Count the tiles in 1 row. Count the rows.', pic: shape({ mode: 'rows' }) }];
      see = [{ text: row, pic: shape({ mode: 'rows' }) }, { text: mul }, so];
      if (quick) return { type: 'area-rectangles', kind, make: [], see: [{ text: `${row} ${mul}`, pic: shape({ mode: 'rows' }) }] };
    } else if (kind === 'rows') {
      const cells = pr.cells;
      make = [{ text: 'Make the rectangle with square tiles. Put the tiles in rows.', pic: () => arDraw(cells, {}) },
        { text: 'Count the tiles in 1 row. Count the rows.', pic: () => arDraw(cells, { mode: 'rows' }) }];
      see = [{ text: 'Count the squares in the top row.', pic: () => arDraw(cells, { mode: 'row1' }) },
        { text: 'Count the rows. Every row has the same number of squares.', pic: () => arDraw(cells, { mode: 'rows' }) },
        { text: g2 ? 'Add the squares in each row.' : 'Multiply: the number of rows × the squares in a row.' }, so];
      if (quick) return { type: 'area-rectangles', kind, make: [], see: [{ text: `Count the squares in a row. Count the rows. ${g2 ? 'Add the rows.' : 'Multiply.'}`, pic: () => arDraw(cells, { mode: 'rows' }) }] };
    } else if (kind === 'count') {
      const cells = pr.cells;
      make = [{ text: 'Cover the shape with square tiles, 1 tile on each square. No gaps, no overlaps.', pic: () => arDraw(cells, {}) },
        { text: 'Take the tiles off 1 at a time and count them.', pic: () => arDraw(cells, { mode: 'dots' }) }];
      see = [{ text: 'Count the squares row by row. Put a dot on each square as you count it.', pic: () => arDraw(cells, { mode: 'dots' }) }, so];
      if (quick) return { type: 'area-rectangles', kind, make: [], see: [see[0]] };
    } else if (kind === 'parts' || kind === 'split') {
      const cells = pr.cells, dims = kind === 'split' ? pr.rs.map(r => [r.x1 - r.x0, r.y1 - r.y0]) : pr.bx.map(b => [b.c1 - b.c0, b.r1 - b.r0]);
      const named = kind === 'split' || pr.labeled;   // the sizes come from the labels
      const legend = named ? dims.map((d, i) => `${'AB'[i]}: ${d[0]}${uw} by ${d[1]}${uw}`) : null;
      const shared = (A, B) => A.r1 === B.r0 || B.r1 === A.r0 ? [[Math.max(A.c0, B.c0), A.r1 === B.r0 ? A.r1 : A.r0], [Math.min(A.c1, B.c1), A.r1 === B.r0 ? A.r1 : A.r0]]
        : A.c1 === B.c0 || B.c1 === A.c0 ? [[A.c1 === B.c0 ? A.c1 : A.c0, Math.max(A.r0, B.r0)], [A.c1 === B.c0 ? A.c1 : A.c0, Math.min(A.r1, B.r1)]] : null;
      const cutO = kind === 'split' ? pr.cut : shared(pr.bx[0], pr.bx[1]);
      const pic = o => () => arDraw(cells, Object.assign({ mode: 'parts', cut: cutO, grid: kind === 'parts' || dims.every(d => d[0] <= 12 && d[1] <= 12) }, o));
      make = [{ text: 'Cover the shape with square tiles. Use one color for each rectangle.', pic: pic({}) },
        { text: 'Count the tiles of each color. Put the 2 counts together.' }];
      see = [{ text: 'Split the shape into 2 rectangles, A and B.', pic: pic({ legend }) },
        { text: named ? `Find the area of each rectangle: A is ${dims[0][0]} × ${dims[0][1]}, B is ${dims[1][0]} × ${dims[1][1]}.` : 'Find the area of each rectangle: the rows × the squares in a row.' },
        { text: 'Add the area of A and the area of B.' }, so];
      if (quick) return { type: 'area-rectangles', kind, make: [], see: [see[1]] };
    } else if (kind === 'cut') {
      const [c, d] = cut;
      make = [{ text: `Make the whole rectangle with square tiles. Take away the tiles for the part cut out.`, pic: () => arCut(a, b, c, d, u) },
        { text: 'Count the tiles that are left.' }];
      see = [{ text: `Find the area of the whole rectangle: ${a} × ${b}.`, pic: () => arCut(a, b, c, d, u) },
        { text: `Find the area of the part cut out: ${c} × ${d}.` }, { text: 'Take the part cut out away from the whole.' }, so];
      if (quick) return { type: 'area-rectangles', kind, make: [], see: [see[0]] };
    } else return null;
    return { type: 'area-rectangles', kind, make, see };
  } });

  /* ---------------------------------------------------------------- decimal-place-value: tenths, hundredths and thousandths on a place value chart (G3-G5)
     "Write the number" from the card's own chart of place value counters (1, 0.1, 0.01, 0.001) or digits, "Write the
     number: 3 ones, 0 tenths, 4 hundredths", "Write 7 tenths as a decimal", sums of place values ("5 + 0.3 + 0.008 =",
     "6/10 + 2/100 + 5/1000 ="), "Partition 3.45 into ones, tenths and hundredths" / "0.137 = 0.1 + __ + __" and "What is
     the value of the 7 in 3.07?". Exchanges (13 tenths, 26 hundredths), renaming (7 tenths as hundredths), number lines,
     claims, choices, cards, compare and order, rounding, money, number words and calculations are left out.
     Make it (always open): place value counters on a place value mat with a decimal point, one column for each place.
     See it: a place value chart with a dashed box in each place the child fills (0 for an empty place) or the number's
     digits with the asked digit ringed or a dashed box under each digit for its value. One So line. The number, a value
     or a part is never shown. */
  const DP_PL = { 'tens?': 1, 'ones?': 0, 'tenths?': -1, 'hundredths?': -2, 'thousandths?': -3 };
  const dpPlace = w => { for (const [re, k] of Object.entries(DP_PL)) if (new RegExp(`^${re}$`, 'i').test(w)) return k; return null; };
  // a one-row chart hi..lo with the decimal point: cells {k: digit | '' (dashed box) | null}; o.under: dashed boxes under these places; o.ring
  function dpChart(hi, lo, cells, o) {
    o = o || {}; const cols = []; for (let k = hi; k >= lo; k--) cols.push(k);
    const CW = Math.min(100, Math.floor(560 / cols.length)), X0 = 20, head = 34, rh = 70, Y0 = o.ring != null ? 14 : 8, W = X0 * 2 + cols.length * CW, xk = k => X0 + (hi - k) * CW;
    const H = Y0 + head + rh + (o.under ? 80 : 12); let s = '';
    cols.forEach(k => { const x = xk(k), v = cells[k];
      s += `<rect x="${x}" y="${Y0}" width="${CW}" height="${head}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, Y0 + head / 2 + 1, P10_HD[k], { size: 18, fill: P10_COL[k] });
      s += `<rect x="${x}" y="${Y0 + head}" width="${CW}" height="${rh}" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      if (v === '') s += `<rect x="${x + CW / 2 - 22}" y="${Y0 + head + 9}" width="44" height="52" rx="6" fill="#fff" stroke="${GOLD}" stroke-width="2.6" stroke-dasharray="6 4"/>`;
      else if (v != null) s += txt(x + CW / 2, Y0 + head + rh / 2 + 2, v, { size: 38, w: 800 });
      if (o.under && o.under.includes(k)) { const bw = Math.min(CW - 8, 84); s += `<rect x="${x + CW / 2 - bw / 2}" y="${Y0 + head + rh + 18}" width="${bw}" height="48" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="6 4"/>`; } });
    if (lo < 0 && hi >= 0) s += `<circle cx="${xk(0) + CW}" cy="${Y0 + head + rh - 12}" r="6.5" fill="${INK}"/>`;   // the decimal point
    if (o.ring != null) s += `<rect x="${xk(o.ring) + 3}" y="${Y0 - 8}" width="${CW - 6}" height="${head + rh + 16}" rx="12" fill="none" stroke="${GOLD}" stroke-width="4.5"/>`;
    return svg(W, H, s);
  }
  // the card's chart of place value counters: {k: count}, or null
  function dpCntRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const HD = { Tens: 1, Ones: 0, Tenths: -1, Hundredths: -2, Thousandths: -3, T: 1, O: 0, t: -1, h: -2, th: -3 }, CV = { 10: 1, 1: 0, '0.1': -1, '0.01': -2, '0.001': -3 };
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], T = [...S.querySelectorAll('text')].map(x => ({ s: x.textContent.trim(), x: +x.getAttribute('x') || 0, y: +x.getAttribute('y') || 0 })).filter(x => x.s);
    const hs = T.filter(x => x.s in HD), cs = T.filter(x => x.s in CV && !(x.s in HD));
    if (hs.length < 2 || !cs.length || [...S.querySelectorAll('circle')].filter(x => +x.getAttribute('r') >= 8).length !== cs.length) return null;   // the decimal point is a small dot
    if (T.some(x => !(x.s in HD) && !(x.s in CV) && !/^(tens|ones|tenths|hundredths|thousandths|and|The number is|The decimal is)[,.]?$/i.test(x.s))) return null;
    if (new Set(hs.map(h => h.s)).size !== hs.length) return null;
    const cnt = {}; hs.forEach(h => { cnt[HD[h.s]] = 0; });
    for (const c of cs) { const h = hs.slice().sort((a, b) => Math.abs(a.x - c.x) - Math.abs(b.x - c.x))[0]; if (HD[h.s] !== CV[c.s] || c.y < h.y) return null; cnt[HD[h.s]]++; }
    const ks = Object.keys(cnt).map(Number), hi = Math.max(...ks), lo = Math.min(...ks);
    if (lo >= 0 || hi < 0 || ks.length !== hi - lo + 1 || Object.values(cnt).some(n => n > 9)) return null;
    return cnt;
  }
  T.push({ id: 'decimal-place-value', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), quick = ctx.mode === 'quick';
    if (!/^G[3-5]$/.test(G)) return null;
    if (/add|subtract|multiply|divide|round|order|compare|money|percent|sequence|number-line|flexib|equivalent|halves|make-a-whole/.test(L)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Place value|Decimals?|Partition(?:ing)?|Value)(?=[A-Z★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    if (/True|False|Yes\s*No|\bsays?\b|right\?|correct\?|Agree|Explain|Circle|Which|Draw|cards?\b|in words|words?\b|number line|arrow|round|greater|smallest|greatest|smaller|order|compare|more than|less than|Exchange|another way|in 2 ways|part-whole|as hundredths|as tenths|as thousandths|tenths? =|hundredths? =|thousandths? =|−|[×÷]|\bQR\b|\bdh\b|riyals?|\$|\b(cm|m|km|kg|g|mL|L)\b|Count in|Complete the expanded|shaded|square|missing/i.test(w)) return null;
    if (/\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|forty|fifty)\b/i.test(w)) return null;
    const NUM = /(?<![\d.])\d+(?:\.\d+)?(?![\d.]*\d)/g, nums = s => String(s).match(NUM) || [];
    const dig = n => p10Dig(String(n)), pwN = (k, n) => P10_W[k][n === 1 ? 0 : 1];
    const fracV = s => { const m = /^(\d)\/(10|100|1000)$/.exec(s); return m ? (+m[1] / +m[2]).toFixed(String(m[2]).length - 1) : s; };
    let kind = null, c = null, n = '', dg = '', parts = [];
    const vM = /(?:value of the|What is the) (\d) (?:in |digit in )(\d+\.\d+)|What is the (\d) worth in (\d+\.\d+)|In (\d+\.\d+), what is the (\d) worth/i.exec(w);
    const cnts = [...w.matchAll(/\b(\d+) (tens?|ones?|tenths?|hundredths?|thousandths?)\b/gi)];
    const asDec = /^Write (\d) (tenths?|hundredths?|thousandths?) as a decimal\.?$/i.exec(w);
    const sumM = /((?:\d+(?:\.\d+)?|\d\/(?:10|100|1000))(?:\s*\+\s*(?:\d+(?:\.\d+)?|\d\/(?:10|100|1000))){1,4})\s*=\s*$/.exec(w);
    const partM = /^Partition (\d+\.\d+)(?: into (?:ones|tens), tenths(?:,)? and (?:hundredths|thousandths)| into ones, tenths, hundredths and thousandths)?\.?$/i.exec(w) || /^(?:Partition (\d+\.\d+)\. Complete\. )?(\d+\.\d+) =((?:\s*(?:\d+(?:\.\d+)?)?\s*\+)+\s*(?:\d+(?:\.\d+)?)?)\s*$/.exec(w);
    if (vM) {
      dg = vM[1] || vM[3] || vM[6]; n = vM[2] || vM[4] || vM[5];
      if (n.split(dg).length !== 2) return null; kind = 'value';
    } else if (asDec) { c = { 0: 0 }; const k = dpPlace(asDec[2]); for (let q = -1; q > k; q--) c[q] = 0; c[k] = +asDec[1]; kind = 'compose';
    } else if (cnts.length >= 2 && cnts.some(m => dpPlace(m[2]) < 0)) {
      if (nums(w.replace(/\b\d+ (tens?|ones?|tenths?|hundredths?|thousandths?)\b/gi, '')).length || /=/.test(w)) return null;
      c = {}; for (const m of cnts) { const k = dpPlace(m[2]), v = +m[1]; if (k == null || v > 9 || c[k] != null) return null; c[k] = v; }
      if (!/number|decimal|Write/i.test(w)) return null;
      kind = 'compose';
    } else if (sumM && !partM) {
      const ps = sumM[1].split('+').map(x => fracV(x.trim())); if (ps.some(p => /\//.test(p))) return null;
      c = {}; for (const p of ps) { const pd = dig(p), nz = Object.keys(pd).map(Number).filter(k => pd[k]); if (nz.length !== 1 || c[nz[0]] != null) return null; c[nz[0]] = pd[nz[0]]; }
      if (Math.min(...Object.keys(c).map(Number)) >= 0 || nums(w.replace(sumM[1], '')).length) return null;
      kind = 'standard'; parts = ps;
    } else if (partM) {
      n = partM[1] || partM[2]; const given = partM[3] ? nums(partM[3]) : [], d = dig(n);
      if (partM[1] && partM[2] && partM[1] !== partM[2]) return null;
      if (given.some(g => { const gd = dig(g), ks = Object.keys(gd).map(Number).filter(k => gd[k]); return ks.length !== 1 || d[ks[0]] !== gd[ks[0]]; })) return null;   // a given part that is not one digit's value
      kind = 'expanded';
    } else if (ctx.el && /^(Write the number|What number is on the chart|Look at the 2 charts)/i.test(w) && !/:/.test(w)) {
      const cc = dpCntRead(ctx.el);
      if (cc) { c = cc; kind = 'read'; }
      else { const rd = cmdPVRead(ctx.el); if (rd.length !== 1 || !/\./.test(rd[0])) return null; c = dig(rd[0]); kind = 'readd'; n = rd[0]; }
    }
    if (!kind) return null;
    const tool = 'place value counters (1, 0.1, 0.01, 0.001)';
    let make = [], see = [];
    if (kind === 'compose' || kind === 'standard' || kind === 'read') {
      const ks = Object.keys(c).map(Number), hi = Math.max(0, ...ks), lo = Math.min(...ks);
      if (lo < -3 || hi > 1) return null;
      const miss = [], cells = {}, cnt = {}; for (let k = hi; k >= lo; k--) { if (!c[k]) miss.push(k); cells[k] = ''; cnt[k] = c[k] || 0; }
      const order = ks.filter(k => c[k] != null).sort((a, b) => b - a);
      const say = kind === 'standard' ? parts.map(p => { const pd = dig(p), k = +Object.keys(pd).find(q => pd[q]); return `${p} is ${pd[k]} ${pwN(k, pd[k])}`; }) : order.map(k => `${c[k]} ${pwN(k, c[k])}`);
      const str = () => { let s = ''; for (let k = hi; k >= lo; k--) { if (k === -1) s += '.'; s += cnt[k]; } return s.replace(/^0+(?=\d)/, ''); };
      const mk = o => () => cmdChart([str()], Object.assign({ mode: 'cnt' }, o));
      const emptTxt = miss.length ? ` No ${miss.map(k => pwN(k, 2)).join(' or ')}: write 0 there.` : '';
      make = [{ text: kind === 'read' ? `Put ${tool} on a place value mat, the same as the chart.` : kind === 'compose' ? `Put ${cmdList(say)} on a place value mat with ${tool}.` : `Make each part with ${tool}: ${cmdList(say)}.`, pic: mk({}) },
        { text: `Count the counters in each place, from the left.${miss.length ? ` The ${cmdList(miss.map(k => pwN(k, 2)))} place${miss.length > 1 ? 's are' : ' is'} empty.` : ''}`, pic: mk({}) }];
      see = [{ text: `${kind === 'standard' ? 'Write each digit' : 'Write each count'} in its place in a place value chart.${emptTxt}`, pic: () => dpChart(hi, lo, cells, {}) },
        { text: 'So read the digits from the left and write the number. Put the decimal point after the ones.' }];
    } else if (kind === 'readd') {
      const d = c, ks = Object.keys(d).map(Number), hi = Math.max(0, ...ks), lo = Math.min(...ks), cells = {}; for (let k = hi; k >= lo; k--) cells[k] = d[k] != null ? d[k] : 0;
      make = [{ text: `Show each digit with ${tool}: the digit tells how many counters go in that column.`, pic: () => cmdChart([n], { mode: 'cnt' }) },
        { text: 'Count the counters in each place, from the left.', pic: () => cmdChart([n], { mode: 'cnt' }) }];
      see = [{ text: 'Read the digits from the left. The decimal point goes between the ones and the tenths.', pic: () => dpChart(hi, lo, cells, {}) },
        { text: 'So write the number.' }];
    } else if (kind === 'expanded') {
      const d = dig(n), ks = Object.keys(d).map(Number), hi = Math.max(0, ...ks), lo = Math.min(...ks), nz = ks.filter(k => d[k]).sort((a, b) => b - a), z = ks.filter(k => !d[k] && k < hi);
      const mk = o => () => cmdChart([n], Object.assign({ mode: 'cnt', labs: [n] }, o));
      make = [{ text: `Make ${n} with ${tool}.`, pic: mk({}) },
        { text: `Count the counters in each place. What is each group of counters worth?${z.length ? ` There are no ${cmdList(z.map(k => pwN(k, 2)))}.` : ''}`, pic: mk({}) }];
      see = [{ text: `Write ${n} in a place value chart. Under each digit, write what it is worth.${z.length ? ' A 0 is worth nothing: leave it out.' : ''}`, pic: () => dpChart(hi, lo, d, { under: nz }) },
        { text: `So write ${n} = ${nz.map(k => { const g = (partM[3] ? nums(partM[3]) : []).find(x => { const gd = dig(x); return gd[k] && Object.keys(gd).filter(q => gd[q]).length === 1; }); return g || '☐'; }).join(' + ')}.` }];
    } else {   // value
      const d = dig(n), ks = Object.keys(d).map(Number), hi = Math.max(0, ...ks), lo = Math.min(...ks), k = +Object.keys(d).find(q => String(d[q]) === dg);
      const mk = o => () => cmdChart([n], Object.assign({ mode: 'cnt', labs: [n] }, o));
      make = [{ text: `Make ${n} with ${tool}.`, pic: mk({}) },
        { text: `Find the ${dg} counters. Which counters are they? What are they worth together?`, pic: mk({ ring: k }) }];
      see = [{ text: `Write ${n} in a place value chart. Ring the ${dg}. Which place is it in?`, pic: () => dpChart(hi, lo, d, { ring: k }) },
        { text: `So write the value of the ${dg}.` }];
    }
    if (quick) return { type: 'decimal-place-value', kind, make: [], see: [see[0]] };
    return { type: 'decimal-place-value', kind, make, see };
  } });

  /* ---------------------------------------------------------------- tell-time: tell the time on an analog clock, and draw the hands (K-G3)
     "What time is it? It is half past ." / "Write the time. minutes to" / "Write the time on the digital clock. :" from the
     card's own clock (its label "clock showing 2:30", or its 2 hands), and "Draw the hands. Show quarter to 9 / 4:30 / 20
     minutes past 6" (or the time on the card's digital clock). Choices, claims, ordering, a.m. and p.m., the 24-hour clock,
     durations and stories are left out.
     Make it (always open): a geared clock: turn the long hand from the 12 and watch the short hand move with it.
     See it: the clock with the long hand picked out and a gold arc from the 12 (counted in 5s; back from the 12 for "to"), then
     the short hand picked out; for drawing, an empty clock with the 5-minute counts round the edge. One So line. The time is
     never said for a clock the child reads, and the hands are never drawn for a time the child draws. */
  // a clock face at h:m; o.hands 'both' | 'none'; o.pick 'min' | 'hour' (that hand bold, the other pale); o.arc [from, to] minutes; o.five: 5-minute counts outside
  function ttClock(h, m, o) {
    o = o || {}; const cx = 190, cy = 180, R = 120, P = (mn, r) => [cx + r * Math.sin(mn / 60 * 2 * Math.PI), cy - r * Math.cos(mn / 60 * 2 * Math.PI)];
    let s = defs;
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#fff" stroke="${INK}" stroke-width="5"/>`;
    for (let i = 0; i < 60; i++) { const [ax, ay] = P(i, R - 3), [bx, by] = P(i, R - (i % 5 ? 10 : 18)); s += `<line x1="${ax}" y1="${ay}" x2="${bx}" y2="${by}" stroke="${INK}" stroke-width="${i % 5 ? 1.5 : 3}"/>`; }
    for (let k = 1; k <= 12; k++) { const [x, y] = P(k * 5, R - 32); s += txt(x, y + 1, k, { size: 24 }); }
    if (o.five) for (let k = 0; k < 12; k++) { const [x, y] = P(k * 5, R + 26); s += txt(x, y + 1, o.back ? (60 - k * 5) % 60 : k * 5, { size: 17, w: 600, fill: '#6E4300' }); }
    if (o.arc) { const [a, b] = o.arc, [ax, ay] = P(a, R + 10), [bx, by] = P(b, R + 10);
      s += `<path d="M${ax} ${ay}A${R + 10} ${R + 10} 0 ${b - a > 30 ? 1 : 0} 1 ${bx} ${by}" fill="none" stroke="${GOLD}" stroke-width="6" stroke-linecap="round"/>`;
      const [tx, ty] = o.back ? [ax, ay] : [bx, by], t = (o.back ? a : b) / 60 * 2 * Math.PI, d = o.back ? -1 : 1;   // the arrow head at the end it moves to
      s += `<path d="M${tx} ${ty}l${(-Math.cos(t) * 9 - Math.sin(t) * 12 * d).toFixed(1)} ${(-Math.sin(t) * 9 + Math.cos(t) * 12 * d).toFixed(1)}M${tx} ${ty}l${(Math.cos(t) * 9 - Math.sin(t) * 12 * d).toFixed(1)} ${(Math.sin(t) * 9 + Math.cos(t) * 12 * d).toFixed(1)}" stroke="${GOLD}" stroke-width="5" stroke-linecap="round"/>`; }
    if (o.hands !== 'none') { const [hx, hy] = P(((h % 12) + m / 60) * 5, R * .5), [mx, my] = P(m, R * .78);
      const hc = o.pick === 'min' ? '#B8C4D4' : BLUE, mc = o.pick === 'hour' ? '#F2B8B8' : RED;
      s += `<line x1="${cx}" y1="${cy}" x2="${hx}" y2="${hy}" stroke="${hc}" stroke-width="11" stroke-linecap="round"/><line x1="${cx}" y1="${cy}" x2="${mx}" y2="${my}" stroke="${mc}" stroke-width="6.5" stroke-linecap="round"/>`; }
    s += `<circle cx="${cx}" cy="${cy}" r="8" fill="${INK}"/>`;
    return svg(380, 360, s);
  }
  // the card's analog clock: [h, m] from its label, or from its 2 hands
  function ttRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], lab = /clock showing (\d{1,2}):(\d{2})$/.exec(S.getAttribute('aria-label') || '');
    if (lab) return [+lab[1], +lab[2]];
    const C = [...S.querySelectorAll('circle')].sort((a, b) => b.getAttribute('r') - a.getAttribute('r'))[0]; if (!C || S.querySelectorAll('text').length !== 12) return null;
    const cx = +C.getAttribute('cx'), cy = +C.getAttribute('cy'), R = +C.getAttribute('r');
    const hands = [...S.querySelectorAll('line')].map(l => [+l.getAttribute('x1'), +l.getAttribute('y1'), +l.getAttribute('x2'), +l.getAttribute('y2')])
      .map(([a, b, c, d]) => Math.hypot(a - cx, b - cy) < 3 ? [c, d] : Math.hypot(c - cx, d - cy) < 3 ? [a, b] : null).filter(Boolean)
      .map(([x, y]) => ({ len: Math.hypot(x - cx, y - cy), ang: (Math.atan2(x - cx, cy - y) / (2 * Math.PI) * 60 + 60) % 60 })).filter(q => q.len > R * .25);
    if (hands.length !== 2 || Math.abs(hands[0].len - hands[1].len) < R * .08) return null;
    hands.sort((a, b) => b.len - a.len);
    const m = Math.round(hands[0].ang) % 60, hf = hands[1].ang / 5 - m / 60; let h = Math.round(hf); if (Math.abs(hf - h) > .25) return null;
    h = ((h % 12) + 12) % 12 || 12; return [h, m];
  }
  const TT_N = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12 };
  // a time in the words: [h, m] or null
  function ttWords(w) {
    let m;
    if ((m = /\b(\d{1,2}):(\d{2})\b/.exec(w))) return +m[1] >= 1 && +m[1] <= 12 && +m[2] < 60 ? [+m[1], +m[2]] : null;
    if ((m = /\b(\d{1,2}) o[’']clock\b/i.exec(w))) return [+m[1], 0];
    if ((m = /\bhalf past (\d{1,2})\b/i.exec(w))) return [+m[1], 30];
    if ((m = /\bquarter past (\d{1,2})\b/i.exec(w))) return [+m[1], 15];
    if ((m = /\bquarter to (\d{1,2})\b/i.exec(w))) return [(+m[1] + 10) % 12 + 1, 45];
    if ((m = /\b(\d{1,2}) minutes? past (\d{1,2})\b/i.exec(w))) return +m[1] < 60 ? [+m[2], +m[1]] : null;
    if ((m = /\b(\d{1,2}) minutes? to (\d{1,2})\b/i.exec(w))) return +m[1] < 60 ? [(+m[2] + 10) % 12 + 1, 60 - +m[1]] : null;
    return null;
  }
  T.push({ id: 'tell-time', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^(K|G[1-3])$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Time|Clocks?|Telling the time)(?=[A-Z★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    if (/True|False|\bsays?\b|right\?|correct\?|Explain|wrong|Circle|Which|Order|earliest|latest|a\.m\.|p\.m\.|morning|evening|night|midnight|noon|24-hour|starts?|ends?|lasts?|later|earlier|before|after|takes|How long|duration|\d+ hours?|seconds|ways|same as|Complete the sentences|points to|Find the minutes/i.test(w)) return null;
    let kind = null, h = 0, m = 0, frame = '';
    const draw = /^Draw the hands(?: to show| on the clock)?\.? (?:Show )?(.*)$/i.exec(w);
    if (draw) {
      let tm = ttWords(draw[1]);
      if (!tm && /^the time\.?$/i.test(draw[1]) && ctx.el) { const dg = [...ctx.el.querySelectorAll('svg text')].map(x => x.textContent.trim()).filter(x => /^\d{1,2}:\d{2}$/.test(x)); if (dg.length === 1) tm = ttWords(dg[0]); }
      if (!tm || !/^(\d{1,2}:\d{2}|\d{1,2} o[’']clock|(half|quarter) (past|to) \d{1,2}|\d{1,2} minutes? (past|to) \d{1,2}|the time)\.?$/i.test(draw[1].trim())) return null;
      [h, m] = tm; kind = 'draw';
      frame = /\bto\b/i.test(draw[1]) ? 'to' : /:/.test(draw[1]) || /the time/i.test(draw[1]) ? 'dig' : 'past';
    } else if (/^(What time is it|Write the time|What time does the clock show|The hands show a time)/i.test(w) && ctx.el) {
      if (ttWords(w)) return null;
      const tm = ttRead(ctx.el); if (!tm) return null; [h, m] = tm; kind = 'read';
      frame = /minutes to|quarter to|\bto\s*$/i.test(w) ? 'to' : /:/.test(w) ? 'dig' : /minutes past|quarter past|half past|o[’']clock|past/i.test(w) ? 'past' : m === 0 ? 'past' : 'any';
      if (/past to|past or to/i.test(w)) frame = m > 30 ? 'to' : 'past';
      if (frame === 'to' && m <= 30 || frame === 'past' && m > 30 && !/:/.test(w) && /minutes past|quarter past|half past/i.test(w)) return null;   // the card's frame does not fit its clock
      if (frame === 'any') frame = m > 30 && G !== 'K' ? 'to' : 'past';
    }
    if (!kind) return null;
    const to = frame === 'to' && m > 30, mins = to ? 60 - m : m, nice = m % 5 === 0, hr = to ? h % 12 + 1 : h;
    const count = nice ? `Count in 5s` : `Count in 5s, then in 1s,`;
    const named = frame === 'dig' && kind === 'read' ? '' : m === 0 ? 'o’clock' : m === 30 && !/minutes/i.test(w) ? 'half past' : m === 15 && !/minutes/i.test(w) ? 'quarter past' : m === 45 && !/minutes/i.test(w) && frame !== 'dig' ? 'quarter to' : '';
    let make, see;
    if (kind === 'read') {
      const minTxt = named ? 'Find the long hand. At the 12 it is o’clock, at the 6 half past, at the 3 quarter past, at the 9 quarter to.'
        : to ? `Find the long hand. ${count} back from the 12 to the long hand: that many minutes to.` : `Find the long hand. ${count} from the 12 to the long hand: that many minutes past.`;
      const hrTxt = to ? 'Find the short hand. It has not reached the next number yet: that number is the hour you say after "to".'
        : 'Find the short hand. The hour is the number it is on or has just passed.';
      make = [{ text: 'Set a geared clock to the same time as the card.', pic: () => ttClock(h, m, {}) },
        { text: m ? `Turn the long hand back to the 12, then forward again, ${nice ? 'counting in 5s' : 'counting in 5s, then 1s'}. Watch the short hand move with it.` : 'Turn the long hand once round from the 12 to the 12. Watch the short hand move on to the next number.', pic: () => ttClock(h, m, {}) }];
      see = [{ text: minTxt, pic: () => ttClock(h, m, { pick: 'min', arc: m && !named ? (to ? [m, 60] : [0, m]) : null, back: to }) },
        { text: hrTxt, pic: () => ttClock(h, m, { pick: 'hour' }) },
        { text: frame === 'dig' ? 'So write the hour, then the minutes past the hour (2 digits) after the colon.' : 'So write the time.' }];
    } else {
      const minTxt = m === 0 ? 'Long hand first: for o’clock it points straight up to the 12.' : named === 'half past' ? 'Long hand first: half past is half way round, so it points straight down.'
        : named === 'quarter past' ? 'Long hand first: quarter past is a quarter of the way round from the 12.' : named === 'quarter to' ? 'Long hand first: quarter to is a quarter of the way back from the 12.'
        : to ? `Long hand first: ${count.toLowerCase()} back from the 12 until you reach ${mins} minutes.` : `Long hand first: ${count.toLowerCase()} from the 12 until you reach ${mins} minutes.`;
      const hrTxt = m === 0 ? `Then the short hand: it points to the ${h}.` : to ? `Then the short hand: it is close to the ${hr}, just before it.` : m === 30 ? `Then the short hand: half way between the ${h} and the next number.` : `Then the short hand: just past the ${h}, on the way to the next number.`;
      make = [{ text: `Use a geared clock. Start at 12 o’clock. Turn the long hand ${m === 0 ? `round until the short hand points to the ${h}` : nice ? 'and count in 5s as it moves' : 'and count in 5s, then 1s, as it moves'}.`, pic: () => ttClock(12, 0, { five: true }) },
        { text: m === 0 ? 'Check: the long hand is back at the 12.' : 'Watch the short hand: it moves a little as the long hand goes round.' }];
      see = [{ text: minTxt, pic: () => ttClock(h, m, { hands: 'none', five: m !== 0 && !named, back: to }) }, { text: hrTxt }, { text: 'So draw the long hand, then the short hand.' }];
    }
    if (quick) return { type: 'tell-time', kind, make: [], see: [see[0]] };
    return { type: 'tell-time', kind, make, see };
  } });

  /* ---------------------------------------------------------------- money-calculation: add, subtract and give change with money (G1-G5)
     Qatari riyals and dirhams (100 dh = QR 1), written "QR 3 and 70 dh", "45 dh", "QR 4.50" or "56 riyals". Kinds: add
     ("QR 3 and 12 dh + QR 5 and 20 dh =", "Find the total cost" of 2 or 3 prices, "altogether"), take-away ("QR 6 − QR 3 and
     45 dh", count up, count back or in columns), change (a price and the money paid), left (has, spends or buys), difference
     ("Find the difference between", "How much more does Omar have?"), and the two-step stories change-2 (2 prices, then
     pay), left-2 (has, then 2 spends) and earn-spend (has, gets more, spends). Every amount must be in the words; prices in
     the card's picture, "each", sharing, true or false, circle, which, estimate and explain are left out.
     Make it: play money (notes for riyals, coins for dirhams): make the amounts, put them together and count, or pay and
     count up the change. See it: a riyals and dirhams chart (or columns), a number line counting up from the smaller amount
     with empty boxes on the jumps, or a bar model whose unknown part is "?". The answer is never shown before the So line. */
  const MC_NUM = String.raw`\d{1,3}(?:,\d{3})+|\d+`;
  const MC_AMT = new RegExp(String.raw`QR ?(${MC_NUM})(?:\.(\d\d))?(?: and (\d{1,2}) ?(?:dh|dirhams?)\b)?(?! ?(?:notes? of|coins?))|\b(${MC_NUM}) ?(?:dh|dirhams?)\b|\b(${MC_NUM}) riyals?\b`, 'g');
  const mcV = s => +String(s).replace(/,/g, '');
  // the amounts in the words: [{v (dirhams), q (riyal part, notes), d (dirham part, coins), f: 'qd' | 'qr' | 'dec' | 'dh' | 'w'}]
  function mcAmts(w) {
    const out = [];
    for (const m of w.matchAll(MC_AMT)) {
      if (m[1] != null) { const q = mcV(m[1]), d = m[2] != null ? +m[2] : m[3] != null ? +m[3] : 0; out.push({ v: q * 100 + d, q, d, f: m[2] != null ? 'dec' : m[3] != null ? 'qd' : 'qr', s: m[0], i: m.index }); }
      else if (m[4] != null) { const d = mcV(m[4]); out.push({ v: d, q: 0, d, f: /dirham/.test(m[0]) ? 'w' : 'dh', s: m[0], i: m.index }); }
      else { const q = mcV(m[5]); out.push({ v: q * 100, q, d: 0, f: 'w', s: m[0], i: m.index }); }
    }
    return out;
  }
  // play money for an amount: notes for the riyals, coins for the dirhams (biggest first)
  function mcItems(a) {
    const it = []; let q = a.q, d = a.d;
    [500, 200, 100, 50, 10, 5, 1].forEach(n => { while (q >= n) { it.push({ dh: n * 100, note: true }); q -= n; } });
    [50, 25, 10, 5, 1].forEach(c => { while (d >= c) { it.push({ dh: c, note: false }); d -= c; } });
    return it;
  }
  // rows of play money, each with its amount in a colored box at the left; null when there is too much money to draw
  function mcMoney(rows) {
    const its = rows.map(r => mcItems(r.a)); if (its.some(x => !x.length || x.length > 7)) return null;
    const bw = r => r.lab.length * 13 + 26, LW = Math.max(...rows.map(bw)) + 24, per = 5, W = LW + Math.min(per, Math.max(...its.map(x => x.length))) * 104 + 20; let s = defs, y0 = 0;
    rows.forEach((r, k) => { const y = 50 + y0, w = bw(r), c = r.col; y0 += Math.ceil(its[k].length / per) * 92;
      s += `<rect x="10" y="${y - 22}" width="${w}" height="44" rx="6" fill="${c === RED ? '#FDECEC' : c === BLUE ? '#E8F0FB' : '#fff'}" stroke="${c}" stroke-width="3"/>` + txt(10 + w / 2, y + 1, r.lab, { size: 22, fill: c });
      its[k].forEach((it, i) => { s += cmItem(it, LW + 56 + (i % per) * 104, y + Math.floor(i / per) * 84); }); });   // at most 5 a line: the picture stays big
    return svg(W, 18 + y0, s);
  }
  // a number line through pts (equal spaces: not to scale); o.back: the jumps go right to left and the end is an empty box,
  // o.jl: labels on the jumps (else empty boxes), o.F: the amount format. The first given number is red, the second blue.
  function mcLine(pts, o) {
    o = o || {}; const n = pts.length - 1, L = Math.max(...pts.map(v => o.F(v).length), ...(o.ends || []).map(x => x.length)), W = Math.max(520, 160 + n * (L > 9 ? 200 : 150)), x0 = 80, X = i => x0 + i * (W - 2 * x0) / n, Y = 130;
    let s = defs + `<line x1="${x0 - 40}" x2="${W - x0 + 40}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    pts.forEach((p, i) => { const x = X(i), end = i === 0 || i === n; s += `<line x1="${x}" x2="${x}" y1="${Y - 12}" y2="${Y + 12}" stroke="${INK}" stroke-width="${end ? 3.5 : 2.2}"/>`;
      const lab = o.ends && (i === 0 || i === n) ? o.ends[i ? 1 : 0] : o.F(p), fs = lab.length > 14 ? 15 : lab.length > 10 ? 17 : 20;
      if (o.back && i === 0) { const w = 90; s += `<rect x="${x - w / 2}" y="${Y + 20}" width="${w}" height="36" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`; }
      else if (o.back ? i === n : i === 0 || i === n) { const c = o.back ? RED : (o.cols || [RED, BLUE])[i ? 1 : 0], w = lab.length * fs * .6 + 18;
        s += `<rect x="${x - w / 2}" y="${Y + 20}" width="${w}" height="36" rx="6" fill="${c === RED ? '#FDECEC' : '#E8F0FB'}" stroke="${c}" stroke-width="2.4"/>` + txt(x, Y + 39, lab, { size: fs, fill: c }); }
      else s += txt(x, Y + 39, lab, { size: fs, w: 600, fill: '#444' }); });
    for (let i = 0; i < n; i++) { const [a, b] = o.back ? [X(i + 1), X(i)] : [X(i), X(i + 1)], mx = (a + b) / 2;
      s += `<path d="M${a} ${Y - 8}Q${mx} ${Y - 80} ${b} ${Y - 8}" fill="none" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>`;
      const jl = o.jl ? o.jl[o.back ? n - 1 - i : i] : '', w = jl ? Math.max(60, jl.length * 11 + 16) : 70;
      s += `<rect x="${mx - w / 2}" y="${Y - 96}" width="${w}" height="32" rx="7" fill="${jl ? '#FFE08A' : '#fff'}" stroke="${GOLD}" stroke-width="2.4"/>` + (jl ? txt(mx, Y - 79, jl, { size: 17, fill: '#6E4300' }) : ''); }
    return svg(W, 200, s);
  }
  // the points to count up from a to b: the next 10 dh (not for QR 4.50), the next riyal, then the riyals, then b (at most 4 jumps); qr: whole riyals, stop at the next QR 10
  function mcUp(a, b, qr, dec) {
    const pts = [a]; let c = a;
    (qr ? [1000] : dec ? [100] : [10, 100]).forEach(u => { const n = Math.ceil(c / u) * u; if (n > c && n < b) { pts.push(n); c = n; } });
    const mid = Math.floor(b / 100) * 100; if (!qr && mid > c && mid < b) pts.push(mid);
    pts.push(b); return pts;
  }
  // a column chart: rows of amounts (riyals | dirhams, or the digits of dirhams), the sign before the second row, an empty answer row
  function mcCols(rows, op, mode, cols) {
    const qd = mode === 'qd', cells = rows.map(r => qd ? [String(r.q), String(r.d).padStart(2, '0')] : String(r.v).split(''));
    const nc = qd ? 2 : Math.max(...cells.map(c => c.length)) + (op === '+' && !qd ? 1 : 0), cw = qd ? 120 : 64, x0 = 70, W = x0 + nc * cw + 30, top = qd ? 56 : 24; let s = '';
    if (!qd) { const H = ['O', 'T', 'H', 'Th']; for (let i = 0; i < nc; i++) s += txt(x0 + i * cw + cw / 2, 12, H[nc - 1 - i] || '', { size: 17, w: 600, fill: '#5F6B7A' }); }
    if (qd) ['riyals', 'dirhams'].forEach((h, i) => { s += `<rect x="${x0 + i * cw}" y="10" width="${cw}" height="40" fill="#EEF1F5" stroke="${INK}" stroke-width="2"/>` + txt(x0 + i * cw + cw / 2, 31, h, { size: 19 }); });
    cells.forEach((c, k) => { const y = top + 30 + k * 60, col = (cols || [RED, BLUE])[k];
      c.forEach((d, i) => { const ci = nc - c.length + i; s += txt(x0 + ci * cw + cw / 2, y, d, { size: 34, w: 800, fill: col }); });
      if (k === rows.length - 1) s += txt(x0 - 34, y, op, { size: 38, w: 800 }); });
    const ly = top + rows.length * 60 + 6; s += `<line x1="${x0 - 50}" x2="${x0 + nc * cw}" y1="${ly}" y2="${ly}" stroke="${INK}" stroke-width="3"/>`;
    for (let i = 0; i < nc; i++) s += `<rect x="${x0 + i * cw + cw / 2 - (qd ? 34 : 22)}" y="${ly + 10}" width="${qd ? 68 : 44}" height="48" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.4" stroke-dasharray="6 4"/>`;
    return svg(W, ly + 70, s);
  }
  // how to put down the money when counting up from a to b
  const mcPut = (a, b) => !a.d && !b.d ? 'Put down notes, one at a time.' : b.v <= 100 ? 'Put down coins, one at a time.' : 'Put down coins first, then notes.';
  T.push({ id: 'money-calculation', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^G[1-5]$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Money|Count money)(?=[A-Z0-9])/, '').replace(/^[★\s]+/, '').replace(/\s+/g, ' ').trim().replace(/ 1\. QR 2\. QR$/, '');
    if (!/\bQR\b|\bdh\b|riyals?\b|dirhams?\b/.test(w)) return null;
    if (/True|False|\bsays?\b|Explain|wrong|right\?|correct|Circle|Which|choose|Estimate|about|round|enough|\bcan\b|could|each|share|half|double|×|÷|times|cheaper|dearer|more than|less than|missing|bar model|this money|these|notes? of|coins? of|\bnotes?\b(?! *\.)|coins?\b|\bcount on or\b|convert|exchange|=\s*QR and dh\s*=|\bpart\b|price list|menu|\d+ (?:[a-z]+ )?(?:items|things|books|caps|drinks|pencils|tickets)\b/i.test(w.replace(/\b(?:a|the) QR ?\d+ note\b/g, 'QR'))) return null;
    const A = mcAmts(w); if (A.length < 2 || A.length > 8) return null;
    // the words with each amount as @k; nothing else may hold a number (but a scaffold after the question, of given numbers)
    let S = '', last = 0; A.forEach((a, k) => { S += w.slice(last, a.i) + '@' + k; last = a.i + a.s.length; }); S += w.slice(last);
    S = S.replace(/\b(?:a|the) (@\d) note\b/g, '$1').replace(/\bwith a (@\d) note\b/g, 'with $1');
    const fmts = new Set(A.map(a => a.f));
    if (fmts.has('w') && fmts.size > 1) return null;   // "56 riyals" with "QR 5": not one style
    const gv = new Set(); A.forEach(a => { gv.add(String(a.q)); gv.add(String(a.d)); gv.add(String(a.v)); gv.add(fmt(a.v)); gv.add(fmt(a.q)); });
    const qOk = (tail) => { if (!/^[\s=+−\-_:.,]*(?:(?:QR|dh|and|riyals|dirhams|total|Total|Change|change|left|\d[\d,]*)[\s=+−\-_:.,]*)*$/.test(tail)) return false;
      return (tail.match(/\d[\d,]*/g) || []).every(x => gv.has(x.replace(/,$/, ''))); };
    let kind = null, P = [], H = [], Y = [], Sp = [], Gn = [], op = null, how = '', name = '';
    const at = s => A[+s.slice(1)];
    // ---- a bare sum: "Add the money. QR 3 and 12 dh + QR 5 and 20 dh = QR and dh", "Count up to subtract. 500 dh − 252 dh dh"
    const PRE = /^(?:(Add|Subtract)(?: the money)?\.|Find the total cost\.|(Add|Subtract) in columns\.(?: Use dirhams\.)?|Count on to find the difference\.|Count back on the number line\.(?: Write the answer\.)?|Count up to subtract\.|How much money\?|Find the difference\.)?\s*/;
    let m = PRE.exec(S), rest = S.slice(m[0].length);
    let b = /^(@\d) ?([+−\-]|and) ?(@\d)(?:\s*=)?(.*)$/.exec(rest);
    if (b && A.length === 2 && (b[2] !== 'and' || /^How much money/.test(S)) && qOk(b[4])) {
      op = b[2] === 'and' ? '+' : b[2] === '+' ? '+' : '−'; P = [at(b[1]), at(b[3])];
      if (b[2] === 'and' && !P.every(a => a.f === 'qr')) return null;
      kind = op === '+' ? 'add' : 'take-away'; how = /count back/i.test(S) ? 'back' : /in columns/i.test(S) ? 'cols' : /count (up|on)/i.test(S) ? 'up' : '';
      if (op === '−' && P[0].v <= P[1].v) return null;
    }
    if (!kind && (m = /^Find the difference between (@\d) and (@\d)\.?(.*)$/.exec(S)) && A.length === 2 && qOk(m[3])) {
      P = [at(m[1]), at(m[2])].sort((x, y) => y.v - x.v); if (P[0].v === P[1].v) return null; kind = 'difference'; }
    if (!kind) {
      // ---- a story: one sentence at a time
      const qm = /^(.*?[.?])\s*((?:How much|Find (?:the|her|his) (?:total|change)|1\. Find the total cost|Count on to find the change)[^?]*?[.?]|Subtract in columns(?: to find the change)?\.(?=\s*$))(?:\s*(?:2\. Find (?:her|his|the) change\.))?(.*)$/.exec(S);
      if (!qm) return null;
      const tl = (qm[3].match(/@\d/g) || []).map(at), body = A.filter(a => !tl.includes(a));
      if (tl.some(a => !body.some(x => x.v === a.v)) || !qOk(qm[3].replace(/@\d/g, ' '))) return null;
      const Q = qm[2], two = /^1\./.test(Q);
      const NM = String.raw`(?:(?:Ms|Mr|Mrs) )?[A-Z][a-z]+|He|She|They|You`, IT = String.raw`(?:(?:a|an|the|some) )?[a-z]+(?: [a-z]+)?`;
      let both = false;
      for (let sn of qm[1].match(/[^.?]+[.?]/g) || []) {
        sn = sn.trim().replace(/^Then /, ''); let r;
        if (/^(?:Add|Subtract) in columns\.$|^Count on to find the change\.$/.test(sn)) continue;   // how to work: read from S below
        if ((r = new RegExp(`^(${NM}) (?:has|had) (@\\d)\\.$`).exec(sn))) { H.push(at(r[2])); name = name || r[1]; }
        else if ((r = /^There (?:is|are) (@\d) in (?:a|the) (?:box|bag|jar|money box)\.$/.exec(sn))) H.push(at(r[1]));
        else if ((r = new RegExp(`^(?:${NM}) gives (?:${NM}|him|her|them) (@\\d)\\.$`).exec(sn))) Gn.push(at(r[1]));
        else if ((r = new RegExp(`^(?:${NM}) (?:spends|takes|puts) (@\\d)(?: in (?:her|his|a|the) money box)?\\.$`).exec(sn))) Sp.push(at(r[1]));
        else if (new RegExp(`^(?:${NM}) buys ${IT} for @\\d(?:(?:,| and) ${IT} for @\\d)*\\.$`).test(sn)) (sn.match(/@\d/g) || []).forEach(x => P.push(at(x)));
        else if ((r = new RegExp(`^(?:${NM}) buys (?:both|them)(?: and pays(?: with)? (@\\d))?\\.$`).exec(sn))) { both = true; if (r[1]) Y.push(at(r[1])); }
        else if ((r = new RegExp(`^(?:A|An|The)? ?[A-Za-z]+(?: [a-z]+)? costs? (@\\d)\\.$`).exec(sn))) P.push(at(r[1]));
        else if ((r = new RegExp(`^(?:${NM}) pays?(?: with)? (@\\d)\\.$`).exec(sn))) Y.push(at(r[1]));
        else return null;
      }
      const used = P.length + H.length + Y.length + Sp.length + Gn.length; if (used !== body.length) return null;
      const items = P.concat(Sp), sum = items.reduce((x, y) => x + y.v, 0);
      if (/^Subtract in columns/.test(Q) && !Y.length) return null;
      if (/^How much (?:money )?(?:change|is left|left)|^Find (?:her|his|the) change|^Count on to find the change|^Subtract in columns|^How much (?:money )?does (?:[A-Z][a-z]+|he|she) (?:get|have)(?: now| left)?\?|^How much change|^1\./.test(Q)) {
        const isCh = /change/.test(Q) || two || /^Subtract in columns/.test(Q);
        let whole = null;
        if (Y.length === 1 && !H.length && !Sp.length && !Gn.length) whole = Y[0];
        else if (H.length === 1 && !Y.length && !Gn.length && (Sp.length || P.length)) whole = H[0];
        else if (H.length === 1 && Gn.length === 1 && items.length === 1 && !Y.length && /now|left/.test(Q)) { kind = 'earn-spend'; }
        if (kind === 'earn-spend') { if (H[0].v + Gn[0].v <= items[0].v) return null; }
        else {
          if (!whole || !items.length || items.length > 2 || whole.v <= sum) return null;
          if (P.length && !Sp.length && H.length && items.length === 2 && !both && !/buys/.test(qm[1])) return null;
          if (P.length && !/buys|pays/.test(qm[1]) && H.length) return null;   // prices, but no one buys
          kind = (isCh ? 'change' : 'left') + (items.length === 2 ? '-2' : ''); P = items; Y = [whole];
          if (two && kind !== 'change-2') return null; }
      } else if (/^How much (?:money )?(?:does|do|did) (?:[A-Z][a-z]+|he|she|they) spend\?|^Find the total(?: cost)?\.|^How much (?:money )?(?:do|does) (?:they|[A-Z][a-z]+ and [A-Z][a-z]+) have altogether\?|^How much (?:money )?(?:is that )?(?:altogether|in all)\?/.test(Q)) {
        if (Y.length || Sp.length || Gn.length) return null;
        if (H.length === 2 && !P.length && /altogether/.test(Q)) P = H.slice();
        else if (H.length || P.length < 2 || P.length > 3) return null;
        kind = 'add'; op = '+';
      } else if ((m = /^How much more (?:money )?does ([A-Z][a-z]+) have\?$/.exec(Q)) && H.length === 2 && used === 2) {
        P = H.slice().sort((x, y) => y.v - x.v); if (P[0].v === P[1].v || !/^[A-Z]/.test(m[1])) return null; kind = 'difference'; how = 'more';
      } else return null;
      if (/in columns/i.test(S)) how = 'cols';
      if (/Count on/i.test(S)) how = 'up';
    }
    if (!kind) return null;
    // ---- the format of every amount we write: the problem's own style
    const anyQd = fmts.has('qd'), dec = fmts.has('dec'), word = fmts.has('w'), onlyQr = [...fmts].every(f => f === 'qr');
    const dhStyle = !anyQd && !dec && !word && fmts.has('dh') && A.every(a => a.f === 'dh' || a.f === 'qr' && a.v === 100);
    const F = v => dec ? `QR ${(v / 100).toFixed(2)}` : word ? (v % 100 === 0 && A.some(a => /riyal/.test(a.s)) ? `${fmt(v / 100)} riyals` : `${fmt(v)} dirhams`)
      : dhStyle ? `${fmt(v)} dh` : v % 100 === 0 ? `QR ${fmt(v / 100)}` : v < 100 ? `${v} dh` : `QR ${fmt(Math.floor(v / 100))} and ${v % 100} dh`;
    if (word && A.some(a => /riyal/.test(a.s)) && A.some(a => /dirham/.test(a.s))) return null;
    const lab = a => a.s, red = RED, blue = BLUE, cOf = (a, b) => a.i < b.i ? RED : BLUE;   // the first given amount is red, the second blue
    const pic2 = rows => () => mcMoney(rows), canPic = rows => !!mcMoney(rows);
    const money = (rows, text) => canPic(rows) ? { text, pic: pic2(rows) } : { text };
    let make = [], see = [];
    const qdChart = !dhStyle && !onlyQr && !word && !dec && P.every(a => a.v < 100000);
    if (kind === 'add') {
      const parts = P.map(lab), list = cmdList(parts), rows = P.map((a, i) => ({ a, lab: lab(a), col: i === 0 ? red : i === 1 ? blue : INK }));
      const hasN = P.some(a => a.q), hasC = P.some(a => a.d), dsum = P.reduce((x, y) => x + y.d, 0);
      make = [money(rows, P.some(a => / and /.test(a.s)) ? `Make ${parts[0]} with play money. Then make ${cmdList(parts.slice(1))}.` : `Make ${list} with play money.`),
        { text: hasN && hasC ? 'Put all the notes together. Put all the coins together.' : hasN ? 'Put all the notes together.' : 'Put all the coins together.' },
        { text: hasN && hasC ? `Count the notes in riyals. Then count the coins in dirhams.${dsum >= 100 ? ' 100 dh make QR 1.' : ''}` : hasN ? 'Count the riyals.' : `Count the dirhams.${dsum >= 100 && !dhStyle ? ' 100 dh make QR 1.' : ''}` }];
      if ((qdChart || dec) && P.length === 2 && P.some(a => a.d) && P.some(a => a.q) && how !== 'cols') {
        see = [{ text: dec ? 'Write the amounts in a chart. The riyals go first. The 2 digits after the point are the dirhams.' : 'Write the amounts in a chart: riyals and dirhams.', pic: () => mcCols(P, '+', 'qd') },
          { text: `Add the dirhams. Then add the riyals.${dsum >= 100 ? ' 100 dh or more? Make QR 1 and add it to the riyals.' : ''}` }, { text: 'So write the total.' }];
        if (quick) see = [{ text: `Write the amounts in a chart: riyals and dirhams${dec ? ' (the 2 digits after the point)' : ''}. Add the dirhams, then the riyals.${dsum >= 100 ? ' 100 dh make QR 1.' : ''}`, pic: see[0].pic }];
      } else if (how === 'cols' && P.length === 2 && (dhStyle || P.every(a => !a.d) || /Use dirhams/.test(S))) {
        const R = P.map(a => ({ v: dhStyle || /Use dirhams/.test(S) ? a.v : a.q }));
        see = [{ text: /Use dirhams/.test(S) ? `Write each amount in dirhams. QR 1 is 100 dh. Write them in columns, ones under ones.` : 'Write the amounts in columns, ones under ones.', pic: () => mcCols(R, '+', 'dig') },
          { text: Math.max(...R.map(r => String(r.v).length)) > 2 ? 'Add the ones, then the tens, then the hundreds.' : 'Add the ones, then the tens.' }, { text: /Use dirhams/.test(S) ? 'So write the total in riyals and dirhams.' : 'So write the total.' }];
      } else {
        see = [{ text: P.some(a => / and /.test(a.s)) ? `Draw a bar model. ${parts.map(x => `One part is ${x}.`).join(' ')} The whole is the total.` : `Draw a bar model. The parts are ${list}. The whole is the total.`, pic: () => tdBar(P.map((a, i) => ({ w: a.v, lab: lab(a) })), '?') },
          { text: P.length === 3 ? `Add ${parts[0]} and ${parts[1]} first. Then add ${parts[2]}.` : hasN && hasC ? 'Add the riyals. Then add the dirhams.' : `Start at the bigger amount. Count on the other one.` }, { text: 'So write the total.' }];
      }
    } else if (kind === 'take-away' || kind === 'difference') {
      const [hi, lo] = P, need = hi.d < lo.d;
      if (how === 'back') {
        const jl = [lo.q ? `−QR ${lo.q}` : null, lo.d ? `−${lo.d} dh` : null].filter(Boolean), pts = [hi.v]; if (lo.q) pts.push(hi.v - lo.q * 100); if (lo.d) pts.push(hi.v - lo.v);
        const P2 = pts.slice().reverse();
        make = [money([{ a: hi, lab: lab(hi), col: red }], `Make ${lab(hi)} with play money.`), { text: `Take away ${lab(lo)}: first the riyals, then the dirhams. Change a QR 1 note for coins when you need to.` }, { text: 'Count what is left.' }];
        see = [{ text: `Draw a number line. Start at ${lab(hi)}. Jump back ${lo.q && lo.d ? `QR ${lo.q}, then ${lo.d} dh` : lab(lo)}.`, pic: () => mcLine(P2, { back: true, F: v => v === P2[0] ? '' : F(v), jl: jl }) }, { text: 'So write where you land.' }];
      } else if ((how === 'cols' || (kind === 'take-away' && !how && qdChart && !need && hi.q && lo.q)) && (qdChart || dhStyle || onlyQr)) {
        const md = qdChart && hi.q && lo.q && how !== 'cols' ? 'qd' : 'dig', R = md === 'qd' ? P : P.map(a => ({ v: onlyQr ? a.q : a.v }));
        make = [money([{ a: hi, lab: lab(hi), col: red }], `Make ${lab(hi)} with play money.`), { text: `Take away ${lab(lo)}.${need && md === 'qd' ? ' There are not enough dirhams: change a QR 1 note for 100 dh first.' : ''}` }, { text: 'Count what is left.' }];
        see = [{ text: md === 'qd' ? 'Write the amounts in a chart: riyals and dirhams.' : `Write ${lab(hi)} on top and ${lab(lo)} under it, ones under ones.`, pic: () => mcCols(R, '−', md) },
          { text: md === 'qd' ? 'Take away the dirhams. Then take away the riyals.' : `Take away the ones, then the tens${String(R[0].v).length > 2 ? ', then the hundreds' : ''}. Not enough? Change 1 from the column to the left into 10.` },
          { text: kind === 'difference' ? 'So write the difference.' : 'So write the answer.' }];
      } else {
        const pts = mcUp(lo.v, hi.v, onlyQr, dec);
        make = [money([{ a: hi, lab: lab(hi), col: cOf(hi, lo) }, { a: lo, lab: lab(lo), col: cOf(lo, hi) }], `Make ${lab(hi)} and ${lab(lo)} with play money, one under the other.`),
          { text: `Start at ${lab(lo)}. Count up to ${lab(hi)}. ${mcPut(lo, hi)}` }, { text: 'Count the money you put down.' }];
        see = [{ text: `Draw a number line. Start at ${lab(lo)}. Count up to ${lab(hi)}.${pts.length > 2 ? ` Stop on the way at ${pts.slice(1, -1).map(F).join(', then at ')}.` : ''}`, pic: () => mcLine(pts, { F, ends: [lab(lo), lab(hi)], cols: [cOf(lo, hi), cOf(hi, lo)] }) },
          { text: pts.length > 2 ? 'Write the size of each jump. Add the jumps.' : 'How big is the jump?' },
          { text: how === 'more' ? 'So write how much more.' : kind === 'difference' || /difference/i.test(S) ? 'So write the difference.' : 'So write the answer.' }];
      }
    } else if (kind === 'change' || kind === 'left') {
      const it = P[0], whole = Y[0], ch = kind === 'change', pts = mcUp(it.v, whole.v, onlyQr, dec);
      make = ch ? [money([{ a: it, lab: lab(it), col: cOf(it, whole) }, { a: whole, lab: lab(whole), col: cOf(whole, it) }], `The cost is ${lab(it)}. Pay with ${lab(whole)} in play money.`),
          { text: `Count up from ${lab(it)} to ${lab(whole)}. ${mcPut(it, whole)}` }, { text: 'Count the money you put down. That is the change.' }]
        : [money([{ a: whole, lab: lab(whole), col: red }], `Make ${lab(whole)} with play money.`), { text: `Take away ${lab(it)}.${whole.d < it.d && whole.q ? ' Change a QR 1 note for coins first.' : ''}` }, { text: 'Count what is left.' }];
      if (how === 'cols' && (dhStyle || onlyQr)) {
        const R = [whole, it].map(a => ({ v: onlyQr ? a.q : a.v }));
        see = [{ text: `${lab(whole) !== F(whole.v) && dhStyle ? `${lab(whole)} is ${F(whole.v)}. ` : ''}Write ${dhStyle ? F(whole.v) : lab(whole)} on top and ${lab(it)} under it, ones under ones.`, pic: () => mcCols(R, '−', 'dig', [cOf(whole, it), cOf(it, whole)]) },
          { text: `Take away the ones, then the tens${String(R[0].v).length > 2 ? ', then the hundreds' : ''}. Not enough? Change 1 from the column to the left into 10.` }, { text: ch ? 'So write the change.' : 'So write how much is left.' }];
      } else {
        const lineStep = { text: `${ch ? 'Draw a number line.' : 'Count up on a number line.'} Start at ${lab(it)}. Count up to ${lab(whole)}.${pts.length > 2 ? ` Stop on the way at ${pts.slice(1, -1).map(F).join(', then at ')}.` : ''}`, pic: () => mcLine(pts, { F, ends: [lab(it), lab(whole)], cols: [cOf(it, whole), cOf(whole, it)] }) };
        see = ch ? [lineStep, { text: pts.length > 2 ? 'Write the size of each jump. Add the jumps.' : 'How big is the jump?' }, { text: 'So write the change.' }]
          : [{ text: `Draw a bar model. The whole is ${lab(whole)}. One part is ${lab(it)}. The other part is what is left.`, pic: () => tdBar([{ w: it.v, lab: lab(it) }, { w: whole.v - it.v, lab: '?', dash: true }], lab(whole)) },
            lineStep, { text: pts.length > 2 ? 'Add the jumps. So write how much is left.' : 'So write how much is left.' }];
        if (!ch && pts.length > 2) see = [see[0], see[1], { text: 'Write the size of each jump. Add the jumps.' }, { text: 'So write how much is left.' }];
      }
    } else if (kind === 'change-2' || kind === 'left-2') {
      const [p1, p2] = P, whole = Y[0], ch = kind === 'change-2', qa = P.some(a => / and /.test(a.s)), sum2 = qa ? `${lab(p1)} plus ${lab(p2)}` : `${lab(p1)} and ${lab(p2)}`;
      make = ch ? [money([{ a: p1, lab: lab(p1), col: red }, { a: p2, lab: lab(p2), col: blue }], qa ? `Make ${lab(p1)} with play money. Then make ${lab(p2)}.` : `Make ${lab(p1)} and ${lab(p2)} with play money.`),
          { text: 'Put them together and count. That is the total cost.' }, { text: `Pay with ${lab(whole)}. Count up from the total cost to ${lab(whole)}.` }]
        : [money([{ a: whole, lab: lab(whole), col: red }], `Make ${lab(whole)} with play money.`), { text: `Take away ${lab(p1)}. Then take away ${lab(p2)}. Change a note for coins when you need to.` }, { text: 'Count what is left.' }];
      see = [{ text: `Draw a bar model. The whole is ${lab(whole)}. One part is ${lab(p1)}. One part is ${lab(p2)}. The last part is ${ch ? 'the change' : 'what is left'}.`, pic: () => tdBar([{ w: p1.v, lab: lab(p1) }, { w: p2.v, lab: lab(p2) }, { w: Math.max(whole.v - p1.v - p2.v, (p1.v + p2.v) / 4), lab: '?', dash: true }], lab(whole)) },
        { text: `First add ${sum2}.${ch ? ' That is the total cost.' : ''}` },
        { text: `Then count up from that total to ${lab(whole)}.` }, { text: ch ? 'So write the change.' : 'So write how much is left.' }];
      if (/1\. Find the total cost/.test(S)) see[3] = { text: 'So write the total cost, then the change.' };
    } else if (kind === 'earn-spend') {
      const [h, g, s] = [H[0], Gn[0], P.concat(Sp)[0]];
      make = [money([{ a: h, lab: lab(h), col: red }, { a: g, lab: lab(g), col: blue }], `Make ${lab(h)} with play money. Put ${lab(g)} more with it.`), { text: 'Count it all.' }, { text: `Take away ${lab(s)}. Count what is left.` }];
      see = [{ text: `Draw a bar model: ${lab(h)} and ${lab(g)} together.`, pic: () => tdBar([{ w: h.v, lab: lab(h) }, { w: g.v, lab: lab(g) }], '?') },
        { text: `Add them. Then take away ${lab(s)}.` }, { text: 'So write how much there is now.' }];
    }
    if (!see.length) return null;
    if (quick) return { type: 'money-calculation', kind, make: [], see: [see[0]] };
    return { type: 'money-calculation', kind, make, see };
  } });

  /* ---------------------------------------------------------------- coordinates: read, plot, translate and reflect on a coordinate grid (G3-G5)
     "Write the coordinates of A / the triangle / each point" and "A = ( , )" from the card's own grid; "Plot (3, 7). Label it A."
     (the points in the words or on the card); "Translate (2, 4) 4 squares right. Write the new coordinates." (or A on the card,
     or "Mark it"); "Describe the translation from A to B" (2 points, or 2 shapes on the card, or 2 points in the words);
     "Translate the triangle 4 squares right and 3 squares down." (the card's shape, or vertices in the words); "Reflect point A
     in the dashed line / the y-axis" and "Reflect the triangle in the vertical line". Claims, choices, quadrant names, missing
     vertices, working backwards, lines and patterns are left out.
     Make it (always open): counters on a big grid on the floor, moved along first, then up.
     See it: the grid redrawn with the card's own points, shapes and mirror line, the along arrow in gold and the up arrow in
     green; a dashed track for a move. One So line. A point the child plots, a new point, a moved or flipped shape and an
     image are never drawn, and a coordinate the child writes is never said. */
  const coNum = s => +String(s).replace(/[−–]/g, '-');
  const coF = v => v < 0 ? `−${-v}` : String(v);
  const coP = (x, y) => `(${coF(x)}, ${coF(y)})`;
  const CO_N = String.raw`([−-]?\d+)`, CO_PT = String.raw`\(\s*${CO_N}\s*,\s*${CO_N}\s*\)`, CO_PTN = String.raw`\(\s*[−-]?\d+\s*,\s*[−-]?\d+\s*\)`;
  const CO_GREEN = '#2E7D32', CO_DOT = '#1f3a93';
  const coSn = v => Math.abs(v - Math.round(v)) < .16 ? Math.round(v) : null;
  const coLum = c => { c = String(c || '').trim().toLowerCase(); if (c === 'white') return 1; let m = /^#([0-9a-f]{3}|[0-9a-f]{6})$/.exec(c); if (!m) return -1;
    let h = m[1]; if (h.length === 3) h = h.replace(/./g, '$&$&'); return (.299 * parseInt(h.slice(0, 2), 16) + .587 * parseInt(h.slice(2, 4), 16) + .114 * parseInt(h.slice(4, 6), 16)) / 255; };
  // the card's own coordinate grid: {lab, xr, yr, pts:[{x, y, n, mk}], shapes:[{v, n}], mirrors:[{dir, at}]} in grid units, or null
  function coGrid(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer, .cpa-chips')));
    const found = [];
    for (const S of svgs) {
      const off = e => { let dx = 0, dy = 0; for (let p = e.parentElement; p && p !== S; p = p.parentElement) { if (p.tagName.toLowerCase() === 'svg') return null;
        const tr = String(p.getAttribute('transform') || ''); if (/scale|rotate|matrix|skew/.test(tr)) return null; const m = /translate\(\s*([-\d.]+)[\s,]*([-\d.]*)\s*\)/.exec(tr); if (m) { dx += +m[1]; dy += +(m[2] || 0); } } return [dx, dy]; };
      const A = (e, k) => parseFloat(e.getAttribute(k)) || 0;
      const lines = [];
      S.querySelectorAll('line').forEach(e => { const o = off(e); if (!o) return; lines.push({ x1: A(e, 'x1') + o[0], y1: A(e, 'y1') + o[1], x2: A(e, 'x2') + o[0], y2: A(e, 'y2') + o[1], st: e.getAttribute('stroke'), sw: A(e, 'stroke-width'), dash: e.hasAttribute('stroke-dasharray') }); });
      const gl = lines.filter(l => !l.dash && coLum(l.st) > .6 && l.sw <= 2.2);
      const uniq = a => [...new Set(a.map(v => Math.round(v * 10) / 10))].sort((p, q) => p - q);
      const vx = uniq(gl.filter(l => Math.abs(l.x1 - l.x2) < .5 && Math.abs(l.y1 - l.y2) > 20).map(l => l.x1)), hy = uniq(gl.filter(l => Math.abs(l.y1 - l.y2) < .5 && Math.abs(l.x1 - l.x2) > 20).map(l => l.y1));
      if (vx.length < 3 || hy.length < 3) continue;
      const step = vx[1] - vx[0];
      if (step < 12 || [vx, hy].some(a => a.some((v, i) => i && Math.abs(a[i] - a[i - 1] - step) > step * .04))) continue;
      const gx0 = vx[0], gx1 = vx[vx.length - 1], gy0 = hy[0], gy1 = hy[hy.length - 1];
      const texts = [...S.querySelectorAll('text')].map(e => { const o = off(e); return o ? { s: e.textContent.trim(), x: A(e, 'x') + o[0], y: A(e, 'y') + o[1], an: e.getAttribute('text-anchor') || 'start' } : null; }).filter(t => t && t.s);
      const nums = texts.filter(t => /^[−-]?\d+$/.test(t.s));
      const group = (key, pick) => { const g = {}; pick.forEach(t => { const k = Math.round(t[key] / 3); (g[k] = g[k] || []).push(t); (g[k + 1] = g[k + 1] || []).push(t); });
        return Object.values(g).sort((p, q) => q.length - p.length)[0] || []; };
      const xl = group('y', nums.filter(t => t.an === 'middle')), yl = group('x', nums.filter(t => t.an === 'end'));
      let lab = false, a = gx0, c = gy1;
      if (xl.length >= 3 || yl.length >= 3) {
        if (xl.length < 3 || yl.filter(t => t.s !== '0').length < 2) continue;
        const med = v => v.slice().sort((p, q) => p - q)[Math.floor(v.length / 2)];
        a = med(xl.map(t => t.x - step * coNum(t.s)));
        if (xl.some(t => Math.abs(t.x - a - step * coNum(t.s)) > step * .25) || coSn((a - gx0) / step) == null) continue;
        const snapY = y => hy.reduce((b, h) => Math.abs(h - y) < Math.abs(b - y) ? h : b, hy[0]);
        const ys = yl.filter(t => t.s !== '0');
        if (ys.some(t => Math.abs(snapY(t.y) - t.y) > step * .45)) continue;
        c = med(ys.map(t => snapY(t.y) + step * coNum(t.s)));
        if (ys.some(t => Math.abs(snapY(t.y) + step * coNum(t.s) - c) > step * .1) || coSn((gy1 - c) / step) == null) continue;
        lab = true; }
      const X = px => (px - a) / step, Y = py => (c - py) / step;
      const xr = [Math.round(X(gx0)), Math.round(X(gx1))], yr = [Math.round(Y(gy1)), Math.round(Y(gy0))];
      const inG = (px, py, m) => px > gx0 - m && px < gx1 + m && py > gy0 - m && py < gy1 + m;
      const pts = [], shapes = [], mirrors = []; let odd = 0;
      S.querySelectorAll('circle').forEach(e => { const o = off(e); if (!o) return; const px = A(e, 'cx') + o[0], py = A(e, 'cy') + o[1], r = A(e, 'r');
        if (r < 3.5 || r > step * .8 || !inG(px, py, 2)) { if (inG(px, py, 2) && r > step * .8) odd++; return; }
        const x = coSn(X(px)), y = coSn(Y(py)); if (x == null || y == null) { odd++; return; } pts.push({ x, y, px, py, mk: 'dot', r }); });
      const dk = lines.filter(l => !l.dash && coLum(l.st) >= 0 && coLum(l.st) < .5 && Math.abs(Math.abs(l.x2 - l.x1) - Math.abs(l.y2 - l.y1)) < 1.5 && Math.abs(l.x2 - l.x1) > 3 && Math.abs(l.x2 - l.x1) < step * .7);
      const usedL = new Set();
      dk.forEach(l => { if (usedL.has(l)) return; const mx = (l.x1 + l.x2) / 2, my = (l.y1 + l.y2) / 2;
        const m = dk.find(k => k !== l && !usedL.has(k) && Math.abs((k.x1 + k.x2) / 2 - mx) < 1 && Math.abs((k.y1 + k.y2) / 2 - my) < 1 && Math.sign((k.x2 - k.x1) * (k.y2 - k.y1)) !== Math.sign((l.x2 - l.x1) * (l.y2 - l.y1)));
        if (!m) return; usedL.add(l); usedL.add(m); const x = coSn(X(mx)), y = coSn(Y(my)); if (x == null || y == null || !inG(mx, my, 2)) { odd++; return; } pts.push({ x, y, px: mx, py: my, mk: 'cross' }); });
      const polys = [];
      S.querySelectorAll('polygon, path, rect').forEach(e => { const o = off(e); if (!o) return; const t = e.tagName.toLowerCase(); let v = null;
        if (t === 'polygon') { const n = String(e.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number); if (n.length % 2 || n.some(isNaN)) { odd++; return; } v = []; for (let i = 0; i < n.length; i += 2) v.push([n[i], n[i + 1]]); }
        else if (t === 'path') { const d = String(e.getAttribute('d') || '').trim(); if (!/^M[\d\s.,LZz-]+$/.test(d)) { if (inG(0, 0, 1e9)) odd++; return; }
          v = [...d.matchAll(/[ML]\s*([-\d.]+)[\s,]+([-\d.]+)/g)].map(m => [+m[1], +m[2]]); }
        else { if (e.getAttribute('opacity') === '0' || coLum(e.getAttribute('fill')) === 1 && !e.getAttribute('stroke')) return; const x0 = A(e, 'x'), y0 = A(e, 'y'), w = A(e, 'width'), h = A(e, 'height');
          if (w > step * 1.3 && (Math.abs(x0 - gx0) < 1 && Math.abs(y0 - gy0) < 1 || coLum(e.getAttribute('fill')) === 1)) return; v = [[x0, y0], [x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]]; }
        v = v.map(p => [p[0] + o[0], p[1] + o[1]]); if (v.length < 3) return;
        if (!v.some(p => inG(p[0], p[1], -1))) return;   // the axis arrow heads and the answer boxes are outside the grid
        polys.push({ v, fill: e.getAttribute('fill') }); });
      for (const P of polys) { const g = P.v.map(p => [coSn(X(p[0])), coSn(Y(p[1]))]), xs = P.v.map(p => p[0]), ys = P.v.map(p => p[1]), bw = Math.max(...xs) - Math.min(...xs), bh = Math.max(...ys) - Math.min(...ys);
        if (g.every(p => p[0] != null && p[1] != null) && Math.max(bw, bh) > step * .9) { const vv = g.filter((p, i) => !i || p[0] !== g[i - 1][0] || p[1] !== g[i - 1][1]); if (vv.length > 1 && vv[0][0] === vv[vv.length - 1][0] && vv[0][1] === vv[vv.length - 1][1]) vv.pop();
          shapes.push({ v: vv, b: [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)] }); continue; }
        if (Math.max(bw, bh) < step * 1.3) { const cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = ys.reduce((s, y) => s + y, 0) / ys.length, x = coSn(X(cx)), y = coSn(Y(cy));
          const mk = { 3: 'triangle', 4: 'square', 6: 'hexagon', 10: 'star' }[P.v.length];
          if (x != null && y != null && mk) { pts.push({ x, y, px: cx, py: cy, mk }); continue; } }
        odd++; }
      S.querySelectorAll('[stroke-dasharray]').forEach(e => { if (e.tagName.toLowerCase() !== 'line') { odd++; return; } const o = off(e); if (!o) return;
        const x1 = A(e, 'x1') + o[0], y1 = A(e, 'y1') + o[1], x2 = A(e, 'x2') + o[0], y2 = A(e, 'y2') + o[1];
        if (Math.abs(x1 - x2) < .5 && Math.abs(y1 - y2) >= step * 2) { const at = coSn(X(x1)); if (at == null) { odd++; return; } mirrors.push({ dir: 'v', at }); }
        else if (Math.abs(y1 - y2) < .5 && Math.abs(x1 - x2) >= step * 2) { const at = coSn(Y(y1)); if (at == null) { odd++; return; } mirrors.push({ dir: 'h', at }); }
        else odd++; });
      for (let i = pts.length - 1; i > 0; i--) if (pts.slice(0, i).some(p => p.x === pts[i].x && p.y === pts[i].y && p.mk === pts[i].mk)) pts.splice(i, 1);   // a marker drawn twice
      // the letters on the grid name the points (nearest) and the shapes (inside)
      let bad = false;
      texts.filter(t => /^[A-Z]$/.test(t.s) && inG(t.x, t.y, step * .7)).forEach(t => {
        const tx = t.x + (t.an === 'start' ? 6 : t.an === 'end' ? -6 : 0), ty = t.y - 6;
        const near = pts.filter(p => !p.n).map(p => ({ p, d: Math.hypot(p.px - tx, p.py - ty) })).sort((p, q) => p.d - q.d)[0];
        const inside = shapes.filter(s => !s.n && t.x > s.b[0] && t.x < s.b[2] && t.y > s.b[1] && t.y < s.b[3]);
        if (near && near.d < Math.max(step * .8, 28)) near.p.n = t.s;
        else if (inside.length === 1) inside[0].n = t.s;
        else bad = true; });
      if (bad) continue;
      const nm = [...pts, ...shapes].filter(p => p.n).map(p => p.n); if (new Set(nm).size !== nm.length) continue;
      found.push({ lab, xr, yr, pts: pts.map(p => ({ x: p.x, y: p.y, n: p.n || '', mk: p.mk })), shapes: shapes.map(s => ({ v: s.v, n: s.n || '' })), mirrors, odd });
    }
    return found.length === 1 ? found[0] : null;
  }
  // a coordinate grid: G {lab, xr, yr}; o.pts [{x, y, n, c}], o.shapes [{v, n, fill}], o.mirror {dir, at}, o.arrows [{a:[x,y], b:[x,y], c}],
  // o.track {row: y | col: x}, o.ring [[x, y]], o.counters [[x, y]], o.dots (vertex dots on the shapes)
  function coDraw(G, o) {
    o = o || {}; const [x0, x1] = G.xr, [y0, y1] = G.yr, cols = x1 - x0, rows = y1 - y0;
    if (cols < 1 || rows < 1 || cols > 22 || rows > 22) return '';
    const s = Math.max(20, Math.min(44, Math.floor(Math.min(460 / cols, 380 / rows)))), L = G.lab ? 46 : 16, T = 28, W = L + cols * s + 40, H = T + rows * s + (G.lab ? 42 : 16);
    const px = x => L + (x - x0) * s, py = y => T + (y1 - y) * s;
    let b = '', labs = '';
    for (let x = x0; x <= x1; x++) b += `<line x1="${px(x)}" y1="${T}" x2="${px(x)}" y2="${py(y0)}" stroke="#C9D3DE" stroke-width="1.4"/>`;
    for (let y = y0; y <= y1; y++) b += `<line x1="${L}" y1="${py(y)}" x2="${px(x1)}" y2="${py(y)}" stroke="#C9D3DE" stroke-width="1.4"/>`;
    if (o.track) b += o.track.row != null ? `<line x1="${L}" y1="${py(o.track.row)}" x2="${px(x1)}" y2="${py(o.track.row)}" stroke="${GOLD}" stroke-width="3" stroke-dasharray="7 6" opacity=".75"/>`
      : `<line x1="${px(o.track.col)}" y1="${T}" x2="${px(o.track.col)}" y2="${py(y0)}" stroke="${GOLD}" stroke-width="3" stroke-dasharray="7 6" opacity=".75"/>`;
    if (G.lab) { const ax = x0 <= 0 && x1 >= 0 ? 0 : x0, ay = y0 <= 0 && y1 >= 0 ? 0 : y0, quad = x0 < 0 || y0 < 0;
      b += `<line x1="${L}" y1="${py(ay)}" x2="${px(x1) + 18}" y2="${py(ay)}" stroke="${BLUE}" stroke-width="3.2"/><path d="M${px(x1) + 26} ${py(ay)}l-11 -6v12z" fill="${BLUE}"/>` + txt(px(x1) + 34, py(ay) - 14, 'x', { size: 20, fill: BLUE });
      b += `<line x1="${px(ax)}" y1="${py(y0)}" x2="${px(ax)}" y2="${T - 14}" stroke="${RED}" stroke-width="3.2"/><path d="M${px(ax)} ${T - 22}l-6 11h12z" fill="${RED}"/>` + txt(px(ax) + 16, T - 16, 'y', { size: 20, fill: RED });
      const fs = s < 28 ? 14 : 17, hl = t => t.replace('<text ', '<text stroke="#fff" stroke-width="4" paint-order="stroke" ');
      for (let x = x0; x <= x1; x++) if (!(quad && x === 0)) labs += hl(txt(px(x) - (x === 0 ? 8 : 0), py(ay) + 18, coF(x), { size: fs, fill: x === 0 ? INK : BLUE }));
      for (let y = y0; y <= y1; y++) if (y !== 0) labs += hl(txt(px(ax) - 8, py(y) + 1, coF(y), { size: fs, fill: RED, anchor: 'end' }));
      if (quad) labs += hl(txt(px(0) - 8, py(0) + 16, '0', { size: fs - 2 })); }
    if (o.mirror) b += o.mirror.dir === 'v' ? `<line x1="${px(o.mirror.at)}" y1="${T - 6}" x2="${px(o.mirror.at)}" y2="${py(y0) + 6}" stroke="${CO_GREEN}" stroke-width="4.5" stroke-dasharray="12 8"/>`
      : `<line x1="${L - 6}" y1="${py(o.mirror.at)}" x2="${px(x1) + 6}" y2="${py(o.mirror.at)}" stroke="${CO_GREEN}" stroke-width="4.5" stroke-dasharray="12 8"/>`;
    (o.shapes || []).forEach(S => { b += `<polygon points="${S.v.map(p => `${px(p[0])},${py(p[1])}`).join(' ')}" fill="${S.fill || '#9ECBE8'}" fill-opacity=".8" stroke="${INK}" stroke-width="2.6" stroke-linejoin="round"/>`;
      if (S.n) { const cx = S.v.reduce((t, p) => t + p[0], 0) / S.v.length, cy = S.v.reduce((t, p) => t + p[1], 0) / S.v.length; b += txt(px(cx), py(cy) + 1, S.n, { size: 20 }); }
      if (o.dots) S.v.forEach(p => { b += `<circle cx="${px(p[0])}" cy="${py(p[1])}" r="5.5" fill="${INK}"/>`; }); });
    (o.arrows || []).forEach(A => { const ax = px(A.a[0]), ay = py(A.a[1]); let bx = px(A.b[0]), by = py(A.b[1]); const d = Math.hypot(bx - ax, by - ay); if (d < 1) return;
      const ux = (bx - ax) / d, uy = (by - ay) / d;
      if ((o.pts || []).some(p => p.x === A.b[0] && p.y === A.b[1])) { bx -= ux * 10; by -= uy * 10; }   // stop short of a point
      const ex = bx - ux * 12, ey = by - uy * 12;
      b += `<line x1="${ax}" y1="${ay}" x2="${ex}" y2="${ey}" stroke="${A.c}" stroke-width="5" stroke-linecap="round"/><path d="M${bx} ${by}L${ex - uy * 9} ${ey + ux * 9}L${ex + uy * 9} ${ey - ux * 9}z" fill="${A.c}"/>`; });
    (o.counters || []).forEach(p => { b += `<circle cx="${px(p[0])}" cy="${py(p[1])}" r="${Math.min(15, s * .36)}" fill="${RED}" stroke="#7A1010" stroke-width="2"/>`; });
    b += labs;
    (o.pts || []).forEach(p => { b += p.mk === 'cross' ? `<path d="M${px(p.x) - 7} ${py(p.y) - 7}l14 14M${px(p.x) + 7} ${py(p.y) - 7}l-14 14" stroke="${INK}" stroke-width="3.6" stroke-linecap="round"/>`
      : `<circle cx="${px(p.x)}" cy="${py(p.y)}" r="7.5" fill="${p.c || CO_DOT}" stroke="#fff" stroke-width="2"/>`;
      if (p.n) b += `<text x="${px(p.x) + 10}" y="${py(p.y) - 11}" font-family="Lexend,Andika,sans-serif" font-size="20" font-weight="700" fill="${p.c || CO_DOT}" stroke="#fff" stroke-width="4" paint-order="stroke">${p.n}</text>`; });
    (o.ring || []).forEach(p => { b += `<circle cx="${px(p[0])}" cy="${py(p[1])}" r="14" fill="none" stroke="${GOLD}" stroke-width="4"/>`; });
    return svg(W, H, b);
  }
  // a grid for points in the words: the first quadrant from 0, or 4 quadrants
  const coOwn = ps => { const xs = ps.map(p => p[0]), ys = ps.map(p => p[1]); const neg = xs.some(v => v < 0) || ys.some(v => v < 0);
    const r = neg ? Math.max(4, ...xs.map(Math.abs), ...ys.map(Math.abs)) + 1 : 0, G = neg ? { lab: true, xr: [-r, r], yr: [-r, r] } : { lab: true, xr: [0, Math.max(6, ...xs) + 1], yr: [0, Math.max(6, ...ys) + 1] };
    return G.xr[1] - G.xr[0] > 16 || G.yr[1] - G.yr[0] > 16 ? null : G; };
  const coIn = (G, p) => p[0] >= G.xr[0] && p[0] <= G.xr[1] && p[1] >= G.yr[0] && p[1] <= G.yr[1];
  const CO_SH = { triangle: 3, rectangle: 4, square: 4 };
  T.push({ id: 'coordinates', match(t, ctx) {
    ctx = ctx || {};
    const G0 = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), quick = ctx.mode === 'quick';
    if (!/^G[3-5]$/.test(G0) || /line-plot|line-graph|perimeter|area|symmetr|pattern|ordered-pairs/.test(L)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★(]*/, '').replace(/^(Coordinates|Translation|Position|Reflection|Reflections|Translations)(?=[A-Z(])/, '').replace(/^[^\w(]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+/g, ' ').trim();
    if (/\bCircle\b|\bWhich\b|\bWho\b/.test(w) || /True|False|\bsays?\b|right\?|correct\?|Explain|wrong|mistake|\bYes\b|quadrant|started|backwards|notice|same point|Name the shape|Label the x-axis/i.test(w)) return null;
    // the answer frames: "A ( x across , y up )", "( , )", "squares right squares up"
    const w2 = w.replace(/(?:\b[A-Z]\s*=?\s*|\bNew\s*)?\(\s*(?:x across\s*)?,\s*(?:y up\s*)?\)/g, ' ').replace(/\s+/g, ' ').trim();
    const D = { right: [1, 0], left: [-1, 0], up: [0, 1], down: [0, -1] };
    const mv = (a, d1, b, d2) => { const m = [[+a, d1]]; if (b) m.push([+b, d2]); if (m.some(z => !(z[0] > 0)) || m.length === 2 && (D[m[0][1]][0] !== 0) === (D[m[1][1]][0] !== 0)) return null; return m; };
    const MV = String.raw`(\d+) (?:squares? )?(right|left|up|down)(?:,? and (\d+) (?:squares? )?(right|left|up|down))?`;
    let gr = ctx.el ? coGrid(ctx.el) : null; const pick = n => gr && gr.pts.filter(p => p.n === n).length === 1 ? gr.pts.find(p => p.n === n) : null;
    const quad = g => g && (g.xr[0] < 0 || g.yr[0] < 0);
    let kind = null, P = [], G = null, m = null, start = null, B = null, shape = null, mir = null, tail = '', sname = '', given = false;
    let r;
    if ((r = /^(?:Write|What are) the coordinates of (?:points? )?(.+?)[.?](?: (?:Go across first, then up|They are on an axis)\.)?$/.exec(w2)) || (r = /^([A-Z]) = $/.exec(w.replace(/\(\s*,\s*\)/, '').replace(/\s+$/, ' '))) || (r = /^These points are on an axis\. Write their coordinates\.$/.exec(w2))) {
      if (!gr || !gr.lab || gr.odd) return null;
      const tg = r[1] || 'each point';
      if (/^(each point|each vertex)$/.test(tg) || !r[1]) { P = gr.pts.filter(p => p.n); if (P.length < 2 || P.length !== gr.pts.length) return null; }
      else if (/^[A-Z]((, [A-Z])* and [A-Z])?$/.test(tg)) { for (const n of tg.split(/, | and /)) { const p = pick(n); if (!p) return null; P.push(p); } }
      else if ((m = /^the (triangle|star|hexagon|circle|cross|square)(?: and the (triangle|star|hexagon|circle|cross|square))?$/.exec(tg))) {
        for (const k of [m[1], m[2]].filter(Boolean)) { const mk = k === 'circle' ? 'dot' : k, c = gr.pts.filter(p => p.mk === mk && !p.n); if (c.length !== 1) return null; P.push(Object.assign({}, c[0], { n: '', k })); } }
      else if ((m = /^the (\d) vertices of the (triangle|rectangle|square)$/.exec(tg))) { const sh = gr.shapes.filter(z => z.v.length === +m[1]); if (sh.length !== 1 || gr.pts.length || CO_SH[m[2]] !== +m[1]) return null;
        P = sh[0].v.map(v => ({ x: v[0], y: v[1], n: '', k: 'vertex' })); gr = Object.assign({}, gr, { pts: P }); }
      else return null;
      G = gr; kind = 'read';
    } else if ((r = new RegExp(String.raw`^Plot (?:and label )?(.+?)(?:: \d+ across,(?: then)? \d+ up)?\.(?: Label (?:it|them)(?: ([A-Z](?:(?:, [A-Z])* and [A-Z])?))?\.)?( Join them\.)?$`).exec(w))) {
      const items = [...r[1].matchAll(new RegExp(String.raw`(?:\b([A-Z]) )?${CO_PT}`, 'g'))];
      let list = [];
      if (items.length && r[1].replace(new RegExp(String.raw`(?:\b[A-Z] )?${CO_PT}`, 'g'), '').replace(/,|\band\b|\s/g, '') === '') list = items.map(z => ({ n: z[1] || '', x: coNum(z[2]), y: coNum(z[3]) }));
      else if (/^(the \d points|[A-Z](?:(?:, [A-Z])* and [A-Z])?)$/.test(r[1]) && ctx.el) {
        list = [...ctx.el.querySelectorAll('svg text')].map(e => e.textContent.trim()).map(s => new RegExp(String.raw`^(?:([A-Z]) )?${CO_PT}$`).exec(s)).filter(Boolean).map(z => ({ n: z[1] || '', x: coNum(z[2]), y: coNum(z[3]) }));
        const want = /^\D*(\d+)/.exec(r[1]); if (want && list.length !== +want[1]) return null;
        if (/^[A-Z]/.test(r[1])) { const ns = r[1].split(/, | and /); if (ns.join() !== list.map(z => z.n).join()) return null; } }
      if (!list.length) return null;
      if (r[2]) { const ns = r[2].split(/, | and /); if (ns.length !== list.length || list.some((z, i) => z.n && z.n !== ns[i])) return null; list.forEach((z, i) => { z.n = ns[i]; }); }
      G = gr; if (gr && (gr.odd || gr.pts.length || !gr.lab)) return null;
      if (!G) { if (ctx.el && ctx.el.querySelector('svg line')) return null; G = coOwn(list.map(z => [z.x, z.y])); }
      if (G && !list.every(z => coIn(G, [z.x, z.y]))) return null;
      P = list; kind = 'plot'; tail = r[3] ? 'join' : '';
    } else if ((r = (() => { const PT = String.raw`\(\s*[−-]?\d+\s*,\s*[−-]?\d+\s*\)`, END = String.raw`(?:: new point\?|\.(?: Mark it\.)?(?: Write the new coordinates\.)?)$`; let z;
      if ((z = new RegExp(String.raw`^Translate (${PT}|[A-Z]|point [A-Z]|the point) ${MV}${END}`).exec(w2))) return { st: z[1], n: '', ms: z.slice(2, 6) };
      if ((z = new RegExp(String.raw`^(${PT}) (?:is translated|moves) ${MV}${END}`).exec(w2))) return { st: z[1], n: '', ms: z.slice(2, 6) };
      if ((z = new RegExp(String.raw`^([A-Z]) is at (${PT})\. Move it ${MV}${END}`).exec(w2))) return { st: z[2], n: z[1], ms: z.slice(3, 7) };
      if ((z = new RegExp(String.raw`^Move ([A-Z]) ${MV}${END}`).exec(w2))) return { st: z[1], n: '', ms: z.slice(2, 6) };
      return null; })())) {
      const st = r.st, ms = r.ms;
      m = mv(ms[0], ms[1], ms[2], ms[3]); if (!m || !st) return null;
      const writeIt = /Write the new coordinates|new point\?/.test(w2);
      const cp = new RegExp(`^${CO_PT}$`).exec(st);
      if (cp) { start = { x: coNum(cp[1]), y: coNum(cp[2]), n: r.n }; given = true; G = gr && gr.lab && !gr.odd && coIn(gr, [start.x, start.y]) ? gr : coOwn([[start.x, start.y]]);
        if (gr && G === gr && gr.pts.length && !gr.pts.some(p => p.x === start.x && p.y === start.y)) return null; }
      else { const n = st.replace(/^point /, ''); if (!gr || gr.odd) return null; start = n === 'the point' ? (gr.pts.length === 1 ? gr.pts[0] : null) : pick(n); if (!start) return null; G = gr; if (gr.pts.length > 1 && n === 'the point') return null; }
      if (writeIt && (!G || !G.lab)) { if (!cp) return null; }
      const end = [start.x + m.reduce((s, z) => s + D[z[1]][0] * z[0], 0), start.y + m.reduce((s, z) => s + D[z[1]][1] * z[0], 0)];
      if (G && !coIn(G, end)) { if (G === gr && !cp) return null; G = cp ? coOwn([[start.x, start.y], end]) : null; }
      kind = writeIt || /\(\s*,\s*\)|x across/.test(w) ? 'move' : 'mark';
      if (kind === 'mark' && !G) return null;
    } else if ((r = /^(?:Describe|Complete) the translation (?:from ([A-Z]) to ([A-Z])|of (triangle|rectangle|square|shape) ([A-Z]) to (?:\3 )?([A-Z]))\.(?: Use (?:the same corner|a corresponding vertex)\.)?(?: (?:squares?|right|left|up|down|and|___|\d+))*$/.exec(w2))
      || (r = /^(?:Count the squares from|How many squares from) ([A-Z]) to ([A-Z])[.?]$/.exec(w2)) || (r = /^([A-Z]) moves (?:right|left|up|down) to ([A-Z])\. How many squares\?(?: squares)?$/.exec(w2))) {
      if (!gr || gr.odd) return null;
      const byShape = r[3] ? [r[4], r[5], r[3]] : !pick(r[1]) && !pick(r[2]) && gr.shapes.length === 2 && !gr.pts.some(p => p.n) ? [r[1], r[2], 'shape'] : null;
      if (byShape) { const A0 = gr.shapes.find(s => s.n === byShape[0]), B0 = gr.shapes.find(s => s.n === byShape[1]); if (!A0 || !B0 || A0.v.length !== B0.v.length || gr.shapes.length !== 2) return null;
        if (CO_SH[byShape[2]] && A0.v.length !== CO_SH[byShape[2]]) return null;
        const lo = v => v.slice().sort((p, q) => p[1] - q[1] || p[0] - q[0])[0], a0 = lo(A0.v), b0 = lo(B0.v), dx = b0[0] - a0[0], dy = b0[1] - a0[1];
        const key = v => v.map(p => p.join()).sort().join(';'); if (key(A0.v.map(p => [p[0] + dx, p[1] + dy])) !== key(B0.v)) return null;
        shape = { A: A0, B: B0, word: byShape[2] }; start = { x: a0[0], y: a0[1] }; B = { x: b0[0], y: b0[1] }; }
      else { start = pick(r[1]); B = pick(r[2]); if (!start || !B || gr.shapes.length > 1) return null; }
      if (/moves (right|left|up|down)/.test(w2) && start.y !== B.y && start.x !== B.x) return null;
      if (start.x === B.x && start.y === B.y) return null;
      G = gr; kind = 'describe';
    } else if ((r = new RegExp(String.raw`^(?:([A-Z]) is at (${CO_PTN})\. ([A-Z]) is at (${CO_PTN})\. Describe the translation from \1 to \3|Complete the translation from (${CO_PTN}) to (${CO_PTN}))\.(?: (?:squares?|right|left|up|down|and))*$`).exec(w2))) {
      const pa = new RegExp(CO_PT).exec(r[2] || r[5]), pb = new RegExp(CO_PT).exec(r[4] || r[6]);
      start = { x: coNum(pa[1]), y: coNum(pa[2]), n: r[1] || '' }; B = { x: coNum(pb[1]), y: coNum(pb[2]), n: r[3] || '' }; given = true;
      if (start.x === B.x && start.y === B.y) return null;
      G = coOwn([[start.x, start.y], [B.x, B.y]]); kind = 'describe';
    } else if ((r = new RegExp(String.raw`^Translate the (triangle|rectangle|square|shape) ${MV}\.$`).exec(w2))) {
      if (!gr || gr.odd || gr.shapes.length !== 1 || gr.pts.some(p => !p.n && p.mk !== 'dot')) return null;
      const S = gr.shapes[0]; if (CO_SH[r[1]] && S.v.length !== CO_SH[r[1]]) return null;
      m = mv(r[2], r[3], r[4], r[5]); if (!m) return null;
      const d = [m.reduce((s, z) => s + D[z[1]][0] * z[0], 0), m.reduce((s, z) => s + D[z[1]][1] * z[0], 0)];
      if (!S.v.every(p => coIn(gr, [p[0] + d[0], p[1] + d[1]]))) return null;
      shape = { A: S, word: r[1] }; G = gr; kind = 'shape';
    } else if ((r = new RegExp(String.raw`^An? (rectangle|square|shape|triangle) has vertices ((?:${CO_PTN}(?:,? and |, )?)+)\.(?: Its sides are horizontal and vertical\.)? (?:It is translated|Translate it) ${MV}\. (Write the (?:\d )?new vertices|Draw the new shape)\.$`).exec(w2))) {
      const v = [...r[2].matchAll(new RegExp(CO_PT, 'g'))].map(z => [coNum(z[1]), coNum(z[2])]); if (v.length < 3 || CO_SH[r[1]] && v.length !== CO_SH[r[1]]) return null;
      m = mv(r[3], r[4], r[5], r[6]); if (!m) return null;
      shape = { A: { v, n: '' }, word: r[1] }; given = true; tail = /Write/.test(r[7]) ? 'write' : 'draw';
      G = coOwn(v); kind = 'shape-co';
    } else if ((r = /^(?:Reflect (?:point )?([A-Z]) in the (dashed line|y-axis|x-axis|vertical line|horizontal line)\.(?: Mark it ([A-Z])\.)? Write the (?:coordinates of (?:the image|[A-Z])|new coordinates)\.|(?:The (triangle|rectangle|square|shape) touches the line\. )?Reflect (?:the (triangle|rectangle|square|shape)|it) in the (dashed line|y-axis|x-axis|vertical line|horizontal line)\.( Draw it\.| Write the new vertices\.)?)$/.exec(w2))) {
      if (!gr || gr.odd) return null;
      const where = r[2] || r[6];
      if (/axis/.test(where)) { if (!gr.lab || !quad(gr)) return null; mir = { dir: where === 'y-axis' ? 'v' : 'h', at: 0 };
        if (gr.mirrors.length > 1 || gr.mirrors.length && (gr.mirrors[0].dir !== mir.dir || gr.mirrors[0].at !== 0)) return null; }
      else { if (gr.mirrors.length !== 1) return null; mir = gr.mirrors[0]; if (where === 'vertical line' && mir.dir !== 'v' || where === 'horizontal line' && mir.dir !== 'h') return null; }
      const side = p => mir.dir === 'v' ? p[0] - mir.at : p[1] - mir.at, flip = p => mir.dir === 'v' ? [2 * mir.at - p[0], p[1]] : [p[0], 2 * mir.at - p[1]];
      if (r[1]) { start = pick(r[1]); if (!start || !side([start.x, start.y]) || !coIn(gr, flip([start.x, start.y]))) return null; if (/coordinates/.test(w2) && !gr.lab) return null; kind = 'reflect'; tail = r[3] || ''; }
      else { if (r[4] && r[5]) return null; const wd = r[4] || r[5];
        if (gr.shapes.length !== 1 || gr.pts.some(p => p.mk !== 'dot')) return null; const S = gr.shapes[0]; if (CO_SH[wd] && S.v.length !== CO_SH[wd]) return null;
        const sd = S.v.map(side); if (!sd.some(Boolean) || sd.some(v => v > 0) && sd.some(v => v < 0) || !S.v.every(p => coIn(gr, flip(p)))) return null;
        if (/Write/.test(r[7] || '') && !gr.lab) return null;
        shape = { A: S, word: wd === 'shape' ? 'shape' : wd }; kind = 'reflect-shape'; tail = /Write/.test(r[7] || '') ? 'write' : 'draw'; }
      G = gr;
    }
    if (!kind) return null;
    const pic = o => G ? () => coDraw(G, o) : null, base = G ? Object.assign({}, G) : null;
    const nm = p => p.n || (p.k ? `the ${p.k}` : given ? coP(p.x, p.y) : 'the point'), q4 = quad(G) || [start, B].some(p => p && (p.x < 0 || p.y < 0));
    const ptsAll = G && G.pts ? G.pts : [];
    const ways = 'right or left first, then up or down';
    const say = z => `${z[0]} square${z[0] === 1 ? '' : 's'} ${z[1]}`;
    let make = [], see = [];
    if (kind === 'read') {
      const f = P.find(p => p.x && p.y) || null, arr = f ? [{ a: [0, 0], b: [f.x, 0], c: GOLD }] : [], arr2 = f ? arr.concat([{ a: [f.x, 0], b: [f.x, f.y], c: CO_GREEN }]) : [];
      const who = P.length > 1 ? 'each point' : nm(P[0]);
      make = [{ text: `Make a big grid on the floor. Put a counter on 0. Slide it ${q4 ? 'right or left along the x-axis, then up or down' : 'along the x-axis, then up'} to ${who === 'each point' ? 'a point' : who}. Count the squares each way.`, pic: pic({ pts: ptsAll, counters: [[0, 0]] }) },
        { text: `Say the 2 counts in order: ${q4 ? 'across first, then up or down' : 'along first, then up'}.` }];
      see = f ? [{ text: `Start at 0. Go along the x-axis until you are right ${f.y > 0 ? 'under' : 'above'} ${nm(f)}. That number is the x-coordinate.${q4 ? ' Left of 0 is negative.' : ''}`, pic: pic({ pts: ptsAll, arrows: arr }) },
        { text: `Then go ${q4 ? 'up or down' : 'up'} to ${nm(f)}. Count the squares: that is the y-coordinate.${q4 ? ' Down from 0 is negative.' : ''}${P.length > 1 ? ` Do the same for each ${P[0].k === 'vertex' ? 'vertex' : 'point'}.` : ''}`, pic: pic({ pts: ptsAll, arrows: arr2 }) }]
        : [{ text: `Start at 0. Go along the x-axis until you are under ${P.length > 1 ? 'a point' : nm(P[0])}, or on it. That number is the x-coordinate.`, pic: pic({ pts: ptsAll }) },
        { text: `Then count the squares up to ${P.length > 1 ? 'the point' : nm(P[0])}: that is the y-coordinate. If you do not go along, or do not go up, that number is 0.${P.length > 1 ? ' Do the same for each point.' : ''}` }];
      see.push(
        { text: `So write ${P.length > 1 ? `each ${P[0].k === 'vertex' ? 'vertex' : 'point'}` : 'the coordinates'} as (x, y): ${q4 ? 'across' : 'along'} first, then ${q4 ? 'up or down' : 'up'}.` });
    } else if (kind === 'plot') {
      const f = P.find(p => p.x && p.y) || P.find(p => p.x) || P[0], X0 = G ? (G.xr[0] <= 0 && G.xr[1] >= 0 ? 0 : G.xr[0]) : 0, Y0 = G ? (G.yr[0] <= 0 && G.yr[1] >= 0 ? 0 : G.yr[0]) : 0;
      if (X0 !== 0 || Y0 !== 0) return null;
      const dir = v => v < 0 ? 'left' : 'right', vd = v => v < 0 ? 'down' : 'up';
      make = [{ text: `Make a big grid on the floor. Put a counter on 0. ${f.x ? `Slide it ${Math.abs(f.x)} ${q4 ? dir(f.x) + ' ' : ''}along the x-axis${f.y ? `, then ${Math.abs(f.y)} ${vd(f.y)}` : ''}` : `Slide it ${Math.abs(f.y)} ${vd(f.y)} the y-axis`}. Put it down there.`, pic: pic({ counters: [[0, 0]] }) },
        { text: `Check the order: along first, then ${q4 ? 'up or down' : 'up'}.${f.x !== f.y ? ` ${coP(f.x, f.y)} is not the same point as ${coP(f.y, f.x)}.` : ''}` }];
      const fn = f.n ? `${f.n} ${coP(f.x, f.y)}` : coP(f.x, f.y);
      see = [{ text: f.x ? `${fn}: start at 0. Go ${Math.abs(f.x)} ${dir(f.x)} along the x-axis.` : `${fn}: the x-coordinate is 0, so stay on the y-axis.`, pic: pic({ arrows: f.x ? [{ a: [0, 0], b: [f.x, 0], c: GOLD }] : [] }) },
        { text: `${!f.x ? `Go ${Math.abs(f.y)} ${vd(f.y)} the y-axis.` : f.y ? `From there, go ${Math.abs(f.y)} ${vd(f.y)} along the dashed line. Do not go ${vd(f.y)} first.` : 'The y-coordinate is 0, so stay on the x-axis.'}${P.length > 1 ? ' Do the same for each point.' : ''}`, pic: pic({ arrows: f.x ? [{ a: [0, 0], b: [f.x, 0], c: GOLD }] : [], track: { col: f.x } }) },
        { text: `So mark ${P.length > 1 ? 'each point' : 'the point'} with a cross${P.some(p => p.n) ? ' and write its letter' : ''}.${tail === 'join' ? ' Join the points with a ruler.' : ''}` }];
    } else if (kind === 'move' || kind === 'mark') {
      const sp = { x: start.x, y: start.y, n: start.n || (given ? '' : start.n), mk: start.mk }, h = m.find(z => D[z[1]][0]), v = m.find(z => D[z[1]][1]), first = m[0];
      const tr = D[first[1]][0] ? { row: sp.y } : { col: sp.x }, sn = start.n || (given ? coP(start.x, start.y) : 'the point');
      const moves = m.map(say).join(', then ');
      make = [{ text: `Put a counter on ${sn} on a big grid. Slide it ${moves}.`, pic: pic({ pts: given ? [sp] : ptsAll, counters: [[sp.x, sp.y]] }) },
        { text: 'Count each square as the counter moves. Look where it stops.' }];
      if (kind === 'mark') {
        see = [{ text: `Start at ${sn}. Count ${say(first)}, along the dashed line.`, pic: pic({ pts: ptsAll, track: tr, ring: [[sp.x, sp.y]] }) },
          ...(m[1] ? [{ text: `From there, count ${say(m[1])}.` }] : []),
          { text: 'So mark the new point.' }];
      } else {
        const x = given ? start.x : null, y = given ? start.y : null;
        const hx = h ? (given ? `${coF(x)} ${h[1] === 'right' ? '+' : '−'} ${h[0]}` : `${h[1] === 'right' ? 'add' : 'take away'} ${h[0]}`) : '', vy = v ? (given ? `${coF(y)} ${v[1] === 'up' ? '+' : '−'} ${v[0]}` : `${v[1] === 'up' ? 'add' : 'take away'} ${v[0]}`) : '';
        see = [{ text: given ? (q4 ? `Find ${coP(x, y)}: ${Math.abs(x)} ${x < 0 ? 'left' : 'right'}, ${Math.abs(y)} ${y < 0 ? 'down' : 'up'}. The move starts here.` : `Find ${coP(x, y)}: ${x} along, ${y} up. The move starts here.`) : `Find ${sn}. Read its coordinates: along the x-axis first, then up.`, pic: pic({ pts: given ? [sp] : ptsAll, track: tr }) },
          { text: h ? `Right and left change the x-coordinate: ${hx}.` : 'There is no move right or left, so the x-coordinate does not change.' },
          { text: v ? `Up and down change the y-coordinate: ${vy}.` : 'There is no move up or down, so the y-coordinate does not change.' },
          { text: /Mark it/.test(w2) ? 'So mark the new point and write its coordinates.' : 'So write the new coordinates.' }];
      }
    } else if (kind === 'describe') {
      const a = [start.x, start.y], b = [B.x, B.y], c = [B.x, start.y], arr = [{ a, b: c, c: GOLD }], arr2 = arr.concat([{ a: c, b, c: CO_GREEN }]);
      const An = shape ? `the corner of ${shape.word} ${shape.A.n}` : start.n || coP(start.x, start.y), Bn = shape ? `the same corner of ${shape.word} ${shape.B.n}` : B.n || coP(B.x, B.y);
      const draw = o => pic(Object.assign(shape ? { shapes: [shape.A, Object.assign({ fill: '#F6C38B' }, shape.B)], ring: [a, b] } : { pts: given ? [Object.assign({}, start), Object.assign({}, B)] : ptsAll }, o));
      make = [{ text: `Put a counter on ${An}. Slide it to ${Bn}: ${ways}.`, pic: draw({ counters: [a] }) },
        { text: 'Count the squares for each move. Say which way it went.' }];
      const hs = start.x !== B.x, vs = start.y !== B.y;
      see = [];
      if (shape) see.push({ text: `Pick one corner of ${shape.word} ${shape.A.n}. Find the same corner of ${shape.word} ${shape.B.n}.`, pic: draw({}) });
      if (given) see.push({ text: `${hs ? `Right or left: count along the x-axis from ${coF(start.x)} to ${coF(B.x)}.` : 'The x-coordinate does not change: no move right or left.'}`, pic: draw({ arrows: hs ? arr : [] }) },
        { text: `${vs ? `Up or down: count from ${coF(start.y)} to ${coF(B.y)}.` : 'The y-coordinate does not change: no move up or down.'}`, pic: vs ? draw({ arrows: hs ? arr2 : [{ a, b, c: CO_GREEN }] }) : null });
      else {
        if (hs) see.push({ text: `Start at ${An}. Count the squares right or left until you ${vs ? `are right ${B.y > start.y ? 'under' : 'above'} ${Bn}` : `reach ${Bn}`}.`, pic: draw({ arrows: arr }) });
        if (vs) see.push({ text: `${hs ? 'Then count' : `Start at ${An}. Count`} the squares up or down to ${Bn}.`, pic: draw({ arrows: hs ? arr2 : [{ a, b, c: CO_GREEN }] }) }); }
      see.push({ text: `So write the number of squares and the way for each move${hs && vs ? ': right or left first, then up or down' : ''}.` });
    } else if (kind === 'shape' || kind === 'shape-co') {
      const S = shape.A, lo = S.v.slice().sort((p, q) => p[1] - q[1] || p[0] - q[0])[0], moves = m.map(say).join(', then '), first = m[0];
      const tr = D[first[1]][0] ? { row: lo[1] } : { col: lo[0] };
      make = [{ text: `Put a counter on each vertex of the ${shape.word}.`, pic: pic({ shapes: [S], counters: S.v }) },
        { text: `Slide every counter ${moves}. The counters keep the same shape.` }];
      if (kind === 'shape-co' && tail === 'write') {
        const h = m.find(z => D[z[1]][0]), v = m.find(z => D[z[1]][1]);
        see = [{ text: `The vertices are ${cmdList(S.v.map(p => coP(p[0], p[1])))}.`, pic: G ? pic({ shapes: [S], dots: true }) : null },
          { text: h ? `${h[0]} ${h[1]}: ${h[1] === 'right' ? 'add' : 'take away'} ${h[0]} ${h[1] === 'right' ? 'to' : 'from'} each x-coordinate.` : 'No move right or left: each x-coordinate stays the same.' },
          { text: v ? `${v[0]} ${v[1]}: ${v[1] === 'up' ? 'add' : 'take away'} ${v[0]} ${v[1] === 'up' ? 'to' : 'from'} each y-coordinate.` : 'No move up or down: each y-coordinate stays the same.' },
          { text: `So write the ${S.v.length} new vertices.` }];
      } else {
        if (!G) return null;
        see = [{ text: `Put a dot on each vertex of the ${shape.word}.`, pic: pic({ shapes: [S], dots: true }) },
          { text: `Move one vertex: count ${moves}. Mark the new vertex.`, pic: pic({ shapes: [S], dots: true, ring: [lo], track: tr }) },
          { text: 'Do the same for each vertex. Count from the old vertex each time.' },
          { text: `So join the new vertices with a ruler. The new ${shape.word} is the same size and faces the same way.` }];
      }
    } else if (kind === 'reflect' || kind === 'reflect-shape') {
      const p0 = kind === 'reflect' ? [start.x, start.y] : (() => { const sd = v => mir.dir === 'v' ? Math.abs(v[0] - mir.at) : Math.abs(v[1] - mir.at); return shape.A.v.filter(v => sd(v) > 0).sort((p, q) => sd(p) - sd(q))[0]; })();
      const foot = mir.dir === 'v' ? [mir.at, p0[1]] : [p0[0], mir.at], arr = [{ a: p0, b: foot, c: GOLD }];
      const line = /axis/.test(w2) ? (mir.dir === 'v' ? 'the y-axis' : 'the x-axis') : 'the line', o = kind === 'reflect' ? { pts: ptsAll, mirror: mir } : { shapes: [shape.A], dots: true, mirror: mir };
      const who = kind === 'reflect' ? start.n : 'one vertex', stays = mir.dir === 'v' ? 'row' : 'column';
      make = [{ text: `Put a counter on ${kind === 'reflect' ? start.n : 'each vertex'}. Lay a ruler on ${line}: it is the mirror.`, pic: pic(Object.assign({}, o, { counters: kind === 'reflect' ? [p0] : shape.A.v })) },
        { text: `Count the squares from ${kind === 'reflect' ? 'the counter' : 'each counter'} to the ruler. Count the same number of squares on the other side. Put a new counter there.` }];
      see = [{ text: `Count the squares from ${who} straight across to ${line}.`, pic: pic(Object.assign({}, o, { arrows: arr, ring: kind === 'reflect' ? [] : [p0] })) },
        { text: `Count the same number of squares on the other side of ${line}. The ${kind === 'reflect' ? 'image' : 'new vertex'} stays in the same ${stays}.` }];
      if (kind === 'reflect-shape') see.push({ text: 'Do the same for each vertex. A vertex on the line stays where it is.' });
      see.push({ text: kind === 'reflect' ? (tail ? `So mark ${tail} there and write its coordinates.` : 'So mark the image and write its coordinates.') : tail === 'write' ? 'So write the new vertices.' : `So join the new vertices with a ruler. The new ${shape.word} is flipped, like in a mirror.` });
    } else return null;
    if (see.some(s => /undefined|NaN/.test(s.text)) || make.some(s => /undefined|NaN/.test(s.text))) return null;
    if (quick) return { type: 'coordinates', kind, make: [], see: [see[0]] };
    return { type: 'coordinates', kind, make, see };
  } });

  /* ---------------------------------------------------------------- add-sub-fractions: add and subtract fractions (G2-G5)
     "Add 2/7 + 4/7", "Find 3/4 − 3/8", "Find 1/3 + 1/4", "Find 2 − 3/5", "8 eighths − 2 eighths =", a sum or difference on
     the card's own picture ("Add. Use the bar." over 1/7 + 2/7 =), 2-step stories ("Ali eats 2/5 of a bar. Sara eats 4/5 of
     a bar. Find how much they eat in all.", "Find the difference between 7/10 and 1/5") and decomposing ("Write 4/5 as a
     sum of unit fractions", "Decompose 2 1/8 into wholes and eighths"). The same denominator, or a common denominator up to
     24 (G4-G5 only). Mixed numbers (add-sub-mixed), a whole plus a fraction, missing numbers, number lines and hops, part-whole
     models, claims, choices, cards, several sums on one card and stories with other numbers are left out.
     Make it (always open): fraction strip pieces under a 1 whole strip: join them or take some away; pieces that are not the
     same size are first covered with smaller pieces of one size.
     See it: bars in equal parts with the fractions shaded (the first red, the second blue), parts crossed out to take away;
     for different denominators one bar per fraction, the same length, then dashed lines split the parts to a common size.
     One So line. The answer, a changed numerator or the number of pieces left is never said. */
  const ASF_N = { 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['fourth', 'fourths'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 7: ['seventh', 'sevenths'], 8: ['eighth', 'eighths'],
    9: ['ninth', 'ninths'], 10: ['tenth', 'tenths'], 11: ['eleventh', 'elevenths'], 12: ['twelfth', 'twelfths'], 14: ['fourteenth', 'fourteenths'], 15: ['fifteenth', 'fifteenths'],
    16: ['sixteenth', 'sixteenths'], 18: ['eighteenth', 'eighteenths'], 20: ['twentieth', 'twentieths'], 21: ['twenty-first', 'twenty-firsts'], 24: ['twenty-fourth', 'twenty-fourths'] };
  const asfNm = (n, d) => `${n} ${ASF_N[d][n === 1 ? 0 : 1]}`, asfPl = d => ASF_N[d][1], asfSg = d => ASF_N[d][0];
  const asfGcd = (a, b) => b ? asfGcd(b, a % b) : a, asfLcm = (a, b) => a / asfGcd(a, b) * b;
  const ASF_RS = '#F3A6A6', ASF_BS = '#8FBCE6', ASF_GS = '#A5D6A7', ASF_COL = [RED, BLUE, GREEN], ASF_FILL = [ASF_RS, ASF_BS, ASF_GS];
  // the problem's words with fractions as 3/8, the Warm-up tag cut off
  function asfWords(el) { const c = el.cloneNode(true); c.querySelectorAll('.wtag').forEach(x => x.remove()); return words(c); }
  // the one sum on the card's own picture: fractions (numerator over denominator), whole numbers, + − and =, nothing after
  // the = but denominators or a ?: {terms: [[n, d]], ops}; undefined: no words in any picture; null: something else
  function asfEqRead(el) {
    if (!el || !el.querySelectorAll) return undefined;
    let found;
    for (const S of [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')))) {
      const T = [...S.querySelectorAll('text')].map(x => { let dx = 0, dy = 0, p = x.parentElement;
        while (p && p !== S) { const m = /translate\(\s*([-\d.]+)[ ,]+([-\d.]+)?/.exec(p.getAttribute && p.getAttribute('transform') || ''); if (m) { dx += +m[1]; dy += +(m[2] || 0); } p = p.parentElement; }
        return { s: x.textContent.trim().replace(/^-$/, '−'), x: (+x.getAttribute('x') || 0) + dx, y: (+x.getAttribute('y') || 0) + dy }; }).filter(x => x.s);
      if (!T.length) continue;
      if (found !== undefined) return null;   // words in 2 pictures
      const ops = T.filter(x => /^[+−=]$/.test(x.s));
      if (!ops.some(o => o.s === '=') || ops.some(o => Math.abs(o.y - ops[0].y) > 6)) return null;
      const ym = ops[0].y, it = [];
      for (const x of T) {
        if (/^[+−=?]$/.test(x.s)) { it.push({ k: x.s, x: x.x }); continue; }
        if (!/^\d{1,2}$/.test(x.s) || Math.abs(x.y - ym) > 60) return null;
        it.push({ k: Math.abs(x.y - ym) <= 8 ? 'w' : x.y < ym ? 'n' : 'd', v: +x.s, x: x.x });
      }
      const seq = it.filter(i => i.k !== 'n' && i.k !== 'd'), ds = it.filter(i => i.k === 'd');
      for (const n of it.filter(i => i.k === 'n')) { const d = ds.filter(q => Math.abs(q.x - n.x) < 4); if (d.length !== 1 || d[0].used) return null; d[0].used = true; seq.push({ k: 'f', n: n.v, d: d[0].v, x: n.x }); }
      ds.filter(q => !q.used).forEach(q => seq.push({ k: 'ld', x: q.x }));
      seq.sort((a, b) => a.x - b.x);
      const eq = seq.findIndex(i => i.k === '=');
      if (seq.slice(eq).some(i => /^(f|w|\+|−)$/.test(i.k))) return null;   // a number after the =: a claim or a missing number
      const left = seq.slice(0, eq), terms = [], o2 = [];
      if (left.length < 3 || left.length % 2 === 0) return null;
      for (let i = 0; i < left.length; i++) { const q = left[i];
        if (i % 2 === 0) { if (q.k === 'f') terms.push([q.n, q.d]); else if (q.k === 'w') terms.push([q.v, 1]); else return null; }
        else { if (q.k !== '+' && q.k !== '−') return null; o2.push(q.k); } }
      found = { terms, ops: o2 };
    }
    return found;
  }
  // bars in equal parts. rows: [{d, sub (each part split in sub, dashed), cells: [fill index | null] (d * sub), x: [crossed cell], lab, col}]
  function asfBars(rows) {
    const LW = rows.some(r => r.lab) ? 96 : 20, W = 640, BW = W - LW - 20, BH = 54, GAP = 22; let s = '', y = 12;
    rows.forEach(r => { const sub = r.sub || 1, n = r.d * sub, cw = BW / n;
      for (let i = 0; i < n; i++) { const f = r.cells[i]; s += `<rect x="${LW + i * cw}" y="${y}" width="${cw}" height="${BH}" fill="${f == null ? '#fff' : ASF_FILL[f]}"/>`; }
      for (let i = 1; i < n; i++) { const xx = LW + i * cw; s += i % sub ? `<line x1="${xx}" x2="${xx}" y1="${y}" y2="${y + BH}" stroke="${GOLD}" stroke-width="2.4" stroke-dasharray="6 4"/>` : `<line x1="${xx}" x2="${xx}" y1="${y}" y2="${y + BH}" stroke="${INK}" stroke-width="2.6"/>`; }
      s += `<rect x="${LW}" y="${y}" width="${BW}" height="${BH}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
      (r.x || []).forEach(i => { const x0 = LW + i * cw, m = Math.min(12, cw * .22); s += `<path d="M${x0 + m} ${y + 10}L${x0 + cw - m} ${y + BH - 10}M${x0 + cw - m} ${y + 10}L${x0 + m} ${y + BH - 10}" stroke="${GOLD}" stroke-width="4" stroke-linecap="round"/>`; });
      if (r.lab) s += txt(LW - 12, y + BH / 2 + 1, r.lab, { size: 22, anchor: 'end', fill: r.col || INK });
      y += BH + GAP; });
    return svg(W, y - GAP + 12, s);
  }
  // fraction strips: a 1 whole strip, then rows of pieces [{d, col (fill index), lab (1/d), away (taken off: dashed, lower)}]
  function asfStrips(rows, o) {
    o = o || {}; const LW = 20, W = 640, BW = W - 40, PH = 46, GAP = 14; let s = defs, y = 10;
    s += `<rect x="${LW}" y="${y}" width="${BW}" height="${PH}" rx="4" fill="#FFF3C4" stroke="${INK}" stroke-width="2.6"/>` + txt(LW + BW / 2, y + PH / 2 + 1, '1 whole', { size: 20 });
    y += PH + GAP;
    rows.forEach(r => { let x = LW; const low = r.some(p => p.away) ? 34 : 0;
      r.forEach(p => { const w = BW / p.d, yy = y + (p.away ? low : 0);
        s += p.away ? `<rect x="${x + 2}" y="${yy}" width="${w - 4}" height="${PH}" rx="4" fill="#fff" stroke="${GOLD}" stroke-width="2.6" stroke-dasharray="6 4"/>`
          : `<rect x="${x + 1}" y="${yy}" width="${w - 2}" height="${PH}" rx="4" fill="${ASF_FILL[p.col]}" stroke="${p.gold ? GOLD : INK}" stroke-width="${p.gold ? 3 : 2}"/>`;
        if (w >= 30) s += txt(x + w / 2, yy + PH / 2 + 1, `1/${p.d}`, { size: w >= 44 ? 16 : 13, w: 600, fill: p.away ? '#8A6A00' : INK });
        x += w; });
      y += PH + GAP + low; });
    return svg(W, y + 2, s);
  }
  // n pieces of 1/d in rows of d (one row per whole), cols: the fill index of each piece; away: the last pieces taken off
  const asfRows = (d, cols, away) => { const rows = []; cols.forEach((c, i) => { if (i % d === 0) rows.push([]); rows[rows.length - 1].push({ d, col: c, away: away && i >= cols.length - away }); }); return rows; };
  T.push({ id: 'add-sub-fractions', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), quick = ctx.mode === 'quick';
    if (!/^G[2-5]$/.test(G)) return null;
    if (/mixed-number|multiply|divide|line-plot|pie|ratio|decimal|percent|area|compare|order|equivalent|tenths|hundredths|thousandths|number-line|count-in|of-an-amount|quantit|find-the-whole|operator|scaling|improper|money|measure|time|angle/.test(L)) return null;
    let w = (ctx.el ? asfWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Fractions?|Add(?:ing)? fractions|Subtract(?:ing)? fractions)(?=[A-Z★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+([.,!?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/True|False|Yes\b|\bNo\b|Circle|Explain|\bsays?\b|right\?|correct|agree|wrong|mistake|Is the|Is it|Are they|missing|Which|could|cards?\b|part-whole|number line|hops?\b|Count (on|back)|Start (at|on)|blue dot|Look at|×|÷|%|[<>]|\border\b|greater|smaller|less than|more than|equivalent|simplest|\d\.\d|\d\s*:\s*\d|answers\b|Find two|pairs?\b|another|bigger|half of|of \d/i.test(w)) return null;
    let kind = null, terms = null, op = '+', dec = null;
    const FR = /(\d{1,2})\/(\d{1,2})/g, fr = [...w.matchAll(FR)].map(m => [+m[1], +m[2]]);
    const RUN = /(?<![\d\/.,])(\d{1,2}(?:\/\d{1,2})?)((?:\s*(?:[+−]|-(?=\s))\s*\d{1,2}(?:\/\d{1,2})?)+)(?![\d\/]|[.,]\d)/g, runs = [...w.matchAll(RUN)];
    const DEC = /^(Decompose|Write|Colou?r) (?:(\d) )?(\d{1,2})\/(\d{1,2})(?![\d\/])(.*)$/.exec(w);
    const WF = /^(\d{1,2}) ([a-z-]+) ([+−]) (\d{1,2}) ([a-z-]+) =$/.exec(w);
    if (DEC) {
      const rest = DEC[5];
      if (!/^( in two (different )?ways| as a sum( of unit fractions| in two different ways)?| into wholes and [a-z-]+| in two colou?rs)?\.( Use the bars?( to help)?\.| Each colou?r is one part\.| Write the sum\.)?$/.test(rest)) return null;
      const W0 = DEC[2] ? +DEC[2] : 0, a = +DEC[3], d = +DEC[4];
      if (!ASF_N[d] || d > 12 || a < 1 || (W0 ? DEC[1] !== 'Decompose' || W0 > 3 || a >= d : a > d || a < 2)) return null;
      if (DEC[1] === 'Write' && !/sum|ways/.test(rest) || DEC[1] !== 'Decompose' && /wholes/.test(rest) || /into wholes and /.test(rest) && !rest.includes(`into wholes and ${asfPl(d)}`)) return null;
      if (/^Colou?r$/.test(DEC[1]) && !/colou?rs\. Write the sum/.test(rest)) return null;
      kind = 'decompose'; dec = { W: W0, a, d, unit: /unit fractions/.test(rest), two: /two (different )?ways/.test(rest) };
    } else if (WF) {
      const d = +Object.keys(ASF_N).find(k => ASF_N[k].includes(WF[2]));
      if (!d || !ASF_N[d].includes(WF[5])) return null;
      terms = [[+WF[1], d], [+WF[4], d]]; op = WF[3];
    } else if (runs.length === 1) {
      const r = runs[0], before = w.slice(0, r.index), after = w.slice(r.index + r[0].length);
      if (/\d\s*$/.test(before) || /^\s*\d/.test(after) || /^\s*=\s*\S/.test(after.replace(/^\s*=\s*$/, ''))) return null;   // a mixed number, or something after the =
      if (/\d/.test(before + after)) return null;   // other numbers in the words
      const tk = r[0].match(/\d{1,2}(?:\/\d{1,2})?|[+−-]/g);
      terms = tk.filter((x, i) => i % 2 === 0).map(x => { const m = x.split('/'); return [+m[0], m[1] ? +m[1] : 1]; });
      const os = [...new Set(tk.filter((x, i) => i % 2 === 1).map(x => x === '-' ? '−' : x))]; if (os.length !== 1) return null; op = os[0];
      const lead = before.replace(/^(Add|Subtract|Find|Work out|Complete)( three fractions| the \d+ fractions)?:?\s*$/i, '');
      if (lead.trim()) return null;
      const tail = after.replace(/^\s*=?\s*\.?\s*/, '');
      if (tail && !/^((Shade both on one bar|Draw one bar for each whole|Draw on the bars if it helps|Use the bars?|Write (the answer|it) as a mixed number( too)?|Write the answer as a whole number)\.\s*)+$/i.test(tail)) return null;
    } else if (!runs.length && fr.length >= 2 && fr.length <= 3) {   // a story, or "the difference between"
      if (/\d\s+\d{1,2}\/|\d/.test(w.replace(FR, ''))) return null;
      const add = /\b(in all|altogether|in total|the total|together)\b/i.test(w), sub = /\b(how much (more|further|longer)|how much is left|left\b|the other part|difference between)\b/i.test(w);
      if (add === sub || !/(^|\. )(Find|How)\b/.test(w) || /\b(Then|uses?|first|now|full|each|times)\b/i.test(w)) return null;
      if (sub && fr.length !== 2) return null;
      terms = fr; op = add ? '+' : '−';
      if (sub && /how much (more|further|longer)|difference between/i.test(w) && fr[0][0] / fr[0][1] < fr[1][0] / fr[1][1]) terms = [fr[1], fr[0]];
    } else if (!fr.length && !/\d/.test(w.replace(/\b(Cross out|Shade) \d+ (parts|[a-z]+ths|thirds|halves|fourths?|fifths?|sixths?|eighths?|ninths?|tenths?|thirds?)\b|\bAdd the \d fractions\b|\bfrom 1 whole\b/gi, '')) && ctx.el) {   // the sum is on the card's picture
      const ok = /^(Add( the \d+ fractions| three fractions| the [a-z]+ths)?|Subtract( from 1 whole)?|Take away( from 1 whole)?|Complete|Find the (total|difference)|Use the bars?|Use the bars?\. (Add|Subtract)|Shade the bars?|Shade \d+ parts|Then (add|subtract)|Cross out (\d+ [a-z]+( \(quarters?\))?|the parts you take away|\d+ parts)|Write the answer as a mixed number|Then write it as a (whole|mixed) number)$/i;
      const ss = w.replace(/[.!]\s*$/, '').split(/[.!]\s+/); if (!ss.every(x => ok.test(x.trim()))) return null;
      const eq = asfEqRead(ctx.el); if (!eq) return null;
      terms = eq.terms; const os = [...new Set(eq.ops)]; if (os.length !== 1) return null; op = os[0];
      if (/^Add|Then add/i.test(w) && op !== '+' || /Subtract|Take away|Cross out|difference/i.test(w) && op !== '−') return null;
      const xo = /Cross out (\d+) ([a-z]+)/i.exec(w); if (xo && (terms.length !== 2 || +xo[1] !== terms[1][0] || xo[2] !== 'parts' && ASF_N[terms[1][1]] && !ASF_N[terms[1][1]].includes(xo[2]))) return null;   // the parts to cross out are the fraction taken away
      const sh = /Shade (\d+) parts/i.exec(w); if (sh && +sh[1] !== terms[0][0]) return null;
      const nf = /Add the (\d) fractions/i.exec(w); if (nf && +nf[1] !== terms.length || /from 1 whole/i.test(w) && !(terms[0][0] === 1 && terms[0][1] === 1)) return null;
    }
    if (!kind && !terms) return null;
    const mixedAsk = /mixed number/i.test(w) ? ' Then write it as a mixed number.' : /whole number/i.test(w) ? ' Then write it as a whole number.' : '';
    let make, see;
    if (kind === 'decompose') {
      const { W: W0, a, d } = dec, s1 = `1/${d}`;
      if (W0) {
        const rows = []; for (let i = 0; i < W0; i++) rows.push({ d, cells: Array(d).fill(0) }); rows.push({ d, cells: Array.from({ length: d }, (_, i) => i < a ? 1 : null) });
        const pieces = []; for (let i = 0; i < W0; i++) pieces.push(Array.from({ length: d }, () => ({ d, col: 0 }))); pieces.push(Array.from({ length: a }, () => ({ d, col: 1 })));
        make = [{ text: `Make ${W0} wholes and ${asfNm(a, d)} with ${s1} fraction strip pieces. Fill each 1 whole strip with pieces.`, pic: () => asfStrips(pieces) },
          { text: 'Count the pieces in each whole. Count the pieces that are left.' }];
        see = [{ text: `Draw ${W0} bars for the wholes and 1 bar for the ${asfPl(d)}. Split each bar into ${d} equal parts. Shade the whole bars and ${asfNm(a, d)}.`, pic: () => asfBars(rows) },
          { text: 'Each full bar is 1 whole. Count its parts.' },
          { text: 'So write the sum: each whole, then the ' + asfPl(d) + '.' }];
        kind = 'decompose-mixed';
      } else {
        const rows = [{ d, cells: Array.from({ length: d }, (_, i) => i < a ? 1 : null) }];
        make = [{ text: `Make ${asfNm(a, d)} with ${s1} fraction strip pieces.`, pic: () => asfStrips(asfRows(d, Array(a).fill(1))) },
          { text: dec.unit ? `Each piece is 1 ${asfSg(d)}. Count the pieces.` : `Split the pieces into groups. Each group is one part of the sum.${dec.two ? ' Then split them a different way.' : ''}` }];
        see = [{ text: `Draw a bar in ${d} equal parts. Shade ${a} parts.`, pic: () => asfBars(rows) },
          { text: dec.unit ? `Each shaded part is 1 ${asfSg(d)}: one part of the sum.` : `Color the shaded parts in 2 colors. Each color is one part of the sum.${dec.two ? ' Then color them a different way.' : ''}` },
          { text: dec.two ? 'So write the 2 sums.' : 'So write the sum.' }];
      }
      if (quick) return { type: 'add-sub-fractions', kind, make: [], see: [see[0]] };
      return { type: 'add-sub-fractions', kind, make, see };
    }
    // the terms: fractions, or a whole number then 1 fraction to take away
    if (terms.length < 2 || terms.length > 3 || terms.some(f => f[0] < 1)) return null;
    const wh = terms.filter(f => f[1] === 1);
    if (wh.length) {
      if (wh.length > 1 || terms[0][1] !== 1 || terms.length !== 2 || op !== '−') return null;
      const n = terms[0][0], [a, d] = terms[1];
      if (n > 4 || !ASF_N[d] || d > 12 || n * d > 40 || a >= n * d) return null;
      kind = 'whole';
      const all = Array(n * d).fill(1), ws = n === 1 ? '' : 's';
      const rows = x => Array.from({ length: n }, (_, b) => ({ d, cells: Array(d).fill(0), x: x ? [...Array(d).keys()].filter(i => b * d + i >= n * d - a) : [] }));
      make = [{ text: `Make ${n} whole${ws} with 1/${d} fraction strip pieces: fill ${n === 1 ? 'a 1 whole strip' : `${n} whole strips`}.`, pic: () => asfStrips(asfRows(d, all.map(() => 0))) },
        { text: `Take away ${asfNm(a, d)}. Count the pieces that are left.`, pic: () => asfStrips(asfRows(d, all.map(() => 0), a)) }];
      see = [{ text: `Draw ${n === 1 ? 'a bar' : `${n} bars`} for ${n} whole${ws}. Split ${n === 1 ? 'it' : 'each bar'} into ${d} equal parts. Shade all the parts.`, pic: () => asfBars(rows(false)) },
        { text: `Cross out ${asfNm(a, d)}, from the end.`, pic: () => asfBars(rows(true)) },
        { text: `So count the parts that are not crossed out and write the answer.${mixedAsk}` }];
      if (quick) return { type: 'add-sub-fractions', kind, make: [], see: [{ text: `Draw ${n === 1 ? 'a bar' : `${n} bars`} in ${d} equal parts for ${n} whole${ws}. Cross out ${asfNm(a, d)}.`, pic: () => asfBars(rows(true)) }] };
      return { type: 'add-sub-fractions', kind, make, see };
    }
    if (terms.some(f => !ASF_N[f[1]])) return null;
    const ds = [...new Set(terms.map(f => f[1]))], Lc = ds.reduce(asfLcm, 1), val = terms.reduce((p, f, i) => p + (i && op === '−' ? -1 : 1) * f[0] / f[1], 0);
    if (op === '−' && val <= 1e-9) return null;
    const add = op === '+', cols = terms.map((_, i) => i), names = terms.map(f => asfNm(f[0], f[1]));
    if (ds.length === 1) {
      const d = ds[0], sumN = terms.reduce((p, f) => p + f[0], 0), top = add ? sumN : terms[0][0], nb = Math.ceil(top / d);
      if (d > 12 && d !== 20 || nb > 4 || terms.some((f, i) => i && !add && f[0] > top)) return null;
      kind = 'same';
      const cells = []; if (add) terms.forEach((f, i) => { for (let k = 0; k < f[0]; k++) cells.push(i); }); else for (let k = 0; k < top; k++) cells.push(0);
      const take = add ? 0 : terms.slice(1).reduce((p, f) => p + f[0], 0);   // parts crossed out
      const bars = (upto, xs) => Array.from({ length: nb }, (_, b) => ({ d, cells: Array.from({ length: d }, (_, i) => { const k = b * d + i; return k < upto ? cells[k] : null; }), x: xs ? [...Array(d).keys()].filter(i => { const k = b * d + i; return k < top && k >= top - take; }) : [] }));
      const bar1 = nb > 1 ? `Draw ${nb} bars, each in ${d} equal parts: each bar is 1 whole.` : `Draw a bar in ${d} equal parts.`;
      if (add) {
        const c2 = names.slice(1).map((nm, i) => `${nm} more in ${['blue', 'green'][i]}`);
        make = [{ text: `Make ${cmdList(names)} with 1/${d} fraction strip pieces, one color for each. All the pieces are the same size.`, pic: () => asfStrips(terms.flatMap((f, i) => asfRows(d, Array(f[0]).fill(i)))) },
          { text: `Join the pieces in a line under the 1 whole strip${nb > 1 ? ': fill 1 whole, then go on under a new strip' : ''}. Count the ${asfPl(d)}.`, pic: () => asfStrips(asfRows(d, cells)) }];
        see = [{ text: `${bar1} Shade ${names[0]} in red.`, pic: () => asfBars(bars(terms[0][0])) },
          { text: `Shade ${cmdList(c2)}, next to the red part${terms[0][0] === 1 ? '' : 's'}.`, pic: () => asfBars(bars(sumN)) },
          { text: `So count all the shaded parts and write the total in ${asfPl(d)}.${mixedAsk}` }];
        if (quick) return { type: 'add-sub-fractions', kind, make: [], see: [{ text: `Shade ${names[0]} and then ${cmdList(names.slice(1))} more on bars of ${d} equal parts. Count the shaded parts.`, pic: () => asfBars(bars(sumN)) }] };
      } else {
        const outN = cmdList(names.slice(1));
        make = [{ text: `Make ${names[0]} with 1/${d} fraction strip pieces.`, pic: () => asfStrips(asfRows(d, cells)) },
          { text: `Take away ${outN}. Count the pieces that are left.`, pic: () => asfStrips(asfRows(d, cells, take)) }];
        see = [{ text: `${bar1} Shade ${names[0]}.`, pic: () => asfBars(bars(top)) },
          { text: `Cross out ${outN} of the shaded parts, from the end.`, pic: () => asfBars(bars(top, true)) },
          { text: `So count the shaded parts that are not crossed out and write the answer in ${asfPl(d)}.${mixedAsk}` }];
        if (quick) return { type: 'add-sub-fractions', kind, make: [], see: [{ text: `Shade ${names[0]} on bars of ${d} equal parts. Cross out ${outN}. Count the shaded parts that are left.`, pic: () => asfBars(bars(top, true)) }] };
      }
      return { type: 'add-sub-fractions', kind, make, see };
    }
    // different denominators: a common size (G4-G5)
    if (!/^G[45]$/.test(G) || !ASF_N[Lc] || Lc > 24 || terms.some(f => f[0] > f[1])) return null;
    kind = ds.includes(Lc) ? 'related' : 'unlike';
    const pL = asfPl(Lc), need = ds.filter(d => d !== Lc).map(asfPl);
    const rows = fine => terms.map((f, i) => { const sub = fine ? Lc / f[1] : 1; return { d: f[1], sub, cells: Array.from({ length: f[1] * sub }, (_, k) => k < f[0] * sub ? i : null), lab: `${f[0]}/${f[1]}`, col: ASF_COL[i] }; });
    const coarse = terms.map((f, i) => Array.from({ length: f[0] }, () => ({ d: f[1], col: i })));
    const cover = terms.map((f, i) => f[1] === Lc ? coarse[i] : Array.from({ length: f[0] * Lc / f[1] }, () => ({ d: Lc, col: i, gold: true })));
    const split = `Split the ${cmdList(need)} into equal parts so every bar has ${Lc} equal parts.${kind === 'unlike' ? ` ${Lc} is in the ${cmdList(ds.map(String))} times tables.` : ''}`;
    make = [{ text: `Make ${cmdList(names)} with fraction strip pieces. The pieces are not the same size.`, pic: () => asfStrips(coarse) },
      { text: `Change to one size first: cover each piece with 1/${Lc} pieces.`, pic: () => asfStrips(cover) },
      { text: add ? `Now all the pieces are ${pL}. Join them and count.` : `Now all the pieces are ${pL}. Take away the pieces of the ${terms.length > 2 ? 'other rows' : 'bottom row'} from the top row. Count what is left.` }];
    see = [{ text: `Draw a bar for each fraction, all the same length. Shade ${cmdList(names)}.`, pic: () => asfBars(rows(false)) },
      { text: `The parts are not the same size. ${split}`, pic: () => asfBars(rows(true)) },
      { text: add ? `Count the shaded ${pL} in each bar. Add them.` : `Count the shaded ${pL} in each bar. Take the ${terms.length > 2 ? 'other numbers' : 'bottom number'} away from the top number.` },
      { text: `So write the answer in ${pL}.${mixedAsk}` }];
    if (quick) return { type: 'add-sub-fractions', kind, make: [], see: [{ text: `Change to ${pL}: ${split.charAt(0).toLowerCase() + split.slice(1)} Then ${add ? 'add' : 'subtract'} the ${pL}.`, pic: () => asfBars(rows(true)) }] };
    return { type: 'add-sub-fractions', kind, make, see };
  } });

  /* ---------------------------------------------------------------- read-scales: read a scale for mass, capacity or temperature (G1-G4)
     The card's own scale is read from its SVG: a kitchen scale dial (radial marks, labels, a pointer from the center), a
     measuring jug or beaker (marks up the side, the top of the water), a thermometer (marks, the end of the red bar or an
     arrow) or a straight scale with an arrow (also the number scales of "Use scales"). Kinds: dial, jug, thermometer, line,
     and interval (find what each interval is worth, from 2 labeled marks). The method: count the steps between 2 labeled
     marks, find what 1 step is worth, then count on from the last labeled mark before the pointer. The reading is never
     given before the So line; the value of 1 step is not given when the card asks for it.
     Make it: a kitchen scale, a measuring jug, a thermometer, or the scale on a paper strip. See it: the scale drawn again with
     gold jumps between the 2 labeled marks, then from the last labeled mark to the pointer. Balances with cubes, capacity
     (the top mark), 2 scales on one card, drawing or shading, fractions, true or false, circle and explain are left out. */
  const RS_UNIT = { g: 'g', kg: 'kg', ml: 'mL', l: 'L', liter: 'L', liters: 'L', '°c': '°C' };
  // a label: {v, u} (u: 'g' | 'kg' | 'mL' | 'L' | '°C' | ''), or null when it is not a number
  function rsLab(s) {
    const m = /^([−-]?)(\d{1,3}(?:,\d{3})+|\d+)\s*(g|kg|mL|ml|L|l|liters?|°C)?$/.exec(String(s).trim());
    return m ? { v: (m[1] ? -1 : 1) * +m[2].replace(/,/g, ''), u: m[3] ? RS_UNIT[m[3].toLowerCase()] : '' } : null;
  }
  // the card's one scale: {orient: 'dial' | 'v' | 'h', ptr: 'pointer' | 'water' | 'bar' | 'arrow', n (marks: 0..n), d (spacing), labs: {mark: label}, f (the
  // pointer, in marks, or null), unit (the unit word drawn apart from the labels), zero (the bottom of a jug is 0: no mark there)}; null when unsure
  function rsRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const tops = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')));
    if (tops.length !== 1) return null;
    const all = [tops[0], ...tops[0].querySelectorAll('svg')];
    const A = (e, k) => +e.getAttribute(k), col = e => String(e.getAttribute('stroke') || '').toLowerCase(), fill = e => String(e.getAttribute('fill') || '').toLowerCase();
    const own = (S, sel) => [...S.querySelectorAll(sel)].filter(e => e.closest('svg') === S && !e.closest('defs'));
    const near = (a, b, t) => Math.abs(a - b) <= t;
    let best = null;
    for (const S of all) {
      const lines = own(S, 'line').map(e => ({ e, x1: A(e, 'x1'), y1: A(e, 'y1'), x2: A(e, 'x2'), y2: A(e, 'y2'), c: col(e) }));
      const texts = own(S, 'text').map(e => ({ s: e.textContent.trim(), x: A(e, 'x'), y: A(e, 'y'), fs: A(e, 'font-size') || 24 }));
      const nums = texts.map(t => Object.assign({}, t, { L: rsLab(t.s) })).filter(t => t.L);
      const unitT = texts.map(t => t.s).filter(s => /^(g|kg|mL|L|°C)$/.test(s));
      const polys = own(S, 'polygon'), rects = own(S, 'rect').map(e => ({ x: A(e, 'x'), y: A(e, 'y'), w: A(e, 'width'), h: A(e, 'height'), f: fill(e) }));
      const dark = lines.filter(l => l.c === '#222' || l.c === '#000' || l.c === 'black');
      let M = null;
      // a dial: a big circle, radial marks near its edge, a colored pointer from its center
      const circ = own(S, 'circle').map(e => ({ cx: A(e, 'cx'), cy: A(e, 'cy'), r: A(e, 'r') })).filter(c => c.r >= 60).sort((a, b) => a.r - b.r)[0];
      if (circ) {
        const { cx, cy, r: R } = circ, ang = (x, y) => (Math.atan2(x - cx, cy - y) * 180 / Math.PI + 360) % 360, dist = (x, y) => Math.hypot(x - cx, y - cy);
        const ticks = dark.filter(l => dist(l.x1, l.y1) > R * .7 && dist(l.x2, l.y2) > R * .7 && dist(l.x1, l.y1) < R * 1.05 && dist(l.x2, l.y2) < R * 1.05 && near(ang(l.x1, l.y1), ang(l.x2, l.y2), 1.5)).map(l => ang(l.x1, l.y1));
        const ptrs = lines.filter(l => l.c !== '#222' && (dist(l.x1, l.y1) < 3 || dist(l.x2, l.y2) < 3)).map(l => dist(l.x1, l.y1) < 3 ? [l.x2, l.y2] : [l.x1, l.y1]).filter(([x, y]) => dist(x, y) > R * .4);
        const labs = nums.filter(t => dist(t.x, t.y - t.fs * .35) < R * .95).map(t => ({ L: t.L, a: ang(t.x, t.y - t.fs * .35) }));
        if (ticks.length >= 6 && ptrs.length <= 1 && labs.length >= 2) {
          const zl = labs.slice().sort((a, b) => a.L.v - b.L.v)[0], rel = a => ((a - zl.a + 360 + 1.5) % 360) - 1.5;
          M = { orient: 'dial', ptr: 'pointer', pos: ticks.map(rel), labs: labs.map(l => ({ L: l.L, p: rel(l.a) })), at: ptrs.length ? rel(ang(...ptrs[0])) : null };
        }
      }
      if (!M) {
        const hz = dark.filter(l => near(l.y1, l.y2, .5) && Math.abs(l.x2 - l.x1) < 60), vt = dark.filter(l => near(l.x1, l.x2, .5) && Math.abs(l.y2 - l.y1) < 60);
        if (hz.length >= 3 && hz.length > vt.length) {   // a jug or beaker: marks up the left wall, the water up to its top line
          const x0 = Math.min(...hz.map(l => Math.min(l.x1, l.x2))), ticks = hz.filter(l => near(Math.min(l.x1, l.x2), x0, 1));
          if (ticks.length !== hz.length) continue;
          const blue = c => { const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/.exec(c); return !!m && parseInt(m[1], 16) < 0xc0 && parseInt(m[3], 16) >= 0xd0; };
          const water = rects.filter(r => blue(r.f) && r.w > 40 && near(r.x, x0, 2)), red = rects.filter(r => r.f === '#d62828' && r.w < 30 && r.h > 0);
          const lvl = lines.filter(l => l.c === '#2f7fc0' && near(l.y1, l.y2, .5));
          if (!water.length && red.length === 1 && !lvl.length) {   // a thermometer standing up: the top of the red bar
            const ref = 10000; M = { orient: 'v', ptr: 'bar', thermo: true, pos: ticks.map(l => ref - l.y1), labs: nums.map(t => ({ L: t.L, p: ref - (t.y - t.fs * .36) })), at: ref - red[0].y };
          }
        }
        if (!M && hz.length >= 3 && hz.length > vt.length) {
          const x0 = Math.min(...hz.map(l => Math.min(l.x1, l.x2))), ticks = hz;
          const blue = c => { const m = /^#([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})$/.exec(c); return !!m && parseInt(m[1], 16) < 0xc0 && parseInt(m[3], 16) >= 0xd0; };
          const water = rects.filter(r => blue(r.f) && r.w > 40 && near(r.x, x0, 2));
          const lvl = lines.filter(l => l.c === '#2f7fc0' && near(l.y1, l.y2, .5));
          if (water.length !== 1 || lvl.length > 1 || ticks.some(l => !near(Math.min(l.x1, l.x2), x0, 1))) continue;
          const W = water[0], bottom = W.y + W.h, top = lvl.length ? lvl[0].y1 : W.y;
          if (lvl.length && !near(lvl[0].y1, W.y, 1)) continue;
          const labs = nums.filter(t => t.x <= x0 + 2).map(t => ({ L: t.L, p: bottom - (t.y - t.fs * .36) }));
          M = { orient: 'v', ptr: 'water', pos: ticks.map(l => bottom - l.y1), labs, at: bottom - top, bottom: true };
        } else if (!M && vt.length >= 3 && vt.length >= hz.length) {   // a thermometer or a straight scale: marks down from one line, an arrow or the end of the red bar
          const yb = Math.min(...vt.map(l => Math.min(l.y1, l.y2))), ticks = vt.filter(l => near(Math.min(l.y1, l.y2), yb, 7));
          const arrows = polys.filter(p => { const v = String(p.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number); return v.length === 6 && near(v[0], (v[2] + v[4]) / 2, 1) && v[1] > v[3]; })
            .map(p => +String(p.getAttribute('points')).trim().split(/[\s,]+/)[0]);
          const bulb = own(S, 'circle').some(e => fill(e) === '#d62828' || A(e, 'r') >= 20);
          const bars = rects.filter(r => r.f === '#d62828' && r.h < 30 && r.w > 0);
          if (arrows.length > 1 || bars.length > 1 || (arrows.length && bars.length)) continue;
          const labs = nums.filter(t => t.y > yb).map(t => ({ L: t.L, p: t.x }));
          const at = arrows.length ? arrows[0] : bars.length ? bars[0].x + bars[0].w : null;
          M = { orient: 'h', ptr: arrows.length ? 'arrow' : 'bar', thermo: bulb, pos: ticks.map(l => l.x1), labs, at };
        }
      }
      if (!M) continue;
      M.unit = unitT.length === 1 ? unitT[0] : '';
      if (best) return null;   // 2 scales
      best = M;
    }
    if (!best) return null;
    // the marks: equal steps, the labels on marks, the value of 1 step
    const M = best, P = M.pos.slice().sort((a, b) => a - b).filter((p, i, a) => !i || p - a[i - 1] > .5);
    if (P.length < 3) return null;
    const ds = P.slice(1).map((p, i) => p - P[i]), d = ds.reduce((s, x) => s + x, 0) / ds.length;
    if (ds.some(x => Math.abs(x - d) > d * .06)) return null;
    let p0 = P[0], n = P.length - 1, zero = false;
    if (M.bottom) { if (near(p0, d, d * .08)) { p0 = 0; n++; zero = true; } else if (!near(p0, 0, d * .08)) return null; }
    const idx = p => { const k = (p - p0) / d; return Math.abs(k - Math.round(k)) < .12 ? Math.round(k) : null; };
    const labs = {};
    for (const l of M.labs) { const k = idx(l.p); if (k == null || k < 0 || k > n || labs[k]) { if (M.bottom && l.L.v === 0 && near(l.p, 0, d)) { labs[0] = l.L; continue; } return null; } labs[k] = l.L; }
    if (zero && !labs[0]) labs[0] = { v: 0, u: '', virt: true };
    const ks = Object.keys(labs).map(Number).sort((a, b) => a - b);
    if (ks.filter(k => !labs[k].virt).length < 1 || ks.length < 2) return null;
    let f = null;
    if (M.at != null) { const k = (M.at - p0) / d; if (k < -.02 || k > n + .02) return null; const r2 = Math.round(k * 2) / 2; if (Math.abs(k - r2) > .1) return null; f = Math.max(0, r2); }
    return { orient: M.orient, ptr: M.ptr, thermo: !!M.thermo, n, labs, f, unit: M.unit, zero, d };
  }
  // values in one unit: g for kg and g, mL for L and mL (big: the labels are in kg or L but the answer needs g or mL)
  function rsValues(S, big) {
    const out = {}, U = l => l.u || (l.virt ? '' : S.unit), units = new Set(Object.values(S.labs).map(U).filter(Boolean));
    const k = units.has('kg') && (units.has('g') || big) || units.has('L') && (units.has('mL') || big) ? 1000 : 1;
    for (const i in S.labs) { const l = S.labs[i]; out[i] = l.v * (k > 1 && (U(l) === 'kg' || U(l) === 'L') ? 1000 : 1); }
    const unit = k > 1 ? (units.has('kg') ? 'g' : 'mL') : [...units][0] || S.unit || '';
    return { v: out, unit, k };
  }
  // draw the scale: the marks, the card's labels, the pointer (o.hide: no pointer); o.jumps [a, b]: gold jumps from mark a to mark b (b may be x.5);
  // o.ring: marks to circle in gold
  function rsPic(S, o) {
    o = o || {}; const n = S.n, L = S.labs, jumps = o.jumps, ring = new Set(o.ring || []), lab = k => { const l = L[k]; return l && !l.virt ? `${l.v < 0 ? '−' : ''}${fmt(Math.abs(l.v))}${l.u ? ' ' + l.u : ''}` : l && l.virt ? '0' : ''; };
    const big = k => L[k] != null;
    let s = defs;
    if (S.orient === 'dial') {
      const R = 150, cx = 220, cy = 220, step = S.d, A = k => k * step * Math.PI / 180, P = (k, r) => [cx + r * Math.sin(A(k)), cy - r * Math.cos(A(k))];
      s += `<circle cx="${cx}" cy="${cy}" r="${R + 14}" fill="#dfe6ee" stroke="${INK}" stroke-width="3"/><circle cx="${cx}" cy="${cy}" r="${R}" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      for (let k = 0; k <= n; k++) { const [x1, y1] = P(k, R), [x2, y2] = P(k, big(k) ? R - 20 : R - 11); s += `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="${INK}" stroke-width="${big(k) ? 3 : 1.6}"/>`;
        if (big(k)) { const [tx, ty] = P(k, R - 42); if (ring.has(k)) s += `<circle cx="${tx.toFixed(1)}" cy="${ty.toFixed(1)}" r="21" fill="#FFE08A" stroke="${GOLD}" stroke-width="3"/>`; s += txt(tx.toFixed(1), ty.toFixed(1), lab(k), { size: lab(k).length > 4 ? 16 : 22 }); } }
      if (S.unit) s += txt(cx, cy + 62, S.unit, { size: 24, fill: '#555' });
      if (jumps) { const [a, b] = jumps; for (let k = a; k < b; k += Math.min(1, b - k)) { const e = Math.min(b, k + 1), [x1, y1] = P(k, R + 20), [x2, y2] = P(e, R + 20), [qx, qy] = P((k + e) / 2, R + 20 + Math.min(22, 4 + (e - k) * step * 1.1));
        s += `<path d="M${x1.toFixed(1)} ${y1.toFixed(1)}Q${qx.toFixed(1)} ${qy.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`; } }
      if (!o.hide && S.f != null) { const [px, py] = P(S.f, R - 16); s += `<line x1="${cx}" y1="${cy}" x2="${px.toFixed(1)}" y2="${py.toFixed(1)}" stroke="${RED}" stroke-width="5" stroke-linecap="round"/>`; }
      s += `<circle cx="${cx}" cy="${cy}" r="8" fill="${INK}"/>`;
      return svg(440, 440, s);
    }
    if (S.orient === 'v') {
      const sp = Math.max(16, Math.min(40, 300 / n)), H = n * sp, x0 = 150, y0 = 30 + H, W = 170, Y = k => y0 - k * sp;
      if (S.thermo) {
        const tx = 150, Yt = k => 70 + (n - k) * sp, yB = Yt(0) + 44; let b = `<rect x="${tx - 17}" y="${Yt(n) - 24}" width="34" height="${yB - Yt(n) + 4}" rx="17" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="${tx}" cy="${yB}" r="28" fill="${o.hide ? '#fff' : RED}" stroke="${INK}" stroke-width="3"/>`;
        if (!o.hide && S.f != null) b += `<rect x="${tx - 8}" y="${Yt(S.f)}" width="16" height="${yB - Yt(S.f)}" fill="${RED}"/><circle cx="${tx}" cy="${yB}" r="20" fill="${RED}"/>`;
        for (let k = 0; k <= n; k++) b += `<line x1="${tx + 17}" x2="${tx + 17 + (big(k) ? 30 : 18)}" y1="${Yt(k)}" y2="${Yt(k)}" stroke="${INK}" stroke-width="${big(k) ? 3 : 2}"/>`;
        for (const k in L) { const t = lab(k); if (ring.has(+k)) b += `<rect x="${tx + 52}" y="${Yt(k) - 17}" width="${t.length * 14 + 14}" height="34" rx="8" fill="#FFE08A" stroke="${GOLD}" stroke-width="3"/>`; b += txt(tx + 58, Yt(k), t, { size: 22, anchor: 'start' }); }
        if (jumps) { const [a, c] = jumps; for (let k = a; k < c; k += Math.min(1, c - k)) { const e = Math.min(c, k + 1), ya = Yt(k), yb = Yt(e); b += `<path d="M${tx - 22} ${ya - 2}Q${tx - 22 - Math.min(30, (ya - yb) * .9)} ${(ya + yb) / 2} ${tx - 22} ${yb + 3}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`; } }
        if (S.unit) b += txt(tx, Yt(n) - 44, S.unit, { size: 22, fill: '#555' });
        return svg(300, yB + 40, defs + b);
      }
      if (S.f != null && !o.hide) s += `<rect x="${x0}" y="${Y(S.f)}" width="${W}" height="${S.f * sp}" fill="#9fd0f2"/><line x1="${x0}" x2="${x0 + W}" y1="${Y(S.f)}" y2="${Y(S.f)}" stroke="#2f7fc0" stroke-width="3"/>`;
      s += `<path d="M${x0 - 8} ${Y(n) - 22}L${x0} ${Y(n) - 8}L${x0} ${y0}L${x0 + W} ${y0}L${x0 + W} ${Y(n) - 14}" fill="none" stroke="${INK}" stroke-width="4"/>`;
      for (let k = S.zero ? 1 : 0; k <= n; k++) s += `<line x1="${x0}" x2="${x0 + (big(k) ? 40 : 22)}" y1="${Y(k)}" y2="${Y(k)}" stroke="${INK}" stroke-width="${big(k) ? 3 : 2}"/>`;
      for (const k in L) { const t = lab(k); if (ring.has(+k)) s += `<rect x="${x0 - 18 - t.length * 13}" y="${Y(k) - 17}" width="${t.length * 13 + 12}" height="34" rx="8" fill="#FFE08A" stroke="${GOLD}" stroke-width="3"/>`; s += txt(x0 - 12, Y(k), t, { size: 22, anchor: 'end' }); }
      if (S.unit && !Object.values(L).some(l => l.u)) s += txt(x0 + W - 24, y0 - 22, S.unit, { size: 22, fill: '#555' });
      if (jumps) { const [a, b] = jumps; for (let k = a; k < b; k += Math.min(1, b - k)) { const e = Math.min(b, k + 1), ya = Y(k), yb = Y(e), bx = x0 + 48 + Math.min(30, (ya - yb) * .9);
        s += `<path d="M${x0 + 44} ${ya - 2}Q${bx} ${(ya + yb) / 2} ${x0 + 44} ${yb + 3}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`; } }
      return svg(x0 + W + 30, y0 + 20, s);
    }
    const sp = Math.max(22, Math.min(60, 560 / n)), x0 = S.thermo ? 90 : 40, X = k => x0 + k * sp, W = X(n) + 50, yl = jumps && S.ptr === 'arrow' ? 150 : 110, tip = jumps ? 64 : 24;
    if (S.thermo) { s += `<rect x="40" y="${yl - 30}" width="${X(n) + 20 - 40}" height="30" rx="15" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="40" cy="${yl - 15}" r="28" fill="${S.ptr === 'bar' && !o.hide ? RED : '#fff'}" stroke="${INK}" stroke-width="3"/>`;
      if (S.ptr === 'bar' && !o.hide && S.f != null) s += `<rect x="40" y="${yl - 22}" width="${X(S.f) - 40}" height="14" fill="${RED}"/><circle cx="40" cy="${yl - 15}" r="20" fill="${RED}"/>`; }
    else s += `<line x1="${x0}" x2="${X(n)}" y1="${yl}" y2="${yl}" stroke="${INK}" stroke-width="3.4"/>`;
    for (let k = 0; k <= n; k++) s += `<line x1="${X(k)}" x2="${X(k)}" y1="${S.thermo ? yl : yl - (big(k) ? 20 : 14)}" y2="${yl + (big(k) ? 24 : 14)}" stroke="${INK}" stroke-width="${big(k) ? 3 : 2}"/>`;
    for (const k in L) { const t = lab(k); if (ring.has(+k)) s += `<rect x="${X(k) - t.length * 8 - 8}" y="${yl + 32}" width="${t.length * 16 + 16}" height="36" rx="8" fill="#FFE08A" stroke="${GOLD}" stroke-width="3"/>`; s += txt(X(k), yl + 51, t, { size: t.length > 5 ? 20 : 24 }); }
    if (S.unit && !Object.values(L).some(l => l.u)) s += txt(W - 24, yl - 50, S.unit, { size: 24, fill: '#555' });
    if (S.ptr === 'arrow' && !o.hide && S.f != null) s += `<line x1="${X(S.f)}" x2="${X(S.f)}" y1="${yl - tip - 48}" y2="${yl - tip - 14}" stroke="${RED}" stroke-width="4.5"/><path d="M${X(S.f)} ${yl - tip}l-10 -16h20z" fill="${RED}"/>`;
    if (jumps) { const [a, b] = jumps, top = S.thermo ? yl - 34 : yl - 24; for (let k = a; k < b; k += Math.min(1, b - k)) { const e = Math.min(b, k + 1), [xa, xb] = o.back ? [X(e), X(k)] : [X(k), X(e)];
      s += `<path d="M${xa + (o.back ? -2 : 2)} ${top}Q${(xa + xb) / 2} ${top - Math.min(34, Math.abs(xb - xa) * .8)} ${xb + (o.back ? 2 : -2)} ${top}" fill="none" stroke="${GOLD}" stroke-width="3.5" marker-end="url(#cpaAh)"/>`; } }
    return svg(W, yl + 80, s);
  }
  T.push({ id: 'read-scales', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^G[1-4]$/.test(G) || !ctx.el) return null;
    let w = cmdWords(ctx.el) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Mass|Capacity|Temperature|Scales?|Measures?)(?=[A-Z★])/, '').replace(/^[^\w]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+([.,?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/True|False|Circle|Explain|\bsays?\b|Which|Draw|Shade|Colou?r|capacity|estimate|balance|cubes?|fraction|total|difference|more|less|heavier|lighter|pours?|adds?|left\b|The pointer is on|arrows\b|numbers on/i.test(w)) return null;
    const UB = String.raw`(?:\s*(?:kg|g|mL|L|°C))*`;
    const ok = [
      String.raw`Read the (?:scale|mass|volume|liquid volume|jug|thermometer|temperature|arrow)(?: in (?:grams|kilograms|milliliters|liters))?[.?]`,
      String.raw`How many (?:grams|kilograms|milliliters|liters)\?`, String.raw`Write the (?:mass|volume|number the arrow points to)[.?]`,
      String.raw`What is the mass of the [a-z]+(?: [a-z]+)?\?`, String.raw`What mass does the scale show\?`, String.raw`Where does the pointer point\?`,
      String.raw`How much water is in the (?:beaker|jug)\?`, String.raw`(?:Then )?[Ff]ind the (?:volume|mass)\.`, String.raw`Find 1 interval(?: first)?\.`,
      String.raw`Find what each interval is worth\.`, String.raw`Each mark is worth the same\.`, String.raw`Count down from 0\.`,
      String.raw`Each line is worth \d+ (?:L|mL|g|kg)\.`, String.raw`The jug has \d+ equal parts\.`,
      String.raw`The (?:arrow|pointer) is halfway between (\d[\d,]*) (g|kg|mL|L) and (\d[\d,]*) \2\.`, String.raw`The (?:water|liquid) is halfway between 2 marks\.`,
      String.raw`(?:1 interval|1 mark|Line|Volume|Mass) =${UB}`, String.raw`(?:Each interval is|The volume is|The mass is|It is)${UB}(?:\.|$)`,
      String.raw`(\d[\d,]*)(?: (?:g|mL))? ÷ (\d+) =${UB}`];
    let rest = w, div = null, half = null;
    for (const r of ok) rest = rest.replace(new RegExp(r, 'g'), (...m) => { if (/÷/.test(r)) div = [m[1], m[2]]; if (/halfway between \(/.test(r)) half = [m[1], m[3]]; return ' '; });
    if (!/^[\s.?:=]*(?:(?:kg|g|mL|L|°C)[\s.]*)*$/.test(rest) || rest === w) return null;
    if (div && !/interval/i.test(w)) return null;
    const S = rsRead(ctx.el); if (!S) return null;
    const small = /\b(g|mL)\b/.test(w.replace(/\d[\d,]*\s*(g|mL)\b/g, ''));
    let V, ks, st;
    for (const big of [!!small, true]) {   // labels in kg or L, steps or blanks in g or mL: work in g or mL
      V = rsValues(S, big); ks = Object.keys(V.v).map(Number).sort((a, b) => a - b);
      // the value of 1 step: the same between every pair of labels next to each other
      const steps = ks.slice(1).map((k, i) => (V.v[k] - V.v[ks[i]]) / (k - ks[i]));
      if (!steps.length || steps.some(x => Math.abs(x - steps[0]) > 1e-9) || !(steps[0] > 0)) return null;
      st = steps[0]; if (st % 1 === 0 || V.k > 1 || S.f != null && S.labs[S.f]) break;
    }
    const u = V.unit, uu = x => u ? `${x}\u00a0${u}` : x, F = v => `${v < 0 ? '−' : ''}${fmt(Math.abs(v))}`;
    const lab = k => { const l = S.labs[k]; if (l.virt) return '0'; const lu = l.u || S.unit; return `${F(l.v)}${lu && l.v ? '\u00a0' + lu : ''}`; };
    const askInt = /Find what each interval is worth/i.test(w) && !/Read|Write|mass is|volume is|Volume =|Find the (volume|mass)/i.test(w);
    const blankInt = /(1 interval|1 mark|Line) =|Each interval is\s*(kg|g|mL|L|°C)?\s*\.|Find what each interval|Find 1 interval/i.test(w);
    const iw = /Line =/.test(w) ? 'line' : /1 mark =/.test(w) ? 'mark' : 'interval';
    // the start: the last labeled mark before the pointer (or above it, counting back, for "Count down from 0")
    const back = /Count down from 0/i.test(w);
    let k0 = null;
    if (!askInt) {
      if (S.f == null) return null;
      k0 = back ? ks.find(k => V.v[k] === 0) : Math.max(...ks.filter(k => k <= S.f));
      if (k0 == null || !isFinite(k0) || (back && k0 < S.f)) return null;
    }
    // the 2 labeled marks: the card's sum, or the start and the next label (else the label before it)
    let ka, kb;
    if (div) { const pr = []; ks.forEach(a => ks.forEach(b => { if (b - a === +div[1] && V.v[b] - V.v[a] === +div[0].replace(/,/g, '')) pr.push([a, b]); })); if (!pr.length) return null; [ka, kb] = pr[0]; }
    else if (k0 != null) { const nx = ks.find(k => k > k0), pv = ks.filter(k => k < k0).pop(); [ka, kb] = nx != null && !back ? [k0, nx] : [pv, k0]; if (ka == null) return null;
      if (k0 === S.f) { const o2 = ks.slice(1).map((k, i) => [ks[i], k]).find(([a, b]) => a !== k0 && b !== k0 && !S.labs[a].virt); if (o2) [ka, kb] = o2; } }   // on a label: count the steps away from it
    else { const i = ks.findIndex((k, j) => j && !S.labs[ks[j - 1]].virt); [ka, kb] = i > 0 ? [ks[i - 1], ks[i]] : [ks[0], ks[1]]; }
    const gap = kb - ka, va = V.v[ka], vb = V.v[kb], conv = V.k > 1 && (S.labs[kb].u || S.unit) !== u ? `From ${lab(ka)} to ${lab(kb)} is ${uu(F(vb - va))}. ` : '';
    const kindOf = S.orient === 'dial' ? 'dial' : S.orient === 'v' ? 'jug' : S.thermo ? 'thermometer' : 'line';
    const thing = S.orient === 'dial' ? 'kitchen scale' : S.orient === 'v' ? (/beaker/i.test(w) ? 'beaker' : 'measuring jug') : S.thermo ? 'thermometer' : 'scale';
    const ptrW = { pointer: 'the pointer', water: 'the top of the water', bar: 'the end of the red bar', arrow: 'the arrow' }[S.ptr], PtrW = ptrW.charAt(0).toUpperCase() + ptrW.slice(1);
    const virt = !!S.labs[ka].virt, pairTxt = virt ? `Find 0 at the bottom of the jug and the first labeled mark, ${lab(kb)}.` : `Find 2 labeled marks: ${lab(ka)} and ${lab(kb)}.`;
    const stepTxt = gap === 1 ? `Every mark has a label. 1 step goes from ${lab(ka)} to ${lab(kb)}.` : `From ${lab(ka)} to ${lab(kb)} there are ${gap} small steps.`;
    const valTxt = blankInt && gap === 1 ? `The jump from ${lab(ka)} to ${lab(kb)} is what 1 ${iw} is worth.` : blankInt ? `${conv}Share ${uu(F(vb - va))} into ${gap} equal step${gap > 1 ? 's' : ''}. That is what 1 ${iw} is worth.` : gap === 1 ? `${conv}Each step is ${uu(F(st))}.` : `${conv}${F(vb - va)} ÷ ${gap} = ${F(st)}, so each step is ${uu(F(st))}.`;
    let make, see, kind = kindOf;
    if (askInt) {
      kind = 'interval'; if (st % 1) return null;
      make = [{ text: `${S.orient === 'h' && !S.thermo ? 'Make the scale on a paper strip, with the labeled marks and the small marks.' : `Look at a ${thing}.`} Find ${virt ? `0 and ${lab(kb)}` : `${lab(ka)} and ${lab(kb)}`}.`, pic: () => rsPic(S, { hide: true, ring: [ka, kb] }) },
        { text: `Put a finger on ${lab(ka)}. Move it to ${lab(kb)}, one small mark at a time. Count the steps.` }];
      see = [{ text: `${pairTxt} ${stepTxt}`, pic: () => rsPic(S, { hide: true, ring: [ka, kb], jumps: [ka, kb] }) },
        { text: `The jump from ${lab(ka)} to ${lab(kb)} is ${uu(F(vb - va))}. The ${gap} steps are all the same size.` },
        { text: `So divide ${F(vb - va)} by ${gap} and write what each interval is worth.` }];
      if (quick) return { type: 'read-scales', kind, make: [], see: [{ text: `${stepTxt} Share ${uu(F(vb - va))} into ${gap} equal steps.`, pic: () => rsPic(S, { hide: true, ring: [ka, kb], jumps: [ka, kb] }) }] };
      return { type: 'read-scales', kind, make, see };
    }
    const cnt = back ? k0 - S.f : S.f - k0, whole = Math.floor(cnt), halfStep = cnt % 1 !== 0, onLab = cnt === 0;
    if (st % 1 && !(onLab && !blankInt)) return null;   // a step of half a unit: only when the pointer is on a label
    if (half && V.v[k0] + cnt * st !== (+half[0].replace(/,/g, '') + +half[1].replace(/,/g, '')) / 2 * V.k) return null;
    const blanks = (/\b(kg|L)\s+(g|mL)\b/.exec(w) || [])[0];
    const what = S.orient === 'dial' || /mass/i.test(w) ? 'mass' : S.thermo || /temperature|°C/.test(w) ? 'temperature' : S.orient === 'v' ? 'volume' : 'number';
    const soTxt = blankInt ? `So write what 1 ${iw} is worth, then the ${what}.` : blanks ? `So write the ${what} in ${/kg/.test(blanks) ? 'kilograms and grams' : 'liters and milliliters'}.` : `So write the ${what}.`;
    const countTxt = onLab ? `${PtrW} is right on a labeled mark. Read the label.`
      : `Start at ${S.labs[k0].virt ? '0, the bottom of the jug' : back ? `${lab(k0)}, the labeled mark above ${ptrW}` : `${lab(k0)}, the last labeled mark before ${ptrW}`}. Count ${back ? 'back' : 'on'} ${blankInt ? 'one step at a time' : `in steps of ${uu(F(st))}`} to ${ptrW}.${halfStep ? whole ? ' It stops halfway between 2 marks: add half a step.' : ' It stops halfway to the next mark: add half a step.' : ''}`;
    const obj = (/(?:mass of|How heavy is) the ([a-z]+(?: [a-z]+)?)/i.exec(w) || [])[1];
    if (S.orient === 'dial') make = [{ text: `Put ${obj ? 'the ' + obj : 'a toy'} on a kitchen scale. Wait for the pointer to stop.`, pic: () => rsPic(S, {}) },
      { text: 'Find the labeled mark just before the pointer. Touch each small mark after it, up to the pointer, and count.' }];
    else if (S.orient === 'v') make = [{ text: `Pour water into a ${thing}. Look at the top of the water with your eyes level with it.`, pic: () => rsPic(S, {}) },
      { text: 'Find the labeled mark just below the water. Touch each small mark up to the top of the water, and count.' }];
    else if (S.thermo) make = [{ text: `Look at a thermometer. Find ${ptrW}.`, pic: () => rsPic(S, {}) },
      { text: back ? `Find 0. Touch each small mark back from 0 to ${ptrW}, and count.` : `Find the labeled mark just before it. Touch each small mark on to ${ptrW}, and count.` }];
    else make = [{ text: 'Make the scale on a paper strip: the labeled marks and the small marks. Put a counter where the arrow points.', pic: () => rsPic(S, {}) },
      { text: 'Find the labeled mark just before the counter. Touch each small mark up to the counter, and count.' }];
    const cntPic = () => rsPic(S, { ring: onLab ? [] : [k0], jumps: onLab ? null : back ? (S.orient === 'h' ? [S.f, k0] : null) : [k0, S.f], back });
    see = [{ text: `${pairTxt} ${stepTxt}`, pic: () => rsPic(S, { ring: [ka, kb], jumps: [ka, kb] }) }, { text: valTxt }, { text: countTxt, pic: cntPic }, { text: soTxt }];
    if (onLab && !blankInt) see = [{ text: countTxt, pic: cntPic }, { text: soTxt }];
    if (quick) return { type: 'read-scales', kind, make: [], see: [{ text: onLab ? countTxt : `${blankInt ? `${stepTxt} Find what 1 step is worth.` : `Each step is ${uu(F(st))}.`} ${countTxt}`, pic: cntPic }] };
    return { type: 'read-scales', kind, make, see };
  } });

  /* ---------------------------------------------------------------- bar-model-word-problem: add and subtract stories, one or two steps (K-G5)
     Stories read one sentence at a time: a start ("Sara has 8 red pens.", "There are 15 dates.", "9 children are on a bus.",
     "A shop has 520 bottles.", "5 birds."), parts ("There are 7 green apples and 6 red apples.", "Ali has 6 red, 5 blue and
     4 green crayons."), owners ("Omar has 12 stickers. Mona has 7 stickers."), changes ("7 more get on.", "Ali eats 6.",
     "It sells 18 in the morning and 12 in the afternoon."), a known part ("8 are boys.", "250 seats are full.") and "Saad
     has 4 more cars than Bilal." Then one question (in all, now, left, how many more or fewer, how many are girls, how
     many does Saad have) and maybe a scaffold of the given numbers ("8 + 5 =", "Step 1: 28 + 15 = Step 2: − 9 =").
     Kinds: join (add to), total (put together), take (take away), part (missing part), compare (how many more or fewer),
     more-than (Saad has 4 more than Bilal), start-unknown ("Some fish are in a tank. 6 more go in. Now there are 13.
     How many at first?"), change-unknown ("15 birds. Some fly away. Now there are 7. How many fly away?") and two steps:
     join-take, take-join, take-2, part-2, more-than-total.
     Left out: claims, choices, explain, fill in or draw the bar, money, measures, time, ×, ÷, fractions, "needs", "Ali
     has 5 more than Saad. How many does Saad have?", two questions, anything not read word by word.
     Make it: counters for the story (cube towers for each part up to 20, ten rods and cubes to 99, base 10 blocks to 999,
     place value counters past that); only the given amounts are drawn.
     See it: a bar model with the whole, the parts and a ? box for the unknown (2 bars for compare), the sum or difference
     of the given numbers, one So line. The ? value is never written. */
  const BM_COL = [RED, BLUE, '#2E7D32'], BM_FILL = { [RED]: '#FDECEC', [BLUE]: '#E8F0FB', '#2E7D32': '#E3F2E1' };
  const BM_NOT = new Set(['There', 'Then', 'Some', 'The', 'A', 'An', 'It', 'They', 'He', 'She', 'Now', 'Find', 'How', 'Write', 'Step', 'Each', 'All', 'Who', 'What', 'This', 'That', 'On', 'In', 'At', 'Mom', 'Dad']);
  const BM_STOP = new Set(['are', 'is', 'were', 'was', 'in', 'on', 'at', 'get', 'go', 'fly', 'pop', 'pops', 'leave', 'break', 'fall', 'sit', 'come', 'came', 'more', 'fewer', 'than', 'and', 'to', 'for', 'of', 'away', 'run', 'swim', 'walk', 'melt', 'arrive', 'join']);
  // the noun after a number: up to 3 lowercase words, cut at a verb or a small word
  const bmNoun = s => { const out = []; for (const x of String(s || '').trim().split(' ')) { if (!/^[a-z]+$/.test(x) || BM_STOP.has(x) || out.length === 3) break; out.push(x); } return out.join(' '); };
  // how to make n in the Make it step
  const bmMk = (n, top) => (top = Math.max(n, top || 0)) <= 20 ? `Count out ${n} ${n === 1 ? 'counter' : 'counters'}` : top <= 99 ? `Make ${n} with ten rods and cubes` : top <= 999 ? `Make ${n} with base 10 blocks` : `Make ${fmt(n)} with place value counters`;
  const bmFor = nn => nn ? ` for the ${nn}` : '';
  // cube towers (all numbers up to 20): [{n, col, lab}], side by side, the label under each
  function bmTowers(ts) {
    const c = 16, g = Math.max(70, ...ts.map(t => String(t.lab).length * 12 + 16)), W = Math.max(200, 40 + ts.length * g), H = 40 + 20 * c + 40, y0 = H - 40; let s = '';
    ts.forEach((t, i) => { const x = 40 + i * g;
      for (let q = 0; q < t.n; q++) s += `<rect x="${x}" y="${y0 - (q + 1) * c}" width="34" height="${c}" fill="${BM_FILL[t.col] || '#fff'}" stroke="${t.col}" stroke-width="2"/>`;
      s += txt(x + 17, y0 + 18, t.lab, { size: 20, fill: t.col }); });
    const top = y0 - Math.max(...ts.map(t => t.n)) * c - 14;
    return svgV(W, top, H - top, s);
  }
  // counters (up to 20) in rows of 10, a gap after 5, all in one color, the number under them
  function bmCounters(n, col, lab) {
    const g = 40, r = 15, rows = Math.ceil(n / 10), W = 40 + Math.min(n, 10) * g + (n > 5 ? 16 : 0); let s = '';
    for (let i = 0; i < n; i++) { const c = i % 10, x = 20 + c * g + (c >= 5 ? 16 : 0) + g / 2, y = 24 + Math.floor(i / 10) * g;
      s += `<circle cx="${x}" cy="${y}" r="${r}" fill="${BM_FILL[col] || '#fff'}" stroke="${col}" stroke-width="2.6"/>`; }
    s += txt(W / 2, 24 + rows * g, lab, { size: 22, fill: col });
    return svg(Math.max(W, 120), 40 + rows * g, s);
  }
  // bars: rows [{name, segs:[{w, lab, col, dash}]}] drawn to one scale; o.top: a brace over row 0 with its label;
  // o.under: a brace under the last row with its label; o.right: a brace right of all the rows with its label
  function bmBars(rows, o) {
    o = o || {}; const names = rows.map(r => r.name || ''), LW = names.some(Boolean) ? Math.max(...names.map(n => n.length)) * 12 + 24 : 20;
    const RW = o.right ? 70 : 20, W = 640, BW = W - LW - RW, M = Math.max(...rows.map(r => r.segs.reduce((p, q) => p + q.w, 0)));
    const BH = 58, GAP = 22, y0 = o.top ? 66 : 12; let s = '', y = y0;
    rows.forEach((r, i) => { let x = LW;
      if (r.name) s += txt(LW - 12, y + BH / 2 + 1, r.name, { size: 20, anchor: 'end', fill: '#333' });
      r.segs.forEach(g => { const w = BW * g.w / M, c = g.col || INK;
        s += `<rect x="${x}" y="${y}" width="${w}" height="${BH}" fill="${g.dash || g.ghost ? '#fff' : BM_FILL[c] || '#F1F4F8'}" stroke="${g.dash ? INK : g.ghost ? MUTE : c}" stroke-width="2.6" ${g.dash || g.ghost ? 'stroke-dasharray="8 6"' : ''}/>`;
        const L = String(g.lab), fs = w < 56 ? 15 : w < 90 ? 19 : 24;
        if (g.lab != null && w >= L.length * fs * .55) s += txt(x + w / 2, y + BH / 2 + 1, L, { size: fs, fill: g.dash ? INK : c, w: g.dash ? 800 : 700 });
        x += w; });
      r.end = x; y += BH + GAP; });
    const brace = (x1, x2, yy, up) => `<path d="M${x1} ${yy + (up ? 10 : -10)}V${yy}H${x2}V${yy + (up ? 10 : -10)}" fill="none" stroke="${INK}" stroke-width="2.5"/>`;
    if (o.top) { s += brace(LW, rows[0].end, y0 - 18, true) + txt((LW + rows[0].end) / 2, y0 - 40, o.top, { size: 24, fill: o.topCol || INK }); }
    let H = y - GAP + 14;
    if (o.under) { const r = rows[rows.length - 1], yy = H + 2; s += brace(LW, r.end, yy, false) + txt((LW + r.end) / 2, yy + 24, o.under, { size: 24 }); H = yy + 46; }
    if (o.right) { const xr = Math.max(...rows.map(r => r.end)) + 12, ya = y0, yb = y - GAP;
      s += `<path d="M${xr} ${ya}H${xr + 12}V${yb}H${xr}" fill="none" stroke="${INK}" stroke-width="2.5"/>` + txt(xr + 36, (ya + yb) / 2, o.right, { size: 26 }); }
    return svg(W, H, s);
  }
  // display widths: no part thinner than 14% of the biggest row, so every label fits
  const bmW = (vs, M) => vs.map(v => Math.max(v, M * .14));
  T.push({ id: 'bar-model-word-problem', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^(K|G[1-5])$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^[★\s]+/, '').replace(/\s+([.,?!:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/True|False|\bIs |\bYes\b|\bNo\b/.test(w)) return null;
    if (/\bsays?\b|Explain|Circle|Which|choose|Check|wrong|right\b|correct|Fill|\bbars?\b|bar model|Show|know|sentence|×|÷|\*|\btimes\b|\beach\b|\bhalf|halves|third|fourth|quarter|share|equal|\bgroups?\b|\brows?\b|\bpacks?\b|\bbox(es)?\b|\bbags?\b|\bof \d|needs?\b|\bneed\b|exchange|round|nearest|estimate|about|≈|%|\/|\bQR\b|\bdh\b|riyal|dirham|price|costs?\b|\d\.\d|\(|\bor\b|both|same|teams?\b|pairs?\b|left over|Mr\.|Mrs\.|Dr\./i.test(w)) return null;
    if (/\d\s*(?:cm|mm|km|m|g|kg|mL|ml|L|l|lb|oz|ft|in)\b(?! the\b| a\b| her\b| his\b| its\b| one\b)|\b(?:liters?|litres?|hours?|minutes?|seconds?|days?|weeks?|months?|years?|meters?|metres?|inch(?:es)?|feet|foot|pounds?|grams?|kilograms?|miles?|degrees?|tall|long|longer|shorter|taller|heavier|lighter|mass|weighs?)\b/i.test(w)) return null;
    // the card asks which operation (+ and − to circle in its picture): a choice, left out
    if (ctx.el && ctx.el.querySelectorAll && [...ctx.el.querySelectorAll('svg')].some(S => { const ts = [...S.querySelectorAll('text')].map(x => x.textContent.trim()); return ts.includes('+') && (ts.includes('−') || ts.includes('-')); })) return null;
    // the question and the scaffold after it
    const qm = /^(.*?[.!])\s*((?:Find |Write )?(?:[Hh]ow many|the difference|the total|the subtraction)[^.?]*[.?])(.*)$/.exec(w);
    if (!qm) return null;
    const story = qm[1], Qraw = qm[2], tail = qm[3].replace(/Step [12]:/g, ' ');
    const NUM = /\d{1,3}(?:,\d{3})+|\d+/g, vals = (story.match(NUM) || []).map(x => +x.replace(/,/g, ''));
    const mk = n => bmMk(n, Math.max(...vals));
    if (vals.length < 2 || vals.length > 4 || vals.some(v => v < 1)) return null;
    if ((Qraw.match(NUM) || []).length) return null;
    if (/[Hh]ow many|\?\s*[A-Za-z]/.test(tail) || (tail.match(/[A-Za-z]+/g) || []).length > 6) return null;
    if (/\d[\s_]+\d/.test(tail)) return null;   // "23 14 =": the child picks the sign
    if (!/^[\s\d,+−\-=?:_.A-Za-z]*$/.test(tail) || !(tail.match(NUM) || []).every(x => vals.includes(+x.replace(/,/g, '')))) return null;
    // ---- the story, one sentence at a time
    const NM = String.raw`[A-Z][a-z]+`, NN = String.raw`((?:[a-z]+ ){0,2}[a-z]+)`, PL = String.raw`(?: (?:in|on|at|into) (?:a|an|the) [a-z]+(?: [a-z]+)?)?`, WHEN = String.raw`(?: (?:in the (?:morning|afternoon|evening)|on [A-Z][a-z]+|in [A-Z][a-z]+))?`;
    const isNm = s => s && !BM_NOT.has(s) && /^[A-Z][a-z]+$/.test(s);
    const ev = [];
    const sents = story.match(/[^.!]+[.!]/g) || [];
    for (let sn of sents) {
      sn = sn.trim().replace(/[.!]$/, '').replace(/^(?:Then|First) /, '').replace(/^There were/, 'There are').replace(/, then /, ' then ');
      const ns = (sn.match(NUM) || []).map(x => +x.replace(/,/g, '')); const S = sn.replace(NUM, '#'); let r;
      if ((r = new RegExp(`^(${NM}) (?:has|had|scores|scored|reads|read|collects|collected) # (?:[a-z]+ )?(more|fewer) (?:${NN} )?than (${NM})$`).exec(S)) && isNm(r[1]) && isNm(r[4]) && ns.length === 1) ev.push({ t: 'cmp', who: r[1], n: ns[0], dir: r[2], base: r[4], noun: r[3] || '' });
      else if ((r = new RegExp(`^(${NM}) (?:has|had|scores|scored|reads|read|collects|collected|sees|picks|makes|plants|walks|finds) #(?: ${NN})?$`).exec(S)) && isNm(r[1]) && ns.length === 1 && !/ (?:more|fewer)\b/.test(S)) ev.push({ t: 'own', who: r[1], n: ns[0], noun: bmNoun(r[2]) });
      else if ((r = new RegExp(`^(${NM}) (?:has|had|plants|picks|makes) # ${NN}(?:, # ${NN})? and # ${NN}$`).exec(S)) && isNm(r[1])) ev.push({ t: 'parts', who: r[1], ns, nouns: [r[2], r[3], r[4]].filter(Boolean).map(bmNoun) });
      else if ((r = new RegExp(`^There (?:are|were|is) # ${NN}(?:, # ${NN})? and # ${NN}${PL}$`).exec(S))) ev.push({ t: 'parts', ns, nouns: [r[1], r[2], r[3]].filter(Boolean).map(bmNoun) });
      else if ((r = new RegExp(`^# ${NN} and # ${NN} (?:are|were) (?:in|on|at) (?:a|an|the) [a-z]+(?: [a-z]+)?$`).exec(S))) ev.push({ t: 'parts', ns, nouns: [r[1], r[2]].map(bmNoun) });
      else if ((r = new RegExp(`^(?:A|The) ([a-z]+(?: [a-z]+)?) has # ${NN} and # ${NN}$`).exec(S))) ev.push({ t: 'parts', place: r[1], ns, nouns: [r[2], r[3]].map(bmNoun) });
      else if ((r = new RegExp(`^There (?:are|were|is) # ${NN}${PL}$`).exec(S)) && ns.length === 1) ev.push({ t: 'start', n: ns[0], noun: bmNoun(r[1]) });
      else if ((r = new RegExp(`^(?:A|The) ([a-z]+(?: [a-z]+)?) has #(?: ${NN})?$`).exec(S)) && ns.length === 1) ev.push({ t: 'start', place: r[1], n: ns[0], noun: bmNoun(r[2]) });
      else if ((r = /^# ([a-z]+(?: [a-z]+)?) (?:are|is|were|was) ((?:in|on|at) (?:a|an|the) [a-z]+(?: [a-z]+)?)$/.exec(S)) && ns.length === 1 && !ev.length) ev.push({ t: 'start', n: ns[0], noun: bmNoun(r[1]), where: r[2] });
      else if ((r = /^# ([a-z]+(?: [a-z]+)?)( (?:in|on|at) (?:a|an|the) [a-z]+(?: [a-z]+)?)?$/.exec(S)) && ns.length === 1 && !ev.length && bmNoun(r[1]) === r[1]) ev.push({ t: 'start', n: ns[0], noun: r[1], where: (r[2] || '').trim(), bare: true });
      else if ((r = /^# ([a-z]+ [a-z]+)$/.exec(S)) && ns.length === 1 && ev.length === 1 && ev[0].bare && bmNoun(r[1]) === r[1] && r[1].split(' ')[1] === ev[0].noun.split(' ').pop() && ev[0].noun.includes(' ')) { const f0 = ev.pop(); ev.push({ t: 'parts', ns: [f0.n, ns[0]], nouns: [f0.noun, r[1]] }); }
      else if ((r = new RegExp(`^# more(?: ${NN})?$`).exec(S)) && ns.length === 1 && ev.length) ev.push({ t: 'join', n: ns[0] });
      // an unknown start or change: "Some fish are in a tank.", "Then Joud got some more.", "Some fly away.", "Now there are 13 fish."
      else if ((r = new RegExp(`^(?:Some ${NN} (?:are|is) (?:in|on|at) (?:a|an|the) [a-z]+(?: [a-z]+)?|There are some ${NN}${PL})$`).exec(S)) && !ns.length && !ev.length) ev.push({ t: 'some', noun: bmNoun(r[1] || r[2]) });
      else if ((r = new RegExp(`^(?:(It|Mom|Dad|${NM}) (?:gets|got|finds|found|buys|bought) some more(?: ${NN})?|(?:Some )?[Mm]ore ${NN} (?:come|came|arrive|arrived|get on|got on|go in|went in))$`).exec(S)) && !ns.length && ev.length === 1) ev.push({ t: 'someJoin', who: r[1] });
      else if ((r = new RegExp(`^(?:Some(?: ${NN})? (?:fly away|flew away|leave|left|pop|popped|get off|got off|are eaten|were eaten|are sold|were sold)|(${NM}) (?:eats|ate|sells|sold|gives away|gave away) some(?: ${NN})?)$`).exec(S)) && !ns.length && ev.length === 1) ev.push({ t: 'someLeave', who: r[2] });
      else if ((r = new RegExp(`^(?:Now (?:there (?:are|is) #|(${NM}) has #|# (?:are|is) left)|# (?:(?:${NN}) )?(?:are|is) left)(?: ${NN})?${PL}$`).exec(S)) && ns.length === 1 && ev.length === 2) ev.push({ t: 'now', n: ns[0], who: r[1] });
      // changes
      else if ((r = new RegExp(`^# (more )?(?:${NN} )?(?:get on|gets on|go in|goes in|get in|come|comes|came|arrive|join|come in|go on|are put back|go back|jump in|jumps in|swim in)(?: the [a-z]+)?$`).exec(S)) && ns.length === 1) ev.push({ t: 'join', n: ns[0] });
      else if ((r = new RegExp(`^(${NM}) (?:gets|got|finds|found|buys|bought|brings|brought|picks|adds) # (more)(?: ${NN})?${WHEN}$`).exec(S)) && (isNm(r[1]) || r[1] === 'It' || /^(Mom|Dad)$/.test(r[1]))) ev.push({ t: 'join', n: ns[0], who: r[1] });
      else if ((r = new RegExp(`^(It|${NM}) (?:gets|buys|bought|got) #(?: ${NN})?${WHEN}$`).exec(S)) && (isNm(r[1]) || r[1] === 'It') && ns.length === 1) ev.push({ t: 'join', n: ns[0], who: r[1] });
      else if ((r = new RegExp(`^# (?:more )?(?:${NN} )?(?:pop|pops|fly away|flies away|get off|gets off|get out|gets out|leave|leaves|break|breaks|fall|falls|fall down|falls down|are eaten|is eaten|are taken|are taken away|is taken away|are taken out|are sold|are used|run away|swim away|go away|walk away|melt|are lent|are given away)${WHEN}(?: the [a-z]+)?$`).exec(S)) && ns.length === 1 && !/\bmore\b/.test(r[1] || '')) ev.push({ t: 'leave', n: ns[0] });
      else if ((r = new RegExp(`^(It|${NM}) (?:eats|ate|sells|sold|uses|used|loses|lost|takes|took|lends)( away)? #(?: ${NN})?( away)?${WHEN}$`).exec(S)) && (isNm(r[1]) || r[1] === 'It') && ns.length === 1) ev.push({ t: 'leave', n: ns[0], who: r[1], hard: /loses|lost|lends/.test(S) });
      else if ((r = new RegExp(`^(It|${NM}) gives(?: away #(?: ${NN})?| #(?: ${NN})?(?: away| to (${NM})))$`).exec(S)) && (isNm(r[1]) || r[1] === 'It') && ns.length === 1) ev.push({ t: 'leave', n: ns[0], who: r[1], hard: true });
      else if ((r = new RegExp(`^(${NM}) gives (${NM}) # ${NN}$`).exec(S)) && isNm(r[1]) && isNm(r[2])) ev.push({ t: 'leave', n: ns[0], who: r[1], hard: true });
      else if ((r = new RegExp(`^(It|${NM}) (?:sells|sold|uses|used|eats|ate) # (?:in the morning|on [A-Z][a-z]+) and # (?:in the afternoon|on [A-Z][a-z]+)$`).exec(S)) && (isNm(r[1]) || r[1] === 'It')) { ev.push({ t: 'leave', n: ns[0], who: r[1] }); ev.push({ t: 'leave', n: ns[1], who: r[1] }); }
      else if ((r = new RegExp(`^(${NM}) (?:reads|eats|uses) # ${NN} then # ${NN}$`).exec(S)) && isNm(r[1])) { ev.push({ t: 'leave', n: ns[0], who: r[1] }); ev.push({ t: 'leave', n: ns[1], who: r[1] }); }
      // a known part of the whole
      else if ((r = /^# (?:([a-z]+(?: [a-z]+)?) )?(?:are|is) ((?:not )?[a-z]+|in the [a-z]+)$/.exec(S)) && ns.length === 1 && !['left', 'more', 'fewer', 'there'].includes(r[2])) ev.push({ t: 'part', n: ns[0], noun: bmNoun(r[1] || ''), adj: r[2] });
      else if ((r = /^# ([a-z]+) sit down$/.exec(S))) ev.push({ t: 'sit', ns, nouns: [r[1]] });
      else if ((r = /^# ([a-z]+) and # ([a-z]+) sit down$/.exec(S))) ev.push({ t: 'sit', ns, nouns: [r[1], r[2]] });
      else if (/^The rest are [a-z]+$/.test(S)) ev.push({ t: 'rest' });
      else return null;
    }
    const used = ev.reduce((p, e) => p + (e.ns ? e.ns.length : e.n != null ? 1 : 0), 0); if (used !== vals.length) return null;
    // ---- the question
    let Q = Qraw.replace(/^(?:Find|Write) /, '').replace(/[.?]$/, ''); Q = Q.charAt(0).toLowerCase() + Q.slice(1);
    let q = null, qName = null, qAdj = null, r;
    if ((r = new RegExp(`^how many (more|fewer) (?:${NN} )?(?:does|do|did) (${NM}) (?:have|read|score|walk|get)$`).exec(Q)) || (r = new RegExp(`^how many (more|fewer) (?:${NN} )?(${NM}) (?:has|reads|scores|walks|gets)$`).exec(Q))) { q = r[1]; qName = r[3]; }
    else if (/^the difference$/.test(Q)) q = 'diff';
    else if (/^how many\b(?:(?! more\b| fewer\b| left\b| now\b| at first\b).)* (?:in all|altogether|in total)$/.test(Q)) q = 'tot';
    else if (/^the total$/.test(Q)) q = 'tot';
    else if (/^how many [a-z]+ there are$|^how many (?!now$|left$)[a-z]+$/.test(Q)) q = 'totN';
    else if (/^how many (?:[a-z]+ )?(?:are|is) left$|^how many (?:[a-z]+ )?left$|^how many (?:[a-z]+ )?(?:are|is|does [A-Z][a-z]+ have|do they have) left$/.test(Q)) q = 'left';
    else if (/^how many (?:[a-z]+ )?(?:are |is )?(?:there |there are |are there |does [A-Z][a-z]+ have |do they have |does it have |it has |[A-Z][a-z]+ has |(?:are |is )?(?:on|in) the [a-z]+ )?now$/.test(Q)) q = 'now';
    else if ((r = /^how many (?:([a-z]+) )?(?:are|is) ((?:not )?(?:[a-z]+|in the [a-z]+))$/.exec(Q)) && !['left', 'there'].includes(r[2])) { q = 'part'; qAdj = r[2]; }
    else if ((r = new RegExp(`^how many (?:${NN} )?(?:does|did) (${NM}) (?:have|score|read|get)$`).exec(Q)) || (r = new RegExp(`^how many (?:${NN} )?(${NM}) (?:has|scores|reads|gets)$`).exec(Q))) { q = 'who'; qName = r[2]; }
    else if (/^(?:the subtraction|how many are left)$/.test(Q)) q = 'left';
    else if (/^how many\b(?:(?! more\b| fewer\b| left\b| now\b).)* at first$/.test(Q)) q = 'first';
    else if ((r = new RegExp(`^how many (?:${NN} )?(?:did (${NM}) (?:get|find|buy)|(?:come|came|fly away|flew away|leave|left|got on|get on|pop|popped|were sold|are sold|were eaten|are eaten))$`).exec(Q))) { q = 'change'; qName = r[2] || null; }
    if (!q || (qName && !isNm(qName))) return null;
    // ---- the kind
    const E = ev.filter(e => e.t !== 'rest'), tt = E.map(e => e.t).join(' ');
    const first = E[0], owner = first.who || null, noun = /^(counters?|cubes?)$/.test(first.noun || '') ? '' : first.noun || '';
    if (first.nouns) { const ln = first.nouns[first.nouns.length - 1].split(' '); if (ln.length > 1) first.nouns = first.nouns.map(x => x.includes(' ') ? x : `${x} ${ln[ln.length - 1]}`); }
    let kind = null, A = {};
    const okLeave = e => !e.who || e.who === owner || (!owner && !e.hard && (e.who !== 'It' || first.place)) || (e.who === 'It' && first.place);
    const okJoin = e => !e.who || e.who === owner || (e.who === 'It' && first.place) || (!owner && !first.place && e.who !== 'It');
    if ((first.t === 'start' || first.t === 'own') && E.length >= 2 && E.length <= 3 && E.slice(1).every(e => e.t === 'join' && okJoin(e)) && /^(now|tot|left)$/.test(q) && q !== 'left') { kind = E.length === 2 ? 'join' : 'join-2'; A.parts = E.map(e => e.n); }
    else if (first.t === 'parts' && E.length === 1 && /^(tot|totN|who)$/.test(q) && (q !== 'who' || qName === first.who) && (q !== 'totN' || !first.who)) { kind = 'total'; A.parts = first.ns; A.nouns = first.nouns; }
    else if (tt === 'own own' && q === 'tot' && (first.who !== E[1].who || first.noun && E[1].noun && first.noun !== E[1].noun)) { kind = 'total'; A.parts = [first.n, E[1].n]; if (first.who !== E[1].who) A.names = [first.who, E[1].who]; else A.nouns = [first.noun, E[1].noun]; }
    else if (tt === 'parts join' && okJoin(E[1]) && /^(now|tot)$/.test(q)) { kind = 'join-2'; A.parts = first.ns.concat(E[1].n); }
    else if ((first.t === 'start' || first.t === 'own') && E.length >= 2 && E.length <= 3 && E.slice(1).every(e => e.t === 'leave' && okLeave(e)) && /^(left|now)$/.test(q)) {
      A.whole = first.n; A.parts = E.slice(1).map(e => e.n); if (A.parts.reduce((p, v) => p + v, 0) >= A.whole) return null; kind = E.length === 2 ? 'take' : 'take-2'; }
    else if ((first.t === 'start' || first.t === 'own') && tt.split(' ').slice(1).join(' ') === 'join leave' && okJoin(E[1]) && okLeave(E[2]) && /^(left|now)$/.test(q)) { kind = 'join-take'; A.a = first.n; A.b = E[1].n; A.c = E[2].n; if (A.c >= A.a + A.b) return null; }
    else if ((first.t === 'start' || first.t === 'own') && tt.split(' ').slice(1).join(' ') === 'leave join' && okLeave(E[1]) && okJoin(E[2]) && /^(left|now)$/.test(q)) { kind = 'take-join'; A.a = first.n; A.b = E[1].n; A.c = E[2].n; if (A.b >= A.a) return null; }
    else if (tt === 'parts leave' && first.ns.length === 2 && okLeave(E[1]) && /^(left|now)$/.test(q)) { kind = 'join-take'; A.a = first.ns[0]; A.b = first.ns[1]; A.c = E[1].n; A.nouns = first.nouns; if (A.c >= A.a + A.b) return null; }
    else if ((first.t === 'start' || first.t === 'own') && (tt === `${first.t} part` || tt === `${first.t} sit`) && q === 'part') {
      const p = E[1]; A.whole = first.n; A.parts = p.ns || [p.n]; if (A.parts.reduce((x, v) => x + v, 0) >= A.whole) return null;
      if (p.t === 'sit' && !/^(empty|not full)$/.test(qAdj)) return null;
      if (p.t === 'part' && (qAdj === p.adj || (/^not /.test(qAdj) && qAdj.slice(4) !== p.adj) || (/^not /.test(p.adj)))) return null;   // "8 are boys ... how many are girls"; "29 are blue ... how many are not blue"
      A.adj = p.t === 'sit' ? 'the full seats' : p.adj; A.qAdj = qAdj; A.partNoun = p.t === 'sit' ? '' : p.noun || ''; kind = A.parts.length === 1 ? 'part' : 'part-2'; }
    else if (tt === 'own own' && first.who !== E[1].who && (/^(more|fewer)$/.test(q) || q === 'diff')) {
      const [x, y] = [first, E[1]]; if (x.n === y.n) return null;
      const big = x.n > y.n ? x : y, small = big === x ? y : x;
      if (q === 'more' && qName !== big.who || q === 'fewer' && qName !== small.who) return null;
      kind = 'compare'; A.big = big; A.small = small; A.dir = q; }
    else if (tt === 'own cmp' && E[1].base === first.who && E[1].who !== first.who && (q === 'who' && qName === E[1].who || q === 'tot')) {
      const c = E[1]; if (c.dir === 'fewer' && c.n >= first.n) return null;
      kind = q === 'tot' ? 'more-than-total' : 'more-than'; A.x = first; A.c = c; }
    else if (tt === 'some join now' && q === 'first' && okJoin(E[1]) && E[2].n > E[1].n && !E[2].who) { kind = 'start-unknown'; A.whole = E[2].n; A.known = E[1].n; A.join = true; }
    else if (tt === 'some leave now' && q === 'first' && okLeave(E[1]) && !E[2].who) { kind = 'start-unknown'; A.parts = [E[1].n, E[2].n]; A.join = false; }
    else if ((first.t === 'start' || first.t === 'own') && E.length === 3 && E[1].t === 'someJoin' && E[2].t === 'now' && q === 'change' && E[2].n > first.n && (!E[1].who || E[1].who === owner || !owner && !first.place) && (!E[2].who || E[2].who === owner) && (!qName || qName === owner)) { kind = 'change-unknown'; A.whole = E[2].n; A.known = first.n; A.join = true; }
    else if ((first.t === 'start' || first.t === 'own') && E.length === 3 && E[1].t === 'someLeave' && E[2].t === 'now' && q === 'change' && E[2].n < first.n && (!E[1].who || E[1].who === owner) && (!E[2].who || E[2].who === owner) && !qName) { kind = 'change-unknown'; A.whole = first.n; A.known = E[2].n; A.join = false; }
    if (!kind) return null;
    // ---- the words for the steps
    const col = i => BM_COL[i] || INK, F = fmt;
    const nn = noun ? noun : '';
    let make = [], see = [];
    const small20 = a => a.every(v => v <= 20);
    const sumT = ps => ps.map(F).join(' + ');
    if (kind === 'join' || kind === 'join-2' || kind === 'total') {
      const ps = A.parts, M = ps.reduce((p, v) => p + v, 0), ws = bmW(ps, M);
      const nouns = A.nouns || (A.names ? A.names.map(n => `${n}’s`) : null);
      if (kind === 'total' && small20(ps)) make = [{ text: ps.map((v, i) => `Make a tower of ${v} ${v === 1 ? 'cube' : 'cubes'}${nouns && nouns[i] ? (A.names ? ` for ${A.names[i]}` : bmFor(nouns[i])) : ''}.`).join(' '), pic: () => bmTowers(ps.map((v, i) => ({ n: v, col: col(i), lab: F(v) }))) }, { text: 'Put the towers together.' }, { text: 'Count all the cubes.' }];
      else if (kind === 'total') make = [{ text: ps.map((v, i) => `${mk(v)}${nouns && nouns[i] ? (A.names ? ` for ${A.names[i]}` : bmFor(nouns[i])) : ''}.`).join(' ') }, { text: 'Put them all together.' }, { text: ps.some(v => v > 20) ? 'Count them all. Start with the biggest blocks.' : 'Count them all.' }];
      else make = [{ text: `${mk(ps[0])}${bmFor(nn)}.`, pic: ps[0] <= 20 ? () => bmCounters(ps[0], col(0), F(ps[0])) : null },
        { text: ps.slice(1).map((v, i) => `${i ? 'Then put' : 'Put'} ${F(v)} more with them.`).join(' ') }, { text: ps.some(v => v > 20) ? 'Count them all. Start with the biggest blocks.' : 'Count them all.' }];
      const pl = cmdList(ps.map(F));
      see = [{ text: `Draw a bar model. The parts are ${pl}. The whole is the ? box.`, pic: () => bmBars([{ segs: ps.map((v, i) => ({ w: ws[i], lab: F(v), col: col(i) })) }], { top: '?' }) },
        { text: `Add the parts: ${sumT(ps)}.` }, { text: kind === 'total' || q === 'tot' ? 'So write the total.' : 'So write how many there are now.' }];
    } else if (kind === 'take' || kind === 'take-2' || kind === 'part' || kind === 'part-2') {
      const ps = A.parts, rest = A.whole - ps.reduce((p, v) => p + v, 0), ws = bmW(ps.concat(rest), A.whole), isPart = /^part/.test(kind);
      const segs = ps.map((v, i) => ({ w: ws[i], lab: F(v), col: col(i + 1) })).concat({ w: ws[ps.length], lab: '?', dash: true });
      const bar = () => bmBars([{ segs }], { top: F(A.whole), topCol: col(0) });
      if (isPart) {
        const pn = A.partNoun ? `${A.partNoun} ` : '';
        make = [{ text: `${mk(A.whole)}${bmFor(nn)}.`, pic: A.whole <= 20 ? () => bmCounters(A.whole, col(0), F(A.whole)) : null },
          { text: kind === 'part' ? `Move ${F(ps[0])} ${pn}to one side. They are ${A.adj}.` : `Move ${F(ps[0])} to one side. Then move ${F(ps[1])} to one side.` },
          { text: 'Count the rest.' }];
        see = [{ text: `Draw a bar model. The whole is ${F(A.whole)}. ${kind === 'part' ? `One part is ${F(ps[0])}.` : `The parts you know are ${F(ps[0])} and ${F(ps[1])}.`} The other part is the ? box.`, pic: bar },
          { text: kind === 'part' ? `Take the part from the whole: ${F(A.whole)} − ${F(ps[0])}.` : `Add the parts you know: ${F(ps[0])} + ${F(ps[1])}. Take that from ${F(A.whole)}.` },
          { text: 'So write the missing part.' }];
      } else {
        make = [{ text: `${mk(A.whole)}${bmFor(nn)}.`, pic: A.whole <= 20 ? () => bmCounters(A.whole, col(0), F(A.whole)) : null },
          { text: `Take away ${F(ps[0])}.${ps[1] ? ` Then take away ${F(ps[1])}.` : ''}${A.whole >= 100 ? ' Change a ten for 10 ones, or a hundred for 10 tens, when you need to.' : A.whole > 20 ? ' Change a ten for 10 ones when you need to.' : ''}` }, { text: 'Count what is left.' }];
        see = [{ text: `Draw a bar model. The whole is ${F(A.whole)}. ${ps[1] ? `${F(ps[0])} and ${F(ps[1])} go away.` : `${F(ps[0])} ${ps[0] === 1 ? 'goes' : 'go'} away.`} The part that is left is the ? box.`, pic: bar },
          { text: ps[1] ? `Take away ${F(ps[0])}, then take away ${F(ps[1])}: ${F(A.whole)} − ${F(ps[0])} − ${F(ps[1])}.` : `Take the part from the whole: ${F(A.whole)} − ${F(ps[0])}.` },
          { text: 'So write how many are left.' }];
      }
    } else if (kind === 'join-take' || kind === 'take-join') {
      const { a, b, c } = A, jt = kind === 'join-take', both = !!A.nouns;
      if (jt) { const M1 = a + b, w1 = bmW([a, b], M1), M2 = a + b, w2 = bmW([c, a + b - c], M2);
        make = [both ? { text: `${mk(a)}${bmFor(A.nouns[0])}. ${mk(b)}${bmFor(A.nouns[1])}.`.replace(/Count out (\d+) counters/g, 'Count out $1 counters') } : { text: `${mk(a)}${bmFor(nn)}.`, pic: a <= 20 ? () => bmCounters(a, col(0), F(a)) : null },
          { text: both ? `Put them together. Then take away ${F(c)}.` : `Put ${F(b)} more with them. Then take away ${F(c)}.` }, { text: 'Count what is left.' }];
        see = [{ text: `Step 1: draw a bar model. The parts are ${F(a)} and ${F(b)}. The whole is the ? box.`, pic: () => bmBars([{ segs: [{ w: w1[0], lab: F(a), col: col(0) }, { w: w1[1], lab: F(b), col: col(1) }] }], { top: '?' }) },
          { text: `Add: ${F(a)} + ${F(b)}.` },
          { text: `Step 2: draw a new bar. The whole is your answer to ${F(a)} + ${F(b)}. ${F(c)} ${c === 1 ? 'goes' : 'go'} away. The part that is left is the ? box.`, pic: () => bmBars([{ segs: [{ w: w2[0], lab: F(c), col: col(2) }, { w: w2[1], lab: '?', dash: true }] }], { top: `${F(a)} + ${F(b)}` }) },
          { text: `Take away ${F(c)} from your Step 1 answer.` }, { text: q === 'left' ? 'So write how many are left.' : 'So write how many there are now.' }];
      } else { const w1 = bmW([b, a - b], a), M2 = a - b + c, w2 = bmW([a - b, c], M2);
        make = [{ text: `${mk(a)}${bmFor(nn)}.`, pic: a <= 20 ? () => bmCounters(a, col(0), F(a)) : null }, { text: `Take away ${F(b)}. Then put ${F(c)} more with them.` }, { text: 'Count them all.' }];
        see = [{ text: `Step 1: draw a bar model. The whole is ${F(a)}. ${F(b)} ${b === 1 ? 'goes' : 'go'} away. The part that is left is the ? box.`, pic: () => bmBars([{ segs: [{ w: w1[0], lab: F(b), col: col(1) }, { w: w1[1], lab: '?', dash: true }] }], { top: F(a) }) },
          { text: `Take away: ${F(a)} − ${F(b)}.` },
          { text: `Step 2: draw a new bar. One part is your answer to ${F(a)} − ${F(b)}. The other part is ${F(c)}. The whole is the ? box.`, pic: () => bmBars([{ segs: [{ w: w2[0], lab: `${F(a)} − ${F(b)}`, col: INK }, { w: w2[1], lab: F(c), col: col(2) }] }], { top: '?' }) },
          { text: `Add ${F(c)} to your Step 1 answer.` }, { text: 'So write how many there are now.' }];
      }
      if (quick) see = [see[0]];
    } else if (kind === 'compare') {
      const { big, small } = A, gap = Math.max(big.n - small.n, big.n * .16), sw = Math.max(big.n - gap, big.n * .16), gw = big.n - sw;
      const cb = x => col(x === first ? 0 : 1), more = A.dir !== 'fewer';
      const rows = [{ name: big.who, segs: [{ w: big.n, lab: F(big.n), col: cb(big) }] }, { name: small.who, segs: [{ w: sw, lab: F(small.n), col: cb(small) }, { w: gw, lab: '?', dash: true }] }];
      make = small20([big.n, small.n]) ? [{ text: `Make a tower of ${big.n} cubes for ${big.who}. Make a tower of ${small.n} ${small.n === 1 ? 'cube' : 'cubes'} for ${small.who}.`, pic: () => bmTowers([first, E[1]].map(x => ({ n: x.n, col: cb(x), lab: `${x.who} ${x.n}` }))) },
        { text: 'Stand the towers side by side.' }, { text: 'Count the extra cubes on the taller tower.' }]
        : [{ text: `${mk(big.n)} for ${big.who}. ${mk(small.n)} for ${small.who}. Put them one under the other.` }, { text: `Start at ${F(small.n)}. Count up to ${F(big.n)}.` }, { text: 'Count how much you added on.' }];
      see = [{ text: `Draw 2 bars, one under the other. ${big.who}: ${F(big.n)}. ${small.who}: ${F(small.n)}. The extra bit of the long bar is the ? box.`, pic: () => bmBars(rows) },
        { text: `Find the difference: ${F(big.n)} − ${F(small.n)}.` }, { text: q === 'diff' ? 'So write the difference.' : more ? 'So write how many more.' : 'So write how many fewer.' }];
    } else if (kind === 'more-than' || kind === 'more-than-total') {
      const { x, c } = A, more = c.dir === 'more', tot = kind === 'more-than-total', y = c.who;
      const M = more ? x.n + c.n : x.n, wx = more ? bmW([x.n, c.n], M) : bmW([x.n - c.n, c.n], M);
      const rows = more ? [{ name: x.who, segs: [{ w: wx[0], lab: F(x.n), col: col(0) }] }, { name: y, segs: [{ w: wx[0], lab: F(x.n), col: col(0) }, { w: wx[1], lab: F(c.n), col: col(1) }] }]
        : [{ name: x.who, segs: [{ w: wx[0] + wx[1], lab: F(x.n), col: col(0) }] }, { name: y, segs: [{ w: wx[0], lab: '?', dash: true }] }];
      const pic = () => bmBars(rows, tot ? { right: '?' } : more ? { under: '?' } : {});
      const fw = more ? `${F(c.n)} more` : `${F(c.n)} fewer`;
      make = small20([x.n, more ? x.n + c.n : x.n]) ? [{ text: `Make a tower of ${x.n} ${x.n === 1 ? 'cube' : 'cubes'} for ${x.who}.`, pic: () => bmTowers([{ n: x.n, col: col(0), lab: x.who }]) },
        { text: `Make the same tower for ${y}. ${more ? `Put ${F(c.n)} more ${c.n === 1 ? 'cube' : 'cubes'} on it.` : `Take ${F(c.n)} ${c.n === 1 ? 'cube' : 'cubes'} off it.`}` }, { text: tot ? 'Put both towers together. Count all the cubes.' : `Count the cubes in ${y}’s tower.` }]
        : [{ text: `${mk(x.n)} for ${x.who}.` }, { text: `Make the same for ${y}. ${more ? `Put ${F(c.n)} more with it.` : `Take away ${F(c.n)}.`}` }, { text: tot ? 'Put them all together. Count them all.' : `Count ${y}’s blocks.` }];
      const s1 = { text: `Draw a bar for ${x.who}: ${F(x.n)}. Draw a bar for ${y}: ${more ? `the same and ${F(c.n)} more` : `${F(c.n)} shorter`}.${tot ? ' Both bars together are the ? box.' : more ? ` ${y}’s bar is the ? box.` : ` ${y}’s bar is the ? box.`}`, pic };
      if (!more) rows[1].segs.push({ w: wx[1], lab: F(c.n), col: col(1), ghost: true });
      see = tot ? [s1, { text: `Step 1: ${y} has ${fw} than ${x.who}: ${F(x.n)} ${more ? '+' : '−'} ${F(c.n)}.` }, { text: `Step 2: add ${x.who}’s ${F(x.n)} and your Step 1 answer.` }, { text: 'So write the total.' }]
        : [s1, { text: `${y} has ${fw}: ${F(x.n)} ${more ? '+' : '−'} ${F(c.n)}.` }, { text: `So write how many ${y} has.` }];
    }
    else if (kind === 'start-unknown' || kind === 'change-unknown') {
      const su = kind === 'start-unknown';
      if (A.join || !su) {   // the whole is known: whole, a known part and the ? part
        const known = A.known, whole = A.whole, ws = bmW([known, whole - known], whole);
        const segs = su ? [{ w: ws[1], lab: '?', dash: true }, { w: ws[0], lab: F(known), col: col(0) }] : A.join ? [{ w: ws[0], lab: F(known), col: col(0) }, { w: ws[1], lab: '?', dash: true }] : [{ w: ws[1], lab: '?', dash: true }, { w: ws[0], lab: F(known), col: col(1) }];
        const wc = su || A.join ? col(1) : col(0);
        const what = su ? 'the part at first' : A.join ? 'the part that came' : 'the part that went away';
        make = [{ text: `${mk(whole)}${bmFor(nn)}. That is how many ${su || A.join ? 'there are at the end' : 'there are at the start'}.`, pic: whole <= 20 ? () => bmCounters(whole, wc, F(whole)) : null },
          { text: su ? `Move ${F(known)} to one side. They came last.` : A.join ? `Move ${F(known)} to one side. They were there at the start.` : `Move ${F(known)} to one side. They are the ones left at the end.` },
          { text: 'Count the rest.' }];
        see = [{ text: `Draw a bar model. The whole is ${F(whole)}. One part is ${F(known)}. The ? box is ${what}.`, pic: () => bmBars([{ segs }], { top: F(whole) }) },
          { text: `Take the part from the whole: ${F(whole)} − ${F(known)}.` }, { text: su ? 'So write how many there were at first.' : A.join ? 'So write the missing part.' : 'So write how many went away.' }];
      } else {   // some went away, some are left: the whole is the ? box
        const [gone, left] = A.parts, ws = bmW([gone, left], gone + left);
        make = [{ text: `${mk(left)}${bmFor(nn)}. They are the ones left.`, pic: left <= 20 && gone <= 20 ? () => bmTowers([{ n: left, col: col(1), lab: F(left) }, { n: gone, col: col(0), lab: F(gone) }]) : null },
          { text: `Put back the ${F(gone)} that went away.` }, { text: 'Count them all.' }];
        see = [{ text: `Draw a bar model. One part is ${F(gone)}: they went away. One part is ${F(left)}: they are left. The whole at first is the ? box.`, pic: () => bmBars([{ segs: [{ w: ws[0], lab: F(gone), col: col(0) }, { w: ws[1], lab: F(left), col: col(1) }] }], { top: '?' }) },
          { text: `Add the parts: ${F(gone)} + ${F(left)}.` }, { text: 'So write how many there were at first.' }];
      }
    }
    if (!see.length) return null;
    if (quick) return { type: 'bar-model-word-problem', kind, make: [], see: [see[0]] };
    return { type: 'bar-model-word-problem', kind, make, see };
  } });

  /* ---------------------------------------------------------------- missing-angles: calculate a missing angle (G4-G5)
     From the card's own diagram: angles on a straight line (180°), around a point (360°), in a right angle (90°, a square
     mark or the corner of a rectangle), parts of a given whole angle ("The whole angle is 155°"), the whole from its parts
     ("Find the whole angle"), the angles of a triangle (180°), a quadrilateral (360°) or a polygon (its triangles × 180°),
     equal angles marked with the same letter ("The 3 angles are equal"), and an isosceles triangle with its equal sides
     marked. Also the words alone: "125° and a are on a straight line. Find a.", "A triangle: 70°, 50° and x. Find x.",
     "A quadrilateral has angles 85°, 95°, 120° and x. Find x." Every arc, mark and label of the card's diagram must be read
     (each label in one angle, each angle bounded by drawn lines) and the drawn size of the unknown must match the sum, or
     the problem is left out. Claims, choices, 2 unknowns ("Find b. Then find c."), "is 3 times", vertically opposite
     angles and angles with no label (but the second base angle of an isosceles triangle) are left out.
     Make it: paper angles cut out and put together on a line or around a point; a paper triangle's corners torn off.
     See it: the diagram again, the angles we know in blue, the unknown in red, the total in gold (the straight line,
     the circle, the right angle mark, the whole arc). Name the total, add the known angles, take them from the total.
     The missing angle is never written before the So line. */
  const maA = (dx, dy) => ((Math.atan2(-dy, dx) * 180 / Math.PI) % 360 + 360) % 360;   // the math angle of a screen vector
  const maM = a => ((a % 360) + 360) % 360;
  const maIn = (a, s, sp, tol) => maM(a - s + (tol || 0)) <= sp + 2 * (tol || 0);   // a inside the ccw sector from s of size sp
  const maNear = (a, b, tol) => { const d = maM(a - b); return Math.min(d, 360 - d) <= (tol || 1.6); };
  const maD = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]);
  const MA_POLY = { 3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon' };
  // the card's own angle diagram: {segs, polys, secs:[{V, s, sp, rs, right, lab}], texts, ticks} or null
  function maRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer, .cpa-chips')));
    const dg = svgs.filter(S => S.querySelector('line, polygon, path'));
    if (dg.length !== 1) return null;
    const S = dg[0];
    const off = e => { let dx = 0, dy = 0; for (let p = e.parentElement; p && p !== S; p = p.parentElement) { const tr = String(p.getAttribute('transform') || '');
      if (/scale|rotate|matrix|skew/.test(tr)) return null; const m = /translate\(\s*([-\d.]+)[\s,]*([-\d.]*)\s*\)/.exec(tr); if (m) { dx += +m[1]; dy += +(m[2] || 0); } } return [dx, dy]; };
    if (S.querySelector('[transform*="rotate"], [transform*="scale"], [transform*="matrix"], ellipse, image, foreignObject')) return null;
    const A = (e, k) => parseFloat(e.getAttribute(k)) || 0;
    const segs = [], ticks = [], polys = [], arcs = [], marks = [], texts = [];
    for (const e of S.querySelectorAll('line')) { const o = off(e); if (!o) return null;
      const g = { p: [A(e, 'x1') + o[0], A(e, 'y1') + o[1]], q: [A(e, 'x2') + o[0], A(e, 'y2') + o[1]], dash: e.hasAttribute('stroke-dasharray') };
      if (g.dash) return null;   // a dashed line: a split or a fold, not read
      (maD(g.p, g.q) < 34 ? ticks : segs).push(g); }
    for (const e of S.querySelectorAll('polygon, polyline')) { const o = off(e); if (!o) return null;
      const n = String(e.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number); if (n.length % 2 || n.some(isNaN)) return null;
      const v = []; for (let i = 0; i < n.length; i += 2) v.push([n[i] + o[0], n[i + 1] + o[1]]);
      if (e.tagName.toLowerCase() === 'polyline') { const xs = v.map(p => p[0]), ys = v.map(p => p[1]); if (Math.max(...xs) - Math.min(...xs) < 30 && Math.max(...ys) - Math.min(...ys) < 30) continue;   // a parallel mark
        return null; }
      if (v.length < 3) return null;
      polys.push(v); v.forEach((p, i) => segs.push({ p, q: v[(i + 1) % v.length], poly: true })); }
    for (const e of S.querySelectorAll('path')) { const o = off(e); if (!o) return null;
      const d = String(e.getAttribute('d') || '').trim();
      if (/[^MLAZmlaz\d\s.,-]/.test(d) || /[mla]/.test(d)) return null;
      const cmds = [...d.matchAll(/([MLAZ])([^MLAZ]*)/g)].map(m => [m[1], m[2].trim().split(/[\s,]+/).filter(Boolean).map(Number)]);
      let cur = null; const pts = []; let hasA = false, closed = false;
      for (const [c, a] of cmds) {
        if (c === 'Z') { closed = true; continue; }
        if (c === 'M' || c === 'L') { if (a.length !== 2) return null; cur = [a[0] + o[0], a[1] + o[1]]; pts.push(cur); continue; }
        if (a.length !== 7 || !cur) return null;
        const end = [a[5] + o[0], a[6] + o[1]]; arcs.push({ p0: cur, p1: end, r: a[0], large: a[3], sweep: a[4] }); hasA = true; cur = end; }
      if (hasA) continue;
      if (closed) { const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]); if (Math.max(...xs) - Math.min(...xs) < 30 && Math.max(...ys) - Math.min(...ys) < 30) continue;   // an arrow head
        return null; }
      if (pts.length === 3) { marks.push(pts); continue; }
      return null; }
    for (const e of S.querySelectorAll('text')) { const o = off(e); if (!o) return null; const s = e.textContent.trim(); if (s) texts.push({ s, x: A(e, 'x') + o[0], y: A(e, 'y') + o[1], fill: e.getAttribute('fill') }); }
    if (!segs.length) return null;
    // the vertices: line ends that meet, corners of shapes, and where 2 lines cross
    const cand = [], addC = p => { if (!cand.some(c => maD(c, p) < 2.5)) cand.push(p); };
    const ends = segs.flatMap(g => [g.p, g.q]);
    ends.forEach(p => { if (ends.filter(q => maD(p, q) < 2.5).length >= 2) addC(p); });
    for (let i = 0; i < segs.length; i++) for (let j = i + 1; j < segs.length; j++) {
      const a = segs[i], b = segs[j], r = [a.q[0] - a.p[0], a.q[1] - a.p[1]], s = [b.q[0] - b.p[0], b.q[1] - b.p[1]], den = r[0] * s[1] - r[1] * s[0];
      if (Math.abs(den) < 1e-6) continue;
      const t = ((b.p[0] - a.p[0]) * s[1] - (b.p[1] - a.p[1]) * s[0]) / den, u = ((b.p[0] - a.p[0]) * r[1] - (b.p[1] - a.p[1]) * r[0]) / den;
      if (t > -0.01 && t < 1.01 && u > -0.01 && u < 1.01) addC([a.p[0] + t * r[0], a.p[1] + t * r[1]]); }
    const secs = [];
    const addS = (V, s, sp, r, right) => { const k = secs.find(x => maD(x.V, V) < 2.5 && maNear(x.s, s) && Math.abs(x.sp - sp) < 2);
      if (k) { k.rs.push(r); k.right = k.right || right; } else secs.push({ V, s: maM(s), sp, rs: [r], right, labs: [] }); };
    for (const a of arcs) {
      const V = cand.find(c => Math.abs(maD(c, a.p0) - a.r) < 2.5 && Math.abs(maD(c, a.p1) - a.r) < 2.5); if (!V) return null;
      const a0 = maA(a.p0[0] - V[0], a.p0[1] - V[1]), a1 = maA(a.p1[0] - V[0], a.p1[1] - V[1]);
      const s = a.sweep ? a1 : a0, sp = maM(a.sweep ? a0 - a1 : a1 - a0);
      if (sp < 1 || (sp > 181 && !a.large) || (sp < 179 && a.large)) return null;
      addS(V, s, sp, a.r, false); }
    for (const [p, q, r] of marks) {
      const V = [p[0] + r[0] - q[0], p[1] + r[1] - q[1]], c = cand.find(x => maD(x, V) < 2.5); if (!c) return null;
      const d1 = maD(p, c), d2 = maD(r, c); if (Math.abs(d1 - d2) > 2 || d1 < 8 || d1 > 50) return null;
      const ap = maA(p[0] - c[0], p[1] - c[1]), ar = maA(r[0] - c[0], r[1] - c[1]);
      if (maNear(maM(ar - ap), 90, 3)) addS(c, ap, 90, d1, true); else if (maNear(maM(ap - ar), 90, 3)) addS(c, ar, 90, d1, true); else return null; }
    if (!secs.length) return null;
    // each label in one angle: the angle whose middle line is nearest the label
    secs.forEach(x => { x.outer = secs.some(y => y !== x && maD(y.V, x.V) < 2.5 && y.sp < x.sp - 1 && maIn(y.s, x.s, x.sp, .8) && maIn(y.s + y.sp, x.s, x.sp, .8) && maIn(y.s + y.sp / 2, x.s, x.sp)); });
    for (const t of texts) {
      const fit = secs.map(x => { const d = maD([t.x, t.y], x.V), a = maA(t.x - x.V[0], t.y - x.V[1]), R = Math.max(...x.rs), da = maM(a - x.s - x.sp / 2 + 180) - 180;
        if (x.outer && (R < 40 ? t.s !== '90°' : d < R - 10)) return null;   // a whole angle's label is outside its big arc
        return maIn(a, x.s, x.sp, 1) && d < R + 240 && d > 6 ? { x, sc: Math.abs(da) / (x.sp / 2) + d / 400 } : null; }).filter(Boolean);
      if (!fit.length) return null;
      fit.sort((a, b) => a.sc - b.sc); fit[0].x.labs.push(t.s); }
    if (secs.some(x => x.labs.length > 1)) return null;
    secs.forEach(x => { x.lab = x.labs[0] || null; });
    return { segs: segs.filter(g => maD(g.p, g.q) >= 34), polys, secs, texts, ticks, cand };
  }
  // a label: {v: number} known, {u: name} unknown, null for none; false for a label we do not read
  const maLab = (s, right) => { if (s == null) return right ? { v: 90, right: true } : null;
    let m = /^(\d{1,3})°$/.exec(s); if (m) { if (right && +m[1] !== 90) return false; return { v: +m[1], right }; }
    if (/^([a-z]|\?)$/.test(s) && !right) return { u: s }; return false; };
  // the drawing: segments, angles [{V, s, sp, r, col, lab, lx, ly, right, fill, dash}], gold total {line:[p,q]} | {circle:{V,r}} | {arc:{V,s,sp,r}} | {mark:{V,s,r}}
  function maDraw(D) {
    const pts = D.segs.flatMap(g => [g.p, g.q]).concat(D.secs.filter(a => a.lx != null).map(a => [a.lx, a.ly]));
    D.secs.forEach(a => { for (let k = 0; k <= 8; k++) { const t = (a.s + a.sp * k / 8) * Math.PI / 180; pts.push([a.V[0] + a.r * Math.cos(t), a.V[1] - a.r * Math.sin(t)]); } });
    if (D.gold && D.gold.circle) { const c = D.gold.circle; pts.push([c.V[0] - c.r, c.V[1] - c.r], [c.V[0] + c.r, c.V[1] + c.r]); }
    if (D.gold && D.gold.arc) { const c = D.gold.arc; for (let k = 0; k <= 12; k++) { const t = (c.s + c.sp * k / 12) * Math.PI / 180; pts.push([c.V[0] + c.r * Math.cos(t), c.V[1] - c.r * Math.sin(t)]); } }
    const x0 = Math.min(...pts.map(p => p[0])) - 34, x1 = Math.max(...pts.map(p => p[0])) + 34, y0 = Math.min(...pts.map(p => p[1])) - 30, y1 = Math.max(...pts.map(p => p[1])) + 30;
    const k = Math.min(520 / (x1 - x0), 340 / (y1 - y0), 1.6), X = x => (x - x0) * k, Y = y => (y - y0) * k, W = Math.round((x1 - x0) * k), H0 = Math.round((y1 - y0) * k);
    const P = (V, r, a) => [X(V[0]) + r * k * Math.cos(a * Math.PI / 180), Y(V[1]) - r * k * Math.sin(a * Math.PI / 180)];
    const arcD = (V, r, s, sp) => { const a = P(V, r, s), b = P(V, r, s + sp); return `M${a[0].toFixed(1)} ${a[1].toFixed(1)}A${(r * k).toFixed(1)} ${(r * k).toFixed(1)} 0 ${sp > 180 ? 1 : 0} 0 ${b[0].toFixed(1)} ${b[1].toFixed(1)}`; };
    let s = '';
    D.secs.forEach(a => { if (!a.fill) return; const c = [X(a.V[0]), Y(a.V[1])];
      s += a.sp >= 359 ? `<circle cx="${c[0]}" cy="${c[1]}" r="${a.r * k}" fill="${a.fill}"/>` : `<path d="M${c[0].toFixed(1)} ${c[1].toFixed(1)}L${arcD(a.V, a.r, a.s, a.sp).slice(1)}Z" fill="${a.fill}" stroke="${a.dash ? MUTE : 'none'}" stroke-width="2" ${a.dash ? 'stroke-dasharray="6 4"' : ''}/>`; });
    if (D.gold && D.gold.circle) { const c = D.gold.circle; s += `<circle cx="${X(c.V[0])}" cy="${Y(c.V[1])}" r="${c.r * k}" fill="none" stroke="${GOLD}" stroke-width="4" stroke-dasharray="9 6"/>`; }
    if (D.gold && D.gold.arc) { const c = D.gold.arc; s += `<path d="${arcD(c.V, c.r, c.s, c.sp)}" fill="none" stroke="${GOLD}" stroke-width="4" stroke-dasharray="9 6"/>`; }
    if (D.gold && D.gold.line) { const [p, q] = D.gold.line; s += `<line x1="${X(p[0])}" y1="${Y(p[1])}" x2="${X(q[0])}" y2="${Y(q[1])}" stroke="#FFE08A" stroke-width="14" stroke-linecap="round"/>`; }
    D.segs.forEach(g => { s += `<line x1="${X(g.p[0]).toFixed(1)}" y1="${Y(g.p[1]).toFixed(1)}" x2="${X(g.q[0]).toFixed(1)}" y2="${Y(g.q[1]).toFixed(1)}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`; });
    (D.ticks || []).forEach(g => { s += `<line x1="${X(g.p[0]).toFixed(1)}" y1="${Y(g.p[1]).toFixed(1)}" x2="${X(g.q[0]).toFixed(1)}" y2="${Y(g.q[1]).toFixed(1)}" stroke="${INK}" stroke-width="3"/>`; });
    D.secs.forEach(a => { const col = a.col || INK;
      if (a.right) { const r = Math.min(a.r, 26 / k), p = P(a.V, r, a.s), q = P(a.V, r, a.s + 90), c = P(a.V, r * Math.SQRT2, a.s + 45);
        s += `<path d="M${p[0].toFixed(1)} ${p[1].toFixed(1)}L${c[0].toFixed(1)} ${c[1].toFixed(1)}L${q[0].toFixed(1)} ${q[1].toFixed(1)}" fill="none" stroke="${col}" stroke-width="3.4"/>`; }
      else if (!a.fill || a.sp < 359) s += `<path d="${arcD(a.V, a.r, a.s, a.sp)}" fill="none" stroke="${col}" stroke-width="3.4"/>`;
      if (a.lab && a.lx != null) s += txt(X(a.lx), Y(a.ly), a.lab, { size: 30, w: 800, fill: col }); });
    if (D.gold && D.gold.mark) { const c = D.gold.mark, r = 30 / k, p = P(c.V, r, c.s), q = P(c.V, r, c.s + 90), m = P(c.V, r * Math.SQRT2, c.s + 45);
      s += `<path d="M${p[0].toFixed(1)} ${p[1].toFixed(1)}L${m[0].toFixed(1)} ${m[1].toFixed(1)}L${q[0].toFixed(1)} ${q[1].toFixed(1)}" fill="none" stroke="${GOLD}" stroke-width="5"/>`; }
    (D.dots || []).forEach(V => { s += `<circle cx="${X(V[0])}" cy="${Y(V[1])}" r="6" fill="${INK}"/>`; });
    const cw = D.cap ? D.cap.length * 14 + 44 : 0, FW = Math.max(W, cw + 8), dx = (FW - W) / 2;
    s = `<g transform="translate(${dx.toFixed(1)},0)">${s}</g>`;
    if (D.cap) s += `<rect x="${(FW - cw) / 2}" y="${H0 + 8}" width="${cw}" height="44" rx="10" fill="#FFF6DA" stroke="${GOLD}" stroke-width="2.6"/>` + txt(FW / 2, H0 + 31, D.cap, { size: 24, fill: '#6E4300' });
    return svg(FW, H0 + (D.cap ? 60 : 0), s);
  }
  // angles side by side from 0° around V (a straight line or a point made of paper angles): vals [{v, lab, unk}]
  function maFan(vals, kind) {
    const V = [0, 0], R = 120, segs = [], secs = []; let a = 0;
    if (kind === 'line') segs.push({ p: [-R * 1.35, 0], q: [R * 1.35, 0] });
    vals.forEach((x, i) => { const r = R * (x.v < 30 ? 1 : .8);
      if (kind !== 'line' || (i && a < 179.5)) segs.push({ p: V, q: [R * 1.2 * Math.cos(a * Math.PI / 180), -R * 1.2 * Math.sin(a * Math.PI / 180)] });
      const m = (a + x.v / 2) * Math.PI / 180, lr = x.v < 40 ? r + 30 : r * .62;
      secs.push({ V, s: a, sp: x.v, r, col: x.unk ? RED : BLUE, lab: x.lab, lx: lr * Math.cos(m), ly: -lr * Math.sin(m), fill: x.unk ? '#fff' : ['#E8F0FB', '#FCE9D2', '#E6F4EA', '#F3E8FB', '#FDECEC'][i % 5], dash: x.unk });
      a += x.v; });
    return maDraw({ segs, secs, dots: [V], gold: kind === 'line' ? { line: [[-R * 1.35, 0], [R * 1.35, 0]] } : { circle: { V, r: R * 1.05 } }, cap: kind === 'line' ? 'a straight line: 180°' : 'all the way around: 360°' });
  }
  T.push({ id: 'missing-angles', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^G[2-5]$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★?]*/, '').replace(/^(Angles in a triangle|Angles on a straight line|Angles)(?=[A-Z])/, '').replace(/^[★\s]+/, '').replace(/\s+/g, ' ').trim();
    if (/True|False|\bsays?\b|Explain|Circle|Which|choose|wrong|correct|times|Then find|\bthen\b|both|Estimate|Measure|Draw|Complete|table|vertically|opposite|cuts|half|diagonal|equilateral triangles make|made of|reason goes|Find [a-z],|Find [a-z] and [a-z]|Find (?:angles )?[a-z] and [a-z]|2 different/i.test(w.replace(/Find (?:angle )?[a-z]\. Write the reason\./, 'Find a.'))) return null;
    const LET = String.raw`([a-z]|\?)`;
    let kind = null, tot = 0, know = [], name = null, nU = 1, D = null, gold = null, iso = null, poly = 0, rect = false, fan = null, textOnly = false;
    // ---- the words alone
    let m;
    if ((m = /^(\d{1,3})° and ([a-z]) are on a straight line\. Find \2\.$/.exec(w)) || (m = /^Angles on a straight line: (\d{1,3})° and (\?)$/.exec(w))) { kind = 'line'; tot = 180; know = [+m[1]]; name = m[2]; textOnly = true; }
    else if ((m = /^(?:A )?[Tt]riangle(?: has|:) (\d{1,3})°(?:,| and) (\d{1,3})° and ([a-z?])\.?(?: Find \3\.)?$/.exec(w))) { kind = 'triangle'; tot = 180; know = [+m[1], +m[2]]; name = m[3]; textOnly = true; poly = 3; }
    else if ((m = /^A (quadrilateral|pentagon|hexagon) has angles ((?:\d{1,3}°, )+)(\d{1,3})° and ([a-z])\. Find \4\.(?: \4 = °)?$/.exec(w))) {
      poly = { quadrilateral: 4, pentagon: 5, hexagon: 6 }[m[1]]; know = m[2].split(', ').filter(Boolean).map(x => parseInt(x, 10)).concat(+m[3]);
      if (know.length !== poly - 1) return null; kind = poly === 4 ? 'quadrilateral' : 'polygon'; tot = (poly - 2) * 180; name = m[4]; textOnly = true; }
    // the words give the angles, and the card may draw them too: then the drawing must say the same
    const tx = kind ? { kind, know: know.slice().sort((a, b) => a - b).join(','), name } : null;
    if (tx && ctx.el && [...ctx.el.querySelectorAll('svg')].some(S => !(S.closest && S.closest('.answer')) && S.querySelector('line, polygon, path'))) { textOnly = false; kind = null; know = []; name = null; poly = 0; }
    if (!textOnly) {
      // ---- the words around the card's diagram
      const S1 = String.raw`(?:The whole angle is (\d{1,3})°\. |The (\d) angles are equal\. |The (\d) angles marked ([a-z]) are equal\. |The triangle is (isosceles|equilateral)(?: with a right angle)?\. |A triangle is (?:isosceles|equilateral)\. |This is a (?:parallelogram|kite|rhombus|trapezium|trapezoid|rectangle)\. |The triangle has a right angle\. The other 2 angles are equal\. |A square and \d equilateral triangles meet at a point\. |A pentagon has angles [\d°, ]+and [a-z]\. )?`;
      m = new RegExp(`^${S1}Find (?:angle |the size of angle )?${LET}\\.|^${S1}Find the (missing|whole) angle\\.`).exec(w);
      if (!m && !tx) return null;
      const g = m ? m.slice(1) : [], wholeGiven = g[0] || g[6], eqN = g[1] || g[7], mkN = g[2] || g[8], mkL = g[3] || g[9], isoW = g[4] || g[10];
      name = g[5] || null; const ask = g[11] || null;
      const tail = m ? w.slice(m[0].length).trim() : '';
      // the card's scaffold: blanks and the numbers we know, nothing more
      if (tail && !/^(?:Write the reason\. )?(?:[a-z?]+ = |The \d angles sum to °\. )?[\d\s°=+−÷×().,?a-z]*(?:because angles (?:in a triangle|on a straight(?: line)?|around a point|in a quadrilateral) add to (?:180|360)°\.)?$/.test(tail)) return null;
      if (/[a-z]{2,}/.test(tail.replace(/because angles .*$/, '').replace(/^Write the reason\. /, '').replace(/The \d angles sum to °\. /, ''))) return null;
      const R = maRead(ctx.el); if (!R) return null;
      // the angles we read: each with a label, a right angle mark, or nothing
      const L = R.secs.map(x => ({ x, l: maLab(x.lab, x.right) }));
      if (L.some(z => z.l === false)) return null;
      const unk = [...new Set(L.filter(z => z.l && z.l.u).map(z => z.l.u))]; if (unk.length !== 1) return null;
      const un = unk[0]; if (name && name !== un) return null;
      name = un;
      const lab = L.filter(z => z.x.lab != null), Vs = []; lab.forEach(z => { if (!Vs.some(v => maD(v, z.x.V) < 2.5)) Vs.push(z.x.V); });
      const unlab = L.filter(z => !z.l);
      // ---- a shape: one angle at each corner
      const shape = R.polys.length === 1 && R.segs.every(s => s.poly) ? R.polys[0] : (() => {   // or 3-4 lines that close up
        if (R.polys.length || R.segs.length < 3 || R.segs.length > 4) return null;
        const v = [R.segs[0].p, R.segs[0].q], used = new Set([0]);
        while (used.size < R.segs.length) { const last = v[v.length - 1], j = R.segs.findIndex((s, i) => !used.has(i) && (maD(s.p, last) < 2.5 || maD(s.q, last) < 2.5)); if (j < 0) return null;
          used.add(j); const s = R.segs[j]; v.push(maD(s.p, last) < 2.5 ? s.q : s.p); }
        return maD(v[0], v[v.length - 1]) < 2.5 ? v.slice(0, -1) : null; })();
      const corner = (v, i) => { const n = v.length, P = v[i], a = v[(i + n - 1) % n], b = v[(i + 1) % n], aa = maA(a[0] - P[0], a[1] - P[1]), ab = maA(b[0] - P[0], b[1] - P[1]);
        const cx = v.reduce((s, p) => s + p[0], 0) / n, cy = v.reduce((s, p) => s + p[1], 0) / n, ac = maA(cx - P[0], cy - P[1]);
        return maIn(ac, aa, maM(ab - aa)) ? { s: aa, sp: maM(ab - aa) } : { s: ab, sp: maM(aa - ab) }; };
      const Va = []; L.filter(z => z.l).forEach(z => { if (!Va.some(v => maD(v, z.x.V) < 2.5)) Va.push(z.x.V); });
      if (shape && Va.length >= 2) {
        const n = shape.length; if (!MA_POLY[n] || n > 6) return null;
        if (R.secs.length > n) return null;
        const at = shape.map((P, i) => { const c = corner(shape, i), z = L.find(q => maD(q.x.V, P) < 2.5); if (!z) return { c, l: null, none: true };
          const gb = maM(z.x.s - c.s + 1) - 1, gf = maM(c.s + c.sp - z.x.s - z.x.sp + 1) - 1;
          if (gb > 12 || gf > 12 || z.x.sp > c.sp + 2.5) return 'bad'; z.x.s = c.s; z.x.sp = c.sp; return { c, l: z.l, x: z.x }; });
        if (at.includes('bad') || L.some(z => !shape.some(P => maD(P, z.x.V) < 2.5))) return null;
        const missing = at.filter(c => !c.l);
        if (missing.length) {
          // an isosceles triangle: 2 sides marked equal, one base angle with no label
          if (isoW !== 'isosceles' || n !== 3 || missing.length !== 1 || R.ticks.length < 2) return null;
          const tk = [0, 1, 2].map(i => { const p = shape[i], q = shape[(i + 1) % 3], mid = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
            return R.ticks.filter(g => maD([(g.p[0] + g.q[0]) / 2, (g.p[1] + g.q[1]) / 2], mid) < 12).length; });
          if (tk.filter(x => x > 0).length !== 2 || R.ticks.length !== tk.reduce((a, b) => a + b, 0)) return null;
          const bs = tk.findIndex(x => !x), b1 = bs, b2 = (bs + 1) % 3, ap = (bs + 2) % 3;   // the base side, its 2 ends, the top
          if (Math.abs(shape[b1][1] - shape[b2][1]) > 1 || shape[ap][1] > shape[b1][1]) return null;   // the base at the bottom
          if (!at[ap].l || at[b1].l && at[b2].l) return null;
          const base = at[b1].l ? at[b1] : at[b2];
          if (at[ap].l.u && base.l.v != null) iso = { top: 'unknown', b: base.l.v };
          else if (at[ap].l.v != null && base.l.u) iso = { top: at[ap].l.v, right: at[ap].l.right };
          else return null;
          kind = 'isosceles'; tot = 180; poly = 3;
        } else {
          kind = n === 3 ? 'triangle' : n === 4 ? 'quadrilateral' : 'polygon'; tot = (n - 2) * 180; poly = n;
          know = at.filter(c => c.l.v != null).map(c => c.l.v); nU = at.filter(c => c.l.u).length;
          for (const c of at) if (c.l.v != null && !c.l.right && Math.abs(c.c.sp - c.l.v) > 4) return null;   // the drawing must agree
        }
        if (isoW && kind !== 'isosceles' && !(isoW === 'equilateral' && n === 3)) return null;
        D = { segs: R.segs, ticks: R.ticks, secs: at.map((c, i) => { const z = c.x; if (!z) return { V: shape[i], s: c.c.s, sp: c.c.sp, r: 40, col: MUTE };
          const t2 = z.lab && R.texts.find(q => q.s === z.lab && maIn(maA(q.x - z.V[0], q.y - z.V[1]), z.s, z.sp, 1));
          return { V: z.V, s: z.s, sp: z.sp, r: Math.max(...z.rs), right: z.right, col: !c.l ? MUTE : c.l.u ? RED : BLUE, lab: z.lab, lx: t2 ? t2.x : null, ly: t2 ? t2.y : null }; }) };
        D.cap = kind === 'isosceles' || kind === 'triangle' ? 'the 3 angles: 180°' : `the ${n} angles: ${fmt(tot)}°`;
        if (kind !== 'isosceles') {
          const drawnU = at.filter(c => c.l.u).map(c => c.c.sp), ans = (tot - know.reduce((a, b) => a + b, 0)) / nU;
          if (drawnU.some(sp => Math.abs(sp - ans) > 4)) return null; }
      } else {
        // ---- angles at one point
        if (Vs.length !== 1) return null;
        const V = Vs[0];
        if (L.some(z => maD(z.x.V, V) >= 2.5 && !(z.x.right && z.x.lab == null))) return null;   // only a shape's square corners elsewhere
        const here = L.filter(z => maD(z.x.V, V) < 2.5).map(z => z.x);
        const rays = []; const addR = a => { if (!rays.some(r => maNear(r, a, 1.2))) rays.push(a); };
        R.segs.forEach(sg => { const dp = maD(sg.p, V), dq = maD(sg.q, V), len = maD(sg.p, sg.q);
          if (dp < 2.5) addR(maA(sg.q[0] - V[0], sg.q[1] - V[1])); else if (dq < 2.5) addR(maA(sg.p[0] - V[0], sg.p[1] - V[1]));
          else if (Math.abs(dp + dq - len) < 1.5) { addR(maA(sg.q[0] - V[0], sg.q[1] - V[1])); addR(maA(sg.p[0] - V[0], sg.p[1] - V[1])); } });
        for (const x of here) {   // an arc drawn a little in from its lines: the angle runs from line to line
          const b = rays.map(r => maM(x.s - r)).filter(g => g < 12 || g > 358), f = rays.map(r => maM(r - x.s - x.sp)).filter(g => g < 12 || g > 358);
          if (!b.length || !f.length) return null;
          const gb = Math.min(...b.map(g => g > 358 ? g - 360 : g)), gf = Math.min(...f.map(g => g > 358 ? g - 360 : g));
          x.s = maM(x.s - gb); x.sp = Math.min(360, x.sp + gb + gf); }
        const leaves = here.filter(x => !here.some(y => y !== x && maIn(y.s, x.s, x.sp, .8) && maIn(y.s + y.sp, x.s, x.sp, .8) && maIn(y.s + y.sp / 2, x.s, x.sp) && y.sp < x.sp - 1));
        const wholes = here.filter(x => !leaves.includes(x));
        // the leaves side by side, each bounded by rays with no ray inside
        if (leaves.some(x => rays.some(r => maIn(r, x.s + 1.5, x.sp - 3)))) return null;
        const chain = [leaves.slice().sort((a, b) => a.s - b.s)[0]]; let around = false;
        while (chain.length < leaves.length) { const last = chain[chain.length - 1], nx = leaves.find(x => !chain.includes(x) && maNear(x.s, last.s + last.sp, 2)); if (!nx) break; chain.push(nx); }
        if (chain.length < leaves.length) {   // start the chain elsewhere
          const st = leaves.find(x => !leaves.some(y => y !== x && maNear(y.s + y.sp, x.s, 2))); if (!st) return null;
          chain.length = 0; chain.push(st);
          while (chain.length < leaves.length) { const last = chain[chain.length - 1], nx = leaves.find(x => !chain.includes(x) && maNear(x.s, last.s + last.sp, 2)); if (!nx) return null; chain.push(nx); } }
        const span = chain.reduce((a, x) => a + x.sp, 0);
        if (Math.abs(span - 360) < 2.5 && maNear(chain[0].s, chain[chain.length - 1].s + chain[chain.length - 1].sp, 2)) around = true;
        else if (span > 358) return null;
        const lv = chain.map(x => ({ x, l: maLab(x.lab, x.right) }));
        if (lv.some(z => !z.l)) return null;
        const s0 = chain[0].s;
        if (wholes.length) {
          if (around || wholes.length !== 1) return null;
          const wh = wholes[0]; if (!maNear(wh.s, s0, 2) || Math.abs(wh.sp - span) > 2.5) return null;
          const wl = maLab(wh.lab, wh.right); if (!wl) return null;
          if (wl.u) { if (lv.some(z => z.l.u) || ask === 'missing') return null; kind = 'sum'; know = lv.map(z => z.l.v); nU = 1; gold = { arc: { V, s: wh.s, sp: wh.sp, r: Math.max(...wh.rs) } }; }
          else { if (ask === 'whole') return null; tot = wl.v; kind = tot === 90 ? 'right' : 'whole';
            if (wholeGiven && +wholeGiven !== tot) return null;
            gold = kind === 'right' && wh.right ? { mark: { V, s: wh.s } } : { arc: { V, s: wh.s, sp: wh.sp, r: Math.max(...wh.rs) } }; }
        } else if (around) { kind = 'point'; tot = 360; gold = { circle: { V, r: Math.max(...chain.map(x => Math.max(...x.rs))) + 16 } }; }
        else if (Math.abs(span - 180) < 1.6) {
          const a = s0, b = s0 + 180, ln = R.segs.find(sg => { const dp = maD(sg.p, V), dq = maD(sg.q, V); return dp > 2.5 && dq > 2.5 && Math.abs(dp + dq - maD(sg.p, sg.q)) < 1.5 && [maA(sg.p[0] - V[0], sg.p[1] - V[1]), maA(sg.q[0] - V[0], sg.q[1] - V[1])].some(r => maNear(r, a, 2)); });
          if (!ln) return null; kind = 'line'; tot = 180; gold = { line: [ln.p, ln.q] }; }
        else if (Math.abs(span - 90) < 1.6) {   // the corner of a rectangle or a square
          const P = R.polys.find(v => v.length === 4 && v.some(p => maD(p, V) < 2.5)); if (!P) return null;
          for (let i = 0; i < 4; i++) if (Math.abs(corner(P, i).sp - 90) > 1) return null;
          kind = 'right'; rect = /square/.test(w) ? 'square' : 'rectangle'; tot = 90; gold = { mark: { V, s: s0 } }; }
        else return null;
        if (wholeGiven && kind !== 'whole') return null;
        const scaled = !rect;   // a rectangle's corner is often not drawn to size
        if (kind !== 'sum') { know = lv.filter(z => z.l.v != null).map(z => z.l.v); nU = lv.filter(z => z.l.u).length; if (!nU) return null; }
        if (ask === 'whole' && kind !== 'sum') return null;
        // the drawing must agree with the sum
        const ans = kind === 'sum' ? know.reduce((a, b) => a + b, 0) : (tot - know.reduce((a, b) => a + b, 0)) / nU;
        const drawn = kind === 'sum' ? [wholes[0].sp] : lv.filter(z => z.l.u).map(z => z.x.sp);
        if (scaled && drawn.some(sp => Math.abs(sp - ans) > 4)) return null;
        for (const z of lv) if (scaled && z.l.v != null && !z.l.right && Math.abs(z.x.sp - z.l.v) > 4) return null;
        D = { segs: R.segs, dots: [V], secs: here.filter(x => kind === 'sum' || leaves.includes(x)).map(x => { const l = maLab(x.lab, x.right), t2 = x.lab && R.texts.find(q => q.s === x.lab && maIn(maA(q.x - V[0], q.y - V[1]), x.s, x.sp, 1)), wh = wholes.includes(x);
          return { V, s: x.s, sp: x.sp, r: wh ? Math.max(...x.rs) : x.right ? Math.max(...x.rs) : Math.min(...x.rs), right: x.right, col: l.u ? RED : BLUE, lab: x.lab, lx: t2 ? t2.x : null, ly: t2 ? t2.y : null }; }) };
        D.cap = { line: 'a straight line: 180°', point: 'all the way around: 360°', right: 'a right angle: 90°', whole: `the whole angle: ${tot}°` }[kind] || null;
      }
      if (eqN && +eqN !== nU || mkN && (+mkN !== nU || mkL !== name)) return null;
      if (nU > 1 && !eqN && !mkN && !/equal|equilateral/.test(w)) return null;
      if (!eqN && !mkN && nU > 1 && !/(isosceles|equilateral)/.test(w) && !/other 2 angles are equal/.test(w)) return null;
      D.gold = gold;
      if (tx && (tx.kind !== kind || tx.name !== name || tx.know !== know.slice().sort((a, b) => a - b).join(','))) return null;
    }
    if (!kind) return null;
    if (know.some(v => !(v > 0 && v < 360)) || !tot && kind !== 'sum') return null;
    // ---- the steps
    const deg = v => `${v}°`, kn = know.map(deg), un = name === '?' ? 'the missing angle' : name, unC = name === '?' ? 'The missing angle' : name;
    const sumK = know.reduce((a, b) => a + b, 0);
    if (kind !== 'sum' && kind !== 'isosceles' && (sumK >= tot || (tot - sumK) % nU)) return null;
    const allParts = (() => { const a = kn.slice(); for (let i = 0; i < nU; i++) a.push(un); return cmdList(a); })();
    const pic = D ? () => maDraw(D) : null;
    let make = [], see = [];
    const TOT = deg(fmt(tot));
    const take = () => know.length === 0 ? null : know.length === 1 ? { text: `Take ${kn[0]} from ${TOT}.` } : null;
    const steps = (named) => {   // name the total, add the known angles, take them away, share
      const out = [named];
      if (know.length >= 2) out.push({ text: `Add the angles you know: ${kn.join(' + ')}.` }, { text: `Take that from ${TOT}.` });
      else if (know.length === 1) out.push(take());
      if (nU > 1) out.push({ text: know.length ? `${nU} equal angles ${name} share what is left. Divide it by ${nU}.` : `${nU} equal angles ${name} share ${TOT}. Divide ${TOT} by ${nU}.` });
      out.push({ text: `So write ${un}.` });
      return out; };
    const papers = know.length ? `Cut out paper angles of ${cmdList(kn)}.` : `Cut out ${nU} paper angles, all the same size.`;
    if (kind === 'line' || kind === 'point') {
      const ln = kind === 'line';
      const vals = know.map(v => ({ v, lab: deg(v) })), rest = (tot - sumK) / nU; for (let i = 0; i < nU; i++) vals.push({ v: rest, lab: name, unk: true });
      make = [{ text: ln ? 'Draw a straight line on paper. Mark a point on it.' : 'Mark a point on paper.' },
        { text: `${papers} Put their corners on the point, side by side${ln ? ', along the line' : ''}.`, pic: () => maFan(vals, kind) },
        { text: nU > 1 ? (know.length ? `${nU} equal angles fill the gap that is left. Each one is ${name}.` : `The ${nU} equal angles fill ${ln ? 'the line' : 'the space around the point'}. Each one is ${name}.`) : `The gap that is left${ln ? '' : ', all the way around,'} is ${un}.` }];
      see = steps({ text: ln ? `${allParts} are on a straight line. A straight line is 180°.` : `${allParts} go all the way around a point. A full turn is 360°.`, pic });
      if (textOnly) see[0] = { text: see[0].text, pic: () => maFan(vals, kind) };
      if (quick) see = [{ text: `${ln ? 'A straight line is 180°' : 'A full turn is 360°'}. ${know.length ? `Take ${cmdList(kn)} from ${TOT}.` : `Divide ${TOT} by ${nU}.`}${know.length && nU > 1 ? ` Divide what is left by ${nU}.` : ''}`, pic: see[0].pic }];
    } else if (kind === 'right') {
      const where = rect ? `fill the corner of the ${rect}. The corner is a right angle: 90°.` : 'make a right angle. A right angle is 90°.';
      make = [{ text: rect ? `Cut out a paper ${rect}. Its corner is a right angle.` : 'Fold a sheet of paper twice to make a square corner: a right angle.' },
        { text: know.length === 1 ? `Cut out a paper angle of ${kn[0]}. Put it in the corner, on one side.` : know.length ? `${papers} Put them in the corner, side by side.` : `${papers} Fit them into the corner.` },
        { text: nU > 1 ? `Each of the ${nU} equal angles is ${name}.` : `The part of the corner that is left is ${un}.` }];
      see = steps({ text: `${allParts} ${where}`, pic });
      if (quick) see = [{ text: `A right angle is 90°. ${know.length ? `Take ${cmdList(kn)} from 90°.` : `Divide 90° by ${nU}.`}`, pic }];
    } else if (kind === 'whole') {
      make = [{ text: `Cut out a paper angle of ${TOT}: the whole angle.` }, { text: know.length === 1 ? `Cut out a paper angle of ${kn[0]}. Put it on the whole angle, on one side.` : `${papers} Put them on the whole angle, side by side.` }, { text: `The part that is not covered is ${un}.` }];
      see = steps({ text: `${allParts} make the whole angle. The whole angle is ${TOT}.`, pic });
      if (quick) see = [{ text: `The whole angle is ${TOT}. Take ${cmdList(kn)} from ${TOT}.`, pic }];
    } else if (kind === 'sum') {
      make = [{ text: papers }, { text: 'Put them side by side, corners together, with no gap.' }, { text: 'Together they make the whole angle.' }];
      see = [{ text: `${cmdList(kn)} make the whole angle.`, pic }, { text: `Add them: ${kn.join(' + ')}.` }, { text: 'So write the whole angle.' }];
      if (quick) see = [{ text: `The parts make the whole angle. Add ${kn.join(' + ')}.`, pic }];
    } else if (kind === 'triangle' || kind === 'quadrilateral') {
      const tri = kind === 'triangle', n = tri ? 3 : 4, vals = know.map(v => ({ v, lab: deg(v) })), rest = (tot - sumK) / nU; for (let i = 0; i < nU; i++) vals.push({ v: rest, lab: name, unk: true });
      make = [{ text: `Cut out a paper ${kind} like this one. Write ${allParts} in its corners.` },
        { text: `Tear off the ${n} corners. Put them side by side, with their points together.`, pic: () => maFan(vals, tri ? 'line' : 'point') },
        { text: tri ? 'They make a straight line: 180°.' : 'They go all the way around: 360°.' }];
      see = steps({ text: tri ? `${allParts} are the 3 angles of a triangle. The angles in a triangle add to 180°.` : `${allParts} are the 4 angles of a quadrilateral. They add to 360°.`, pic });
      if (textOnly) see[0] = { text: see[0].text, pic: tri ? () => maTri(know, name) : null };
      if (quick) see = [{ text: `${tri ? 'The angles in a triangle add to 180°' : 'The angles in a quadrilateral add to 360°'}. ${know.length ? `Take ${cmdList(kn)} from ${TOT}.` : `Divide ${TOT} by ${nU}.`}${know.length && nU > 1 ? ` Divide what is left by ${nU}.` : ''}`, pic: see[0].pic }];
    } else if (kind === 'polygon') {
      const nm = MA_POLY[poly];
      make = [{ text: `Draw the ${nm} on paper. From one corner, draw lines to the other corners.` }, { text: `Count the triangles: ${poly - 2}. Each triangle has 180°.` }];
      see = steps({ text: `A ${nm} has ${poly} angles. It splits into ${poly - 2} triangles, so its angles add to ${poly - 2} × 180° = ${TOT}.`.replace(', so its', '. Its'), pic });
      if (quick) see = [{ text: `The angles in a ${nm} add to ${poly - 2} × 180° = ${TOT}. Take ${cmdList(kn)} from ${TOT}.`, pic }];
    } else if (kind === 'isosceles') {
      make = [{ text: 'Cut out a paper triangle like this one. Fold it in half: the 2 bottom angles fit on top of each other.' },
        { text: 'Tear off the 3 corners. Put them side by side on a straight line: 180°.' }];
      const first = { text: 'The triangle is isosceles: the marks show 2 equal sides. The 2 angles at the bottom are equal. The angles in a triangle add to 180°.', pic };
      if (iso.top === 'unknown') see = [first, { text: `The other bottom angle is ${iso.b}° too.` }, { text: `Take ${iso.b}° and ${iso.b}° from 180°.` }, { text: `So write ${un}.` }];
      else see = [first, { text: `Take ${iso.top}°${iso.right ? ' (the right angle)' : ''} from 180°.` }, { text: `The 2 bottom angles share what is left. Divide it by 2.` }, { text: `So write ${un}.` }];
      if (quick) see = [{ text: first.text, pic }];
    }
    if (!see.length || see.some(x => !x || /undefined|NaN/.test(x.text))) return null;
    if (/Write the reason/.test(w)) see[see.length - 1] = { text: `So write ${un} and the reason.` };
    if (quick) return { type: 'missing-angles', kind, make: [], see: [see[0]] };
    return { type: 'missing-angles', kind, make, see };
  } });
  // a triangle drawn from its angles (the words alone): 2 known angles at the bottom, the unknown at the top
  function maTri(know, name) {
    const [a, b] = know, B = 300, ta = Math.tan(a * Math.PI / 180), tb = Math.tan(b * Math.PI / 180), x = B * tb / (ta + tb), h = x * ta;
    if (!(h > 0) || h > 900) return null;
    const P = [[0, 0], [B, 0], [x, -h]], segs = [0, 1, 2].map(i => ({ p: P[i], q: P[(i + 1) % 3] }));
    const at = (V, s, sp, lab, col) => { const m = (s + sp / 2) * Math.PI / 180; return { V, s, sp, r: 34, col, lab, lx: V[0] + 62 * Math.cos(m), ly: V[1] - 62 * Math.sin(m) }; };
    const c = 180 - a - b;
    return maDraw({ segs, secs: [at(P[0], 0, a, `${a}°`, BLUE), at(P[1], 180 - b, b, `${b}°`, BLUE), at(P[2], 180 + a, c, name, RED)], cap: 'the 3 angles: 180°' });
  }

  /* ---------------------------------------------------------------- measure-length: measure an object with a ruler or with cubes or paper clips (K-G3)
     The card's own picture is read from its SVG: a straight ruler (a row of evenly spaced number labels, the marks under them,
     maybe small marks between) with 2 red guide lines at the ends of the object; or a row of cubes or paper clips under an
     object. Kinds: zero (the object starts at 0, count the jumps of 1 unit), not-zero (it starts at another number: count
     the jumps from there), nearest (the end is between 2 whole marks: look at the halfway point), mm (a cm ruler, the length
     in mm), cm-mm (the length in cm and mm), mm-labels (a mm ruler labeled in 10s), inch-fraction (half and quarter inches),
     units (count the cubes or paper clips under the object). The length is never given before the So line.
     Make it: the object on a real ruler (one end at 0, or at the number on the card), or cubes or paper clips laid end to end.
     See it: the ruler drawn again with the object, its start ringed, gold jumps from the start to the end.
     Left out: claims (says, Is it right, True or False), circle, draw, more than one object, arrows, towers and heights,
     meter sticks, estimates, compare, and anything not read for sure. */
  const ML_RED = new Set(['#d12f2f', '#d62828', '#c0392b']);
  const mlNear = (a, b, t) => Math.abs(a - b) <= t;
  // the card's one picture: {kind: 'ruler', labs, dv, per, unit, s, e} or {kind: 'units', unit, row, a, b, first, n}; null when unsure
  function mlRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const tops = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')));
    if (tops.length !== 1 || tops[0].querySelector('svg, [transform]')) return null;
    const S = tops[0], A = (e, k) => +e.getAttribute(k), col = e => String(e.getAttribute('stroke') || '').toLowerCase();
    const own = sel => [...S.querySelectorAll(sel)].filter(e => !e.closest('defs'));
    const lines = own('line').map(e => ({ x1: A(e, 'x1'), y1: A(e, 'y1'), x2: A(e, 'x2'), y2: A(e, 'y2'), c: col(e) }));
    const texts = own('text').map(e => ({ s: e.textContent.trim(), x: A(e, 'x'), y: A(e, 'y') })).filter(t => t.s);
    const reds = lines.filter(l => ML_RED.has(l.c) && mlNear(l.x1, l.x2, .3) && Math.abs(l.y2 - l.y1) > 8).map(l => ({ x: l.x1, lo: Math.max(l.y1, l.y2) })).sort((a, b) => a.x - b.x);
    if (lines.some(l => isNaN(l.x1 + l.x2 + l.y1 + l.y2)) || texts.some(t => isNaN(t.x + t.y))) return null;
    // a ruler: one row of number labels, evenly spaced, going up in equal steps
    const labs = texts.map(t => { const m = /^(\d+)(?:\s*(cm|mm|m|in))?$/.exec(t.s); return m ? Object.assign({}, t, { v: +m[1], u: m[2] || '' }) : null; }).filter(Boolean);
    const rows = []; labs.forEach(l => { const r = rows.find(r => mlNear(r[0].y, l.y, 1)); if (r) r.push(l); else rows.push([l]); });
    const big = rows.filter(r => r.length >= 3);
    if (big.length > 1) return null;
    if (big.length === 1) {
      const row = big[0].sort((a, b) => a.x - b.x), dx = row[1].x - row[0].x, dv = row[1].v - row[0].v;
      if (!(dx > 5) || !(dv > 0) || row.some((l, i) => i && (!mlNear(l.x - row[i - 1].x, dx, .6) || l.v - row[i - 1].v !== dv))) return null;
      const us = new Set(row.map(l => l.u)); if (us.size > 1) return null;
      const unitT = texts.filter(t => /^(cm|mm|m|in|inch|inches)$/.test(t.s)).map(t => t.s === 'inch' || t.s === 'inches' ? 'in' : t.s);
      if (texts.some(t => !row.some(l => l.s === t.s && l.x === t.x && l.y === t.y) && !/^(cm|mm|m|in|inch|inches)$/.test(t.s))) return null;   // other words or numbers: letters for 2 objects, a write box
      let unit = [...us][0]; if (new Set(unitT).size > 1 || unit && unitT.length && unitT[0] !== unit) return null; unit = unit || unitT[0] || '';
      const dark = lines.filter(l => (l.c === '#222' || l.c === '#000' || l.c === 'black') && mlNear(l.x1, l.x2, .3));
      if (!dark.length) return null;
      const top = Math.min(...dark.map(l => Math.min(l.y1, l.y2))), ticks = dark.filter(l => mlNear(Math.min(l.y1, l.y2), top, 1)).map(l => l.x1);
      const X0 = row[0].x, XN = row[row.length - 1].x, P = [...new Set(ticks.map(x => Math.round(x * 10) / 10))].sort((a, b) => a - b);
      if (row.some(l => !P.some(x => mlNear(x, l.x, .8)))) return null;   // a mark under every label
      const dmin = Math.min(...P.slice(1).map((x, i) => x - P[i])), per = Math.round(dx / dmin);
      if (![1, 2, 4, 10].includes(per) || !mlNear(dx / dmin, per, .05) || P.some(x => { const k = (x - X0) / dmin; return Math.abs(k - Math.round(k)) > .08; })) return null;
      if (P[0] < X0 - 1 || P[P.length - 1] > XN + 1 || P.length !== Math.round((XN - X0) / dmin) + 1) return null;   // every small mark there, none past the ends
      if (reds.length !== 2 || reds.some(r => r.x < X0 - 1 || r.x > XN + 1 || r.lo < top - 4) || reds[1].x - reds[0].x < dmin) return null;
      const val = x => row[0].v + (x - X0) / dx * dv;
      return { kind: 'ruler', labs: row.map(l => l.v), dv, per, unit, s: val(reds[0].x), e: val(reds[1].x) };
    }
    // cubes or paper clips: one row of equal pieces, end to end, under the object
    if (labs.length) return null;
    if (texts.some(t => !/^(It is|cubes?|cubes long\.?|paper clips long\.?)$/.test(t.s))) return null;
    const rects = own('rect').map(e => ({ x: A(e, 'x'), y: A(e, 'y'), w: A(e, 'width'), h: A(e, 'height'), rx: A(e, 'rx') || 0, f: String(e.getAttribute('fill') || '').toLowerCase() }));
    const groups = []; rects.forEach(r => { if (!(r.w > 8 && r.h > 8)) return; const g = groups.find(g => mlNear(g[0].y, r.y, .5) && mlNear(g[0].w, r.w, .5) && mlNear(g[0].h, r.h, .5)); if (g) g.push(r); else groups.push([r]); });
    const cube = g => mlNear(g[0].w, g[0].h, 1) && g[0].rx < 2 && g[0].f !== 'white', clip = g => g[0].w > 2.5 * g[0].h && mlNear(g[0].rx, g[0].h / 2, .6) && g[0].f === 'none';
    let cand = groups.filter(g => g.length >= 2 && (cube(g) || clip(g))).map(g => g.sort((a, b) => a.x - b.x)).filter(g => {
      const p = g[1].x - g[0].x; return g.every((r, i) => !i || mlNear(r.x - g[i - 1].x, p, .6)) && p - g[0].w > -.6 && p - g[0].w < 8; });
    cand = cand.filter(g => !cand.some(o => o !== g && o.length === g.length && o[0].w > g[0].w && g.every((r, i) => r.x > o[i].x && r.x + r.w < o[i].x + o[i].w)));   // the inner loop of a paper clip
    if (cand.length !== 1) return null;
    const row = cand[0], ry = row[0].y, isClip = clip(row);
    let a, b, noObj = false;
    if (reds.length === 2) { a = reds[0].x; b = reds[1].x; }
    else if (reds.length) return null;
    else {
      const ex = []; rects.filter(r => !row.includes(r) && r.y + r.h <= ry + .5 && r.f !== 'white').forEach(r => ex.push(r.x, r.x + r.w));
      own('polygon').forEach(p => { const v = String(p.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number); for (let i = 0; i + 1 < v.length; i += 2) if (v[i + 1] <= ry + .5) ex.push(v[i]); else return; });
      if (own('path, circle, ellipse').some(e => e.tagName.toLowerCase() !== 'circle' || +e.getAttribute('cy') < ry)) return null;
      if (!ex.length) { a = row[0].x; b = row[row.length - 1].x + row[0].w; noObj = true; }   // a cube train alone
      else { a = Math.min(...ex); b = Math.max(...ex); }
    }
    if (isNaN(a + b) || !(b > a)) return null;
    const ins = row.filter(r => r.x >= a - 3 && r.x + r.w <= b + 4);
    if (!ins.length || !mlNear(ins[0].x, a, 3) || !mlNear(ins[ins.length - 1].x + ins[ins.length - 1].w, b, 4)) return null;   // the ends line up with the pieces
    return { kind: 'units', unit: isClip ? 'paper clip' : 'cube', row, a, b, first: row.indexOf(ins[0]), n: ins.length, noObj };
  }
  // a fraction of an inch: 2.25 -> '2 1/4'
  const mlF = v => { const w = Math.floor(v + 1e-9), q = Math.round((v - w) * 4); return q === 0 ? String(w) : `${w ? w + ' ' : ''}${q === 2 ? '1/2' : q + '/4'}`; };
  // the ruler drawn again: labels, marks, the object (o.obj false: none), o.ring: values to circle, o.jumps [a, b, step] (gold jumps), o.half: a dashed mark
  function mlPic(R, o) {
    o = o || {}; const zm = o.zoom, lo = zm ? Math.max(R.labs[0], zm[0]) : R.labs[0], hi = zm ? Math.min(R.labs[R.labs.length - 1], zm[1]) : R.labs[R.labs.length - 1];
    const k = Math.min(zm ? 160 : 110, 600 / (hi - lo)), X = v => 30 + (v - lo) * k, W = X(hi) + 74, fine = R.dv / R.per, labs = R.labs.filter(v => v >= lo - 1e-9 && v <= hi + 1e-9);
    const yr = 112, ring = o.ring || [];
    let s = defs + `<rect x="${X(lo) - 14}" y="${yr}" width="${X(hi) - X(lo) + 40}" height="62" rx="4" fill="#fdf3c4" stroke="${INK}" stroke-width="2"/>`;
    const n = Math.round((hi - lo) / fine), i0 = Math.round((lo - R.labs[0]) / fine);
    for (let i = 0; i <= n; i++) { const v = lo + i * fine, lab = (i + i0) % R.per === 0, mid = !lab && R.per % 2 === 0 && (i + i0) % (R.per / 2) === 0;
      s += `<line x1="${X(v).toFixed(1)}" x2="${X(v).toFixed(1)}" y1="${yr}" y2="${yr + (lab ? 24 : mid ? 17 : 11)}" stroke="${INK}" stroke-width="${lab ? 2.4 : 1.4}"/>`; }
    labs.forEach(v => { const t = String(v), x = X(v);
      if (ring.some(r => mlNear(r, v, 1e-6))) s += `<circle cx="${x}" cy="${yr + 42}" r="${t.length > 2 ? 22 : 17}" fill="#FFE08A" stroke="${GOLD}" stroke-width="3"/>`;
      s += txt(x, yr + 43, t, { size: t.length > 2 || k < 30 ? 17 : 21 }); });
    ring.filter(r => !labs.some(v => mlNear(r, v, 1e-6))).forEach(r => { s += `<circle cx="${X(r)}" cy="${yr + 6}" r="7" fill="#FFE08A" stroke="${GOLD}" stroke-width="3"/>`; });
    if (R.unit) s += txt(X(hi) + 48, yr + 43, R.unit, { size: 18, fill: '#555' });
    const xs = R.s < lo ? X(lo) - 14 : X(R.s), xe = R.e > hi ? X(hi) + 26 : X(R.e);
    if (o.obj !== false) s += `<rect x="${xs}" y="26" width="${xe - xs}" height="26" rx="6" fill="#F6C945" stroke="${INK}" stroke-width="2"/>`
      + [R.s, R.e].filter(v => v >= lo - 1e-9 && v <= hi + 1e-9).map(v => `<line x1="${X(v)}" x2="${X(v)}" y1="39" y2="${yr}" stroke="${RED}" stroke-width="2" stroke-dasharray="5 4"/>`).join('');
    if (o.half != null) s += `<line x1="${X(o.half)}" x2="${X(o.half)}" y1="${yr - 40}" y2="${yr + 26}" stroke="${GOLD}" stroke-width="3.5" stroke-dasharray="6 4"/>` + txt(X(o.half), yr - 50, 'halfway', { size: 15, fill: GOLD });
    if (o.jumps) { const [a, b, st] = o.jumps; for (let v = a; v < b - 1e-9; v += st) { const e = Math.min(b, v + st), xa = X(v), xb = X(e), hgt = Math.min(30, (xb - xa) * .8 + 4);
      s += `<path d="M${(xa + 1.5).toFixed(1)} ${yr - 2}Q${((xa + xb) / 2).toFixed(1)} ${(yr - 2 - hgt).toFixed(1)} ${(xb - 1.5).toFixed(1)} ${yr - 2}" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>`; } }
    return svg(Math.round(W), yr + 74, s);
  }
  // cubes or paper clips drawn again under the object: o.ring: the first piece under the object in gold; o.jumps: a gold jump over each piece under it
  function mlUnits(U, o) {
    o = o || {}; const N = U.row.length, g = Math.min(56, 560 / N), x0 = 24, X = i => x0 + i * g, a = X(U.first), b = X(U.first + U.n);
    let s = defs + `<rect x="${a}" y="16" width="${b - a}" height="30" rx="6" fill="#F6C945" stroke="${INK}" stroke-width="2"/>`
      + [a, b].map(x => `<line x1="${x}" x2="${x}" y1="31" y2="${U.unit === 'cube' ? 96 : 104}" stroke="${RED}" stroke-width="2" stroke-dasharray="5 4"/>`).join('');
    U.row.forEach((r, i) => { const inn = i >= U.first && i < U.first + U.n, rg = o.ring && i === U.first, x = X(i);
      if (U.unit === 'cube') s += `<rect x="${x}" y="96" width="${g}" height="${g}" fill="${inn ? '#7cc16b' : '#ececec'}" stroke="${rg ? GOLD : INK}" stroke-width="${rg ? 4 : 1.8}"/>`;
      else s += `<rect x="${x + 2}" y="${104}" width="${g - 4}" height="${g * .26}" rx="${g * .13}" fill="none" stroke="${rg ? GOLD : '#6b7480'}" stroke-width="${rg ? 4.5 : 3.5}"/><rect x="${x + 9}" y="${104 + g * .07}" width="${g - 18}" height="${g * .12}" rx="${g * .06}" fill="none" stroke="#6b7480" stroke-width="2.5"/>`; });
    if (o.jumps) for (let i = 0; i < U.n; i++) { const xa = X(U.first + i), xb = xa + g; s += `<path d="M${xa + 3} 90Q${xa + g / 2} ${90 - Math.min(26, g * .5)} ${xb - 3} 90" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>`; }
    return svg(Math.round(X(N) + 24), U.unit === 'cube' ? 96 + g + 12 : 104 + g * .26 + 16, s);
  }
  T.push({ id: 'measure-length', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^(K|G[1-5])$/.test(G) || !ctx.el) return null;
    let w = cmdWords(ctx.el) || t;
    w = w.replace(/^[^\w★]*(\d{1,2}\.\s+)?★*\s*/, '').replace(/\s+([.,?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/says|True|False|Circle|\bYes\b|\bNo\b|right\?|Draw|each|both|\bA\b|\bB\b|arrows?|longer|shorter|Explain|estimate|[Ww]hy|different|tall|height|1\/2|Which|compare|order/.test(w)) return null;
    const NM = String.raw`([a-z]+(?: [a-z]+)?)`, UNIT = String.raw`(?:cm|mm|m|inches|in|cubes|paper clips)`;
    const NEAR = String.raw`(?: to the nearest (half inch|quarter inch|inch|centimeter|cm|meter))?`;
    let name = null, near = null, inMM = false, cubesQ = false, notZero = false, startAt = null, between = false;
    const ok = [
      [String.raw`(?:Find|Measure) the length of the ${NM}(?: in (millimeters))?${NEAR}\.`, m => { name = m[1]; inMM = !!m[2]; near = m[3] || null; }],
      [String.raw`Measure the ${NM}${NEAR}\.`, m => { name = m[1]; near = m[2] || null; }],
      [String.raw`How long is (?:the ${NM}|it)${NEAR}\?`, m => { name = m[1] || name; near = m[2] || near; }],
      [String.raw`How many (cubes|paper clips) long is (?:the ${NM}|it)\?`, m => { cubesQ = m[1]; name = m[2] || name; }],
      [String.raw`Count the (cubes|paper clips)\.`, m => { cubesQ = m[1]; }],
      [String.raw`Now measure the same ${NM} with paper clips\.`, m => { name = m[1]; cubesQ = 'paper clips'; }],
      [String.raw`Count the (?:inches|centimeters)\.`, () => {}],
      [String.raw`The ${NM} does not start at (?:0|the first cube)\.`, m => { name = m[1]; notZero = true; }],
      [String.raw`The ${NM} starts at (\d+)\.`, m => { name = m[1]; notZero = true; startAt = +m[2]; }],
      [String.raw`The end is between 2 marks\.`, () => { between = true; }],
      [String.raw`Find its length${NEAR}\.`, m => { near = m[1] || near; }],
      [String.raw`(?:The ${NM}|It) is (?:about )?${UNIT}(?: long)?\.`, () => {}]];
    let rest = w;
    for (const [r, f] of ok) rest = rest.replace(new RegExp(r, 'g'), (...m) => { f(m); return ' '; });
    if (rest === w || !/^[\s.]*(?:(?:about|and|cm|mm|m|inches|in|cubes|paper clips)[\s.]*)*$/.test(rest)) return null;
    const wantCMM = /\bcm and mm\b/.test(rest), wantMM = inMM || /^\s*mm[\s.]*$/.test(rest), tU = (/\b(cm|mm|m|inches|in)\b/.exec(rest.replace(/cm and mm/, '')) || [])[1];
    const M = mlRead(ctx.el); if (!M) return null;
    if (name === 'same') return null;
    const nm = name ? `the ${name}` : 'the object', Nm = nm.charAt(0).toUpperCase() + nm.slice(1);
    let kind, make, see, qk;
    if (M.kind === 'units') {
      if (!cubesQ && !/cubes|paper clips/.test(rest)) return null;
      const one = M.unit, many = one + 's';
      if ((cubesQ || (/cubes|paper clips/.exec(rest) || [])[0]) !== many || near || between || startAt != null || inMM || wantCMM) return null;
      if (M.noObj && name !== 'cube train') return null;
      if (notZero !== (M.first > 0) || !name && M.first === 0 && !/cube train/.test(w) && !/\bit\b/.test(w)) return null;
      kind = 'units';
      const pic = o => () => mlUnits(M, o);
      make = [{ text: `Put ${many} in a line along ${nm}. Start at one end. Leave no gaps.`, pic: pic({}) }, { text: `Touch each ${one} under ${nm} and count.` }];
      const s1 = M.first ? { text: `${Nm} does not start at the first ${one}. Find the ${one} under the start of ${nm}.`, pic: pic({ ring: true }) }
        : { text: `The ${many} start at one end of ${nm}. There are no gaps.`, pic: pic({ ring: true }) };
      const s2 = { text: `Count ${M.first ? 'only ' : ''}the ${many} under ${nm}, from one end to the other. Touch each one once.`, pic: pic({ jumps: true }) };
      see = [s1, s2, { text: `So write how many ${many} long it is.` }];
      qk = [{ text: `${M.first ? `${Nm} does not start at the first ${one}. ` : ''}Count the ${many} under ${nm}, from one end to the other.`, pic: pic({ jumps: true }) }];
    } else {
      if (cubesQ || /cubes|paper clips/.test(rest)) return null;
      const R = M, s = R.s, e = R.e, fine = R.dv / R.per, onG = (v, st) => Math.abs(v / st - Math.round(v / st)) < .06;
      const unit = R.unit || (tU === 'inches' ? 'in' : tU) || ''; if (!unit) return null;
      if (tU && (tU === 'inches' ? 'in' : tU) !== unit && !(tU === 'mm' && unit === 'cm')) return null;
      if (wantMM && unit !== 'cm' && unit !== 'mm' || wantCMM && unit !== 'cm') return null;
      if (near && !{ 'half inch': 'in', 'quarter inch': 'in', inch: 'in', centimeter: 'cm', cm: 'cm', meter: 'm' }[near].includes(unit)) return null;
      const U1 = unit === 'in' ? 'inch' : unit;
      if (!onG(s, R.dv === 1 ? 1 : R.dv) || !(e > s) || startAt != null && Math.abs(startAt - s) > 1e-6 || notZero !== (s > 0)) return null;
      const pic = o => () => mlPic(R, o), start = s === 0 ? `One end of ${nm} is lined up with 0.` : `${Nm} does not start at 0. It starts at ${s}.`;
      const mkLine = s === 0 ? `Put a ruler along ${nm}. Line up 0 with one end.` : `Put a ruler along ${nm}. Look: one end is at ${s}, not at 0.`;
      const nearWhole = near && !/half|quarter/.test(near) || between;
      if (R.dv !== 1 && !(unit === 'mm' && R.dv === 10 && R.per === 10)) return null;
      if (nearWhole) {
        if (R.dv !== 1 || onG(e, 1) || onG(e - .5, 1) || wantMM || wantCMM) return null;
        kind = 'nearest'; const a = Math.floor(e), b = a + 1;
        make = [{ text: mkLine, pic: pic({}) }, { text: `Look at the other end. Find the 2 whole numbers it is between.` }];
        see = [{ text: `${start} The other end is between ${a} and ${b}.`, pic: pic({ ring: s ? [s, a, b] : [a, b] }) },
          { text: `The halfway mark is ${a} and a half. Before it, the end is nearer to ${a}. Past it, the end is nearer to ${b}.`, pic: pic({ ring: [a, b], half: a + .5 }) }];
        if (s) see.push({ text: `${Nm} starts at ${s}, not 0. Take ${s} away from the nearer number.` });
        see.push({ text: `So write the length to the nearest ${unit === 'in' ? 'inch' : unit === 'cm' ? 'centimeter' : 'meter'}.` });
        qk = [{ text: `The end is between ${a} and ${b}. Is it before or past the halfway mark?${s ? ` Then take away ${s}.` : ''}`, pic: pic({ ring: [a, b], half: a + .5 }) }];
      } else if (unit === 'mm') {   // a mm ruler labeled 0, 10, 20 ...
        if (s !== 0 || !onG(e, 1) || wantCMM || tU && tU !== 'mm') return null;
        kind = 'mm-labels'; const k0 = Math.floor(e / 10 + 1e-9) * 10, r = Math.round(e - k0);
        make = [{ text: mkLine, pic: pic({}) }, { text: 'Find the labeled mark just before the other end. Touch each small mark after it, up to the end, and count.' }];
        see = [{ text: `The labels go up in 10s. Between 2 labels there are 10 small steps. Each step is 1 mm.`, pic: pic({ ring: [0, 10], jumps: [0, 10, 1], obj: false, zoom: [0, 20] }) },
          r ? { text: `${start} The last labeled mark before the other end is ${k0} mm.`, pic: pic({ ring: [k0] }) } : { text: `${start} The other end is right on a labeled mark. Read the label.`, pic: pic({}) }];
        if (r) see.push({ text: `Count on the small marks from ${k0} mm to the end, 1 mm each.`, pic: pic({ ring: [k0], jumps: [k0, e, 1], zoom: [k0 - 10, k0 + 20] }) });
        see.push({ text: 'So write the length.' });
        qk = [{ text: r ? `Start at ${k0} mm, the last labeled mark before the end. Count on the small marks, 1 mm each.` : 'The end is right on a labeled mark. Read the label.', pic: pic(r ? { ring: [k0], jumps: [k0, e, 1], zoom: [k0 - 10, k0 + 20] } : {}) }];
      } else if (wantMM || wantCMM) {   // a cm ruler with mm marks
        if (R.per !== 10 || s !== 0 || !onG(e, .1) || tU && tU !== 'mm' && !wantCMM) return null;
        const ec = Math.floor(e + 1e-9), r = Math.round((e - ec) * 10);
        if (wantCMM && (!r || !ec)) return null;
        kind = wantCMM ? 'cm-mm' : 'mm';
        make = [{ text: mkLine, pic: pic({}) }, { text: 'Count the cm first. Then count the small marks after the last cm. Each small mark is 1 mm.' }];
        see = [{ text: wantCMM ? 'Each cm has 10 small steps. Each step is 1 mm.' : 'Each cm has 10 small steps. Each step is 1 mm, and 1 cm = 10 mm.', pic: pic({ ring: [0, 1], jumps: [0, 1, .1], obj: false, zoom: [0, 2] }) }];
        if (!r) see.push({ text: `${start} The other end is right on a cm mark. Jump 10 mm for each cm, from 0 to the end.`, pic: pic({ jumps: [0, e, 1] }) });
        else see.push({ text: `${start} The last cm mark before the other end is ${ec} cm.${wantMM && ec ? ` ${ec} cm = ${ec * 10} mm.` : ''}`, pic: pic({ ring: [ec] }) },
          { text: `Count the small marks from ${ec} cm to the end, 1 mm each.`, pic: pic({ ring: [ec], jumps: [ec, e, .1], zoom: [ec - 1, ec + 2] }) });
        see.push({ text: wantCMM ? 'So write the cm and the mm.' : r && ec ? 'So add the mm and write the length in mm.' : 'So write the length in mm.' });
        qk = [{ text: r ? `Find the last cm mark before the end. Then count the small marks after it, 1 mm each.` : 'Jump 10 mm for each cm, from 0 to the end.', pic: pic(r ? { ring: [ec], jumps: [ec, e, .1], zoom: [ec - 1, ec + 2] } : { jumps: [0, e, 1] }) }];
      } else if (!onG(e, 1) || !onG(s, 1)) {   // half and quarter inches
        if (unit !== 'in' || R.per === 10 || near === 'inch') return null;
        const half = near === 'half inch' || R.per === 2, st = half ? .5 : .25, pp = half ? 2 : 4;
        if (!onG(e, st) || !onG(s, 1) || R.per % pp) return null;
        kind = 'inch-fraction'; const ew = Math.floor(e + 1e-9);
        make = [{ text: mkLine, pic: pic({}) }, { text: `Count the whole inches. Then count the small ${half ? 'half' : 'quarter'} inch steps after the last whole inch.` }];
        see = [{ text: `Each inch has ${pp} equal parts. Each small step is 1/${pp} inch.`, pic: pic({ ring: [s, s + 1], jumps: [s, s + 1, st], obj: false, zoom: [s, s + 2] }) },
          { text: s ? `${start} Jump 1 inch at a time from ${s} to ${ew}, the last whole inch before the other end.` : `${start} The last whole inch before the other end is ${ew}.`, pic: pic(s ? { ring: [s, ew], jumps: [s, ew, 1] } : { ring: [ew] }) },
          { text: `Count on the small steps from ${ew} to the end, 1/${pp} inch each.`, pic: pic({ ring: [ew], jumps: [ew, e, st], zoom: [ew - 1, ew + 2] }) },
          { text: s ? 'So write how long it is from the start to the end, as a mixed number.' : 'So write the length as a mixed number.' }];
        qk = [{ text: `Each small step is 1/${pp} inch. ${s ? `Start at ${s}. ` : ''}Count the whole inches, then the small steps to the end.`, pic: pic({ ring: [ew], jumps: [ew, e, st], zoom: [ew - 1, ew + 2] }) }];
      } else {   // whole units
        if (R.dv !== 1 || tU === 'mm') return null;
        kind = s ? 'not-zero' : 'zero';
        make = [{ text: mkLine, pic: pic({}) }, { text: `Put a finger on ${s}. Jump along the ruler 1 ${U1} at a time to the other end, and count.` }];
        see = [{ text: start, pic: pic({ ring: [s] }) },
          { text: `Jump 1 ${U1} at a time from ${s} to the other end of ${nm}. Count the jumps.${s ? ` Do not start from 0. You can also take ${s} away from the number at the other end.` : ''}`, pic: pic({ ring: [s], jumps: [s, e, 1] }) },
          { text: 'So write the length.' }];
        qk = [{ text: `${s ? `${Nm} starts at ${s}, not 0. ` : `${Nm} starts at 0. `}Jump 1 ${U1} at a time to the other end, and count.`, pic: pic({ ring: [s], jumps: [s, e, 1] }) }];
      }
    }
    if (!see || see.some(x => /undefined|NaN/.test(x.text)) || make.some(x => /undefined|NaN/.test(x.text))) return null;
    if (quick) return { type: 'measure-length', kind, make: [], see: qk };
    return { type: 'measure-length', kind, make, see };
  } });

  /* ---------------------------------------------------------------- shapes-3d: faces, edges and vertices of a named 3D shape (G1-G5)
     The words name the solid: "How many edges does a cuboid have?", "Count the vertices of a triangular prism.",
     "Count the faces, edges and vertices of the square-based pyramid.", "A rectangular prism has faces, edges and
     vertices.", "How many straws and clay balls make a square-based pyramid?", "Look at the sphere. How many edges? How
     many vertices?", "Count the flat faces of the cylinder.", "What shape is each face of a cube?", "How many squares are
     in the net of a cube?", the rectangles and triangles in the net of a triangular prism. Solids: cube, cuboid
     (rectangular prism), triangular prism, square-based and triangle-based pyramid, cylinder (flat faces, edges), sphere
     (edges, vertices). A bare "pyramid", a cone, the card's picture alone, claims, choices, circle, sort, order, match
     and stories are left out.
     Make it: a real solid with a sticker on each face; the solid built from straws (edges) and clay balls (vertices).
     See it: the solid drawn (oblique, hidden parts dashed) with its faces shaded, edges and vertices marked; then one
     picture per group to count (the top and the bottom, then around the sides; the front triangle, the back triangle,
     then the edges that join them; the base, then up to the top), each group in its own color. No step says a count or
     the name of a face's shape; the last step says what to write. */
  const S3_COL = [RED, BLUE, '#2E7D32'], S3_CN = ['red', 'blue', 'green'], S3_TINT = ['#F4A9A9', '#9EC2EE', '#A3D3AB'];
  const S3_A = 0.42, S3_B = 0.3;   // oblique: depth z goes up and to the right
  const s3Box = (w, h, d) => ({ v: [[0, 0, 0], [w, 0, 0], [w, h, 0], [0, h, 0], [0, 0, d], [w, 0, d], [w, h, d], [0, h, d]],
    f: [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [3, 2, 6, 7], [0, 3, 7, 4], [1, 2, 6, 5]],
    fg: (n) => Math.abs(n[1]) > .5 ? 0 : 1, eg: (p, q) => p[1] > 0 && q[1] > 0 ? 0 : p[1] === 0 && q[1] === 0 ? 1 : 2, vg: p => p[1] > 0 ? 0 : 1,
    F: ['the top and the bottom', 'the faces around the sides'], E: ['the edges around the top', 'the edges around the bottom', 'the edges that go up the sides'],
    V: ['the vertices on the top', 'the vertices on the bottom'] });
  const S3 = {
    cube: s3Box(1, 1, 1), cuboid: s3Box(1.7, 1, 1),
    tprism: { v: [[0, 0, 0], [1.3, 0, 0], [.65, 1.05, 0], [0, 0, 1.9], [1.3, 0, 1.9], [.65, 1.05, 1.9]], f: [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]],
      fg: n => Math.abs(n[2]) > .5 ? 0 : 1, eg: (p, q) => p[2] === 0 && q[2] === 0 ? 0 : p[2] > 0 && q[2] > 0 ? 1 : 2, vg: p => p[2] === 0 ? 0 : 1,
      F: ['the triangle faces at the ends', 'the rectangle faces around the sides'], E: ['the edges of the front triangle', 'the edges of the back triangle', 'the edges that join the 2 triangles'],
      V: ['the vertices of the front triangle', 'the vertices of the back triangle'] },
    spyr: { v: [[0, 0, 0], [1.4, 0, 0], [1.4, 0, 1.4], [0, 0, 1.4], [.7, 1.35, .7]], f: [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]],
      fg: n => n[1] < -.5 ? 0 : 1, eg: (p, q) => p[1] === 0 && q[1] === 0 ? 0 : 1, vg: p => p[1] === 0 ? 0 : 1,
      F: ['the square face on the bottom', 'the triangle faces around the sides'], E: ['the edges around the bottom', 'the edges that go up to the top'], V: ['the vertices around the bottom', 'the vertex at the top'] },
    tpyr: { v: [[0, 0, 0], [1.6, 0, 0], [.5, 0, 1.3], [.7, 1.35, .43]], f: [[0, 1, 2], [0, 1, 3], [1, 2, 3], [2, 0, 3]],
      fg: n => n[1] < -.5 ? 0 : 1, eg: (p, q) => p[1] === 0 && q[1] === 0 ? 0 : 1, vg: p => p[1] === 0 ? 0 : 1,
      F: ['the face on the bottom', 'the faces that go up to the top'], E: ['the edges around the bottom', 'the edges that go up to the top'], V: ['the vertices around the bottom', 'the vertex at the top'] },
    cylinder: { curved: true, F: ['the flat face on the top', 'the flat face on the bottom'], E: ['the curved edge around the top', 'the curved edge around the bottom'] },
    sphere: { curved: true } };
  const s3Sub = (p, q) => [p[0] - q[0], p[1] - q[1], p[2] - q[2]], s3X = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  // the solid drawn; hl = {a: 'F'|'E'|'V', g: group index or -1 for every group in its color}; straws: the straws and clay model
  function s3Draw(id, hl, opt) {
    hl = hl || {}; opt = opt || {};
    const S = S3[id]; if (!S) return '';
    if (S.curved) return s3Curved(id, hl);
    const sc = 120, P = v => [sc * (v[0] + S3_A * v[2]), -sc * (v[1] + S3_B * v[2])], pts = S.v.map(P);
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = Math.min(...xs) - 30, y0 = Math.min(...ys) - 30, W = Math.max(...xs) - x0 + 30, H = Math.max(...ys) - y0 + 30;
    const X = p => (p[0] - x0).toFixed(1), Y = p => (p[1] - y0).toFixed(1);
    const cen = [0, 1, 2].map(k => S.v.reduce((a, v) => a + v[k], 0) / S.v.length);
    let faceI = 0;
    const faces = S.f.map(ix => { let n = s3X(s3Sub(S.v[ix[1]], S.v[ix[0]]), s3Sub(S.v[ix[2]], S.v[ix[0]]));
      const c = [0, 1, 2].map(k => ix.reduce((a, i) => a + S.v[i][k], 0) / ix.length), L = Math.hypot(...n); n = n.map(x => x / L);
      if (n[0] * (c[0] - cen[0]) + n[1] * (c[1] - cen[1]) + n[2] * (c[2] - cen[2]) < 0) n = n.map(x => -x);
      return { i: faceI++, ix, n, vis: n[0] * S3_A + n[1] * S3_B - n[2] > 1e-6, g: S.fg(n) }; });
    const edges = []; faces.forEach(F => F.ix.forEach((a, k) => { const b = F.ix[(k + 1) % F.ix.length], key = Math.min(a, b) + '-' + Math.max(a, b);
      let e = edges.find(x => x.key === key); if (!e) edges.push(e = { key, a, b, vis: false, g: S.eg(S.v[a], S.v[b]) }); if (F.vis) e.vis = true; }));
    const vvis = S.v.map((_, i) => faces.some(F => F.vis && F.ix.includes(i)));
    const on = (a, g, fi) => hl.a === a && (hl.fi != null ? fi === hl.fi : hl.g === -1 || hl.g === g);
    const poly = (F, fill, extra) => `<polygon points="${F.ix.map(i => X(pts[i]) + ',' + Y(pts[i])).join(' ')}" fill="${fill}" ${extra || ''}/>`;
    let s = '';
    if (!opt.straws) {
      faces.filter(F => F.vis).forEach(F => { const lt = .55 + .45 * Math.max(0, F.n[1] * .8 - F.n[0] * .3 - F.n[2] * .4);
        const base = `rgb(${Math.round(196 + 40 * lt)},${Math.round(214 + 30 * lt)},${Math.round(236 + 16 * lt)})`;
        s += poly(F, on('F', F.g, F.i) ? S3_TINT[hl.fi != null ? 0 : F.g] : base); });
      faces.filter(F => !F.vis && on('F', F.g, F.i)).forEach(F => { s += poly(F, S3_TINT[F.g], `fill-opacity=".3" stroke="${S3_COL[F.g]}" stroke-width="3" stroke-dasharray="8 6"`); });
    }
    const eLine = (e, col, wd, dash) => `<line x1="${X(pts[e.a])}" y1="${Y(pts[e.a])}" x2="${X(pts[e.b])}" y2="${Y(pts[e.b])}" stroke="${col}" stroke-width="${wd}" stroke-linecap="round"${dash ? ' stroke-dasharray="7 7"' : ''}/>`;
    edges.filter(e => !e.vis).forEach(e => { s += opt.straws ? eLine(e, '#C9A227', 7, false) : eLine(e, on('E', e.g) ? S3_COL[e.g] : '#556', on('E', e.g) ? 6 : 2.6, true); });
    edges.filter(e => e.vis).forEach(e => { s += opt.straws ? eLine(e, '#E0B93A', 8, false) : eLine(e, on('E', e.g) ? S3_COL[e.g] : INK, on('E', e.g) ? 7 : 3.4, false); });
    S.v.forEach((v, i) => { const p = pts[i], g = S.vg(v), h = on('V', g), vis = vvis[i];
      if (opt.straws) s += `<circle cx="${X(p)}" cy="${Y(p)}" r="12" fill="#EF6C00" stroke="#8A3D00" stroke-width="2"/>`;
      else if (h) s += `<circle cx="${X(p)}" cy="${Y(p)}" r="${vis ? 11 : 10}" fill="${vis ? S3_COL[g] : '#fff'}" stroke="${S3_COL[g]}" stroke-width="3.5"/>`;
      else s += `<circle cx="${X(p)}" cy="${Y(p)}" r="${vis ? 5.5 : 4.5}" fill="${vis ? INK : '#fff'}" stroke="${INK}" stroke-width="2"/>`; });
    const note = opt.straws ? 'straws are edges, clay balls are vertices' : 'dashed lines: the back, hidden';
    s += txt(W / 2, H + 14, note, { size: 19, w: 500, fill: '#5F6B7A' });
    const FW = Math.max(W, note.length * 10 + 20);
    return svg(FW, H + 34, `<g transform="translate(${((FW - W) / 2).toFixed(1)},0)">${s}</g>`);
  }
  function s3Curved(id, hl) {
    const on = (a, g) => hl.a === a && (hl.g === -1 || hl.g === g);
    let s = '', W = 300, H = 300;
    if (id === 'sphere') {
      s += `<circle cx="150" cy="140" r="110" fill="#CFE0F3" stroke="${INK}" stroke-width="3.4"/><ellipse cx="112" cy="98" rx="34" ry="20" fill="#fff" fill-opacity=".7" transform="rotate(-30 112 98)"/>`;
    } else {
      const cx = 150, rx = 95, ry = 28, yt = 50, yb = 230;
      const topC = on('F', 0) ? S3_TINT[0] : '#EAF2FB';
      s += `<path d="M${cx - rx} ${yt}L${cx - rx} ${yb}A${rx} ${ry} 0 0 0 ${cx + rx} ${yb}L${cx + rx} ${yt}Z" fill="#CFE0F3"/>`;
      if (on('F', 1)) s += `<ellipse cx="${cx}" cy="${yb}" rx="${rx}" ry="${ry}" fill="${S3_TINT[1]}" fill-opacity=".85" stroke="${S3_COL[1]}" stroke-width="3" stroke-dasharray="8 6"/>`;
      s += `<ellipse cx="${cx}" cy="${yt}" rx="${rx}" ry="${ry}" fill="${topC}"/>`;
      const eb = on('E', 1), et = on('E', 0);
      s += `<path d="M${cx - rx} ${yb}A${rx} ${ry} 0 0 1 ${cx + rx} ${yb}" fill="none" stroke="${eb ? S3_COL[1] : '#556'}" stroke-width="${eb ? 6 : 2.6}" stroke-dasharray="7 7"/>`;
      s += `<path d="M${cx - rx} ${yb}A${rx} ${ry} 0 0 0 ${cx + rx} ${yb}" fill="none" stroke="${eb ? S3_COL[1] : INK}" stroke-width="${eb ? 7 : 3.4}"/>`;
      s += `<line x1="${cx - rx}" y1="${yt}" x2="${cx - rx}" y2="${yb}" stroke="${INK}" stroke-width="3.4"/><line x1="${cx + rx}" y1="${yt}" x2="${cx + rx}" y2="${yb}" stroke="${INK}" stroke-width="3.4"/>`;
      s += `<ellipse cx="${cx}" cy="${yt}" rx="${rx}" ry="${ry}" fill="none" stroke="${et ? S3_COL[0] : INK}" stroke-width="${et ? 7 : 3.4}"/>`;
    }
    s += txt(150, H - 16, id === 'sphere' ? 'one curved surface' : 'dashed lines: the back, hidden', { size: 19, w: 500, fill: '#5F6B7A' });
    return svg(W, H, s);
  }
  // a face lifted off the cube, drawn flat beside it (no name)
  function s3Face() {
    const c = s3Draw('cube', { a: 'F', fi: 0 }).replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
    return svg(460, 260, `<g>${c}</g><path d="M232 120L300 120" stroke="${GOLD}" stroke-width="4" marker-end="url(#cpaAh)"/>${defs}<rect x="318" y="60" width="120" height="120" fill="${S3_TINT[0]}" stroke="${RED}" stroke-width="4"/>`);
  }
  const S3_NAME = String.raw`(cube|cuboid|rectangular prism|triangular prism|square-based pyramid|square pyramid|triangle-based pyramid|triangular-based pyramid|triangular pyramid|cylinder|sphere)`;
  const s3Id = nm => ({ cube: 'cube', cuboid: 'cuboid', 'rectangular prism': 'cuboid', 'triangular prism': 'tprism', 'square-based pyramid': 'spyr', 'square pyramid': 'spyr',
    'triangle-based pyramid': 'tpyr', 'triangular-based pyramid': 'tpyr', 'triangular pyramid': 'tpyr', cylinder: 'cylinder', sphere: 'sphere' })[nm];
  T.push({ id: 'shapes-3d', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^G[1-5]$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(3D shapes|Shapes?|Geometry)(?=[A-Z★])/, '').replace(/^[★\s]+/, '').replace(/\s+([.,?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/\b(?:True|False|says?|Explain|Circle|Which|choose|Agree|Order|Match|Sort|Tick|odd one|wrong|times|prisms|cubes)\b/i.test(w)) return null;
    const N = S3_NAME, AT = '(flat faces|faces|edges|vertices)', AR = '(?:a|an|the)';
    let m, nm = null, attrs = null, kind = null, last = null;
    const one = a => a === 'flat faces' ? ['FF'] : [{ faces: 'F', edges: 'E', vertices: 'V' }[a]];
    if ((m = new RegExp(`^How many ${AT} does ${AR} ${N} have\\?(?: (?:A|An) \\2 has (?:curved )?\\1\\.)?$`).exec(w))) { nm = m[2]; attrs = one(m[1]); }
    else if ((m = new RegExp(`^How many ${AT}\\? (?:A|An) ${N} has \\1\\.$`).exec(w))) { nm = m[2]; attrs = one(m[1]); }
    else if ((m = new RegExp(`^Count the ${AT} of ${AR} ${N}(: the top, the bottom, then the sides)?\\.(?: \\1)?(?: \\+ =)?$`).exec(w))) { nm = m[2]; attrs = one(m[1]); if (m[3] && !/^(cube|cuboid|rectangular prism)$/.test(nm)) return null; }
    else if ((m = new RegExp(`^Put a sticker on each (edge|face|vertex)\\. Count the stickers\\. (?:A|An) ${N} has (edges|faces|vertices)\\.$`).exec(w))) {
      if ({ edge: 'edges', face: 'faces', vertex: 'vertices' }[m[1]] !== m[3]) return null; nm = m[2]; attrs = one(m[3]); kind = 'sticker'; }
    else if ((m = new RegExp(`^Count the faces, edges and vertices of ${AR} ${N}\\.(?: Count the hidden ones too\\.)? faces edges vertices$`).exec(w))) { nm = m[1]; attrs = ['F', 'E', 'V']; }
    else if ((m = new RegExp(`^(?:Complete\\. )?(?:A|An) ${N} has faces, edges and vertices\\.$`).exec(w))) { nm = m[1]; attrs = ['F', 'E', 'V']; }
    else if ((m = new RegExp(`^(?:A|An) ${N} has ${AT}\\.$`).exec(w))) { nm = m[1]; attrs = one(m[2]); }
    else if ((m = new RegExp(`^Look at the ${N}\\. How many edges\\? How many vertices\\? edges: vertices:$`).exec(w))) { nm = m[1]; attrs = ['E', 'V']; }
    else if ((m = new RegExp(`^How many straws and clay balls make ${AR} ${N}\\? straws clay balls$`).exec(w))) { nm = m[1]; attrs = ['E', 'V']; kind = 'straws'; if (/cylinder|sphere/.test(nm)) return null; }
    else if (/^What shape (?:is each face|are the faces) of a cube\?$/.test(w)) { nm = 'cube'; kind = 'face-shape'; }
    else if (/^How many squares are in the net of a cube\?(?: squares)?$/.test(w)) { nm = 'cube'; attrs = ['F']; kind = 'net-squares'; }
    else if (/^Complete the sentence about the net of a triangular prism\. rectangles and triangles$/.test(w)) { nm = 'triangular prism'; attrs = ['F']; kind = 'net-faces'; }
    else return null;
    const id = s3Id(nm), S = S3[id]; if (!S) return null;
    if (attrs) {
      // a curved solid: only the flat faces and edges of a cylinder, the edges and vertices of a sphere
      if (id === 'cylinder' && attrs.some(a => a !== 'FF' && a !== 'E')) return null;
      if (id === 'sphere' && attrs.some(a => a !== 'E' && a !== 'V')) return null;
      if (attrs.includes('FF') && id !== 'cylinder') { if (S.curved) return null; attrs = ['F']; }
    }
    const an = /^[aeiou]/.test(nm) ? 'an' : 'a', A = `${an} ${nm}`, The = `the ${nm}`;
    const word = { F: 'faces', FF: 'flat faces', E: 'edges', V: 'vertices' };
    const grp = a => a === 'FF' ? S.F : S[a];
    const pic = (a, g) => () => s3Draw(id, a ? { a: a === 'FF' ? 'F' : a, g } : null);
    const solidPic = pic(null);
    let make = [], see = [];
    const built = () => [{ text: `Build ${A} from straws and clay balls.`, pic: () => s3Draw(id, null, { straws: true }) }, { text: 'Each straw is an edge. Each clay ball is a vertex.' }];
    if (kind === 'face-shape') {
      make = [{ text: 'Hold a real cube. Press one face on paper and draw around it.' }, { text: 'Look at the shape you drew. Count its sides and corners.' }];
      see = [{ text: 'Look at one face of the cube. Lift it off and lay it flat.', pic: s3Face }, { text: 'Count its sides. Count its corners.' },
        { text: 'Check the sides: are they all the same length? Check the corners: are they all right angles?' }, { text: 'Every face of a cube is the same as this one.' },
        { text: 'So write the name of the shape.' }];
      if (quick) see = [{ text: 'Look at one face of the cube. Count its sides. Check: are the sides all the same length, and the corners all right angles?', pic: s3Face }];
      return { type: 'shapes-3d', kind, make: quick ? [] : make, see: quick ? [see[0]] : see };
    }
    const sphereLook = { E: 'look all over the sphere for an edge: a line where 2 faces meet.', V: 'look all over the sphere for a vertex: a corner or a point.' };
    const lead = { F: `The faces of ${The} are its flat sides.`, FF: `A cylinder has a curved surface and flat faces. Count only the flat faces.`,
      E: `An edge is a line where 2 faces meet.`, V: `A vertex is a corner where edges meet.` };
    if (attrs.length === 1) {
      const a = attrs[0], gs = id === 'sphere' ? [] : grp(a);
      if (kind === 'net-squares' || kind === 'net-faces') {
        make = [{ text: `Cut out a net of ${A}. Fold it up.` }, { text: `Each shape in the net is now one face of the ${nm}.` }];
        see = [{ text: `The net folds up to make ${A}. Each shape in the net becomes one face.`, pic: solidPic }];
      } else if (id === 'sphere') {
        make = [{ text: 'Hold a ball.' }, { text: 'Run your finger all over it. Feel for a line where 2 faces meet, or a corner.' }];
        see = [{ text: `Look at the sphere. ${lead[a]}`, pic: solidPic }, { text: `Run your finger all over a ball. Then ${sphereLook[a]}` }];
      } else if (id === 'cylinder') {
        make = a === 'E' ? [{ text: 'Hold a real cylinder, like a can.' }, { text: 'Run your finger around the rim at the top, then at the bottom.' }]
          : [{ text: 'Hold a real cylinder, like a can.' }, { text: 'Press each flat face on paper and draw around it. The curved side does not lie flat.' }];
        see = [{ text: `Look at the cylinder. ${a === 'E' ? 'An edge is where 2 surfaces meet. Here the edges are curved.' : lead.FF}`, pic: solidPic }];
      } else {
        if (a === 'F') make = [{ text: `Hold a real ${nm}.` }, { text: 'Put a sticker on each face as you count it. Turn it to find the faces at the back and the bottom.' }, { text: 'A face with a sticker is counted. Do not count it again.' }];
        else if (kind === 'sticker') make = [{ text: `Hold a real ${nm}.` }, { text: `Put a small sticker on each ${a === 'E' ? 'edge' : 'vertex'} as you count it. Turn it to find the back.` }, { text: 'Do not count a sticker twice.' }];
        else make = built().concat({ text: a === 'E' ? 'Count the straws.' : 'Count the clay balls.' });
        see = [{ text: `Look at ${The}. ${lead[a]} Dashed lines show the back.`, pic: solidPic }];
      }
      if (kind === 'net-faces') see.push({ text: `Count ${gs[1]} (blue).`, pic: pic(a, 1) }, { text: `Count ${gs[0]} (red).`, pic: pic(a, 0) });
      else { gs.forEach((p, i) => see.push({ text: `Count ${p} (${S3_CN[i]}).`, pic: pic(a, i) })); if (gs.length > 1) see.push({ text: `Add the ${gs.length} numbers.` }); }
      last = kind === 'net-squares' ? 'So write the number of squares.' : kind === 'net-faces' ? 'So write how many rectangles and how many triangles.' : `So write the number of ${word[a]}.`;
      if (quick) see = [id === 'sphere' ? { text: `${lead[a]} Look all over the sphere for one.`, pic: solidPic }
        : { text: `Count ${gs.map((p, i) => `${p} (${S3_CN[i]})`).join(', then ')}.${gs.length > 1 && kind !== 'net-faces' ? ' Add the numbers.' : ''}`, pic: pic(a, -1) }];
    } else {
      make = kind === 'straws' || id === 'sphere' ? (id === 'sphere' ? [{ text: 'Hold a ball.' }, { text: 'Run your finger all over it. Feel for a line where 2 faces meet. Feel for a corner.' }] : built().concat({ text: 'Count the straws. Count the clay balls.' }))
        : built().concat({ text: 'Count the straws and the clay balls. Then put a sticker on each face of a real one and count them.' });
      see = [{ text: kind === 'straws' ? `Each straw is an edge of ${The}. Each clay ball is a vertex. Dashed lines show the back.` : id === 'sphere' ? 'Look at the sphere. It has one curved surface.' : `Look at ${The}. Dashed lines show the back.`, pic: solidPic }];
      const cap = { F: 'Faces', E: 'Edges', V: 'Vertices' }, sw = { E: 'Straws (edges)', V: 'Clay balls (vertices)' };
      attrs.forEach(a => { if (id === 'sphere') { see.push({ text: `${cap[a]}: ${sphereLook[a]}` }); return; }
        const gs = grp(a), lst = gs.map((p, i) => `${p} (${S3_CN[i]})`);
        see.push({ text: `${kind === 'straws' ? sw[a] : cap[a]}: count ${lst.length > 1 ? lst.slice(0, -1).join(', ') + ', then ' + lst[lst.length - 1] : lst[0]}. Add the numbers.`, pic: pic(a, -1) }); });
      last = kind === 'straws' ? 'So write the number of straws and clay balls.' : `So write the number of ${attrs.map(a => word[a]).join(attrs.length > 2 ? ', ' : ' and ').replace(/, (?=[a-z]+$)/, ' and ')}.`;
      if (quick) see = [see[1]];
    }
    see.push({ text: last });
    if (see.some(x => !x || /undefined|NaN/.test(x.text))) return null;
    if (quick) return { type: 'shapes-3d', kind: kind || 'count-' + attrs.join(''), make: [], see: [see[0]] };
    return { type: 'shapes-3d', kind: kind || 'count-' + attrs.join(''), make, see };
  } });

  /* ---------------------------------------------------------------- pictogram-tally: tally charts, pictograms, block diagrams, line plots (G1-G5)
     Reads the card's own chart from its SVG: tally marks (4 marks and 1 across in each group of 5, alone or in a table with
     row names), a pictogram table (row names, whole and half symbols, "Key: (symbol) = 10 ice creams"), a block diagram
     (shaded blocks in columns over their names) or a line plot (X marks over the numbers of a number line).
     Kinds: tally (count the tally marks; "Write the totals" for every row), read (how many in one row or column), more
     (how many more or fewer: 2 rows), total (some rows or all of them), plot-count (the Xs over one number, over the
     numbers longer than n, or all the Xs), plot-more, plot-most (the length with the most Xs), key-count ("1 circle = 5.
     How many circles show 15?"), key-find ("5 squares show 50 children. Write the key.").
     Left out: complete, draw or shade a chart, make a tally chart, circle, which, true or false, says, two questions,
     fractions on the card (line plot values like 1 3/4), tables of numbers (tables-data), keys of 1 in key-count,
     a half symbol in key-count, anything the chart reader is not sure of.
     Make it: craft sticks for tally marks; a counter (key of 1) or a cube tower of the key on each symbol; cubes in
     columns for blocks; a paper number line with a cube for each X.
     See it: the card's chart drawn again with the key and the rows or numbers ringed in gold; the value of each row in
     a 2-step question; the value the child writes is never shown. */
  // the card's chart: {kind: 'tally'|'picto'|'block'|'plot', ...}; null when not sure
  function ptRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const tops = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')));
    if (tops.length !== 1) return null;
    const A = (e, k) => +e.getAttribute(k) || 0, low = (e, k) => String(e.getAttribute(k) || '').toLowerCase().trim();
    const own = (S, sel) => [...S.querySelectorAll(sel)].filter(e => e.closest('svg') === S && !e.closest('defs'));
    const off = (S, e) => { let dx = 0, dy = 0, p = e.parentElement;   // translate() of the groups between e and its svg
      while (p && p !== S) { const m = /translate\(\s*([-\d.]+)[ ,]*([-\d.]+)?/.exec(p.getAttribute && p.getAttribute('transform') || ''); if (m) { dx += +m[1]; dy += +(m[2] || 0); } else if (p.getAttribute && p.getAttribute('transform')) return null; p = p.parentElement; }
      return [dx, dy]; };
    const bbox = (S, e) => { const o = off(S, e); if (!o) return null; const [dx, dy] = o, t = e.tagName.toLowerCase();
      if (t === 'circle') { const r = A(e, 'r'); return { x: A(e, 'cx') - r + dx, y: A(e, 'cy') - r + dy, w: 2 * r, h: 2 * r }; }
      if (t === 'ellipse') { const rx = A(e, 'rx'), ry = A(e, 'ry'); return { x: A(e, 'cx') - rx + dx, y: A(e, 'cy') - ry + dy, w: 2 * rx, h: 2 * ry }; }
      if (t === 'rect') return { x: A(e, 'x') + dx, y: A(e, 'y') + dy, w: A(e, 'width'), h: A(e, 'height') };
      if (t === 'polygon') { const p = String(e.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number); if (p.length < 6 || p.some(isNaN)) return null;
        const xs = p.filter((_, i) => !(i % 2)), ys = p.filter((_, i) => i % 2); return { x: Math.min(...xs) + dx, y: Math.min(...ys) + dy, w: Math.max(...xs) - Math.min(...xs), h: Math.max(...ys) - Math.min(...ys) }; }
      return null; };
    const all = [tops[0], ...tops[0].querySelectorAll('svg')];
    const found = [];
    for (const S of all) {
      const texts = own(S, 'text').map(e => { const o = off(S, e) || [0, 0]; return { s: e.textContent.replace(/\s+/g, ' ').trim(), x: A(e, 'x') + o[0], y: A(e, 'y') + o[1], fs: A(e, 'font-size') || 24, fill: low(e, 'fill') }; }).filter(t => t.s);
      const lines = own(S, 'line').map(e => { const o = off(S, e) || [0, 0]; return { x1: A(e, 'x1') + o[0], y1: A(e, 'y1') + o[1], x2: A(e, 'x2') + o[0], y2: A(e, 'y2') + o[1], c: low(e, 'stroke') }; });
      const rects = own(S, 'rect').map(e => Object.assign(bbox(S, e) || {}, { f: low(e, 'fill'), st: low(e, 'stroke'), op: e.getAttribute('fill-opacity'), e }));
      // a line plot: one long axis, ticks across it with a number under each, X marks over the ticks
      const Xs = texts.filter(t => /^[Xx×]$/.test(t.s));
      if (Xs.length) {
        const ax = lines.filter(l => Math.abs(l.y1 - l.y2) < .5 && Math.abs(l.x2 - l.x1) > 150).sort((a, b) => Math.abs(b.x2 - b.x1) - Math.abs(a.x2 - a.x1))[0];
        if (!ax) return null; const Y = ax.y1;
        const ticks = lines.filter(l => Math.abs(l.x1 - l.x2) < .5 && Math.min(l.y1, l.y2) < Y && Math.max(l.y1, l.y2) > Y).map(l => l.x1).sort((a, b) => a - b);
        if (ticks.length < 3) return null;
        // the number under a tick: one whole number right under it (mixed numbers and fractions: a label we do not read)
        const tk = ticks.map(x => { const under = texts.filter(t => t.y > Y && t.y < Y + 70 && Math.abs(t.x - x) < 16 && /^\d+$/.test(t.s));
          const whole = under.length === 1 && Math.abs(under[0].x - x) < 1.5 ? +under[0].s : null;
          return { x, v: whole, lab: under.slice().sort((a, b) => a.x - b.x || a.y - b.y).map(t => t.s), n: 0 }; });
        for (const X of Xs) { if (X.y > Y) return null; const t = tk.find(t => Math.abs(t.x - X.x) < 1.5); if (!t) return null; t.n++; }
        const unit = (texts.find(t => /^[A-Z][a-z]+ \(([a-z]+)\)$/.test(t.s)) || {}).s;
        found.push({ kind: 'plot', ticks: tk, unit: unit ? /\(([a-z]+)\)/.exec(unit)[1] : null, title: unit || '' });
        continue;
      }
      // tally marks: dark vertical marks and diagonal gates across 4 of them
      const dk = lines.filter(l => l.c === '#222' || l.c === '#000' || l.c === 'black');
      const vt = dk.filter(l => Math.abs(l.x1 - l.x2) < .5 && Math.abs(l.y2 - l.y1) > 15 && Math.abs(l.y2 - l.y1) < 90), dg = dk.filter(l => Math.abs(l.x1 - l.x2) > 20 && Math.abs(l.y1 - l.y2) > 8);
      const touch = l => rects.some(r => Math.abs(Math.min(l.y1, l.y2) - r.y) < 1.5 && Math.abs(Math.max(l.y1, l.y2) - r.y - r.h) < 1.5);   // a cell border, not a mark
      if (vt.length && vt.length + dg.length === dk.length && !vt.some(touch) && !own(S, 'circle, ellipse, polygon, path').length && new Set(vt.map(l => Math.round(Math.abs(l.y2 - l.y1)))).size === 1) {
        const ys = [...new Set(vt.map(l => Math.round((l.y1 + l.y2) / 2)))].sort((a, b) => a - b), rows = [];
        for (const y of ys) { if (rows.length && y - rows[rows.length - 1].y < 6) continue; rows.push({ y, v: vt.filter(l => Math.abs((l.y1 + l.y2) / 2 - y) < 6).map(l => l.x1).sort((a, b) => a - b) }); }
        let ok = true;
        for (const r of rows) {
          const g = dg.filter(l => Math.abs((l.y1 + l.y2) / 2 - r.y) < 10).map(l => [Math.min(l.x1, l.x2), Math.max(l.x1, l.x2)]).sort((a, b) => a[0] - b[0]);
          const used = new Set(); g.forEach(([a, b]) => { const c = r.v.filter(x => x > a && x < b); if (c.length !== 4) ok = false; c.forEach(x => used.add(x)); });
          const ones = r.v.filter(x => !used.has(x)); if (used.size !== 4 * g.length) ok = false;
          if (g.length && ones.some(x => x < g[g.length - 1][1])) ok = false;   // the single marks come after the gates
          r.gates = g.length; r.ones = ones.length; r.n = 5 * g.length + ones.length; r.g = g; r.x0 = r.v[0];
        }
        if (!ok || dg.filter(l => !rows.some(r => Math.abs((l.y1 + l.y2) / 2 - r.y) < 10)).length) return null;
        // a table: the row name is the text in the first column at the height of the marks
        const names = rows.map(r => { const c = texts.filter(t => Math.abs(t.y - 8 - r.y) < 16 && t.x < r.x0); return c.length === 1 ? c[0].s : null; });
        if (rows.length > 1 && names.some(n => !n)) return null;
        if (rows.length === 1 && names[0] == null && texts.length) return null;
        found.push({ kind: 'tally', rows: rows.map((r, i) => ({ lab: names[i], n: r.n, gates: r.gates, ones: r.ones })) });
        continue;
      }
      if (dk.some(l => !(Math.hypot(l.x2 - l.x1, l.y2 - l.y1) > 150 && (Math.abs(l.x1 - l.x2) < .5 || Math.abs(l.y1 - l.y2) < .5)))) continue;   // only axes may be drawn
      // a block diagram: shaded blocks of one size in columns, empty blocks above them, the name under each column
      const bl = rects.filter(r => r.w >= 30 && r.h >= 14 && r.h <= 40 && r.w > r.h);
      const head = rects.filter(r => r.f === '#dcebfa');
      if (bl.length >= 6 && !head.length && !texts.some(t => /^Key/.test(t.s))) {
        const h0 = bl[0].h, w0 = bl[0].w; if (bl.some(r => Math.abs(r.h - h0) > .5 || Math.abs(r.w - w0) > .5)) return null;
        const cols = [...new Set(bl.map(r => Math.round(r.x)))].sort((a, b) => a - b);
        const out = [];
        for (const x of cols) { const c = bl.filter(r => Math.abs(r.x - x) < 1).sort((a, b) => b.y - a.y);
          const shaded = c.filter(r => r.f && r.f !== 'white' && r.f !== '#fff' && r.f !== '#ffffff' && r.f !== 'none');
          if (shaded.some((r, i) => r !== c[i])) return null;   // shaded from the bottom, no gaps
          const nm = texts.filter(t => t.y > c[0].y + c[0].h && Math.abs(t.x - (x + w0 / 2)) < w0 / 2);
          if (nm.length !== 1) return null;
          out.push({ lab: nm[0].s, n: shaded.length, col: shaded.length ? shaded[0].f : '#ccc', cap: c.length }); }
        // a scale of numbers left of the blocks: one number at the top of each block (0 at the bottom), else not blocks to count
        const bot = Math.max(...bl.map(r => r.y + r.h));
        if (texts.some(t => /^\d+$/.test(t.s) && !(t.x < cols[0] && Math.abs(bot - +t.s * h0 - (t.y - 8)) < 4))) return null;
        if (texts.some(t => /\d/.test(t.s) && !/^\d+$/.test(t.s))) return null;
        found.push({ kind: 'block', rows: out });
        continue;
      }
      // a pictogram: a table with a header row, a name in the first column, symbols in the second, maybe a key
      if (head.length >= 2) {
        const cells = rects.filter(r => r.f === 'white' && r.op == null && r.st !== 'none' && r.w >= 60);
        const left = Math.min(...cells.map(r => r.x));
        const nameC = cells.filter(r => Math.abs(r.x - left) < 1).sort((a, b) => a.y - b.y);
        const rows = [];
        const syms = [...own(S, 'circle'), ...own(S, 'ellipse'), ...own(S, 'polygon'), ...own(S, 'rect')].map(e => Object.assign({ e, f: low(e, 'fill') }, bbox(S, e) || {}))
          .filter(b => b.w != null && b.w < 50 && b.h < 50 && b.w > 3 && b.f && b.f !== 'none' && b.f !== 'white');
        const keyT = texts.find(t => /^Key:?$/.test(t.s)), keyV = texts.find(t => /^=\s*\d+\s+[a-z]/i.test(t.s));
        let key = null, KW = 0, KH = 0;
        if (keyT || keyV) {
          if (!keyT || !keyV || Math.abs(keyT.y - keyV.y) > 2) return null;
          const m = /^=\s*(\d+)\s+(.+)$/.exec(keyV.s), ks = syms.filter(b => b.y < keyT.y && b.y + b.h > keyT.y - 20 && b.x > keyT.x && b.x < keyV.x);
          if (!m || ks.length !== 1) return null;
          key = { k: +m[1], noun: m[2].trim(), sym: ks[0] }; KW = ks[0].w; KH = ks[0].h;
        }
        for (const nc of nameC) {
          const nm = texts.filter(t => t.x > nc.x && t.x < nc.x + nc.w && t.y > nc.y && t.y < nc.y + nc.h);
          if (nm.length !== 1) return null;
          const rc = cells.find(r => r !== nc && Math.abs(r.y - nc.y) < 1 && Math.abs(r.x - (nc.x + nc.w)) < 2); if (!rc) return null;
          const in_ = syms.filter(b => b.x >= rc.x - 1 && b.x + b.w <= rc.x + rc.w + 1 && b.y >= rc.y - 1 && b.y + b.h <= rc.y + rc.h + 1);
          rows.push({ lab: nm[0].s, s: in_.sort((a, b) => a.x - b.x), y: nc.y, h: nc.h });
        }
        if (rows.length < 2) return null;
        const ss = rows.flatMap(r => r.s); if (!ss.length) return null;
        if (!KW) { KW = Math.max(...ss.map(b => b.w)); KH = Math.max(...ss.map(b => b.h)); }
        let bad = false;
        rows.forEach(r => { r.full = 0; r.half = 0;
          r.s.forEach((b, i) => { if (Math.abs(b.h - KH) > 2) bad = true;
            if (Math.abs(b.w - KW) <= 2) { if (r.half) bad = true; r.full++; }
            else if (Math.abs(b.w - KW / 2) <= 2 && i === r.s.length - 1) r.half++;
            else bad = true; }); });
        if (bad) return null;
        const sh = ss.find(b => Math.abs(b.w - KW) <= 2) || key.sym, tg = sh.e.tagName.toLowerCase(), np = tg === 'polygon' ? String(sh.e.getAttribute('points')).trim().split(/[\s,]+/).length / 2 : 0;
        const shape = tg === 'circle' ? 'circle' : tg === 'rect' ? 'square' : np === 10 || np === 11 ? 'star' : np === 3 || np === 4 && /^(\S+)[\s,]+(\S+)\s.*\s\1[\s,]+\2$/.test(String(sh.e.getAttribute('points')).trim()) ? 'triangle' : null;
        const so = off(S, sh.e) || [0, 0], mark = { html: sh.e.outerHTML.replace(/\sdata-[a-z-]+="[^"]*"/g, ''), x: sh.x - so[0], y: sh.y - so[1], w: sh.w, h: sh.h };
        found.push({ kind: 'picto', key, shape, mark, col: sh.f, rows: rows.map(r => ({ lab: r.lab, full: r.full, half: r.half })), head: (texts.find(t => t.fs && head[1] && t.x > head[1].x && t.x < head[1].x + head[1].w && t.y > head[1].y && t.y < head[1].y + head[1].h) || {}).s || '' });
      }
    }
    return found.length === 1 ? found[0] : null;
  }
  const PT_SYM = { circle: 'circle', square: 'square', star: 'star', triangle: 'triangle' };
  const ptS = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  // a row of symbols (full, then one half) at x, y; o.cube: a cube tower of k on each symbol
  let ptId = 0;
  function ptSyms(x, y, r, shape, col, o) {
    o = o || {}; let s = '';
    const one = (cx, half) => { if (o.mark) { const M = o.mark, sc = 32 / Math.max(M.w, M.h), id = `ptH${++ptId}`;
        const g = `<g transform="translate(${(cx - (M.x + M.w / 2) * sc).toFixed(2)},${(y - (M.y + M.h / 2) * sc).toFixed(2)}) scale(${sc.toFixed(4)})">${M.html}</g>`;
        return half ? `<clipPath id="${id}"><rect x="${cx - 18}" y="${y - 18}" width="18" height="36"/></clipPath><g clip-path="url(#${id})">${g}</g>` : g; } const clip = half ? `<clipPath id="ptH${Math.round(cx)}_${Math.round(y)}"><rect x="${cx - 17}" y="${y - 17}" width="17" height="34"/></clipPath>` : '';
      const cp = half ? ` clip-path="url(#ptH${Math.round(cx)}_${Math.round(y)})"` : '';
      if (shape === 'square') return clip + `<rect x="${cx - 16}" y="${y - 16}" width="32" height="32" fill="${col}" stroke="${INK}" stroke-width="2"${cp}/>`;
      if (shape === 'star') { const p = []; for (let i = 0; i < 10; i++) { const a = Math.PI / 5 * i - Math.PI / 2, rr = i % 2 ? 8 : 18; p.push(`${(cx + rr * Math.cos(a)).toFixed(1)},${(y + 1 + rr * Math.sin(a)).toFixed(1)}`); }
        return clip + `<polygon points="${p.join(' ')}" fill="${col}" stroke="${INK}" stroke-width="2"${cp}/>`; }
      return clip + `<circle cx="${cx}" cy="${y}" r="16" fill="${col}" stroke="${INK}" stroke-width="2"${cp}/>`; };
    for (let i = 0; i < r.full + r.half; i++) { const cx = x + 22 + i * 44, half = i >= r.full; s += one(cx, half);
      if (o.cube && o.k) { const kk = half ? o.k / 2 : o.k, ch = Math.min(6, 60 / o.k); for (let q = 0; q < kk; q++) s += `<rect x="${cx - (half ? 14 : 6)}" y="${y - 20 - (q + 1) * ch}" width="12" height="${ch}" fill="#FFE08A" stroke="${GOLD}" stroke-width="1"/>`; }
      if (o.ctr) s += `<circle cx="${cx}" cy="${y}" r="9" fill="#FFE08A" stroke="${GOLD}" stroke-width="2.5"/>`; }
    return s;
  }
  // the pictogram drawn again: o.ring: row names ringed in gold; o.val: {name: value} written in a box right of the row;
  // o.key: ring the key; o.cube / o.ctr: cube towers or counters on the symbols of the ringed rows
  function ptPicto(C, o) {
    o = o || {}; const ring = new Set(o.ring || []), shape = C.shape || (C.key && /star/.test(C.key.noun) ? 'star' : 'circle');
    const NW = Math.max(110, ...C.rows.map(r => r.lab.length * 14 + 24)), maxS = Math.max(...C.rows.map(r => r.full + r.half), 3);
    const kk = C.key ? C.key.k : 1, tallH = o.cube ? Math.min(6, 60 / kk) * kk + 16 : 0, RHs = C.rows.map(r => 56 + (ring.has(r.lab) ? tallH : 0)), Ys = RHs.map((h, i) => RHs.slice(0, i).reduce((a, b) => a + b, 0));
    const keyW = C.key ? 150 + (`= ${C.key.k} ${C.key.noun}`).length * 13 : 0, top = C.key ? 62 : 12, SW = 44 * maxS + 20, VW = o.val ? 80 : 10, W = Math.max(NW + SW + VW + 20, keyW + 16);
    let s = '';
    if (C.key) { s += txt(14, 32, 'Key:', { size: 24, anchor: 'start' }) + ptSyms(76, 30, { full: 1, half: 0 }, shape, C.col, { mark: C.mark }) + txt(130, 32, `= ${C.key.k} ${C.key.noun}`, { size: 24, anchor: 'start' });
      if (o.key) s += `<rect x="6" y="6" width="${keyW}" height="50" rx="10" fill="none" stroke="${GOLD}" stroke-width="4"/>`; }
    C.rows.forEach((r, i) => { const RH = RHs[i], y = top + Ys[i], on = ring.has(r.lab), cy = y + RH - 28;
      s += `<rect x="10" y="${y}" width="${NW}" height="${RH}" fill="${on ? '#FFF4CC' : '#fff'}" stroke="${INK}" stroke-width="2"/><rect x="${10 + NW}" y="${y}" width="${SW}" height="${RH}" fill="${on ? '#FFF4CC' : '#fff'}" stroke="${INK}" stroke-width="2"/>`;
      s += txt(10 + NW / 2, cy + 1, r.lab, { size: 22 }) + ptSyms(10 + NW + 4, cy, r, shape, C.col, on ? { cube: o.cube, k: C.key ? C.key.k : 1, ctr: o.ctr, mark: C.mark } : { mark: C.mark });
      if (o.val && o.val[r.lab] != null) s += box(10 + NW + SW + 44, cy, o.val[r.lab], o.vcol && o.vcol[r.lab] || INK, 24); });
    C.rows.forEach((r, i) => { if (ring.has(r.lab)) s += `<rect x="6" y="${top + Ys[i] - 4}" width="${NW + SW + 8}" height="${RHs[i] + 8}" rx="8" fill="none" stroke="${GOLD}" stroke-width="4"/>`; });
    return svg(W, top + RHs.reduce((a, b) => a + b, 0) + 12, s);
  }
  // a block diagram drawn again: o.ring: column names ringed; o.val: values written over the columns
  function ptBlock(C, o) {
    o = o || {}; const ring = new Set(o.ring || []), cap = Math.max(...C.rows.map(r => r.cap)), bh = 24, cw = Math.max(80, ...C.rows.map(r => r.lab.length * 12 + 16)), top = o.val ? 50 : 16;
    let s = '';
    C.rows.forEach((r, i) => { const x = 20 + i * cw;
      for (let q = 0; q < cap; q++) { const sh = q < r.n; s += `<rect x="${x + 6}" y="${top + (cap - q - 1) * bh}" width="${cw - 12}" height="${bh}" fill="${sh ? r.col : '#fff'}" stroke="${sh ? INK : '#bbb'}" stroke-width="${sh ? 1.6 : 1.2}"/>`; }
      s += txt(x + cw / 2, top + cap * bh + 22, r.lab, { size: 20 });
      if (ring.has(r.lab)) s += `<rect x="${x + 1}" y="${top - 5}" width="${cw - 2}" height="${cap * bh + 44}" rx="8" fill="none" stroke="${GOLD}" stroke-width="4"/>`;
      if (o.val && o.val[r.lab] != null) s += box(x + cw / 2, 24, o.val[r.lab], o.vcol && o.vcol[r.lab] || INK, 22); });
    return svg(40 + C.rows.length * cw, top + cap * bh + 50, s);
  }
  // tally marks drawn again (sticks for Make it): one row per line; gates ringed in gold with "5" under each when o.five
  function ptTally(C, o) {
    o = o || {}; const NW = C.rows.some(r => r.lab) ? Math.max(90, ...C.rows.map(r => String(r.lab).length * 13 + 20)) : 10, RH = o.five ? 92 : 70;
    const maxW = Math.max(...C.rows.map(r => r.gates * 70 + r.ones * 16), 60), W = NW + maxW + 40; let s = '';
    const col = o.stick ? '#B5651D' : INK, sw = o.stick ? 6 : 3.4;
    C.rows.forEach((r, i) => { const y = 12 + i * RH; let x = NW + 20;
      if (r.lab) s += txt(NW / 2 + 4, y + 26, r.lab, { size: 22 });
      for (let g = 0; g < r.gates; g++) { for (let q = 0; q < 4; q++) s += `<line x1="${x + 6 + q * 13}" x2="${x + 6 + q * 13}" y1="${y + 4}" y2="${y + 50}" stroke="${col}" stroke-width="${sw}" stroke-linecap="round"/>`;
        s += `<line x1="${x}" x2="${x + 52}" y1="${y + 42}" y2="${y + 12}" stroke="${col}" stroke-width="${sw}" stroke-linecap="round"/>`;
        if (o.five) s += `<rect x="${x - 6}" y="${y}" width="64" height="56" rx="8" fill="none" stroke="${GOLD}" stroke-width="3.5"/>` + txt(x + 26, y + 74, '5', { size: 20, fill: GOLD });
        x += 70; }
      for (let q = 0; q < r.ones; q++) { s += `<line x1="${x + 6}" x2="${x + 6}" y1="${y + 4}" y2="${y + 50}" stroke="${col}" stroke-width="${sw}" stroke-linecap="round"/>`; if (o.five) s += txt(x + 6, y + 74, '1', { size: 18, fill: BLUE }); x += 16; } });
    return svg(W, 12 + C.rows.length * RH, s);
  }
  // a line plot drawn again: o.ring: tick values ringed in gold; o.cube: cubes for Xs; o.val: {value: count} over a column
  function ptPlot(C, o) {
    o = o || {}; const ring = new Set(o.ring || []), n = C.ticks.length, sp = Math.max(52, Math.min(80, 560 / n)), x0 = 40, mx = Math.max(...C.ticks.map(t => t.n), 1);
    const Y = 40 + mx * 30 + (o.val ? 40 : 0); let s = `<line x1="${x0 - 20}" x2="${x0 + (n - 1) * sp + 20}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    C.ticks.forEach((t, i) => { const x = x0 + i * sp, on = ring.has(t.v);
      s += `<line x1="${x}" x2="${x}" y1="${Y - 9}" y2="${Y + 9}" stroke="${INK}" stroke-width="2.4"/>`;
      const lab = t.v != null ? String(t.v) : t.lab.length === 3 ? `${t.lab[0]} ${t.lab[1]}/${t.lab[2]}` : t.lab.length === 2 ? `${t.lab[0]}/${t.lab[1]}` : '';
      if (on) s += `<rect x="${x - 22}" y="${Y + 14}" width="44" height="34" rx="8" fill="#FFE08A" stroke="${GOLD}" stroke-width="3"/>`;
      s += txt(x, Y + 32, lab, { size: lab.length > 3 ? 15 : 21 });
      for (let q = 0; q < t.n; q++) s += o.cube ? `<rect x="${x - 12}" y="${Y - 6 - (q + 1) * 26}" width="24" height="24" fill="#E8F0FB" stroke="${BLUE}" stroke-width="2"/>` : txt(x, Y - 18 - q * 28, 'X', { size: 24, fill: '#2a5db0' });
      if (on && t.n) s += `<rect x="${x - 20}" y="${Y - 10 - t.n * 28}" width="40" height="${t.n * 28 + 4}" rx="8" fill="none" stroke="${GOLD}" stroke-width="3.5"/>`;
      if (o.val && o.val[t.v] != null) s += box(x, 26, o.val[t.v], o.vcol && o.vcol[t.v] || INK, 22); });
    return svg(x0 + (n - 1) * sp + 44, Y + 56, s);
  }
  T.push({ id: 'pictogram-tally', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^G[1-5]$/.test(G) || !ctx.el) return null;
    let w = cmdWords(ctx.el) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Data|Tally|Pictograms?|Charts?)(?=[A-Z★])/, '').replace(/^[^\w]*★*\s*/, '').replace(/\s+([.,?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/\b(True|False|Circle|Explain|Which|Draw|Shade|Colou?r|Complete|Make a|Show|Choose)\b/.test(w) || /\bsays?\b|\bright\b|better|best|\b1\.|\//i.test(w)) return null;
    const ret = (kind, make, see) => quick ? { type: 'pictogram-tally', kind, make: [], see: [see[0]] } : { type: 'pictogram-tally', kind, make, see };
    const plural = (n, nn) => n === 1 ? nn.replace(/ren$/, '').replace(/s$/, '') : nn;
    // the keys with no chart: "1 circle = 5. How many circles show 15?", "5 squares show 50 children. Write the key."
    let m = /^(?:In a (?:picture graph|pictogram), )?1 (circle|square|star|triangle) (?:=|stands for) (\d+)(?: ([a-z]+(?: [a-z]+)?))?\. (?:([A-Z][a-z]+) has (\d+)(?: \3)?\. )?How many \1s (?:show|do you draw for|does \4 need(?: to show)?)(?: (\d+))?(?: \3)?\?(?: \1s)?$/.exec(w);
    if (m) {
      const sym = m[1], k = +m[2], nn = m[3] || '', N = +(m[6] || m[5]); if (!N || k < 2 || N % k || N / k > 12 || (m[4] && m[6])) return null;
      const tower = k === 10 ? 'ten rod' : `tower of ${k} cubes`;
      return ret('key-count', [{ text: `Count out ${N} cubes. Make them into ${k === 10 ? 'ten rods' : `towers of ${k}`}.` }, { text: `Each ${tower} is 1 ${sym}. Count the ${k === 10 ? 'rods' : 'towers'}.` }],
        [{ text: `The key says 1 ${sym} = ${k}${nn ? ' ' + nn : ''}. Count in ${k}s up to ${N}.` }, { text: `Draw 1 ${sym} for each ${k} you say.` }, { text: `So write how many ${sym}s.` }]);
    }
    m = /^(?:([A-Z][a-z]+) drew )?(\d+) (circle|square|star|triangle)s (?:show|for) (\d+) ([a-z]+(?: [a-z]+)?)\. Write the key\.(?: 1 \3 = \5)?$/.exec(w);
    if (m) {
      const n = +m[2], sym = m[3], N = +m[4], nn = m[5]; if (n < 2 || N % n || N / n < 2) return null;
      return ret('key-find', [{ text: `Count out ${N} cubes. Share them into ${n} equal groups, 1 group for each ${sym}.` }, { text: 'Count the cubes in 1 group.' }],
        [{ text: `${n} ${sym}s show ${N} ${nn}. Each ${sym} shows the same number.` }, { text: `Share ${N} into ${n} equal groups: ${N} ÷ ${n}.` }, { text: `So write the key: 1 ${sym} = the number in 1 group.` }]);
    }
    const C = ptRead(ctx.el); if (!C) return null;
    // the question: the first sentence asks; a title before it ("Pencil lengths.") and the answer words after it are allowed
    const sents = w.match(/[^.?]+[.?]?/g).map(s => s.trim()).filter(Boolean);
    const qi = sents.findIndex(s => /^(Find|How many|Count)\b/.test(s)); if (qi < 0) return null;
    const q = sents[qi], before = sents.slice(0, qi), after = sents.slice(qi + 1);
    if (before.some(s => !/^[A-Z][a-z]+(?: [a-z]+)? (lengths|heights)\.$/.test(s))) return null;
    let numSent = false;
    for (const s of after) { if (/^Write the number sentence\.$/.test(s)) numSent = true; else if (!/^(Write the (number|totals|number of [a-z]+)\.|(?:[a-z]+ ?){1,2})$/.test(s)) return null; }
    const ql = q.toLowerCase();
    // tally marks
    if (C.kind === 'tally') {
      if (!/^Count the tally marks\.$/.test(q)) return null;
      const many = C.rows.length > 1; if (many && !/Write the totals/.test(w)) return null;
      if (!many && C.rows[0].lab) return null;
      const r0 = C.rows[0], gw = r => r.gates ? `${ptS(r.gates, 'gate')}${r.ones ? ` and ${ptS(r.ones, 'single mark')}` : ''}` : r.ones ? ptS(r.ones, 'single mark') : 'no marks', cap = x => x[0].toUpperCase() + x.slice(1);
      const make = [{ text: `Lay out craft sticks like the tally: 1 stick for each mark. 4 sticks stand up and the 5th lies across them. That is a gate of 5.`, pic: () => ptTally(C, { stick: true }) },
        { text: 'Count the gates in 5s. Then count on the single sticks in 1s.' }];
      if (!many) {
        if (!r0.gates) return ret('tally', [{ text: 'Lay out 1 craft stick for each tally mark.', pic: () => ptTally(C, { stick: true }) }, { text: 'Touch each stick and count.' }],
          [{ text: 'There is no gate yet: every mark is a single mark. Count them in 1s.', pic: () => ptTally(C, { five: true }) }, { text: 'So write how many tally marks.' }]);
        const cnt = r0.ones ? `Count the gates in 5s. Then count on ${r0.ones} in 1s.` : 'Count the gates in 5s.';
        return ret('tally', make, [{ text: `Each gate is 5 marks: 4 marks and 1 across. There ${r0.gates === 1 ? 'is' : 'are'} ${gw(r0)}.`, pic: () => ptTally(C, { five: true }) },
          { text: cnt }, { text: 'So write how many tally marks.' }]);
      }
      return ret('tally', make, [{ text: `Each gate is 5 marks: 4 marks and 1 across. ${C.rows.map(r => `${cap(r.lab)}: ${gw(r)}.`).join(' ')}`, pic: () => ptTally(C, { five: true }) },
        { text: 'For each row, count the gates in 5s. Then count on the single marks in 1s.' }, { text: 'So write the total for each row.' }]);
    }
    // a line plot
    if (C.kind === 'plot') {
      const unit = C.unit || 'inches', ws = Math.max(...C.ticks.map(t => t.n));
      const mk = [{ text: 'Draw the number line on a paper strip. Put 1 cube above its number for each X, in a stack.', pic: () => ptPlot(C, { cube: true }) }];
      const tick = v => C.ticks.find(t => t.v === v);
      if ((m = /^(?:Count the|Find how many) ((?!that )[a-z]+(?: (?!that )[a-z]+)?) (?:that )?are (\d+) (inch|inches|cm|feet|foot) long\.$/.exec(q))) {
        const v = +m[2], T0 = tick(v); if (!T0) return null;
        return ret('plot-count', mk.concat([{ text: `Find the stack above ${v}. Touch each cube and count.` }]),
          [{ text: `Each X is 1 of the ${m[1]}. Find ${v} on the number line.`, pic: () => ptPlot(C, { ring: [v] }) }, { text: `Touch each X above ${v} and count.` }, { text: `So write how many ${m[1]} are ${v} ${v === 1 ? m[3].replace(/inches/, 'inch').replace(/feet/, 'foot') : m[3]} long.` }]);
      }
      if ((m = /^Count (?:the ([a-z]+) that are|how many ([a-z]+) are) longer than (\d+) (inch|inches)\.$/.exec(q))) {
        const v = +m[3], nn = m[1] || m[2], vs = C.ticks.filter(t => t.v != null && t.v > v && t.n).map(t => t.v);
        if (!tick(v) || C.ticks.some(t => t.v == null) || vs.length < 2) return null;
        const val = {}; vs.forEach(x => { val[x] = tick(x).n; });
        return ret('plot-count', mk.concat([{ text: `Find the stacks to the right of ${v}. Count all their cubes.` }]),
          [{ text: `Longer than ${v} ${m[4]} means the numbers to the right of ${v}: ${cmdList(vs.map(String))}.`, pic: () => ptPlot(C, { ring: vs }) },
            { text: `Count the Xs above each one: ${cmdList(vs.map(x => `${x} has ${val[x]}`))}.`, pic: () => ptPlot(C, { ring: vs, val }) },
            { text: `So add ${vs.map(x => val[x]).join(' + ')} and write how many ${nn}.` }]);
      }
      if ((m = /^Count all the (?:([a-z]+)|X's|Xs)\.$/.exec(q))) {
        const nn = m[1] || (/number of ([a-z]+)/.exec(w) || [])[1] || 'Xs', vs = C.ticks.filter(t => t.n).map(t => t.v); if (vs.some(v => v == null) || vs.length < 2) return null;
        const val = {}; vs.forEach(x => { val[x] = tick(x).n; });
        return ret('plot-count', mk.concat([{ text: 'Count all the cubes, stack by stack.' }]),
          [{ text: `Each X is 1 of the ${nn}. Count the Xs above each number: ${cmdList(vs.map(x => `${x} has ${val[x]}`))}.`, pic: () => ptPlot(C, { val }) },
            { text: `So add ${vs.map(x => val[x]).join(' + ')} and write how many ${nn}.` }]);
      }
      if ((m = /^Find how many more ([a-z]+) are (\d+) (?:inch|inches) than (\d+) (?:inch|inches)\.$/.exec(q))) {
        const a = +m[2], b = +m[3], A0 = tick(a), B0 = tick(b); if (!A0 || !B0 || A0.n <= B0.n) return null;
        const val = { [a]: A0.n, [b]: B0.n }, vcol = { [a]: RED, [b]: BLUE };
        return ret('plot-more', mk.concat([{ text: `Put the stack above ${a} next to the stack above ${b}. Count the extra cubes.` }]),
          [{ text: `Find ${a} and ${b} on the number line.`, pic: () => ptPlot(C, { ring: [a, b] }) },
            { text: `Count the Xs: ${a} has ${A0.n} and ${b} has ${B0.n}.`, pic: () => ptPlot(C, { ring: [a, b], val, vcol }) },
            { text: `So subtract ${A0.n} − ${B0.n} and write how many more.` }]);
      }
      if (/^Find the (?:length with the most Xs|most common length)\.$/.test(q)) {
        if (C.ticks.filter(t => t.n === ws).length !== 1) return null;
        const tt = C.ticks.find(t => t.n === ws); if (tt.v == null) return null;
        return ret('plot-most', mk.concat([{ text: 'Find the tallest stack of cubes.' }]),
          [{ text: 'Each X is 1 thing. Look at the stacks of Xs.', pic: () => ptPlot(C, {}) }, { text: 'Find the tallest stack. Look at the number under it.' }, { text: `So write that length in ${unit}.` }]);
      }
      return null;
    }
    // a pictogram or a block diagram: the rows the question names
    const k = C.kind === 'picto' ? (C.key ? C.key.k : 1) : 1;
    if (C.kind === 'picto' && !C.key && C.rows.some(r => r.half)) return null;
    if (C.rows.some(r => r.half && k % 2)) return null;
    const val = r => C.kind === 'block' ? r.n : r.full * k + r.half * k / 2;
    if (!/^(?:Find )?how many\b/i.test(q)) return null;
    const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const hits = C.rows.map(r => ({ r, i: ql.search(new RegExp(`(?:^|[^a-z])${esc(r.lab.toLowerCase())}(?![a-z])`)) })).filter(h => h.i >= 0).sort((a, b) => a.i - b.i);
    const names = new Set(C.rows.map(r => r.lab.toLowerCase())); if (names.size !== C.rows.length) return null;
    const isMore = /\b(more|fewer)\b.*\bthan\b/.test(ql), allWord = /altogether|in total|in all|in the class|\bvoted\b(?! for)|there are in all/.test(ql);
    const thing = C.kind === 'block' ? 'column' : 'row', Thing = thing[0].toUpperCase() + thing.slice(1), sym = C.kind === 'block' ? 'block' : C.shape || 'symbol';
    const keyTxt = C.kind === 'block' ? 'Each shaded block is 1.' : k === 1 ? `The key: 1 ${sym} = ${C.key ? `1 ${C.key.noun}` : '1'}.` : `The key: 1 ${sym} = ${k}${C.rows.some(r => r.half) ? `, so half a ${sym} = ${k / 2}` : ''}.`;
    const pic = o => () => C.kind === 'block' ? ptBlock(C, o) : ptPicto(C, Object.assign({ key: o.ring && o.ring.length && !o.val }, o));
    const howRead = r => C.kind === 'block' ? `Count the shaded blocks in the ${r.lab} column.`
      : k === 1 ? `Count the ${sym}s in the ${r.lab} row, 1 for each ${sym}.`
      : `The ${r.lab} row has ${ptS(r.full, 'whole ' + sym)}${r.half ? ` and half a ${sym}` : ''}. Count in ${k}s, 1 count for each whole ${sym}.${r.half ? ` Then add ${k / 2} for the half.` : ''}`;
    const inR = rs => rs.length === C.rows.length && rs.length > 2 ? `in every ${thing}` : `in the ${cmdList(rs.map(r => r.lab))} ${thing}${rs.length > 1 ? 's' : ''}`;
    const mkOn = rs => C.kind === 'block' ? [{ text: `Build a cube tower for ${rs.length === C.rows.length && rs.length > 2 ? 'every column' : `the ${cmdList(rs.map(r => r.lab))} column${rs.length > 1 ? 's' : ''}`}: 1 cube for each shaded block.`, pic: pic({ ring: rs.map(r => r.lab) }) }]
      : k === 1 ? [{ text: `Put a counter on each ${sym} ${inR(rs)}.`, pic: pic({ ring: rs.map(r => r.lab), ctr: true }) }]
      : [{ text: `Each ${sym} stands for ${k}. Put a ${k === 10 ? 'ten rod' : `tower of ${k} cubes`} on each whole ${sym}${rs.some(r => r.half) ? ` and ${ptS(k / 2, 'cube')} on each half` : ''} ${inR(rs)}.`, pic: pic({ ring: rs.map(r => r.lab), cube: true }) }];
    const soQ = q.replace(/^(?:Find )?how many/i, 'how many').replace(/[.?]$/, '');
    if (isMore) {
      if (hits.length !== 2) return null;
      const fewer = /\bfewer\b/.test(ql), [a, b] = hits.map(h => h.r), va = val(a), vb = val(b);
      if (fewer ? va >= vb : va <= vb) return null;
      const big = fewer ? b : a, sm = fewer ? a : b, vv = { [a.lab]: va, [b.lab]: vb }, vcol = { [big.lab]: RED, [sm.lab]: BLUE };
      return ret('more', mkOn([a, b]).concat([{ text: `Count each ${C.kind === 'block' ? 'tower' : k === 1 ? 'row of counters' : 'set of cubes'}. Take away the smaller number from the bigger one.` }]),
        [{ text: `Find the ${a.lab} ${thing} and the ${b.lab} ${thing}. ${keyTxt}`, pic: pic({ ring: [a.lab, b.lab] }) },
          { text: `${a.lab[0].toUpperCase() + a.lab.slice(1)} is ${va} and ${b.lab} is ${vb}.`, pic: pic({ ring: [a.lab, b.lab], val: vv, vcol }) },
          { text: `So subtract ${val(big)} − ${val(sm)} and write how many ${fewer ? 'fewer' : 'more'}.` }]);
    }
    if (hits.length >= 2 || (allWord && !hits.length)) {
      if (hits.length >= 2 && !/\bor\b|\band\b/.test(ql)) return null;
      if (hits.length >= 2 && /how many [a-z ]*\band how many\b/.test(ql)) return null;
      const rs = hits.length ? hits.map(h => h.r) : C.rows, vv = {}; rs.forEach(r => { vv[r.lab] = val(r); });
      if (rs.length < 2) return null;
      const all = rs.length === C.rows.length;
      return ret('total', mkOn(rs).concat([{ text: `Count all the ${C.kind === 'block' || k > 1 ? 'cubes' : 'counters'} together.` }]),
        [{ text: `${all ? `Look at every ${thing}.` : `Find the ${cmdList(rs.map(r => r.lab))} ${thing}s.`} ${keyTxt}`, pic: pic({ ring: rs.map(r => r.lab) }) },
          { text: `Find the number for each ${thing}: ${cmdList(rs.map(r => `${r.lab} ${vv[r.lab]}`))}.`, pic: pic({ ring: rs.map(r => r.lab), val: vv }) },
          { text: `So add ${rs.map(r => vv[r.lab]).join(' + ')} and write the ${numSent ? 'number sentence' : 'total'}.` }]);
    }
    if (hits.length !== 1 || allWord || /\b(and|or)\b/.test(ql)) return null;
    const r = hits[0].r;
    return ret('read', mkOn([r]).concat([{ text: C.kind === 'block' ? 'Count the cubes.' : k === 1 ? 'Count the counters.' : `Count the cubes in ${k}s, 1 count for each ${k === 10 ? 'rod' : 'tower'}.` }]),
      [{ text: `Find the ${r.lab} ${thing}. ${keyTxt}`, pic: pic({ ring: [r.lab] }) }, { text: howRead(r) }, { text: `So write ${soQ}.` }]);
  } });

  /* ---------------------------------------------------------------- identify-angles: identify, compare and classify angles; turns (G2-G5)
     What it reads: degree facts (a right angle, a straight line, a quarter, half, three-quarter or full turn), quarter turns
     that make a turn, "faces N, makes a quarter turn clockwise: which way now?", the minute hand from 12 to 3, 6 or 9,
     2 turns added, the size and the direction of a turn in the card's own dial (gray start arrow, red end arrow, blue path),
     acute / right / obtuse / reflex for one angle in the card's own picture (Warm-up and Check, no word chips), estimate an
     angle, a reflex angle from the small angle, sort angles by their degrees, right angles in a rectangle, compare an acute
     and an obtuse angle. Left out: Circle / Which / choose, True or False, says, Explain, Draw, order, Measure, Yes or No.
     Make it: a paper corner (a sheet folded twice), a paper circle folded into 4 quarters, N E S W cards on the floor.
     See it: the angle with an arc and a gold paper corner, the dial with the 4 quarters, the clock face.
     No step names the answer (the direction, the size of the turn, the name of the angle, the degrees) before the So line. */
  const IA_DIRS = ['north', 'east', 'south', 'west'], IA_LET = ['N', 'E', 'S', 'W'];
  const IA_Q = { quarter: 1, half: 2, 'three-quarter': 3, full: 4 };
  const iaDir = s => { const k = IA_LET.indexOf(s); return k >= 0 ? k : IA_DIRS.indexOf(String(s).toLowerCase()); };
  const iaS = n => n === 1 ? '' : 's';
  // the card's one angle: 2 lines from one point and one arc between them -> {V, a, b, th (small angle), deg (the marked angle)}
  function iaAngle(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer, .cpa-chips')));
    if (svgs.length !== 1) return null;
    const S = svgs[0];
    if (S.querySelector('svg, text, polygon, polyline, rect, ellipse, image, foreignObject, [transform]')) return null;
    const A = (e, k) => parseFloat(e.getAttribute(k));
    const ls = [...S.querySelectorAll('line')].map(e => ({ p: [A(e, 'x1'), A(e, 'y1')], q: [A(e, 'x2'), A(e, 'y2')], dash: e.hasAttribute('stroke-dasharray') }));
    if (ls.length !== 2 || ls.some(l => l.dash || [...l.p, ...l.q].some(isNaN) || maD(l.p, l.q) < 34)) return null;
    let V = null, a = null, b = null;
    for (const x of [ls[0].p, ls[0].q]) for (const y of [ls[1].p, ls[1].q]) if (maD(x, y) < 2.5) { V = x; a = x === ls[0].p ? ls[0].q : ls[0].p; b = y === ls[1].p ? ls[1].q : ls[1].p; }
    if (!V) return null;
    for (const c of S.querySelectorAll('circle')) if (!(A(c, 'r') <= 10) || maD([A(c, 'cx'), A(c, 'cy')], V) > 3) return null;   // only the dot on the vertex
    const ps = [...S.querySelectorAll('path')]; if (ps.length !== 1) return null;
    const m = /^M\s*([-\d.]+)[\s,]+([-\d.]+)\s*A\s*([\d.]+)[\s,]+([\d.]+)[\s,]+([-\d.]+)[\s,]+([01])[\s,]+([01])[\s,]+([-\d.]+)[\s,]+([-\d.]+)\s*$/.exec(String(ps[0].getAttribute('d') || '').trim());
    if (!m) return null;
    const p0 = [+m[1], +m[2]], p1 = [+m[8], +m[9]], r = +m[3], large = +m[6];
    if (Math.abs(maD(p0, V) - r) > 2.5 || Math.abs(maD(p1, V) - r) > 2.5) return null;
    const aa = maA(a[0] - V[0], a[1] - V[1]), ab = maA(b[0] - V[0], b[1] - V[1]), e0 = maA(p0[0] - V[0], p0[1] - V[1]), e1 = maA(p1[0] - V[0], p1[1] - V[1]);
    if (!((maNear(e0, aa, 3) && maNear(e1, ab, 3)) || (maNear(e0, ab, 3) && maNear(e1, aa, 3)))) return null;   // the arc runs from arm to arm
    let th = maM(ab - aa); if (th > 180) th = 360 - th;
    if (th < 5 || th > 175) return null;
    return { V, a, b, aa, ab, th, deg: large ? 360 - th : th };
  }
  // the angle again, the marked angle with a purple arc; o.corner: a gold paper corner on the flatter arm; o.line: that arm
  // made into a straight line; o.labels: 90° in the corner, 180° on the line; o.lab: a letter under the vertex
  function iaAngleBody(R, o) {
    o = o || {};
    const dh = a => Math.min(maM(a), maM(180 - a), maM(a - 180), 360 - maM(a));   // how far from flat
    const [base, other] = dh(R.aa) <= dh(R.ab) ? [R.aa, R.ab] : [R.ab, R.aa];
    const dir = maNear(base + R.th, other, 3) ? 1 : -1, md = R.deg > 180 ? -dir : dir;
    const L = Math.min(maD(R.V, R.a), maD(R.V, R.b)), u = (ang, r) => [R.V[0] + r * Math.cos(ang * Math.PI / 180), R.V[1] - r * Math.sin(ang * Math.PI / 180)];
    const CL = L * .52, pts = [R.V, R.a, R.b], ins = [];
    const c1 = u(base, CL), c3 = u(base + md * 90, CL), c2 = [c1[0] + c3[0] - R.V[0], c1[1] + c3[1] - R.V[1]];
    if (o.corner) pts.push(c1, c2, c3);
    const lineEnd = u(base + 180, maD(R.V, base === R.aa ? R.a : R.b));
    if (o.line) pts.push(lineEnd);
    const x0 = Math.min(...pts.map(p => p[0])) - 40, x1 = Math.max(...pts.map(p => p[0])) + 40, y0 = Math.min(...pts.map(p => p[1])) - 34, y1 = Math.max(...pts.map(p => p[1])) + 34;
    const k = Math.min(440 / (x1 - x0), 280 / (y1 - y0), 1.8), X = p => [((p[0] - x0) * k).toFixed(1), ((p[1] - y0) * k).toFixed(1)];
    const W = Math.round((x1 - x0) * k), H = Math.round((y1 - y0) * k);
    let s = '';
    if (o.corner) { const P = [R.V, c1, c2, c3].map(X); s += `<path d="M${P[0]}L${P[1]}L${P[2]}L${P[3]}Z" fill="#FFF6DA" stroke="${GOLD}" stroke-width="3.5" stroke-dasharray="8 5"/>`; }
    if (o.line) { const [p, q] = [X(R.V), X(lineEnd)]; s += `<line x1="${p[0]}" y1="${p[1]}" x2="${q[0]}" y2="${q[1]}" stroke="${GOLD}" stroke-width="4" stroke-dasharray="10 6"/>`; }
    const r = Math.min(34, L * .3) , st = md > 0 ? base : base - R.deg, a0 = X(u(st, r)), a1 = X(u(st + R.deg, r));
    s += `<path d="M${a0[0]} ${a0[1]}A${(r * k).toFixed(1)} ${(r * k).toFixed(1)} 0 ${R.deg > 180 ? 1 : 0} 0 ${a1[0]} ${a1[1]}" fill="none" stroke="${SEE}" stroke-width="4"/>`;
    [R.a, R.b].forEach(p => { const [q, v] = [X(p), X(R.V)]; s += `<line x1="${v[0]}" y1="${v[1]}" x2="${q[0]}" y2="${q[1]}" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`; });
    const v = X(R.V); s += `<circle cx="${v[0]}" cy="${v[1]}" r="6" fill="${INK}"/>`;
    if (o.labels) { const lc = X(u(base + md * 45, CL * 1.05)); s += txt(lc[0], lc[1], '90°', { size: 20, fill: '#6E4300' });
      if (o.line) { const le = X(u(base + 180, maD(R.V, base === R.aa ? R.a : R.b) * .75)); s += txt(le[0], (+le[1] + 22).toFixed(1), '180°', { size: 20, fill: '#6E4300' }); } }
    if (o.lab) s += txt(v[0], (+v[1] + 26).toFixed(1), o.lab, { size: 26, w: 800 });
    return { s, W, H };
  }
  const iaAnglePic = (R, o) => { const b = iaAngleBody(R, o); return svg(b.W, b.H, b.s); };
  const iaMk = deg => { const V = [0, 0], t = deg * Math.PI / 180; return { V, a: [150, 0], b: [150 * Math.cos(t), -150 * Math.sin(t)], aa: 0, ab: deg, th: deg, deg }; };
  // a dial: the circle cut into 4 quarters. o.fill: quarters shaded from the top, clockwise; o.labs: a label in each shaded quarter;
  // o.letters: N E S W; o.start / o.end: arrows (0 up, 1 right, 2 down, 3 left), o.startCol; o.hint: +1 clockwise / -1 counterclockwise
  // (a short gold arrow from the start); o.path: the blue path (quarters, signed); o.ring: a letter ringed in gold
  function iaDial(o) {
    o = o || {};
    const cx = 150, cy = 150, R = 100, P = (t, r) => [(cx + r * Math.sin(t * Math.PI / 180)).toFixed(1), (cy - r * Math.cos(t * Math.PI / 180)).toFixed(1)];
    let s = defs + `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#fff" stroke="#9aa3ad" stroke-width="3"/>`;
    for (let i = 0; i < (o.fill || 0); i++) { const a = P(i * 90, R), b = P(i * 90 + 90, R);
      s += `<path d="M${cx} ${cy}L${a[0]} ${a[1]}A${R} ${R} 0 0 1 ${b[0]} ${b[1]}Z" fill="${['#E8F0FB', '#FCE9D2', '#E6F4EA', '#F3E8FB'][i]}" stroke="${BLUE}" stroke-width="2"/>`;
      const m = P(i * 90 + 45, R * .55); if (o.labs) s += txt(m[0], m[1], o.labs[i] || '', { size: 22, fill: BLUE });
      const c1 = P(i * 90, 20), c3 = P(i * 90 + 90, 20), c2 = P(i * 90 + 45, 20 * Math.SQRT2); if (o.marks) s += `<path d="M${c1[0]} ${c1[1]}L${c2[0]} ${c2[1]}L${c3[0]} ${c3[1]}" fill="none" stroke="${INK}" stroke-width="2.4"/>`; }
    s += `<path d="M${cx} ${cy - R}V${cy + R}M${cx - R} ${cy}H${cx + R}" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="7 5"/>`;
    if (o.letters) IA_LET.forEach((L, i) => { const p = P(i * 90, R + 26);
      if (o.ring === i) s += `<circle cx="${p[0]}" cy="${p[1]}" r="20" fill="#FFF6DA" stroke="${GOLD}" stroke-width="3"/>`;
      s += txt(p[0], +p[1] + 1, L, { size: 26, w: 800 }); });
    if (o.path) { const n = Math.abs(o.path) * 90 - 14, sg = Math.sign(o.path), a0 = o.start * 90, pts = [];
      for (let k = 0; k <= 40; k++) pts.push(P(a0 + sg * n * k / 40, R - 12).join(','));
      s += `<polyline points="${pts.join(' ')}" fill="none" stroke="#2f6fd1" stroke-width="5"/>`;
      const e = a0 + sg * (n + 12), tip = P(e, R - 12), b1 = P(e - sg * 9, R - 22), b2 = P(e - sg * 9, R - 2);
      s += `<path d="M${tip[0]} ${tip[1]}L${b1[0]} ${b1[1]}L${b2[0]} ${b2[1]}Z" fill="#2f6fd1"/>`; }
    const arw = (i, fill, stroke) => { const t = i * 90, tip = P(t, R * .82), b = P(t, R * .56), sx = Math.sin((t + 90) * Math.PI / 180), sy = -Math.cos((t + 90) * Math.PI / 180);
      const q = (p, w) => `${(+p[0] + sx * w).toFixed(1)},${(+p[1] + sy * w).toFixed(1)}`;
      return `<polygon points="${q([cx, cy], -8)} ${q(b, -8)} ${q(b, -15)} ${tip.join(',')} ${q(b, 15)} ${q(b, 8)} ${q([cx, cy], 8)}" fill="${fill}" stroke="${stroke}" stroke-width="2.4"/>`; };
    if (o.start != null) s += arw(o.start, o.startCol === 'red' ? RED : '#d9dde2', o.startCol === 'red' ? INK : '#8a929b');
    if (o.end != null) s += arw(o.end, RED, INK);
    if (o.hint) { const a0 = o.start * 90 + o.hint * 8, a1 = o.start * 90 + o.hint * 40, p = P(a0, R + 14), q = P(a1, R + 14);
      s += `<path d="M${p[0]} ${p[1]}A${R + 14} ${R + 14} 0 0 ${o.hint > 0 ? 1 : 0} ${q[0]} ${q[1]}" fill="none" stroke="${GOLD}" stroke-width="5" marker-end="url(#cpaAh)"/>`; }
    s += `<circle cx="${cx}" cy="${cy}" r="6" fill="${INK}"/>`;
    return svg(300, 300, s);
  }
  // a clock face: the minute hand at 12 (gray) and at h (red), the part between shaded
  function iaClock(h) {
    const cx = 140, cy = 140, R = 110, P = (t, r) => [(cx + r * Math.sin(t * Math.PI / 180)).toFixed(1), (cy - r * Math.cos(t * Math.PI / 180)).toFixed(1)];
    let s = `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
    const e = P(h * 30, R - 4); s += `<path d="M${cx} ${cy}L${cx} ${cy - R + 4}A${R - 4} ${R - 4} 0 ${h > 6 ? 1 : 0} 1 ${e[0]} ${e[1]}Z" fill="#FFF6DA" stroke="${GOLD}" stroke-width="2.4"/>`;
    for (let n = 1; n <= 12; n++) { const p = P(n * 30, R - 22); s += txt(p[0], p[1], n, { size: 22, w: n % 3 ? 500 : 800 }); }
    const a = P(0, R - 40), b = P(h * 30, R - 40);
    s += `<line x1="${cx}" y1="${cy}" x2="${a[0]}" y2="${a[1]}" stroke="#8a929b" stroke-width="7" stroke-linecap="round"/><line x1="${cx}" y1="${cy}" x2="${b[0]}" y2="${b[1]}" stroke="${RED}" stroke-width="7" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="7" fill="${INK}"/>`;
    return svg(280, 280, s);
  }
  // turns one after the other from the top, clockwise: parts [{v, lab}]
  function iaTurns(parts) {
    const cx = 150, cy = 150, R = 100, P = (t, r) => [(cx + r * Math.sin(t * Math.PI / 180)).toFixed(1), (cy - r * Math.cos(t * Math.PI / 180)).toFixed(1)];
    let s = `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#fff" stroke="#9aa3ad" stroke-width="3" stroke-dasharray="7 5"/>`, a = 0;
    parts.forEach((x, i) => { const p = P(a, R), q = P(a + x.v, R), col = [BLUE, RED][i % 2];
      s += `<path d="M${cx} ${cy}L${p[0]} ${p[1]}A${R} ${R} 0 ${x.v > 180 ? 1 : 0} 1 ${q[0]} ${q[1]}Z" fill="${['#E8F0FB', '#FDECEC'][i % 2]}" stroke="${col}" stroke-width="3"/>`;
      const m = P(a + x.v / 2, x.v < 50 ? R + 30 : R * .58); s += txt(m[0], m[1], x.lab, { size: 22, fill: col }); a += x.v; });
    s += `<circle cx="${cx}" cy="${cy}" r="6" fill="${INK}"/>`;
    return svg(300, 300, s);
  }
  // the small angle and the reflex angle around one point
  function iaReflex(v) {
    const cx = 150, cy = 150, R = 95, P = (t, r) => [(cx + r * Math.cos(t * Math.PI / 180)).toFixed(1), (cy - r * Math.sin(t * Math.PI / 180)).toFixed(1)];
    const a = P(0, R + 20), b = P(v, R + 20), s1 = P(0, 66), s2 = P(v, 66), r1 = P(0, 84), r2 = P(v, 84), m = P(v / 2, v < 60 ? 100 : 42), n = P(v / 2 + 180, 106);
    let s = `<path d="M${cx} ${cy}L${s1[0]} ${s1[1]}A66 66 0 0 0 ${s2[0]} ${s2[1]}Z" fill="#E8F0FB" stroke="${BLUE}" stroke-width="3"/>`;
    s += `<path d="M${r1[0]} ${r1[1]}A84 84 0 1 1 ${r2[0]} ${r2[1]}" fill="none" stroke="${RED}" stroke-width="4" stroke-dasharray="9 6"/>`;
    s += `<line x1="${cx}" y1="${cy}" x2="${a[0]}" y2="${a[1]}" stroke="${INK}" stroke-width="5" stroke-linecap="round"/><line x1="${cx}" y1="${cy}" x2="${b[0]}" y2="${b[1]}" stroke="${INK}" stroke-width="5" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="6" fill="${INK}"/>`;
    s += txt(m[0], m[1], `${v}°`, { size: 24, fill: BLUE }) + txt(n[0], n[1], '?', { size: 32, w: 800, fill: RED });
    return svg(300, 300, s);
  }
  // the names of angles on a line of degrees from 0° to 360°
  function iaBands() {
    const X = d => 20 + d * 1.5, Y = 70;
    let s = '';
    [[0, 90, '#E8F0FB', BLUE, 'acute'], [90, 180, '#FCE9D2', '#B35C00', 'obtuse'], [180, 360, '#E6F4EA', '#2E7D32', 'reflex']].forEach(([a, b, f, c, n]) => {
      s += `<rect x="${X(a)}" y="${Y - 26}" width="${X(b) - X(a)}" height="52" fill="${f}" stroke="${c}" stroke-width="2.4"/>` + txt((X(a) + X(b)) / 2, Y, n, { size: 22, fill: c }); });
    [0, 90, 180, 360].forEach(d => { s += `<line x1="${X(d)}" x2="${X(d)}" y1="${Y - 34}" y2="${Y + 34}" stroke="${INK}" stroke-width="3"/>` + txt(X(d), Y + 54, `${d}°`, { size: 20 }); });
    s += txt(X(90), Y - 48, 'right', { size: 20, fill: INK }) + txt(X(180), Y - 48, 'straight', { size: 20, fill: INK });
    return svg(X(360) + 30, 150, s);
  }
  // a rectangle with a gold paper corner in one corner
  function iaRect(sq) {
    const w = sq ? 170 : 260, h = 170, x = 40, y = 30;
    return svg(w + 80, h + 60, `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#F7F9FC" stroke="${INK}" stroke-width="4"/><path d="M${x} ${y + h}V${y + h - 56}H${x + 56}V${y + h}Z" fill="#FFF6DA" stroke="${GOLD}" stroke-width="3.5" stroke-dasharray="8 5"/>`);
  }
  // the card's own dial: gray start arrow, red end arrow, blue path around the circle -> {start, end, q (quarters, signed)}
  function iaTurnRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer, .cpa-chips')));
    if (svgs.length !== 1) return null;
    const S = svgs[0]; if (S.querySelector('svg, text, line, path, rect, [transform]')) return null;
    const big = [...S.querySelectorAll('circle')].filter(c => +c.getAttribute('r') > 40); if (big.length !== 1) return null;
    const cx = +big[0].getAttribute('cx'), cy = +big[0].getAttribute('cy'), R = +big[0].getAttribute('r');
    const ang = p => maM(Math.atan2(p[0] - cx, -(p[1] - cy)) * 180 / Math.PI);   // clockwise from up
    const pts = e => { const n = String(e.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number); const v = []; for (let i = 0; i + 1 < n.length; i += 2) v.push([n[i], n[i + 1]]); return v; };
    const polys = [...S.querySelectorAll('polygon')], col = e => String(e.getAttribute('fill') || '').toLowerCase();
    const gray = polys.filter(e => col(e) === '#d9dde2'), red = polys.filter(e => col(e) === '#d62828'), head = polys.filter(e => col(e) === '#2f6fd1');
    const lines = [...S.querySelectorAll('polyline')];
    if (gray.length !== 1 || red.length !== 1 || head.length !== 1 || lines.length !== 1 || polys.length !== 3) return null;
    const tip = e => { const v = pts(e); return v.reduce((m, p) => Math.hypot(p[0] - cx, p[1] - cy) > Math.hypot(m[0] - cx, m[1] - cy) ? p : m, v[0]); };
    const q4 = a => { const k = Math.round(a / 90) % 4; return Math.abs(maM(a - k * 90 + 180) - 180) <= 6 ? k : -1; };
    const st = q4(ang(tip(gray[0]))), en = q4(ang(tip(red[0]))); if (st < 0 || en < 0) return null;
    const pl = pts(lines[0]).concat([tip(head[0])]); if (pl.length < 4) return null;
    if (pl.some(p => Math.abs(Math.hypot(p[0] - cx, p[1] - cy) - R) > R * .25)) return null;
    let cum = 0; for (let i = 1; i < pl.length; i++) cum += maM(ang(pl[i]) - ang(pl[i - 1]) + 180) - 180;
    if (Math.abs(maM(ang(pl[0]) - st * 90 + 180) - 180) > 8) return null;   // the path starts at the start arrow
    const sg = Math.sign(cum), q = sg > 0 ? (en - st + 4) % 4 || 4 : (st - en + 4) % 4 || 4;
    if (!sg || Math.abs(Math.abs(cum) - q * 90) > 22) return null;
    return { start: st, end: en, q: sg * q };
  }
  T.push({ id: 'identify-angles', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), quick = ctx.mode === 'quick';
    if (!/^G[2-5]$/.test(G)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^[★\s]+/, '').replace(/_+/g, ' ').replace(/\s+([.,?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/\b(True|False|Circle|circle|Explain|choose|Choose|Draw|draw|says?|wrong|Order|order|smallest|greatest|Label|Measure|protractor|checker|Yes|No|best|Shade|Tick)\b|\bWhich\b(?! way)/.test(w)) return null;
    if (ctx.el && ctx.el.querySelector && ctx.el.querySelector('.spick, .sch')) return null;   // word chips: the child circles one
    const ret = (kind, make, see) => {
      if (see.some(x => !x || /undefined|NaN/.test(x.text)) || make.some(x => /undefined|NaN/.test(x.text))) return null;
      return quick ? { type: 'identify-angles', kind, make: [], see: [see[0]] } : { type: 'identify-angles', kind, make, see }; };
    const paper = { text: 'Fold a sheet of paper in half, then in half again. The folded corner is a square corner: a right angle.' };
    const circle4 = { text: 'Fold a paper circle in half, then in half again. Open it: 4 equal parts. Each part is a quarter turn.' };
    let m;
    // ---- degree facts
    const FACT = { 'right angle': 1, 'quarter turn': 1, 'straight line': 2, 'half turn': 2, 'three-quarter turn': 3, 'full turn': 4, 'Angles around a point': 4 };
    const factSee = (nm, quickHow) => {
      const q = FACT[nm], what = nm === 'Angles around a point' ? 'Angles around a point' : `A ${nm}`, labs = ['90°', '90°', '90°', '90°'];
      if (q === 1) return [{ text: `A full turn is 360°. ${what} is 1 of 4 equal parts of a full turn.`, pic: () => iaDial({ fill: 1, marks: true }) }, { text: 'Share 360° into 4 equal parts: 360 ÷ 4.' }];
      const desc = { 2: nm === 'straight line' ? 'A straight line is a half turn: 2 right angles.' : 'A half turn is 2 right angles.', 3: 'A three-quarter turn is 3 right angles.',
        4: nm === 'full turn' ? 'A full turn goes all the way round: 4 right angles.' : 'Angles around a point go all the way round: a full turn, 4 right angles.' }[q];
      return [{ text: `${desc} Each right angle is 90°.`, pic: () => iaDial({ fill: q, labs, marks: true }) }, { text: `Add: ${Array(q).fill('90°').join(' + ')}.` }];
    };
    const factMake = q => [circle4, { text: q === 1 ? 'One part has a square corner: a right angle.' : `Put your finger on one part. Count ${q} parts.` }];
    const NM = String.raw`(right angle|straight line|full turn|half turn|quarter turn|three-quarter turn|Angles around a point)`;
    if ((m = new RegExp(`^(?:Write how many degrees are in a (full|half|quarter) turn\\. |Find the degrees in an? (half|full|quarter|three-quarter) turn\\. )?(?:An? |1 )?${NM} (?:is|=)(?: °| degrees)?\\.?$`).exec(w))) {
      const nm = m[3]; if ((m[1] || m[2]) && `${m[1] || m[2]} turn` !== nm) return null;
      const see = factSee(nm); const noun = nm === 'Angles around a point' ? 'all the way around a point' : `in a ${nm}`;
      if (quick) return ret('degrees', [], [{ text: `${see[0].text} ${see[1].text}`, pic: see[0].pic }]);
      return ret('degrees', factMake(FACT[nm]), see.concat([{ text: `So write the degrees ${noun}.` }]));
    }
    if (/^A quarter turn is 1 of 4 equal parts of a full turn\. Find the degrees\. 360 ÷ 4 = °$/.test(w)) {
      return ret('degrees', factMake(1), [{ text: 'A full turn is 360°. A quarter turn is 1 of 4 equal parts.', pic: () => iaDial({ fill: 1, marks: true }) }, { text: 'Share 360° into 4 equal parts: 360 ÷ 4.' }, { text: 'So write the degrees in a quarter turn.' }]);
    }
    if (/^Find the degrees in a three-quarter turn\. 90 \+ 90 \+ 90 = °$/.test(w)) {
      return ret('degrees', factMake(3), [{ text: 'A three-quarter turn is 3 quarter turns. Each quarter turn is 90°.', pic: () => iaDial({ fill: 3, labs: ['90°', '90°', '90°'], marks: true }) }, { text: 'Add: 90° + 90° + 90°.' }, { text: 'So write the degrees in a three-quarter turn.' }]);
    }
    if ((m = /^Write the degrees\. A (quarter|half) turn = ° A (quarter|half|three-quarter|full) turn = °$/.exec(w)) && m[1] !== m[2]) {
      if (m[1] !== 'quarter') return null;
      const a = factSee('quarter turn'), q = IA_Q[m[2]];
      return ret('degrees', factMake(q), [{ text: `${a[0].text} ${a[1].text}`, pic: a[0].pic }, { text: `A ${m[2]} turn is ${q} quarter turns. Add ${q} of your quarter turns.`, pic: () => iaDial({ fill: q, marks: true }) }, { text: 'So write the 2 numbers of degrees.' }]);
    }
    // ---- quarter turns that make a turn; right angles in a turn
    if ((m = /^([234]) quarter turns make a turn\.$/.exec(w))) {
      const n = +m[1];
      return ret('quarters', [circle4, { text: `Stand up. Make ${n} quarter turns, one at a time. Count them.` }],
        [{ text: `A quarter turn is 1 of 4 equal parts of a circle. Shade ${n} parts.`, pic: () => iaDial({ fill: n, marks: true }) }, { text: 'Look at the shaded part: is it half, three quarters or all of the circle?' }, { text: 'So write the turn.' }]);
    }
    if (/^Complete\. A quarter turn is right angle\. A full turn is right angles\.$/.test(w)) {
      return ret('quarters', [paper, circle4], [{ text: 'A right angle is a square corner. Look at one quarter of the circle. Count its square corners.', pic: () => iaDial({ fill: 4, marks: true }) }, { text: 'A full turn goes all the way round the circle. Count the square corners in all 4 quarters.' }, { text: 'So write the 2 numbers.' }]);
    }
    // ---- faces north, turns: which way now?
    const DIR = '(N|E|S|W|north|east|south|west)', TURN = String.raw`(?:a (quarter|half|three-quarter|full) turn|(90|180|270|360)°)`, WAY = '(?: (clockwise|counterclockwise|anticlockwise))?';
    const WHO = String.raw`([A-Z][a-z]+|The arrow|I)`;
    m = new RegExp(`^${WHO} faces? ${DIR}\\. (?:1\\. )?(?:[A-Z][a-z]+|It|I) (?:makes?|turns?) ${TURN}${WAY}\\. (?:(?:2\\. )?Then (?:[A-Z][a-z]+|it|she|he|I) (?:makes?|turns?) ${TURN}${WAY}\\. )?(Which way does (?:[A-Z][a-z]+|it|the arrow) face now\\?(?: [A-Z][a-z]+ faces\\.)?(?: After turn 1: After turn 2:)?|Which way do I face now\\?(?: I face\\.)?|Write where (?:[A-Z][a-z]+|she|he|it) faces now\\.)$`).exec(w);
    if (m) {
      const who = m[1] === 'I' ? 'you' : m[1] === 'The arrow' ? 'the arrow' : m[1], Who = who[0].toUpperCase() + who.slice(1);
      const st = iaDir(m[2]); if (st < 0) return null;
      const turns = [[m[3], m[4], m[5]], [m[6], m[7], m[8]]].filter(x => x[0] || x[1]).map(([nm, dg, way]) => {
        const q = nm ? IA_Q[nm] : +dg / 90, cw = way ? (way === 'clockwise' ? 1 : -1) : 0;
        if ((q === 1 || q === 3) && !cw) return null;
        return { q, cw, said: nm ? `a ${nm} turn` : `${dg}°`, wayW: way === 'anticlockwise' ? 'counterclockwise' : way }; });
      if (turns.some(x => !x)) return null;
      if (/After turn 1/.test(m[9]) && turns.length !== 2) return null;
      const L = m[2].length === 1, dn = L ? m[2] : IA_DIRS[st];
      const stepOf = (x, first) => {
        const how = x.q === 4 ? 'all the way round, 4 letters' : x.cw ? `${x.q} letter${iaS(x.q)} ${x.cw > 0 ? 'clockwise, the way clock hands go' : 'counterclockwise, the other way from clock hands'}` : `${x.q} letters, either way`;
        const nm = ['', 'quarter', 'half', 'three-quarter', 'full'][x.q];
        const isq = x.said.endsWith('°') ? `${x.said} is a ${nm} turn${x.q > 1 ? `: ${x.q} quarter turns` : ''}.` : x.q > 1 ? `A ${nm} turn is ${x.q} quarter turns.` : '';
        return `${first ? '' : 'Then start again from there. '}${isq ? isq + ' ' : ''}Move ${how}.`; };
      const see = [{ text: `${Who} start${who === 'you' ? '' : 's'} facing ${dn}. Each quarter turn moves 1 letter round the circle.`, pic: () => iaDial({ letters: true, start: st, startCol: 'red', ring: st, hint: turns[0].cw || 1 }) }]
        .concat(turns.map((x, i) => ({ text: stepOf(x, !i) })));
      const so = turns.length === 2 && /After turn 1/.test(m[9]) ? `So write where ${who} face${who === 'you' ? '' : 's'} after each turn.` : `So write where ${who} face${who === 'you' ? '' : 's'} now.`;
      const make = [{ text: `Put N, E, S and W cards on the floor around you, like a compass. Stand up and face ${dn}.` }]
        .concat(turns.map((x, i) => ({ text: `${i ? 'Then ' : ''}${x.said.endsWith('°') ? 'turn' : 'make'} ${x.said}${x.wayW ? ' ' + x.wayW : ''}${x.q > 1 ? ', one quarter turn at a time' : ''}.`.replace(/^./, c => c.toUpperCase()) })));
      if (quick) return ret('compass', [], [{ text: `Start at ${dn}. ${stepOf(turns[0], true)}`, pic: see[0].pic }]);
      return ret('compass', make, see.concat([{ text: so }]));
    }
    m = new RegExp(`^([A-Z][a-z]+) faces ${DIR}\\. \\1 turns (clockwise|counterclockwise) to face ${DIR}\\. How many degrees does \\1 turn\\? \\1 turns °\\.$`).exec(w);
    if (m) {
      const st = iaDir(m[2]), en = iaDir(m[4]), cw = m[3] === 'clockwise' ? 1 : -1; if (st < 0 || en < 0 || st === en) return null;
      const dn = m[2], en2 = m[4];
      return ret('compass-degrees', [{ text: `Put N, E, S and W cards on the floor. Face ${dn}.` }, { text: `Turn ${m[3]} to face ${en2}, one quarter turn at a time. Count the quarter turns.` }],
        [{ text: `Start at ${dn}. Go ${m[3]} to ${en2}, one letter at a time. Count the quarter turns.`, pic: () => iaDial({ letters: true, start: st, startCol: 'red', ring: en, hint: cw }) }, { text: 'Each quarter turn is 90°. Add 90° for each one.' }, { text: `So write how many degrees ${m[1]} turns.` }]);
    }
    // ---- the minute hand from 12
    if ((m = /^The minute hand turns from 12 to (3|6|9)\. How many degrees does it turn\? It turns °\.$/.exec(w))) {
      const h = +m[1], q = h / 3, nm = ['', 'a quarter turn', 'a half turn', 'a three-quarter turn'][q];
      return ret('clock', [{ text: 'Use a geared clock. Put the minute hand on 12.' }, { text: `Turn it to ${h}, a quarter of the clock at a time. Count the quarter turns.` }],
        [{ text: `From 12 to ${h} is ${nm}: ${q} right angle${iaS(q)}.`, pic: () => iaClock(h) }, { text: q === 1 ? 'A right angle is 90°.' : `Each right angle is 90°. Add: ${Array(q).fill('90°').join(' + ')}.` }, { text: 'So write the degrees.' }]);
    }
    // ---- 2 turns added
    m = /^([A-Z][a-z]+) turns (\d{1,3})° clockwise\. Then \1 turns (\d{1,3})° clockwise\. How many degrees does \1 turn in all\? What turn is that\? (\d{1,3})° \+ (\d{1,3})° = ° That is a turn\.$/.exec(w);
    if (m && m[2] === m[4] && m[3] === m[5]) {
      const a = +m[2], b = +m[3]; if (a % 90 || b % 90 || a + b > 360) return null;
      return ret('turn-sum', [{ text: `Stand up. Turn ${a}° clockwise.` }, { text: `Then turn ${b}° more, the same way.` }],
        [{ text: `${m[1]} turns ${a}°, then ${b}° more, the same way.`, pic: () => iaTurns([{ v: a, lab: `${a}°` }, { v: b, lab: `${b}°` }]) }, { text: `Add: ${a}° + ${b}°.` }, { text: 'A quarter turn is 90°. Count the 90s in the total.' }, { text: 'So write the degrees and the turn.' }]);
    }
    m = /^An? ([a-z]+) turns (\d{1,3})°\. Then it turns (\d{1,3})° more\. Find the total turn\.(?: \+ =)?$/.exec(w);
    if (m) {
      const a = +m[2], b = +m[3]; if (!(a > 0 && b > 0 && a + b < 360)) return null;
      return ret('turn-sum', [{ text: `Cut out a paper angle of ${a}° and a paper angle of ${b}°.` }, { text: 'Put them side by side, corners together, with no gap.' }],
        [{ text: `The ${m[1]} turns ${a}°, then ${b}° more.`, pic: () => iaTurns([{ v: a, lab: `${a}°` }, { v: b, lab: `${b}°` }]) }, { text: `Add: ${a}° + ${b}°.` }, { text: 'So write the total turn.' }]);
    }
    m = /^([A-Z][a-z]+) makes a (quarter|half|three-quarter) turn\. Then \1 makes a (quarter|half|three-quarter) turn\. How many right angles did \1 turn\?(?: right angles)?$/.exec(w);
    if (m) {
      const a = IA_Q[m[2]], b = IA_Q[m[3]]; if (a + b > 4) return null;
      return ret('turn-sum', [paper, { text: `Stand up. Make a ${m[2]} turn, then a ${m[3]} turn. Count the square corners you turn.` }],
        [{ text: `A ${m[2]} turn is ${a} right angle${iaS(a)}. A ${m[3]} turn is ${b} right angle${iaS(b)}.`, pic: () => iaTurns([{ v: a * 90, lab: `${m[2]}` }, { v: b * 90, lab: `${m[3]}` }]) }, { text: `Add: ${a} + ${b}.` }, { text: 'So write the right angles.' }]);
    }
    // ---- the size and the direction of the turn in the card's dial
    m = /^(?:The arrow starts pointing (up|right|down|left)\. It ends pointing (up|right|down|left)\. )?(Write the size and the direction of the turn\.(?: a turn Direction:)?|Size and direction of the turn|The arrow makes a turn( clockwise| counterclockwise)?\.)$/.exec(w);
    if (m) {
      const D = iaTurnRead(ctx.el); if (!D) return null;
      const UD = ['up', 'right', 'down', 'left'];
      if (m[1] && (UD.indexOf(m[1]) !== D.start || UD.indexOf(m[2]) !== D.end)) return null;
      if (m[4] && (m[4].trim() === 'clockwise') !== D.q > 0) return null;
      const both = !/makes a turn/.test(m[3]);
      const see = [{ text: 'The gray arrow is the start. The red arrow is the end. The dashed lines cut the circle into 4 quarters.', pic: () => iaDial({ start: D.start, end: D.end, path: D.q }) },
        { text: 'Follow the blue arrow from the start to the end. Count the quarters it goes round.' }];
      if (both) see.push({ text: 'Clockwise is the way clock hands go. Counterclockwise is the other way. Which way does the blue arrow go?' });
      see.push({ text: both ? 'So write the size and the direction of the turn.' : 'So write the size of the turn.' });
      if (quick) return ret('turn-size', [], [{ text: `Start at the gray arrow. Follow the blue arrow to the red arrow. Count the quarters.${both ? ' Check: the way clock hands go, or the other way?' : ''}`, pic: see[0].pic }]);
      return ret('turn-size', [{ text: 'Hold a pencil like the gray arrow, on a paper circle folded into 4 quarters.' }, { text: 'Turn the pencil the way the blue arrow goes, to the red arrow. Count the quarter turns.' }], see);
    }
    // ---- right angles in a rectangle
    if ((m = /^Count the right angles in (?:a|the) (rectangle|square)\.$/.exec(w))) {
      const nm = m[1];
      if (quick) return ret('count-right', [], [{ text: `Put a paper corner in each corner of the ${nm}. Count the corners where it fits.`, pic: () => iaRect(nm === 'square') }]);
      return ret('count-right', [paper, { text: `Put the paper corner in each corner of a paper ${nm}.` }],
        [{ text: `Put the paper corner in one corner of the ${nm}. It fits: a right angle.`, pic: () => iaRect(nm === 'square') }, { text: 'Check each corner, one at a time.' }, { text: 'So count the right angles.' }]);
    }
    // ---- name one angle in the card's picture (Warm-up and Check)
    if ((m = /^(Is (?:this|the) angle acute, right or obtuse\?|Acute, obtuse or reflex\?|Is the angle less than or greater than a right angle\?)$/.exec(w))) {
      const R = iaAngle(ctx.el); if (!R) return null;
      const reflexQ = /reflex/.test(m[1]), lessQ = /less than/.test(m[1]);
      if (Math.abs(R.deg - 90) < 8 || (reflexQ && Math.abs(R.deg - 180) < 8) || (!reflexQ && R.deg > 180)) return null;   // too near to tell by eye, or a reflex angle the words do not name
      const text = reflexQ ? 'Put a paper corner on the angle, one side on a line. The gold line is a straight line: 2 right angles. Is the angle smaller than the corner, between the corner and the straight line, or bigger than the straight line?'
        : lessQ ? 'Put a paper corner on the angle, one side on a line. Is the other line inside the paper corner or outside it?'
          : 'Put a paper corner on the angle, one side on a line. Is the angle smaller than the corner, the same, or bigger?';
      const pic = () => iaAnglePic(R, { corner: true, line: reflexQ, labels: reflexQ });
      return ret('name-angle', [paper, { text: 'Put the paper corner on the angle. Line up one side with one line.' }], [{ text, pic }, { text: lessQ ? 'So write less than or greater than.' : 'So write the name of the angle.' }]);
    }
    // ---- estimate an angle in the card's picture
    if (/^Estimate the angle\. about °$/.test(w)) {
      const R = iaAngle(ctx.el); if (!R || R.deg > 172 || Math.abs(R.deg - 90) < 8) return null;
      const big = R.deg > 90;
      return ret('estimate', [paper, { text: 'Fold the corner in half again: half a right angle, 45°. Hold both corners next to the angle.' }],
        [{ text: 'Put a paper corner (90°) on the angle, one side on a line. Is the angle smaller or bigger than 90°?', pic: () => iaAnglePic(R, { corner: true, line: true, labels: true }) },
          { text: big ? 'A straight line is 180°. Halfway between 90° and 180° is 135°. Is the angle nearer 90°, 135° or 180°?' : 'Half a right angle is 45°. Is the angle nearer 0°, 45° or 90°?' },
          { text: 'So write your estimate.' }]);
    }
    // ---- a reflex angle from the small angle
    if ((m = /^The small angle is (\d{1,3})°\. Find the reflex angle\.(?: 360° − (\d{1,3})° = °)?$/.exec(w))) {
      const v = +m[1]; if (!(v > 0 && v < 180) || (m[2] && m[2] !== m[1])) return null;
      return ret('reflex', [{ text: `Cut out a paper circle. Draw 2 lines from the middle to make a ${v}° angle.` }, { text: 'The rest of the circle is the reflex angle.' }],
        [{ text: `The small angle and the reflex angle go all the way round: a full turn, 360°.`, pic: () => iaReflex(v) }, { text: `Take ${v}° from 360°.` }, { text: 'So write the reflex angle.' }]);
    }
    // ---- sort angles by their degrees
    if ((m = /^Sort the angles: ((?:\d{1,3}°, )+\d{1,3}°)\. ((?:acute|right|obtuse|reflex|and|:|\s)+)$/.exec(w))) {
      const vals = m[1].split(', '), names = m[2].match(/acute|right|obtuse|reflex/g);
      if (!names || vals.some(v => { const n = parseInt(v, 10); return !(n > 0 && n < 360) || n === 180 || (n === 90 && !names.includes('right')); }) || names.length < 2) return null;
      return ret('sort', [paper, { text: 'Put 2 paper corners side by side: a straight line, 180°.' }],
        [{ text: 'Acute is less than 90°. Obtuse is between 90° and 180°. Reflex is more than 180°.', pic: () => iaBands() }, { text: `Compare each angle with 90° and 180°: ${cmdList(vals)}.` }, { text: 'So write each angle next to its name.' }]);
    }
    if ((m = /^Is (\d{1,3})° bigger or smaller than a right angle \(90°\)\?$/.exec(w))) {
      const v = +m[1]; if (v === 90) return null;
      return ret('compare-90', [paper], [{ text: `A right angle is 90°. Compare ${v} with 90: which number is more?`, pic: () => iaBands() }, { text: 'So write bigger or smaller.' }]);
    }
    // ---- an acute and an obtuse angle
    if ((m = /^Angle ([A-Z]) is (acute|obtuse)\. Angle ([A-Z]) is (acute|obtuse)\. Write <, > or =\.(?: ([A-Z]) ([A-Z]))?$/.exec(w))) {
      if (m[2] === m[4] || m[1] === m[3] || (m[5] && (m[5] !== m[1] || m[6] !== m[3]))) return null;
      const A1 = iaAngleBody(iaMk(m[2] === 'acute' ? 50 : 130), { corner: true, lab: m[1] }), B1 = iaAngleBody(iaMk(m[4] === 'acute' ? 50 : 130), { corner: true, lab: m[3] });
      const pic = () => svg(A1.W + B1.W + 30, Math.max(A1.H, B1.H), A1.s + `<g transform="translate(${A1.W + 30},0)">${B1.s}</g>`);
      return ret('compare', [paper, { text: 'Hold the paper corner next to each angle.' }],
        [{ text: 'An acute angle is smaller than a right angle. An obtuse angle is bigger than a right angle.', pic }, { text: `Angle ${m[1]} is ${m[2]}. Angle ${m[3]} is ${m[4]}. Which turn is bigger?` }, { text: 'So write the sign.' }]);
    }
    return null;
  } });

  /* ---------------------------------------------------------------- compare-small: compare and order numbers to 20 (K-G5)
     Kinds: sign ("Count. Write <, > or =. 4 7", "Write < or >: 7 ○ 4", "15 12. Write <, > or =.", "Compare apple and orange.
     Circle. 12 ○ 8 > < =", "5 is greater than 2. Write the sign. 5 2"; more pairs in a row: the first is modeled), words
     ("Circle the words that fit. 4 is greater than less than 5.", "13 6: greater than, less than or equal to?"), pick ("Which
     is bigger? Circle. 6 9", "Circle the greater number: 14, 19.", "Circle the greatest number. 12 7 15"), story ("Ali has 5
     cubes. Sara has 7 cubes. Circle the word. Ali has ... fewer more") and order ("Write in order, smallest first: 16, 18, 17.").
     Whole numbers 0 to 20 only, given in the text; number words, tens and ones, sums, claims (says, True or False), drawing,
     "make it true" blanks and numbers only in a picture are left out.
     Make it: a cube tower for each number, stood side by side. See it: a row of dots for each number, lined up at the left;
     for 2 numbers a line from each dot to its partner, the dots with no partner ringed. The last step asks; no step names
     which number is greater. */
  const CS_COL = [RED, BLUE, '#2E7D32', '#6A1B9A'];
  const csX = (j, x0) => x0 + j * 26 + Math.floor(j / 5) * 10;   // dot j in a row, a gap after each 5
  // rows of dots, one per number, lined up at the left; o.match: lines between the 2 rows' partners; o.ring: ring the dots with no partner
  function csRows(ns, o) {
    o = o || {}; const LW = 76, x0 = LW + 22, RH = o.match ? 92 : 64, mx = Math.max(...ns, 1);
    const W = csX(mx - 1, x0) + 34, H = 20 + ns.length * RH - (o.match ? 28 : 0) + 10; let s = '';
    const yOf = i => 40 + i * RH;
    if (o.match && ns.length === 2) { const m = Math.min(ns[0], ns[1]);
      for (let j = 0; j < m; j++) s += `<line x1="${csX(j, x0)}" x2="${csX(j, x0)}" y1="${yOf(0) + 12}" y2="${yOf(1) - 12}" stroke="${MUTE}" stroke-width="2.4"/>`; }
    ns.forEach((n, i) => { const y = yOf(i), col = CS_COL[i % CS_COL.length];
      s += box(LW / 2 + 4, y, n, col, 26);
      for (let j = 0; j < n; j++) s += `<circle cx="${csX(j, x0)}" cy="${y}" r="10" fill="${col}" stroke="${INK}" stroke-width="1.4"/>`; });
    if (o.ring && ns.length === 2 && ns[0] !== ns[1]) { const big = ns[0] > ns[1] ? 0 : 1, a = Math.min(...ns), b = Math.max(...ns), y = yOf(big);
      s += `<rect x="${csX(a, x0) - 14}" y="${y - 17}" width="${csX(b - 1, x0) - csX(a, x0) + 28}" height="34" rx="17" fill="none" stroke="${GOLD}" stroke-width="4"/>`; }
    return svg(W, H, s);
  }
  // cube towers side by side on one base, a number box under each (and a name under that)
  function csTowers(ns, names) {
    const mx = Math.max(...ns, 1), c = mx > 10 ? 15 : 24, gap = 4, TW = Math.max(70, names ? Math.max(...names.map(x => x.length * 13 + 16)) : 70);
    const top = 14, hT = mx * c + Math.floor((mx - 1) / 5) * gap, base = top + hT, H = base + (names ? 104 : 70), W = 30 + ns.length * (TW + 20); let s = '';
    s += `<line x1="16" x2="${W - 16}" y1="${base}" y2="${base}" stroke="${INK}" stroke-width="3"/>`;
    ns.forEach((n, i) => { const cx = 30 + i * (TW + 20) + TW / 2, col = CS_COL[i % CS_COL.length];
      for (let j = 0; j < n; j++) { const y = base - (j + 1) * c - Math.floor(j / 5) * gap; s += `<rect x="${cx - c / 2 - 6}" y="${y}" width="${c + 12}" height="${c}" fill="${col}" stroke="${INK}" stroke-width="1.6"/>`; }
      s += box(cx, base + 34, n, col, 24);
      if (names) s += txt(cx, base + 82, names[i], { size: 20 }); });
    return svg(W, H, s);
  }
  // the numbers printed in the card's own pictures (number cards, labels under cube trains); null if any text there is not a number
  function csCardNums(el) {
    if (!el || !el.querySelectorAll) return null;
    const out = [];
    for (const S of [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')) && !(x.closest && x.closest('.answer, .cpa-pill, .ps-layer')))) {
      for (const tx of S.querySelectorAll('text')) { const v = tx.textContent.trim(); if (!v) continue; if (!/^\d{1,2}$/.test(v)) return null; out.push(+v); } }
    return out;
  }
  T.push({ id: 'compare-small', match(t, ctx) {
    ctx = ctx || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const quick = ctx.mode === 'quick';
    if (!/^(K|G[1-5])$/.test(G)) return null;
    if (!quick && /fraction|decimal|negative|integer|angle|area|money|notes|coins?\b|pounds?|dollars?|time|mass|length|capacit|volume|measure|calculation|number-sentence|scaling|percentage|ratio|chart|graph|table|pictogram/.test(L)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*/, '').replace(/^(Compare numbers|Compare groups|Comparing|Compare|Ordering|Order|Numbers?)(?=[A-Z\d★])/, '').replace(/^[^\w]*★*\s*/, '')
      .replace(/\s+([.,?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/[+−×÷=\/]|\btens?\b|\bones?\b|says|True|False|\bYes\b|\bNo\b|right\?|Draw|Explain|could|make (?:it|each one) true|between|\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty)\b/i.test(w.replace(/^Compare [a-z]+ and [a-z]+\. /, '').replace(/[<>], [<>] or =|[<>] [<>] =/g, ' '))) return null;
    const N = String.raw`(\d{1,2})`, NN = s => (s.match(/\d+/g) || []).map(Number);
    let kind = null, ns = [], pairs = [], so = '', names = null, ask = null, dir = null;
    let m;
    // sign: Write <, > or = (the card may say a hint first: "6 is less than 9.")
    const SIGN = String.raw`(?:Write|Circle) (<, > or =|< or >|> or <|>, < or =|the sign)`;
    const PRE = String.raw`(?:Count(?: the [a-z]+)?\. |Compare [a-z]+ and [a-z]+\. |Circle \d{1,2} and \d{1,2} on the line\. |Compare [A-Z][a-z]+(?: [A-Z])? and [A-Z]?[a-z]+(?: [A-Z])?\. |\d{1,2} is (?:less|greater) than \d{1,2}\. )*`;
    const PAIRS = String.raw`((?:\d{1,2} (?:○ )?\d{1,2}(?: |$))+)`;
    if ((m = new RegExp(`^${PRE}${SIGN}[.:]? (?:\\d{1,2} is (?:less|greater) than \\d{1,2}\\. )?${PAIRS}(?:> < =|< > =)?$`).exec(w))) {
      kind = 'sign'; const v = NN(m[2]); if (v.length % 2) return null; for (let i = 0; i < v.length; i += 2) pairs.push([v[i], v[i + 1]]);
      const sg = m[1] === 'the sign' ? 'the sign' : m[1];
      so = /^Circle/.test(m[0].replace(new RegExp(`^${PRE}`), '')) ? `circle ${/> < =/.test(w) ? '>, < or =' : sg}` : `write ${sg}`;
    } else if ((m = new RegExp(`^${N} ${N}\\. Write (<, > or =|< or >)\\.$`).exec(w))) { kind = 'sign'; pairs = [[+m[1], +m[2]]]; so = `write ${m[3]}`; }
    else if ((m = new RegExp(`^Compare [A-Z]?[a-z]+(?: [A-Z])? and [A-Z]?[a-z]+(?: [A-Z])?\\. Circle\\. ${N} ○ ${N} > < =$`).exec(w))) { kind = 'sign'; pairs = [[+m[1], +m[2]]]; so = 'circle >, < or ='; }
    else if ((m = new RegExp(`^${N} ${N}: (greater than, less than or equal to|greater than or less than)\\?$`).exec(w))) { kind = 'words'; pairs = [[+m[1], +m[2]]]; ask = m[3]; }
    else if ((m = new RegExp(`^(?:Count\\. )?Circle the words(?: that fit| that make (?:each one|it) true)?\\. ((?:\\d{1,2} is (?:(?:less than|greater than|equal to) ?){2,3}\\d{1,2}\\. ?)+)$`).exec(w))) {
      kind = 'words'; for (const x of m[1].matchAll(/(\d{1,2}) is (?:(?:less than|greater than|equal to) ?){2,3}(\d{1,2})\./g)) pairs.push([+x[1], +x[2]]);
    } else if ((m = /^(?:Which is (bigger|greater|smaller)\? Circle\.|Circle the (greater|smaller|bigger|greatest|smallest|biggest) number[.:]?(?: Use the number line\.)?) ((?:\d{1,2},? (?:or )?)*\d{1,2})\.?$/.exec(w))
      || (m = /^()()((?:\d{1,2},? (?:and|or) )\d{1,2})[.:] (?:Circle the (greater|smaller|bigger) number|[Ww]hich is (greater|smaller|bigger)\?)\.?$/.exec(w))) {
      kind = 'pick'; ns = NN(m[3]); dir = m[1] || m[2] || m[4] || m[5];
      if (ns.length > 2 && !/est$/.test(dir) || ns.length === 2 && /est$/.test(dir)) return null;
    } else if ((m = new RegExp(`^([A-Z][a-z]+) has ${N} ([a-z]+)\\. ([A-Z][a-z]+) has ${N} \\3\\. Circle the word\\. (?:\\1 has (?:more|fewer)\\. )?(?:([A-Z][a-z]+) has ?\\.\\.\\. ?)?fewer more( same)?$`).exec(w))) {
      kind = 'story'; pairs = [[+m[2], +m[5]]]; names = [m[1], m[4]]; ask = m[6] || null;
      if (m[1] === m[4] || ask && ask !== m[1] && ask !== m[4]) return null;
      if (!m[7] && pairs[0][0] === pairs[0][1]) return null;
    } else if ((m = /^Write (?:the numbers )?in order, (smallest|greatest) first: ((?:\d{1,2}, )+\d{1,2})\.$/.exec(w))) { kind = 'order'; ns = NN(m[2]); dir = m[1]; }
    else if ((m = /^(?:Write the numbers in order\. Start with the (smallest|greatest)|Write (?:them |the numbers )?in order, (smallest|greatest) first|Order (?:the cube trains )?from (smallest|greatest) to (?:greatest|smallest)|Write (?:the numbers )?from (smallest|greatest) to (?:greatest|smallest)|Write in order\. (Smallest|Greatest) first:?)[.,\s]*$/.exec(w))) {
      const v = csCardNums(ctx.el); if (!v || v.length < 3) return null;
      kind = 'order'; ns = v; dir = (m[1] || m[2] || m[3] || m[4] || m[5]).toLowerCase();
    }
    if (!kind) return null;
    if (pairs.length) ns = pairs[0];
    if (ns.length < 2 || ns.length > 4 || pairs.flat().concat(ns).some(n => n > 20)) return null;
    if ((kind === 'order' || kind === 'pick') && new Set(ns).size !== ns.length) return null;
    const two = ns.length === 2, list = cmdList(ns.map(String));
    const rest = pairs.slice(1).map(p => `${p[0]} and ${p[1]}`), restTxt = rest.length ? ` Do ${rest.join(', then ')} the same way.` : '';
    const dots = n => n === 0 ? 'no dots' : n === 1 ? '1 dot' : `${n} dots`;
    const rows = o => () => csRows(ns, o);
    // See it
    let see;
    if (two) {
      const [a, b] = ns;
      see = [{ text: a === 0 || b === 0 ? `Draw ${dots(Math.max(a, b))} in a row. The row for 0 has no dots.${Math.max(a, b) > 5 ? ' Leave a gap after each 5 dots.' : ''}`
        : `Draw ${dots(a)} in a row${names ? ` for ${names[0]}` : ''}. Draw ${dots(b)} in a row under it${names ? ` for ${names[1]}` : ''}. Start both rows at the left.${Math.max(a, b) > 5 ? ' Leave a gap after each 5 dots.' : ''}`, pic: rows({}) },
        { text: a === 0 || b === 0 ? 'Ring any dots with no partner.' : 'Draw a line from each top dot to the dot under it. Ring any dots with no partner.', pic: rows({ match: true, ring: true }) }];
      const so1 = kind === 'sign' ? `So which row has more dots? ${so.charAt(0).toUpperCase() + so.slice(1)}. The open side faces the greater number.`
        : kind === 'words' ? (ask ? `So is ${a} ${ask} ${b}? Say it.` : `So circle the words that make it true.`)
        : kind === 'pick' ? `So circle the ${dir} number.`
        : ask ? `So does ${ask} have fewer or more? Circle the word.` : `So circle the word: fewer, more or same.`;
      see.push({ text: so1 + restTxt });
    } else {
      const small = /small|least/.test(dir);
      see = [{ text: `Draw a row of dots for each number, one row under the other: ${list}. Start each row at the left.${Math.max(...ns) > 5 ? ' Leave a gap after each 5 dots.' : ''}`, pic: rows({}) },
        { text: kind === 'order' ? 'Look at the right end of each row. Which row is the shortest? Which row is the longest?' : `Look at the right end of each row. Which row is the ${small ? 'shortest' : 'longest'}?`, pic: null },
        { text: kind === 'order' ? `So write the numbers, ${dir} first.` : `So circle the ${dir} number.` }];
    }
    if (quick) {
      if (ns.includes(0)) return null;
      const q = two ? `Line up ${dots(ns[0])} and ${dots(ns[1])}, one under the other. Match each dot with a partner. Are any dots left with no partner?`
        : `Make a row of dots for each number: ${list}. Line them up at the left. Which row is the ${kind === 'order' ? 'shortest? Which is the longest' : /small|least/.test(dir) ? 'shortest' : 'longest'}?`;
      return { type: 'compare-small', kind, make: [], see: [{ text: q, pic: two ? rows({ match: true }) : rows({}) }] };
    }
    const tw = (n, i) => n === 0 ? `0 is no cubes: there is no tower for 0.` : `Build a tower of ${n} cube${n === 1 ? '' : 's'}${names ? ` for ${names[i]}` : ''}.`;
    const make = two
      ? [{ text: `${tw(ns[0], 0)} ${tw(ns[1], 1)}`, pic: () => csTowers(ns, names) },
        { text: ns.includes(0) ? 'Look at the tower and the empty place for 0. Which has more cubes?' : 'Stand the towers side by side on the table. Is one tower taller? Or are they the same?' }]
      : [{ text: `Build a cube tower for each number: ${list}.`, pic: () => csTowers(ns) },
        { text: kind === 'order' ? `Stand the towers side by side. Put them in a row from the ${dir === 'smallest' ? 'shortest to the tallest' : 'tallest to the shortest'}.` : `Stand the towers side by side. Find the ${/small|least/.test(dir) ? 'shortest' : 'tallest'} tower.` }];
    return { type: 'compare-small', kind, make, see };
  } });

  /* ---------------------------------------------------------------- equal-groups: equal groups, repeated addition, how many ways (K-G3)
     Only in the equal groups, repeated addition, multiplication sentence and correspondence lessons (EG_L). Problems with a
     whole fact (3 × 4) never reach this template: times-table-array holds them. Kinds:
     repeated-addition (2 + 2 + 2 =) and groups-total (3 equal groups. 6 in each group.): Make it: plates with the same
     number of counters on each (ten rods for 10s). See it: a number line with one jump for each group, the landing numbers
     shown only in the last step. groups-picture (the card's own picture holds the numbers, the text has none): count the
     groups, then 1 group, no numbers. ways (3 shirts. 2 shorts. How many outfits?): red and blue counters, every pair made,
     then a table with a pair in each box. ways-missing and missing-factor (3 × _ = 12): jumps up to the total, or a bar split
     into equal parts. Left out: True/False, says, Circle, Which, Draw, Ring, Match, Explain, Share, more than one answer. */
  const EG_L = /^(k-recognise-equal-groups|k-add-equal-groups|g1-recognise-equal-groups|g1-add-equal-groups|g1-make-equal-groups|g1-introduce-the-multiplication-symbol|g1-multiplication-sentences|g2-multiplication-equal-groups|g2-how-many-ways|g3-correspondence-problems)$/;
  // k plates with a counters on each (a = 10: a ten rod on each); o.sums: running totals under the plates, a ? for the last; o.noK: no box for k
  function egPlates(k, a, o) {
    o = o || {}; const rod = a === 10, per = Math.min(k, a > 3 && !rod ? 4 : 5), pw = rod ? 90 : Math.max(96, Math.min(a, 5) * 22 + 30), ph = rod ? 90 : Math.ceil(a / 5) * 22 + 46;
    const W = Math.max(330, 30 + per * (pw + 18)), top = 74, H = top + Math.ceil(k / per) * (ph + (o.sums ? 50 : 18)) + 10; let s = '';
    if (o.noK) s += box(56, 32, a, BLUE, 24) + txt(92, 33, rod ? 'cubes in each rod' : 'on each plate', { anchor: 'start', size: 20, w: 500 });
    else s += box(46, 32, k, RED, 24) + txt(78, 33, rod ? (k === 1 ? 'rod' : 'rods') : k === 1 ? 'plate' : 'plates', { anchor: 'start', size: 20, w: 500 }) + box(200, 32, a, BLUE, 24) + txt(236, 33, 'on each', { anchor: 'start', size: 20, w: 500 });
    for (let p = 0; p < k; p++) { const px = 24 + (p % per) * (pw + 18), py = top + Math.floor(p / per) * (ph + (o.sums ? 50 : 18));
      if (!rod) s += `<ellipse cx="${px + pw / 2}" cy="${py + ph / 2}" rx="${pw / 2}" ry="${ph / 2}" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`;
      if (rod) { for (let c = 0; c < 10; c++) s += `<rect x="${px + pw / 2 - 9}" y="${py + 8 + c * 7.4}" width="18" height="7.4" fill="${RED}" stroke="${INK}" stroke-width="1"/>`; }
      else { const rows = Math.ceil(a / 5); for (let c = 0; c < a; c++) { const r = Math.floor(c / 5), inRow = r < rows - 1 ? 5 : a - 5 * (rows - 1), j = c % 5;
        s += DOT(px + pw / 2 + (j - (inRow - 1) / 2) * 22, py + ph / 2 + (r - (rows - 1) / 2) * 22, 9, RED); } }
      if (o.sums) s += txt(px + pw / 2, py + ph + 24, p === k - 1 ? '?' : (p + 1) * a, { size: 22, w: p === k - 1 ? 800 : 600, fill: p === k - 1 ? BLUE : '#5F6B7A' }); }
    return svg(W, H, s);
  }
  // a number line from 0 with n jumps of b; o.vals: the landing numbers (a blue ? for the last); o.end: the end is a given total (red box)
  function egLine(n, b, o) {
    o = o || {}; const end = n * b, W = Math.max(420, Math.min(620, 120 + n * 90)), x0 = 34, X = v => x0 + v * (W - 70) / end, Y = 120;
    let s = defs + `<line x1="${x0 - 12}" x2="${W - 20}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    if (end <= 40) for (let v = 0; v <= end; v++) s += `<line x1="${X(v)}" x2="${X(v)}" y1="${Y - 5}" y2="${Y + 5}" stroke="${MUTE}" stroke-width="1.5"/>`;
    for (let k = 0; k <= n; k++) { const v = k * b, x = X(v); s += `<line x1="${x}" x2="${x}" y1="${Y - 11}" y2="${Y + 11}" stroke="${INK}" stroke-width="2.4"/>`;
      if (k === 0) s += txt(x, Y + 32, '0', { size: 21, w: 500, fill: '#444' });
      else if (k === n && o.end) s += box(x, Y + 40, end, RED, 22);
      else if (o.vals) s += txt(x, Y + 32, k === n ? '?' : v, { size: 21, w: k === n ? 800 : 600, fill: k === n ? BLUE : '#444' }); }
    for (let k = 0; k < n; k++) { const a = X(k * b), c = X((k + 1) * b), mx = (a + c) / 2, h = Math.min(38, (c - a) * .5);
      s += `<path d="M${a + 2} ${Y - 8}Q${mx} ${Y - 8 - h * 2} ${c - 3} ${Y - 9}" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>` + txt(mx, Y - 22 - h, `+${b}`, { size: n > 8 ? 15 : 19, fill: '#6E4300' }); }
    return svg(W, 190, s);
  }
  // red counters (the first things) down the side, blue counters (the second things) across the top; o.pairs: a pair in each box, o.sums: row totals (a ? for the last), o.bare: no table lines
  function egTable(n, m, na, nb, o) {
    o = o || {}; const cw = 62, ch = 52, x0 = 150, y0 = 96, bx = 104 + na.length * 11 + 30, W = Math.max(x0 + m * cw + (o.sums ? 90 : 30), bx + 54 + nb.length * 11 + 20), H = y0 + n * ch + 20; let s = '';
    s += box(52, 26, n, RED, 22) + txt(80, 27, na, { anchor: 'start', size: 19, w: 500 }) + box(bx + 26, 26, m, BLUE, 22) + txt(bx + 54, 27, nb, { anchor: 'start', size: 19, w: 500 });
    for (let j = 0; j < m; j++) s += DOT(x0 + j * cw + cw / 2, y0 - 22, 11, BLUE);
    for (let i = 0; i < n; i++) { const y = y0 + i * ch; s += DOT(x0 - 26, y + ch / 2, 11, RED);
      for (let j = 0; j < m; j++) { const x = x0 + j * cw; if (!o.bare) s += `<rect x="${x}" y="${y}" width="${cw}" height="${ch}" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
        if (o.pairs) s += DOT(x + cw / 2 - 8, y + ch / 2, 8, RED) + DOT(x + cw / 2 + 8, y + ch / 2, 8, BLUE); }
      if (o.sums) s += txt(x0 + m * cw + 40, y + ch / 2, i === n - 1 ? '?' : (i + 1) * m, { size: 22, w: i === n - 1 ? 800 : 600, fill: i === n - 1 ? BLUE : '#5F6B7A' }); }
    return svg(W, H, s);
  }
  T.push({ id: 'equal-groups', match(t, ctx) {
    ctx = ctx || {};
    const L = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'), quick = ctx.mode === 'quick';
    if (!EG_L.test(L)) return null;
    let w = (ctx.el ? cmdWords(ctx.el) : t) || t;
    w = w.replace(/^[^\w★]*★*\s*/, '').replace(/\s+([.,?:])/g, '$1').replace(/\s+/g, ' ').trim();
    if (/\b(True|False|Circle|Explain|Which|Draw|Ring|Match|Choose|Share|Move|Put the|missing group|correct|wrong|same|different|not equal|unequal|table)\b|\bsays?\b|Yes ?No|\b1\. .*\b2\. |[a-d]\)|___|\/|÷/i.test(w)) return null;
    if (/^(Place value|Money|Counting|Add and subtract|Add|Subtract|Time|Times tables|Multiply)(?=[A-Z0-9])/.test(w)) return null;   // a Warm-up review item
    const ret = (kind, make, see) => quick ? { type: 'equal-groups', kind, make: [], see: [see[0]] } : { type: 'equal-groups', kind, make, see };
    const nums = (String(w).match(/\d+/g) || []).map(Number);
    let m;
    // how many ways: "3 shirts. 2 shorts. How many outfits? × =", "Rashid has 3 hats and 2 scarves. How many combinations? Write a multiplication. × ="
    m = /^(?:[A-Z][a-z]+ has |A menu has |There are )?(\d+) ([a-z]+(?: [a-z]+)?)(?:\.| and) (\d+) ([a-z]+)\.(?: Pick 1 [a-z]+ and 1 [a-z]+\.| Pick 1 of each\.)? How many (ways|outfits|combinations|meals|sandwiches|choices|pizzas|drinks)\?(?: For every [a-z]+, there are [a-z]+\.)?(?: Write a multiplication\.)? × =(?: [a-z]+)?$/.exec(w);
    if (m) {
      const n = +m[1], na = m[2], k = +m[3], nb = m[4], wn = m[5]; if (n < 2 || k < 2 || n > 8 || k > 8 || nums.filter(x => x !== 1).length !== 2) return null;
      return ret('ways', [{ text: `Take ${n} red counters for the ${na}. Take ${k} blue counters for the ${nb}.`, pic: () => egTable(n, k, na, nb, { bare: true }) },
        { text: 'Put each red counter with every blue counter. Make a pair each time.', pic: () => egTable(n, k, na, nb, { bare: true, pairs: true }) }],
        [{ text: `Draw a table. Put the ${n} ${na} down the side and the ${k} ${nb} across the top.`, pic: () => egTable(n, k, na, nb, {}) },
          { text: `Each box is 1 way: 1 of the ${na} and 1 of the ${nb}. Each row has ${k} ways.`, pic: () => egTable(n, k, na, nb, { pairs: true }) },
          { text: `So count in ${k}s, row by row. Write ${n} × ${k} and how many ${wn}.`, pic: () => egTable(n, k, na, nb, { pairs: true, sums: true }) }]);
    }
    // how many ways, one number missing: "There are 12 combinations. There are 4 shirts. How many caps? 4 × = 12"
    m = /How many ([a-z]+)\? (\d+) × = (\d+)$/.exec(w);
    if (m && /\b(ways|combinations)\b/.test(w)) {
      const A = +m[2], T0 = +m[3], nb = m[1], an = new RegExp(`\\b${A} ([a-z]+(?: of [a-z ]+?)?)\\.`).exec(w);
      if (!an || A < 2 || T0 % A || T0 / A < 2 || T0 / A > 10 || !new RegExp(`\\b${T0} (ways|combinations)\\b`).test(w) || nums.some(x => x !== A && x !== T0 && x !== 1)) return null;
      const na = an[1], q = T0 / A;
      return ret('ways-missing', [{ text: `Take ${A} red counters for the ${na}. Put them in a column.` },
        { text: `Each one of the ${nb} makes ${A} ways. Put a column of ${A} blue counters next to them. Do it again until you have ${T0} blue counters.` }],
        [{ text: `There are ${T0} ways in all. Each one of the ${nb} gives ${A} ways. Count up in ${A}s to ${T0}.`, pic: () => egLine(q, A, { end: true }) },
          { text: `So count the jumps. Write how many ${nb}.` }]);
    }
    // a missing number: "Use counters. Find the missing number. 3 × = 12" (3 groups) or "× 4 = 8" (groups of 4)
    m = /^Use counters\. Find the missing number\. (?:(\d+) × =|× (\d+) =) (\d+)$/.exec(w);
    if (m) {
      const c = +m[3], g = m[1] ? +m[1] : +m[2]; if (g < 2 || c % g || c / g < 2 || c / g > 10) return null;
      if (m[1]) return ret('missing-factor', [{ text: `Count out ${c} counters.`, pic: () => loosePic(c) }, { text: `Put out ${g} plates. Put the counters on the plates, one at a time, until they are all used.`, pic: () => platesPic(c, g, g) }],
        [{ text: `${g} equal groups make ${c}. Draw a bar for ${c}. Split it into ${g} equal parts.`, pic: () => barPic(c, g) }, { text: 'So write how many are in each part.' }]);
      return ret('missing-factor', [{ text: `Count out ${c} counters.`, pic: () => loosePic(c) }, { text: `Make groups of ${g} until they are all used.` }],
        [{ text: `Count up in ${g}s to ${c}. Make 1 jump for each group of ${g}.`, pic: () => egLine(c / g, g, { end: true }) }, { text: 'So count the jumps. Write the missing number.' }]);
    }
    // repeated addition in the text: "Add the groups. 2 + 2 + 2 + 2 =", "Write the addition as a multiplication. 5 + 5 + 5 = ×"
    m = /(?<![\d+] ?)\b(\d{1,2})((?: \+ \1\b)+) =(?! ?\d)/.exec(w);
    const m2 = !m && /(?<![\d+] ?)\b(\d{1,2})((?: \+ \1\b)+) = (\d+)\. Complete the sentence\. equal groups of$/.exec(w);
    if (m || m2) {
      const mm = m || m2, a = +mm[1], k = mm[2].split('+').length; if (a < 1 || k < 2 || k * a > 100) return null;
      if (m2 && +m2[3] !== k * a) return null;
      if (nums.some(x => x !== a && x !== k && !(m2 && x === k * a))) return null;
      const R = m ? w.slice(m.index + m[0].length) : '';
      if (/\+|\d+ ×|=.*=.*=/.test(R)) return null;   // a second addition, or more to fill than the total and 1 multiplication
      const groups = /groups of/.test(w), mult = /×/.test(R), multOnly = /^\s*×\s*$/.test(R);
      const plate = a === 10 ? 'Put out 1 ten rod for each 10 in the addition.' : `Put out 1 plate for each ${a} in the addition. Put ${a} counter${a === 1 ? '' : 's'} on each plate.`;
      const make = [{ text: plate, pic: () => egPlates(k, a, { noK: true }) }, { text: a === 10 ? 'Count the cubes in 10s, rod by rod.' : `Count in ${a}s, plate by plate.` }];
      if (m2) return ret('repeated-addition', make,
        [{ text: `Each ${a} in the addition is 1 group of ${a}.`, pic: () => egPlates(k, a, { noK: true }) }, { text: `So count the ${a}s. Write how many equal groups of ${a}.` }]);
      const so = multOnly ? `So write the multiplication: the number of jumps, then × ${a}.`
        : `So count in ${a}s with the jumps. Write the total${mult ? ' and the multiplication' : ''}${groups ? `. Write how many groups of ${a}` : ''}.`;
      return ret('repeated-addition', make,
        [{ text: `Draw a number line from 0. Make 1 jump of ${a} for each ${a} in the addition.`, pic: () => egLine(k, a) },
          { text: so, pic: multOnly ? null : () => egLine(k, a, { vals: true }) }]);
    }
    // the groups said in words: "3 equal groups. 6 in each group. Write the addition. + + =", "There are 7 equal groups of 5. How many in all? Count in 5s. in all"
    m = /^(?:There are )?(\d+) equal groups(?: of (\d+))?\.(?: (\d+) in each group\.)? (Write the addition\. \+(?: \+)* =|How many in all\? Count in (\d+)s\. in all)$/.exec(w);
    if (m) {
      const k = +m[1], a = +(m[2] || m[3]); if (!a || !k || k < 2 || k * a > 100 || (m[2] && m[3]) || (m[5] && +m[5] !== a)) return null;
      const plusN = m[4].startsWith('Write') ? m[4].split('+').length : 0; if (plusN && plusN !== k) return null;
      return ret('groups-total', [{ text: a === 10 ? `Put out ${k} ten rods.` : `Put out ${k} plates. Put ${a} counters on each plate.`, pic: () => egPlates(k, a) }, { text: `Count in ${a}s, plate by plate.` }],
        [{ text: `Draw a number line from 0. Make ${k} jumps of ${a}, 1 for each group.`, pic: () => egLine(k, a) },
          { text: plusN ? 'So write the addition: 1 number for each group. Then write the total.' : `So count in ${a}s with the jumps. Write how many in all.`, pic: () => egLine(k, a, { vals: true }) }]);
    }
    // the numbers are in the card's own picture: "Complete the sentence. There are equal groups of .", "Count the groups. Count in each group."
    if (!ctx.el || !ctx.el.querySelector || !ctx.el.querySelector('svg')) return null;
    const each = /^Each ([a-z]+) has (\d+) ([a-z]+)\. /.exec(w), rest = each ? w.slice(each[0].length) : w;
    if (/\d/.test(rest.replace(/= \d+\b/g, ''))) return null;
    const SENT = String.raw`(?:Complete(?: the (?:sentences?|addition))?\.|Count the [a-z]+\.|Look at the dice\.|Describe the (?:groups|dice|bags)\.|Count in each group\.|Add the groups\.|Then write it as an addition\.|Write the (?:addition|multiplication|number sentence)\.)`;
    const ok = new RegExp(`^${SENT}(?: ${SENT})*(?: There are)?(?: equal)?(?: groups of)?(?: ?(?:\\.|=|×|\\+|altogether|There are altogether\\.|= ?\\d+))*$`);
    if (!ok.test(rest) || !/groups|\+|×/.test(rest)) return null;
    const all = /altogether|=|\+/.test(rest), mul = /×/.test(rest), add = /\+/.test(rest);
    const what = each ? `Each ${each[1]} has ${each[2]}. ` : '';
    const make = [{ text: `Put out 1 plate for each group in the picture.` }, { text: each ? `Put ${each[2]} counters on each plate.` : 'Put counters on each plate to match the picture. Check that each plate has the same number.' }];
    const see = [{ text: each ? `${what}Count the groups.` : 'Count the groups. Then count how many are in 1 group.' }];
    if (all) see.push({ text: `Count in that number, group by group, to find how many in all.` });
    see.push({ text: `So write ${mul && add ? (/groups of/.test(rest) ? 'the groups sentence, the multiplication and the addition' : 'the addition and the multiplication') : mul && /groups of/.test(rest) ? 'the sentences: groups of, then groups × in each = in all' : mul ? 'the multiplication: groups × in each = in all' : add ? 'the addition: the number in 1 group, once for each group. Then write the total' : 'the numbers in the sentence'}.` });
    return ret('groups-picture', make, see);
  } });

  function words(el) {
    const c = el.cloneNode(true); c.querySelectorAll('.ps-layer, .cpa-pill, .cpa-chips, .answer, .kd, .bar, .badge, button, svg, .pm, style, script').forEach(x => x.remove());
    c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); if (n && d) f.textContent = ` ${n.textContent.trim()}/${d.textContent.trim()} `; });   // 3/8, not 38
    c.querySelectorAll('div, p, br, li, .jbox').forEach(x => x.after(' '));
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  const nb = t => t.replace(/(\d) (?=[a-z])/g, '$1\u00a0').replace(/([ \u00a0])(to|from|the|back) (?=\d)/g, '$1$2\u00a0').replace(/(\d)\s(?=\d+\.$)/, '$1\u00a0');
  function forProblem(el, ctx) {
    const t = words(el);
    ctx = Object.assign({}, ctx || {}, { el });
    for (const tp of T) { try { let r = tp.match(t, ctx); if (r) {
      if (HOLD.has(tp.id) || HOLD.has(r.type)) return null;   // held back: untyped, and no later template claims it
      if (r.type === 'count-sequence' && /number-line/.test(String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-'))) { const nl = nlRead(el); if (nl && (nl.boxes.length || (nl.arrows.length && nl.boxUp.length))) { const q = T.find(x => x.id === 'number-line-position').match(t, ctx); if (q) r = q; } }   // in a number line lesson, the card's own number line with boxes: number-line-position wins
      r.make.concat(r.see).forEach(x => { x.text = nb(x.text); }); return r; } } catch (e) { console.warn('cpa type', tp.id, e); } }
    return null;
  }
  window.AwsajCPATypes = { forProblem, words, ids: T.map(x => x.id), _nlRead: nlRead, _coRead: coRead };
})();
