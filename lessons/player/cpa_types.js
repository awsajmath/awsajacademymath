/* cpa_types: Make it and See it per problem type (L6). One template per type from
   /mnt/project-files/large/L6/types/CATALOG.md; each reads the problem's own numbers and gives its Make it and See it
   steps, each with its own picture. A problem no template reads keeps the lines from its Concrete/visual card.
   Look: Tim's approved /mnt/project-files/large/L6/q/steps-make-see-write.png (given numbers in colored boxes: the first
   red, the second blue; moves in gold; the answer is never shaded).
   Types built: make-10-to-add, number-bonds, times-table-array, count-sequence, shapes-2d, fraction-of-shape, add-sub-one-place, rounding, quick-fact, time-durations, fraction-of-set, count-money, powers-of-10, number-line-position, count-objects, factors-multiples-primes, convert-units, compare-measures, tens-ones, fraction-decimal-percent, compare-multi-digit, place-value-3-4-digit, divide-by-1-digit, perimeter, area-rectangles, decimal-place-value, tell-time. */
(function () {
  'use strict';
  if (window.AwsajCPATypes) return;
  const RED = '#d62828', BLUE = '#1565C0', GOLD = '#C98A00', INK = '#222', MUTE = '#9AA4B2', SEE = '#6A1B9A';
  const T = [];   // the templates, tried in order: {id, match(text, ctx) -> {make:[{text,pic}], see:[...]} | null}
  // held back: a problem whose template is listed here gets no type at all (the card's own Make it / See it shows, as an untyped problem)
  // and no later template may claim it. Empty now: times-table-array came off when its Write it landed (claude/l5-times-table-array).
  const HOLD = new Set([]);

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
    if (/\d\.\d/.test(t)) return null;   // a decimal (4.3 × 10, 2.4 ÷ 2) is not a times table fact
    if (/\d,\d{3}\s*[×÷]|[×÷]\s*\d{1,3},\d{3}/.test(t)) return null;   // a number with a comma (1,000 ÷ 4) is not a times table fact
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
        const fill = gone ? '#fff' : blk ? '#7FB2E5' : PCOL[k], st = gone ? MUTE : isNew ? GOLD : INK, sw = isNew ? (o.sep && blk ? 2.6 : 4) : 1.6, dash = gone ? 'stroke-dasharray="4 3"' : '';
        if (blk) {
          if (k === 0) s += `<rect x="${cx + 2}" y="${cy + 2}" width="${l.w - 4}" height="${l.h - 4}" fill="${fill}" stroke="${st}" stroke-width="${sw}" ${dash}/>`;
          else if (k === 1) { const ins = o.sep && isNew ? 4 : 2; s += `<rect x="${cx + ins}" y="${cy + 2}" width="${l.w - 2 * ins}" height="${l.h - 4}" fill="${fill}" stroke="${st}" stroke-width="${sw}" ${dash}/>`;
            for (let c = 1; c < 10; c++) s += `<line x1="${cx + ins}" x2="${cx + l.w - ins}" y1="${cy + 2 + c * (l.h - 4) / 10}" y2="${cy + 2 + c * (l.h - 4) / 10}" stroke="${gone ? MUTE : '#0D3C78'}" stroke-width="0.8"/>`; }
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

  /* ---------------------------------------------------------------- compare-multi-digit: compare and order numbers past 20 and decimals (K-G5)
     "Write <, > or =. 65 25", "Compare. Write < or >. 0.814 0.816", "41 is less than greater than equal to 38", "Circle the greater
     number." (the card's choice chips), "Order from smallest to greatest. 435 348 438 84", "Circle all the numbers greater than 450",
     "4,512 > 4,521 True False". Make it: both numbers in base ten (K-G3, whole numbers to 999) or place value counters (4 digits and
     more, decimals, G4-G5), one under the other, then compare from the biggest column. See it: the digits in a place value chart,
     one number under the other (decimal points lined up, 0 written in empty places at the end), the columns that are the same
     grayed, the first different column circled; then one So line. No step names the sign, the greater number or the order.
     Left out: numbers to 20 (compare-small), number lines, expressions (60 + 7, 5 tens 1 one), units and money, fractions,
     negative numbers, missing digits, "a number between", digit cards, claims with a reason (Tiny says ... because). */
  const CMD_B = { 0: ['cube', 'cubes'], 1: ['ten rod', 'ten rods'], 2: ['hundred flat', 'hundred flats'] };
  const cmdList = a => a.length > 1 ? `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}` : a[0];
  const CMD_NUM = /(?<!\d|\d[.,])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?!\d|[.,]\d)/g;
  // a number as written on the card: digits by place, its places, its value
  function cmdNum(s) {
    s = String(s).trim(); if (!/^(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?$/.test(s)) return null;
    const i = s.replace(/,/g, '').split('.')[0]; if (i.length > 1 && i[0] === '0') return null;
    const d = p10Dig(s), ks = Object.keys(d).map(Number);
    return { s, d, hi: Math.max(...ks), lo: Math.min(0, ...ks), v: +s.replace(/,/g, ''), dec: s.includes('.') };
  }
  const cmdDig = (n, k) => n.d[k] != null ? n.d[k] : 0;
  const cmdName = k => P10_W[k][1];
  // the first column (from hi) where the numbers differ, or null when they are the same
  function cmdFirst(ns, hi, lo) { for (let k = hi; k >= lo; k--) if (new Set(ns.map(n => cmdDig(n, k))).size > 1) return k; return null; }
  // the place value chart: one row per number (digits), o.ring k: the column circled; o.same [k]: columns grayed; o.zeros: 0 in the
  // empty places at the end of a decimal (gray); o.dim [i]: rows grayed; o.cols {i: color}
  function cmdChart(ns, hi, lo, o) {
    o = o || {}; const nc = hi - lo + 1, X0 = 130, CW = Math.min(96, Math.floor(450 / nc)), head = 40, rh = ns.length > 3 ? 54 : 66, Y0 = 14;
    const W = X0 + nc * CW + 20, H = Y0 + head + ns.length * rh + (o.same && o.same.length ? 30 : 12), xk = k => X0 + (hi - k) * CW;
    const col = i => o.dim && o.dim.includes(i) ? MUTE : o.cols && o.cols[i] ? o.cols[i] : ns.length === 2 ? (i ? BLUE : RED) : INK;
    let s = '';
    for (let k = hi; k >= lo; k--) { const x = xk(k), same = o.same && o.same.includes(k);
      s += `<rect x="${x}" y="${Y0}" width="${CW}" height="${head - 6}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, Y0 + 17, P10_HD[k], { size: 18, fill: P10_COL[k] });
      ns.forEach((n, i) => { const y = Y0 + head - 6 + i * rh, dg = n.d[k];
        s += `<rect x="${x}" y="${y}" width="${CW}" height="${rh}" fill="${same ? '#EEF1F5' : '#fff'}" stroke="${INK}" stroke-width="2"/>`;
        if (dg != null) s += txt(x + CW / 2, y + rh / 2 + 2, dg, { size: rh > 60 ? 40 : 34, w: 800, fill: same ? '#8893A0' : col(i) });
        else if (o.zeros && k < 0 && k >= lo) s += txt(x + CW / 2, y + rh / 2 + 2, 0, { size: rh > 60 ? 40 : 34, w: 800, fill: GOLD }); });
      if (same) s += txt(x + CW / 2, Y0 + head - 6 + ns.length * rh + 16, 'same', { size: 15, w: 600, fill: '#5F6B7A' }); }
    ns.forEach((n, i) => { s += txt(X0 - 14, Y0 + head - 6 + i * rh + rh / 2 + 1, n.s, { size: n.s.length > 7 ? 18 : 22, anchor: 'end', fill: col(i) }); });
    if (o.ring != null) s += `<rect x="${xk(o.ring) + 3}" y="${Y0 + 2}" width="${CW - 6}" height="${head - 6 + ns.length * rh - 2}" rx="14" fill="none" stroke="${GOLD}" stroke-width="5"/>`;
    if (lo < 0) ns.forEach((n, i) => { s += `<circle cx="${xk(0) + CW}" cy="${Y0 + head - 6 + i * rh + rh / 2 + 2}" r="8" fill="${INK}"/>`; });   // the decimal point on top of the ring
    return svg(W, H, s);
  }
  // the numbers built on a place value chart: base ten blocks (o.blocks) or place value counters, one row per number;
  // each row as tall as its most blocks or counters; a hundred flat as tall as a ten rod; counter labels on all columns or none
  function cmdBuild(ns, hi, lo, o) {
    o = o || {}; const blk = !!o.blocks, nc = hi - lo + 1, X0 = 130, head = 40, Y0 = 14;
    const L = 80, U = L / 10, CB = 11, FP = 3;   // blocks: rod length, rod width (one cube of the rod), loose cube, flats per line
    const per = nc >= 5 ? 2 : 3, CWc = Math.min(120, Math.floor(450 / nc)), cr = Math.min(17, Math.floor((CWc - 8) / per / 2) - 2), cg = 2 * cr + 4;
    const maxAt = k => Math.max(0, ...ns.map(n => cmdDig(n, k)));
    const cw = {}; for (let k = hi; k >= lo; k--) cw[k] = !blk ? CWc : k === 2 ? Math.min(FP, Math.max(1, maxAt(2))) * (L + 4) + 16 : k === 1 ? 130 : 90;
    const xs = {}; { let x = X0; for (let k = hi; k >= lo; k--) { xs[k] = x; x += cw[k]; } }
    const rowH = n => { let h = 0; for (let k = hi; k >= lo; k--) { const m = cmdDig(n, k); if (!m) continue;
      h = Math.max(h, !blk ? Math.ceil(m / per) * cg - 4 : k === 2 ? Math.ceil(m / FP) * (L + 4) - 4 : k === 1 ? L : Math.ceil(m / 3) * (CB + 4) - 4); }
      return Math.max(blk ? 56 : cg + 8, h + 16); };
    const rhs = ns.map(rowH), ys = []; { let y = Y0 + head - 6; rhs.forEach(h => { ys.push(y); y += h; }); }
    const bodyH = rhs.reduce((a, b) => a + b, 0), W = xs[lo] + cw[lo] + 20, H = Y0 + head - 6 + bodyH + 18;
    const col = i => ns.length <= 2 ? (i ? BLUE : RED) : INK;
    const labOK = !blk && (() => { for (let k = hi; k >= lo; k--) { if (!maxAt(k)) continue; const lab = P10_V(k); if (Math.floor((2 * cr - 2) / (0.58 * lab.length)) < 8) return false; } return true; })();
    let s = '';
    for (let k = hi; k >= lo; k--) { const x = xs[k], CW = cw[k], same = o.same && o.same.includes(k);
      s += `<rect x="${x}" y="${Y0}" width="${CW}" height="${head - 6}" fill="#F1F4F8" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, Y0 + 17, P10_HD[k], { size: 18, fill: P10_COL[k] });
      ns.forEach((n, i) => { const y = ys[i], rh = rhs[i], m = cmdDig(n, k);
        s += `<rect x="${x}" y="${y}" width="${CW}" height="${rh}" fill="${same ? '#EEF1F5' : '#fff'}" stroke="${INK}" stroke-width="2"/>`;
        if (blk) {
          if (k === 2) for (let j = 0; j < m; j++) { const inLine = Math.min(FP, m), bx = x + (CW - (inLine * (L + 4) - 4)) / 2 + (j % FP) * (L + 4), by = y + 8 + Math.floor(j / FP) * (L + 4);
            s += `<rect x="${bx}" y="${by}" width="${L}" height="${L}" fill="#7FB2E5" stroke="${INK}" stroke-width="1.4"/>`;
            for (let c = 1; c < 10; c++) s += `<path d="M${bx + c * U} ${by}V${by + L}M${bx} ${by + c * U}H${bx + L}" stroke="#0D3C78" stroke-width="0.5"/>`; }
          else if (k === 1) for (let j = 0; j < m; j++) { const rx = x + (CW - (m * (U + 4) - 4)) / 2 + j * (U + 4), ry = y + 8;
            s += `<rect x="${rx}" y="${ry}" width="${U}" height="${L}" fill="#7FB2E5" stroke="${INK}" stroke-width="1.4"/>`;
            for (let c = 1; c < 10; c++) s += `<line x1="${rx}" x2="${rx + U}" y1="${ry + c * U}" y2="${ry + c * U}" stroke="#0D3C78" stroke-width="0.7"/>`; }
          else { const cols = 3, gx = x + (CW - (Math.min(m, cols) * (CB + 4) - 4)) / 2, gy = y + 8;
            for (let j = 0; j < m; j++) s += `<rect x="${gx + (j % cols) * (CB + 4)}" y="${gy + Math.floor(j / cols) * (CB + 4)}" width="${CB}" height="${CB}" fill="#7FB2E5" stroke="${INK}" stroke-width="1.4"/>`; }
        } else { const lab = P10_V(k), fs = Math.min(lab.length <= 2 ? 14 : lab.length <= 3 ? 12 : 10, Math.floor((2 * cr - 2) / (0.58 * lab.length)));
          for (let j = 0; j < m; j++) { const cx = x + CW / 2 + ((j % per) - (per - 1) / 2) * cg, cy = y + 8 + cr + Math.floor(j / per) * cg;
            s += `<circle cx="${cx}" cy="${cy}" r="${cr}" fill="${P10_COL[k]}" stroke="${INK}" stroke-width="1.2"/>` + (labOK ? txt(cx, cy + 1, lab, { size: fs, fill: '#fff' }) : ''); } } }); }
    ns.forEach((n, i) => { s += txt(X0 - 14, ys[i] + rhs[i] / 2 + 1, n.s, { size: n.s.length > 7 ? 18 : 22, anchor: 'end', fill: col(i) }); });
    if (o.ring != null) s += `<rect x="${xs[o.ring] + 3}" y="${Y0 + 2}" width="${cw[o.ring] - 6}" height="${head - 6 + bodyH - 2}" rx="14" fill="none" stroke="${GOLD}" stroke-width="5"/>`;
    if (lo < 0) ns.forEach((n, i) => { s += `<circle cx="${xs[0] + cw[0]}" cy="${ys[i] + rhs[i] / 2}" r="8" fill="${INK}"/>`; });   // the decimal point on top of the ring
    return svg(W, H, s);
  }
  // the numbers in the card's own picture: number cards (every text a different number), or place value charts read row by row
  // (headings H, T, O ... then the digits, or each heading with its digit); null when the picture is anything else
  function cmdSvgNums(el) {
    if (!el || !el.querySelectorAll) return null;
    const tx = [...el.querySelectorAll('svg text')].map(x => x.textContent.trim()).filter(Boolean); if (!tx.length) return null;
    const isN = x => /^(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?$/.test(x);
    if (tx.every(isN)) return tx.length >= 2 && tx.length <= 6 && new Set(tx).size === tx.length ? tx : null;
    const HD = { HTh: 5, TTh: 4, Th: 3, H: 2, T: 1, O: 0, Hundreds: 2, Tens: 1, Ones: 0, Tenths: -1, Hundredths: -2, Thousandths: -3 };
    if (tx.length >= 4 && HD[tx[0]] != null && /^\d$/.test(tx[1])) {   // each heading with its digit: H 4 T 0 O 1 H 4 T 2 O 6
      const pairs = []; for (let j = 0; j + 1 < tx.length; j += 2) { if (HD[tx[j]] == null || !/^\d$/.test(tx[j + 1])) return null; pairs.push([HD[tx[j]], tx[j + 1]]); }
      if (pairs.length * 2 !== tx.length) return null;
      const rows = []; pairs.forEach(([k, d]) => { if (!rows.length || k >= rows[rows.length - 1].last) rows.push({ ks: [], ds: [], last: k }); const r = rows[rows.length - 1]; r.ks.push(k); r.ds.push(d); r.last = k; });
      if (rows.length < 2 || rows.length > 6 || rows.some(r => r.ks.some((k, j) => j && k !== r.ks[j - 1] - 1) || r.ks[r.ks.length - 1] !== 0)) return null;
      return rows.map(r => r.ds.join('').replace(/^0+(?=\d)/, '')).map(a => +a >= 1000 ? (+a).toLocaleString('en-US') : a);
    }
    const head = []; let i = 0; while (i < tx.length && HD[tx[i]] != null) head.push(HD[tx[i++]]);
    const mk = ds => { const pl = head.slice(0, ds.length); let a = '', f = ''; ds.forEach((d, j) => { if (pl[j] >= 0) a += d; else f += d; }); a = a.replace(/^0+(?=\d)/, ''); const n = a + (f ? '.' + f : ''); return cmdNum(Number(a) >= 1000 ? Number(a).toLocaleString('en-US') + (f ? '.' + f : '') : n) ? (Number(a) >= 1000 ? Number(a).toLocaleString('en-US') + (f ? '.' + f : '') : n) : null; };
    if (head.length >= 2 && head.every((k, j) => !j || k === head[j - 1] - 1)) {
      const rest = tx.slice(i); if (!rest.length || rest.length % head.length || !rest.every(x => /^\d$/.test(x))) return null;
      const out = []; for (let j = 0; j < rest.length; j += head.length) { const n = mk(rest.slice(j, j + head.length)); if (!n) return null; out.push(n); }
      return out.length >= 2 && out.length <= 6 ? out : null;
    }
    return null;
  }
  T.push({ id: 'compare-multi-digit', match(t, ctx) {
    ctx = ctx || {};
    const tagEl = ctx.el && ctx.el.querySelector ? ctx.el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s+/g, ' ').trim();
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase(), gn = G === 'K' ? 0 : +G.replace(/^G/, '');
    if (!(gn >= 0 && gn <= 5)) return null;
    const quick = ctx.mode === 'quick', el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null;
    t = t.replace(/\s*\bExplain(?: how you know| why)?\.\s*/, ' ').replace(/\s*\bbecause\s*$/, '').trim();   // the reason is said in the So line
    if (/^compare numbers$/i.test(tag) && /^(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)? (?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?$/.test(t)) t = 'Write <, > or =. ' + t;   // the Warm-up tag is the task
    { const m = /^((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\. Write <,? > or =\.?$/.exec(t); if (m) t = `Write <, > or =. ${m[1]} ${m[2]}`; }
    { const m = /^“((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ([<>=]) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\.?” Circle True or False\.? ?True ?False$/.exec(t); if (m) t = `Circle True or False. ${m[1]} ${m[2]} ${m[3]} True False`; }
    { const m = /^Circle the words that make it true:? ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) \1 \2 is less than ?is greater than$/.exec(t); if (m) t = `Circle the words that make it true. ${m[1]} is less than is greater than ${m[2]}`; }
    t = t.replace(/((?<![A-Za-z])[a-d]\)) ?[A-D]: ?(?=\d)/g, '$1 ');   // "a) A: 30,500 b) B: 38,890": the letters only name the options
    let alt = '';   // a task said another way: "Which is true? a) 51 < 24 b) 51 > 24", "Circle all the numbers that make it true. 63 < __", "Which number is less than 0.7?"
    { const m = /^Which is true\? Circle it\. a\) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ?[<>=] ?((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ?b\) \1 ?[<>=] ?\2 ?(?:c\) \1 ?[<>=] ?\2)?$/.exec(t); if (m) { t = `Circle True or False. ${m[1]} < ${m[2]} True False`; alt = 'true'; } }
    { const m = /^Circle all the numbers that make it true\. ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ([<>]) ?[\d.,]*$/.exec(t); if (m && el && el.querySelectorAll('.sch').length >= 2) { t = `Circle all the numbers ${m[2] === '<' ? 'greater' : 'less'} than ${m[1]}.`; alt = 'make'; } }
    { const m = /^Which number is (less|greater) than ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\? Circle it\. (a\).*)$/.exec(t); if (m) { t = `Circle all the numbers ${m[1]} than ${m[2]}. ${m[3]}`; alt = 'one'; } }
    // a different task: number lines, stories with units or money, expressions, place words, fractions, negatives, missing digits, claims
    if (/\b(?:cm|m|km|mm|kg|g|mL|L)\b|\b[AB]\b/.test(t)) return null;   // units; letters that name pictures
    if (/number line|\bdigits?\b(?<!Count the digits)|\bcards?\b|between|[+×÷*\/°−]|(?<!\w)-|\bsays?\b|\bthinks?\b|\bright\?|agree|\bTiny\b|\bwhy\b|riyals?|\bQR\b|\bdh\b|minutes?|seconds?|hours?|\bcosts?\b|price|mass|height|length|distance|\btimes\b|round|estimate|nearest|\bmake\b(?! (?:it|each one) true)|\bcould\b|\bany\b|missing (?!words)|\bnumbers? (?:to|that) make|Write a number|letters?|Count each|picture|group|tall|long|heav|light|Then circle|ascending order\?|in order\?|list|\bdecimal places\b/i.test(t)) return null;
    if (/(?:^|[.?] )[1-9]\. [A-Z]/.test(t)) return null;   // numbered parts "1. Write ... 2. Compare"
    const chips = el ? [...el.querySelectorAll('.sch')].map(x => x.textContent.replace(/\s+/g, '').replace(/^[a-d]\)/, '').replace(/^[A-D]:(?=\d)/, '').trim()).filter(Boolean) : [];
    if (new Set(chips).size < chips.length) return null;   // a chip value twice: a comma number broken into chips ("3" "405" "3" "450")
    const N = arr => { const r = arr.map(cmdNum); return r.every(Boolean) ? r : null; };
    const svgN = cmdSvgNums(el);
    let kind = '', pairs = [], set = null, dir = 0, target = null, last = '';
    const symInst = /^(?:Count(?: the digits)?\. )?(?:Compare\. )?(?:Write|Circle) (?:<, > or =|< or >|>, < or =|> or <|the sign)\.?/;
    // ---- a sign between 2 numbers (1 to 3 pairs): the numbers after the instruction, in pairs
    const sm = symInst.exec(t) || (/^(?:Count the digits\. )?Compare\.?/.exec(t));
    const tf = /(?:^True or false\?|^Circle True or False\.?(?: for each one\.)?)/i.exec(t);
    const wordsM = [...t.matchAll(/((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) (?:is less than ?(?:is )?greater than(?: ?equal to)?|is greater than ?(?:is )?less than(?: ?equal to)?) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)/g)];
    if (wordsM.length && /^Circle the (?:missing )?words|^Compare them|^(?:\d|Circle)/.test(t)) {
      pairs = wordsM.map(m => N([m[1], m[2]])); if (pairs.some(p => !p)) return null; kind = 'words';
      last = `So circle the words that make ${pairs.length > 1 ? 'each one' : 'it'} true.`;
    } else if (tf) {
      const rest = t.slice(tf[0].length), ms = [...rest.matchAll(/((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ([<>=]) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\.? ?True ?False/g)];
      if (!ms.length || rest.replace(/((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ([<>=]) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\.? ?True ?False/g, '').replace(/[\s.]/g, '')) {
        // "True or false? 0.5 < 0.72. 0.5 < 0.72 True False": the statement written twice
        const m2 = /^ ?((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) ([<>=]) ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\. \1 \2 \3 ?True ?False$/.exec(rest);
        if (!m2) return null; pairs = [N([m2[1], m2[3]])];
      } else pairs = ms.map(m => N([m[1], m[3]]));
      if (pairs.some(p => !p)) return null; kind = 'tf'; last = alt === 'true' ? 'So read each sign. Circle the one that is true.' : pairs.length > 1 ? 'So read each sign. Is it true? Circle True or False for each one.' : 'So read the sign. Is it true? Circle True or False.';
    } else if (sm && !/greater|smaller|smallest|greatest|less|order/i.test(t.replace(/\b\d+ (?:\w+ )?is (?:less|more)\./g, ''))) {
      let rest = t.slice(sm[0].length).trim();
      const cm = /^Compare ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) and ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\.\s*\1 \2$/.exec(t);
      if (cm) rest = `${cm[1]} ${cm[2]}`;
      else if (!/\d\d|\d[.,]\d/.test(rest) && !/(?:^|[.?] )\d+$/.test(rest) && svgN && svgN.length === 2) { if (rest && (/\?/.test(rest) || rest.length > 90)) return null; rest = svgN.join(' '); }
      else { const run = /(?:^|[.?] )((?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?: ○)? ?)+)$/.exec(rest); if (!run) return null;
        const before = rest.slice(0, rest.length - run[1].length);
        if (before && (/\d\d|\?/.test(before) || before.length > 90)) return null;   // only the card's own hints (single digits) may come before the numbers
        rest = run[1]; }
      const toks = rest.replace(/○/g, ' ').trim().split(/\s+/);
      if (!toks.length || toks.length % 2 || toks.length > 6) return null;
      for (let i = 0; i < toks.length; i += 2) pairs.push(N([toks[i], toks[i + 1]]));
      if (pairs.some(p => !p)) return null;
      kind = 'sym';
      const signs = /the sign/.test(sm[0]) ? 'the sign' : /=/.test(sm[0]) || cm ? '<, > or =' : '< or >';
      last = signs === 'the sign' ? 'So circle the sign. The open side faces the greater number.' : `So write ${signs}${pairs.length > 1 ? ' in each box' : ''}. The open side faces the greater number.${signs.includes('=') ? ' No column different? Write =.' : ''}`;
    } else {
      // ---- pick, order or filter: numbers from the card's chips, its a) b) list, or the text
      const opt = [...t.matchAll(/(?<![A-Za-z])[a-d]\) ?((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)(?=[a-d]\)|$| )/g)].map(m => m[1]);
      const cmpTwo = /^(?:Compare ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) and ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\. Which is (greater|smaller)\?|Which is (greater|smaller), ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) or ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\?|Which is (greater|smaller): ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) or ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\?)/.exec(t);
      let raw = null;
      if (cmpTwo) raw = cmpTwo[1] ? [cmpTwo[1], cmpTwo[2]] : cmpTwo[5] ? [cmpTwo[5], cmpTwo[6]] : [cmpTwo[8], cmpTwo[9]];
      else if (chips.length) raw = chips;
      else if (opt.length >= 2) raw = opt;
      else if (/: ?((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) or ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\.?$/.test(t)) { const m = /: ?((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?) or ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\.?$/.exec(t); raw = [m[1], m[2]]; }
      else { const lm = /[:.?] ?((?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:,| ·| and| or)? ?){3,6})(?:[ ,?<>]*)$/.exec(t) || /^Write ((?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:,| and)? ){2,5})in order\./.exec(t);
        if (lm) raw = lm[1].split(/,? and |,? or | · |, /).map(x => x.replace(/[\s,]+$/, '').trim()).filter(Boolean).flatMap(x => /^[\d.,]+(?: [\d.,]+)+$/.test(x) ? x.split(' ') : [x]); }
      let fromSvg = false;
      if (!raw && svgN && !/\d/.test(t.replace(/^Circle all the numbers (?:that are )?(?:greater|less) than [\d.,]+/, ''))) { raw = svgN; fromSvg = true; }
      if (!raw) return null;
      set = N(raw); if (!set || set.length < 2 || set.length > 6) return null;
      const ord = /\bOrder\b|in order|from (?:smallest|greatest|largest|least)|Greatest first|Smallest first|Start with the (?:greatest|smallest)|ascending|descending/i;
      const fil = /^Circle all the numbers (?:that are )?(greater|less) than ((?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\.?/.exec(t);
      const pk = /\b(greatest|greater|largest|biggest|smallest|smaller|least)\b/i.exec(t) || /\bnumber that is (less)\b/.exec(t);
      if (fil) { kind = 'filter'; target = cmdNum(fil[2]); dir = fil[1] === 'greater' ? 1 : -1; if (!target) return null;
        if (fil[0].length < t.length && !chips.length && !opt.length) { const tail = t.slice(fil[0].length).trim(); if (tail.split(/[\s,]+/).length !== set.length) return null; }
        last = alt === 'make' ? 'So circle all the numbers that make it true.' : alt === 'one' ? `So circle the number ${fil[1]} than ${target.s}.` : `So circle all the numbers ${fil[1]} than ${target.s}.`;
      } else if (ord.test(t)) {
        if (set.length < 3) return null; kind = 'order';
        dir = /from (?:greatest|largest)|Greatest first|Start with the greatest|descending|> >/i.test(t) ? -1 : /from (?:smallest|least)|Smallest first|Start with the smallest|ascending|< </i.test(t) ? 1 : 0;
        if (!dir) return null;
        last = dir > 0 ? 'So write the numbers from smallest to greatest.' : 'So write the numbers from greatest to smallest.';
      } else if (pk) {
        kind = 'pick'; dir = /great|larg|big/i.test(pk[1]) ? -1 : 1;
        if (!/^(?:Which (?:number )?is (?:the )?(?:greatest|greater|smaller|smallest|less)\b|Circle the (?:greatest|greater|smallest|smaller)(?: number)?\b|Circle the number that is less|Compare|Which is|Greatest:|Smallest:)/i.test(t)) return null;
        const w = dir < 0 ? (set.length === 2 ? 'greater' : 'greatest') : (set.length === 2 ? 'smaller' : 'smallest');
        last = /circle/i.test(t) ? `So circle the ${w} number.` : /^Compare/.test(t) ? `So write the ${w} number.` : /^Which is (?:greater|smaller)[:,]/.test(t) ? `So write the ${w} number. Say which column tells you.` : `So say the ${w} number.`;
      } else return null;
      // the text holds nothing but the instruction and the numbers
      if (!chips.length && !opt.length && !cmpTwo && !fromSvg || fromSvg) { const left = t.replace(CMD_NUM, ' ').replace(/[,·?.:<>]/g, ' ').replace(/\b(?:Order|Write|the|numbers?|from|smallest|greatest|largest|to|in|ascending|descending|order|Circle|all|greater|less|than|Greatest|Smallest|first|and|or|Which|is|Start|with|Compare|Write|first|Circle it|it|that|are|smaller|biggest|largest|least)\b/gi, ' ').trim(); if (left) return null; }
    }
    const all = pairs.length ? pairs.flat() : set.concat(target ? [target] : []);
    if (!all.some(n => n.v >= 21 || n.dec)) return null;   // to 20: compare-small
    if (all.some(n => n.hi > 6 || n.lo < -3) || all.some(n => n.dec) && all.some(n => n.hi > 3)) return null;
    const built = kind === 'filter' ? [target] : all;   // Make it builds the target only in a filter card
    const blocks = gn <= 3 && built.every(n => !n.dec && n.v < 1000) && all.every(n => !n.dec);
    const tool = blocks ? 'base ten' : 'place value counters';
    const make = [], see = [];
    const range = ns => [Math.max(...ns.map(n => n.hi)), Math.min(...ns.map(n => n.lo))];
    const builtAs = n => blocks ? cmdList(Object.keys(n.d).map(Number).filter(k => n.d[k]).sort((a, b) => b - a).map(k => `${n.d[k]} ${CMD_B[k][n.d[k] === 1 ? 0 : 1]}`)) : p10Parts(n.d);
    const dp = n => -n.lo, padStep = (ns, hi, lo, pre, cols) => ns.some(n => n.dec) && new Set(ns.map(dp)).size > 1 ? { text: `${pre || ''}Write 0 in the empty places at the end. Now each number has ${-lo} decimal places.`, pic: () => cmdChart(ns, hi, lo, { zeros: true, cols }) } : null;
    const zz = ns => ns.some(n => n.dec) && new Set(ns.map(dp)).size > 1;
    // numbers named in a step: 3 or more with commas read as one long number, so count them
    const longList = ns => ns.length >= 3 && ns.some(n => n.s.includes(','));
    const nList = ns => longList(ns) ? `${ns.length} numbers` : cmdList(ns.map(n => n.s));
    const has = ns => ns.length > 1 ? 'have' : 'has';
    // columns that are the same and 0 in every number (0.441 and 0.463: the ones)
    const allZero = (ns, ks) => ks.length && ks.every(q => ns.every(n => !cmdDig(n, q)));
    // ---- one pair: Make it and See it
    const pairSteps = (p, first) => {
      const [hi, lo] = range(p), k = cmdFirst(p, hi, lo), same = []; for (let q = hi; q > (k == null ? lo - 1 : k); q--) same.push(q);
      const names = cmdList(same.map(cmdName)), z = zz(p);
      const miss = k != null ? p.filter(n => n.d[k] == null && k > 0) : [];
      const noK = miss.map(n => `${n.s} has no ${cmdName(k)}.`).join(' ');
      const mk = [], sv = [];
      if (first) {
        mk.push({ text: `Make ${p[0].s} with ${tool}: ${builtAs(p[0])}.`, pic: () => cmdBuild([p[0]], hi, lo, { blocks }) });
        mk.push({ text: `Make ${p[1].s} under it: ${builtAs(p[1])}. Line up the columns.`, pic: () => cmdBuild(p, hi, lo, { blocks }) });
        if (same.length && k != null) mk.push({ text: `Start with the biggest column. ${allZero(p, same) ? `No ${names} in both. Go to the ${cmdName(k)}.` : `The ${names} are the same. Go to the next column.`}`, pic: () => cmdBuild(p, hi, lo, { blocks, same }) });
        const more = blocks ? 'Which has more?' : 'Which has more counters?';
        mk.push(k == null ? { text: 'Compare each column, from the biggest. Is any column different?' }
          : { text: miss.length ? `Start with the biggest column, the ${cmdName(k)}. ${noK} ${more}` : `${same.length ? '' : 'Start with the biggest column. '}Compare the ${cmdName(k)}: ${cmdDig(p[0], k)} and ${cmdDig(p[1], k)}. ${more}`, pic: () => cmdBuild(p, hi, lo, { blocks, same, ring: k }) });
        sv.push({ text: `Write ${p[0].s} and ${p[1].s} in a ${hi <= 1 && lo === 0 ? 'tens and ones' : 'place value'} chart, one under the other.${lo < 0 ? ' Line up the decimal points.' : ''}`, pic: () => cmdChart(p, hi, lo) });
        if (z) sv.push(padStep(p, hi, lo));
        if (same.length && k != null) sv.push({ text: `Start with the biggest column. The ${names} are the same.`, pic: () => cmdChart(p, hi, lo, { same, zeros: z }) });
        sv.push(k == null ? { text: 'Compare each column, from the biggest. Is any column different?', pic: () => cmdChart(p, hi, lo, { zeros: z }) }
          : { text: `The first different column is the ${cmdName(k)}. ${miss.length ? noK : 'Circle it.'} Which is greater, ${cmdDig(p[0], k)} or ${cmdDig(p[1], k)}?`, pic: () => cmdChart(p, hi, lo, { same, ring: k, zeros: z }) });
      } else if (z || miss.length) {
        sv.push({ text: `Line up ${p[0].s} and ${p[1].s}.${z ? ' Write 0 in the empty places at the end.' : ''}`, pic: () => cmdChart(p, hi, lo, { zeros: z }) });
        sv.push({ text: k == null ? 'Is any column different?' : `The first different column is the ${cmdName(k)}. ${noK ? noK + ' ' : ''}Compare ${cmdDig(p[0], k)} and ${cmdDig(p[1], k)}.`, pic: () => cmdChart(p, hi, lo, { same, ring: k == null ? undefined : k, zeros: z }) });
      } else {
        sv.push({ text: `Line up ${p[0].s} and ${p[1].s}. ${k == null ? 'Is any column different?' : `The first different column is the ${cmdName(k)}. Compare ${cmdDig(p[0], k)} and ${cmdDig(p[1], k)}.`}`, pic: () => cmdChart(p, hi, lo, { same, ring: k == null ? undefined : k, zeros: z }) });
      }
      return { mk, sv, k };
    };
    if (pairs.length) {
      const r0 = pairSteps(pairs[0], true); make.push(...r0.mk); see.push(...r0.sv);
      pairs.slice(1).forEach(p => { make.push({ text: `Do the same for ${p[0].s} and ${p[1].s}.` }); see.push(...pairSteps(p, false).sv); });
      if (quick) { const pq = pairs[0], [hi, lo] = range(pq), k = cmdFirst(pq, hi, lo);
        return { type: 'compare-multi-digit', kind, make: [], see: [{ text: `Line up ${pairs.length > 1 ? 'each pair' : `${pq[0].s} and ${pq[1].s}`}${zz(pq) ? '. Write 0 in the empty places at the end. Compare the first column that is different.' : ' in a place value chart. Find the first column that is different. Compare those digits.'}`, pic: () => cmdChart(pq, hi, lo, { ring: k == null ? undefined : k, zeros: zz(pq) }) }] }; }
      see.push({ text: last });
      return { type: 'compare-multi-digit', kind, make, see };
    }
    // ---- 2 to 6 numbers: pick, order, filter
    if (kind === 'pick' && set.length === 2) {
      const r0 = pairSteps(set, true);
      if (quick) { const [hi, lo] = range(set), k = r0.k; return { type: 'compare-multi-digit', kind, make: [], see: [{ text: `Line up ${set[0].s} and ${set[1].s}${zz(set) ? '. Write 0 in the empty places at the end. Compare the first column that is different.' : ' in a place value chart. Find the first column that is different. Compare those digits.'}`, pic: () => cmdChart(set, hi, lo, { ring: k == null ? undefined : k, zeros: zz(set) }) }] }; }
      return { type: 'compare-multi-digit', kind, make: r0.mk, see: r0.sv.concat({ text: last }) };
    }
    const rows = kind === 'filter' ? [target].concat(set) : set, [hi, lo] = range(rows), z = zz(rows);
    const cols = kind === 'filter' ? { 0: RED } : null;
    const digs = (ns, k) => cmdList(ns.map(n => cmdDig(n, k)).map(String));
    if (kind === 'filter') {
      const eh = n => { for (let q = n.hi; q > n.lo; q--) if (cmdDig(n, q)) return q; return n.lo; };   // the first column with a digit that is not 0 (0.7: the tenths)
      const th = eh(target), big = set.filter(n => eh(n) > th), small = set.filter(n => eh(n) < th), eq = set.some(n => n.v === target.v);
      const bigI = rows.map((n, i) => i && eh(n) > th ? i : -1).filter(i => i >= 0), bigHi = new Set(big.map(eh)).size === 1 ? eh(big[0]) : null;
      make.push({ text: `Make ${target.s} with ${tool}: ${builtAs(target)}.`, pic: () => cmdBuild([target], target.hi, lo, { blocks }) });
      make.push({ text: `Make each number under it, one at a time. Compare it with ${target.s}, column by column. Start with the biggest column.` });
      see.push({ text: `Write ${target.s} at the top of a place value chart. Write each number under it.${lo < 0 ? ' Line up the decimal points.' : ''}`, pic: () => cmdChart(rows, hi, lo, { cols }) });
      if (z) see.push(padStep(rows, hi, lo, '', cols));
      if (big.length) see.push({ text: `${bigHi != null ? `${nList(big)} ${has(big)} ${cmdName(bigHi)}. ${target.s} has none.` : `${nList(big)} ${has(big)} more columns than ${target.s}.`} Is ${big.length > 1 ? 'each one' : 'it'} greater or less than ${target.s}?`, pic: () => cmdChart(rows, hi, lo, { cols, ring: hi, zeros: z }) });
      see.push({ text: `Circle the ${cmdName(th)}. ${dir > 0 ? `More ${cmdName(th)} than ${target.s}: the number is greater.` : `Fewer ${cmdName(th)} than ${target.s}: the number is less.`}${small.length ? ` ${nList(small)} ${has(small)} no ${cmdName(th)}.` : ''}`, pic: () => cmdChart(rows, hi, lo, { cols, ring: th, zeros: z, dim: bigI }) });
      see.push({ text: `The same ${cmdName(th)} as ${target.s}? Compare the next column. Go on until a column is different.` });
      if (eq) see.push({ text: 'No column different? It is equal. Do not circle it.' });
      if (quick) return { type: 'compare-multi-digit', kind, make: [], see: [{ text: `Line up each number under ${target.s}. Compare from the biggest column.`, pic: () => cmdChart(rows, hi, lo, { cols, ring: th, zeros: z }) }] };
      see.push({ text: last });
      return { type: 'compare-multi-digit', kind, make, see };
    }
    // order or pick from 3 or more: the first column that is not the same for all, then each group with the same digits
    // (pick: only the group that can hold the answer, the most for greatest, the fewest for smallest)
    const k0 = cmdFirst(rows, hi, lo); if (k0 == null) return null;
    const top = []; for (let q = hi; q > k0; q--) top.push(q);
    const miss0 = rows.filter(n => n.d[k0] == null && k0 > 0);
    const ties = [];
    const rec = (grp, k) => { if (ties.length > 4) return; const by = {}; grp.forEach(n => { const g = cmdDig(n, k); (by[g] = by[g] || []).push(n); });
      let gs = Object.keys(by).map(Number).sort((a, b) => a - b).map(d => by[d]);
      if (kind === 'pick') gs = [dir < 0 ? gs[gs.length - 1] : gs[0]];
      gs.forEach(g => { if (g.length < 2) return; const k2 = cmdFirst(g, k - 1, lo); if (k2 == null) return;
        const sm = []; for (let q = k; q > k2; q--) sm.push(q);
        const gh = Math.max(...g.map(n => n.hi)), none = sm.filter(q => q > gh), real = sm.filter(q => q <= gh), who = longList(g) ? 'These numbers' : cmdList(g.map(n => n.s));
        const what = none.length && real.length ? `no ${cmdList(none.map(cmdName))} and the same ${cmdList(real.map(cmdName))}` : none.length ? `no ${cmdList(none.map(cmdName))}` : `the same ${cmdList(real.map(cmdName))}`;
        ties.push({ g, k2, text: `${who} have ${what}. Compare the ${cmdName(k2)}: ${digs(g, k2)}.` }); rec(g, k2); }); };
    rec(rows, k0);
    if (ties.length > 4) return null;
    make.push({ text: `Make each number with ${tool}, one under the other. Line up the columns.`, pic: () => cmdBuild(rows, hi, lo, { blocks }) });
    make.push({ text: `${top.length ? allZero(rows, top) ? `No number has ${cmdList(top.map(cmdName))}.` : `The ${cmdList(top.map(cmdName))} are the same.` : 'Start with the biggest column.'} Look at the ${cmdName(k0)}. Which has the ${dir > 0 ? 'fewest' : 'most'}${blocks ? '' : ' counters'}?`, pic: () => cmdBuild(rows, hi, lo, { blocks, same: top, ring: k0 }) });
    if (ties.length) make.push({ text: 'The same number there? Compare the next column.' });
    see.push({ text: `Write the numbers in a place value chart, one under the other.${lo < 0 ? ' Line up the decimal points.' : ''}`, pic: () => cmdChart(rows, hi, lo) });
    if (z) see.push(padStep(rows, hi, lo));
    if (top.length) see.push({ text: `Start with the biggest column. The ${cmdList(top.map(cmdName))} are the same.`, pic: () => cmdChart(rows, hi, lo, { same: top, zeros: z }) });
    see.push({ text: `${top.length ? `Circle the ${cmdName(k0)}.` : `Circle the biggest column, the ${cmdName(k0)}.`} ${miss0.length ? `${nList(miss0)} ${has(miss0)} no ${cmdName(k0)}. ` : ''}Compare ${digs(rows, k0)}.`, pic: () => cmdChart(rows, hi, lo, { same: top, ring: k0, zeros: z }) });
    ties.forEach(x => see.push({ text: x.text, pic: () => cmdChart(rows, hi, lo, { ring: x.k2, zeros: z, dim: rows.map((n, i) => x.g.includes(n) ? -1 : i).filter(i => i >= 0) }) }));
    if (quick) return { type: 'compare-multi-digit', kind, make: [], see: [{ text: `Line up the numbers in a place value chart.${z ? ' Write 0 in the empty places at the end.' : ''} Compare from the biggest column.${ties.length ? ' Go to the next column when the digits are the same.' : ''}`, pic: () => cmdChart(rows, hi, lo, { same: top, ring: k0, zeros: z }) }] };
    see.push({ text: last });
    return { type: 'compare-multi-digit', kind, make, see };
  } });

  /* ---------------------------------------------------------------- place-value-3-4-digit: 3- and 4-digit place value (G1-G5)
     Make (write) a number from its parts ("3 hundreds, 4 tens and 2 ones =", "Write the numeral for 600 + 5", "8,000 + 200 + 60 + 3 ="),
     read a number from the card's own place value counters, base ten blocks or digit chart ("What number is shown?"), partition it
     ("Partition 343.", "Write 762 in expanded form.", "738 = 700 + + 8", the card's part-whole model), partition flexibly with an
     exchange ("461 = 300 + + 1", "Exchange 1 hundred for 10 tens. 2,239 = 2,000 + 100 + + 9"), the value of a digit ("What is the 3
     in 234 worth?"), the digit in a place, how many of the biggest place, unit facts ("1 hundred = tens", "800 = hundreds",
     "30 hundreds = thousands", "13 tens = hundred + tens"), and number words ("Write 317 in words.", "four hundred twenty-three").
     Make it (K-G3 always, full mode): base ten blocks (hundred flats, ten rods, cubes) for 3-digit numbers in K-G3 unless the card
     uses counters; place value counters (1, 10, 100, 1,000) for 1,000s, in G4-G5 and where the card uses counters; on a Th H T O mat.
     See it: a place value chart with the digits, then the expanded form or the part-whole model with empty boxes for what is asked.
     No step or picture gives the answer: the number asked for, a missing part, a digit's value or the words are never printed. */
  const PV3_FULL = { 3: 'Thousands', 2: 'Hundreds', 1: 'Tens', 0: 'Ones' };
  const PV3_BLK = { 0: ['cube', 'cubes'], 1: ['ten rod', 'ten rods'], 2: ['hundred flat', 'hundred flats'] };
  const pv3Nm = (k, n) => P10_W[k][n === 1 ? 0 : 1];
  const pv3List = a => a.length > 1 ? `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}` : a[0] || '';
  // a whole number 100 to 9,999 as written: {s, v, d, hi}
  function pv3N(s, lo) {
    s = String(s).trim(); if (!/^(?:\d{1,3}(?:,\d{3})+|\d+)$/.test(s) || /^0\d/.test(s)) return null;
    const v = +s.replace(/,/g, ''); if (!(v >= (lo == null ? 100 : lo) && v <= 9999)) return null;
    const d = p10Dig(String(v)); return { s: fmt(v), v, d, hi: String(v).length - 1 };
  }
  const pv3Cnt = v => { const d = p10Dig(String(v)), c = {}; Object.keys(d).forEach(k => { c[k] = d[k]; }); return c; };
  // counts {k: n} in words: "3 hundreds, 4 tens and 2 ones" or, with blocks, "3 hundred flats, 4 ten rods and 2 cubes" (zeros left out)
  const pv3Say = (c, blk) => pv3List(Object.keys(c).map(Number).filter(k => c[k]).sort((a, b) => b - a).map(k => `${c[k]} ${blk && PV3_BLK[k] ? PV3_BLK[k][c[k] === 1 ? 0 : 1] : pv3Nm(k, c[k])}`));
  // number words to 9,999
  const PV3_1 = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const PV3_T = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function pv3FromWords(w) {
    w = w.toLowerCase().replace(/[,]/g, ' ').replace(/\band\b/g, ' ').replace(/\s+/g, ' ').trim(); if (!w) return null;
    let v = 0, cur = 0, seen = 0; const toks = w.split(' ');
    for (const tk of toks) { let m;
      if (tk === 'thousand') { if (!cur || v) return null; v = cur * 1000; cur = 0; seen = 3; }
      else if (tk === 'hundred') { if (!cur || cur > 9 || cur % 1) return null; cur *= 100; }
      else if ((m = /^([a-z]+)-([a-z]+)$/.exec(tk))) { const a = PV3_T.indexOf(m[1]), b = PV3_1.indexOf(m[2]); if (a < 2 || b < 1 || b > 9 || cur % 100) return null; cur += a * 10 + b; }
      else if (PV3_T.indexOf(tk) >= 2) { if (cur % 100) return null; cur += PV3_T.indexOf(tk) * 10; }
      else if (PV3_1.indexOf(tk) >= 1) { const n = PV3_1.indexOf(tk); if (cur % 10 || (cur % 100 && n >= 10)) return null; cur += n; }
      else return null; }
    v += cur; return v >= 1 && v <= 9999 ? (seen || v >= 100 ? v : v) : null;
  }
  // the place value chart: cells {k: text | '' (empty box) | null (blank)}; o.ring k; o.gold {k: true} (a 0 written in gold); o.top: the
  // number or words over it; o.heads {k: text}: what each column holds, over the headings (number words)
  function pv3Chart(hi, cells, o) {
    o = o || {}; const nc = hi + 1, CW = nc >= 4 ? 128 : 140, X0 = 20, hh = o.heads ? 40 : 0, ty = o.top ? 44 : 0, Y0 = 10 + ty + hh, W = X0 * 2 + nc * CW, xk = k => X0 + (hi - k) * CW;
    let s = '';
    if (o.top) s += txt(W / 2, 30, o.top, { size: 28, fill: INK });
    for (let k = hi; k >= 0; k--) { const x = xk(k), v = cells[k];
      if (o.heads && o.heads[k] && o.span && o.span[k]) s += txt(x + CW, Y0 - 22, o.heads[k], { size: 18, w: 600, fill: '#5F6B7A' }) + `<path d="M${x + 12} ${Y0 - 4}V${Y0 - 10}H${x + 2 * CW - 12}V${Y0 - 4}" fill="none" stroke="#5F6B7A" stroke-width="2"/>`;
      else if (o.heads && o.heads[k]) s += txt(x + CW / 2, Y0 - 20, o.heads[k], { size: 18, w: 600, fill: '#5F6B7A' });
      s += `<rect x="${x}" y="${Y0}" width="${CW}" height="38" fill="${PBG[k]}" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, Y0 + 20, PV3_FULL[k], { size: 19, fill: PCOL[k] });
      s += `<rect x="${x}" y="${Y0 + 38}" width="${CW}" height="82" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      if (v === '') s += `<rect x="${x + CW / 2 - 28}" y="${Y0 + 55}" width="56" height="48" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`;
      else if (v != null) s += txt(x + CW / 2, Y0 + 80, v, { size: String(v).length > 2 ? 30 : 42, w: 800, fill: o.gold && o.gold[k] ? GOLD : INK }); }
    if (o.ring != null) s += `<rect x="${xk(o.ring) + 3}" y="${Y0 + 2}" width="${CW - 6}" height="116" rx="14" fill="none" stroke="${GOLD}" stroke-width="5"/>`;
    return svg(W, Y0 + 130, s);
  }
  // the expanded form: items are text, '' (an empty box) or an operator ('+', '=')
  function pv3Sum(items) {
    let x = 16, s = ''; const H = 80, y = 40;
    items.forEach(it => {
      if (it === '+' || it === '=') { s += txt(x + 16, y, it, { size: 30, w: 600 }); x += 32; return; }
      if (it === '') { s += `<rect x="${x}" y="${y - 26}" width="78" height="52" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.4" stroke-dasharray="6 4"/>`; x += 86; return; }
      const w = String(it).length * 17 + 18; s += txt(x + w / 2, y + 1, it, { size: 30 }); x += w + 8; });
    return svg(Math.max(x + 16, 200), H, s);
  }
  // a part-whole model: the whole on top ('' = empty box), 2 to 4 parts below
  function pv3PW(whole, parts) {
    const n = parts.length, W = Math.max(420, n * 130 + 40), sp = (W - 120) / Math.max(1, n - 1); let s = '';
    const node = (x, y, v, top) => v === '' ? `<rect x="${x - 46}" y="${y - 28}" width="92" height="56" rx="8" fill="#fff" stroke="${INK}" stroke-width="2.6" stroke-dasharray="7 5"/>` : `<circle cx="${x}" cy="${y}" r="46" fill="${top ? '#FFF3D6' : '#fff'}" stroke="${INK}" stroke-width="2.6"/>` + txt(x, y + 1, v, { size: String(v).length > 4 ? 22 : 26 });
    parts.forEach((p, i) => { const x = n === 1 ? W / 2 : 60 + i * sp; s += `<line x1="${W / 2}" y1="76" x2="${x}" y2="150" stroke="${INK}" stroke-width="2.4"/>`; });
    s += node(W / 2, 52, whole, true); parts.forEach((p, i) => { s += node(n === 1 ? W / 2 : 60 + i * sp, 176, p); });
    return svg(W, 232, s);
  }
  // unit facts: n big units (place a) each split into 10 strips of place a - 1; o.group: m small units in rows of 10, each row ringed
  function pv3Units(n, a, o) {
    o = o || {}; let s = '';
    if (o.group) { const m = o.group, rows = Math.ceil(m / 10), r = 13, g = 30, lab = fmt(10 ** a), fs = lab.length <= 2 ? 13 : lab.length <= 3 ? 11 : 8;   // each counter labeled with its value
      for (let i = 0; i < m; i++) { const cx = 36 + (i % 10) * g, cy = 32 + Math.floor(i / 10) * (g + 10); s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${PCOL[a]}" stroke="${INK}" stroke-width="1.2"/>` + txt(cx, cy + 1, lab, { size: fs, fill: '#fff' }); }
      if (o.ring) for (let rr = 0; rr < Math.floor(m / 10); rr++) s += `<rect x="${16}" y="${14 + rr * (g + 10)}" width="${10 * g + 10}" height="36" rx="16" fill="none" stroke="${GOLD}" stroke-width="3.2"/>`;
      return svg(10 * g + 52, 30 + rows * (g + 10), s); }
    const per = Math.min(n, 5), bw = 100, bh = 100, gp = 16, rows = Math.ceil(n / per);
    const oy = o.cap ? 30 : 0;   // room over the first square for its strip's label
    for (let i = 0; i < n; i++) { const x = 16 + (i % per) * (bw + gp), y = 16 + oy + Math.floor(i / per) * (bh + gp);
      s += `<rect x="${x}" y="${y}" width="${bw}" height="${bh}" fill="${PBG[a]}" stroke="${INK}" stroke-width="2.4"/>`;
      for (let j = 1; j < 10; j++) s += `<line x1="${x + j * 10}" x2="${x + j * 10}" y1="${y}" y2="${y + bh}" stroke="${PCOL[a - 1]}" stroke-width="1.6"/>`;
      if (o.gold != null && i === o.gold) s += `<rect x="${x}" y="${y}" width="10" height="${bh}" fill="none" stroke="${GOLD}" stroke-width="3"/>`;
      if (o.cap) { const cl = fmt(10 ** a), sl = fmt(10 ** (a - 1)), cw = cl.length * 11 + 14;   // the value of each square, and of one strip on the first
        s += `<rect x="${x + bw / 2 - cw / 2}" y="${y + bh / 2 - 15}" width="${cw}" height="30" rx="8" fill="#fff" stroke="${INK}" stroke-width="1.6"/>` + txt(x + bw / 2, y + bh / 2 + 1, cl, { size: 18, w: 700 });
        if (!i) s += `<rect x="${x}" y="${y}" width="10" height="${bh}" fill="none" stroke="${GOLD}" stroke-width="3"/><path d="M${x + 5} ${y - 2}V${y - 10}" stroke="${GOLD}" stroke-width="2.4"/>` + txt(x + 18, y - 20, sl, { size: 15, w: 700, fill: '#6E4300' }); } }
    return svg(16 * 2 + per * (bw + gp) - gp, 16 * 2 + oy + rows * (bh + gp) - gp, s);
  }
  // the card's own picture: place value counters (labeled 1,000 / 100 / 10 / 1, or plain ones under the chart's headings), base ten
  // blocks (thousand cubes, hundred flats, ten rods, cubes; loose or in a chart), a digit chart, or a part-whole model
  function pv3Read(el, opt) {
    if (!el || !el.querySelectorAll) return null; opt = opt || {};
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], A = (e, k) => parseFloat(e.getAttribute(k)) || 0;
    const texts = [...S.querySelectorAll('text')].map(e => ({ s: e.textContent.trim(), x: A(e, 'x'), y: A(e, 'y') }));
    const HD = { Th: 3, H: 2, T: 1, O: 0, Thousands: 3, Hundreds: 2, Tens: 1, Ones: 0 };
    const heads = texts.filter(t => HD[t.s] != null), circles = [...S.querySelectorAll('circle')].map(e => ({ x: A(e, 'cx'), y: A(e, 'cy'), r: A(e, 'r') }));
    const rects = [...S.querySelectorAll('rect')].map(e => ({ x: A(e, 'x'), y: A(e, 'y'), w: A(e, 'width'), h: A(e, 'height') })), polys = S.querySelectorAll('polygon').length;
    // part-whole model: circles r ≈ 34 joined by lines, numbers at their centres
    if (!heads.length && circles.length >= 3 && circles.every(c => c.r >= 20 && c.r <= 70) && S.querySelectorAll('line').length === circles.length - 1 && !rects.length) {
      const top = circles.reduce((a, b) => (b.y < a.y ? b : a)), low = circles.filter(c => c !== top).sort((a, b) => a.x - b.x);
      if (low.some(c => Math.abs(c.y - low[0].y) > 2) || top.y >= low[0].y) return null;
      const at = c => { const t = texts.find(q => Math.abs(q.x - c.x) < c.r && Math.abs(q.y - c.y) < c.r); return t ? t.s : ''; };
      if (texts.length !== [top].concat(low).filter(c => at(c)).length) return null;
      return { pw: true, whole: at(top), parts: low.map(at) };
    }
    if (heads.length >= 2) {   // a chart: columns from the headings
      const hs = heads.slice().sort((a, b) => a.x - b.x), ks = hs.map(h => HD[h.s]);
      if (ks.some((k, i) => i && k !== ks[i - 1] - 1) || ks[ks.length - 1] !== 0 || hs.some(h => Math.abs(h.y - hs[0].y) > 2)) return null;
      const colW = hs.length > 1 ? hs[1].x - hs[0].x : 100, colOf = x => { const i = Math.round((x - hs[0].x) / colW); return i >= 0 && i < hs.length && Math.abs(x - hs[i].x) <= colW / 2 + 1 ? ks[i] : null; };
      const rest = texts.filter(t => HD[t.s] == null);
      // a digit chart: one digit (or one number word) under each heading
      if (!circles.length && rest.length === hs.length && rest.every(t => /^\d$/.test(t.s))) {
        const d = {}; rest.forEach(t => { d[colOf(t.x)] = +t.s; }); if (Object.keys(d).length !== hs.length) return null;
        return { digits: d, hi: ks[0] };
      }
      if (!circles.length && rest.length === hs.length && rest.every(t => /^[a-z -]+$/.test(t.s))) return { words: rest.sort((a, b) => a.x - b.x).map(t => t.s), hi: ks[0] };
      const cnt = {}; ks.forEach(k => { cnt[k] = 0; });
      if (circles.length) {   // counters: by their label, else by their column
        const labs = rest.filter(t => /^(?:1,000|1000|100|10|1)$/.test(t.s));
        if (rest.length !== labs.length) return null;
        if (labs.length && labs.length !== circles.length) return null;
        for (const c of circles) { const k = colOf(c.x); if (k == null) return null;
          if (labs.length) { const lb = labs.find(t => Math.abs(t.x - c.x) < c.r && Math.abs(t.y - c.y) < c.r + 2); if (!lb || String(10 ** k) !== lb.s.replace(/,/g, '')) return null; }
          cnt[k]++; }
        return { cnt, hi: ks[0], counters: true, gray: !labs.length };
      }
      // blocks in a chart: the items in each column (not its cells); a thousand cube is 2 polygons and a front square
      if (rest.length) return null;
      const cellW = colW - 4, items = rects.filter(r => !(r.w >= cellW - 2 && (r.h >= 30)));
      for (const r of items) { const k = colOf(r.x + r.w / 2); if (k == null) return null; cnt[k]++; }
      if (polys !== 2 * (cnt[3] || 0)) return null;
      return { cnt, hi: ks[0], blocks: true };
    }
    if (heads.length) return null;
    // loose counters, labeled (opt.cells: each counter may sit in its own small square of a grid)
    const inCells = opt.cells && rects.length === circles.length && rects.every(r => r.w < 50 && r.h < 50) && circles.every(c => rects.some(r => c.x > r.x && c.x < r.x + r.w && c.y > r.y && c.y < r.y + r.h));
    if (circles.length && (!rects.length || inCells) && !polys) {
      if (texts.length !== circles.length) return null; const cnt = {};
      for (const c of circles) { const lb = texts.find(t => Math.abs(t.x - c.x) < c.r && Math.abs(t.y - c.y) < c.r + 2); if (!lb) return null;
        const k = { '1,000': 3, 1000: 3, 100: 2, 10: 1, 1: 0 }[lb.s]; if (k == null) return null; cnt[k] = (cnt[k] || 0) + 1; }
      return { cnt, hi: Math.max(...Object.keys(cnt).map(Number)), counters: true, loose: true };
    }
    // loose base ten blocks: flats (big squares), rods (10 to 1), cubes (small squares); no text, no thousand cubes
    if (!circles.length && !polys && !texts.length && rects.length) {
      const sq = rects.filter(r => Math.abs(r.w - r.h) < 1), unit = Math.min(...rects.map(r => Math.min(r.w, r.h)));
      const cnt = { 2: 0, 1: 0, 0: 0 };
      for (const r of rects) { const a = Math.max(r.w, r.h) / Math.min(r.w, r.h), big = Math.max(r.w, r.h);
        if (Math.abs(r.w - r.h) < 1 && big >= 40) cnt[2]++; else if (a > 8.5 && a < 11.5) cnt[1]++; else if (Math.abs(r.w - r.h) < 1 && big <= 25) cnt[0]++; else return null; }
      if (!sq.length && !cnt[1]) return null;
      return { cnt, hi: 2, blocks: true, loose: true };
    }
    return null;
  }
  const pv3Arr = (c, hi) => Array.from({ length: hi + 1 }, (_, k) => c[k] || 0);
  // the card's equations, drawn as text with empty answer boxes ("250 = 200 + [ ]"), one row each (a row ending in = or + goes on
  // in the next row): a list of token lists ('_' is a box), or null
  function pv3Eqs(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], A = (e, k) => parseFloat(e.getAttribute(k)) || 0, tg = e => e.tagName.toLowerCase();
    if (S.querySelectorAll('circle, line, path, polygon, polyline, ellipse, image').length) return null;
    const kids = [...S.children], rows = kids.length && kids.every(e => tg(e) === 'svg') ? kids.sort((a, b) => A(a, 'y') - A(b, 'y')) : [S];
    const eqs = []; let cur = [];
    for (const row of rows) {
      const its = [];
      for (const e of row.children) {
        if (tg(e) === 'text') its.push({ x: A(e, 'x'), s: e.textContent.trim() });
        else if (tg(e) === 'rect' && e.hasAttribute('data-cell')) its.push({ x: A(e, 'x') + A(e, 'width') / 2, s: '_' });
        else return null; }
      if (!its.length || its.some(q => !/^(?:\d{1,3}(?:,\d{3})+|\d+|=|\+|_)$/.test(q.s))) return null;
      cur = cur.concat(its.sort((a, b) => a.x - b.x).map(q => q.s));
      if (!/^[=+]$/.test(cur[cur.length - 1])) { eqs.push(cur); cur = []; } }
    return cur.length || !eqs.length ? null : eqs;
  }
  // an expression "300 + + 1" or "+ +" into parts: numbers or null (a blank)
  function pv3Expr(e) {
    e = e.trim(); if (!/^[\d,+ ]*$/.test(e) || !/\+/.test(e)) return null;
    const ps = e.split('+').map(x => x.trim());
    if (ps.some(x => x && !/^(?:\d{1,3}(?:,\d{3})+|\d+)$/.test(x))) return null;
    return ps.map(x => x ? +x.replace(/,/g, '') : null);
  }
  // the column of each part: one part per place from the biggest, or one per non-zero digit
  function pv3Cols(N, parts) {
    const places = []; for (let k = N.hi; k >= 0; k--) places.push(k);
    const nz = places.filter(k => N.d[k]);
    const cols = parts.length === places.length ? places : parts.length === nz.length ? nz : null; if (!cols) return null;
    if (parts.some((p, i) => p != null && (p % 10 ** cols[i] || p === 0))) return null;
    return cols;
  }
  T.push({ id: 'place-value-3-4-digit', match(t, ctx) {
    ctx = ctx || {}; const card = ctx.card || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, ''); if (!/^(K|[1-5])$/.test(G)) return null;
    const gn = G === 'K' ? 0 : +G, el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null;
    const tagEl = el ? el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s+/g, ' ').replace(/[“”]/g, '"').replace(/’/g, "'").trim();
    { let q;   // two cards that are plain unit facts under the words: "Tiny says: I have ten hundreds. 10 hundreds =", "Mo counts: 8 hundred, 9 hundred, 10 hundred."
      if ((q = /^[A-Z][a-z]+ says: "I have ten (hundreds|tens)\." Write the number another way\. (10 \1 =)$/.exec(t))) t = q[2];
      else if ((q = /^[A-Z][a-z]+ counts: 8 hundred, 9 hundred, 10 hundred\. What is 10 hundred\? 10 hundred is \.$/.exec(t))) t = '10 hundreds ='; }
    if (/[<>×÷−]|\d\.\d|\b(?:true|false|tiny|says?|correct|right|wrong|explain|why|because|compare|greater|less|more|fewer|round|riyals?|dh|QR|cm|kg|ml|km|mm|missing digits?|cards?|odd|even|multiple)\b/i.test(t)) return null;
    const quick = ctx.mode === 'quick', cardTx = [card.tp || ''].concat(card.make || [], card.see || []).join(' ');
    const NUM = '((?:\\d{1,3}(?:,\\d{3})+|\\d+))';
    const pic = () => pv3Read(el);
    const usesCounters = /counters?/i.test(t) || /place value counters/i.test(cardTx) && !/base (?:10|ten)|flats?|rods?/i.test(t);
    const tool = v => gn >= 4 || v >= 1000 || usesCounters || G === '' ? 'counters' : /base (?:10|ten)|flats?|rods?|pieces/i.test(t + ' ' + cardTx) || gn <= 3 ? 'blocks' : 'counters';
    let K = null, m;
    // ---- counts: "3 hundreds, 4 tens and 2 ones", "4 thousands, 0 hundreds, 6 tens, 2 ones", "3 tens, 8 ones and 4 hundreds", "3 hundred-counters"
    const CNT = '(\\d{1,2}) (thousand|hundred|ten|one)s?(?:-counters?)?';
    const counts = s => { const re = new RegExp(`^${CNT}((?:(?:,| and|, and)? ${CNT})*)$`); if (!re.test(s)) return null;
      const c = {}, order = []; for (const q of s.matchAll(new RegExp(CNT, 'g'))) { const k = { thousand: 3, hundred: 2, ten: 1, one: 0 }[q[2]]; if (c[k] != null) return null; c[k] = +q[1]; order.push(k); }
      const v = Object.keys(c).reduce((a, k) => a + c[k] * 10 ** k, 0); if (!(v >= 100 && v <= 9999)) return null;
      return { c, v, mixed: order.some((k, i) => i && k > order[i - 1]), big: Object.values(c).some(n => n > 9) }; };
    const CNTS = `(${CNT}(?:(?:,| and|, and)? ${CNT})*)`;
    if ((m = new RegExp(`^(?:Write the number:? |Write the numeral:? |What number is shown\\? |Count the candies\\. |What is the number\\? )?${CNTS}(?:\\.|,)?(?: (?:=|is \\.|Write the number\\.|What is the number\\?|How many\\?|The number is \\.?|The number is))*$`).exec(t)) && counts(m[1]) && !pv3One10(counts(m[1]).c)) K = { k: 'compose', items: [counts(m[1])] };   // "10 tens =" is a unit fact
    else if ((m = new RegExp(`^([A-Z][a-z]+) has ${CNTS}\\. What is \\1's number\\?$`).exec(t)) && counts(m[2])) K = { k: 'compose', items: [counts(m[2])], who: m[1] };
    else if ((m = new RegExp(`^${CNTS}\\. Circle:? ${NUM}, ${NUM} or ${NUM}\\?$`).exec(t)) && counts(m[1])) { const ch = [m[m.length - 3], m[m.length - 2], m[m.length - 1]]; if (ch.every(x => pv3N(x, 10))) K = { k: 'compose', items: [counts(m[1])], circle: true }; }
    else if ((m = new RegExp(`^What number is shown\\? ${CNTS} ${NUM} \\+ ${NUM}(?: \\+ ${NUM})?(?: \\+ ${NUM})? =$`).exec(t)) && counts(m[1])) {
      const it = counts(m[1]), ps = [...t.slice(t.indexOf(m[1]) + m[1].length).matchAll(/(?:\d{1,3}(?:,\d{3})+|\d+)/g)].map(x => +x[0].replace(/,/g, ''));
      if (!it.big && !it.mixed && ps.reduce((a, b) => a + b, 0) === it.v) K = { k: 'compose', items: [it], exp: true }; }
    else if ((m = /^Write the numbers?\. (.+ =)$/.exec(t))) {
      const segs = m[1].split(' =').map(x => x.trim()).filter(Boolean), its = segs.map(counts);
      if (segs.length >= 2 && its.every(Boolean)) K = { k: 'compose', items: its }; }
    // ---- from the parts: "Write the numeral for 600 + 5.", "8,000 + 200 + 60 + 3 =", "Find the whole. = 700 + 5 = 60 + 2 + 400"
    const partsOf = e => { const ps = pv3Expr(e); if (!ps || ps.some(p => p == null) || ps.length < 2) return null;
      const v = ps.reduce((a, b) => a + b, 0); if (!(v >= 100 && v <= 9999)) return null;
      const ks = ps.map(p => { const k = String(p).length - 1; return p % 10 ** k === 0 && p / 10 ** k <= 9 ? k : null; });
      if (ks.some(k => k == null) || new Set(ks).size !== ks.length) return null;
      const c = {}; ps.forEach((p, i) => { c[ks[i]] = p / 10 ** ks[i]; });
      return { c, v, ps, mixed: ks.some((k, i) => i && k > ks[i - 1]) }; };
    if (!K) {
      if ((m = /^Write the numeral for ([\d,+ ]+)\.$/.exec(t)) && partsOf(m[1])) K = { k: 'fromExp', items: [partsOf(m[1])] };
      else if ((m = /^(?:Write the number in standard form\. |What number is shown\? )?([\d,+ ]+) =$/.exec(t)) && partsOf(m[1])) K = { k: 'fromExp', items: [partsOf(m[1])] };
      else if ((m = /^What number is shown\? ([\d,+ ]+) =$/.exec(t))) {   // 1,000 + 1,300 + 40 + 2 = (one part is not a single digit)
        const ps = pv3Expr(m[1]), v = ps && ps.every(p => p != null) ? ps.reduce((a, b) => a + b, 0) : 0, N = pv3N(String(v));
        const cols = N && ps.length === N.hi + 1 ? pv3Cols(N, ps) : null;
        if (cols) { const c = {}; ps.forEach((p, i) => { c[cols[i]] = p / 10 ** cols[i]; }); if (Object.values(c).some(n => n > 9) && Object.values(c).every(n => n <= 19)) K = { k: 'fromExp', items: [{ c, v, ps, big: true }] }; } }
      else if ((m = /^Find the whole\. ((?:= [\d,+ ]+ ?)+)$/.exec(t))) { const its = m[1].split('=').map(x => x.trim()).filter(Boolean).map(partsOf); if (its.length && its.every(Boolean)) K = { k: 'fromExp', items: its }; }
    }
    // ---- number words
    if (!K) {
      if ((m = new RegExp(`^Write ${NUM} in words\\.?$`).exec(t)) && pv3N(m[1])) K = { k: 'n2w', N: pv3N(m[1]) };
      else if ((m = /^Write the numeral for ([a-z ,-]+)\.$/.exec(t)) && pv3FromWords(m[1]) >= 100) K = { k: 'w2n', items: [{ w: m[1], N: pv3N(String(pv3FromWords(m[1]))) }] };
      else if ((m = /^Circle the numeral for ([a-z ,-]+)\. (\d+)$/.exec(t)) && pv3FromWords(m[1]) >= 100 && el) {   // the choices are chips with no gap between them
        const ch = [...el.querySelectorAll('.sch')].map(x => x.textContent.trim()), v = pv3FromWords(m[1]);
        if (ch.length >= 2 && ch.length <= 4 && ch.join('') === m[2] && ch.every(x => /^\d+$/.test(x)) && ch.includes(String(v))) K = { k: 'w2n', items: [{ w: m[1], N: pv3N(String(v)) }], choices: true }; }
      else if ((m = /^Write the number\. ((?:[a-z ,-]+: ?)+)$/.exec(t))) { const ws = m[1].split(':').map(x => x.trim()).filter(Boolean), vs = ws.map(pv3FromWords);
        if (ws.length >= 2 && vs.every(v => v >= 100)) K = { k: 'w2n', items: ws.map((w, i) => ({ w, N: pv3N(String(vs[i])) })) }; }
    }
    // ---- the value of a digit, the digit in a place, how many
    if (!K) {
      let D = null, NS = null, opts = null;
      if ((m = new RegExp(`^What is the (\\d) (?:worth )?in ${NUM}(?: worth)?\\?(?: (.+)\\?)?$`).exec(t))) { D = m[1]; NS = m[2]; opts = m[3]; }
      else if ((m = new RegExp(`^(?:What is|Write) the value of the (\\d) in ${NUM}(?:\\?|\\.)(?: The \\1 is worth)?$`).exec(t))) { D = m[1]; NS = m[2]; }
      else if ((m = new RegExp(`^The value of the (\\d) in ${NUM} is \\.$`).exec(t))) { D = m[1]; NS = m[2]; }
      else if ((m = new RegExp(`^What is the value of the (\\d) in ${NUM}\\? (a\\) .+)$`).exec(t))) { D = m[1]; NS = m[2]; opts = m[3]; }
      else if ((m = new RegExp(`^Circle the value of the (\\d) in ${NUM}\\. (?:\\2 )?(\\d+)$`).exec(t))) { D = m[1]; NS = m[2]; opts = m[3]; }
      if (D != null) { const N = pv3N(NS); if (N) { const ks = Object.keys(N.d).filter(k => String(N.d[k]) === D).map(Number);
        const okOpts = !opts || (() => { const want = [0, 1, 2, 3].filter(k => k <= N.hi).map(k => fmt(+D * 10 ** k)); const o = opts.replace(/[a-d]\)\s*/g, ' ').replace(/,? or /g, ' ').replace(/,\s/g, ' ').trim();
          if (/^\d+$/.test(o)) return want.slice(0, 3).join('') === o || want.join('') === o; return o.split(/\s+/).every(x => want.includes(x)); })();
        if (ks.length === 1 && D !== '0' && okOpts) K = { k: 'value', items: [{ N, D: +D, at: ks[0] }], opts: !!opts }; } }
      if (!K && (m = /^(?:What is the value of the (\d) in each number\?|Write the value of the (\d)\.) ((?:(?:\d{1,3}(?:,\d{3})+|\d+): ?)+)$/.exec(t))) {
        const D2 = +(m[1] || m[2]), ns = m[3].split(':').map(x => x.trim()).filter(Boolean).map(x => pv3N(x));
        if (ns.length >= 2 && ns.every(N => N && Object.values(N.d).filter(d => d === D2).length === 1)) K = { k: 'value', items: ns.map(N => ({ N, D: D2, at: +Object.keys(N.d).find(k => N.d[k] === D2) })) }; }
      if (!K && (m = new RegExp(`^What digit is in the (thousands|hundreds|tens|ones) place of ${NUM}\\?$`).exec(t))) { const N = pv3N(m[2]), k = { thousands: 3, hundreds: 2, tens: 1, ones: 0 }[m[1]]; if (N && k <= N.hi) K = { k: 'digit', N, at: k }; }
      if (!K && ((m = new RegExp(`^How many (thousands|hundreds) (?:are )?in ${NUM}\\?$`).exec(t)) || (m = new RegExp(`^${NUM} has (thousands|hundreds)$`).exec(t)))) {
        const N = pv3N(/\d/.test(m[1]) ? m[1] : m[2]), k = { thousands: 3, hundreds: 2 }[/\d/.test(m[1]) ? m[2] : m[1]];
        if (N && k === N.hi) K = { k: 'digit', N, at: k, many: true }; }
    }
    // ---- how many of each place: "325 = 300 + 20 + 5. Complete. 325 has hundreds tens ones", "2,348 is equal to 2 thousands, hundreds, tens and ones."
    if (!K) {
      if ((m = new RegExp(`^${NUM} = ([\\d,+ ]+)\\. Complete(?: the sentences)?\\. \\1 has hundreds,? tens,? (?:and )?ones\\.?((?: \\d (?:hundreds|tens|ones) = \\.)*)$`).exec(t))) {
        const N = pv3N(m[1]), ps = pv3Expr(m[2]);
        if (N && N.hi === 2 && ps && ps.every(p => p != null) && ps.length === 3 && ps.every((p, i) => p === N.d[2 - i] * 10 ** (2 - i))) {
          const tail = [...m[3].matchAll(/(\d) (hundreds|tens|ones) = \./g)];
          if (tail.every((q, i) => q[2] === ['hundreds', 'tens', 'ones'][i] && +q[1] === N.d[2 - i]) && (!tail.length || tail.length === 3)) K = { k: 'has', N, places: [2, 1, 0], vals: !!tail.length }; } }
      else if ((m = new RegExp(`^Complete\\. ${NUM} is equal to (\\d) thousands, hundreds, tens and ones\\.$`).exec(t))) {
        const N = pv3N(m[1]); if (N && N.hi === 3 && N.d[3] === +m[2]) K = { k: 'has', N, places: [2, 1, 0] }; }
    }
    // ---- unit facts: "1 hundred = tens", "100 = tens", "800 = hundreds", "10 hundreds =", "30 hundreds = thousands", "13 tens = hundred + tens"
    if (!K) {
      const KN = { thousand: 3, hundred: 2, ten: 1, one: 0 }, U = '(thousand|hundred|ten|one)s?';
      const unit = (n, a, b, rev) => { const V = n * 10 ** a; if (!(V >= 100 && V <= 9999) || Math.abs(a - b) !== 1) return null; if (b < a) return { k: 'units', n, a, b, V }; return V % 10 ** b ? null : { k: 'units', n, a, b, V, up: true }; };
      const one = s => { let q;
        if ((q = new RegExp(`^(\\d{1,2}) ${U} (?:=|is equal to) ${U}$`).exec(s))) return unit(+q[1], KN[q[2]], KN[q[3]]);
        if ((q = new RegExp(`^${NUM} = ${U}$`).exec(s))) { const N = pv3N(q[1]), b = KN[q[2]]; if (!N || N.v % 10 ** N.hi) return null; return N.hi - b === 1 ? unit(N.d[N.hi], N.hi, b) : null; }
        if ((q = new RegExp(`^(\\d{1,2}) ${U} =$`).exec(s))) { const a = KN[q[2]], n = +q[1]; return n >= 10 ? unit(n, a, a + 1) && Object.assign(unit(n, a, a + 1), { num: true }) : null; }
        return null; };
      // "There are hundreds in 6,000. 8,000 = hundreds = 50 hundreds" (three facts)
      if ((m = new RegExp(`^Complete\\. There are hundreds in ${NUM}\\. ${NUM} = hundreds = (\\d{2}) hundreds$`).exec(t))) {
        const A1 = pv3N(m[1]), A2 = pv3N(m[2]), u3 = unit(+m[3], 2, 3);
        if (A1 && A2 && A1.hi === 3 && A2.hi === 3 && !(A1.v % 1000) && !(A2.v % 1000) && A1.d[3] > 1 && u3) K = { k: 'units', items: [unit(A1.d[3], 3, 2), Object.assign(unit(A2.d[3], 3, 2), { V: A2.v }), Object.assign(u3, { num: true, lead: true })] }; }
      // counters on the card: "Count the 100-counters. Complete. There are hundreds. 10 hundreds = thousand", "Count the hundreds. Complete. hundreds = thousands"
      else if ((m = /^Count the (?:100-counters|hundreds)\. Complete\. (?:There are hundreds\. (\d{2}) hundreds = thousands?|hundreds = thousands)$/.exec(t))) {
        const r = pv3Read(el, { cells: true }), n = r && r.loose && r.counters && Object.keys(r.cnt).length === 1 ? r.cnt[2] : 0, u = n ? unit(n, 2, 3) : null;
        if (u && (!m[1] || +m[1] === n)) K = { k: 'units', items: [u], fromPic: true }; }
      // ten rods on the card: "Count the tens. How many groups of 100 can you make? tens group of 100 and tens left"
      else if (/^Count the tens\. (?:How many groups of 100 can you make\? tens group of 100 and tens left|Make groups of 100\. Complete\. hundred tens left)$/.test(t)) {
        const r = pv3Read(el), n = r && r.blocks && r.loose && !r.cnt[2] && !r.cnt[0] ? r.cnt[1] : 0;
        if (n > 10 && n < 20) K = { k: 'units13', n, fromPic: true }; }
      else if ((m = /^(?:Complete\. )?((?:\d{1,2} [a-z]+s? (?:=|is equal to) [a-z]+s?|(?:\d{1,3}(?:,\d{3})+|\d+) = [a-z]+s?|\d{1,2} [a-z]+s? =)(?: (?:\d{1,2} [a-z]+s? (?:=|is equal to) [a-z]+s?|(?:\d{1,3}(?:,\d{3})+|\d+) = [a-z]+s?|\d{1,2} [a-z]+s? =))*)$/.exec(t))) {
        const segs = m[1].match(/\d{1,2} [a-z]+s? (?:=|is equal to) [a-z]+s?|(?:\d{1,3}(?:,\d{3})+|\d+) = [a-z]+s?|\d{1,2} [a-z]+s? =/g), its = segs.map(one);
        if (its.every(Boolean) && its.length <= 2) K = { k: 'units', items: its }; }
      else if ((m = new RegExp(`^How many ${U} make (1 hundred|1 thousand|${NUM})\\?$`).exec(t))) { const b = KN[m[1]], N = /^1 /.test(m[2]) ? { v: m[2] === '1 hundred' ? 100 : 1000 } : pv3N(m[2]);
        const a = N && Math.round(Math.log10(N.v)); if (N && 10 ** a === N.v && a - b === 1) K = { k: 'units', items: [unit(1, a, b)] }; }
      else if ((m = new RegExp(`^How many tens are in ${NUM}\\? (?:${NUM} = tens ?)+$`).exec(t))) { const its = [...t.matchAll(/(\d{3}) = tens/g)].map(q => one(`${q[1]} = tens`)); if (its.length && its.every(Boolean)) K = { k: 'units', items: its }; }
      else if ((m = new RegExp(`^(?:Complete\\. )?There are hundreds in ${NUM}\\.$`).exec(t))) { const N = pv3N(m[1]); if (N && N.hi === 3 && N.v % 1000 === 0) K = { k: 'units', items: [Object.assign(unit(N.d[3], 3, 2), {})] }; }
      else if ((m = /^(\d{2}) tens (?:=|is) 1 hundred (?:\+|and) tens$/.exec(t)) && +m[1] > 10 && +m[1] < 20) K = { k: 'units13', n: +m[1] };
      else if ((m = /^(\d{2}) tens = hundred \+ tens$/.exec(t)) && +m[1] > 10 && +m[1] < 20) K = { k: 'units13', n: +m[1] };
      else if ((m = /^How many thousands\? (\d{2}) hundreds = thousands The number is$/.exec(t))) { const u = unit(+m[1], 2, 3); if (u) K = { k: 'units', items: [u], num: true }; }
    }
    // ---- equations drawn on the card ("Complete." / "Find the missing numbers."): "328 = [ ] + 20 + 8", "[ ] = 900 + 40"
    let more = null;
    if (!K && /^(?:Complete|Find the missing numbers)\.$/.test(t)) {
      const eqs = pv3Eqs(el), sides = eqs && eqs.map(q => { const i = q.indexOf('='); return i === 1 && q.lastIndexOf('=') === 1 && q.length >= 5 && q.slice(2).every((x, j) => (j % 2 ? x === '+' : x !== '+')) ? { l: q[0], r: q.slice(2) } : null; });
      if (sides && sides.every(Boolean)) {
        if (sides.every(q => q.l === '_' && !q.r.includes('_'))) { const its = sides.map(q => partsOf(q.r.join(' '))); if (its.every(Boolean)) K = { k: 'fromExp', items: its }; }
        else if (sides.every(q => q.l !== '_' && q.r.filter(x => x === '_').length === 1)) {
          const strs = sides.map(q => `${q.l} = ${q.r.map(x => x === '_' ? '' : x).join(' ').replace(/\s+/g, ' ').trim()}`);
          const ok = sides.every(q => { const N = pv3N(q.l), ex = pv3Expr(q.r.map(x => x === '_' ? '' : x).join(' ')), cols = N && ex ? pv3Cols(N, ex) : null;
            return cols && ex.every((p, i) => p == null || p === N.d[cols[i]] * 10 ** cols[i]); });
          if (ok) { t = strs[0]; more = sides.slice(1).map(q => `${q.l} = ${q.r.map(x => x === '_' ? '?' : x).join(' ')}`); if (!more.length) more = null; } }
        if (!K && !more && !sides.every(q => q.l !== '_')) return null;
      } else if (eqs) return null;
    }
    // ---- partition and flexible partition: "Partition 343.", "Write 762 in expanded form. + +", "738 = 700 + + 8", "461 = 300 + + 1"
    if (!K) K = (() => { let K = null;
      let N = null, ex = null, words = false, told = null, pw = false, given = null;
      const TOLD = /^(?:[A-Z][a-z]+ exchanges|Exchange) 1 (thousand|hundred|ten) for 10 (hundreds|tens|ones)\. /;
      let s = t; const tm = TOLD.exec(s); if (tm) { told = { thousand: 3, hundred: 2, ten: 1 }[tm[1]]; if ({ hundreds: 2, tens: 1, ones: 0 }[tm[2]] !== told - 1) return null; s = s.slice(tm[0].length); }
      s = s.replace(/^Complete\. /, '');
      if ((m = new RegExp(`^(?:Put the counters in order\\. )?Partition ${NUM}\\.(?: Write the parts\\.)?(?: Complete the part-whole model\\.)?(?: ${CNTS})?(?: ${NUM} = ([+ ]+))?$`).exec(s))) {
        N = pv3N(m[1]); if (!N) return null; const cs = m[2] ? counts(m[2]) : null; if (m[2] && (!cs || cs.v !== N.v || cs.mixed)) return null;
        const tail = m[m.length - 1], tn = m[m.length - 2]; if (tail) { if (tn !== m[1]) return null; ex = pv3Expr(tail); }
        pw = /part-whole/.test(s); if (pw) { const r = pic(); if (r && r.pw) { if (r.whole !== N.s || r.parts.some(Boolean)) return null; ex = r.parts.map(() => null); } }
        if (!ex && !pw) { const r = pic(); if (r && r.pw) { if (r.whole !== N.s || r.parts.some(Boolean)) return null; ex = r.parts.map(() => null); pw = true; } }
      } else if ((m = new RegExp(`^(?:1\\. )?Write ${NUM} in expanded form\\.(?: (?:2\\. Write it in words|Then write it in words)\\.)?(?: \\1 =)?( [\\d,+ ]+)?$`).exec(s))) {
        N = pv3N(m[1]); words = /words/.test(s); ex = m[2] ? pv3Expr(m[2]) : null; if (m[2] && !ex) return null;
      } else if ((m = new RegExp(`^(?:${NUM} = [\\d,+ ]+ )?${NUM} = ([\\d,+ ]+)$`).exec(s))) {
        N = pv3N(m[2]); ex = pv3Expr(m[3]); if (!ex || !ex.some(p => p == null)) return null;
        if (m[1] && m[1] !== m[2]) return null;
      } else if ((m = /^(?:(?:\d{1,3}(?:,\d{3})+|\d+) has 0 (?:hundreds|tens|ones)\. |There are 0 (?:hundreds|tens|ones)(?: and 0 (?:hundreds|tens|ones))?\. |The parts can be in any order\. )?Complete the part-whole model\.$/.exec(s))) {
        const r = pic(); if (!r || !r.pw) return null; pw = true;
        if (!r.whole && r.parts.every(Boolean)) { const ps = r.parts.map(p => +p.replace(/,/g, '')), v = ps.reduce((a, b) => a + b, 0), it = partsOf(r.parts.join(' + ')); if (!it) return null; return { k: 'fromExp', items: [it], pw: true }; }
        N = pv3N(r.whole); if (!N) return null;
        given = r.parts.map(p => p ? +p.replace(/,/g, '') : null); if (given.some(p => p != null && !(p > 0))) return null; ex = given;
      } else return null;
      if (!N) return null;
      if (!ex) ex = Object.keys(N.d).map(Number).filter(k => N.d[k]).sort((a, b) => b - a).map(() => null);
      // the given parts: all digit values (a partition), or one or two not (a flexible partition)
      const canon = k => N.d[k] * 10 ** k, nzK = Object.keys(N.d).map(Number).filter(k => N.d[k]).sort((a, b) => b - a);
      const gv = ex.filter(p => p != null), blanks = ex.filter(p => p == null).length;
      if (!blanks) return null;
      if (pw && given && gv.every(p => nzK.some(k => canon(k) === p)) && new Set(gv).size === gv.length && ex.length === nzK.length) {   // parts in any order
        K = { k: 'part', N, ex, pw: true };
      } else {
        const cols = pv3Cols(N, ex); if (!cols) return null;
        const flex = ex.some((p, i) => p != null && p !== canon(cols[i])) || told != null;
        if (!flex) K = { k: 'part', N, ex, cols, pw, words };
        else {
          // the count in each column after the exchanges: one blank takes the rest; two blanks only when the card says which exchange
          const cnt = {}; cols.forEach((c, i) => { if (ex[i] != null) cnt[c] = ex[i] / 10 ** c; });
          const bl = cols.filter((c, i) => ex[i] == null);
          if (bl.length === 1) { const rest = N.v - gv.reduce((a, b) => a + b, 0); if (rest <= 0 || rest % 10 ** bl[0]) return null; cnt[bl[0]] = rest / 10 ** bl[0]; }
          else if (told != null && bl.length === 2 && bl.includes(told) && bl.includes(told - 1)) { cnt[told] = N.d[told] - 1; cnt[told - 1] = (N.d[told - 1] || 0) + 10; if (cnt[told] < 0) return null; }
          else return null;
          if (cols.reduce((a, c) => a + cnt[c] * 10 ** c, 0) !== N.v) return null;
          // the exchanges, from the biggest column: x of column c go down as 10x of c - 1
          const steps = []; let carry = 0;
          for (let c = N.hi; c >= 0; c--) { const avail = (N.d[c] || 0) + 10 * carry, p = cnt[c] || 0, x = avail - p; if (x < 0 || (c === 0 && x)) return null; if (x) steps.push({ c, x, avail }); carry = x; }
          if (!steps.length || steps.length > 2) return null;
          if (told != null && !steps.some(q => q.c === told)) return null;
          K = { k: 'flex', N, ex, cols, cnt, steps, told, pw };
        }
      }
      if (K && words) K.words = true;
      return K;
    })();
    if (more) { if (!K || K.k !== 'part' || K.pw) return null; K.more = more; }
    // ---- the card's own picture
    if (!K) {
      const PICQ = /^(?:(?:The pieces are mixed up|The counters are (?:mixed up|not in a chart|all gray|gray)|There are no (?:hundreds|tens|ones))\. )?(?:What number is shown(?: in the place value chart)?\?|Write the number shown\.|Count the hundreds\.|Write the numeral\.|What is the number\?|Complete\.)(?: (?:hundreds tens ones|thousands hundreds tens ones))?(?: (?:The number is ?\.?|\+ \+ =|\+ \+ \+ =|Partition it\.|Complete the part-whole model\.|It is \+ \+ \.|It is \+ \+ \+ \.))*$/;
      const PIC2 = /^1\. Write the numeral\. 2\. Write it in expanded form\.(?: \+)+$/;
      if (PICQ.test(t) || PIC2.test(t)) {
        const r = pic(); if (!r || r.pw) return null;
        let c = null, hi = 0;
        if (r.digits) { if (!/^(?:1\. )?(?:What number is shown|Write the numeral)/.test(t)) return null; c = r.digits; hi = r.hi; }
        else if (r.words) return null;
        else { c = r.cnt; hi = Math.max(...Object.keys(c).map(Number).filter(k => c[k])); }
        const v = Object.keys(c).reduce((a, k) => a + c[k] * 10 ** k, 0);
        if (!(v >= 100 && v <= 9999) || Object.values(c).some(n => n > 9)) return null;
        if (/^Count the hundreds/.test(t) && Object.keys(c).some(k => +k !== 2 && c[k])) return null;
        if (/^Complete\.$/.test(t) || /^Complete\. (?!hundreds|thousands)/.test(t) && !/It is/.test(t)) return null;
        if (/There are no (hundreds|tens|ones)/.test(t)) { const k = { hundreds: 2, tens: 1, ones: 0 }[/There are no (\w+)/.exec(t)[1]]; if (c[k]) return null; }
        K = { k: 'pic', c, hi: Math.max(hi, r.hi || 0, String(v).length - 1), r, v,
          exp: /\+ \+|expanded|It is/.test(t), part: /Partition it|part-whole/.test(t), sum: /\+ \+ =|\+ \+ \+ =/.test(t), counts: /hundreds tens ones/.test(t) };
      }
      else if ((m = /^Draw (counters|base 10) to show ((?:\d{1,3}(?:,\d{3})+|\d+))\.(?: tens| [a-z ,-]+)?$/.exec(t)) && pv3N(m[2])) {
        const N = pv3N(m[2]), wt = t.slice(m[0].indexOf(m[2]) + m[2].length + 1).trim();
        if (wt && wt !== 'tens' && pv3FromWords(wt) !== N.v) return null;
        K = { k: 'draw', N, blk: m[1] !== 'counters' };
      }
    }
    if (!K) return null;
    return pv3Steps(K, { quick, G, gn, tool, t });
  } });
  // one place only, a whole number of the next place: "10 tens", "30 hundreds"
  function pv3One10(c) { const ks = Object.keys(c).filter(k => c[k]); return ks.length === 1 && c[ks[0]] >= 10 && c[ks[0]] % 10 === 0; }
  function pv3Steps(K, o) {
    const { quick } = o, make = [], see = []; let qk = null;
    const blkOK = v => o.tool(v) === 'blocks' && v < 1000;
    const toolW = blk => blk ? 'base ten blocks' : 'place value counters';
    const chartOf = (N, extra) => { const cells = {}; for (let k = N.hi; k >= 0; k--) cells[k] = String(N.d[k] || 0); return Object.assign(cells, extra || {}); };
    const zeros = N => { const z = []; for (let k = N.hi - 1; k >= 0; k--) if (!N.d[k]) z.push(k); return z; };
    const partsOf = N => Object.keys(N.d).map(Number).filter(k => N.d[k]).sort((a, b) => b - a).map(k => fmt(N.d[k] * 10 ** k));
    const out = (extra) => Object.assign({ type: 'place-value-3-4-digit', kind: K.k, make: quick ? [] : make, see: quick ? [qk || see[0]] : see, full: o.gn <= 3 }, extra || {});
    if (K.k === 'compose' || K.k === 'fromExp') {
      const it = K.items[0], c = it.c, v = it.v, N = pv3N(String(v)), hiC = Math.max(...Object.keys(c).map(Number)), hi = Math.max(N.hi, hiC), blk = blkOK(v) && hi <= 2;
      const z = []; for (let k = N.hi - 1; k >= 0; k--) if (!c[k] && !(it.big && N.d[k])) z.push(k);
      const raw = pv3Arr(c, hi), big = Object.keys(c).map(Number).filter(k => c[k] > 9).sort((a, b) => a - b);
      const from = K.k === 'fromExp' ? (it.ps.length > 1 ? `${it.ps.map(fmt).join(' + ')}` : '') : '';
      const sayC = !blk && K.k === 'compose' && /counters?/i.test(o.t) ? pv3List(Object.keys(c).map(Number).filter(k => c[k]).sort((a, b) => b - a).map(k => `${c[k]} ${pv3Nm(k, 1)} ${c[k] === 1 ? 'counter' : 'counters'}`)) : pv3Say(c, blk);
      make.push({ text: `${K.k === 'fromExp' ? `Make each part with ${toolW(blk)}: ` : 'Take '}${sayC}.${it.mixed ? '' : ' Put them on a place value chart.'}`, pic: () => pvPic(raw, { blocks: blk }) });
      if (it.mixed) make.push({ text: 'Put each one in its own column, biggest on the left.' });
      // exchanges from the smallest column up, with the counts so far (14 ones make 1 more ten: then 22 tens)
      const run = Object.assign({}, c), exs = [];
      for (let k = 0; k <= hi; k++) { const n = run[k] || 0; if (n > 9) { const g = Math.floor(n / 10), arr = pv3Arr(run, Math.max(hi, k + 1)); exs.push({ k, n, g, arr }); run[k] = n - 10 * g; run[k + 1] = (run[k + 1] || 0) + g; } }
      exs.forEach(q => { make.push({ text: `There are ${q.n} ${pv3Nm(q.k, q.n)}. Exchange ${q.g * 10} ${pv3Nm(q.k, 2)} for ${q.g} ${pv3Nm(q.k + 1, q.g)}.`, pic: q.g === 1 && q.arr.every(x => x <= 30) ? () => pvPic(q.arr, { blocks: blk, ring: q.k }) : undefined }); });
      z.forEach(k => make.push({ text: `There are no ${pv3Nm(k, 2)}. The ${pv3Nm(k, 2)} column stays empty.` }));
      make.push({ text: `Count each column, from the ${pv3Nm(hi, 2)}.` });
      if (it.big) {
        see.push({ text: `Write the parts: ${from || pv3List(Object.keys(c).map(Number).sort((a, b) => b - a).map(k => fmt(c[k] * 10 ** k)))}.`, pic: () => pv3Sum([].concat(...Object.keys(c).map(Number).sort((a, b) => b - a).map((k, i) => (i ? ['+'] : []).concat(fmt(c[k] * 10 ** k)))).concat(['=', ''])) });
        exs.forEach(q => { see.push({ text: `${q.n} ${pv3Nm(q.k, 2)} is ${q.g} ${pv3Nm(q.k + 1, q.g)} and ${q.n % 10} ${pv3Nm(q.k, q.n % 10)}. Add ${q.g === 1 ? 'the' : 'those'} ${pv3Nm(q.k + 1, q.g)} to the ${pv3Nm(q.k + 1, 2)} column.` }); });
        see.push({ text: 'Add the parts, from the biggest place.' });
        qk = { text: `Exchange ${pv3List(big.map(k => `10 ${pv3Nm(k, 2)} for 1 ${pv3Nm(k + 1, 1)}`))}. Then add the parts.`, pic: see[0].pic };
        return out();
      }
      const cells = {}; for (let k = hi; k >= 0; k--) cells[k] = c[k] ? String(c[k]) : '';
      see.push({ text: K.k === 'fromExp' ? `Write each part's digit in its column.${it.mixed ? ' Start with the biggest place.' : ''}` : `Write each count in its column.${it.mixed ? ' Start with the biggest place.' : ''}`, pic: () => pv3Chart(hi, cells) });
      if (z.length) { const gold = {}, c2 = Object.assign({}, cells); z.forEach(k => { c2[k] = '0'; gold[k] = true; });
        see.push({ text: `There are no ${pv3List(z.map(k => pv3Nm(k, 2)))}. Write 0 in the ${pv3List(z.map(k => pv3Nm(k, 2)))} column${z.length > 1 ? 's' : ''}. The 0 holds the place.`, pic: () => pv3Chart(hi, c2, { gold }) }); }
      const ex = Object.keys(c).map(Number).filter(k => c[k]).sort((a, b) => b - a).map(k => fmt(c[k] * 10 ** k));
      if (K.k === 'compose' && ex.length > 1 && !K.circle) see.push({ text: `Read the digits from the left. Check with the parts: ${ex.join(' + ')}.`, pic: () => pv3Sum([].concat(...ex.map((p, i) => (i ? ['+'] : []).concat(p))).concat(['=', ''])) });
      else see.push({ text: K.circle ? 'Read the digits from the left. Which number has them in this order?' : 'Read the digits from the left.' });
      if (K.items.length > 1) { const rest = K.items.slice(1).map(x => x.ps ? x.ps.map(fmt).join(' + ') : pv3Say(x.c)); make.push({ text: `Do the same for ${pv3List(rest)}.` }); see.push({ text: `Do the same for ${pv3List(rest)}.` }); }
      qk = { text: `Write each ${K.k === 'fromExp' ? 'part\'s digit' : 'count'} in its column.${z.length ? ` Write 0 for no ${pv3List(z.map(k => pv3Nm(k, 2)))}.` : ''} Read the digits from the left.`, pic: z.length ? see[1].pic : see[0].pic };
      return out();
    }
    if (K.k === 'pic') {
      const { c, hi, r } = K, blk = !!r.blocks, z = []; for (let k = hi - 1; k >= 0; k--) if (!c[k]) z.push(k);
      const nm = blk ? pv3List([3, 2, 1, 0].filter(k => k <= hi).map(k => k === 3 ? 'thousand cubes' : PV3_BLK[k][1])) : 'place value counters';
      const ord = [3, 2, 1, 0].filter(k => k <= hi).map(k => `the ${pv3Nm(k, 2)}`);
      const flats = blk && hi === 2 && !c[1] && !c[0], dblk = r.digits && blkOK(K.v) && hi <= 2, loose = r.loose && !blk;
      if (flats) {   // hundred flats only: count in 100s
        make.push({ text: 'Take hundred flats. Make the same as the card.' });
        make.push({ text: 'Count the flats in 100s.' });
        see.push({ text: 'Draw a place value chart. Count the hundred flats. Write the count in the hundreds box.', pic: () => pv3Chart(hi, { 2: '', 1: '', 0: '' }) });
        see.push({ text: 'A column with nothing in it gets a 0. The 0 holds the place.' });
        see.push({ text: 'Read the digits from the left.' });
        qk = { text: 'Count the flats in 100s. Write 0 for no tens and ones.', pic: see[0].pic };
        return out();
      }
      make.push({ text: r.digits ? `Read the chart on the card. Make the number with ${toolW(dblk)}: each digit tells how many go in its column.` : `Take ${nm}. Make the same as the card.${r.loose ? (blk ? (/mixed up/i.test(o.t) ? '' : ' Put each kind in its own column.') : ` Put each counter in its column: ${[3, 2, 1, 0].filter(k => k <= hi).map(k => fmt(10 ** k) + 's').join(', ')}.`) : ''}${r.gray ? ' The counters are all gray: the column tells what each one is worth.' : ''}` });
      if (r.loose && blk && /mixed up/i.test(o.t)) make.push({ text: 'The pieces are mixed up. Put each kind in its own column.' });
      make.push({ text: `Count each column: ${pv3List(ord)}.` });
      const cells = {}; for (let k = hi; k >= 0; k--) cells[k] = r.digits ? String(c[k] || 0) : '';
      see.push({ text: r.digits ? 'Look at the chart. Each digit sits in its column.' : `Draw a place value chart. Count ${blk ? 'each kind of block' : loose ? 'each kind of counter' : 'the counters in each column'}. Write the count in its box.`, pic: () => pv3Chart(hi, cells) });
      if (z.length && !r.digits) see.push({ text: 'A column with nothing in it gets a 0. The 0 holds the place.' });
      see.push({ text: 'Read the digits from the left.' });
      if (K.exp || K.part) see.push({ text: `Then write the value of each digit: the digit, then a 0 for each place after it.${K.sum ? ' Add the values.' : ''}`, pic: () => pv3Sum([].concat(...[3, 2, 1, 0].filter(k => k <= hi && c[k]).map((k, i) => (i ? ['+'] : []).concat(''))).concat(K.sum ? ['=', ''] : [])) });
      qk = { text: `Count ${blk ? 'each kind of block' : loose ? 'each kind of counter' : 'the counters in each column'}. Write the counts in order, from ${ord[0]}.${z.length ? ' A column with nothing gets a 0.' : ''}`, pic: see[0].pic };
      return out();
    }
    if (K.k === 'draw') {
      const N = K.N, blk = (K.blk || blkOK(N.v)) && N.hi <= 2, z = zeros(N);
      make.push({ text: `Make ${N.s} with ${toolW(blk)}. Each digit tells how many go in its column.`, pic: () => pvPic(pv3Arr(pv3Cnt(N.v), N.hi), { blocks: blk }) });
      see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => pv3Chart(N.hi, chartOf(N)) });
      see.push({ text: blk ? `Draw a square for each hundred, a line for each ten and a dot for each one.` : 'Draw counters in each column: the digit tells how many. Write the value on each counter.' });
      if (z.length) see.push({ text: `The ${pv3List(z.map(k => pv3Nm(k, 2)))} digit is 0. Draw nothing in that column.` });
      qk = see[0];
      return out();
    }
    if (K.k === 'n2w' || K.k === 'w2n') {
      const items = K.k === 'n2w' ? [{ N: K.N }] : K.items, N = items[0].N, blk = blkOK(N.v) && N.hi <= 2;
      if (K.k === 'n2w') {
        make.push({ text: `Make ${N.s} with ${toolW(blk)}.`, pic: () => pvPic(pv3Arr(pv3Cnt(N.v), N.hi), { blocks: blk }) });
        make.push({ text: `Say the number. Point to each column as you say its part.` });
        see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => pv3Chart(N.hi, chartOf(N)) });
        if (N.hi === 3) see.push({ text: 'Say the thousands digit, then the word thousand. Write a comma after it.' });
        if (N.d[2]) see.push({ text: 'Say the hundreds digit, then the word hundred.' });
        if (N.d[1] || N.d[0]) see.push({ text: `Then say the last 2 digits as one number.${N.d[1] >= 2 && N.d[0] ? ' Put a hyphen between a tens word and a ones word.' : ''}` });
        qk = { text: `${N.hi === 3 ? 'Say the thousands digit and thousand. ' : ''}${N.d[2] ? 'Say the hundreds digit and hundred. ' : ''}Then say the last 2 digits as one number.`, pic: see[0].pic };
        return out();
      }
      // each item's words over the columns: "twelve" (ten to nineteen) goes over the tens and ones together
      const wp = it => { const w = it.w.trim(), heads = {}, span = {}, parts = [];
        const th = /^(.*?) thousand,?\s*/.exec(w), rest0 = th ? w.slice(th[0].length) : w, hu = /^(.*?) hundred\s*/.exec(rest0), rest = hu ? rest0.slice(hu[0].length).trim() : rest0;
        if (th) { heads[3] = `${th[1]} thousand`; parts.push(`${th[1]} thousand`); }
        if (hu) { heads[2] = `${hu[1]} hundred`; parts.push(`${hu[1]} hundred`); }
        const tw = /^([a-z]+ty)(?:-([a-z]+))?$/.exec(rest), teen = PV3_1.indexOf(rest) >= 10;
        if (rest) { if (tw) { heads[1] = tw[1]; if (tw[2]) heads[0] = tw[2]; } else if (teen) { heads[1] = rest; span[1] = true; } else heads[0] = rest; parts.push(rest); }
        let empty = false; for (let k = it.N.hi; k >= 0; k--) if (!heads[k] && !(k === 0 && span[1])) empty = true;
        return { w, heads, span, parts, teen, empty }; };
      const W0 = wp(items[0]), all = items.map(wp), w = W0.w;
      const cells = {}; for (let k = N.hi; k >= 0; k--) cells[k] = '';
      make.push({ text: `Say "${w}". Take ${toolW(blk)} for each part: ${pv3List(W0.parts.map(p => `"${p}"`))}.` });
      make.push({ text: 'Put each part in its column. Count each column.' });
      see.push({ text: `Write each part of "${w}" over its column of a place value chart.`, pic: () => pv3Chart(N.hi, cells, { heads: W0.heads, span: W0.span }) });
      if (all.some(x => x.teen)) see.push({ text: 'A word from ten to nineteen goes over the tens and ones together.' });
      if (all.some(x => x.empty)) see.push({ text: 'A column with no part gets a 0.' });
      see.push({ text: all.some(x => x.teen) ? 'Write the digits for each part in the boxes. Read the digits from the left.' : 'Write the digit for each part in its box. Read the digits from the left.' });
      if (items.length > 1) { make.push({ text: `Do the same for ${pv3List(items.slice(1).map(x => `"${x.w.trim()}"`))}.` }); see.push({ text: `Do the same for ${pv3List(items.slice(1).map(x => `"${x.w.trim()}"`))}.` }); }
      if (K.choices) see.push({ text: 'Which number has these digits in this order? Circle it.' });
      qk = see[0];
      return out();
    }
    if (K.k === 'value' || K.k === 'digit') {
      const it = K.k === 'value' ? K.items[0] : { N: K.N, at: K.at, D: K.N.d[K.at] }, N = it.N, k = it.at, blk = blkOK(N.v) && N.hi <= 2;
      if (K.k === 'value') {
        make.push({ text: `Make ${N.s} with ${toolW(blk)}.`, pic: () => pvPic(pv3Arr(pv3Cnt(N.v), N.hi), { blocks: blk, shade: k }) });
        make.push({ text: `Find the column with ${it.D} ${blk && PV3_BLK[k] ? PV3_BLK[k][it.D === 1 ? 0 : 1] : 'counters'}. Count them in ${fmt(10 ** k)}s.` });
        see.push({ text: `Write ${N.s} in a place value chart. Find the ${it.D}.`, pic: () => pv3Chart(N.hi, chartOf(N)) });
        see.push({ text: `The ${it.D} is in the ${pv3Nm(k, 2)} column. Circle it. A digit there is worth that many ${pv3Nm(k, 2)}.`, pic: () => pv3Chart(N.hi, chartOf(N), { ring: k }) });
        if (k) see.push({ text: `Write its value: the digit, then ${k === 1 ? 'a 0' : `${k} zeros`} for the ${k === 1 ? 'place' : 'places'} after it.` });
        if (K.items.length > 1) { const rest = K.items.slice(1).map(x => x.N.s); make.push({ text: `Do the same for ${pv3List(rest)}.` });
          K.items.slice(1).forEach(x => see.push({ text: `${x.N.s}: find the ${x.D}. Which column is it in?`, pic: () => pv3Chart(x.N.hi, chartOf(x.N), { ring: x.at }) })); }
        qk = { text: `Find the ${it.D}. Its column tells what it is worth.`, pic: () => pv3Chart(N.hi, chartOf(N), { ring: k }) };
        return out();
      }
      const cells = {}; for (let q = N.hi; q >= 0; q--) cells[q] = '';
      make.push({ text: `Make ${N.s} with ${toolW(blk)}. Each digit tells how many go in its column.`, pic: () => pvPic(pv3Arr(pv3Cnt(N.v), N.hi), { blocks: blk, shade: k }) });
      make.push({ text: `Look at the ${pv3Nm(k, 2)} column. How many ${blk && PV3_BLK[k] ? PV3_BLK[k][1] : 'counters'}?` });
      see.push({ text: `Write ${N.s} in a place value chart, one digit in each column.`, pic: () => pv3Chart(N.hi, cells, { top: N.s }) });
      see.push({ text: `Look at the ${pv3Nm(k, 2)} column. ${K.many ? `That digit tells how many ${pv3Nm(k, 2)}.` : 'Which digit is there?'}`, pic: () => pv3Chart(N.hi, cells, { top: N.s, ring: k }) });
      qk = { text: `Say ${N.s}. Find the ${pv3Nm(k, 2)} digit.`, pic: see[1].pic };
      return out();
    }
    if (K.k === 'units') {
      const it = K.items[0], { n, a, b } = it, big = pv3Nm(a, 2), small = pv3Nm(b, 2), blk = o.gn <= 3 && a <= 2 && b <= 2;
      const one1 = (x, cnt) => blk && PV3_BLK[x] ? PV3_BLK[x][cnt === 1 ? 0 : 1] : `${pv3Nm(x, 1)} ${cnt === 1 ? 'counter' : 'counters'}`;
      if (!it.up && n === 1) {   // "1 hundred = tens": the steps never say "10"
        make.push({ text: `Take ${blk ? 'a' : '1'} ${one1(a, 1)}.`, pic: () => pvPic(pv3Arr({ [a]: 1 }, a), { blocks: blk }) });
        make.push({ text: blk ? `Lay ${one1(b, 2)} on the ${one1(a, 1)} until it is covered.` : `Count up in ${fmt(10 ** b)}s to ${fmt(10 ** a)}. Put down a ${one1(b, 1)} for each count.` });
        make.push({ text: `Count the ${one1(b, 2)}.` });
        see.push({ text: `Draw 1 ${pv3Nm(a, 1)} split into ${small}.`, pic: () => pv3Units(1, a, { cap: a === 3 }) });
        see.push({ text: `Count the ${small} in 1 ${pv3Nm(a, 1)}.` });
      } else if (!it.up) {
        const show = n * 10 <= 30;
        make.push({ text: `Take ${n} ${one1(a, n)}.`, pic: n <= 10 ? () => pvPic(pv3Arr({ [a]: n }, a), { blocks: blk }) : undefined });
        make.push({ text: `Exchange each ${blk ? one1(a, 1) : pv3Nm(a, 1)} for 10 ${blk ? one1(b, 2) : small}.`, pic: show ? () => pvPic(pv3Arr({ [a]: n, [b]: n * 10 }, a), { blocks: blk, gone: { k: a, m: n }, add: { k: b, m: n * 10 }, sep: true }) : undefined });
        make.push({ text: `Count the ${blk ? one1(b, 2) : small} in 10s.` });
        see.push({ text: `Each ${pv3Nm(a, 1)} is 10 ${small}. Draw ${n} ${big} split into ${small}.`, pic: n <= 10 ? () => pv3Units(n, a, { cap: a === 3 }) : undefined });
        see.push({ text: `Count in 10s, 1 ${pv3Nm(a, 1)} at a time.` });
      } else if (n === 10 && (it.num || K.num)) {   // "10 hundreds =": the steps never say what they make
        make.push({ text: `Take 10 ${one1(a, 10)}.`, pic: () => pv3Units(0, a, { group: 10 }) });
        make.push({ text: `Count them in ${fmt(10 ** a)}s: ${[1, 2, 3].map(j => fmt(j * 10 ** a)).join(', ')} and on.` });
        see.push({ text: `Draw 10 ${big}. Count them in ${fmt(10 ** a)}s.`, pic: () => pv3Units(0, a, { group: 10 }) });
        see.push({ text: 'Write the number you reach.' });
      } else {
        const g = n / 10;
        if (K.fromPic) { make.push({ text: `Take ${one1(a, 2)}. Make the same as the card. Count them.` }); make.push({ text: 'Make groups of 10.', pic: n <= 40 ? () => pv3Units(0, a, { group: n }) : undefined }); see.push({ text: `Count the ${one1(a, 2)} on the card.` }); }
        else make.push({ text: `Take ${n} ${one1(a, n)}. Make groups of 10.`, pic: n <= 40 ? () => pv3Units(0, a, { group: n }) : undefined });
        make.push({ text: `Exchange each group of 10 ${big} for a ${pv3Nm(b, 1)}.`, pic: n <= 40 ? () => pv3Units(0, a, { group: n, ring: true }) : undefined });
        make.push({ text: `Count the ${pv3Nm(b, 2)}.` });
        see.push({ text: `Ring each group of 10 ${big}.`, pic: n <= 40 ? () => pv3Units(0, a, { group: n, ring: true }) : undefined });
        see.push({ text: `Count the rings. Each ring is a ${pv3Nm(b, 1)}.${it.num || K.num ? ` Then write it as a number.` : ''}` });
        if (g > 9) return null;
      }
      if (K.items.length > 1) { const x = K.items[1]; const s2 = x.up ? `${x.n} ${pv3Nm(x.a, x.n)}` : x.V ? fmt(x.V) : `${x.n} ${pv3Nm(x.a, x.n)}`;
        make.push({ text: `Do the same for ${s2}.` }); see.push({ text: `Do the same for ${s2}: ${x.up ? `ring each group of 10 ${pv3Nm(x.a, 2)}` : `${x.n} ${pv3Nm(x.a, x.n)}, each one 10 ${pv3Nm(x.b, 2)}`}.`, pic: !x.up && x.n <= 10 ? () => pv3Units(x.n, x.a, { cap: x.a === 3 }) : undefined }); }
      if (K.items.length > 2) { const x = K.items[2]; if (!x.up || !x.num) return null; const xb = pv3Nm(x.a, 2);
        make.push({ text: `For ${x.n} ${xb}: make groups of 10 ${xb}. Exchange each group for a ${pv3Nm(x.b, 1)}. Count the ${pv3Nm(x.b, 2)}.` });
        see.push({ text: `For ${x.n} ${xb}: ring each group of 10 ${xb}. Each ring is a ${pv3Nm(x.b, 1)}. Then write the number.` }); }
      if (it.num && !it.up) see[see.length - 1] = { text: `Count in 10s, 1 ${pv3Nm(a, 1)} at a time. Then write the number.` };
      qk = { text: it.up ? (n === 10 && (it.num || K.num) ? `Count 10 ${big} in ${fmt(10 ** a)}s. Write the number you reach.` : `Ring each group of 10 ${big}. Each ring is a ${pv3Nm(b, 1)}. Count the rings.`) : n === 1 ? `Split 1 ${pv3Nm(a, 1)} into ${small}. Count the ${small}.` : `1 ${pv3Nm(a, 1)} is 10 ${small}. Count in 10s for ${n} ${big}.`, pic: see[0].pic };
      if (it.num && !it.up) qk = { text: `${n} ${big}: ring each group of 10 ${big}. Each ring is 1 ${pv3Nm(a + 1, 1)}.` };
      return out();
    }
    if (K.k === 'units13') {   // "13 tens = hundred + tens": the steps never say how many hundreds
      const n = K.n, blk = o.gn <= 3;
      make.push({ text: K.fromPic ? `Take ${blk ? 'ten rods' : 'ten counters'}. Make the same as the card. Count them.` : `Take ${n} ${blk ? 'ten rods' : 'ten counters'}.`, pic: () => pvPic([0, n, 0], { blocks: blk }) });
      make.push({ text: `Make a group of 10 ${blk ? 'ten rods. Exchange it for a hundred flat' : 'tens. Exchange it for a hundred counter'}.`, pic: () => pvPic([0, n, 0], { blocks: blk, ring: 1 }) });
      make.push({ text: `Count the ${blk ? 'hundred flats' : 'hundreds'}. Then count the ${blk ? 'ten rods' : 'tens'} that are left.` });
      see.push({ text: K.fromPic ? 'Draw the tens. Ring a group of 10 tens. The ring is a group of 100.' : `Draw ${n} tens. Ring a group of 10 tens. The ring is a hundred.`, pic: () => pv3Units(0, 1, { group: n, ring: true }) });
      see.push({ text: 'Count the rings. Then count the tens that are not in a ring.' });
      qk = { text: 'Ring a group of 10 tens. Count the rings, then the tens left.', pic: see[0].pic };
      return out();
    }
    if (K.k === 'has') {   // how many of each place: the digits are the counts
      const N = K.N, blk = blkOK(N.v) && N.hi <= 2, cells = {}; for (let q = N.hi; q >= 0; q--) cells[q] = '';
      const pl = K.places.map(k => pv3Nm(k, 2));
      make.push({ text: `Make ${N.s} with ${toolW(blk)}.`, pic: () => pvPic(pv3Arr(pv3Cnt(N.v), N.hi), { blocks: blk }) });
      make.push({ text: `Count the ${pv3List(K.places.map(k => blk ? PV3_BLK[k][1] : pv3Nm(k, 2)))}.` });
      see.push({ text: `Write ${N.s} in a place value chart, one digit in each column.`, pic: () => pv3Chart(N.hi, cells, { top: N.s }) });
      see.push({ text: `Read the ${pv3List(pl)} digits. Each digit tells how many of its place.` });
      if (K.vals) see.push({ text: 'Then write the value of each: the digit, then a 0 for each place after it.' });
      qk = { text: `Write ${N.s} in a place value chart. Read the ${pv3List(pl)} digits.`, pic: see[0].pic };
      return out();
    }
    if (K.k === 'part') {
      const N = K.N, blk = blkOK(N.v) && N.hi <= 2, z = zeros(N), ex = K.ex;
      const boxes = ex.map(p => p == null ? '' : fmt(p));
      make.push({ text: `Make ${N.s} with ${toolW(blk)}. Each digit tells how many go in its column.`, pic: () => pvPic(pv3Arr(pv3Cnt(N.v), N.hi), { blocks: blk }) });
      make.push({ text: `Find the value of each column. Count the ${pv3List([3, 2, 1, 0].filter(k => k <= N.hi && N.d[k]).map(k => `${pv3Nm(k, 2)} in ${fmt(10 ** k)}s`))}.` });
      see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => pv3Chart(N.hi, chartOf(N)) });
      if (z.length && ex.length < N.hi + 1) see.push({ text: z.length === 1 ? `The ${pv3Nm(z[0], 2)} digit is 0. There is no ${pv3Nm(z[0], 2)} part.` : `${pv3List(z.map(k => `the ${pv3Nm(k, 2)} digit`)).replace(/^t/, 'T')} are 0. There is ${z.map(k => `no ${pv3Nm(k, 2)} part`).join(' and ')}.` });
      see.push({ text: `Write the value of each digit: the digit, then a 0 for each place after it.${K.pw ? ' Write each value in a part.' : ''}`, pic: () => K.pw ? pv3PW(N.s, boxes) : pv3Sum([N.s, '='].concat(...boxes.map((b, i) => (i ? ['+'] : []).concat(b)))) });
      if (K.more) { make.push({ text: `Do the same for ${pv3List(K.more)}.` }); see.push({ text: `Do the same for ${pv3List(K.more)}.` }); }
      if (K.words) { const say = [].concat(N.hi === 3 ? ['the thousands'] : [], N.d[2] ? ['the hundreds'] : [], N.d[1] || N.d[0] ? ['the last 2 digits as one number'] : []); see.push({ text: `Then write it in words: say ${say.join(', then ')}.` }); }
      qk = { text: `Write ${N.s} in a place value chart. Write the value of each digit.`, pic: see[0].pic };
      return out();
    }
    if (K.k === 'flex') {
      const N = K.N, cols = K.cols, ex = K.ex, blk = blkOK(N.v) && N.hi <= 2, cnt = pv3Cnt(N.v);
      const partAt = c => { const i = cols.indexOf(c); return i >= 0 && ex[i] != null ? ex[i] : null; };
      const boxes = ex.map(p => p == null ? '' : fmt(p));
      make.push({ text: `Make ${N.s} with ${toolW(blk)}: ${pv3Say(cnt, blk)}.`, pic: () => pvPic(pv3Arr(cnt, N.hi), { blocks: blk }) });
      see.push({ text: `${N.s} = ${ex.map(p => p == null ? '?' : fmt(p)).join(' + ')}. ${ex.filter(p => p == null).length > 1 ? 'Find the missing parts.' : 'Find the missing part.'}`, pic: () => K.pw ? pv3PW(N.s, boxes) : pv3Sum([N.s, '='].concat(...boxes.map((b, i) => (i ? ['+'] : []).concat(b)))) });
      const state = Object.assign({}, cnt);
      K.steps.forEach(q => { const { c, x } = q, gp = partAt(c), rp = partAt(c - 1), g1 = pv3Nm(c, 1), w = x === 1 ? `the other ${g1}` : `the other ${x} ${pv3Nm(c, 2)}`;
        const before = Object.assign({}, state); state[c] = (state[c] || 0) - x; state[c - 1] = (state[c - 1] || 0) + 10 * x;
        const arr = pv3Arr(Object.assign({}, state, { [c]: before[c] }), N.hi);
        let mt, st;
        if (gp != null) { const pc = gp / 10 ** c; mt = `${fmt(gp)} is ${pc} ${pv3Nm(c, pc)}. Keep ${pc}. Exchange ${w} for ${10 * x} ${pv3Nm(c - 1, 2)}.`; st = `${fmt(gp)} uses ${pc} of the ${q.avail} ${pv3Nm(c, 2)}. ${x === 1 ? `1 ${g1} is left. It is 10 ${pv3Nm(c - 1, 2)}.` : `${x} ${pv3Nm(c, 2)} are left. They are ${10 * x} ${pv3Nm(c - 1, 2)}.`}`; }
        else if (rp != null) { const pc = rp / 10 ** (c - 1), have = (before[c - 1] || 0); mt = `${fmt(rp)} is ${pc} ${pv3Nm(c - 1, pc)}. There ${have === 1 ? 'is' : 'are'} only ${have}. Exchange ${x === 1 ? `1 ${g1}` : `${x} ${pv3Nm(c, 2)}`} for ${10 * x} ${pv3Nm(c - 1, 2)}.`; st = `${fmt(rp)} needs ${pc} ${pv3Nm(c - 1, pc)}. ${N.s} has ${have}. Take ${x === 1 ? `1 ${g1}` : `${x} ${pv3Nm(c, 2)}`} and make it ${10 * x} ${pv3Nm(c - 1, 2)}.`; }
        else { mt = `Exchange ${x === 1 ? `1 ${g1}` : `${x} ${pv3Nm(c, 2)}`} for ${10 * x} ${pv3Nm(c - 1, 2)}.`; st = `Exchange ${x === 1 ? `1 ${g1}` : `${x} ${pv3Nm(c, 2)}`} for ${10 * x} ${pv3Nm(c - 1, 2)}. ${before[c - 1] ? `Add them to the ${before[c - 1]} ${pv3Nm(c - 1, before[c - 1])}.` : `Put them in the ${pv3Nm(c - 1, 2)} column.`}`; }
        make.push({ text: mt, pic: arr.every(n => n <= 30) ? () => pvPic(arr, { blocks: blk, gone: { k: c, m: x }, add: { k: c - 1, m: 10 * x }, sep: true }) : undefined });
        see.push({ text: st }); });
      const bl = cols.filter((c, i) => ex[i] == null);
      make.push({ text: bl.length > 1 ? `Count the ${pv3List(bl.map(c => pv3Nm(c, 2)))} now. Write their values in the boxes.` : `Count the ${pv3Nm(bl[0], 2)} now. Write their value in the box.` });
      see.push({ text: bl.length > 1 ? `How many ${pv3List(bl.map(c => pv3Nm(c, 2)))} now? Write the value of each.` : `How many ${pv3Nm(bl[0], 2)} now? Write their value in the box.` });
      const q0 = K.steps[0];
      qk = { text: `Exchange ${q0.x === 1 ? `1 ${pv3Nm(q0.c, 1)}` : `${q0.x} ${pv3Nm(q0.c, 2)}`} for ${10 * q0.x} ${pv3Nm(q0.c - 1, 2)}. Then count the ${pv3Nm(bl[0], 2)}.`, pic: see[0].pic };
      return out();
    }
    return null;
  }

  /* ---------------------------------------------------------------- divide-by-1-digit: divide a 2- to 5-digit number by 2 to 9 (G2-G5)
     Make it: place value counters on a place value chart, shared column by column from the biggest place into d rows
     (the story shares) or ringed in groups of d in each column (the story groups: "groups of 4", "a box holds 6"); a column
     that does not share equally: exchange what is left, 1 ten for 10 ones; what is left at the ones is the remainder.
     Small divisions with a remainder (the answer under 10): counters put in groups of d (or dealt into d rows).
     See it: follows the card. G2-G3: the rows drawn with sticks and dots, or a part-whole model (each part ÷ d); G4-G5 and
     short division: a bar in d equal parts (sharing), then the bus stop layout; the area model where the lesson teaches it;
     small ones: jumps of d on a number line from 0 (or dots ringed in groups of d when the card draws dots).
     No step gives the answer before the last; no step starts with "So". The D M S B strip is a later job. */
  const DV_NUM = '((?:\\d{1,3}(?:,\\d{3})+|\\d+))';
  function dvCols(N, d) {   // short division, column by column from the biggest place: {cols: [{k, dig, inn, have, q, left}], hi, q, r}
    const n = ndig(N), dg = dgt(N, n), cols = []; let carry = 0;
    for (let k = n - 1; k >= 0; k--) { const have = carry * 10 + dg[k], q = Math.floor(have / d), left = have - q * d; cols.push({ k, dig: dg[k], inn: carry * 10, have, q, left }); carry = left; }
    return { cols, hi: n - 1, q: Math.floor(N / d), r: N % d, dg };
  }
  const dvPl = (k, n) => pv3Nm(k, n) || P10_W[k][n === 1 ? 0 : 1];
  const dvSing = w => /(ches|shes|sses|xes|uses)$/.test(w) ? w.slice(0, -2) : w.replace(/s$/, '');
  // one small counter of place k at (cx, cy); o.gone: crossed out; o.isNew: gold ring
  function dvCtr(cx, cy, k, o) {
    o = o || {}; const r = o.r || 9, lab = fmt(10 ** k), fs = (lab.length <= 1 ? 10 : lab.length <= 2 ? 9 : lab.length <= 3 ? 7.5 : lab.length <= 5 ? 6 : 5.2) * r / 9;
    let s = `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${o.gone ? '#fff' : PCOL[k]}" stroke="${o.gone ? MUTE : o.isNew ? GOLD : INK}" stroke-width="${o.isNew ? 3 : 1.3}" ${o.gone ? 'stroke-dasharray="3 2"' : ''}/>`;
    if (!o.gone) s += txt(cx, cy + 1, lab, { size: fs, fill: '#fff' });
    else s += `<path d="M${cx - r + 2} ${cy - r + 2}L${cx + r - 2} ${cy + r - 2}M${cx + r - 2} ${cy - r + 2}L${cx - r + 2} ${cy + r - 2}" stroke="${GOLD}" stroke-width="3" stroke-linecap="round"/>`;
    return s;
  }
  // one item of place k with its top left at (x, y): a place value counter, or (o.blk) a base ten block (cube, ten rod, hundred flat);
  // o.gone: crossed out; o.isNew: gold outline. dvG(k, blk): the item's grid size and how many go in a line
  const dvG = (k, blk) => !blk || k > 2 ? { w: 27, h: 27, wrap: 5 } : k === 0 ? { w: 16, h: 16, wrap: 10 } : k === 1 ? { w: 12, h: 40, wrap: 10 } : { w: 38, h: 38, wrap: 5 };
  function dvItem(k, x, y, o) {
    o = o || {}; if (!o.blk || k > 2) return dvCtr(x + 13.5, y + 13.5, k, { r: 11.5, gone: o.gone, isNew: o.isNew });
    const g = dvG(k, true), w = g.w - 3, h = g.h - 3, st = o.gone ? MUTE : o.isNew ? GOLD : INK, sw = o.isNew ? 3 : 1.4, dash = o.gone ? 'stroke-dasharray="3 2"' : '';
    let s = `<rect x="${x + 1}" y="${y + 1}" width="${w}" height="${h}" fill="${o.gone ? '#fff' : '#7FB2E5'}" stroke="${st}" stroke-width="${sw}" ${dash}/>`;
    if (k === 1) for (let c = 1; c < 10; c++) s += `<line x1="${x + 1}" x2="${x + 1 + w}" y1="${y + 1 + c * h / 10}" y2="${y + 1 + c * h / 10}" stroke="${o.gone ? MUTE : '#0D3C78'}" stroke-width="0.7"/>`;
    if (k === 2) for (let c = 1; c < 10; c++) s += `<path d="M${x + 1 + c * w / 10} ${y + 1}V${y + 1 + h}M${x + 1} ${y + 1 + c * h / 10}H${x + 1 + w}" stroke="${o.gone ? MUTE : '#0D3C78'}" stroke-width="0.5"/>`;
    if (o.gone) s += `<path d="M${x + 2} ${y + 2}L${x + w} ${y + h}M${x + w} ${y + 2}L${x + 2} ${y + h}" stroke="${GOLD}" stroke-width="3" stroke-linecap="round"/>`;
    return s;
  }
  const dvCell = (k, n, blk) => { const g = dvG(k, blk); return { w: Math.min(Math.max(n, 1), g.wrap) * g.w, h: Math.ceil(Math.max(n, 1) / g.wrap) * g.h }; };
  // n items of place k from (x, y), g.wrap in a line; o.goneFrom: items from that index crossed out; o.newFrom/o.newTo: gold outlined
  function dvItems(k, n, x, y, o) {
    o = o || {}; const g = dvG(k, o.blk); let s = '';
    for (let i = 0; i < n; i++) s += dvItem(k, x + (i % g.wrap) * g.w, y + Math.floor(i / g.wrap) * g.h, { blk: o.blk, gone: o.goneFrom != null && i >= o.goneFrom, isNew: o.newFrom != null && i >= o.newFrom && i < o.newTo });
    return s;
  }
  // the chart for sharing: columns hi..0, a "to share" band on top (pile[k] items, the last o.newN[k] of them new; o.gone[k] more crossed out),
  // then d rows, each holding per[k] items of each column (shared so far); o.blk: base ten blocks
  function dvRowsPic(hi, d, per, pile, o) {
    o = o || {}; const blk = !!o.blk, gone = o.gone || {}, newN = o.newN || {}, ks = []; for (let k = hi; k >= 0; k--) ks.push(k);
    const all = k => pile[k] + (gone[k] || 0);
    const CW = {}; ks.forEach(k => { CW[k] = Math.max(110, Math.max(per[k] ? dvCell(k, per[k], blk).w : 0, all(k) ? dvCell(k, all(k), blk).w : 0) + 22); });
    const PH = Math.max(40, ...ks.map(k => all(k) ? dvCell(k, all(k), blk).h + 16 : 0)), RH = Math.max(30, ...ks.map(k => per[k] ? dvCell(k, per[k], blk).h + 12 : 0));
    const X0 = 92, xs = {}; let x = X0; ks.forEach(k => { xs[k] = x; x += CW[k]; }); const W = x + 14, top = 44, rowsY = top + PH + 8, H = rowsY + d * RH + 10;
    let s = '';
    ks.forEach(k => { const x0 = xs[k], w = CW[k];
      s += `<rect x="${x0}" y="${top - 38}" width="${w}" height="38" fill="${PBG[k]}" stroke="${INK}" stroke-width="2"/>` + txt(x0 + w / 2, top - 18, PHD[k], { size: 22, fill: PCOL[k] });
      s += `<rect x="${x0}" y="${top}" width="${w}" height="${PH}" fill="#F4F6F9" stroke="${INK}" stroke-width="2"/>`;
      s += dvItems(k, all(k), x0 + 11, top + 8, { blk, goneFrom: pile[k], newFrom: pile[k] - (newN[k] || 0), newTo: pile[k] });
      for (let row = 0; row < d; row++) { const y = rowsY + row * RH;
        s += `<rect x="${x0}" y="${y}" width="${w}" height="${RH}" fill="#fff" stroke="${INK}" stroke-width="1.6"/>` + dvItems(k, per[k], x0 + 11, y + 6, { blk }); } });
    s += txt(X0 - 10, top + PH / 2, 'to share', { size: 15, w: 600, fill: '#5F6B7A', anchor: 'end' });
    for (let row = 0; row < d; row++) s += txt(X0 - 10, rowsY + row * RH + RH / 2, `row ${row + 1}`, { size: 15, w: 600, fill: INK, anchor: 'end' });
    return svg(W, H, s);
  }
  // the chart for grouping: columns hi..0; cnt[k] items; o.rings[k] groups of d ringed (gold); o.gone[k] more crossed out; o.newN[k] new (gold)
  function dvRingPic(hi, d, cnt, o) {
    o = o || {}; const blk = !!o.blk, rings = o.rings || {}, gone = o.gone || {}, newN = o.newN || {}, ks = []; for (let k = hi; k >= 0; k--) ks.push(k);
    const rest = k => cnt[k] - (rings[k] || 0) * d, all = k => rest(k) + (gone[k] || 0), ring = k => dvCell(k, d, blk);
    const CW = {}; ks.forEach(k => { CW[k] = Math.max(110, Math.max(rings[k] ? ring(k).w + 8 : 0, all(k) ? dvCell(k, all(k), blk).w : 0) + 26); });
    const colH = k => (rings[k] || 0) * (ring(k).h + 14) + (all(k) ? dvCell(k, all(k), blk).h : 0);
    const inner = Math.max(60, ...ks.map(k => colH(k) + 24)), top = 44, H = top + inner + 10, X0 = 14, xs = {}; let x = X0; ks.forEach(k => { xs[k] = x; x += CW[k]; }); const W = x + 14;
    let s = '';
    ks.forEach(k => { const x0 = xs[k], w = CW[k], rg = rings[k] || 0, R = ring(k);
      s += `<rect x="${x0}" y="${top - 38}" width="${w}" height="38" fill="${PBG[k]}" stroke="${INK}" stroke-width="2"/>` + txt(x0 + w / 2, top - 18, PHD[k], { size: 22, fill: PCOL[k] });
      s += `<rect x="${x0}" y="${top}" width="${w}" height="${inner}" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      let y = top + 14;
      for (let g = 0; g < rg; g++) { s += `<rect x="${x0 + 9}" y="${y - 5}" width="${R.w + 10}" height="${R.h + 10}" rx="10" fill="none" stroke="${GOLD}" stroke-width="3"/>` + dvItems(k, d, x0 + 14, y, { blk }); y += R.h + 14; }
      s += dvItems(k, all(k), x0 + 14, y, { blk, goneFrom: rest(k), newFrom: rest(k) - (newN[k] || 0), newTo: rest(k) }); });
    return svg(W, H, s);
  }
  // G2-G3 See it: d rows drawn as sketches (hundreds squares, tens sticks, ones dots) and the ones left over;
  // o.exch [{k, n}]: n pieces of place k exchanged, drawn crossed out beside the chart with the 10 smaller pieces each became;
  // o.empty: the rows left empty; o.title: the number to share in a box above the chart
  function dvSketch(hi, d, per, left, o) {
    o = o || {}; const nc = hi + 1, CW = Math.max(120, Math.max(1, ...per) * 22 + 30), X0 = 90, T0 = o.title != null ? 60 : 0, top = 44 + T0, RH = 50, xk = k => X0 + (hi - k) * CW;
    const ex = o.empty ? [] : (o.exch || []).filter(e => e.n > 0), EXW = ex.length ? 170 : 0, H = Math.max(top + d * RH + 16, top + ex.reduce((a, e) => a + e.n * 62 + 20, 10));
    const W = X0 + nc * CW + 14 + EXW + (left && !o.empty ? 150 : 0);
    const mark = (k, x, y, col) => k >= 2 ? `<rect x="${x - 8}" y="${y - 8}" width="16" height="16" fill="none" stroke="${col || INK}" stroke-width="2.4"/>` : k === 1 ? `<line x1="${x}" y1="${y - 15}" x2="${x}" y2="${y + 15}" stroke="${col || INK}" stroke-width="3.4" stroke-linecap="round"/>` : `<circle cx="${x}" cy="${y}" r="5.5" fill="${col || INK}"/>`;
    let s = '';
    if (o.title != null) s += box(X0 + 40, 30, o.title, RED, 24) + txt(X0 + 40 + Math.max(44, String(o.title).length * 20 + 20) / 2 + 12, 31, 'to share', { size: 18, w: 600, anchor: 'start' });
    for (let k = hi; k >= 0; k--) { const x = xk(k);
      s += `<rect x="${x}" y="${top - 38}" width="${CW}" height="38" fill="${PBG[k]}" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, top - 18, PV3_FULL[k] || PHD[k], { size: 19, fill: PCOL[k] });
      for (let row = 0; row < d; row++) { const y = top + row * RH;
        s += `<rect x="${x}" y="${y}" width="${CW}" height="${RH}" fill="#fff" stroke="${INK}" stroke-width="1.6"/>`;
        if (!o.empty) for (let i = 0; i < per[k]; i++) s += mark(k, x + 20 + i * 22, y + RH / 2); } }
    for (let row = 0; row < d; row++) s += txt(X0 - 10, top + row * RH + RH / 2, `row ${row + 1}`, { size: 15, w: 600, anchor: 'end' });
    let xr = X0 + nc * CW + 30;
    if (ex.length) { s += txt(xr + 60, top - 18, 'exchanged', { size: 17, w: 600, fill: '#6E4300' }); let y = top + 8;
      ex.forEach(e => { for (let j = 0; j < e.n; j++) { const cy = y + 22;
        s += mark(e.k, xr + 10, cy, MUTE) + `<path d="M${xr} ${cy - 12}L${xr + 20} ${cy + 12}M${xr + 20} ${cy - 12}L${xr} ${cy + 12}" stroke="${GOLD}" stroke-width="3" stroke-linecap="round"/>` + txt(xr + 36, cy, '→', { size: 18, w: 700 });
        for (let i = 0; i < 10; i++) s += e.k - 1 >= 1 ? `<line x1="${xr + 54 + i * 9}" y1="${cy - 12}" x2="${xr + 54 + i * 9}" y2="${cy + 12}" stroke="${GOLD}" stroke-width="3" stroke-linecap="round"/>` : `<circle cx="${xr + 56 + (i % 5) * 16}" cy="${cy - 9 + Math.floor(i / 5) * 18}" r="5" fill="${GOLD}"/>`;
        y += 62; } y += 20; });
      xr += EXW; }
    if (left && !o.empty) { const x = xr; s += txt(x + 55, top - 18, 'left over', { size: 17, w: 600, fill: '#6E4300' });
      for (let i = 0; i < left; i++) s += `<circle cx="${x + 14 + (i % 5) * 20}" cy="${top + 22 + Math.floor(i / 5) * 20}" r="5.5" fill="${GOLD}"/>`; }
    return svg(W, H, s);
  }
  // part-whole model: the whole on top, the parts below ('' = empty box), "÷ d = [ ]" under each part
  function dvPW(whole, parts, d) {
    const n = parts.length, W = Math.max(480, n * 170 + 40), sp = (W - 180) / Math.max(1, n - 1), X = i => n === 1 ? W / 2 : 80 + i * sp; let s = '';
    const node = (x, y, v, topN) => v === '' ? `<rect x="${x - 50}" y="${y - 28}" width="100" height="56" rx="8" fill="#fff" stroke="${INK}" stroke-width="2.6" stroke-dasharray="7 5"/>` : `<circle cx="${x}" cy="${y}" r="48" fill="${topN ? '#FFF3D6' : '#fff'}" stroke="${INK}" stroke-width="2.6"/>` + txt(x, y + 1, v, { size: String(v).length > 4 ? 21 : 26 });
    parts.forEach((p, i) => { s += `<line x1="${W / 2}" y1="78" x2="${X(i)}" y2="150" stroke="${INK}" stroke-width="2.4"/>`; });
    s += node(W / 2, 52, whole, true);
    parts.forEach((p, i) => { const x = X(i); s += node(x, 178, p) + txt(x - 18, 262, `÷ ${d} =`, { size: 22, w: 700, fill: BLUE }) + `<rect x="${x + 22}" y="${242}" width="56" height="40" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`; });
    return svg(W, 296, s);
  }
  // short division: d in front, the digits of N under the bar, an empty box over every digit with its place label above (as the
  // cards draw it; the first box stays empty when the first digit cannot share); o.small {k: digit}: the exchanged amount written
  // small just left of digit k (gold); o.rem: "r [ ]" after the boxes
  function dvBus(N, d, o) {
    o = o || {}; const D = dvCols(N, d), n = D.hi + 1, cw = 62, x0 = 120, y = 186, W = x0 + n * cw + (o.rem ? 130 : 40);
    let s = txt(x0 - 40, y, d, { size: 40, w: 800, fill: BLUE });
    s += `<path d="M${x0 - 14} ${y + 30}Q${x0 + 2} ${y - 10} ${x0 - 6} ${y - 34}H${x0 + n * cw + 10}" fill="none" stroke="${INK}" stroke-width="3.5"/>`;
    D.cols.forEach((c, i) => { const x = x0 + 14 + i * cw + cw / 2;
      s += txt(x, y, c.dig, { size: 40, w: 800, fill: RED });
      if (o.small && o.small[c.k]) s += txt(x - 21, y - 4, o.small[c.k], { size: 19, w: 800, fill: GOLD });
      s += txt(x, y - 112, PHD[c.k], { size: 18, w: 700, fill: PCOL[c.k] });
      s += `<rect x="${x - 21}" y="${y - 96}" width="42" height="48" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`;
      if (n >= 4 && c.k === 3 && i < n - 1) s += txt(x + 17, y + 12, ',', { size: 36, w: 800, fill: INK }); });
    if (o.rem) { const x = x0 + n * cw + 34; s += txt(x, y - 72, 'r', { size: 32, w: 700 }) + `<rect x="${x + 18}" y="${y - 96}" width="42" height="48" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`; }
    return svg(W, 236, s);
  }
  // the area model: d on the side, N as the area; o.parts [w]: the widths the rectangle splits into (o.shown of them drawn so far,
  // the rest one blank strip); every part has an empty box on top and an empty box inside; o.left: an empty "left" box
  function dvArea(N, d, o) {
    o = o || {}; const W = 640, x0 = 90, y0 = 70, h = 120, w = W - x0 - 30, parts = o.parts || [], shown = o.shown == null ? parts.length : o.shown;
    const eb = (cx, cy, bw, bh) => `<rect x="${cx - bw / 2}" y="${cy - bh / 2}" width="${bw}" height="${bh}" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`;
    let s = txt(x0 - 30, y0 + h / 2, d, { size: 34, w: 800, fill: BLUE });
    s += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="#fff" stroke="${INK}" stroke-width="3"/>`;
    if (!parts.length) s += txt(x0 + w / 2, y0 + h / 2, fmt(N), { size: 34, w: 800, fill: RED });
    else { const tot = parts.reduce((a, p) => a + Math.sqrt(p), 0); let x = x0;
      parts.forEach((p, i) => { const pw = w * Math.sqrt(p) / tot; if (i > shown) return;
        if (i) s += `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y0 + h}" stroke="${INK}" stroke-width="3"/>`;
        if (i < shown) s += eb(x + pw / 2, y0 + h / 2, Math.min(70, pw - 14), 44) + eb(x + pw / 2, y0 - 30, Math.min(56, pw - 10), 40);
        x += pw; });
      if (o.left) s += txt(x0 + w - 64, y0 + h + 30, 'left:', { size: 18, w: 700, fill: '#6E4300', anchor: 'end' }) + eb(x0 + w - 30, y0 + h + 30, 50, 36); }
    return svg(W, y0 + h + 56, s);
  }
  // a number line from 0 to N with jumps of d (q jumps, not numbered); the end N in a box below the tick labels;
  // o.count: the gap from the last jump to N bracketed "left over"
  function dvJumps(N, d, o) {
    o = o || {}; const q = Math.floor(N / d), r = N - q * d, W = 640, x0 = 30, X = v => x0 + v * (W - 70) / N, Y = 120; let s = defs + `<line x1="${x0 - 10}" x2="${W - 20}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    for (let k = 0; k <= q; k++) { const v = k * d; s += `<line x1="${X(v)}" x2="${X(v)}" y1="${Y - 9}" y2="${Y + 9}" stroke="${INK}" stroke-width="2"/>` + txt(X(v), Y + 30, v, { size: q > 9 ? 14 : 18, w: 500, fill: '#444' }); }
    s += `<line x1="${X(N)}" x2="${X(N)}" y1="${Y - 12}" y2="${Y + 52}" stroke="${RED}" stroke-width="3"/>` + box(X(N), Y + 76, N, RED, 22);
    for (let k = 0; k < q; k++) { const a = X(k * d), c = X((k + 1) * d), mx = (a + c) / 2, hh = Math.min(40, (c - a) * .55);
      s += `<path d="M${a} ${Y - 6}Q${mx} ${Y - 6 - hh * 2} ${c} ${Y - 6}" fill="none" stroke="${GOLD}" stroke-width="3"/>`; }
    if (o.count && r) { const a = X(q * d), c = X(N); s += `<path d="M${a} ${Y - 40}V${Y - 48}H${c}V${Y - 40}" fill="none" stroke="${GOLD}" stroke-width="3"/>` + txt((a + c) / 2 - 8, Y - 62, 'left over', { size: 16, w: 700, fill: '#6E4300', anchor: c > W - 90 ? 'end' : 'middle' }); }
    return svg(W, Y + 112, s);
  }
  // the parts side by side, each a box holding its own pieces (base ten blocks or place value counters), the part's number above it
  function dvSplitPic(parts, hi, blk) {
    const n = hi + 1, cells = parts.map(p => { const dg = dgt(p, n), ks = []; for (let k = hi; k >= 0; k--) if (dg[k]) ks.push(k);
      const lines = ks.map(k => ({ k, c: dg[k], sz: dvCell(k, dg[k], blk) })); return { p, lines, w: Math.max(90, ...lines.map(l => l.sz.w)) + 24, h: lines.reduce((a, l) => a + l.sz.h + 8, 16) }; });
    const H = 60 + Math.max(...cells.map(c => c.h)) + 12; let x = 14, s = '';
    cells.forEach(c => { s += box(x + c.w / 2, 26, fmt(c.p), RED, 22) + `<rect x="${x}" y="56" width="${c.w}" height="${c.h}" rx="12" fill="#F4F6F9" stroke="${INK}" stroke-width="2"/>`;
      let y = 64; c.lines.forEach(l => { s += dvItems(l.k, l.c, x + 12, y, { blk }); y += l.sz.h + 8; }); x += c.w + 24; });
    return svg(x, H, s);
  }
  // counters (or dots) in groups of d with the rest left over; o.dots: drawn dots (See it); o.rows: dealt into d rows instead of groups
  function dvSmall(N, d, o) {
    o = o || {}; const q = Math.floor(N / d), r = N - q * d, R = o.dots ? 7 : 9, S = 22; let s = '', W, H;
    const dot = (cx, cy, c) => o.dots ? `<circle cx="${cx}" cy="${cy}" r="${R}" fill="${c === GOLD ? GOLD : INK}"/>` : DOT(cx, cy, R, c);
    if (o.rows) { W = 110 + Math.max(q, 1) * S + 40; H = 20 + d * 36 + (r ? 50 : 10);
      for (let row = 0; row < d; row++) { const y = 26 + row * 36; s += txt(70, y, `row ${row + 1}`, { size: 15, w: 600, anchor: 'end' }) + `<line x1="80" x2="${W - 20}" y1="${y + 16}" y2="${y + 16}" stroke="#D5DAE1" stroke-width="1.5"/>`;
        for (let i = 0; i < q; i++) s += dot(96 + i * S, y, RED); }
      if (r) { const y = 26 + d * 36 + 8; s += txt(70, y, 'left over', { size: 15, w: 700, fill: '#6E4300', anchor: 'end' }); for (let i = 0; i < r; i++) s += dot(96 + i * S, y, GOLD); }
      return svg(Math.max(W, 260), H, s); }
    const per = Math.min(q, 5), gw = Math.min(d, 5) * S + 14, gh = Math.ceil(d / 5) * S + 14; W = 30 + per * (gw + 14) + 60; H = 20 + Math.ceil(q / per) * (gh + 12) + (r ? 50 : 10);
    for (let g = 0; g < q; g++) { const gx = 20 + (g % per) * (gw + 14), gy = 14 + Math.floor(g / per) * (gh + 12);
      s += `<rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" rx="${gh / 2}" fill="none" stroke="${GOLD}" stroke-width="3.5"/>`;
      for (let k = 0; k < d; k++) s += dot(gx + 18 + (k % 5) * S, gy + 18 + Math.floor(k / 5) * S, RED); }
    if (r) { const y = H - 26; s += txt(20, y, 'left over:', { size: 16, w: 700, fill: '#6E4300', anchor: 'start' }); for (let i = 0; i < r; i++) s += dot(120 + i * S, y, GOLD); }
    return svg(Math.max(W, 280), H, s);
  }
  T.push({ id: 'divide-by-1-digit', match(t, ctx) {
    ctx = ctx || {}; const card = ctx.card || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, ''); if (!/^[2-5]$/.test(G)) return null;
    const gn = +G, quick = ctx.mode === 'quick', el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const tagEl = el ? el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/ ?Round up Drop it The answer Share it/, '').replace(/\s+/g, ' ').replace(/[“”]/g, '"').replace(/’/g, "'").trim();
    // one rule for a plain written fact ("852 ÷ 4 ="): a Warm-up (it has a tag) is claimed in any lesson, a Check in any division
    // lesson; the lesson-name test below is for every other problem
    const plain = quick && new RegExp(`^${DV_NUM}\\s*÷\\s*\\d\\s*=$`).test(t), plainOK = plain && (!!tag || /divi/.test(lid));
    if (!plainOK && /fraction|decimal|by-10|by-100|multiples-of-10|efficient|factors|powers-of-10|area-model.*2-digit|2-digit-number-with-an-area|long-division|exponent|times-table|related-facts|link-multiplication|sharing-and-grouping|divide-by-[2-9]\b|multiply-and-divide-by/.test(lid)) return null;
    if (/×|\d\.\d|\d\s*\/\s*\d|\b(?:true|false|tiny|says?|said|right|wrong|correct|agree|disagree|explain|why|circle|compare|greatest|smallest|missing|estimate|factors?|halve|half|efficient|thinks?|possible|definitely|which|costs?|pays?|QR|riyals?|dh|how much|empty|digits?|place|times table|mistake|answers|in all|altogether|total)\b|[<>◯□★−]/i.test(t)) return null;
    const SH = /\bshares?\b|\bshared\b|equally|\bbetween\b|into \d+ (?:equal )?[a-z]+|\d+ [a-z]+ hold \d+|in \d+ equal parts/i;
    const GR = /groups? of \d|(?:holds?|seats?|takes|sleeps|uses) \d|\d+ [a-z]+ (?:fit|sit) |\bputs? \d+ [a-z]+ in each|\d+ [a-z]+ (?:in each|per|at each)\b|(?:boxes|packs|bags) of \d|\ba (?:pack|box|bag) (?:has|holds) \d|jumps? of \d|in \d+s\b|count (?:on|up) in|\bput \d+ in each|\brings? of \d/i;
    const cardTx = [card.tp || ''].concat(card.make || [], card.see || []).join(' ');
    const seeTx = (card.see || []).join(' ');
    const DIV = new RegExp(DV_NUM + '\\s*÷\\s*(\\d+)(?![\\d,])', 'g');
    const divs = [...t.matchAll(DIV)].map(m => ({ N: pnum(m[1]), d: +m[2], s: m[1], i: m.index, end: m.index + m[0].length }));
    const blanks = (t.match(/(?<![\d,]\s*)÷\s*\d+\s*=/g) || []).length;   // "÷ 6 =" with no number before it: a part still to find
    let N = null, d = null, kind = null, parts = null, partsGiven = false, cardParts = false, story = null, people = null, shareOnly = false;
    // ---- the parts named in the words
    let m;
    if ((m = new RegExp(`Partition ${DV_NUM} into ${DV_NUM} and ${DV_NUM}`).exec(t))) parts = [pnum(m[2]), pnum(m[3])], N = pnum(m[1]);
    else if ((m = new RegExp(`partitions ${DV_NUM} into ${DV_NUM} and ${DV_NUM} to divide by (\\d)\\.`).exec(t))) parts = [pnum(m[2]), pnum(m[3])], N = pnum(m[1]), d = +m[4];
    else if ((m = new RegExp(`Use ${DV_NUM} = ${DV_NUM} \\+ ${DV_NUM}(?: \\+ ${DV_NUM})?\\.`).exec(t))) parts = [m[2], m[3], m[4]].filter(Boolean).map(pnum), N = pnum(m[1]);
    if (parts) { partsGiven = true; kind = 'part'; }
    else if (!divs.length && (m = new RegExp(`^Partition ${DV_NUM}\\. Then divide (?:each part )?by (\\d)\\.$`).exec(t))) { N = pnum(m[1]); d = +m[2]; kind = 'part'; }
    if (divs.length) {
      const main = divs[0];
      if (N != null && main.N !== N) return null;
      N = main.N; if (d != null && main.d !== d) return null; d = main.d;
      const others = divs.slice(1);
      if (others.some(x => x.d !== d)) return null;
      const sub = partsGiven ? [] : others.filter(x => x.N !== N);
      if (sub.length) {   // "800 ÷ 4 = 40 ÷ 4 = 4 ÷ 4 = 844 ÷ 4 =": the parts
        if (sub.length < 2 && !blanks) return null;
        const ps = sub.map(x => x.N); if (ps.reduce((a, b) => a + b, 0) !== N) return null;
        if (parts && ps.join() !== parts.join()) return null;
        parts = ps; partsGiven = true; kind = 'part';
      }
    } else if (kind === 'part') {
    } else if (SH.test(t) || GR.test(t) || /equal (?:pieces|parts)/i.test(t)) {
      story = 1;
    } else if (!parts) return null;
    // ---- a story with no ÷ written: the two numbers from the words
    if (story && N == null) {
      const tn = /(?:^|\s)1\. [A-Z]/.test(t) && /\s2\. [A-Z]/.test(t) ? t.replace(/(^|\s)[1-4]\.\s(?=[A-Z])/g, '$1  ') : t;
      const nums = [...tn.matchAll(new RegExp(DV_NUM, 'g'))].map(x => ({ v: pnum(x[1]), i: x.index, s: x[1] })).filter(x => x.v !== 1);   // "How long is 1 piece?": 1 is not one of the numbers
      let q;
      if ((q = /\b([A-Z][a-z]+) and (?:(?:his|her|their) )?(\d) friends share\b/.exec(t)) || (q = /\bwith (?:himself|herself|themselves) and (?:(?:his|her|their) )?(\d) friends\b/.exec(t))) {
        const n = +(q[2] || q[1]); d = n + 1; people = { who: q[2] ? q[1] : (/^([A-Z][a-z]+) has/.exec(t) || [])[1], n };
        if (!people.who) return null;
        const rest = nums.filter(x => x.v !== n || x.i < q.index || x.i > q.index + q[0].length); if (rest.length !== 1) return null; N = rest[0].v; shareOnly = true;
      } else {
        if (nums.length !== 2) return null;
        const [a, b] = nums, big = a.v >= b.v ? a : b, small = a.v >= b.v ? b : a; if (small.v < 2 || small.v > 9) return null;
        N = big.v; d = small.v;
      }
    }
    if (N == null || d == null || d < 2 || d > 9 || N <= d) return null;
    if (divs.filter(x => x.N !== N || x.d !== d).length && kind !== 'part') return null;
    const D = dvCols(N, d), r = D.r;
    const divLesson = /divi|interpret|-div(?:-|$)/.test(lid);   // outside a division lesson: only a written ÷ with no remainder (a warm-up fact)
    if (!divLesson && (story || r || kind)) return null;
    if (!divLesson && quick && !tag && D.q < 100) return null;   // a Check with a 1- or 2-digit answer outside a division lesson: the card works it in its own context (halve, fold, the angle)
    if (!divLesson && !quick && /[a-z]/i.test(t.replace(DIV, '').replace(/find the value of/ig, ''))) return null;   // outside a division lesson, a full problem is only the bare division ("Find the value of 864 ÷ 4.")
    // sharing or grouping: the story's words, then the card's
    const cm = (card.make || []).join(' ');
    let mode = shareOnly || SH.test(t) ? 'share' : GR.test(t) ? 'group' : /groups of \d|ring groups|make groups|fill (?:cups|boxes)|\bput \d+ in each|\brings? of \d/i.test(cm) && !/\b(?:share|deal)\b/i.test(cm) ? 'group' : 'share';
    // what the story asks after the division
    const askN = (/How many (?:full )?([a-z]+)\b(?! (?:does|do|did) each| each)/i.exec(t) || [])[1], cont = askN && !/^(?:are|is|in|left|more|of)$/.test(askN) ? askN : null;
    const thM = new RegExp(`(?:^|[^\\d,])${fmt(N)} ([a-z]+)(?: ([a-z]+))?`).exec(t);
    const thing = !thM ? null : thM[2] && /(?:s|children|people)$/.test(thM[2]) && !/(?:s|children|people)$/.test(thM[1]) ? `${thM[1]} ${thM[2]}` : /(?:s|children|people)$/.test(thM[1]) ? thM[1] : null;
    let interp = null;
    if (/\bneeded\b|\bneed\b|so all go|for all the/i.test(t)) interp = 'up';
    else if (/\bfull\b|\bfill\b|filled/i.test(t)) interp = 'down';
    else if (/left over|\bleft\b|not packed/i.test(t)) interp = 'left';
    if (interp === 'up' && !cont) return null;
    const small = N < 10 * d;
    if (small && kind === 'part') return null;
    if (small && !r) return null;           // an exact small fact belongs to the times tables
    if (/area model/i.test(t)) kind = 'area';
    if (!kind && !small && (/part-whole|divide each part|complete the parts|partition|into 2 multiples|^complete\. find\b/i.test(t))) kind = 'part';
    if (!kind) kind = small ? 'small' : mode;
    // the parts for a part-whole model: the words, else the card's guide lines (57 = 30 + 27, "part-whole: 60 and 8"), else column by column
    if (kind === 'part' && !parts) {
      const cp = new RegExp(`${fmt(N)} = ${DV_NUM} \\+ ${DV_NUM}(?: \\+ ${DV_NUM})?`).exec(cardTx) || new RegExp(`(?:part-whole(?: model)?:?(?: ${fmt(N)} into)?|Partition ${fmt(N)}(?::| into)?|Split(?: ${fmt(N)})? into|Split the [a-z]+ into \\d [a-z]+:) ${DV_NUM} and ${DV_NUM}`).exec(cardTx);
      if (cp) { parts = cp.slice(1).filter(Boolean).map(pnum); cardParts = true; }
      else { parts = []; D.cols.forEach((c, i) => { const last = i === D.cols.length - 1; const p = last ? c.have * 10 ** c.k : c.q * d * 10 ** c.k; if (p) parts.push(p); }); }
      if (parts.reduce((a, b) => a + b, 0) !== N) return null;
      if (blanks && blanks !== parts.length) return null;
    }
    if (kind === 'part') { if (parts.length < 2 || parts.length > 4 || parts.slice(0, -1).some(p => p % d)) return null; }
    // ---- steps
    const make = [], see = [];
    const nm = (k, n) => dvPl(k, n);
    const cnt0 = D.dg.slice();
    const W4 = gn >= 4 || N >= 1000 || /short division/i.test(t + ' ' + lid);
    const noun = /\bcubes\b/i.test(t) ? 'cubes' : /\bsticks\b/i.test(t) ? 'sticks' : 'counters';
    const tail = [];   // the story's last step
    const contS = cont ? dvSing(cont) : '';
    // the remainder story's question (asked, not told; once, as the last Make it step)
    const lo = thing && thing !== cont ? thing : 'ones';
    if (interp === 'up' && r) tail.push(`Do the ${lo} left over need a ${contS}?`);
    if (interp === 'up' && !r) tail.push(`Are any ${lo} left over?`);
    if (interp === 'down' && r) tail.push(`Do the ${lo} left over fill a ${contS}?`);
    const tailStep = () => { if (tail.length) make.push({ text: tail.join(' ') }); };
    if (people) make.push({ text: `${people.who} and ${people.n} friends is ${d} people. Share into ${d} rows.` });
    if (kind === 'small') {
      const things = noun;
      make.push({ text: `Count out ${N} ${things}.`, pic: () => loosePic(N) });
      if (mode === 'share') {
        make.push({ text: `Deal them into ${d} rows, one at a time. Stop when you cannot give every row one more.`, pic: () => dvSmall(N, d, { rows: true }) });
        make.push({ text: `Count the ${things} in one row. Count the ${things} left over.` });
      } else {
        make.push({ text: `Put them in groups of ${d}. Stop when you cannot make one more group.`, pic: () => dvSmall(N, d) });
        make.push({ text: `Count the ${cont || 'groups'}. Count the ${things} left over.` });
      }
      tailStep();
      const dots = /\bdots?\b|\bring\b/i.test(seeTx) && !/number line|jump/i.test(seeTx);
      if (mode === 'share' && !/number line|jump/i.test(seeTx)) {
        see.push({ text: `Draw ${d} rows. Draw ${N} dots, one in each row in turn. Stop when you cannot give every row one more.`, pic: () => dvSmall(N, d, { rows: true, dots: true }) });
        see.push({ text: `Count the dots in one row. Count the dots left over.` });
      } else if (dots) {
        see.push({ text: `Draw ${N} dots. Ring groups of ${d}.`, pic: () => dvSmall(N, d, { dots: true }) });
        see.push({ text: `Count the rings. Count the dots left over.` });
      } else {
        see.push({ text: `Draw a number line from 0 to ${N}. Jump ${d} at a time from 0. Stop before you pass ${N}.`, pic: () => dvJumps(N, d) });
        see.push({ text: `Count the jumps. The gap from the last jump to ${N} is left over.`, pic: () => dvJumps(N, d, { count: true }) });
      }
      const qk = mode === 'share' && !/number line|jump/i.test(seeTx) ? { text: `Draw ${d} rows. Draw ${N} dots, one in each row in turn. Count the dots in one row and the dots left over.`, pic: see[0].pic } : dots ? { text: `Draw ${N} dots. Ring groups of ${d}. Count the rings and the dots left over.`, pic: see[0].pic } : { text: `Count up in ${d}s from 0. Stop before you pass ${N}. Count the jumps and what is left over.`, pic: () => dvJumps(N, d, { count: true }) };
      return { type: 'divide-by-1-digit', kind, make: quick ? [] : make, see: quick ? [qk] : see, full: gn <= 3 };
    }
    // Make it, column by column (share or group); a part-whole problem with its parts given shares part by part
    const blk = gn <= 3 && N < 1000 && !/counters?/i.test(t + ' ' + cm);   // G2-G3: base ten blocks, unless the card uses counters
    const mat = blk ? (D.hi >= 2 ? 'hundred flats, ten rods and cubes' : 'ten rods and cubes') : 'place value counters', pcs = blk ? 'blocks' : 'counters';
    const ringNote = k => k >= 1 ? ` A ring in the ${nm(k, 2)} is ${fmt(10 ** k)} ${cont || 'groups'}.` : '';
    // the steps for one column c (from dvCols) of the amount being shared or grouped; first: the opening words for its first column
    const colText = (c, first, md) => {
      md = md || mode;
      const k = c.k, last = k === 0, P = nm(k, 2);
      let tx = c.inn ? `Now there ${c.have === 1 ? 'is' : 'are'} ${c.have} ${nm(k, c.have)}. ` : first || '';
      const subj = c.inn ? (c.have === 1 ? 'It' : 'They') : `The ${c.have} ${nm(k, c.have)}`;
      if (!c.q) {
        if (last) return tx + `${subj} cannot ${md === 'share' ? `go into ${d} rows` : `make a group of ${d}`}. ${c.have === 1 ? 'It is' : 'They are'} left over.`;
        return tx + `${subj} cannot ${md === 'share' ? `go into ${d} rows` : `make a group of ${d}`}. Exchange ${c.have === 1 ? 'it' : 'them'} for ${c.have * 10} ${nm(k - 1, 2)}.`;
      }
      if (first == null || c.inn) tx += md === 'share' ? `${c.inn ? 'Share them' : `Share the ${c.have} ${nm(k, c.have)}`} into ${d} rows, one at a time.` : `${c.inn ? 'Ring' : `In the ${P}, ring`} groups of ${d}.${ringNote(k)}`;
      if (!last && c.left) tx += ` ${c.left} ${nm(k, c.left)} ${c.left === 1 ? 'is' : 'are'} left. Exchange ${c.left === 1 ? 'it' : 'them'} for ${c.left * 10} ${nm(k - 1, 2)}.`;
      return tx.replace(/\s+/g, ' ').trim();
    };
    const colMake = () => {
      make.push({ text: `Make ${fmt(N)} with ${mat}.`, pic: mode === 'share' ? () => dvRowsPic(D.hi, d, D.dg.map(() => 0), cnt0, { blk }) : () => dvRingPic(D.hi, d, cnt0, { blk }) });
      const per = D.dg.map(() => 0), pile = cnt0.slice(), cnt = cnt0.slice(), rings = {};
      D.cols.forEach((c, i) => {
        const k = c.k, last = k === 0;
        if (!c.have) { if (D.cols.slice(0, i).some(x => x.have)) make.push({ text: `There are no ${nm(k, 2)} to share.` }); return; }
        const tx = colText(c);
        // the state after this column
        per[k] = c.q; pile[k] = last ? c.left : 0; const goneK = last ? 0 : c.left; if (!last) { pile[k - 1] = D.dg[k - 1] + c.left * 10; }
        rings[k] = c.q; cnt[k] = c.q * d + (last ? c.left : 0); if (!last) cnt[k - 1] = D.dg[k - 1] + c.left * 10;
        const snap = { per: per.slice(), pile: pile.slice(), cnt: cnt.slice(), rings: Object.assign({}, rings), gone: goneK ? { [k]: goneK } : {}, newN: !last && c.left ? { [k - 1]: c.left * 10 } : {} };
        make.push({ text: tx, pic: mode === 'share' ? () => dvRowsPic(D.hi, d, snap.per, snap.pile, { gone: snap.gone, newN: snap.newN, blk }) : () => dvRingPic(D.hi, d, snap.cnt, { rings: snap.rings, gone: snap.gone, newN: snap.newN, blk }) });
      });
      const end = mode === 'share' ? `Count the ${pcs} in one row, column by column.` : 'Count the rings in each column.';
      make.push({ text: `${end}${r ? ' The ones left over are the remainder.' : ''}` });
      tailStep();
    };
    if (kind === 'part' && partsGiven) {
      // the parts given: split the pieces into the parts, then share part by part, each column with its own picture and exchange
      const n = D.hi + 1, zero = D.dg.map(() => 0);
      make.push({ text: `Make ${fmt(N)} with ${mat}.`, pic: () => dvRowsPic(D.hi, d, zero, cnt0, { blk }) });
      const fit = D.dg.every((g, k) => parts.reduce((t2, p) => t2 + (dgt(p, n)[k] || 0), 0) === g) && parts.every(p => p < 10 ** n);
      make.push({ text: `Split the ${pcs} into ${parts.length} parts: ${pv3List(parts.map(fmt))}.${fit ? '' : ' Exchange where you need to.'}`, pic: () => dvSplitPic(parts, D.hi, blk) });
      const per = zero.slice();
      parts.forEach((p, pi) => {
        const rest = k => parts.slice(pi + 1).reduce((a, q2) => a + dgt(q2, n)[k], 0), pile = zero.map((_, k) => rest(k) + dgt(p, n)[k]);
        let first = true;
        dvCols(p, d).cols.forEach(c => {
          const k = c.k, last = k === 0; if (!c.have) return;
          const tx = first ? colText(c, c.q && !onePlace(p) ? `Share the ${c.have} ${nm(k, c.have)} of ${fmt(p)} into ${d} rows.` : `Share the ${fmt(p)} into ${d} rows. `, 'share') : colText(c, undefined, 'share'); first = false;
          per[k] += c.q; pile[k] = rest(k) + (last ? c.left : 0); if (!last) pile[k - 1] += c.left * 10;
          const snap = { per: per.slice(), pile: pile.slice(), gone: !last && c.left ? { [k]: c.left } : {}, newN: !last && c.left ? { [k - 1]: c.left * 10 } : {} };
          make.push({ text: tx, pic: () => dvRowsPic(D.hi, d, snap.per, snap.pile, { gone: snap.gone, newN: snap.newN, blk }) });
        });
      });
      make.push({ text: `Count the ${pcs} in one row, column by column.${r ? ' The ones left over are the remainder.' : ''}` });
      tailStep();
    } else colMake();
    // See it
    const shown = partsGiven ? parts.map(fmt) : parts ? parts.map(() => '') : null;
    if (kind === 'part') {
      see.push({ text: `Draw a part-whole model. ${fmt(N)} is the whole.${partsGiven ? ` The parts are ${pv3List(parts.map(fmt))}.` : ''}`, pic: () => dvPW(fmt(N), shown, d) });
      if (!partsGiven) {
        const placeParts = parts.every(p => onePlace(p) || p < 10) && parts.length === D.cols.filter(c => c.dig).length && D.cols.every(c => !c.inn);
        const c1 = D.cols.find(c => c.q), most = c1.q * d * 10 ** c1.k;
        see.push({ text: cardParts && parts[0] !== most ? `Split ${fmt(N)} into ${parts.length} parts you can divide by ${d}. Write them in the parts.` : placeParts ? `Split ${fmt(N)} into its place value parts. Write them in the parts.` : `Find the most ${nm(D.cols.find(c => c.q).k, 2)} that ${mode === 'group' ? `make full groups of ${d}` : `share equally into ${d} groups`}. That is one part.${parts.length > 2 ? ' Do the same with the next place.' : ''} The rest is the last part.` });
      }
      see.push({ text: `Divide each part by ${d}. Then add the answers.${r ? ' The last part has a remainder.' : ''}` });
    } else if (kind === 'area') {
      const ch = D.cols.filter(c => c.q).map(c => c.q * 10 ** c.k);
      see.push({ text: `Draw a rectangle. Write ${d} on the side and ${fmt(N)} for the area.`, pic: () => dvArea(N, d) });
      // ask, do not tell: the parts on top and what is left stay empty boxes for the student
      ch.forEach((w, i) => { const k = ndig(w) - 1;
        see.push({ text: `How many ${k ? `${nm(k, 2)} of ${d}` : `${d}s`} fit in ${i ? 'what is left' : fmt(N)}? Write ${k ? `that many ${nm(k, 2)}` : 'it'} on top. Take it away.`, pic: () => dvArea(N, d, { parts: ch, shown: i + 1, left: i === ch.length - 1 ? r : 0 }) }); });
      see.push({ text: `Add the parts on top.${r ? ' What is left is the remainder.' : ''}` });
    } else if (W4) {
      const small_ = {}; D.cols.forEach((c, i) => { const nx = D.cols[i + 1]; if (nx && c.left) small_[nx.k] = c.left; });
      if (mode === 'share') see.push({ text: `Draw a bar for ${fmt(N)}. Split it into ${d} equal parts.`, pic: () => barPic(fmt(N), d) });
      // "the division bar" where a bar model is drawn too, so the two bars are not mixed up
      see.push({ text: `Write ${fmt(N)} under the ${mode === 'share' ? 'division bar' : 'bar'} and ${d} in front.`, pic: () => dvBus(N, d, { rem: !!r }) });
      const c0 = D.cols[0], zeroMid = D.cols.some((c, i) => i && !c.q && D.cols.slice(0, i).some(x => x.q)), busPic = () => dvBus(N, d, { small: small_, rem: !!r });
      // short division in short steps, one idea each (the notes only where they apply)
      if (!c0.q) see.push({ text: `${c0.dig} is less than ${d}. Leave its box empty. Start with ${c0.dig * 10 + D.dg[c0.k - 1]}.`, pic: busPic });
      see.push({ text: `Divide each place by ${d}, from the left. Write the answer digit above it.`, pic: busPic });
      if (Object.keys(small_).length) see.push({ text: `Write what is left small, just before the next digit.`, pic: busPic });
      if (zeroMid) see.push({ text: mode === 'group' ? 'A place with no group gets a 0.' : 'A place that cannot share gets a 0.', pic: busPic });
      see.push({ text: `${r ? 'What is left at the ones is the remainder. Write it after r.' : 'Read the digits on top.'}` });
    } else if (mode === 'share' && !/part-whole/i.test(seeTx) && (N < 100 || onePlace(N) || /\brows?\b|chart|circles?|sticks?/i.test(seeTx))) {
      const per = D.dg.map(() => 0); D.cols.forEach(c => { per[c.k] = c.q; });
      see.push({ text: `Draw a ${D.cols.map(c => PV3_FULL[c.k]).join(' | ')} chart with ${d} rows.`, pic: () => dvSketch(D.hi, d, per, r, { empty: true }) });
      const exch = D.cols.filter(c => c.k && c.left).map(c => ({ k: c.k, n: c.left }));
      see.push({ text: `Draw the ${pv3List(D.cols.filter(c => c.q).map(c => c.k === 2 ? 'hundreds as squares' : c.k === 1 ? 'tens as sticks' : 'ones as dots'))}, one in each row in turn.${exch.length ? ' Cross out a piece you exchange.' : ''}${r ? ' Draw the ones left over beside it.' : ''}`, pic: () => dvSketch(D.hi, d, per, r, { exch }) });
      see.push({ text: `Read one row.${r ? ' The ones left over are the remainder.' : ''}` });
    } else {
      const ps = []; D.cols.forEach((c, i) => { const last = i === D.cols.length - 1, p = last ? c.have * 10 ** c.k : c.q * d * 10 ** c.k; if (p) ps.push(p); });
      if (ps.length < 2 || ps.length > 4) return null;
      parts = ps;
      see.push({ text: `Draw a part-whole model. ${fmt(N)} is the whole.`, pic: () => dvPW(fmt(N), ps.map(() => ''), d) });
      const placeParts = D.cols.every(c => !c.inn) && ps.length === D.cols.filter(c => c.dig).length;
      see.push({ text: placeParts ? `Split ${fmt(N)} into its place value parts. Write them in the parts.` : `Find the most ${nm(D.cols.find(c => c.q).k, 2)} that ${mode === 'group' ? `make full groups of ${d}` : `share equally into ${d} groups`}. That is one part.${ps.length > 2 ? ' Do the same with the next place.' : ''} The rest is the last part.` });
      see.push({ text: `Divide each part by ${d}. Then add the answers.${r ? ' The last part has a remainder.' : ''}` });
    }
    if (people && see.length) see[0] = Object.assign({}, see[0], { text: `${people.who} and ${people.n} friends is ${d} people. ${see[0].text}` });
    const qk = W4 && kind !== 'part' && kind !== 'area' ? { text: `Write ${fmt(N)} ÷ ${d} as short division. Divide each place from the left.`, pic: () => dvBus(N, d, { rem: !!r }) }
      : kind === 'part' ? { text: `Split ${fmt(N)} into parts you can divide by ${d}. Divide each part. Add the answers.`, pic: see[0].pic }
      : { text: `${mode === 'share' ? `Share ${fmt(N)} into ${d} rows` : `Ring groups of ${d} in ${fmt(N)}`}, one place at a time from the biggest.${D.cols.some(c => c.inn) ? ' Exchange what is left for the next place.' : ''}`, pic: () => { const per = D.dg.map(() => 0); D.cols.forEach(c => { per[c.k] = c.q; }); return mode === 'share' && D.hi <= 2 ? dvSketch(D.hi, d, per, r, { empty: true, title: fmt(N) }) : dvBus(N, d, { rem: !!r }); } };
    return { type: 'divide-by-1-digit', kind, mode, make: quick ? [] : make, see: quick ? [qk] : see, full: gn <= 3 };
  } });

  /* ---------------------------------------------------------------- perimeter: the distance around a shape (G2-G5)
     Rectangles, squares, regular and other polygons, rectilinear shapes and shapes on a grid: by counting unit lengths on
     the grid, by adding the side lengths, or by the rectangle and regular polygon short ways the card writes (2 × (l + w),
     2 × l + 2 × w, n × side); a missing side from the perimeter; perimeter stories. Sides come from the problem's words or
     from the card's own picture (its shape, side labels, equal marks, grid squares, rulers). Make it (always, full mode):
     a paper strip for each side, laid end to end in one line; a counter moved round a grid shape one unit at a time; a strip
     as long as the perimeter folded or cut. See it: the shape drawn big with every side labeled, missing sides found from the
     sides across from them (work shown, the side left as a box), then the sides ticked as they are added. Quick: See it only.
     Area and perimeter together, reasoning cards (says, true or false, explain), drawing and measuring tasks are left out. */
  const PE_UNIT = '(cm|mm|km|m|inches|inch|in|feet|foot|ft|yards?|yd|units?)';
  const PE_NUM = '(\\d+(?:\\.\\d+)?)';
  const peF = v => { const r = Math.round(v * 100) / 100; return Math.abs(r) >= 1000 ? r.toLocaleString('en-US') : String(r); };
  const peWord = u => ({ in: 'inches', inch: 'inches', ft: 'feet', foot: 'feet', yd: 'yards', yard: 'yards', unit: 'units' })[u] || u;
  const peOne = u => ({ cm: 'centimeter', mm: 'millimeter', m: 'meter', km: 'kilometer', inches: 'inch', feet: 'foot', yards: 'yard', units: 'unit' })[peWord(u)] || u;
  const PE_N = { 3: 'triangle', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon' };
  const PE_WN = { three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
  const PE_SN = { triangle: 3, square: 4, rectangle: 4, pentagon: 5, hexagon: 6, heptagon: 7, octagon: 8, nonagon: 9, decagon: 10 };
  const peList = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  const peTimes = n => ({ 2: 'twice', 3: '3 times', 4: '4 times' })[n] || `${n} times`;
  // the card's picture: one shape (polygon, closed path or thick rect; or grid cells), its labels, equal marks, grid, rulers
  function peRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest('svg')) && !x.closest('.answer'));
    if (!svgs.length) return { none: true };
    if (svgs.length > 1) return null;
    const S = svgs[0], A = (n, k) => parseFloat(n.getAttribute(k));
    const off = n => { let x = 0, y = 0; for (let p = n.parentElement; p && p !== S; p = p.parentElement) { const tf = (p.getAttribute('transform') || '').trim(); if (!tf) continue;
      const m = /^translate\(\s*([-\d.]+)[ ,]+([-\d.]+)\s*\)$/.exec(tf); if (!m) return null; x += +m[1]; y += +m[2]; } return [x, y]; };
    const stroke = n => (n.getAttribute('stroke') || '').toLowerCase(), DARK = s => /^(#222|#222222|#000|#000000|black)$/.test(s);
    let shapes = [];
    S.querySelectorAll('polygon').forEach(p => { if (!DARK(stroke(p))) return; const o = off(p); if (!o) return;
      const pts = (p.getAttribute('points') || '').trim().split(/\s+/).map(q => q.split(',').map(Number)).map(([x, y]) => [x + o[0], y + o[1]]);
      if (pts.length >= 3 && pts.every(q => q.length === 2 && q.every(isFinite))) shapes.push(pts); });
    S.querySelectorAll('path').forEach(p => { if (!DARK(stroke(p))) return; const d = (p.getAttribute('d') || '').trim();
      if (!/^M[\d.,\s-]+(?:L[\d.,\s-]+)+Z$/i.test(d)) return; const o = off(p); if (!o) return;
      const pts = [...d.matchAll(/[ML]\s*([-\d.]+)[ ,]\s*([-\d.]+)/gi)].map(m => [+m[1] + o[0], +m[2] + o[1]]); if (pts.length >= 3) shapes.push(pts); });
    S.querySelectorAll('rect').forEach(r => { if (!DARK(stroke(r)) || !(A(r, 'stroke-width') >= 2.5)) return; const o = off(r); if (!o) return;
      const x = A(r, 'x') + o[0], y = A(r, 'y') + o[1], w = A(r, 'width'), h = A(r, 'height'); if (w > 0 && h > 0) shapes.push([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]); });
    // one plain rectangle drawn in dark blue (no other shape, no grid): the shape itself
    if (!shapes.length) { const br = [...S.querySelectorAll('rect')].filter(r => /^#1f4e8c$/i.test(stroke(r)) && A(r, 'stroke-width') >= 3);
      if (br.length === 1 && S.querySelectorAll('rect').length === 1 && !S.querySelectorAll('line').length) { const r = br[0], o = off(r); if (o) { const x = A(r, 'x') + o[0], y = A(r, 'y') + o[1], w = A(r, 'width'), h = A(r, 'height'); if (w > 0 && h > 0) shapes.push([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]); } } }
    const key = p => p.map(q => q.map(v => Math.round(v)).join(',')).join(' '), seen = new Set();
    shapes = shapes.filter(p => { const k = key(p); if (seen.has(k)) return false; seen.add(k); return true; });
    const rulers = [...S.querySelectorAll('rect')].filter(r => /^#fbe7a1$/i.test(r.getAttribute('fill') || '')).map(r => { const o = off(r) || [0, 0]; return { x: A(r, 'x') + o[0], y: A(r, 'y') + o[1], w: A(r, 'width'), h: A(r, 'height') }; });
    const cells = [...S.querySelectorAll('rect[data-cell]')].filter(r => { const f = (r.getAttribute('fill') || '').toLowerCase(); return f && !/^(white|#fff|#ffffff|none)$/.test(f) && !DARK(stroke(r)); })
      .map(r => { const o = off(r) || [0, 0]; return { x: A(r, 'x') + o[0], y: A(r, 'y') + o[1], w: A(r, 'width'), h: A(r, 'height') }; });
    const glines = [...S.querySelectorAll('line')].filter(l => /^#(b9c6d3|9aa5b1|9aa3ad)$/.test(stroke(l))).map(l => [A(l, 'x1'), A(l, 'y1'), A(l, 'x2'), A(l, 'y2')]);
    const texts = [...S.querySelectorAll('text')].map(t => { const o = off(t) || [0, 0]; return { s: t.textContent.replace(/\s+/g, ' ').trim(), x: A(t, 'x') + o[0], y: A(t, 'y') + o[1], a: t.getAttribute('text-anchor') || 'start', f: A(t, 'font-size') || 20 }; }).filter(t => t.s);
    const ticks = [...S.querySelectorAll('line')].filter(l => DARK(stroke(l))).map(l => { const o = off(l) || [0, 0]; return [A(l, 'x1') + o[0], A(l, 'y1') + o[1], A(l, 'x2') + o[0], A(l, 'y2') + o[1]]; })
      .filter(q => Math.hypot(q[2] - q[0], q[3] - q[1]) < 30);
    return { shapes, cells, glines, texts, ticks, rulers };
  }
  // the outline of grid cells as one clockwise loop (null for holes or two pieces)
  function peCellLoop(cells, u) {
    const x0 = Math.min(...cells.map(c => c.x)), y0 = Math.min(...cells.map(c => c.y)), has = new Set();
    for (const c of cells) { if (Math.abs(c.w - u) > 1 || Math.abs(c.h - u) > 1) return null; const i = Math.round((c.x - x0) / u), j = Math.round((c.y - y0) / u); has.add(i + ',' + j); }
    const E = new Map(), add = (a, b) => { const k = a.join(','); if (E.has(k)) E.set(k, null); else E.set(k, b); }; let ne = 0;
    has.forEach(k => { const [i, j] = k.split(',').map(Number), H = (a, b) => has.has(a + ',' + b);
      if (!H(i, j - 1)) { add([i, j], [i + 1, j]); ne++; } if (!H(i + 1, j)) { add([i + 1, j], [i + 1, j + 1]); ne++; }
      if (!H(i, j + 1)) { add([i + 1, j + 1], [i, j + 1]); ne++; } if (!H(i - 1, j)) { add([i, j + 1], [i, j]); ne++; } });
    if ([...E.values()].some(v => v === null)) return null;
    const st = [...E.keys()][0].split(',').map(Number), loop = [st]; let cur = st;
    for (let g = 0; g < ne; g++) { const nx = E.get(cur.join(',')); if (!nx) return null; if (nx[0] === st[0] && nx[1] === st[1]) { if (g !== ne - 1) return null; break; } loop.push(nx); cur = nx; }
    if (loop.length !== ne) return null;
    return loop.map(([i, j]) => [x0 + i * u, y0 + j * u]);
  }
  // corners only (drop points in the middle of a straight side), clockwise on screen, starting at the top left
  function peTidy(V) {
    let P = V.slice();
    for (let changed = true; changed && P.length > 3;) { changed = false;
      for (let i = 0; i < P.length; i++) { const a = P[(i + P.length - 1) % P.length], b = P[i], c = P[(i + 1) % P.length];
        if (Math.abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) < 1e-6 * (1 + Math.hypot(b[0] - a[0], b[1] - a[1]) * Math.hypot(c[0] - b[0], c[1] - b[1])) || Math.hypot(b[0] - a[0], b[1] - a[1]) < .5) { P.splice(i, 1); changed = true; break; } } }
    let ar = 0; P.forEach((a, i) => { const b = P[(i + 1) % P.length]; ar += a[0] * b[1] - b[0] * a[1]; });
    if (ar < 0) P.reverse();
    let k = 0; P.forEach((p, i) => { const q = P[k]; if (p[1] < q[1] - 1.5 || (Math.abs(p[1] - q[1]) <= 1.5 && p[0] < q[0])) k = i; });
    return P.slice(k).concat(P.slice(0, k));
  }
  const peSegD = (p, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], L2 = dx * dx + dy * dy || 1, t = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2)); return Math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy); };
  const peLab = s => { let m;
    if ((m = new RegExp(`^${PE_NUM}\\s*${PE_UNIT}?$`).exec(s))) return { v: +m[1], u: m[2] || '' };
    if ((m = new RegExp(`^(\\?|[a-z])\\s*${PE_UNIT}?$`).exec(s))) return { sym: m[1], u: m[2] || '' };
    return null; };
  // the shape from the card's picture: {V, sides:[{px, v, sym, marks, how}], grid (px per unit), ruler, unit}
  function peGeom(R) {
    if (!R || R.none) return null;
    let V = null, grid = null, ruler = false, unitKey = '';
    const texts = R.texts.filter(t => { const m = /^=\s*1\s*(cm|m|units?)$/.exec(t.s); if (m) { unitKey = m[1]; return false; } return true; });
    if (R.rulers.length) {
      const sh = R.shapes.filter(p => p.length === 4); if (sh.length !== 1) return null; V = sh[0];
      // the unit: the gap between the numbers printed on a ruler
      const inR = (t, r) => t.x >= r.x - 2 && t.x <= r.x + r.w + 2 && t.y >= r.y - 2 && t.y <= r.y + r.h + 26;
      let u = null;
      for (const r of R.rulers) { const ns = texts.filter(t => /^\d+$/.test(t.s) && inR(t, r)).sort((a, b) => +a.s - +b.s); if (ns.length < 2) return null;
        const horiz = r.w > r.h, gaps = ns.slice(1).map((t, i) => Math.abs(horiz ? t.x - ns[i].x : t.y - ns[i].y)); const g = gaps.reduce((a, b) => a + b, 0) / gaps.length;
        if (gaps.some(x => Math.abs(x - g) > 1.5)) return null; if (u && Math.abs(u - g) > 1.5) return null; u = g; }
      if (texts.some(t => !/^(\d+|cm|m|in)$/.test(t.s))) return null;
      grid = u; ruler = true;
    } else if (R.cells.length && !R.shapes.length) {
      const u = R.cells[0].w; V = peCellLoop(R.cells, u); if (!V) return null; grid = u;
      if (texts.some(q => { const L = peLab(q.s); return !L || L.sym; })) return null;
    } else {
      if (R.shapes.length !== 1) return null; V = R.shapes[0];
      if (R.glines.length >= 4) { const xs = [...new Set(R.glines.filter(l => Math.abs(l[0] - l[2]) < .5).map(l => Math.round(l[0] * 10) / 10))].sort((a, b) => a - b);
        const gs = xs.slice(1).map((x, i) => x - xs[i]).filter(g => g > 2); if (!gs.length) return null; const g = Math.min(...gs); if (gs.some(x => Math.abs(x / g - Math.round(x / g)) > .05)) return null; grid = g;
        if (texts.length) return null; }
    }
    V = peTidy(V); const n = V.length; if (n < 3 || n > 12) return null;
    const sides = V.map((a, i) => { const b = V[(i + 1) % n]; return { a, b, px: Math.hypot(b[0] - a[0], b[1] - a[1]), v: null, sym: null, marks: 0, how: null, ax: Math.abs(a[1] - b[1]) < 1 ? 'h' : Math.abs(a[0] - b[0]) < 1 ? 'v' : '' }; });
    if (grid) {
      for (const s of sides) { const k = s.px / grid; if (Math.abs(k - Math.round(k)) > .06 || Math.round(k) < 1) return null; s.v = Math.round(k); s.how = ruler ? 'ruler' : 'grid'; }
      if (ruler) R.rulers.forEach(r => { const hz = r.w > r.h, cx = r.x + r.w / 2, cy = r.y + r.h / 2; let best = null, bd = 1e9;
        sides.forEach(s => { if (s.ax !== (hz ? 'h' : 'v')) return; const d = hz ? Math.abs(s.a[1] - cy) : Math.abs(s.a[0] - cx); if (d < bd) { bd = d; best = s; } }); if (best) best.rul = true; });
      return { V, sides, grid, ruler, unit: unitKey || '', rect: n === 4 && sides.every(s => s.ax) };
    }
    // labels to sides: the nearest side to the label's middle
    // (the closest label and side pair first, each used once; a far label is kept only when the sides then match one scale)
    let unit = ''; const pairs = [], Ls = [];
    for (const t of texts) { const L = peLab(t.s); if (!L) return null; if (L.u) { if (unit && unit !== L.u) return null; unit = L.u; }
      const w = .55 * t.f * t.s.length, c = [t.x + (t.a === 'start' ? w / 2 : t.a === 'end' ? -w / 2 : 0), t.y - .33 * t.f], li = Ls.length; Ls.push({ L, f: t.f, used: false });
      sides.forEach((s, i) => pairs.push({ li, i, d: peSegD(c, s.a, s.b) })); }
    pairs.sort((x, y) => x.d - y.d); let far = false;
    for (const q of pairs) { const lb = Ls[q.li], s = sides[q.i]; if (lb.used || s.v != null || s.sym || q.d > 4.5 * lb.f) continue;
      lb.used = true; if (q.d > 2.6 * lb.f) far = true; if (lb.L.sym) s.sym = lb.L.sym; else { s.v = lb.L.v; s.how = 'lab'; } }
    const lost = Ls.some(x => !x.used);
    // equal marks: short dark lines across the middle part of a side
    for (const q of R.ticks) { const m = [(q[0] + q[2]) / 2, (q[1] + q[3]) / 2];
      let best = -1, bd = 1e9; sides.forEach((s, i) => { const d = peSegD(m, s.a, s.b); if (d < bd) { bd = d; best = i; } });
      if (best < 0 || bd > 6) return null; sides[best].marks++; }
    const scs = sides.filter(s => s.v != null).map(s => s.px / s.v), scale = scs.length && Math.max(...scs) / Math.min(...scs) < 1.06 ? scs.reduce((x, y) => x + y, 0) / scs.length : null;
    if (lost || (far && (!scale || scs.length < 3))) {
      // labels that sit far from their sides: one label for every side, and only one scale makes every side a whole number of units
      // with exactly the labels' lengths (the picture is drawn to scale)
      if (Ls.length !== n || Ls.some(x => x.L.sym) || sides.some(s => s.marks)) return null;
      const want = Ls.map(x => x.L.v).sort((x, y) => x - y).join(), fits = [];
      for (const s of sides) for (const x of Ls) { const k = s.px / x.L.v, vs = sides.map(q => q.px / k);
        if (vs.every(v => Math.abs(v - Math.round(v)) < .04 * Math.max(1, v)) && vs.map(v => Math.round(v)).sort((x, y) => x - y).join() === want && !fits.some(f => Math.abs(f / k - 1) < .03)) fits.push(k); }
      if (fits.length !== 1) return null;
      sides.forEach(s => { s.v = Math.round(s.px / fits[0]); s.sym = null; s.how = 'lab'; });
      return { V, sides, grid: null, ruler: false, unit, scale: fits[0], rect: n === 4 && sides.every(s => s.ax), geo: true };
    }
    return { V, sides, grid: null, ruler: false, unit, scale, rect: n === 4 && sides.every(s => s.ax) };
  }
  // fill in the sides that are not labeled: opposite sides of a rectangle, equal marks, all sides of a regular shape,
  // and the missing side of a rectilinear shape (the sides on one side add up to the sides on the other)
  function peFill(g, regular) {
    const S = g.sides, n = S.length;
    if (g.grid) return true;
    const lab = S.filter(s => s.v != null);
    if (regular && lab.length === 1 && !S.some(s => s.sym)) { S.forEach(s => { if (s.v == null) { s.v = lab[0].v; s.how = 'reg'; } }); return true; }
    if (regular && !lab.length && S.some(s => s.sym)) { const q = S.find(s => s.sym).sym; S.forEach(s => { s.sym = s.sym || q; }); return true; }
    // marks: every marked side with no label takes the label of a side with the same number of marks
    S.forEach(s => { if (s.v == null && !s.sym && s.marks) { const o = S.find(x => x.v != null && x.how === 'lab' && x.marks === s.marks); if (o) { s.v = o.v; s.how = 'mark'; s.from = o; } } });
    if (n === 4 && g.rect) { S.forEach((s, i) => { const o = S[(i + 2) % 4]; if (s.v == null && !s.sym && o.v != null) { s.v = o.v; s.how = 'opp'; s.from = o; } else if (s.v == null && !s.sym && o.sym) s.sym = o.sym; }); }
    const open = S.filter(s => s.v == null);
    if (!open.length) return true;
    if (!S.every(s => s.ax)) { return open.every(s => s.sym) ? 'asked' : false; }
    // rectilinear: across (h) the sides going right make the sides going left; up and down (v) the same
    const vv = x => x.v != null ? x.v : x.val;
    for (const s of open) {
      const same = S.filter(x => x.ax === s.ax), dir = x => x.ax === 'h' ? Math.sign(x.b[0] - x.a[0]) : Math.sign(x.b[1] - x.a[1]);
      const mine = same.filter(x => x !== s && dir(x) === dir(s)), other = same.filter(x => dir(x) !== dir(s));
      if (mine.concat(other).some(x => vv(x) == null)) { if (s.sym) continue; return false; }
      const val = other.reduce((a, x) => a + vv(x), 0) - mine.reduce((a, x) => a + vv(x), 0);
      if (!(val > 0)) return false;
      if (s.px && g.scale && Math.abs(s.px / g.scale - val) > .25 * Math.max(1, val)) return false;
      s.eq = { mine, other }; s.val = val; s.how = 'across';
    }
    return true;
  }
  /* ---- pictures */
  // the shape drawn big: o.show 'all' | 'given' (labels), o.done ticks the first k sides, o.start, o.moves (grid: number the first side's unit steps)
  function peShape(g, o) {
    o = o || {}; const V = g.V, S = g.sides, n = V.length, W = 600;
    const xs = V.map(p => p[0]), ys = V.map(p => p[1]), bx = Math.min(...xs), by = Math.min(...ys), bw = Math.max(...xs) - bx || 1, bh = Math.max(...ys) - by || 1;
    const H = o.h || (g.ruler ? 400 : (g.rect || g.V.length < 6) && bh < 1.3 * bw ? 340 : 440), M = g.ruler ? 150 : 84;
    const sc = Math.min((W - 2 * M) / bw, (H - 2 * M) / bh), ox = (W - bw * sc) / 2, oy = (H - bh * sc) / 2, P = V.map(p => [ox + (p[0] - bx) * sc, oy + (p[1] - by) * sc]);
    let s = '';
    const obst = [];
    if (g.ruler) S.forEach((sd, i) => { if (!sd.rul) return; const a = P[i], b = P[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, nx = uy, ny = -ux, u = g.grid * sc, k = Math.round(L / u);
      // the ruler lies along the side, outside the shape, 0 at the first corner
      const c = [a, b, [b[0] + nx * 34, b[1] + ny * 34], [a[0] + nx * 34, a[1] + ny * 34]].map(q => [q[0] + nx * 4, q[1] + ny * 4]);
      s += `<polygon points="${c.map(q => q.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="#fbe7a1" stroke="${INK}" stroke-width="1.5"/>`;
      for (let j = 0; j <= k; j++) { const x = a[0] + ux * u * j + nx * 4, y = a[1] + uy * u * j + ny * 4; s += `<line x1="${x}" y1="${y}" x2="${x + nx * 10}" y2="${y + ny * 10}" stroke="${INK}" stroke-width="1.5"/>` + txt(x + nx * 22 + ux * (j === 0 ? 8 : j === k ? -8 : 0), y + ny * 22 + uy * (j === 0 ? 8 : j === k ? -8 : 0) + 1, (Math.abs(ux) > .5 ? ux < 0 : uy > 0) ? k - j : j, { size: 15, fill: INK }); }
      obst.push([(c[0][0] + c[2][0]) / 2, (c[0][1] + c[2][1]) / 2, Math.abs(c[2][0] - c[0][0]) / 2, Math.abs(c[2][1] - c[0][1]) / 2]); });
    const pts = P.map(q => q.map(v => v.toFixed(1)).join(',')).join(' ');
    if (g.grid && !g.ruler) { const u = g.grid * sc, x0 = P.reduce((a, p) => Math.min(a, p[0]), 1e9), y0 = P.reduce((a, p) => Math.min(a, p[1]), 1e9);
      // the fill first, then the grid over it (every square side shows inside the shape too), then the outline
      s += `<polygon points="${pts}" fill="rgba(191,224,245,.75)" stroke="none"/>`;
      for (let x = x0 - u * Math.floor((x0 - 10) / u); x <= W - 10; x += u) s += `<line x1="${x}" y1="10" x2="${x}" y2="${H - 10}" stroke="#AEBBC9" stroke-width="1.4"/>`;
      for (let y = y0 - u * Math.floor((y0 - 10) / u); y <= H - 10; y += u) s += `<line x1="10" y1="${y}" x2="${W - 10}" y2="${y}" stroke="#AEBBC9" stroke-width="1.4"/>`;
      s += `<polygon points="${pts}" fill="none" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"/>`; }
    else s += `<polygon points="${pts}" fill="#E8F0FB" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"/>`;
    const done = o.done || 0;
    // label places: try the middle of the side first, then slide along it and move out, so no two labels meet and none sits on a side
    const segD = (x, y, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], l2 = dx * dx + dy * dy || 1, t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / l2)); return Math.hypot(x - a[0] - t * dx, y - a[1] - t * dy); };
    const place = [], dims = [], cost = [];
    const inPoly = (x, y) => { let c = false; for (let j = 0, k = n - 1; j < n; k = j++) { const [xi, yi] = P[j], [xk, yk] = P[k]; if ((yi > y) !== (yk > y) && x < (xk - xi) * (y - yi) / (yk - yi) + xi) c = !c; } return c; };
    // the box round a label clear of a side (sampled along the side), with a gap; equal marks on the side need more room
    const clear = (cx, cy, hw, hh, a, b, pad) => { for (let k = 0; k <= 24; k++) { const x = a[0] + (b[0] - a[0]) * k / 24, y = a[1] + (b[1] - a[1]) * k / 24; if (Math.abs(x - cx) < hw + pad && Math.abs(y - cy) < hh + pad) return false; } return true; };
    if (o.start) obst.push([P[0][0] - 33, P[0][1] - 33, 30, 14], [P[0][0], P[0][1], 13, 13]);
    // the tick drawn inside each side when it is added: keep labels off it (in every picture, so labels stay put)
    P.forEach((a, i) => { const b = P[(i + 1) % n], L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = (b[1] - a[1]) / L, ny = -(b[0] - a[0]) / L; obst.push([(a[0] + b[0]) / 2 - nx * 18, (a[1] + b[1]) / 2 - ny * 18, 13, 11]); });
    // how far the open side of a side goes before it meets another side (a narrow gap: the inner sides of a U)
    const gapOut = (i, nx, ny) => { const a = P[i], b = P[(i + 1) % n], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2; let best = 1e9;
      P.forEach((p0, j) => { if (j === i) return; const q = P[(j + 1) % n], ex = q[0] - p0[0], ey = q[1] - p0[1], den = nx * ey - ny * ex; if (Math.abs(den) < 1e-9) return;
        const tt = ((p0[0] - mx) * ny - (p0[1] - my) * nx) / den, d = ((p0[0] - mx) * ey - (p0[1] - my) * ex) / den; if (d > 1 && tt >= 0 && tt <= 1) best = Math.min(best, d); }); return best; };
    const putLab = (i, others) => { const a = P[i], b = P[(i + 1) % n], sd = S[i], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = dy / L, ny = -dx / L;
      const lt = o.labs ? o.labs[i] : `${peF(sd.v)}${g.ulab ? ' ' + g.ulab : ''}`;
      const boxL = sd.sym || sd.how === 'across' || (o.box && o.box.includes(i)), hw = boxL ? 28 : 7.8 * String(lt).length + 4, hh = boxL ? 22 : 15;
      const ext = Math.abs(nx) * hw + Math.abs(ny) * hh, narrow = gapOut(i, nx, ny) < 4 * ext + 64 && gapOut(i, -nx, -ny) >= 2 * ext + 40;
      const base = (Math.abs(nx) * hw + Math.abs(ny) * hh) + 12; let best = null, bs = 1e9;
      const sides = narrow ? [-1, 1] : [1]; // a narrow gap (the inner sides of a U): the label goes inside the arm first
      sides.forEach((sg, si) => [0, 8, 18, 32, 50].forEach((gp, gi) => [.5, .35, .65, .25, .75, .15, .85].forEach((tt, ti) => {
        const cx = a[0] + dx * tt + sg * nx * (base + gp + (sd.marks ? 8 : 0)), cy = a[1] + dy * tt + sg * ny * (base + gp + (sd.marks ? 8 : 0));
        if (cx < 4 + hw || cx > W - 4 - hw || cy < 4 + hh || cy > H - 4 - hh || inPoly(cx, cy) !== (sg < 0)) return;
        const hitL = others.filter(j => place[j] && Math.abs(place[j][0] - cx) < dims[j][0] + hw + 14 && Math.abs(place[j][1] - cy) < dims[j][1] + hh + 8).length + obst.filter(q => Math.abs(q[0] - cx) < q[2] + hw + 4 && Math.abs(q[1] - cy) < q[3] + hh + 4).length;
        const hitS = P.filter((p0, j) => !clear(cx, cy, hw, hh, p0, P[(j + 1) % n], j === i ? (sd.marks ? 14 : 6) : 6)).length;
        const own = segD(cx, cy, a, b), near = P.some((p0, j) => j !== i && segD(cx, cy, p0, P[(j + 1) % n]) < own + 6);
        const sc = hitL * 100 + hitS * 30 + (near ? 12 : 0) + gi * 1.5 + ti * .5 + si * 6; if (sc < bs) { bs = sc; best = [cx, cy]; } })));
      place[i] = best || [a[0] + dx / 2 + nx * base, a[1] + dy / 2 + ny * base]; dims[i] = [hw, hh]; cost[i] = bs; };
    S.forEach((_, i) => putLab(i, S.map((_, j) => j).filter(j => j < i)));
    for (let r = 0; r < 3; r++) S.forEach((_, i) => { if (cost[i] >= 100) putLab(i, S.map((_, j) => j).filter(j => j !== i)); });
    for (let r = 0; r < 2; r++) S.forEach((_, i) => putLab(i, S.map((_, j) => j).filter(j => j !== i)));
    P.forEach((a, i) => { const b = P[(i + 1) % n], sd = S[i], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = dy / L, ny = -dx / L, mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      if (i < done) s += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${GOLD}" stroke-width="8" stroke-linecap="round"/>` + `<path d="M${mx - 9} ${my - 2}l6 7l12 -13" transform="translate(${-nx * 18} ${-ny * 18})" fill="none" stroke="${GOLD}" stroke-width="4" stroke-linecap="round"/>`;
      for (let k = 0; k < sd.marks; k++) { const ux = dx / L, uy = dy / L, q = (k - (sd.marks - 1) / 2) * 9; s += `<line x1="${mx + ux * q - nx * 12}" y1="${my + uy * q - ny * 12}" x2="${mx + ux * q + nx * 4}" y2="${my + uy * q + ny * 4}" stroke="${SEE}" stroke-width="3.5"/>`; } // the mark sits mostly inside the outline, clear of the label
      if (o.moves && i === 0) { const k = sd.v; for (let j = 1; j <= k; j++) { const px = a[0] + dx * j / k, py = a[1] + dy * j / k, qx = a[0] + dx * (j - .5) / k, qy = a[1] + dy * (j - .5) / k;
        s += `<circle cx="${px}" cy="${py}" r="5" fill="${GOLD}"/>` + txt(qx + nx * 22, qy + ny * 22, j, { size: 20, fill: '#6E4300' }); } return; }
      const show = o.show === 'all' || (o.show === 'given' && (sd.how === 'lab' || sd.sym)) || (o.show === 'grid' && sd.how === 'grid' && i < (o.upto || 0));
      const [lx, ly] = place[i];
      if (g.plain && g.plain.includes(i) && !(o.box && o.box.includes(i))) return;
      if (sd.sym || sd.how === 'across' || (o.box && o.box.includes(i))) { const lab = sd.sym || sd.nm || '?'; s += `<rect x="${lx - 26}" y="${ly - 20}" width="52" height="40" rx="7" fill="#FFF8E1" stroke="${GOLD}" stroke-width="3"/>` + txt(lx, ly + 1, lab, { size: 26, fill: GOLD, w: 800 }); return; }
      if (!show || sd.v == null) return;
      const col = sd.how === 'lab' || sd.how === 'grid' || sd.how === 'ruler' ? INK : BLUE;
      s += txt(lx, ly, o.labs ? o.labs[i] : `${peF(sd.v)}${g.ulab ? ' ' + g.ulab : ''}`, { size: 26, fill: col }); });
    if (o.start) s += `<circle cx="${P[0][0]}" cy="${P[0][1]}" r="11" fill="${RED}" stroke="#fff" stroke-width="2"/>` + txt(P[0][0] - 8, P[0][1] - 26, 'start', { size: 20, fill: RED, anchor: 'end' });
    if (o.counter) s += `<circle cx="${P[0][0]}" cy="${P[0][1]}" r="13" fill="${RED}" stroke="${INK}" stroke-width="2"/>`;
    return svg(W, H, s);
  }
  // paper strips laid end to end: parts [{v, lab, ask}], o.total: the line's length box ('?' or a number), o.under: a strip under them
  function peStrips(parts, o) {
    o = o || {}; const W = 600, x0 = 24, tot = parts.reduce((a, p) => a + p.v, 0), U = o.under ? Math.max(tot, o.under.v) : tot, w = (W - 2 * x0) / U; let s = '', x = x0;
    const many = parts.length >= 6;
    parts.forEach((p, i) => { const pw = p.v * w, col = p.ask ? GOLD : STICK[i % STICK.length]; if (many) p = Object.assign({}, p, { lab: String(p.lab).replace(/\s+(?:cm|mm|m|km|in|ft|yd)$/, '') });
      s += `<rect x="${x}" y="40" width="${pw}" height="44" rx="4" fill="${p.ask ? '#FFF8E1' : col}" stroke="${p.ask ? GOLD : INK}" stroke-width="2" ${p.ask ? 'stroke-dasharray="7 5"' : ''}/>`;
      if (pw > 30) s += txt(x + pw / 2, 63, p.lab, { size: pw > 70 ? 22 : 17, fill: p.ask ? GOLD : '#fff' }); x += pw; });
    if (o.under) { const pw = o.under.v * w; s += `<rect x="${x0}" y="100" width="${pw}" height="44" rx="4" fill="${STICK[6]}" stroke="${INK}" stroke-width="2"/>` + txt(x0 + pw / 2, 123, o.under.lab, { size: 22, fill: '#fff' }); return svg(W, 160, s); }
    s += `<path d="M${x0} 100v14H${x0 + tot * w}v-14" fill="none" stroke="${SEE}" stroke-width="3"/>`;
    if (o.total) s += `<rect x="${x0 + tot * w / 2 - 44}" y="124" width="88" height="40" rx="7" fill="#FFF8E1" stroke="${GOLD}" stroke-width="3"/>` + txt(x0 + tot * w / 2, 145, o.total, { size: 24, fill: GOLD, w: 800 });
    return svg(W, 178, s);
  }
  // a bar for the perimeter, split into the sides: parts [{v, lab, ask}]
  function peBar(P, plab, parts) {
    const W = 600, x0 = 24, w = (W - 2 * x0) / P; let s = `<rect x="${x0}" y="20" width="${W - 2 * x0}" height="46" rx="4" fill="#FDECEC" stroke="${RED}" stroke-width="2.5"/>` + txt(W / 2, 44, plab, { size: 24, fill: RED });
    let x = x0; parts.forEach(p => { const pw = p.v * w; s += `<rect x="${x}" y="82" width="${pw}" height="46" rx="4" fill="${p.ask ? '#FFF8E1' : '#E8F0FB'}" stroke="${p.ask ? GOLD : INK}" stroke-width="2.4"/>` + txt(x + pw / 2, 106, p.lab, { size: pw > 60 ? 22 : 17, fill: p.ask ? GOLD : BLUE }); x += pw; });
    return svg(W, 146, s);
  }
  // a shape from its kind when the card has no picture of it
  function peMake(kind, a, b, n) {
    if (kind === 'rect') { const r = Math.max(.42, Math.min(1, b / a)); return [[0, 0], [300, 0], [300, 300 * r], [0, 300 * r]]; }
    if (n === 4) return [[0, 0], [200, 0], [200, 200], [0, 200]];
    return Array.from({ length: n }, (_, i) => { const t = -Math.PI / 2 - Math.PI / n + i * 2 * Math.PI / n; return [200 + 150 * Math.cos(t), 200 + 150 * Math.sin(t)]; });
  }
  T.push({ id: 'perimeter', match(t, ctx) {
    ctx = ctx || {}; const card = ctx.card || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, ''); if (!/^[2-5]$/.test(G)) return null;
    const gn = +G, quick = ctx.mode === 'quick', el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const tagEl = el ? el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/[“”]/g, '"').replace(/’/g, "'").replace(/\s+/g, ' ').trim();
    const perL = /perimeter/.test(lid), perTag = /perimeter/i.test(tag);
    if (!/perimeter/i.test(t) && !perL && !perTag && !/walks? all the way around/i.test(t)) return null;
    // left out: area (a later type), reasoning, drawing, measuring real objects, choosing shapes, letters for numbers, fractions
    if (/\barea\b|square (?:cm|m|units|feet|inches)|[²]|squares inside/i.test(t)) return null;
    if (/\b(?:says?|said|true|false|explain|why|draw|tiny|who is right|right\?|wrong|mistake|estimate|measure|use your ruler|polygons?\b|irregular|closed|open|odd one|which sum|calculation|expression|formula|scale|similar|enlarg|vertex|vertices|joined|make (?:this|a) (?:shape|rectangle)|whole meters|ways|greatest area)\b/i.test(t)) return null;
    if (/\d\s*\/\s*\d|\b[xyn]\b\s*[=+]|\bP\s*=/.test(t)) return null;
    if (/rectilinear/i.test(t) && /circle all/i.test(t)) return null;
    const R = peRead(el); if (R === null) return null;
    const hasPic = R && !R.none;
    const num = s => +String(s).replace(/,/g, '');
    let noU = false, m, g = null, kind = 'sum', P = null, rectAB = null, regN = null, regS = null, list = null, U = '', method = 'add', items = null, conv = null, left = null;
    const uOf = s => { const q = new RegExp(`\\b${PE_UNIT}\\b`).exec(s); return q ? q[1] : ''; };
    // ---- the words
    const RNUM = `${PE_NUM}\\s*${PE_UNIT}`;
    const shapeWord = (/\b(triangle|square|rectangle|pentagon|hexagon|heptagon|octagon|nonagon|decagon)\b/i.exec(t) || [])[1];
    let pEnd = 0;
    if ((m = new RegExp(`perimeter (?:is|of) ${RNUM}`, 'i').exec(t)) || (m = new RegExp(`perimeter of (?:a|the|this) \\w+ is ${RNUM}`, 'i').exec(t))) { P = +m[1]; U = m[2]; pEnd = m.index + m[0].length; }
    if ((m = new RegExp(`${RNUM} (?:long )?by ${RNUM}`, 'i').exec(t)) || (m = new RegExp(`${RNUM} long and ${RNUM} wide`, 'i').exec(t)) || (m = new RegExp(`It is ${RNUM} long\\. It is ${RNUM} wide`, 'i').exec(t))) {
      if (m[2] !== m[4]) { if (/in cm/i.test(t) && m[2] === 'cm' && m[4] === 'mm') conv = { v: +m[3], from: 'mm', to: 'cm', f: 10, cmv: +m[3] / 10 }; else return null; }
      rectAB = [+m[1], conv ? +m[3] / 10 : +m[3]]; U = U || m[2]; }
    if (!rectAB && (m = new RegExp(`(?:square|rectangle)(?: has| with)? sides of ${RNUM}|square with ${RNUM} sides|${RNUM} square\\b|square has (?:4 equal )?sides of ${RNUM}`, 'i').exec(t))) { const v = m[1] || m[3] || m[5] || m[7], u = m[2] || m[4] || m[6] || m[8]; regN = 4; regS = +v; U = U || u; }
    if ((m = new RegExp(`(\\d+|three|four|five|six|seven|eight) equal sides\\. Each side is ${RNUM}`, 'i').exec(t))) { regN = PE_WN[m[1].toLowerCase()] || +m[1]; regS = +m[2]; U = U || m[3]; }
    else if ((m = new RegExp(`regular (triangle|pentagon|hexagon|heptagon|octagon) (?:has|with) sides of ${RNUM}`, 'i').exec(t))) { regN = PE_SN[m[1].toLowerCase()]; regS = +m[2]; U = U || m[3]; }
    else if (!regS && ((m = new RegExp(`Each side is ${RNUM}`, 'i').exec(t)) || (m = new RegExp(`All (?:the )?sides(?: of the square)? are(?: equal\\.)?(?: [^.]*?)? ${RNUM}`, 'i').exec(t)))) { regS = +m[1]; U = U || m[2]; regN = shapeWord ? PE_SN[shapeWord.toLowerCase()] : null; if (shapeWord === 'rectangle') return null; }
    if (regS && U === 'mm' && /in cm\b/i.test(t)) { conv = { v: regS, from: 'mm', to: 'cm', all: true }; regS = regS / 10; U = 'cm'; }
    if ((m = new RegExp(`(?:sides are|has sides of) ((?:${PE_NUM}\\s*${PE_UNIT}?,? )+and ${RNUM})`, 'i').exec(t)) && !regS) { list = [...m[1].matchAll(new RegExp(PE_NUM, 'g'))].map(x => +x[1]); U = U || uOf(m[1]); if (list.length < 3) return null; }
    // a regular shape's perimeter given: find 1 side
    const ask1 = /how long is (?:1|one) side|length of (?:1|one) side|find 1 side|one side is/i.test(t);
    const askW = /how wide|find the width|find the length|how long is it\b|find side [a-z]\b/i.test(t);
    if (/how much .*\bleft|is left\?/i.test(t) && (m = new RegExp(`has ${RNUM} of (fence|rope|string|ribbon|wire|tape)`, 'i').exec(t))) left = { v: +m[1], u: m[2], noun: m[3] };
    if (/\bfind 1 side of each\b|\beach\b.*\bperimeter of\b.*\band\b/i.test(t)) return null;
    // two or more rectangles to check or compare
    const rx = [...t.matchAll(new RegExp(`(?:(?:^|[^a-z])[a-d]\\)\\s*|(?<=[a-z])[b-d]\\)\\s*|Rectangle [AB] is |\\b[AB] is )(?:rectangle )?${RNUM} by ${RNUM}|(?:(?:^|[^a-z])[a-d]\\)\\s*|(?<=[a-z])[b-d]\\)\\s*)square with ${RNUM} sides`, 'gi'))];
    if (rx.length >= 2) { if (!/which|circle all/i.test(t) || /area/i.test(t)) return null;
      items = rx.map(x => x[1] ? { a: +x[1], b: +x[3], u: x[2], k: ((/[a-d]\)/.exec(x[0]) || /([AB]) is/.exec(x[0]) || [''])[0]).replace(/ is$/, '').replace(/^Rectangle /, '').trim() } : { a: +x[5], b: +x[5], u: x[6], sq: true, k: ((/[a-d]\)/.exec(x[0]) || [''])[0]).trim() });
      if (items.some(x => x.u !== items[0].u)) return null; U = items[0].u; kind = 'list'; rectAB = null; regN = null; }
    // the card's equations
    const E = t.replace(/×/g, '×');
    if (/2 × \(\s*\d|\d+ \+ \d+ = (?:\w+ )?× 2|then double|double it|add the length and the width/i.test(E)) method = 'addDouble';
    else if (/2 × \d+(?:\.\d+)? \+ 2 × \d|double each side/i.test(E)) method = 'doubleAdd';
    // bare sums in a perimeter lesson or a Perimeter warm-up: a + b + a + b, a × side, 2 × (a + b)
    if (!rectAB && !regS && !list && !items && !P && (!tag || perTag)) {
      if ((m = /^(Add the sides\. |Count every side: )?(\d+) \+ (\d+) \+ \2 \+ \3(?: =)?$/.exec(t)) && (perL || perTag)) {
        // a bare sum with no shape in a perimeter lesson: the card adds 4 numbers in pairs (no shape, no unit): left out
        if (!m[1] && !perTag && !hasPic) return null;
        rectAB = [+m[2], +m[3]]; if (!hasPic) { if (m[1]) noU = true; else U = U || 'cm'; } }
      else if ((m = /^(\d+) \+ (\d+) \+ \1 \+ \2 = (cm|m)$/.exec(t))) rectAB = [+m[1], +m[2]], U = m[3];
      else if ((m = /^2 × \((\d+) \+ (\d+)\)(?: =)?$/.exec(t)) && (perL || perTag)) { rectAB = [+m[1], +m[2]]; method = 'addDouble'; U = 'cm'; }
      else if ((m = new RegExp(`^(\\d) × ${RNUM} =$`).exec(t)) && perTag) { regN = +m[1]; regS = +m[2]; U = m[3]; method = 'times'; }
    }
    // ---- the picture
    const textOK = !!(rectAB || (regS && regN) || list || items || (P && ask1 && (regN || shapeWord)) || (P && askW && /rectangle/i.test(t)));
    if (hasPic) g = peGeom(R);
    { const n1 = regN || (shapeWord ? PE_SN[shapeWord.toLowerCase()] : 0); if (g && P && ask1 && n1 && (g.sides.length !== n1 || !g.sides.some(s => s.sym))) g = null; }
    if (hasPic && !g && !textOK) return null;
    if (g) {
      if (conv) { g.sides.forEach(s => { if (s.v != null) s.v = s.v / 10; }); g.unit = 'cm'; conv.all = true; }
      if (regS && !regN) regN = g.sides.length;
      const regular = /\bregular\b|equal sides|all (?:the )?sides (?:of the square )?are|all sides are|each side is/i.test(t) || (!g.grid && /\b(?:a|the|this) square\b/i.test(t)) || (g.sides.length > 2 && g.sides.every(s => s.marks === 1));
      if (!g.grid && /\b(?:a|the|this) square\b/i.test(t) && !/rectangle|triangle|pentagon|hexagon|octagon/i.test(t) && !(g.rect && Math.abs(g.sides[0].px - g.sides[1].px) < 2)) return null;
      const f = peFill(g, regular || (regN && regN === g.sides.length));
      if (!f) return null;
      g.sides.forEach(s => { if (s.v == null && s.val != null) s.v = s.val; });
      if (g.sides.some(s => s.v == null && !s.sym)) return null;
      U = U || g.unit;
      if (!U && (g.grid || g.ruler)) { const q = /(?:1 square|each square) (?:=|is) 1 (cm|m|unit)/i.exec(t) || /= (cm|m|units?)\b/.exec(t) || /\bin (cm)\b/.exec(t) || (g.grid && !g.ruler && /^Count every side: /.test(t) && /\beach square side is 1 (cm|m)\b/i.exec(card.tp || '')); U = q ? q[1] : ''; if (!U) return null; }
      // the words and the picture must agree
      if (rectAB) { const vs = g.sides.map(s => s.v); if (g.sides.length !== 4 || !(vs.includes(rectAB[0]) && vs.includes(rectAB[1]))) { if (!conv) return null; } }
      if (regS && !g.sides.every(s => s.v === regS || s.sym)) return null;
      if (list) { const a1 = list.slice().sort((x, y) => x - y).join(), a2 = g.sides.map(s => s.v).sort((x, y) => x - y).join(); if (a1 !== a2) return null; list = null; }
    }
    if (regS && !regN && !g) return null;
    if (!U) U = uOf(t.replace(/\bm\b(?=\s*(?:long|wide))/, 'm'));
    if (!U && !noU) return null;
    const UW = peWord(U), ul = U === 'inches' || U === 'feet' ? ({ inches: 'in', feet: 'ft' })[U] : U, wu = v => !UW ? peF(v) : `${peF(v)} ${v === 1 && UW !== 'cm' && UW !== 'm' && UW !== 'mm' ? peOne(U) : UW}`;
    // a side's label (number and short unit), the answer box with its unit, the line's total box
    const lu = v => ul ? `${peF(v)} ${ul}` : peF(v), BX = UW ? `☐ ${UW}` : '☐', TQ = ul ? `? ${ul}` : '?';
    // ---- one model: the shape, its sides, what is asked
    let shape = null;
    if (!g) {
      if (items) { /* list */ }
      else if (rectAB) { const [a, b] = rectAB; shape = a === b ? 'square' : 'rect'; const V = peMake('rect', Math.max(a, b), Math.min(a, b));
        g = { V, sides: V.map((p, i) => ({ a: p, b: V[(i + 1) % 4], v: i % 2 ? Math.min(a, b) : Math.max(a, b), how: i < 2 ? 'lab' : 'opp', marks: 0, ax: i % 2 ? 'v' : 'h' })), rect: true, txt: true };
        if (a === b) g.sides.forEach((s, i) => { s.how = i ? 'reg' : 'lab'; }); }
      else if (regS && regN) { const V = peMake('reg', 0, 0, regN); g = { V, sides: V.map((p, i) => ({ a: p, b: V[(i + 1) % regN], v: regS, how: i ? 'reg' : 'lab', marks: 1, ax: '' })), rect: regN === 4 }; shape = regN === 4 ? 'square' : 'reg'; }
      else if (list) { if (list.length > 8) return null; const n = list.length; const V = peMake('reg', 0, 0, n); g = { V, sides: V.map((p, i) => ({ a: p, b: V[(i + 1) % n], v: list[i], how: 'lab', marks: 0, ax: '' })), irr: true }; shape = PE_N[n] || 'shape'; }
      else if (P && ask1 && (regN || shapeWord)) { const n = regN || PE_SN[shapeWord.toLowerCase()]; if (!n || (n !== 4 && !/regular|equal/i.test(t) && shapeWord !== 'square')) return null; regN = n;
        const V = peMake('reg', 0, 0, n); g = { V, sides: V.map((p, i) => ({ a: p, b: V[(i + 1) % n], v: null, sym: '?', how: null, marks: 1, ax: '' })), rect: n === 4 }; shape = n === 4 ? 'square' : 'reg'; }
      else if (P && askW && (m = new RegExp(`(?:It is|The length is) ${RNUM}(?: long)?`, 'i').exec(t.slice(pEnd))) && /rectangle/i.test(t)) {
        const L = +m[1]; const V = peMake('rect', L, Math.max(1, (P - 2 * L) / 2)); g = { V, sides: V.map((p, i) => ({ a: p, b: V[(i + 1) % 4], v: i % 2 ? null : L, sym: i % 2 ? '?' : null, how: i % 2 ? null : (i ? 'opp' : 'lab'), marks: 0, ax: i % 2 ? 'v' : 'h' })), rect: true }; shape = 'rect'; }
      else return null;
    }
    if (!items) {
      const S = g.sides, n = S.length;
      if (!shape && S.every(s => s.sym)) shape = g.rect ? 'square' : 'reg';
      if (!shape) shape = g.grid ? 'grid' : g.rect ? (S.every(s => s.v != null && s.v === S[0].v) ? 'square' : 'rect') : (S.every(s => s.v != null && s.v === S[0].v) && S.every(s => s.how !== 'across')) ? 'reg' : S.every(s => s.ax) ? 'rectil' : 'poly';
      g.ulab = ul;
      // what is asked
      const syms = S.filter(s => s.sym), across = S.filter(s => s.how === 'across');
      let nm = 0; const LET = 'abcdefgh'; across.forEach(s => { if (!s.sym) { s.nm = across.length + syms.length > 1 ? LET[nm++] : '?'; while (S.some(x => x.sym === s.nm && x !== s)) s.nm = LET[nm++]; } else s.nm = s.sym; });
      syms.forEach(s => { s.nm = s.sym; });
      if (P != null) {
        if (!syms.length && !across.length) return null;
        const nAsk = new Set(syms.concat(across)).size;
        if (nAsk !== 1 && !(shape === 'rect' && syms.length === 2) && !(shape === 'reg' || shape === 'square')) return null;
        kind = shape === 'rect' ? 'missRect' : (shape === 'reg' || shape === 'square' || S.every(s => s.sym)) ? 'missReg' : 'missPoly';
        if (kind === 'missReg' && !S.every(s => s.sym || s.v == null)) return null;
        if (kind === 'missRect') { const known = S.find(s => s.v != null); if (!known || S.filter(s => s.v != null).length !== 2) return null; }
      } else if (syms.length && across.length === 0 && S.some(s => s.sym && s.how !== 'across')) {
        // a ? that is not found from the other sides (no perimeter given): only in a rectilinear shape, found across
        return null;
      } else if (/^find [a-z](?: and [a-z])?\.?(?: [a-z] = \w+)*$/i.test(t.replace(/ (?:Write (?:it|them) on the shape\.|Then find the perimeter\.|Perimeter = \w+)/g, '').trim()) || /^Find the missing side\.?$/i.test(t)) {
        kind = /perimeter/i.test(t) ? 'sum' : 'findSide';
      }
      if (S.some(s => s.v == null && !s.sym && s.how !== 'across')) return null;
      if (kind === 'sum' && !/perimeter|add the sides|count every side|walks? all the way around|how far|double it/i.test(t) && !(perTag && rectAB)) { if (!((/^\d+ \+ \d+ \+ \d+ \+ \d+ =?$/.test(t) || /^2 × \(\d+ \+ \d+\) =?$/.test(t)) && perL)) return null; }
      if (kind === 'sum' && P != null) return null;
      if (S.some(s => s.v != null && (s.v <= 0 || (gn < 4 && s.v % 1)))) return null;
      if (S.some(s => s.v != null && s.v % 1 && Math.abs(s.v * 10 - Math.round(s.v * 10)) > 1e-6)) return null;
      // method from the words; regular shapes: n × side from G3 when the words do not add
      // quick facts follow the card's own way: a square whose card adds the 4 sides; a rectangle whose card adds the length and the width, then doubles
      const ctp = card.tp || '', cardAdd = quick && /(\d+)(?: \+ \1){3}/.test(ctp) && !/×/.test(ctp);
      if (quick && method === 'add' && shape === 'rect' && /\d+ \+ \d+ = \d+\.?\s*Double/i.test(ctp)) method = 'addDouble';
      if ((shape === 'reg' || shape === 'square') && !cardAdd) { if (/(\d+(?:\.\d+)?)(?: \+ \1){2,}/.test(t)) method = /\d × \d/.test(t) ? 'addTimes' : 'add'; else if (/\d × \d|× \d+ =|\btimes\b/.test(t) || (kind === 'sum' && method === 'add' && ((gn >= 3 && shape === 'reg') || (gn >= 4 && shape === 'square')))) method = 'times'; }
      if (shape !== 'rect' && shape !== 'square' && (method === 'addDouble' || method === 'doubleAdd')) method = 'add';
      g.shape = shape;
      if (conv) S.forEach(s => { if (conv.all || (s.v != null && Math.abs(s.v - conv.cmv) < 1e-9)) s.mm = true; });
    }
    /* ---- steps */
    const make = [], see = [];
    // "regular" where the card says it; where the problem itself says "N equal sides", only its own words count (the card's notes may say regular)
    const shapeName = s => s === 'rect' ? 'rectangle' : s === 'square' ? 'square' : s === 'reg' ? (g.sides.length === 4 ? 'square' : `${/regular/i.test(/\bequal sides\b/i.test(t) ? t : [t, card.tp || '', (card.see || []).join(' '), (card.make || []).join(' ')].join(' ')) ? 'regular ' : ''}${PE_N[g.sides.length] || 'shape'}`.trim()) : s === 'poly' && PE_N[g.sides.length] ? PE_N[g.sides.length] : 'shape';
    // strips as long as the side (cm, mm, inches); for m and feet 1 cm of strip stands for 1 unit
    const realLen = !UW || /^(cm|mm|inches)$/.test(UW), perCm = realLen ? '' : ` Each cm stands for 1 ${peOne(U)}.`, asLong = realLen ? ', as long as the side' : '';
    const cmOf = v => realLen ? wu(v) : `${peF(v)} cm`;
    const stripLen = v => realLen ? `Cut a paper strip ${wu(v)} long.` : `Cut a paper strip ${peF(v)} cm long.${perCm}`;
    if (kind === 'list') {
      const ex = items.map(x => x.sq ? `${x.a} + ${x.a} + ${x.a} + ${x.a}` : method === 'addDouble' ? `2 × (${x.a} + ${x.b})` : `${x.a} + ${x.b} + ${x.a} + ${x.b}`);
      const f = items[0], V = peMake('rect', Math.max(f.a, f.b), Math.min(f.a, f.b));
      const g1 = { V, sides: V.map((p, i) => ({ a: p, b: V[(i + 1) % 4], v: i % 2 ? Math.min(f.a, f.b) : Math.max(f.a, f.b), how: i < 2 ? 'lab' : 'opp', marks: 0, ax: i % 2 ? 'v' : 'h' })), rect: true, ulab: ul };
      const who = x => x.k ? `shape ${x.k}` : 'the first shape';
      make.push({ text: `Make ${who(f)} with paper strips: ${f.sq || f.a === f.b ? `4 strips of ${wu(f.a)}` : `2 strips of ${wu(Math.max(f.a, f.b))} and 2 strips of ${wu(Math.min(f.a, f.b))}`}. Lay them end to end in one line.`, pic: () => peStrips(g1.sides.map(s => ({ v: s.v, lab: `${lu(s.v)}` })), { total: '?' }) });
      make.push({ text: `Add the strips. Do the same for the other shape${items.length > 2 ? 's' : ''}.` });
      see.push({ text: `Draw ${who(f)}. Label all 4 sides.`, pic: () => peShape(g1, { show: 'all' }) });
      items.forEach((x, i) => see.push({ text: `${x.k ? (/\)$/.test(x.k) ? x.k + ' ' : `Shape ${x.k}, `) : ''}${x.sq ? `square with ${wu(x.a)} sides` : `${wu(x.a)} by ${wu(x.b)}`}: ${ex[i]} = ${BX}.`,
        pic: () => peStrips([x.a, x.b, x.a, x.b].map(v => ({ v, lab: lu(v) })), { total: TQ }) }));
      const tgt = (new RegExp(`perimeter of ${RNUM}`, 'i').exec(t) || [])[1];
      see.push({ text: tgt ? `Which ones are ${wu(+tgt)}? Circle them.` : /longer|greater|bigger/i.test(t) ? 'Compare the two perimeters. Circle the longer one.' : 'Compare the perimeters.' });
      if (quick) return null;
      return { type: 'perimeter', kind: 'list', make, see, full: true };
    }
    const S = g.sides, n = S.length, nmS = shapeName(g.shape), sv = s => s.how === 'across' || s.sym ? s.nm : peF(s.v);
    let sumTx = S.map(sv).join(' + ');
    { // the card's own sum, in the card's order, when it lists these very sides
      const cs = /((?:\d+(?:\.\d+)?\s*\+\s*)+\d+(?:\.\d+)?)\s*=/.exec(t);
      if (cs && S.every(s => !s.sym && s.how !== 'across')) { const cn = cs[1].split('+').map(x => +x.trim()); if (cn.slice().sort((x, y) => x - y).join() === S.map(s => s.v).sort((x, y) => x - y).join()) sumTx = cn.map(peF).join(' + '); }
    }
    const regV = (g.shape === 'reg' || g.shape === 'square') && S[0].v != null ? S[0].v : null;
    const cardTx = [t, card.tp || '', (card.see || []).join(' '), (card.make || []).join(' '), ctx.ans || ''].join(' ');
    // the missing sides found across or up and down (work shown, the side left as a box)
    const need = new Set();
    if (kind === 'findSide') { const add = s => { if (need.has(s)) return; need.add(s); if (s.uarm) return; s.eq.mine.concat(s.eq.other).forEach(x => { if (x.how === 'across') add(x); }); }; S.filter(s => s.sym && s.how === 'across').forEach(add); }
    // a missing inner side of a U: the other inner side of the U, when both arms end at the same line
    S.forEach((s, i) => { if (s.how !== 'across') return;
      for (const d of [-1, 1]) { const nb = S[(i + d + n) % n], o = S[(i + 2 * d + 2 * n) % n]; if (o === s || o.ax !== s.ax || nb.ax === s.ax || o.how === 'across' || o.v == null || o.sym) continue;
        const k = s.ax === 'v' ? 1 : 0, fs = d > 0 ? s.a : s.b, fo = d > 0 ? o.b : o.a, ss = d > 0 ? s.b : s.a;
        if (Math.abs(fs[k] - fo[k]) > 1 || Math.abs(o.v - s.val) > 1e-9) continue;
        const up = fs[k] < ss[k];
        s.uarm = { o, go: s.ax === 'v' ? (up ? 'down' : 'up') : (up ? 'right' : 'left'), back: s.ax === 'v' ? (up ? 'up' : 'down') : (up ? 'left' : 'right') }; break; } });
    const plain = kind === 'findSide' ? S.map((s, i) => s.how === 'across' && !s.sym && !need.has(s) ? i : -1).filter(i => i >= 0) : [];
    g.plain = plain;
    const acrossSteps = () => S.filter(s => s.how === 'across' && (kind !== 'findSide' || need.has(s))).sort((x, y) => (x.uarm || !x.eq.mine.concat(x.eq.other).includes(y) ? 0 : 1) - (y.uarm || !y.eq.mine.concat(y.eq.other).includes(x) ? 0 : 1)).map(s => {
      if (s.uarm) { const u = s.uarm; return { text: `Find ${s.nm}. The U goes ${u.go}${kind === 'findSide' ? '' : ' ' + wu(u.o.v)} and comes back ${u.back}. The 2 sides of the U are equal. ${s.nm} = ${BX}.`, s }; }
      const a = s.eq.other.map(sv), b = s.eq.mine.map(sv), hz = s.ax === 'h', dirTop = hz ? Math.sign(s.b[0] - s.a[0]) > 0 : Math.sign(s.b[1] - s.a[1]) > 0;
      const mineW = hz ? (dirTop ? 'top' : 'bottom') : (dirTop ? 'right' : 'left'), otherW = hz ? (dirTop ? 'bottom' : 'top') : (dirTop ? 'left' : 'right');
      const one = (k, w) => k === 1 ? `the ${w} side` : `the ${w} sides`;
      const lhs = b.concat(s.nm).join(' + ');
      return { text: `Find ${s.nm}. ${one(b.length + 1, mineW).replace(/^t/, 'T')} ${b.length ? 'make' : 'is as long as'} ${one(a.length, otherW)}: ${lhs} = ${a.join(' + ')}. ${s.nm} = ${a.join(' + ')}${b.length ? ' − ' + b.join(' − ') : ''} = ${BX}.`, s };
    });
    // labels in mm before the change to cm (mm to cm problems)
    const mmLab = s => s.mm ? `${peF(s.v * 10)} mm` : lu(s.v);
    const mmLabs = conv ? S.map(mmLab) : null;
    const labelStep = () => {
      const opp = S.filter(s => s.how === 'opp'), mk = S.filter(s => s.how === 'mark'), rg = S.filter(s => s.how === 'reg');
      const teachOpp = /opposite/i.test([t, card.tp || '', (card.see || []).join(' '), (card.make || []).join(' ')].join(' '));
      let tx = `Draw the ${nmS} big.`;
      if (g.grid) return null;
      if (rg.length) tx += ` All ${n} sides are equal. Write ${wu(regV)} on every side.`;
      else if (opp.length && g.txt) { const L = Math.max(S[0].v, S[1].v), W = Math.min(S[0].v, S[1].v); tx += `${teachOpp ? ' Opposite sides of a rectangle are equal.' : ''} Write ${wu(L)} on both long sides and ${wu(W)} on both short sides.`; }
      else if (opp.length) tx += teachOpp ? ` Opposite sides of a rectangle are equal. Write ${peList(opp.map(s => wu(s.v)))} on the other ${opp.length === 1 ? 'side' : opp.length + ' sides'}.` : ` A rectangle has 2 long sides and 2 short sides. Write ${peList(opp.map(s => wu(s.v)))} on the other ${opp.length === 1 ? 'side' : opp.length + ' sides'}.`;
      else if (mk.length) tx += ` Sides with the same mark are equal. Write ${peList(mk.map(s => wu(s.v)))} on the other marked side${mk.length > 1 ? 's' : ''}.`;
      else tx += ` Label every side.`;
      return { text: tx, pic: () => peShape(g, { show: 'all' }) };
    };
    const addStep = (lead) => {
      const tickPic = () => peShape(g, { show: 'all', done: n, start: true });
      if (method === 'addDouble' && g.shape === 'rect') { const [a, b] = [S[0], S[1]].map(sv); return { text: `Add the length and the width: ${a} + ${b} = ☐. That is half the way around. Double it: 2 × ☐ = ${BX}.`, pic: () => peShape(g, { show: 'all', done: 2, start: true }) }; }
      if (method === 'doubleAdd' && g.shape === 'rect') { const [a, b] = [S[0], S[1]].map(sv); return { text: `Double each side: 2 × ${a} = ☐ and 2 × ${b} = ☐. Add the two answers.`, pic: tickPic }; }
      if (method === 'times' && regV != null) return { text: `${n} sides of ${wu(regV)}: ${n} × ${peF(regV)} = ${BX}.`, pic: () => peShape(g, { show: 'all' }) };
      if (method === 'addTimes' && regV != null) return { text: `${n} sides of ${wu(regV)}: ${sumTx} = ☐, or ${n} × ${peF(regV)} = ${BX}.`, pic: tickPic };
      return { text: `${lead || 'Start at the dot.'} Tick each side as you add it: ${sumTx} = ${BX}.`, pic: tickPic };
    };
    if (kind === 'sum' || kind === 'findSide') {
      const ac = acrossSteps(), asked = kind === 'findSide';
      if (g.grid && !g.ruler) {
        make.push({ text: `Put a counter on a corner of the shape. Move it along the edge, 1 square side at a time. Count each move.`, pic: () => peShape(g, { moves: true, counter: true }) });
        make.push({ text: `Keep going until the counter is back at the start. Do not count the squares inside.` });
        see.push({ text: `Count the square sides along each side of the shape. Write the number on the side.`, pic: () => peShape(g, { show: 'none', box: S.map((_, i) => i) }) });
        see.push({ text: `Tick each side as you add it: ${sumTx} = ${BX}.`, pic: () => peShape(g, { show: 'all', done: n, start: true }) });
      } else if (g.ruler) {
        const oneRuler = S.filter(s => s.rul).length === 1 && S.every(s => s.v === S[0].v);
        make.push({ text: `Lay a ruler along each side, with 0 at a corner. Read the number at the other corner.` });
        make.push({ text: `Cut a paper strip for each side, as long as the side. Lay the strips end to end in one line.`, pic: () => peStrips(S.map(s => ({ v: s.v, lab: '' })), { total: '?' }) });
        see.push({ text: oneRuler ? `Read the ruler. All the sides are equal. Write the length on every side.` : `Read each ruler. Write the length on its side and on the side across from it.`, pic: () => peShape(g, { show: 'none', box: S.map((_, i) => i) }) });
        see.push(addStep());
      } else {
        // Make it: a strip for each side, end to end; a missing side from the strips across from it
        if (ac.length) {
          ac.forEach(a => { const s = a.s, mine = s.eq.mine, other = s.eq.other;
            if (s.uarm) { const o = s.uarm.o; make.push({ text: `Cut a paper strip for the other side of the U: ${cmOf(o.v)}.${perCm} Lay it beside the gap. The 2 sides of the U are the same length.`, pic: () => peStrips([{ v: s.val, lab: s.nm, ask: true }], { under: { v: o.v, lab: lu(o.v) } }) }); return; }
            make.push({ text: `Cut paper strips for the sides you know${asLong}.${perCm} Lay ${peList(other.map(x => wu(x.v)))} in a line. Lay ${mine.length ? peList(mine.map(x => wu(x.v))) : 'nothing'} under ${other.length > 1 ? 'them' : 'it'}. The gap is ${s.nm}.`.replace(' Lay nothing under it. The gap is', ' The same length is'),
              pic: () => peStrips(mine.map(x => ({ v: x.v, lab: lu(x.v) })).concat([{ v: s.val, lab: s.nm, ask: true }]), { under: { v: other.reduce((q, x) => q + x.v, 0), lab: other.map(x => lu(x.v)).join(' + ') } }) }); });
        }
        if (!asked) {
          const cnt = new Map(); S.forEach(s => { const k = s.how === 'across' || s.sym ? s.nm : s.mm ? `${peF(s.v * 10)} mm` : cmOf(s.v); cnt.set(k, (cnt.get(k) || 0) + 1); });
          const ks = [...cnt.keys()], letters = ks.some(k => /^[a-z?]$/.test(k));
          let tx;
          if (regV != null && !conv) tx = `Cut a paper strip for each side${asLong}: ${n} strips of ${cmOf(regV)}.${perCm}`;
          else if (ks.length <= 2 && !letters) tx = `Cut a paper strip for each side${asLong}: ${peList(ks.map(k => `${cnt.get(k)} strip${cnt.get(k) > 1 ? 's' : ''} of ${k}`))}.${perCm}`;
          else tx = realLen ? `Cut a paper strip for each side. Make each strip as long as its side.` : `Cut a paper strip for each side.${perCm}`;
          if (ac.length) tx = tx.replace(/^Cut/, 'Now cut');
          make.push({ text: tx, pic: () => peShape(g, { show: 'all', labs: mmLabs }) });
          if (conv) make.push({ text: `Lay one ${conv.v} mm strip on a ruler. How many cm long is it?` });
          make.push({ text: `Lay the strips end to end in one line, in order round the shape. The line is the perimeter. Add the lengths${conv ? ' in cm' : ''}.`, pic: () => peStrips(S.map(s => ({ v: s.v != null ? s.v : s.val, lab: s.v != null && s.how !== 'across' ? mmLab(s) : s.nm, ask: s.how === 'across' || !!s.sym })), { total: TQ }) });
        }
        const ls = labelStep(); if (ls && !(S.every(s => s.how === 'lab' || s.how === 'across'))) see.push(ls);
        else see.push({ text: `Draw the ${nmS} big. Label every side.`, pic: () => peShape(g, { show: 'all' }) });
        ac.forEach(a => see.push({ text: a.text, pic: () => peShape(g, { show: 'all' }) }));
        if (conv) see.unshift({ text: `Change ${conv.v} ${conv.from} to ${conv.to} first: 10 mm = 1 cm. ${conv.v} mm = ☐ cm.`, pic: () => peShape(g, { show: 'all', labs: mmLabs }) });
        if (!asked) see.push(addStep(/tick/i.test(t) ? 'Start at the dot.' : undefined));
        if (!asked && /how far|walks? all the way around/i.test(t)) see[see.length - 1] = Object.assign({}, see[see.length - 1], { text: `All the way around is the perimeter. ${see[see.length - 1].text}` });
      }
      if (left) see.push({ text: `Take the perimeter away from the ${wu(left.v)} of ${left.noun}: ${peF(left.v)} − ☐ = ${BX}.` });
      if (/circle/i.test(t) && (/[a-d]\)/.test(t) || /circle the perimeter/i.test(t))) see.push({ text: 'Find your answer in the list. Circle it.' });
      if (/the shape has sides/i.test(t)) see.splice(see.length - 1, 0, { text: `Count the sides as you go round: 1, 2, 3 ... Write how many sides.`, pic: () => peShape(g, { show: 'all', start: true }) });
    } else if (kind === 'missRect') {
      const L = S.find(s => s.v != null), Lv = L.v, side = S.find(s => s.sym), wq = /width|wide/i.test(t) ? 'width' : 'other side', nmq = side.sym === '?' ? '?' : side.sym;
      S.forEach(s => { if (s.v == null) { s.sym = nmq; s.nm = nmq; } });
      const Wv = (P - 2 * Lv) / 2; if (!(Wv > 0) || Wv % 1 && gn < 4) return null; S.forEach(s => { if (s.sym) s.val = Wv; });
      // the card's own way: add the 2 known sides (6 + 6) or 2 × 6; half of or ÷ 2 (Grade 2 adds and halves)
      const addL = gn === 2 || new RegExp(`\\b${peF(Lv)} \\+ ${peF(Lv)} =`).test(cardTx), halfW = gn === 2 || /\bhalf of\b/i.test(cardTx);
      const lw = Lv > Wv ? 'long' : Lv < Wv ? 'short' : 'top and bottom';
      const bar = () => peBar(P, lu(P), [{ v: Lv, lab: lu(Lv) }, { v: Lv, lab: lu(Lv) }, { v: Wv, lab: nmq, ask: true }, { v: Wv, lab: nmq, ask: true }]);
      make.push({ text: `${stripLen(P)} It goes all the way around the rectangle.`, pic: () => peBar(P, lu(P), [{ v: P, lab: 'all the way around' }]) });
      make.push({ text: `Mark 2 sides of ${wu(Lv)} on the strip. What is left is the 2 other sides. Fold it in half.`, pic: bar });
      see.push({ text: `Draw the rectangle. Write ${wu(Lv)} on both ${lw} sides and ${nmq} on the 2 other sides.`, pic: () => peShape(g, { show: 'all' }) });
      see.push({ text: addL ? `The 2 ${lw === 'top and bottom' ? `sides of ${wu(Lv)}` : lw + ' sides'}: ${peF(Lv)} + ${peF(Lv)} = ${BX}.` : `The 2 sides of ${wu(Lv)}: 2 × ${peF(Lv)} = ${BX}.`, pic: bar });
      see.push({ text: `Take them away from the perimeter: ${peF(P)} − ☐ = ${BX}. That is the 2 other sides.` });
      see.push({ text: halfW ? `Half of ☐ is ${BX}. That is the ${wq}.` : `Halve it to find the ${wq}: ☐ ÷ 2 = ${BX}.` });
    } else if (kind === 'missReg') {
      const nn = n; S.forEach(s => { s.sym = s.sym || '?'; s.nm = s.sym; s.val = P / nn; }); if ((P / nn) % 1 && gn < 4) return null;
      make.push({ text: `${stripLen(P)} It goes all the way around the ${nmS}.`, pic: () => peBar(P, lu(P), [{ v: P, lab: 'all the way around' }]) });
      make.push({ text: `The ${nmS} has ${nn} equal sides. Fold the strip into ${nn} equal parts. Measure one part.`, pic: () => peBar(P, lu(P), S.map(() => ({ v: P / nn, lab: '?', ask: true }))) });
      see.push({ text: `Draw the ${nmS}. All ${nn} sides are equal: write ? on each.`, pic: () => peShape(g, { show: 'all' }) });
      // Grade 2 adds equal sides: 4 equal sides make 16 cm: ☐ + ☐ + ☐ + ☐ = 16
      see.push({ text: gn === 2 && nn <= 6 ? `${nn} equal sides make ${wu(P)}: ${Array(nn).fill('☐').join(' + ')} = ${peF(P)}.` : `Share the perimeter into ${nn} equal parts: ${peF(P)} ÷ ${nn} = ${BX}.`, pic: () => peBar(P, lu(P), S.map(() => ({ v: P / nn, lab: '?', ask: true }))) });
    } else if (kind === 'missPoly') {
      const miss = S.find(s => s.sym || s.how === 'across'); if (S.filter(s => s.sym || s.how === 'across').length !== 1) return null;
      const ks = S.filter(s => s !== miss), kv = ks.reduce((a, s) => a + s.v, 0), mv = P - kv; if (!(mv > 0)) return null; miss.val = mv; miss.nm = miss.nm || miss.sym || '?';
      make.push({ text: `${stripLen(P)} It goes all the way around.`, pic: () => peBar(P, lu(P), [{ v: P, lab: 'all the way around' }]) });
      make.push({ text: `Lay strips for the sides you know along it, end to end. The part left over is the missing side.`, pic: () => peBar(P, lu(P), ks.map(s => ({ v: s.v, lab: peF(s.v) })).concat([{ v: mv, lab: miss.nm, ask: true }])) });
      see.push({ text: `Draw the ${nmS}. Label every side. Write ${miss.nm} on the missing side.`, pic: () => peShape(g, { show: 'all' }) });
      see.push({ text: `Add the sides you know: ${ks.map(sv).join(' + ')} = ${BX}.`, pic: () => peBar(P, lu(P), ks.map(s => ({ v: s.v, lab: peF(s.v) })).concat([{ v: mv, lab: miss.nm, ask: true }])) });
      see.push({ text: `Take that away from the perimeter: ${peF(P)} − ☐ = ${BX}.` });
    }
    if (!see.length) return null;
    // quick: one See it step
    if (quick) {
      const last = see[see.length - 1];
      let qk;
      if (kind === 'sum' && !g.grid) qk = method === 'addDouble' && g.shape === 'rect' ? { text: `Draw the ${nmS}. Add the length and the width: ${sv(S[0])} + ${sv(S[1])} = ☐. Double it: 2 × ☐ = ${BX}.`, pic: () => peShape(g, { show: 'all', done: 2, start: true }) }
        : (method === 'times' && regV != null) ? { text: `${n} sides of ${wu(regV)}: ${n} × ${peF(regV)} = ${BX}.`, pic: () => peShape(g, { show: 'all' }) }
        : { text: `Draw the ${nmS}. Label every side. Add all ${n} sides: ${sumTx} = ${BX}.`, pic: () => peShape(g, { show: 'all', done: n, start: true }) };
      else if (kind === 'sum' && g.grid && !g.ruler) qk = { text: `Count the square sides along each side. Tick each side as you add it: ${sumTx} = ${BX}.`, pic: () => peShape(g, { show: 'all', done: n, start: true }) };
      else if (kind === 'findSide') qk = see[see.length - 1];
      else qk = { text: see.slice(1).map(x => x.text).join(' '), pic: see[0].pic };
      return { type: 'perimeter', kind, make: [], see: [qk || last], full: true };
    }
    return { type: 'perimeter', kind, make, see, full: true };
  } });

  /* ---------------------------------------------------------------- area-rectangles: area by counting squares, of rectangles and
     rectilinear shapes (G3-G5). Count the squares of a shape on a grid (row by row; half squares paired), a rectangle as rows of
     squares (skip count in the row size, or the times fact the card writes, on a number line), a missing side from the area (the
     inverse: count up in the known side to the area and count the jumps), rectilinear shapes split into rectangles as the card
     splits them (its split line, its colors, or its own A and B sizes) or a whole rectangle take away the cut-out, area stories,
     comparing areas, and area with the perimeter of a rectangle. The shape is read from the card's picture (grid cells, half
     cells, an outline drawn to scale with its side labels, split lines) or built from the words. Make it (always): square tiles,
     rows of tiles, tiles pushed together or taken away. See it: the shape drawn big on a grid, rows counted. Quick: See it only.
     Left out: triangles, parallelograms, fractions of a unit, estimates, drawing, reasoning (says, true or false, explain),
     which calculation, factor pairs, square numbers, the area model for multiplying. Times facts the card writes as a bare fact
     stay with times-table-array (held). */
  const AR_LEN = '(cm|mm|km|m|feet|foot|ft|inches|inch|in|yards?|yd|units?)';
  const arWhite = f => /^(white|#fff|#ffffff|none|)$/i.test(f || '');
  const arDark = s => /^(#222|#222222|#000|#000000|black)$/i.test(s || '');
  const arRed = s => /^#c0392b$/i.test(s || '');
  function arRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest('svg')) && !x.closest('.answer'));
    if (!svgs.length) return { none: true };
    if (svgs.length > 1) return null;
    const S = svgs[0], A = (n, k) => parseFloat(n.getAttribute(k));
    let bad = false;
    const off = n => { let x = 0, y = 0; for (let p = n.parentElement; p && p !== S; p = p.parentElement) { const tf = (p.getAttribute('transform') || '').trim(); if (!tf) continue;
      const m = /^translate\(\s*([-\d.]+)[ ,]+([-\d.]+)\s*\)$/.exec(tf); if (!m) { bad = true; return [0, 0]; } x += +m[1]; y += +m[2]; } return [x, y]; };
    const sq = [], outl = [], halves = [], tris = [], glines = [], rlines = [], texts = [];
    S.querySelectorAll('rect').forEach(r => { const o = off(r), x = A(r, 'x') + o[0], y = A(r, 'y') + o[1], w = A(r, 'width'), h = A(r, 'height'), f = (r.getAttribute('fill') || '').toLowerCase(), st = (r.getAttribute('stroke') || '').toLowerCase(), sw = A(r, 'stroke-width') || 0;
      if (!(w > 0 && h > 0)) return;
      if (Math.abs(w - h) < .6 && w >= 12 && w <= 80 && !(arDark(st) && sw >= 2.5 && arWhite(f))) sq.push({ x, y, s: w, fill: arWhite(f) ? '' : f });
      else if (arDark(st) && sw >= 2.5) outl.push([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]);
      else bad = bad || !arWhite(f); });
    S.querySelectorAll('polygon').forEach(p => { const o = off(p), st = (p.getAttribute('stroke') || '').toLowerCase(), sw = A(p, 'stroke-width') || 0, f = (p.getAttribute('fill') || '').toLowerCase();
      const pts = (p.getAttribute('points') || '').trim().split(/\s+/).map(q => q.split(',').map(Number)).map(([x, y]) => [x + o[0], y + o[1]]);
      if (!(pts.length >= 3 && pts.every(q => q.length === 2 && q.every(isFinite)))) return;
      if (pts.length === 3 && arDark(st) && !arWhite(f)) tris.push({ pts, fill: f });
      else if (arDark(st) && sw >= 2.5) outl.push(pts);
      else if (!arDark(st) && !st && /^#222$/i.test(f)) {}   // arrow heads
      else bad = true; });
    S.querySelectorAll('path').forEach(p => { const st = (p.getAttribute('stroke') || '').toLowerCase(), sw = A(p, 'stroke-width') || 0, d = (p.getAttribute('d') || '').trim(), f = (p.getAttribute('fill') || '').toLowerCase();
      if (/^M[\d.,\s-]+(?:L[\d.,\s-]+)+Z$/i.test(d) && arDark(st) && sw >= 2.5) { const o = off(p); outl.push([...d.matchAll(/[ML]\s*([-\d.]+)[ ,]\s*([-\d.]+)/gi)].map(m => [+m[1] + o[0], +m[2] + o[1]])); return; }
      if (/^M[\d.,\s-]+(?:L[\d.,\s-]+){2}$/i.test(d) && arDark(st) && sw < 2.5 && arWhite(f)) return;   // right angle marks
      bad = true; });
    S.querySelectorAll('line').forEach(l => { const o = off(l), st = (l.getAttribute('stroke') || '').toLowerCase(), q = [A(l, 'x1') + o[0], A(l, 'y1') + o[1], A(l, 'x2') + o[0], A(l, 'y2') + o[1]];
      if (arRed(st)) rlines.push(q); else if (arDark(st)) { /* dimension lines */ } else glines.push(q); });
    if (S.querySelector('circle, ellipse, image')) return null;
    S.querySelectorAll('text').forEach(t => { const o = off(t), s = t.textContent.replace(/\s+/g, ' ').trim(); if (s) texts.push({ s, x: A(t, 'x') + o[0], y: A(t, 'y') + o[1], f: A(t, 'font-size') || 20, a: t.getAttribute('text-anchor') || 'start' }); });
    if (bad) return null;
    // dedupe outlines (a filled copy and an unfilled copy)
    const key = p => p.map(q => q.map(v => Math.round(v)).join(',')).join(' '), seen = new Set();
    const ol = outl.filter(p => { const k = key(p); if (seen.has(k)) return false; seen.add(k); return true; });
    return { sq, outl: ol, tris, glines, rlines, texts };
  }
  const arTxtC = t => { const w = .55 * t.f * t.s.length; return [t.x + (t.a === 'start' ? w / 2 : t.a === 'end' ? -w / 2 : 0), t.y - .33 * t.f]; };
  const arPip = (x, y, P) => { let c = false; for (let j = 0, k = P.length - 1; j < P.length; k = j++) { const [xi, yi] = P[j], [xk, yk] = P[k]; if ((yi > y) !== (yk > y) && x < (xk - xi) * (y - yi) / (yk - yi) + xi) c = !c; } return c; };
  // the picture as unit shapes: comps [{cells: Set 'i,j', halves: [{i, j, c}], fill: {'i,j': color}, px: {x0, y0, u}, name}], plus labels on the outline sides
  function arModel(R) {
    if (!R || R.none) return null;
    const out = { comps: [], grid: false, labels: [], names: [], keyUnit: '' };
    // texts: the key ("= 1 square unit"), side labels ("6 cm", "4", "?"), names (A, B, a ... d)
    const lab = [], names = [];
    for (const t of R.texts) { let m;
      if (/^=\s*1\s*(square units?|cm²|m²|square cm|square m)$/.test(t.s)) { out.keyUnit = t.s.replace(/^=\s*1\s*/, ''); out.key = t; continue; }
      if ((m = new RegExp(`^(\\d+(?:\\.\\d+)?)\\s*${AR_LEN}?$`).exec(t.s))) { lab.push({ v: +m[1], u: m[2] || '', t }); continue; }
      if (new RegExp(`^\\?\\s*${AR_LEN}?$`).test(t.s)) { lab.push({ sym: '?', t }); continue; }
      if (/^\d+\s*(?:square (?:units?|cm|m|mm|feet|ft|inches|in)|(?:cm|m|mm|ft|in)²)$/.test(t.s)) { out.areaText = +t.s.match(/^\d+/)[0]; continue; }   // the area written inside the shape
      if (/^[A-Da-d]$/.test(t.s)) { names.push(t); continue; }
      return null; }
    const filled = R.sq.filter(c => c.fill), white = R.sq.filter(c => !c.fill);
    // the key square: a filled square on the line of the key text
    let cells = filled;
    if (out.key) { const kc = out.key; cells = filled.filter(c => !(Math.abs(c.y + c.s / 2 - (kc.y - .33 * kc.f)) < c.s && kc.x - (c.x + c.s) < c.s * 1.5 && kc.x > c.x)); if (filled.length - cells.length !== 1) return null; }
    const sizes = cells.concat(white).map(c => c.s);
    let u = sizes.length ? sizes.sort((a, b) => a - b)[Math.floor(sizes.length / 2)] : 0;
    if (!u && R.glines.length >= 3) { const xs = [...new Set(R.glines.filter(l => Math.abs(l[0] - l[2]) < .5).map(l => Math.round(l[0] * 10) / 10))].sort((a, b) => a - b);
      const gs = xs.slice(1).map((x, i) => x - xs[i]).filter(g => g > 4); if (gs.length) { const g = Math.min(...gs); if (gs.every(x => Math.abs(x / g - Math.round(x / g)) < .05)) u = g; } }
    out.grid = !!(white.length || R.glines.length >= 3);
    const lat = (v, o) => { const k = (v - o) / u; return Math.abs(k - Math.round(k)) < .08 ? Math.round(k) : null; };
    if (cells.length) {
      if (cells.some(c => Math.abs(c.s - u) > 1.2)) return null;
      // shapes drawn side by side, each on its own lattice: move each group left or right onto the first one's lattice (a gap of at least 1 square kept)
      { const gx0 = Math.min(...cells.map(c => c.x));
        if (cells.some(c => lat(c.x, gx0) == null)) {
          if (lab.length || R.tris.length || white.length) return null;
          const grp = [], gi = new Map();
          cells.forEach(c => { if (gi.has(c)) return; const g = [c], st = [c]; gi.set(c, g);
            while (st.length) { const a = st.pop(); cells.forEach(b => { if (gi.has(b)) return; const dx = Math.abs(b.x - a.x), dy = Math.abs(b.y - a.y); if ((dx < u * 1.1 && dy < 1.2) || (dy < u * 1.1 && dx < 1.2)) { gi.set(b, g); g.push(b); st.push(b); } }); }
            grp.push(g); });
          grp.forEach(g => { g.x0 = Math.min(...g.map(c => c.x)); g.x1 = Math.max(...g.map(c => c.x + c.s)); });
          grp.sort((a, b) => a.x0 - b.x0); let edge = null;
          for (const g of grp) { if (g.some(c => lat(c.x, g.x0) == null)) return null;
            let k = Math.round((g.x0 - gx0) / u); if (edge != null && k < edge + 1) k = edge + 1; g.dx = gx0 + k * u - g.x0; edge = k + Math.round((g.x1 - g.x0) / u); }
          const sh = x => { let best = grp[0], bd = 1e9; grp.forEach(g => { const d = Math.max(g.x0 - x, 0, x - g.x1); if (d < bd) { bd = d; best = g; } }); return best.dx; };
          cells = grp.flatMap(g => g.map(c => Object.assign({}, c, { x: c.x + g.dx })));
          names.forEach((t, k) => { const [cx] = arTxtC(t); names[k] = Object.assign({}, t, { x: t.x + sh(cx) }); }); } }
      const x0 = Math.min(...cells.map(c => c.x)), y0 = Math.min(...cells.map(c => c.y)), at = new Map();
      for (const c of cells) { const i = lat(c.x, x0), j = lat(c.y, y0); if (i == null || j == null) return null; at.set(i + ',' + j, c.fill); }
      if (white.length) { const ij = white.map(c => [lat(c.x, x0), lat(c.y, y0)]).concat([...at.keys()].map(k => k.split(',').map(Number)));
        if (ij.every(q => q[0] != null && q[1] != null)) out.gridBox = { i0: Math.min(...ij.map(q => q[0])), j0: Math.min(...ij.map(q => q[1])), i1: Math.max(...ij.map(q => q[0])) + 1, j1: Math.max(...ij.map(q => q[1])) + 1 }; }
      // half cells: right triangles one cell big (c: the corner with the right angle)
      const hs = [];
      for (const tr of R.tris) { const xs = tr.pts.map(p => p[0]), ys = tr.pts.map(p => p[1]), bx = Math.min(...xs), by = Math.min(...ys);
        if (Math.abs(Math.max(...xs) - bx - u) > 1.2 || Math.abs(Math.max(...ys) - by - u) > 1.2) return null;
        const i = lat(bx, x0), j = lat(by, y0); if (i == null || j == null) return null;
        const rc = tr.pts.find(p => tr.pts.filter(q => q !== p).some(q => Math.abs(q[0] - p[0]) < .5) && tr.pts.filter(q => q !== p).some(q => Math.abs(q[1] - p[1]) < .5)); if (!rc) return null;
        hs.push({ i, j, c: (rc[1] - by < u / 2 ? 't' : 'b') + (rc[0] - bx < u / 2 ? 'l' : 'r') }); }
      // components: cells that share a side (a half cell joins the cell its legs touch)
      const keys = [...at.keys()], seenK = new Set();
      for (const k0 of keys) { if (seenK.has(k0)) continue; const comp = new Set([k0]), st = [k0]; seenK.add(k0);
        while (st.length) { const [i, j] = st.pop().split(',').map(Number); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([a, b]) => { const k = (i + a) + ',' + (j + b); if (at.has(k) && !seenK.has(k)) { seenK.add(k); comp.add(k); st.push(k); } }); }
        const fill = {}; comp.forEach(k => { fill[k] = at.get(k); });
        out.comps.push({ cells: comp, halves: [], fill }); }
      for (const h of hs) { const legs = [[h.c[1] === 'l' ? -1 : 1, 0], [0, h.c[0] === 't' ? -1 : 1]];
        const cs = out.comps.filter(c => legs.some(([a, b]) => c.cells.has((h.i + a) + ',' + (h.j + b)))); if (cs.length !== 1) return null; cs[0].halves.push(h); }
      out.comps.forEach(c => { c.px = { x0, y0, u }; });
      // a drawn outline with the cells (an L with colored parts): it must hold every cell
      if (R.outl.length > 1) return null;
      if (R.outl.length === 1) { const P = R.outl[0]; for (const c of cells) if (!arPip(c.x + c.s / 2, c.y + c.s / 2, P)) return null; out.outline = P; }
    } else {
      if (R.outl.length !== 1 || R.tris.length) return null;
      let P = peTidy(R.outl[0].slice()); if (P.length < 4 || P.length > 12) return null;
      const n = P.length, sides = P.map((a, i) => { const b = P[(i + 1) % n]; return { a, b, px: Math.hypot(b[0] - a[0], b[1] - a[1]), ax: Math.abs(a[1] - b[1]) < 1 ? 'h' : Math.abs(a[0] - b[0]) < 1 ? 'v' : '' }; });
      if (sides.some(s => !s.ax)) return null;   // rectilinear only (a parallelogram or a triangle is left out)
      if (!u) {
        // no grid: the scale from the side labels (the picture is drawn to scale): one scale makes every side a whole number and every label a side
        const nums = lab.filter(l => l.v != null); if (!nums.length) return null; const fits = [];
        for (const s of sides) for (const l of nums) { const k = s.px / l.v; if (!(k > 4)) continue; const vs = sides.map(q => q.px / k);
          if (vs.every(v => Math.abs(v - Math.round(v)) < .04 * Math.max(1, v) && Math.round(v) >= 1) && nums.every(x => vs.some(v => Math.round(v) === x.v)) && !fits.some(f => Math.abs(f / k - 1) < .03)) fits.push(k); }
        // more than one scale: keep the ones where each label sits nearest a side of its own length
        if (fits.length > 1) { const near = (l, k) => { const [cx, cy] = arTxtC(l.t); let best = null, bd = 1e9; sides.forEach(sd => { const dx = sd.b[0] - sd.a[0], dy = sd.b[1] - sd.a[1], l2 = dx * dx + dy * dy || 1, q = Math.max(0, Math.min(1, ((cx - sd.a[0]) * dx + (cy - sd.a[1]) * dy) / l2)), d = Math.hypot(cx - sd.a[0] - q * dx, cy - sd.a[1] - q * dy); if (d < bd) { bd = d; best = sd; } }); return Math.round(best.px / k) === l.v; };
          const f2 = fits.filter(k => nums.every(l => near(l, k))); fits.length = 0; fits.push(...f2); }
        if (fits.length !== 1) return null; u = fits[0];
      }
      const bx = Math.min(...P.map(p => p[0])), by = Math.min(...P.map(p => p[1]));
      const V = P.map(p => [(p[0] - bx) / u, (p[1] - by) / u]); if (V.some(p => p.some(v => Math.abs(v - Math.round(v)) > .08))) return null;
      const W = Math.round(Math.max(...V.map(p => p[0]))), H = Math.round(Math.max(...V.map(p => p[1]))); if (W > 14 || H > 14) return null;
      const cs = new Set(); for (let i = 0; i < W; i++) for (let j = 0; j < H; j++) if (arPip(bx + (i + .5) * u, by + (j + .5) * u, P)) cs.add(i + ',' + j);
      out.comps.push({ cells: cs, halves: [], fill: {}, px: { x0: bx, y0: by, u } }); out.outline = P;
    }
    if (!out.comps.length || !u) return null;
    out.u = u;
    // the outline sides in unit coordinates and the labels on them
    const comp0 = out.comps[0], X = x => (x - comp0.px.x0) / u, Y = y => (y - comp0.px.y0) / u;
    for (const l of lab) { const [cx, cy] = arTxtC(l.t); l.ux = X(cx); l.uy = Y(cy); l.f = l.t.f / u; }
    out.labels = lab;
    // names: each name to the nearest comp (shapes A and B) or to the region it sits in (parts A and B of one shape)
    out.names = names.map(t => { const [cx, cy] = arTxtC(t); return { s: t.s, x: (cx - comp0.px.x0) / u, y: (cy - comp0.px.y0) / u }; });
    out.rlines = R.rlines.map(q => [X(q[0]), Y(q[1]), X(q[2]), Y(q[3])]);
    return out;
  }
  // several shapes side by side, each in its own panel (its own grid, a nested picture or a group), each named by a letter under it:
  // [{cells, name}] for picking the shapes with an area. A shape is its shaded squares, or the outlined rectangle on its grid.
  function arMulti(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.parentElement && x.parentElement.closest('svg')) && !x.closest('.answer'));
    if (svgs.length !== 1) return null;
    const S = svgs[0], A = (n, k) => parseFloat(n.getAttribute(k)); let bad = false;
    const off = n => { let x = 0, y = 0; for (let p = n.parentElement; p && p !== S; p = p.parentElement) {
      if (p.tagName.toLowerCase() === 'svg') { const vb = (p.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number), w = A(p, 'width');
        if (vb.length === 4 && w && Math.abs(w / vb[2] - 1) > .01) { bad = true; return [0, 0]; } x += A(p, 'x') || 0; y += A(p, 'y') || 0; continue; }
      const tf = (p.getAttribute('transform') || '').trim(); if (!tf) continue;
      const m = /^translate\(\s*([-\d.]+)[ ,]+([-\d.]+)\s*\)$/.exec(tf); if (!m) { bad = true; return [0, 0]; } x += +m[1]; y += +m[2]; } return [x, y]; };
    const sq = [], outl = [], names = [];
    S.querySelectorAll('rect').forEach(r => { const o = off(r), x = A(r, 'x') + o[0], y = A(r, 'y') + o[1], w = A(r, 'width'), h = A(r, 'height'), f = (r.getAttribute('fill') || '').toLowerCase(), st = (r.getAttribute('stroke') || '').toLowerCase(), sw = A(r, 'stroke-width') || 0;
      if (!(w > 0 && h > 0)) return;
      if (r.hasAttribute('rx')) { if (!arWhite(f)) bad = true; return; }   // the box round a name
      if (arDark(st) && sw >= 2.5 && (arWhite(f) || f === 'none')) { outl.push({ x, y, w, h }); return; }
      if (Math.abs(w - h) < .6 && w >= 12 && w <= 80) { sq.push({ x, y, s: w, fill: arWhite(f) ? '' : f }); return; }
      if (!arWhite(f)) bad = true; });
    S.querySelectorAll('line').forEach(l => { if (arRed((l.getAttribute('stroke') || '').toLowerCase())) bad = true; });
    if (S.querySelector('polygon, path, circle, ellipse, image')) return null;
    S.querySelectorAll('text').forEach(t => { const o = off(t), s = t.textContent.trim(); if (!/^[A-Da-d]$/.test(s)) { bad = true; return; } names.push({ s, x: A(t, 'x') + o[0], y: A(t, 'y') - .33 * (A(t, 'font-size') || 20) + o[1] }); });
    if (bad || !sq.length || names.length < 2 || names.length > 4) return null;
    // panels: squares that touch
    const pan = [], pi = new Map();
    sq.forEach(c => { if (pi.has(c)) return; const g = [c], st = [c]; pi.set(c, g);
      while (st.length) { const a = st.pop(); sq.forEach(b => { if (pi.has(b) || Math.abs(b.s - a.s) > 1.2) return; const dx = Math.abs(b.x - a.x), dy = Math.abs(b.y - a.y); if ((dx < a.s * 1.1 && dy < 1.2) || (dy < a.s * 1.1 && dx < 1.2)) { pi.set(b, g); g.push(b); st.push(b); } }); }
      pan.push(g); });
    if (pan.length !== names.length) return null;
    const comps = [];
    for (const g of pan) { const u = g[0].s, x0 = Math.min(...g.map(c => c.x)), y0 = Math.min(...g.map(c => c.y)), x1 = Math.max(...g.map(c => c.x + c.s)), y1 = Math.max(...g.map(c => c.y + c.s));
      const lat = (v, o) => { const k = (v - o) / u; return Math.abs(k - Math.round(k)) < .08 ? Math.round(k) : null; };
      let on = g.filter(c => c.fill);
      if (!on.length) { const ol = outl.filter(r => r.x >= x0 - 2 && r.y >= y0 - 2 && r.x + r.w <= x1 + 2 && r.y + r.h <= y1 + 2); if (ol.length !== 1) return null; const r = ol[0];
        on = g.filter(c => c.x >= r.x - 1 && c.y >= r.y - 1 && c.x + c.s <= r.x + r.w + 1 && c.y + c.s <= r.y + r.h + 1); }
      const cells = new Set(); for (const c of on) { const i = lat(c.x, x0), j = lat(c.y, y0); if (i == null || j == null) return null; cells.add(i + ',' + j); }
      // one piece
      const ks = [...cells], seen = new Set([ks[0]]), st = [ks[0]];
      while (st.length) { const [i, j] = st.pop().split(',').map(Number); [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([a, b]) => { const k = (i + a) + ',' + (j + b); if (cells.has(k) && !seen.has(k)) { seen.add(k); st.push(k); } }); }
      if (seen.size !== cells.size) return null;
      comps.push({ cells, halves: [], fill: {}, bx: [x0, y0, x1, y1] }); }
    // each panel its name: the nearest letter
    const used = new Set();
    for (const c of comps) { const [x0, y0, x1, y1] = c.bx; let best = null, bd = 1e9; names.forEach(n => { const d = Math.hypot(Math.max(x0 - n.x, 0, n.x - x1), Math.max(y0 - n.y, 0, n.y - y1)); if (d < bd) { bd = d; best = n; } });
      if (!best || used.has(best) || bd > 80) return null; used.add(best); c.name = best.s; delete c.bx; }
    return { comps, names: [], labels: [], rlines: [], grid: false, multi: true };   // each shape drawn with its own squares (no grid paper round several shapes)
  }
  const arKeys = s => [...s].map(k => k.split(',').map(Number));
  function arBox(cells) { const ks = arKeys(cells); const i0 = Math.min(...ks.map(k => k[0])), j0 = Math.min(...ks.map(k => k[1])), i1 = Math.max(...ks.map(k => k[0])) + 1, j1 = Math.max(...ks.map(k => k[1])) + 1; return { i0, j0, w: i1 - i0, h: j1 - j0, n: ks.length, full: ks.length === (i1 - i0) * (j1 - j0) }; }
  // the boundary edges of a set of cells: [[x1, y1, x2, y2]] in units, merged into whole sides
  function arEdges(cells) {
    const E = []; arKeys(cells).forEach(([i, j]) => { const H = (a, b) => cells.has(a + ',' + b);
      if (!H(i, j - 1)) E.push([i, j, i + 1, j]); if (!H(i, j + 1)) E.push([i, j + 1, i + 1, j + 1]); if (!H(i - 1, j)) E.push([i, j, i, j + 1]); if (!H(i + 1, j)) E.push([i + 1, j, i + 1, j + 1]); });
    return E;
  }
  // the outline's sides (merged), each with its length in units
  function arSides(cells) {
    const E = arEdges(cells), hz = {}, vt = {};
    E.forEach(e => { if (e[1] === e[3]) (hz[e[1]] = hz[e[1]] || []).push(e[0]); else (vt[e[0]] = vt[e[0]] || []).push(e[1]); });
    const S = [];
    const run = (obj, h) => Object.keys(obj).forEach(k => { const a = obj[k].sort((x, y) => x - y); let s0 = a[0], p = a[0];
      for (let q = 1; q <= a.length; q++) { if (q < a.length && a[q] === p + 1) { p = a[q]; continue; } S.push(h ? { ax: 'h', c: +k, lo: s0, hi: p + 1, len: p + 1 - s0 } : { ax: 'v', c: +k, lo: s0, hi: p + 1, len: p + 1 - s0 }); if (q < a.length) { s0 = a[q]; p = a[q]; } } });
    run(hz, true); run(vt, false); return S;
  }
  const arSegD = (x, y, s) => s.ax === 'h' ? Math.hypot(Math.max(s.lo - x, 0, x - s.hi), y - s.c) : Math.hypot(Math.max(s.lo - y, 0, y - s.hi), x - s.c);

  /* ---- pictures */
  const AR_COL = ['#BFE0F5', '#FFD9A8', '#CDEBC0', '#F3D1F0'];
  // the shapes drawn big. o: grid (grid paper round the shape), inner (lines of the squares inside), tiles (square tiles),
  // rows ('count' | 'run' | 'box'), labs [{ax, c, lo, hi, text, col, box}], names, split [x1, y1, x2, y2], regions [{i0, j0, w, h, name, col}],
  // cut {i0, j0, w, h} (the cut-out, dashed), gray (cells drawn gray: the comp index list), title per comp
  function arPic(comps, o) {
    o = o || {}; const W = 600;
    const boxes = comps.map(c => { const ks = arKeys(c.cells).concat((c.halves || []).map(h => [h.i, h.j])), b = { i0: Math.min(...ks.map(k => k[0])), j0: Math.min(...ks.map(k => k[1])) }; b.i1 = Math.max(...ks.map(k => k[0])) + 1; b.j1 = Math.max(...ks.map(k => k[1])) + 1;
      if (c.cut) { b.i0 = Math.min(b.i0, c.cut.i0); b.j0 = Math.min(b.j0, c.cut.j0); b.i1 = Math.max(b.i1, c.cut.i0 + c.cut.w); b.j1 = Math.max(b.j1, c.cut.j0 + c.cut.h); } return b; });
    // 3 or 4 shapes: 2 to a row, so each stays big
    if (comps.length > 2 && !o.oneRow) { const parts = [], rowO = k => Object.assign({}, o, { oneRow: true, gray: (o.gray || []).filter(g => g >= k && g < k + 2).map(g => g - k) });
      let sMax = 64; for (let k = 0; k < comps.length; k += 2) sMax = Math.min(sMax, arPic(comps.slice(k, k + 2), Object.assign(rowO(k), { probe: true })));   // one size for every row
      for (let k = 0; k < comps.length; k += 2) parts.push(arPic(comps.slice(k, k + 2), Object.assign(rowO(k), { sMax })));
      let y = 0, body = ''; parts.forEach(q => { const h = +/viewBox="0 0 [\d.]+ ([\d.]+)"/.exec(q)[1]; body += `<g transform="translate(0,${y})">${q.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '')}</g>`; y += h; }); return svg(600, y, body); }
    const gb = o.gridBox && comps.length === 1 ? o.gridBox : null;
    if (gb) { const b = boxes[0]; b.i0 = Math.min(b.i0, gb.i0); b.j0 = Math.min(b.j0, gb.j0); b.i1 = Math.max(b.i1, gb.i1); b.j1 = Math.max(b.j1, gb.j1); }
    const padL = o.labs && o.labs.length ? 1.6 : .6, padR = o.rows ? 2.2 : (o.labs && o.labs.length ? 1.6 : .6), padT = (comps.length > 1 || o.title ? 1.2 : .4) + (o.labs && o.labs.length ? 1 : 0), padB = o.labs && o.labs.length ? 1.2 : .5, gap = comps.length > 1 ? (o.rows ? 2.6 : 1.4) : 0;
    const totW = boxes.reduce((a, b) => a + (b.i1 - b.i0), 0) + gap * (comps.length - 1) + padL + padR, totH = Math.max(...boxes.map(b => b.j1 - b.j0)) + padT + padB;
    const s = Math.min(o.sMax || 64, (W - 20) / totW, 420 / totH), H = Math.round(totH * s + 10);
    if (o.probe) return s;
    let out = '', cx = (W - totW * s) / 2 + padL * s;
    comps.forEach((c, ci) => { const b = boxes[ci], ox = cx - b.i0 * s, oy = 5 + padT * s - b.j0 * s, X = i => ox + i * s, Y = j => oy + j * s, gray = o.gray && o.gray.includes(ci);
      if (o.grid) { const gi0 = gb ? gb.i0 : b.i0 - (comps.length > 1 ? 0 : .5), gi1 = gb ? gb.i1 : b.i1 + (comps.length > 1 ? 0 : .5), gj0 = gb ? gb.j0 : b.j0 - .5, gj1 = gb ? gb.j1 : b.j1 + .5;
        for (let i = Math.ceil(gi0); i <= gi1; i++) out += `<line x1="${X(i)}" y1="${Y(gj0)}" x2="${X(i)}" y2="${Y(gj1)}" stroke="#C5CFDA" stroke-width="1.3"/>`;
        for (let j = Math.ceil(gj0); j <= gj1; j++) out += `<line x1="${X(gi0)}" y1="${Y(j)}" x2="${X(gi1)}" y2="${Y(j)}" stroke="#C5CFDA" stroke-width="1.3"/>`; }
      if (c.cut) out += `<rect x="${X(c.cut.i0)}" y="${Y(c.cut.j0)}" width="${c.cut.w * s}" height="${c.cut.h * s}" fill="#FFF3D6" stroke="${GOLD}" stroke-width="3" stroke-dasharray="9 6"/>` + (o.cross ? `<path d="M${X(c.cut.i0) + 8} ${Y(c.cut.j0) + 8}L${X(c.cut.i0 + c.cut.w) - 8} ${Y(c.cut.j0 + c.cut.h) - 8}M${X(c.cut.i0 + c.cut.w) - 8} ${Y(c.cut.j0) + 8}L${X(c.cut.i0) + 8} ${Y(c.cut.j0 + c.cut.h) - 8}" stroke="${GOLD}" stroke-width="4" stroke-linecap="round"/>` : '');
      const regOf = (i, j) => (c.regions || []).findIndex(r => i >= r.i0 && i < r.i0 + r.w && j >= r.j0 && j < r.j0 + r.h);
      arKeys(c.cells).forEach(([i, j]) => { const r = regOf(i, j), col = gray ? '#E6E9EE' : r >= 0 ? AR_COL[r % 4] : AR_COL[0];
        if (o.tiles) out += `<rect x="${X(i) + 3}" y="${Y(j) + 3}" width="${s - 6}" height="${s - 6}" rx="4" fill="${r >= 0 ? (r ? '#FFB74D' : '#F2B705') : '#F2B705'}" stroke="${INK}" stroke-width="1.6"/>`;
        else out += `<rect x="${X(i)}" y="${Y(j)}" width="${s}" height="${s}" fill="${col}" stroke="${o.inner === false ? 'none' : '#8FA3B8'}" stroke-width="1.2"/>`; });
      (c.halves || []).forEach(h => { const xa = X(h.i), ya = Y(h.j), xb = X(h.i + 1), yb = Y(h.j + 1), cxp = h.c[1] === 'l' ? xa : xb, cyp = h.c[0] === 't' ? ya : yb, ox2 = h.c[1] === 'l' ? xb : xa, oy2 = h.c[0] === 't' ? yb : ya;
        out += `<polygon points="${cxp},${cyp} ${ox2},${cyp} ${cxp},${oy2}" fill="${o.halfCol || (o.tiles ? '#FFE08A' : '#DCEFFB')}" stroke="${INK}" stroke-width="2"/>`; });
      // outline: every cell side not shared with another cell of the shape (half cells share their legs)
      const occ = new Set(c.cells); (c.halves || []).forEach(h => occ.add(h.i + ',' + h.j));
      const legs = new Set(); (c.halves || []).forEach(h => { legs.add(`${h.i},${h.j},${h.c[0] === 't' ? 'T' : 'B'}`); legs.add(`${h.i},${h.j},${h.c[1] === 'l' ? 'L' : 'R'}`); });
      const solid = (i, j, side) => c.cells.has(i + ',' + j) || legs.has(`${i},${j},${side}`);
      arKeys(occ).forEach(([i, j]) => { [['T', 0, -1, 'B'], ['B', 0, 1, 'T'], ['L', -1, 0, 'R'], ['R', 1, 0, 'L']].forEach(([sd, a, bb, opp]) => { if (!solid(i, j, sd)) return; if (solid(i + a, j + bb, opp)) return;
        const seg = { T: [X(i), Y(j), X(i + 1), Y(j)], B: [X(i), Y(j + 1), X(i + 1), Y(j + 1)], L: [X(i), Y(j), X(i), Y(j + 1)], R: [X(i + 1), Y(j), X(i + 1), Y(j + 1)] }[sd];
        out += `<line x1="${seg[0]}" y1="${seg[1]}" x2="${seg[2]}" y2="${seg[3]}" stroke="${gray ? MUTE : INK}" stroke-width="3.5" stroke-linecap="round"/>`; }); });
      if (c.split) out += `<line x1="${X(c.split[0])}" y1="${Y(c.split[1])}" x2="${X(c.split[2])}" y2="${Y(c.split[3])}" stroke="${RED}" stroke-width="4" stroke-dasharray="10 7"/>`;
      (o.names !== false ? (c.regions || []) : []).forEach((r, ri) => { if (r.name) out += txt(X(r.i0 + r.w / 2), Y(r.j0 + r.h / 2) + 2, r.name, { size: Math.min(40, s * .9), fill: '#1f4e8c', w: 800 }); });
      if (c.name) out += txt(X((b.i0 + b.i1) / 2), Y(b.j0) - s * .55, c.name, { size: 28, fill: gray ? MUTE : '#1f4e8c', w: 800 });
      // rows: the number of squares at the end of each row (count), the running total (run: the last one a box), or a box on each row
      if (o.rows && !gray) { const rws = {}; arKeys(c.cells).forEach(([i, j]) => { rws[j] = rws[j] || { n: 0, i1: 0 }; rws[j].n++; rws[j].i1 = Math.max(rws[j].i1, i + 1); });
        const js = Object.keys(rws).map(Number).sort((x, y) => x - y); let run = 0;
        js.forEach((j, k) => { run += rws[j].n; const x = X(b.i1) + s * .9, y = Y(j + .5), last = k === js.length - 1;
          // one row only: the number is the answer, so a box
          if (o.rows === 'empty') out += `<rect x="${x - 24}" y="${y - 19}" width="48" height="38" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`;
          else if (o.rows === 'box' || (o.rows === 'run' && last) || (o.rows === 'count' && js.length === 1)) out += `<rect x="${x - 24}" y="${y - 19}" width="48" height="38" rx="6" fill="#FFF8E1" stroke="${GOLD}" stroke-width="3"/>` + txt(x, y + 1, '?', { size: 22, fill: GOLD, w: 800 });
          else out += txt(x, y + 1, o.rows === 'run' ? run : rws[j].n, { size: Math.max(20, Math.min(26, s * .55)), fill: o.rowCol || (o.rows === 'run' ? '#6E4300' : '#5F6B7A') }); }); }
      // side labels: [{ax, c, lo, hi, text, col, box, out: -1 | 1}] in units of this comp
      (o.labs || []).filter(l => (l.comp || 0) === ci).forEach(l => { const mid = (l.lo + l.hi) / 2, side = l.out || 1;
        const fz = l.box ? 24 : Math.min(26, Math.max(22, s * .5)), tw = l.box ? 30 : .3 * fz * String(l.text).length;
        const [lx, ly] = l.ax === 'h' ? [X(mid), Y(l.c) + side * Math.max(s * .62, (l.box ? 20 : fz * .5) + 9)] : [X(l.c) + side * Math.max(s * (.45 + .12 * String(l.text).length), tw + 10), Y(mid)];
        if (l.box) out += `<rect x="${lx - 30}" y="${ly - 20}" width="60" height="40" rx="7" fill="#FFF8E1" stroke="${GOLD}" stroke-width="3"/>` + txt(lx, ly + 1, l.text, { size: 24, fill: GOLD, w: 800 });
        else out += txt(lx, ly + 1, l.text, { size: Math.min(26, Math.max(22, s * .5)), fill: l.col || INK }); });
      cx += (b.i1 - b.i0 + gap) * s; });
    return svg(W, H, out);
  }
  // count up in jumps of b on a number line: n jumps (o.end: the end number shown, else a box), no jump numbers when o.count
  function arJumps(n, b, o) {
    o = o || {}; const end = n * b, W = 600, x0 = 34, X = v => x0 + v * (W - 74) / end;
    // o.rect {w, h, lw, lh}: a small rectangle of the squares above the line, its sides labeled
    let top = '', dy = 0;
    if (o.rect) { const R = o.rect, c = Math.min(22, 260 / R.w, 120 / R.h), rx = (W - R.w * c) / 2 + 20, ry = 36;
      for (let i = 0; i < R.w; i++) for (let j = 0; j < R.h; j++) top += `<rect x="${rx + i * c}" y="${ry + j * c}" width="${c}" height="${c}" fill="#BFE0F5" stroke="#8FA3B8" stroke-width="1"/>`;
      top += `<rect x="${rx}" y="${ry}" width="${R.w * c}" height="${R.h * c}" fill="none" stroke="${INK}" stroke-width="3"/>` + txt(rx + R.w * c / 2, ry - 16, R.lw, { size: 22 }) + txt(rx - 12, ry + R.h * c / 2, R.lh, { size: 22, anchor: 'end' });
      dy = ry + R.h * c + 6; }
    const Y = 140 + dy; let s = defs + top + `<line x1="${x0 - 12}" x2="${W - 22}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    for (let k = 0; k <= n; k++) { const v = k * b, x = X(v); s += `<line x1="${x}" x2="${x}" y1="${Y - 9}" y2="${Y + 9}" stroke="${INK}" stroke-width="2"/>`;
      if (k === n) s += o.end ? box(x, Y + 36, o.end, RED, 22) : `<rect x="${x - 24}" y="${Y + 16}" width="48" height="38" rx="6" fill="#FFF8E1" stroke="${GOLD}" stroke-width="3"/>` + txt(x, Y + 35, '?', { size: 22, fill: GOLD, w: 800 });
      else if (!o.count || k === 0) s += txt(x, Y + 32, v, { size: n > 9 ? 16 : 20, w: 500, fill: '#444' }); }
    for (let k = 0; k < n; k++) { const a = X(k * b), c = X((k + 1) * b), mx = (a + c) / 2, h = Math.min(34, (c - a) * .5);
      s += `<path d="M${a} ${Y - 6}Q${mx} ${Y - 6 - h * 2} ${c} ${Y - 6}" fill="none" stroke="${GOLD}" stroke-width="3"/>` + (o.count ? '' : txt(mx, Y - 14 - h, `+${b}`, { size: n > 9 ? 14 : 18, fill: '#6E4300' })); }
    return svg(W, 200 + dy, s);
  }
  // square tiles: n rows of k (o.rowsOf: lay tiles in rows of k, the number of rows unknown: shown with a ? at the side)
  function arTiles(rows, k, o) {
    o = o || {}; const s = Math.min(48, 520 / Math.max(k, 1), 300 / Math.max(rows, 1)), W = 600, x0 = (W - k * s) / 2 - (o.q ? 30 : 0); let out = '';
    for (let j = 0; j < rows; j++) for (let i = 0; i < k; i++) out += `<rect x="${x0 + i * s + 2}" y="${10 + j * s + 2}" width="${s - 4}" height="${s - 4}" rx="4" fill="#F2B705" stroke="${INK}" stroke-width="1.6"/>`;
    if (o.q) out += `<path d="M${x0 + k * s + 16} 12v${rows * s - 4}" stroke="${GOLD}" stroke-width="3"/>` + `<rect x="${x0 + k * s + 30}" y="${10 + rows * s / 2 - 19}" width="56" height="38" rx="6" fill="#FFF8E1" stroke="${GOLD}" stroke-width="3"/>` + txt(x0 + k * s + 58, 10 + rows * s / 2 + 1, '?', { size: 22, fill: GOLD, w: 800 }) + txt(x0 + k * s + 58, 10 + rows * s / 2 + 36, 'rows', { size: 18, fill: GOLD });
    return svg(W, rows * s + (o.q ? 50 : 22), out);
  }
  // 2 rows of tiles, left sides lined up: a tiles, then b tiles (find how many more)
  function arTiles2(a, b) {
    const s = Math.min(48, 520 / Math.max(a, b)), x0 = (600 - Math.max(a, b) * s) / 2; let out = '';
    [a, b].forEach((n, j) => { for (let i = 0; i < n; i++) out += `<rect x="${x0 + i * s + 2}" y="${10 + j * (s + 14) + 2}" width="${s - 4}" height="${s - 4}" rx="4" fill="#F2B705" stroke="${INK}" stroke-width="1.6"/>`; });
    return svg(600, 2 * s + 34, out);
  }
  T.push({ id: 'area-rectangles', match(t, ctx) {
    ctx = ctx || {}; const card = ctx.card || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, ''); if (!/^[3-5]$/.test(G)) return null;
    const gn = +G, quick = ctx.mode === 'quick', el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null;
    const lid = String((window.LESSON || {}).id || '').toLowerCase().replace(/_/g, '-');
    const tagEl = el ? el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/[“”]/g, '"').replace(/’/g, "'").replace(/\s+/g, ' ').trim();
    if (/area-model|square-numbers|square-and-cube|volume|cubic|coordinates|equations|substitution|formulae|scaling|powers-of-10|fraction/.test(lid) && !(tag && /^area/i.test(tag))) return null;
    const areaL = /area|count-squares|make-shapes|shapes-same-area/.test(lid);
    const areaW = /\barea\b|square (?:units?|cm|m|mm|feet|ft|inches|meters?|centimeters?)\b|²|squares? (?:are shaded|cover)|count the squares|how many squares|shade more squares/i.test(t);
    if (!areaW && !(areaL && /\bsquares?\b|rows? of/i.test(t))) return null;
    // left out: other shapes, fractions, estimates, reasoning, drawing, choosing a calculation, factor pairs, letters for numbers
    if (/triangle|parallelogram|slant|perpendicular|height|\bbase\b|estimate|\babout\b|circle|curved|island|lake|field|park|map/i.test(t) && !/^Circle (?:all )?the (?:\d+ )?(?:shapes?|rectangles?)|^Which (?:shape|rectangles?)|Circle\.?(?: [a-d])*$|Circle all that apply/i.test(t)) return null;
    if (/\b(?:says?|said|true|false|explain|why|draw|tiny|who is right|right\?|wrong|mistake|calculation|number sentence|factor|ways?|another way|is the area the same|different|odd|make a square|same area|playing|difference|shortest|could|pattern|both|packets?|strip|seeds?|already|parts?|equal|fraction)\b/i.test(t.replace(/^Find the area of each part\. Add\.|\bmade of \d+ equal squares\b/i, ''))) return null;
    if (/\d\s*\/\s*\d|[¹²³](?=\s*=)|\b[A-Za-z]\s*=\s*\d|\bA = lw|\b[xXyY]\b|cm³|volume|\d+\.\d/.test(t.replace(/(?:cm|m|mm|ft|in)²/g, ''))) return null;
    if (/perimeter/i.test(t) && !/area and the perimeter|area AND a perimeter|find the perimeter|find its perimeter/i.test(t)) return null;
    const wantP = /perimeter/i.test(t);
    // ---- units: the area unit the card writes (its blank), the length unit
    const auOf = s => { const c = [...String(s).matchAll(/\bsquare (?:units?|centimeters?|cm|meters?|m|millimeters?|mm|feet|foot|ft|inches|in|yards?|km)\b|\b(?:cm|mm|m|km|ft|in)²|(?:\bis|=|are)\s+(squares)\b|=\s*(tiles)\b/g)].map(m => m[1] || m[2] || m[0]); return c.length ? c[c.length - 1].replace(/^(\w+)\s+(?=squares|tiles)/, '') : ''; };
    let AU = auOf(t); if (/^square unit$/.test(AU)) AU = 'square units';
    if (!AU) { const k = auOf(card.tp || ''); if (k && k !== 'squares' && k !== 'tiles') AU = k; }
    const auS = AU ? ' ' + AU : '', BXA = `☐${auS}`;
    const NUM = '(\\d+)', RU = `\\s*${AR_LEN}?`;
    let LU = '';
    const luSet = u => { u = ({ foot: 'feet', ft: 'feet', inch: 'inches', in: 'inches', yd: 'yards', yard: 'yards', unit: 'units' })[u] || u || ''; if (u && LU && u !== LU) return false; if (u) LU = u; return true; };
    // ---- the words
    let m, rectW = null, cutW = null, missW = null, rowsW = null, items = null;
    { const cands = [[new RegExp(`${NUM}${RU}\\s+(?:long\\s+)?by\\s+${NUM}${RU}`, 'i'), 0], [new RegExp(`${NUM}${RU} long and ${NUM}${RU} wide`, 'i'), 0], [new RegExp(`${NUM}${RU} wide and ${NUM}${RU} long`, 'i'), 1]]
        .map(([rx, wl]) => { const q = rx.exec(t); return q ? { q, wl } : null; }).filter(Boolean).sort((x, y) => x.q.index - y.q.index);
      if (cands.length) { const q = cands[0].q; if (!luSet(q[2]) || !luSet(q[4])) return null; rectW = { a: +q[1], b: +q[3], i: q.index, wl: !!cands[0].wl }; }
      else if ((m = new RegExp(`square (?:has|with) sides of ${NUM}${RU}`, 'i').exec(t))) { if (!luSet(m[2])) return null; rectW = { a: +m[1], b: +m[1], sq: true, i: m.index }; } }
    if ((m = /\b(\d+) rows? of (\d+)(?: squares)?\b/i.exec(t)) && !/counters|dots/i.test(t)) rowsW = { h: +m[1], w: +m[2] };
    if (rectW && (m = new RegExp(`(?:A|An) ${NUM}${RU}\\s+by\\s+${NUM}${RU} corner is cut out|(pond|pool|sandpit|rug) in it is ${NUM}${RU}\\s+by\\s+${NUM}${RU}`, 'i').exec(t.slice(rectW.i + 4)))) {
      cutW = m[1] ? { a: +m[1], b: +m[3], noun: 'the cut-out corner', corner: true } : { a: +m[6], b: +m[8], noun: `the ${m[5].toLowerCase()}` }; if (!luSet(m[2] || m[7]) || !luSet(m[4] || m[9])) return null; }
    const pickQ = /\barea of \d+/i.test(t) && /\b(?:circle|which)\b/i.test(t);
    { const a1 = pickQ ? null : /area (?:is|of) (\d+)\s*(square \w+|\w+²)/i.exec(t); if (a1) { const k1 = new RegExp(`(?:It is|is|base is|one side is) ${NUM}${RU} (long|wide)`, 'i').exec(t.slice(a1.index)) || /\b(\d+) × = \1?\d*/.exec('');
      missW = { A: +a1[1], au: a1[2], k: k1 ? +k1[1] : null, dir: k1 ? k1[3] : '' }; if (k1 && !luSet(k1[2])) return null; } }
    // lists: a) 6 cm by 4 cm ...
    const lx = [...t.matchAll(new RegExp(`([a-d])\\)\\s*${NUM}${RU} by ${NUM}${RU}`, 'g'))];
    if (lx.length >= 2) { if (!/which|circle all/i.test(t)) return null; items = lx.map(x => ({ k: x[1] + ')', a: +x[2], b: +x[4] })); if (!lx.every(x => luSet(x[3]) && luSet(x[5]))) return null; rectW = null; rowsW = null; }
    const factOrd = (a, b) => { for (const s of [t, card.tp || '', (card.make || []).join(' '), (card.see || []).join(' ')]) { const q = [...String(s).matchAll(/(\d+) × (\d+)/g)].find(x => (+x[1] === a && +x[2] === b) || (+x[1] === b && +x[2] === a)); if (q) return [+q[1], +q[2]]; } return null; };
    const rowsOf = (h, w) => `${h} row${h === 1 ? '' : 's'} of ${w}`;
    // ---- the picture
    const R = arRead(el); if (R === null && !pickQ) return null;
    const hasPic = !R || !R.none;
    let M = null; if (hasPic) { M = R ? arModel(R) : null; if (!M && pickQ) M = arMulti(el); if (!M) return null; }
    if (M && M.labels.some(l => l.u) && !M.labels.every(l => !l.u || luSet(l.u))) return null;
    if (!hasPic && !rectW && !rowsW && !items && !missW) return null;
    const lw = v => LU ? `${v} ${v === 1 ? peOne(LU) : LU}` : String(v);
    const realT = !LU || /^(cm|units|inches)$/.test(LU);
    const auOne = AU.replace(/^square (\w+?)s?$/, (q, w) => `square ${w === 'feet' ? 'foot' : w === 'inches' ? 'inch' : w}`).replace(/^squares$/, 'square').replace(/^tiles$/, 'tile');
    const tileNote = !AU || /^(squares|tiles|square units?)$/.test(AU) ? '' : realT ? ` Each tile is 1 ${auOne}.` : ` Each tile stands for 1 ${auOne}.`;
    const tiles = n => `${n} square tile${n === 1 ? '' : 's'}`;
    const out = (kind, make, see) => {
      if (!see.length) return null;
      if (quick) { if (kind !== 'count' && kind !== 'rect') return null; return { type: 'area-rectangles', kind, make: [], see: [see[see.length - 1].q || see[see.length - 1]], full: true }; }
      return { type: 'area-rectangles', kind, make, see, full: true }; };
    const rectComp = (w, h) => { const cs = new Set(); for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) cs.add(i + ',' + j); return { cells: cs, halves: [], fill: {} }; };
    // the times fact for w squares in each of h rows: the card's own order, else rows of (G3) or length × width
    const fact = (w, h) => { const o = factOrd(w, h); return o ? `${o[0]} × ${o[1]}` : gn === 3 && !LU ? `${h} × ${w}` : `${w} × ${h}`; };
    const timesOK = (w, h) => w >= 1 && h >= 1 && w <= 12 && h <= 12;
    const useTimes = /×/.test(t) || /×/.test(card.tp || '') || gn >= 4 || !!LU;
    // ---- lists of rectangles
    if (items) {
      if (items.some(x => !timesOK(x.a, x.b))) return null;
      const tgt = /area of (\d+)/i.exec(t), ptg = /perimeter of (\d+)/i.exec(t); if (!tgt) return null; if (wantP && !ptg) return null;
      const f = items[0], make = [{ text: `Make rectangle ${f.k} with square tiles: ${rowsOf(f.b, f.a)}.${tileNote}`, pic: () => arTiles(f.b, f.a) }, { text: `Count the tiles. Do the same for the other rectangles.` }];
      const see = items.map(x => ({ text: `${x.k} ${lw(x.a)} by ${lw(x.b)}: ${fact(x.a, x.b)} = ${BXA}${wantP ? `, and ${x.a} + ${x.b} + ${x.a} + ${x.b} = ☐${LU ? ' ' + LU : ''}` : ''}.`, pic: () => arPic([rectComp(x.a, x.b)], { inner: true, labs: [{ ax: 'h', c: 0, lo: 0, hi: x.a, text: lw(x.a), out: -1 }, { ax: 'v', c: 0, lo: 0, hi: x.b, text: lw(x.b), out: -1 }] }) }));
      see.push({ text: `Which ones are ${tgt[1]}${auS}${wantP ? ` and ${ptg[1]}${LU ? ' ' + LU : ''} around` : ''}? Circle them.` });
      if (quick) return null;
      return { type: 'area-rectangles', kind: 'list', make, see, full: true };
    }
    // ---- one shape (or several to compare)
    let comps;
    if (M) comps = M.comps;
    else if (rectW) { const [a, b] = rectW.wl ? [rectW.b, rectW.a] : [rectW.a, rectW.b]; comps = [rectComp(a, b)]; }
    else if (rowsW) comps = [rectComp(rowsW.w, rowsW.h)];
    else if (missW && missW.k) comps = null;
    else return null;
    // ---- a missing side from the area
    if (missW) {
      if (wantP && !/find the perimeter|find its perimeter/i.test(t)) return null;
      let k = missW.k, kAx = missW.dir === 'wide' ? 'v' : 'h';
      if (M) { if (comps.length !== 1) return null; const bx = arBox(comps[0].cells); if (!bx.full) return null;
        const q = M.labels.find(l => l.sym), kl = M.labels.filter(l => l.v != null && l.v !== missW.A);
        if (!q || kl.length !== 1) return null; if (k != null && kl[0].v !== k) return null; k = kl[0].v;
        // which side holds the known label: the one nearest it
        const dh = Math.min(Math.abs(kl[0].uy), Math.abs(kl[0].uy - bx.h)), dv = Math.min(Math.abs(kl[0].ux), Math.abs(kl[0].ux - bx.w)); kAx = dh < dv ? 'h' : 'v'; }
      if (!k || missW.A % k || !timesOK(k, missW.A / k)) return null;
      const n = missW.A / k, au = AU || missW.au, aus = au ? ' ' + au : '';
      const blankFirst = new RegExp(`(?:^|\\s)× ${k} = ${missW.A}`).test(t);
      const w = kAx === 'h' ? k : n, h = kAx === 'h' ? n : k, c = rectComp(w, h);
      const labs = [{ ax: 'h', c: 0, lo: 0, hi: w, text: kAx === 'h' ? lw(k) : '?', box: kAx !== 'h', out: -1 }, { ax: 'v', c: 0, lo: 0, hi: h, text: kAx === 'v' ? lw(k) : '?', box: kAx !== 'v', out: -1 }];
      const make = [{ text: `Count out ${tiles(missW.A)}.${tileNote.replace(/^ /, ' ')} Lay them in rows of ${k} to make a rectangle.`, pic: () => arTiles(n, k, { q: true }) }, { text: `Count the rows. That is the length of the other side.` }];
      const see = [{ text: `Draw the rectangle. One side is ${lw(k)}. The area is ${missW.A}${aus}. The other side is ?.`, pic: () => arPic([c], { labs, names: false, inner: false }) },
        { text: `${blankFirst ? `☐ × ${k}` : `${k} × ☐`} = ${missW.A}. Count up in ${k}s to ${missW.A}. Count the jumps: ☐${LU ? ' ' + LU : ''}.`, pic: () => arJumps(n, k, { end: missW.A, count: true }) }];
      if (wantP) { make.push({ text: `Lay a string along the edge of the rectangle, all the way around.` });
        see.push({ text: `Now the perimeter. Add the 4 sides: ${k} + ☐ + ${k} + ☐ = ☐${LU ? ' ' + LU : ''}.`, pic: () => arPic([c], { labs, inner: false }) }); }
      if (quick) return null;
      return { type: 'area-rectangles', kind: wantP ? 'miss-perimeter' : 'miss', make, see, full: true };
    }
    if (!comps || !comps.length) return null;
    // words and picture must agree
    if (M && rectW) { if (comps.length !== 1) return null; const bx = arBox(comps[0].cells); if (!bx.full || [bx.w, bx.h].sort().join() !== [rectW.a, rectW.b].sort().join()) return null; }
    if (M && rowsW) { if (comps.length !== 1) return null; const bx = arBox(comps[0].cells); if (!bx.full || bx.w !== rowsW.w || bx.h !== rowsW.h) return null; }
    const labsOf = (comp, ci) => {
      // the card's numeric labels on the sides of the shape or of its parts (each label on the nearest segment of the same length)
      if (!M || !M.labels.length) return [];
      const segs = arSides(comp.cells).map(s => Object.assign({ outer: true }, s));
      (comp.regions || []).forEach(r => { segs.push({ ax: 'h', c: r.j0, lo: r.i0, hi: r.i0 + r.w, len: r.w }, { ax: 'h', c: r.j0 + r.h, lo: r.i0, hi: r.i0 + r.w, len: r.w }, { ax: 'v', c: r.i0, lo: r.j0, hi: r.j0 + r.h, len: r.h }, { ax: 'v', c: r.i0 + r.w, lo: r.j0, hi: r.j0 + r.h, len: r.h }); });
      const res = [], took = new Set(), sk = s => [s.ax, s.c, s.lo, s.hi].join();
      // the ? first: a side has one label (a number near both the ? side and its own side goes to its own)
      for (const l of M.labels.slice().sort((a, b) => !!b.sym - !!a.sym)) { const cand = segs.filter(s => !took.has(sk(s)) && (l.sym ? true : s.len === l.v)).map(s => ({ s, d: arSegD(l.ux, l.uy, s) })).sort((a, b) => a.d - b.d);
        if (!cand.length || cand[0].d > 2.4 + l.f) return null; const s = cand[0].s; took.add(sk(s));
        const outS = s.ax === 'h' ? (comp.cells.has(Math.floor((s.lo + s.hi) / 2) + ',' + (s.c - 1)) ? 1 : -1) : (comp.cells.has((s.c - 1) + ',' + Math.floor((s.lo + s.hi) / 2)) ? 1 : -1);
        res.push({ ax: s.ax, c: s.c, lo: s.lo, hi: s.hi, v: l.v, sym: l.sym, text: l.sym ? '?' : (l.u ? `${l.v} ${l.u}` : String(l.v)), box: !!l.sym, out: l.ux != null && ((s.ax === 'h' && l.uy < s.c) || (s.ax === 'v' && l.ux < s.c)) ? -1 : 1, comp: ci }); }
      return res; };
    // ---- several shapes: compare, find the one(s) with an area, order
    if (comps.length > 1) {
      if (comps.length > 4 || !M) return null;
      if (comps.some(c => c.halves.length || Object.values(c.fill).length && new Set(Object.values(c.fill)).size > 1)) return null;
      // each shape its name: the nearest name text
      const used = new Set();
      if (!M.multi) for (const c of comps) { const b = arBox(c.cells); let best = null, bd = 1e9; M.names.forEach(nm => { const d = Math.hypot(Math.max(b.i0 - nm.x, 0, nm.x - b.i0 - b.w), Math.max(b.j0 - nm.y, 0, nm.y - b.j0 - b.h)); if (d < bd) { bd = d; best = nm; } }); if (!best || used.has(best) || bd > 4.5) return null; used.add(best); c.name = best.s; }
      if (!M.multi && M.names.length !== comps.length) return null;
      if (M.labels.length) return null;
      const order = comps.slice().sort((a, b) => a.name.localeCompare(b.name)); comps.forEach(c => { c.name = c.name; });
      const nmW = c => /^[a-d]$/.test(c.name) ? c.name : `shape ${c.name}`, NmW = c => /^[a-d]$/.test(c.name) ? c.name : `Shape ${c.name}`;
      let last, pick = null;
      const nounP = /rectangles?/i.test(t) ? 'rectangle' : 'shape';
      if ((m = /(?:circle )?(?:all )?the (?:shapes?|\d+ rectangles?) (?:with|that have) an area of (\d+)/i.exec(t)) || (m = /Which (?:shape|rectangle) has an area of (\d+)/i.exec(t))) {
        const k = /\b(\d+) rectangles\b/i.exec(t);
        pick = { N: m[1] }; last = /\ball\b/i.test(t) ? `Circle all the ${nounP}s that are ${m[1]}${auS}.` : k ? `Circle the ${k[1]} ${nounP}s that are ${m[1]}${auS}.` : `Circle the ${nounP} that is ${m[1]}${auS}.`; }
      else if ((m = /does NOT have an area of (\d+)/i.exec(t))) { pick = { N: m[1] }; last = `Circle the ${nounP} that is not ${m[1]}${auS}.`; }
      else if (/greatest area/i.test(t)) last = `Compare the areas. Circle the shape with the greatest area.`;
      else if (/greater area/i.test(t)) last = `Compare the 2 areas. Circle the shape with the greater area.`;
      else if (/smaller area/i.test(t)) last = `Compare the 2 areas. Circle the shape with the smaller area.`;
      else if (/<, > or =/.test(t)) last = `Compare the 2 areas. Write <, > or =.`;
      else if (/order the shapes by area/i.test(t) && /smallest/i.test(t)) last = `Order the areas. Start with the smallest.`;
      else if (/find each area/i.test(t)) last = /\bCompare\b/.test(card.tp || '') ? `Look at the ${comps.length} areas. Are they the same?` : comps.length === 2 ? null : undefined;
      else return null;
      if (last === undefined) return null;
      const make = [{ text: `Cover each shape with square tiles. No gaps, no overlaps.`, pic: () => arPic(order, { tiles: true }) }, { text: `Count the tiles in each shape.` }];
      const see = order.map((c, ci) => { const b = arBox(c.cells), rows = {}; arKeys(c.cells).forEach(([i, j]) => { rows[j] = (rows[j] || 0) + 1; }); const rs = Object.keys(rows).sort((x, y) => x - y).map(j => rows[j]);
        const run = b.full && b.h > 1;
        const tx = run ? `${NmW(c)}: ${rowsOf(b.h, b.w)}. Count in ${b.w}s: ${Array.from({ length: b.h - 1 }, (_, k) => (k + 1) * b.w).join(', ')}, ☐.` : rs.length > 1 ? `${NmW(c)}: count the squares in each row: ${rs.join(' + ')} = ${BXA}.` : `${NmW(c)}: count the squares: ${BXA}.`;
        return { text: tx.replace(/: ☐\.$/, `: ${BXA}.`).replace(/, ☐\.$/, `, ☐${auS}.`) + (pick ? ` Is it ${pick.N}?` : ''), pic: () => arPic(order, { grid: M.grid, rows: run ? 'run' : 'count', rowCol: '#1f4e8c', gray: order.map((_, k) => k).filter(k => k !== ci) }) }; });
      if (last) see.push({ text: last });
      if (quick) return null;
      if (pick) return { type: 'area-rectangles', kind: 'pick', make, see, full: true };
      return { type: 'area-rectangles', kind: 'compare', make, see, full: true };
    }
    const c = comps[0], bx = arBox(c.cells);
    if (bx.n + c.halves.length > 120) return null;
    // ---- shade more squares to make an area
    if ((m = /Shade more squares\. Make the area (\d+)/i.exec(t))) {
      if (c.halves.length || !M) return null; const N = +m[1]; if (!(N > bx.n)) return null;
      const rows = {}; arKeys(c.cells).forEach(([i, j]) => { rows[j] = (rows[j] || 0) + 1; }); const rs = Object.keys(rows).sort((x, y) => x - y).map(j => rows[j]);
      const make = [{ text: `Put a tile on each shaded square.`, pic: () => arPic([c], { tiles: true, grid: true, gridBox: M.gridBox }) }, { text: `Add more tiles, side to side, until there are ${N} tiles. Count the tiles you add.` }];
      const see = [{ text: rs.length > 1 ? `Count the shaded squares in each row: ${rs.join(' + ')} = ☐.` : `Count the shaded squares: ☐.`, pic: () => arPic([c], { grid: true, rows: 'count', gridBox: M.gridBox }) },
        { text: `${N} − ☐ = ☐. Shade that many more squares, side to side.`, pic: () => arPic([c], { grid: true, gridBox: M.gridBox }) }];
      if (quick) return null;
      return { type: 'area-rectangles', kind: 'more', make, see, full: true };
    }
    if (/\bshade\b|make a shape|draw/i.test(t)) return null;
    // ---- regions: the card's split line, its colors, a cut-out, or the card's own sizes for A and B
    const full = bx.full && !c.halves.length;
    const regFrom = (pred) => { const A = new Set(), B = new Set(); c.cells.forEach(k => (pred(...k.split(',').map(Number)) ? A : B).add(k)); if (!A.size || !B.size) return null; const a = arBox(A), b = arBox(B); if (!a.full || !b.full) return null; return [a, b]; };
    let regs = null, cut = null, how = '';
    const tp = card.tp || '';
    // a whole rectangle split into named parts (A and B) by the card's line or colors
    const splitFull = full && M && M.names.length >= 2 && /each part|A \+ B/i.test(t);
    if ((!full || splitFull) && !c.halves.length) {
      const inner = (M ? M.rlines : []).filter(q => { const mx = (q[0] + q[2]) / 2, my = (q[1] + q[3]) / 2; return c.cells.has(Math.floor(mx + (Math.abs(q[0] - q[2]) < .01 ? -.5 : 0)) + ',' + Math.floor(my + (Math.abs(q[1] - q[3]) < .01 ? -.5 : 0))) || c.cells.has(Math.floor(mx + (Math.abs(q[0] - q[2]) < .01 ? .5 : 0)) + ',' + Math.floor(my + (Math.abs(q[1] - q[3]) < .01 ? .5 : 0))); });
      const fills = new Set(Object.values(c.fill).filter(Boolean));
      if (!full && (/whole|cut-out|cut out/i.test(t) || (M && M.rlines.length === 2 && !inner.length))) {
        const cs = new Set(); for (let i = bx.i0; i < bx.i0 + bx.w; i++) for (let j = bx.j0; j < bx.j0 + bx.h; j++) if (!c.cells.has(i + ',' + j)) cs.add(i + ',' + j);
        const cb = arBox(cs); if (!cb.full) return null; cut = cb; how = 'cut'; }
      else if (inner.length === 1) { const q = inner[0]; if (Math.abs(q[0] - q[2]) < .01) { const x = Math.round(q[0]); regs = regFrom(i => i < x); c.split = [x, Math.min(q[1], q[3]), x, Math.max(q[1], q[3])]; } else { const y = Math.round(q[1]); regs = regFrom((i, j) => j < y); c.split = [Math.min(q[0], q[2]), y, Math.max(q[0], q[2]), y]; } how = 'line'; if (!regs) return null; }
      else if (fills.size === 2) { const f1 = [...fills][0]; regs = regFrom((i, j) => c.fill[i + ',' + j] === f1); how = 'color'; if (!regs) return null; }
      else if (inner.length) return null;
      else {
        // the card's own sizes ("A: 3 × 7", "4 by 6 and 4 by 3", "Split down at 4 m: A 4 by 9"): try every straight cut
        const cardT = [tp].concat((card.make || []).concat(card.see || []).filter(x => !/^Or\b/.test(x))).join(' ');   // "Or split it": only a second way
        const pairs = [...cardT.matchAll(/(\d+)\s*(?:×|by)\s*(\d+)/g)].map(x => [+x[1], +x[2]].sort((p, q) => p - q).join()), opairs = [...cardT.matchAll(/(\d+)\s*(?:×|by)\s*(\d+)/g)].map(x => x[1] + ',' + x[2]);
        const cands = [];
        for (let x = bx.i0 + 1; x < bx.i0 + bx.w; x++) { const r = regFrom(i => i < x); if (r) cands.push({ r, line: [x, bx.j0, x, bx.j0 + bx.h] }); }
        for (let y = bx.j0 + 1; y < bx.j0 + bx.h; y++) { const r = regFrom((i, j) => j < y); if (r) cands.push({ r, line: [bx.i0, y, bx.i0 + bx.w, y] }); }
        let fit = cands.filter(q => q.r.every(r => pairs.includes([r.w, r.h].sort((p, s) => p - s).join())));
        // 2 ways fit: keep the one whose parts the card writes in one order (width × height, or height × width, for both parts)
        if (new Set(fit.map(q => q.r.map(r => r.w + 'x' + r.h).join())).size > 1) { const f1 = fit.filter(q => q.r.every(r => opairs.includes(r.w + ',' + r.h))), f2 = fit.filter(q => q.r.every(r => opairs.includes(r.h + ',' + r.w)));
          fit = new Set(f1.map(q => q.r.map(r => r.w + 'x' + r.h).join())).size === 1 ? f1 : new Set(f2.map(q => q.r.map(r => r.w + 'x' + r.h).join())).size === 1 ? f2 : fit; }
        if (fit.length >= 1 && new Set(fit.map(q => q.r.map(r => r.w + 'x' + r.h).join())).size === 1) { regs = fit[0].r; how = 'tp'; const L = fit[0].line;
          // the line only where it is inside the shape
          if (L[0] === L[2]) { const js = arKeys(c.cells).filter(([i]) => i === L[0]).map(k => k[1]); c.split = [L[0], Math.min(...js), L[0], Math.max(...js) + 1]; } else { const is = arKeys(c.cells).filter(([, j]) => j === L[1]).map(k => k[0]); c.split = [Math.min(...is), L[1], Math.max(...is) + 1, L[1]]; } }
      }
    }
    // names of the parts
    if (regs) { regs.forEach(r => { const nm = M ? M.names.find(q => q.x >= r.i0 && q.x <= r.i0 + r.w && q.y >= r.j0 && q.y <= r.j0 + r.h) : null; r.name = nm ? nm.s : ''; });
      if (regs.some(r => !r.name)) { if (regs.some(r => r.name)) return null; const o = regs.slice().sort((a, b) => a.j0 - b.j0 || a.i0 - b.i0); o[0].name = 'A'; o[1].name = 'B'; }
      regs.sort((a, b) => a.name.localeCompare(b.name)); c.regions = regs; }
    if (M && M.names.length && !regs) return null;
    // labels on the sides
    const labs = labsOf(c, 0); if (labs === null) return null;
    const lab = labs.filter(l => !l.sym), qlab = labs.filter(l => l.sym);
    const noGrid = !(M && M.grid) && !(M && !M.labels.length);   // a shape with side lengths and no squares drawn
    // the length of one side of a part: given (a label on that very side), or found from 2 labels (difference or sum), or counted on the grid
    const spanOf = (ax, lo, hi, cc) => { const g = lab.find(l => l.ax === ax && l.lo === lo && l.hi === hi && (cc == null || cc.includes(l.c))); if (g) return { v: g.v, given: true };
      for (const p of lab) for (const q of lab) { if (p === q || p.ax !== ax || q.ax !== ax) continue;
        if (p.lo <= lo && p.hi >= hi && ((q.lo === p.lo && q.hi === lo && hi === p.hi) || (q.lo === hi && q.hi === p.hi && lo === p.lo))) return { v: p.v - q.v, from: `${p.v} − ${q.v}`, p, q };
        if (p.lo === lo && q.hi === hi && p.hi === q.lo && p.v + q.v === hi - lo) return { v: p.v + q.v, from: `${p.v} + ${q.v}`, p, q }; }
      return null; };
    const dimOf = (r, ax) => { const lo = ax === 'h' ? r.i0 : r.j0, hi = lo + (ax === 'h' ? r.w : r.h), cc = ax === 'h' ? [r.j0, r.j0 + r.h] : [r.i0, r.i0 + r.w];
      const s = spanOf(ax, lo, hi, cc); if (s) { if (s.v !== hi - lo) return null; return s; }
      if (M && (M.grid || !M.labels.length) && !LU) return { v: hi - lo, count: true };
      return null; };
    // a "?" side asked: found from the labels (a rectilinear step)
    if (qlab.length > 1) return null;
    let askQ = null;
    if (qlab.length) { const q = qlab[0], s = spanOf(q.ax, q.lo, q.hi, null); if (!s || !s.from || s.v !== q.hi - q.lo) return null; askQ = { q, s }; if (!/missing length/i.test(t)) return null; }
    const unitL = v => LU ? `${v} ${LU === 'units' ? 'units' : v === 1 ? peOne(LU) : LU}` : String(v);
    const tileLine = (h, w, nm) => `${nm ? `Make ${nm} with square tiles: ` : 'Make '}${rowsOf(h, w)}${nm ? '' : ' square tiles'}.`;
    const factLine = (r, lead) => { const w = dimOf(r, 'h'), h = dimOf(r, 'v'); if (!w || !h) return null; if (!timesOK(w.v, h.v)) return null;
      const wt = w.from ? '☐' : String(w.v), ht = h.from ? '☐' : String(h.v); const fo = factOrd(w.v, h.v), fx = fo && !w.from && !h.from ? `${fo[0]} × ${fo[1]}` : (fo && fo[0] === h.v && !h.from && !w.from) ? `${ht} × ${wt}` : gn === 3 && !LU ? `${ht} × ${wt}` : `${wt} × ${ht}`;
      return { text: `${lead}${rowsOf(ht, wt).replace(/^1 rows/, '1 row')}: ${fx} = ${BXA}.`, w, h }; };
    // ---- a whole rectangle
    if (full && !c.regions && !cutW) {
      if (askQ) return null;
      const w = bx.w, h = bx.h; if (!timesOK(w, h)) return null;
      const wl = lab.find(l => l.ax === 'h' && l.hi - l.lo === w), hl = lab.find(l => l.ax === 'v' && l.hi - l.lo === h);
      const sideLabs = M ? labs : rectW ? (rectW.sq ? [{ ax: 'h', c: 0, lo: 0, hi: w, text: lw(w), out: -1 }, { ax: 'v', c: 0, lo: 0, hi: h, text: lw(h), out: -1 }] : [{ ax: 'h', c: 0, lo: 0, hi: w, text: lw(w), out: -1 }, { ax: 'v', c: 0, lo: 0, hi: h, text: lw(h), out: -1 }]) : [];
      const sqW = w === h && ((rectW && rectW.sq) || /\bA square\b/i.test(t));   // a square: one side label is enough
      if (M && LU && !(wl && hl) && !(sqW && (wl || hl))) return null;
      const grid = M ? (M.grid || !M.labels.length) : !LU && !rectW;
      const askRows = /rows of squares|rows\. ×|rows of ☐/.test(t) && !rowsW;
      // many tiles: grid paper, as the cards do
      const make = w * h > 50 ? [{ text: `Use grid paper. Draw ${rowsOf(h, w)} squares.${tileNote.replace('tile', 'square')}`, pic: () => arPic([c], { inner: true }) }, { text: `Count the squares, one row at a time.` }]
        : [{ text: askRows ? `Cover the rectangle with square tiles, one row at a time.` : `${tileLine(h, w)}${tileNote}`, pic: () => arTiles(h, w) }, { text: `Count the tiles, one row at a time.` }];
      const see = [];
      const drawTx = sideLabs.length ? (sqW ? `Draw the square. Write ${lw(w)} on the sides.` : `Draw the rectangle. Write ${lw(w)} and ${lw(h)} on the sides.`) : `Look at the rectangle on the grid.`;
      // "Count the rows. Count the squares in one row.": a ? for the rows (the side) and one for the squares in a row (the top)
      const qLabs = sideLabs.length ? sideLabs : [{ ax: 'h', c: 0, lo: 0, hi: w, text: '?', box: true, out: -1 }, { ax: 'v', c: 0, lo: 0, hi: h, text: '?', box: true, out: -1 }];
      const pic1 = () => arPic([c], { grid: grid && !!M, inner: true, labs: askRows ? qLabs : sideLabs });
      if (askRows) see.push({ text: `${drawTx} Count the rows. Count the squares in one row.`, pic: pic1 });
      else see.push({ text: `${drawTx} ${sideLabs.length && !grid ? 'Draw the squares inside: ' : 'It has '}${rowsOf(h, w)} squares.`, pic: () => arPic([c], { grid: grid && !!M, inner: true, labs: sideLabs }) });
      if (useTimes) see.push({ text: `${rowsOf(h, w)} squares: ${fact(w, h)} = ${BXA}. Count in ${w}s on the number line, one jump for each row.`, pic: () => arJumps(h, w),
        q: { text: `${rowsOf(h, w)} squares: ${fact(w, h)} = ${BXA}. Count in ${w}s, one jump for each row.`, pic: () => arJumps(h, w, { rect: { w, h, lw: LU ? lw(w) : String(w), lh: LU ? lw(h) : String(h) } }) } });
      else see.push({ text: h === 1 ? `Count the squares: ${BXA}.` : `Count in ${w}s, one row at a time. Write the total at the end of each row: ${Array.from({ length: h - 1 }, (_, k) => (k + 1) * w).join(', ')}, ${BXA}.`, pic: () => arPic([c], { grid: grid && !!M, inner: true, rows: 'run', labs: sideLabs }) });
      if (wantP) {
        if (!LU || !/area and the perimeter|find the perimeter/i.test(t)) return null;
        // the given sides where the card (or the first picture) has them: top 0, right 1, bottom 2, left 3
        const given = new Set(sideLabs.map(l => l.ax === 'h' ? (l.c === 0 ? 0 : 2) : (l.c === 0 ? 3 : 1)));
        if (given.size === 1 && sqW) given.add([...given][0] % 2 ? 0 : 3);
        if (![0, 2].some(i => given.has(i)) || ![1, 3].some(i => given.has(i))) { given.clear(); given.add(0); given.add(1); }
        const abbr = ({ inches: 'in', feet: 'ft' })[LU], ulab = abbr && new RegExp(`\\d\\s*${abbr}\\b`).test(t + ' ' + (card.tp || '')) ? abbr : LU;
        const V = [[0, 0], [w, 0], [w, h], [0, h]], gR = { V, sides: V.map((p, i) => ({ a: p, b: V[(i + 1) % 4], v: i % 2 ? h : w, how: given.has(i) ? 'lab' : 'opp', marks: 0, ax: i % 2 ? 'v' : 'h' })), rect: true, ulab };
        const pt = /(\d+) \+ (\d+) \+ \1 \+ \2/.exec(tp), ps = pt && [+pt[1], +pt[2]].sort().join() === [w, h].sort().join() ? `${pt[1]} + ${pt[2]} + ${pt[1]} + ${pt[2]}` : `${w} + ${h} + ${w} + ${h}`;
        const sq4 = w === h && new RegExp(`4 × ${w}\\b`).test(tp);
        make.push({ text: `Lay a string along the edge of the ${w === h ? 'square' : 'rectangle'}, all the way around. That is the perimeter.` });
        see.push({ text: sq4 ? `Now the perimeter. 4 sides of ${unitL(w)}: 4 × ${w} = ☐ ${LU}.` : `Now the perimeter. Start at the dot. Tick each side as you add it: ${ps} = ☐ ${LU}.`, pic: () => peShape(gR, { show: 'all', done: sq4 ? 0 : 4, start: !sq4 }) });
      }
      return out(wantP ? 'rect-perimeter' : 'rect', make, see);
    }
    if (wantP) return null;
    // ---- whole rectangle take away the cut-out
    if (how === 'cut' || cutW) {
      if (askQ) return null;
      let whole, cr, cc;
      if (cutW) { if (M) return null; const W0 = c, Wd = bx.w, Hd = bx.h; const cw = cutW.a, ch = cutW.b; if (!(cw < Wd && ch < Hd) || !timesOK(Wd, Hd) || !timesOK(cw, ch)) return null;
        const ci0 = cutW.corner ? Wd - cw : Math.floor((Wd - cw) / 2), cj0 = cutW.corner ? 0 : Math.floor((Hd - ch) / 2); cr = { i0: ci0, j0: cj0, w: cw, h: ch };
        const cs = new Set([...W0.cells].filter(k => { const [i, j] = k.split(',').map(Number); return !(i >= ci0 && i < ci0 + cw && j >= cj0 && j < cj0 + ch); })); cc = { cells: cs, halves: [], fill: {}, cut: cr };
        whole = { w: { v: Wd, given: true }, h: { v: Hd, given: true } }; cr.dw = { v: cw, given: true }; cr.dh = { v: ch, given: true }; }
      else { cr = cut; cc = Object.assign({}, c, { cut: cr });
        const ww = spanOf('h', bx.i0, bx.i0 + bx.w, null), wh = spanOf('v', bx.j0, bx.j0 + bx.h, null); if (!ww || !wh || ww.v !== bx.w || wh.v !== bx.h) return null; whole = { w: ww, h: wh };
        cr.dw = spanOf('h', cr.i0, cr.i0 + cr.w, null); cr.dh = spanOf('v', cr.j0, cr.j0 + cr.h, null); if (!cr.dw || !cr.dh || cr.dw.v !== cr.w || cr.dh.v !== cr.h) return null; }
      const W = whole.w.v, H = whole.h.v; if (!timesOK(W, H) || !timesOK(cr.w, cr.h)) return null;
      const noun = cutW ? cutW.noun : 'the cut-out', Noun = noun.replace(/^the /, ''); const NN = Noun.charAt(0).toUpperCase() + Noun.slice(1);
      const wholeC = rectComp(bx.w, bx.h); wholeC.cells = new Set([...rectComp(bx.w, bx.h).cells].map(k => { const [i, j] = k.split(',').map(Number); return (i + bx.i0) + ',' + (j + bx.j0); }));
      // from the words: the whole rectangle's sides, and the sides of the cut-out (on the shape's side of them)
      const plabs = M ? labs : [{ ax: 'h', c: 0, lo: 0, hi: W, text: lw(W), out: -1 }, { ax: 'v', c: 0, lo: 0, hi: H, text: lw(H), out: -1 },
        cutW.corner ? { ax: 'h', c: cr.j0 + cr.h, lo: cr.i0, hi: cr.i0 + cr.w, text: lw(cr.w), out: 1 } : { ax: 'h', c: cr.j0, lo: cr.i0, hi: cr.i0 + cr.w, text: lw(cr.w), out: -1 },
        { ax: 'v', c: cr.i0, lo: cr.j0, hi: cr.j0 + cr.h, text: lw(cr.h), out: -1 }];
      const make = W * H > 50 ? [{ text: `Use grid paper. Draw the whole rectangle: ${rowsOf(H, W)} squares.${tileNote.replace('tile', 'square')}`, pic: () => arPic([wholeC], { inner: true }) },
        { text: `Cross out the squares in ${noun}: ${rowsOf(cr.h, cr.w)}. Count the squares that are left.` }]
        : [{ text: `Make the whole rectangle with square tiles: ${rowsOf(H, W)}.${tileNote}`, pic: () => arTiles(H, W) },
        { text: `Take away the tiles in ${noun}: ${rowsOf(cr.h, cr.w)}. Count the tiles that are left.` }];
      const see = [{ text: `Draw the whole rectangle, ${lw(W)} by ${lw(H)}. Mark ${noun}.`, pic: () => arPic([cc], { labs: plabs, inner: false }) }];
      [cr.dw, cr.dh].forEach((d, k) => { if (d.from) see.push({ text: `Find the ${k ? 'height' : 'width'} of ${noun}: ${d.from} = ☐${LU ? ' ' + LU : ''}.`, pic: () => arPic([cc], { labs: plabs.concat([k ? { ax: 'v', c: cr.i0 + cr.w, lo: cr.j0, hi: cr.j0 + cr.h, text: '?', box: true, out: 1 } : { ax: 'h', c: cr.j0 + cr.h, lo: cr.i0, hi: cr.i0 + cr.w, text: '?', box: true, out: 1 }]), inner: false }) }); });
      const fW = factOrd(W, H), fC = factOrd(cr.w, cr.h);
      see.push({ text: `The whole rectangle: ${rowsOf(H, W)}: ${fW ? fW.join(' × ') : `${W} × ${H}`} = ${BXA}.`, pic: () => arJumps(H, W) });
      see.push({ text: `${NN}: ${rowsOf(cr.dh.from ? '☐' : cr.h, cr.dw.from ? '☐' : cr.w)}: ${cr.dw.from || cr.dh.from ? '☐ × ☐' : fC ? fC.join(' × ') : `${cr.w} × ${cr.h}`} = ${BXA}.`, pic: () => arPic([cc], { labs: plabs, inner: false }) });
      see.push({ text: `Take ${noun} away: ☐ − ☐ = ${BXA}.`, pic: () => arPic([cc], { labs: plabs, inner: false, cross: true }) });
      if (quick) return null;
      return { type: 'area-rectangles', kind: 'cut', make, see, full: true };
    }
    // ---- 2 rectangles: A + B
    if (c.regions) {
      const [ra, rb] = c.regions; const fa = factLine(ra, `${ra.name}: `), fb = factLine(rb, `${rb.name}: `); if (!fa || !fb) return null;
      // a missing length: lay the 2 sides in tiles first, so the tiles find it (the shape is not covered yet)
      const sideNm = (l, o) => l.ax === 'h' ? (l.c > o.c ? 'bottom' : 'top') : (l.c > o.c ? 'right' : 'left');
      const nT = ra.w * ra.h + rb.w * rb.h;
      const make = askQ && /−/.test(askQ.s.from) ? [{ text: `Lay ${askQ.s.p.v} tiles along the ${sideNm(askQ.s.p, askQ.s.q)} side. Lay ${askQ.s.q.v} tiles along the ${sideNm(askQ.s.q, askQ.s.p)} side. How many more are on the ${sideNm(askQ.s.p, askQ.s.q)}?`, pic: () => arTiles2(askQ.s.p.v, askQ.s.q.v) },
          { text: `Now cover the shape: ${ra.name}, then ${rb.name}.${tileNote} Count the tiles in ${ra.name}, then in ${rb.name}. Add.` }]
        : nT > 50 ? [{ text: `Use grid paper. Draw ${ra.name}: ${rowsOf(ra.h, ra.w)} squares. Draw ${rb.name}: ${rowsOf(rb.h, rb.w)} squares.${tileNote.replace('tile', 'square')}`, pic: () => arPic([c], { inner: true }) }, { text: `Count the squares in ${ra.name}, then in ${rb.name}. Add.` }]
        : [{ text: `${tileLine(ra.h, ra.w, ra.name)} Make ${rb.name}: ${rowsOf(rb.h, rb.w)}.${tileNote}`, pic: () => arPic([c], { tiles: true }) },
        { text: `Push ${ra.name} and ${rb.name} together to make the shape. Count the tiles in ${ra.name}, then in ${rb.name}. Add.` }];
      const lead = how === 'line' ? `The red line splits it into 2 rectangles, ${ra.name} and ${rb.name}.` : how === 'color' ? `The 2 colors are 2 rectangles, ${ra.name} and ${rb.name}.` : `Draw a line to split it into 2 rectangles, ${ra.name} and ${rb.name}.`;
      // with a missing length, no squares inside until it is found (they would show it)
      const see = [{ text: `Draw the shape. ${lead}`, pic: () => arPic([c], { labs, grid: M && M.grid, inner: !askQ }) }];
      const found = []; [fa, fb].forEach(f => [f.w, f.h].forEach(d => { if (d.from && !found.includes(d.from)) found.push(d.from); }));
      if (askQ && !found.includes(askQ.s.from)) found.unshift(askQ.s.from);
      found.forEach(fr => { const sameAsQ = askQ && askQ.s.from === fr; see.push({ text: `${sameAsQ ? 'Find the missing length' : 'Find the missing side'}: ${fr} = ☐${LU ? ' ' + LU : ''}.`, pic: () => arPic([c], { labs, inner: !askQ }) }); });
      see.push({ text: fa.text, pic: () => fa.w.from || fa.h.from ? arPic([c], { labs, inner: true }) : arJumps(fa.h.v, fa.w.v) });
      see.push({ text: fb.text, pic: () => fb.w.from || fb.h.from ? arPic([c], { labs, inner: true }) : arJumps(fb.h.v, fb.w.v) });
      see.push({ text: `Add the 2 areas: ☐ + ☐ = ${BXA}.`, pic: () => arPic([c], { labs, inner: true }) });
      if (quick) return null;
      return { type: 'area-rectangles', kind: 'split', make, see, full: true };
    }
    // ---- count the squares (a shape on a grid), with half squares
    if (!M || !(M.grid || !M.labels.length) || labs.length) return null;
    const rows = {}; arKeys(c.cells).forEach(([i, j]) => { rows[j] = (rows[j] || 0) + 1; }); const rs = Object.keys(rows).sort((x, y) => x - y).map(j => rows[j]);
    const nh = c.halves.length;
    if (nh) {
      if (nh % 2 || !/half squares?/i.test(t)) return null;
      const make = [{ text: `Cover the shape with square tiles. Cut a tile in half for each half square.`, pic: () => arPic([c], { tiles: true, grid: M.grid }) }, { text: `Put 2 halves together to make 1 whole tile. Count the tiles.` }];
      const see = [{ text: rs.length > 1 ? `Count the whole squares in each row: ${rs.join(' + ')} = ☐.` : `Count the whole squares: ☐.`, pic: () => arPic([c], { grid: M.grid, rows: 'count' }) },
        { text: `Count the half squares: ☐. 2 half squares make 1 whole square. Pair them up: ☐ whole squares.`, pic: () => arPic([c], { grid: M.grid, halfCol: '#FFE08A' }) },
        { text: `Add the whole squares and the pairs: ☐ + ☐ = ${BXA}.` }];
      if (quick) return null;
      return { type: 'area-rectangles', kind: 'halves', make, see, full: true };
    }
    if (c.regions) return null;
    if (!/find the area|count the squares|how many squares|area of the (?:shaded )?shape|the area is|write the area/i.test(t)) return null;
    const make = [{ text: `Cover the shape with square tiles. No gaps, no overlaps.`, pic: () => arPic([c], { tiles: true, grid: M.grid }) }, { text: `Move each tile off as you count it. Count the tiles.` }];
    const see = [{ text: `Count the squares in each row. Write the number at the end of the row.`, pic: () => arPic([c], { grid: M.grid, rows: 'empty' }) },
      { text: rs.length > 1 ? `Add the rows: ${rs.join(' + ')} = ${BXA}.` : `Count the squares: ${BXA}.`, pic: () => arPic([c], { grid: M.grid, rows: 'count' }),
        q: { text: rs.length > 1 ? `Count the squares in each row. Add the rows: ${rs.join(' + ')} = ${BXA}.` : `Count the squares: ${BXA}.`, pic: () => arPic([c], { grid: M.grid, rows: 'count' }) } }];
    return out('count', make, see);
  } });

  /* ---------------------------------------------------------------- decimal-place-value: tenths, hundredths, thousandths (G3-G5)
     Read a decimal from the card's own place value counters or digit chart ("Write the number.", "Complete the sentences. There are
     ones and tenths."), make one from its parts ("3 ones, 0 tenths, 4 hundredths", "Write 7 tenths as a decimal.", "5 + 0.3 + 0.008 ="),
     draw it ("Draw counters to show 3.2.", "Write 7.08 in the chart."), partition it ("Partition 8.75 into 3 parts.", "Write 4.62 in
     expanded form.", the card's part-whole models and equations, flexibly: "0.73 = 0.6 + [ ]"), the value of a digit ("Write the value of
     the 3 in 6.31."), the digit in a place, a number with a digit in a place, unit facts ("1 tenth = hundredths", "Write 7 tenths as
     hundredths", "How many hundredths are in 0.73?", "Write 26 hundredths as tenths and hundredths"), number words and expanded form
     with fractions (G5).
     Make it: place value counters (10, 1, 0.1, 0.01, 0.001, labeled) on a Tens Ones . Tenths Hundredths Thousandths chart (G3 too, as the
     cards do); a hundred square (or tenths bars) where the card's own Make it shades one. See it: the place value chart with the digits,
     the decimal point lined up after the ones, gold 0 placeholders, then the expanded form or part-whole model with empty boxes.
     No step or picture gives the answer: the number asked for, a missing part, a digit's value or the words are never printed.
     Left out: claims (Tiny, true or false, explain), comparing and ordering (compare-multi-digit), rounding, number lines, fractions to
     decimals, money and measures, digit cards, "a number between", sequences, adding and subtracting. */
  const DPV_FULL = { 1: 'Tens', 0: 'Ones', '-1': 'Tenths', '-2': 'Hundredths', '-3': 'Thousandths' };
  const DPV_BG = { 1: '#FFF6DA', 0: '#f8cfca', '-1': '#fadbe8', '-2': '#e4ddf0', '-3': '#d2ecef' };   // the cards' heading colors
  // the cards' counter colors (10 gold, 1 red, 0.1 pink, 0.01 purple, 0.001 light teal), their label colors, and heading text colors
  const DPV_COL = { 1: '#f2b705', 0: '#e04a3a', '-1': '#e86fa6', '-2': '#7d5ba6', '-3': '#d2ecef' }, DPV_LAB = { 1: '#222', 0: '#fff', '-1': '#fff', '-2': '#fff', '-3': '#222' };
  const DPV_HC = { 1: '#8A6300', 0: '#C62828', '-1': '#C2185B', '-2': '#5E3F8A', '-3': '#00727F' };
  const DPV_HD = { Tens: 1, Ones: 0, Tenths: -1, Hundredths: -2, Thousandths: -3, Tth: -1, Hth: -2, Thth: -3, T: 1, O: 0, t: -1, h: -2, th: -3 };
  const DPV_KN = { ten: 1, one: 0, whole: 0, tenth: -1, hundredth: -2, thousandth: -3 };
  const dpvNm = (k, n) => P10_W[k][n === 1 ? 0 : 1];
  const dpvList = a => a.length > 1 ? `${a.slice(0, -1).join(', ')} and ${a[a.length - 1]}` : a[0] || '';
  const DPV_NUM = '(\\d{1,2}(?:\\.\\d{1,3})?|0?\\.\\d{1,3})';
  // a number 0.001 to 99.999 as written: {s, d, hi, lo, m (in thousandths)}
  function dpvN(s) {
    s = String(s).trim(); if (/^\.\d/.test(s)) return null; if (!/^\d{1,2}(?:\.\d{1,3})?$/.test(s) || /^0\d/.test(s)) return null;
    const [i, f = ''] = s.split('.'); const d = p10Dig(s), hi = i.length - 1, lo = -f.length;
    const m = +i * 1000 + (f ? +f.padEnd(3, '0') : 0); if (!m) return null;
    return { s, d, hi, lo, m, dec: !!f };
  }
  // thousandths m as a decimal string (no trailing zeros)
  const dpvS = m => { const i = Math.floor(m / 1000), f = String(m % 1000).padStart(3, '0').replace(/0+$/, ''); return f ? `${i}.${f}` : String(i); };
  // the counts by place of a value in thousandths: {k: digit}
  const dpvCnt = m => { const c = {}; for (let k = 1; k >= -3; k--) { const p = 10 ** (k + 3); c[k] = Math.floor(m / p) % 10; } return c; };
  // counts in words: "3 ones and 4 hundredths" (o.ctr: "3 one counters and 4 hundredth counters"; zeros left out unless o.zeros)
  const dpvSay = (c, o) => { o = o || {}; return dpvList(Object.keys(c).map(Number).filter(k => c[k] || o.zeros).sort((a, b) => b - a).map(k => o.ctr ? `${c[k]} ${P10_W[k][0]} counter${c[k] === 1 ? '' : 's'}` : `${c[k]} ${dpvNm(k, c[k])}`)); };
  // a digit's value in words of the steps: how to write it (never the value itself)
  const dpvHow = k => k >= 1 ? 'Write its value: the digit, then a 0 for the ones.' : k === 0 ? 'Write its value: just the digit.' : k === -1 ? 'Write its value: 0, the decimal point, then the digit.' : k === -2 ? 'Write its value: 0, the decimal point, a 0 for the tenths, then the digit.' : 'Write its value: 0, the decimal point, a 0 for the tenths and a 0 for the hundredths, then the digit.';
  // how to write the value of a digit after the point, in short steps (lo: the number's last place)
  const dpvAfter = lo => lo >= -1 ? ['For the tenths digit, write 0, the decimal point, then the digit.'] : ['For a digit after the point, write 0 and the decimal point.', 'Then write a 0 for each empty place, then the digit.'];
  const dpvPlaces = (hi, lo) => { const a = []; for (let k = hi; k >= lo; k--) a.push(k); return a; };
  // the place value chart: cells {k: text | '' (empty box) | null}; decimal point between the ones and the tenths at digit mid-height;
  // o.ring k (gold), o.gold {k} (a 0 written in gold), o.top text over it, o.heads {k: text} over the headings
  function dpvChart(hi, lo, cells, o) {
    o = o || {}; hi = Math.max(hi, 0); lo = Math.min(lo, -1);
    const nc = hi - lo + 1, CW = nc <= 3 ? 140 : nc === 4 ? 128 : 112, X0 = 20, hh = o.heads ? 34 : 0, ty = o.top ? 44 : 0, Y0 = 10 + ty + hh, W = X0 * 2 + nc * CW, xk = k => X0 + (hi - k) * CW;
    let s = '';
    if (o.top) s += txt(W / 2, 30, o.top, { size: 28 });
    for (let k = hi; k >= lo; k--) { const x = xk(k), v = cells[k], nm = DPV_FULL[k];
      if (o.heads && o.heads[k]) s += txt(x + CW / 2, Y0 - 18, o.heads[k], { size: 18, w: 700, fill: '#6E4300' });
      s += `<rect x="${x}" y="${Y0}" width="${CW}" height="38" fill="${DPV_BG[k]}" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, Y0 + 20, nm, { size: nm.length > 9 && CW < 130 ? 15 : nm.length > 9 ? 17 : 19, fill: DPV_HC[k] });
      s += `<rect x="${x}" y="${Y0 + 38}" width="${CW}" height="82" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      if (v === '') s += `<rect x="${x + CW / 2 - 28}" y="${Y0 + 55}" width="56" height="48" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`;
      else if (v != null) s += txt(x + CW / 2, Y0 + 80, v, { size: String(v).length > 2 ? 30 : 42, w: 800, fill: o.gold && o.gold[k] ? GOLD : INK }); }
    if (o.ring != null) s += `<rect x="${xk(o.ring) + 3}" y="${Y0 + 2}" width="${CW - 6}" height="116" rx="14" fill="none" stroke="${GOLD}" stroke-width="5"/>`;
    (o.circ || []).forEach(k => { s += `<circle cx="${xk(k) + CW / 2}" cy="${Y0 + 79}" r="30" fill="none" stroke="${GOLD}" stroke-width="4"/>`; });
    s += `<circle cx="${xk(0) + CW}" cy="${Y0 + 79}" r="8" fill="${INK}"/>`;   // the decimal point, on top of the ring
    return svg(W, Y0 + 130, s);
  }
  // place value counters on the chart: cnt {k: n}; up to 9 in a column 3 to a row; more in groups of 10 (two rows of 5, a gap between
  // groups), so the counters stay big; the cards' colors; labels 11 px or more; the decimal point on the bottom line between the ones and
  // the tenths, as the cards draw it. o.ringRows {k: r}: the first r groups of 10 ringed (dashed gold) with an arrow to the next column;
  // o.gone {k: m}: the last m crossed out
  function dpvCounters(hi, lo, cnt, o) {
    o = o || {}; hi = Math.max(hi, 0); lo = Math.min(lo, -1);
    const ks = dpvPlaces(hi, lo), many = k => (cnt[k] || 0) > 9, nc = ks.length, GG = 12;
    const per = k => many(k) ? 5 : 3, R = k => nc >= 5 && !many(k) ? 16 : 17, G = k => 2 * R(k) + (many(k) ? 4 : 6);
    const rowW = k => per(k) * G(k);
    const pos = (k, j) => many(k) ? { row: Math.floor(j / 10) * 2 + Math.floor(j % 10 / 5), col: j % 5, grp: Math.floor(j / 10) } : { row: Math.floor(j / 3), col: j % 3, grp: 0 };
    const cyOf = (k, p) => 8 + R(k) + p.row * G(k) + p.grp * GG;   // from the top of the body
    const cw = {}; ks.forEach(k => { cw[k] = Math.max(nc >= 5 ? 106 : 124, rowW(k) + 22); });
    const xs = {}; { let x = 20; ks.forEach(k => { xs[k] = x; x += cw[k]; }); }
    const bodyH = Math.max(70, ...ks.map(k => (cnt[k] || 0) ? cyOf(k, pos(k, cnt[k] - 1)) + R(k) + 10 : 0)), head = 38, Y0 = 10, W = xs[lo] + cw[lo] + 20, H = Y0 + head + bodyH + 12;
    let s = '';
    ks.forEach(k => { const x = xs[k], CW = cw[k], n = cnt[k] || 0, nm = DPV_FULL[k];
      s += `<rect x="${x}" y="${Y0}" width="${CW}" height="${head}" fill="${DPV_BG[k]}" stroke="${INK}" stroke-width="2"/>` + txt(x + CW / 2, Y0 + 20, nm, { size: nm.length > 9 && CW < 130 ? 15 : nm.length > 9 ? 17 : 19, fill: DPV_HC[k] });
      s += `<rect x="${x}" y="${Y0 + head}" width="${CW}" height="${bodyH}" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      const lab = P10_V(k), r = R(k), g = G(k), pr = per(k), fs = lab.length <= 2 ? 14 : lab.length <= 3 ? 13 : lab.length <= 4 ? 12 : 11;
      const gone = (o.gone && o.gone[k]) || 0, left = x + CW / 2 - rowW(k) / 2;
      for (let j = 0; j < n; j++) { const p = pos(k, j), cx = left + g / 2 + p.col * g, cy = Y0 + head + cyOf(k, p);
        s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${DPV_COL[k]}" stroke="${INK}" stroke-width="1.2"/>` + txt(cx, cy + 1, lab, { size: fs, fill: DPV_LAB[k] });
        if (j >= n - gone) s += `<path d="M${cx - r} ${cy - r}L${cx + r} ${cy + r}M${cx + r} ${cy - r}L${cx - r} ${cy + r}" stroke="${GOLD}" stroke-width="4"/>`; }
      const rr = (o.ringRows && o.ringRows[k]) || 0;
      for (let q = 0; q < rr; q++) { const y1 = Y0 + head + cyOf(k, { row: 2 * q, grp: q }) - r - 4, y2 = Y0 + head + cyOf(k, { row: 2 * q + 1, grp: q }) + r + 4;
        s += `<rect x="${left - 4}" y="${y1}" width="${rowW(k) + 8}" height="${y2 - y1}" rx="${r + 2}" fill="none" stroke="${GOLD}" stroke-width="3" stroke-dasharray="7 4"/>`; }
      if (rr && xs[k + 1] != null) { const ax = left - 4, ay = Y0 + head + cyOf(k, { row: 0, grp: 0 });
        s += defs + `<path d="M${ax} ${ay}Q${(ax + xs[k + 1] + cw[k + 1] / 2) / 2} ${ay - 30} ${xs[k + 1] + cw[k + 1] / 2 + 20} ${ay}" fill="none" stroke="${GOLD}" stroke-width="3" marker-end="url(#cpaAh)"/>`; } });
    s += `<circle cx="${xs[0] + cw[0]}" cy="${Y0 + head + bodyH}" r="8" fill="${INK}"/>`;
    return svg(W, H, s);
  }
  // a hundred square (1 whole): the first c columns shaded, then q small squares of the next column; o.gold: column 0 outlined gold
  function dpvSquare(c, q, o) {
    o = o || {}; const S = 24, X0 = 20, Y0 = 16; let s = '';
    for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) { const sh = i < c || (i === c && j < q);
      s += `<rect x="${X0 + i * S}" y="${Y0 + j * S}" width="${S}" height="${S}" fill="${sh ? '#7FB2E5' : '#fff'}" stroke="#0D3C78" stroke-width="0.8"/>`; }
    s += `<rect x="${X0}" y="${Y0}" width="${10 * S}" height="${10 * S}" fill="none" stroke="${INK}" stroke-width="3"/>`;
    if (o.gold) s += `<rect x="${X0}" y="${Y0}" width="${S}" height="${10 * S}" fill="none" stroke="${GOLD}" stroke-width="4"/>`;
    if (o.ring) { const rc = Math.floor(o.ring / 10), rq = o.ring % 10, x = i => X0 + i * S, y = j => Y0 + j * S;   // ring the first o.ring hundredths
      const d = !rq ? `M${x(0)} ${y(0)}H${x(rc)}V${y(10)}H${x(0)}Z` : !rc ? `M${x(0)} ${y(0)}H${x(1)}V${y(rq)}H${x(0)}Z` : `M${x(0)} ${y(0)}H${x(rc + 1)}V${y(rq)}H${x(rc)}V${y(10)}H${x(0)}Z`;
      s += `<path d="${d}" fill="none" stroke="${GOLD}" stroke-width="5" stroke-linejoin="round"/>`; }
    s += txt(X0 + 10 * S + 16, Y0 + 5 * S, '1 whole', { size: 18, w: 700, anchor: 'start', fill: '#5F6B7A' });
    return svg(X0 + 10 * S + 110, Y0 * 2 + 10 * S, s);
  }
  // tenths bars: n bars of 10 equal parts, the first f bars shaded whole, then p parts of the next; o.gold: the first part outlined
  function dpvBars(n, f, p, o) {
    o = o || {}; const PW = 40, X0 = 20, BH = 40, gap = 14; let s = '';
    for (let b = 0; b < n; b++) { const y = 14 + b * (BH + gap);
      for (let i = 0; i < 10; i++) { const sh = b < f || (b === f && i < p); s += `<rect x="${X0 + i * PW}" y="${y}" width="${PW}" height="${BH}" fill="${sh ? '#F4A7C6' : '#fff'}" stroke="${INK}" stroke-width="1.6"/>`; }
      s += `<rect x="${X0}" y="${y}" width="${10 * PW}" height="${BH}" fill="none" stroke="${INK}" stroke-width="3"/>`;
      if (o.gold && !b) s += `<rect x="${X0}" y="${y}" width="${PW}" height="${BH}" fill="none" stroke="${GOLD}" stroke-width="4"/>`;
      s += txt(X0 + 10 * PW + 14, y + BH / 2, '1 whole', { size: 17, w: 700, anchor: 'start', fill: '#5F6B7A' }); }
    return svg(X0 + 10 * PW + 104, 14 * 2 + n * (BH + gap) - gap, s);
  }
  // take away in a chart: the whole and the known parts (cmdChart rows), a thick line under them, then an empty dashed row for what is left
  function dpvTake(ns, hi, lo) {
    const base = cmdChart(ns, hi, lo), nc = hi - lo + 1, X0 = 130, CW = Math.min(96, Math.floor(450 / nc)), head = 40, rh = ns.length > 3 ? 54 : 66, Y0 = 14;
    const y = Y0 + head - 6 + ns.length * rh, W = X0 + nc * CW + 20, H0 = +/height="([\d.]+)"/.exec(base)[1], H = y + rh + 14, xk = k => X0 + (hi - k) * CW;
    let add = `<line x1="14" y1="${y}" x2="${X0 + nc * CW}" y2="${y}" stroke="${INK}" stroke-width="5"/>` + txt(24, y - 2 - rh / 2, '−', { size: 30 });
    for (let k = hi; k >= lo; k--) add += `<rect x="${xk(k) + CW / 2 - 24}" y="${y + 9}" width="48" height="${rh - 18}" rx="6" fill="#fff" stroke="${MUTE}" stroke-width="2.2" stroke-dasharray="6 4"/>`;
    if (lo < 0) add += `<circle cx="${xk(0) + CW}" cy="${y + rh / 2 + 2}" r="8" fill="${INK}"/>`;
    return base.replace(/viewBox="0 0 [\d.]+ [\d.]+" width="([\d.]+)" height="[\d.]+"/, `viewBox="0 0 ${W} ${Math.max(H, H0)}" width="${W}" height="${Math.max(H, H0)}"`).replace(/<\/svg>$/, add + '</svg>');
  }
  // the card's own picture: place value counters (labeled 10, 1, 0.1, 0.01, 0.001; in a chart or loose), a digit chart (headings,
  // one digit or an empty column each), part-whole models, and equations with answer boxes. Positions are absolute (nested svgs).
  function dpvRead(el) {
    if (!el || !el.querySelectorAll) return null;
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return null;
    const S = svgs[0], A = (e, k) => parseFloat(e.getAttribute(k)) || 0;
    const off = e => { let x = 0, y = 0, p = e.parentElement; while (p && p !== S) { const tg = p.tagName.toLowerCase(); if (tg === 'svg') { x += A(p, 'x'); y += A(p, 'y'); }
      else if (tg === 'g') { const tr = /^\s*translate\(\s*([-\d.]+)[\s,]+([-\d.]+)\s*\)\s*$/.exec(p.getAttribute('transform') || ''); if (tr) { x += +tr[1]; y += +tr[2]; } }   // side-by-side models
      p = p.parentElement; } return [x, y]; };
    const white = e => /^(?:#fff|#ffffff|white)$/i.test(e.getAttribute('fill') || '');
    const texts = [...S.querySelectorAll('text')].map(e => { const [ox, oy] = off(e); return { s: e.textContent.replace(/\s+/g, ' ').trim(), x: A(e, 'x') + ox, y: A(e, 'y') + oy, w: white(e) }; }).filter(t => t.s);
    const circles = [...S.querySelectorAll('circle')].map(e => { const [ox, oy] = off(e); return { x: A(e, 'cx') + ox, y: A(e, 'cy') + oy, r: A(e, 'r'), dot: /^(?:#222|#222222|#000|black)$/i.test(e.getAttribute('fill') || '') }; }).filter(c => !(c.dot && c.r < 28));   // dark dots: the card's decimal point
    const rects = [...S.querySelectorAll('rect')].map(e => { const [ox, oy] = off(e); return { x: A(e, 'x') + ox, y: A(e, 'y') + oy, w: A(e, 'width'), h: A(e, 'height'), rx: A(e, 'rx'), fill: (e.getAttribute('fill') || '').toLowerCase(), stroke: (e.getAttribute('stroke') || '').toLowerCase() }; });
    if (S.querySelectorAll('polygon, polyline, path, image, ellipse').length) return null;
    const out = { counters: null, digits: null, pws: [], eqs: [], heads: null, loose: false, extra: [] };
    // part-whole models: big circles joined by lines
    const big = circles.filter(c => c.r >= 28), small = circles.filter(c => c.r < 28 && c.r >= 10);   // r < 10: the card's own decimal point dots
    if (big.length) {
      const lines = [...S.querySelectorAll('line')].map(e => { const [ox, oy] = off(e); return { x1: A(e, 'x1') + ox, y1: A(e, 'y1') + oy, x2: A(e, 'x2') + ox, y2: A(e, 'y2') + oy }; });
      const at = c => { const t = texts.find(q => Math.abs(q.x - c.x) < c.r && Math.abs(q.y - c.y) < c.r); return t ? t.s : ''; };
      const used = new Set();
      big.forEach(top => { const kids = big.filter(c => c !== top && c.y > top.y + 20 && lines.some(l => Math.hypot(l.x1 - top.x, l.y1 - top.y) <= top.r + 3 && Math.hypot(l.x2 - c.x, l.y2 - c.y) <= c.r + 3));
        if (kids.length >= 2) { kids.sort((a, b) => a.x - b.x); out.pws.push({ whole: at(top), parts: kids.map(at), x: top.x }); [top].concat(kids).forEach(c => used.add(c)); } });
      if (used.size !== big.length) return null;
      out.pws.sort((a, b) => a.x - b.x);
    }
    const inBig = t => big.some(c => Math.abs(t.x - c.x) < c.r && Math.abs(t.y - c.y) < c.r);
    // headings
    const hd = texts.filter(t => DPV_HD[t.s] != null && !t.w).sort((a, b) => a.x - b.x);
    // counters: small circles with a white label inside
    const labOf = c => texts.find(t => Math.abs(t.x - c.x) < c.r && Math.abs(t.y - c.y) < c.r + 4);   // white or dark label
    const KV = { 10: 1, 1: 0, '0.1': -1, '0.01': -2, '0.001': -3 };
    if (small.length) {
      const cnt = {}; for (const c of small) { const lb = labOf(c); if (!lb || KV[lb.s] == null) return null; const k = KV[lb.s]; cnt[k] = (cnt[k] || 0) + 1; }
      if (hd.length) { // each counter in the column its label says
        const colW = hd.length > 1 ? hd[1].x - hd[0].x : 150;
        for (const c of small) { const k = KV[labOf(c).s], h = hd.reduce((a, b) => Math.abs(b.x - c.x) < Math.abs(a.x - c.x) ? b : a); if (DPV_HD[h.s] !== k || Math.abs(h.x - c.x) > colW / 2 + 2) return null; } }
      else out.loose = true;
      out.counters = cnt;
    }
    if (hd.length >= 2) { const ks = hd.map(h => DPV_HD[h.s]); if (ks.some((k, i) => i && k !== ks[i - 1] - 1) || hd.some(h => Math.abs(h.y - hd[0].y) > 3)) return null; out.heads = ks; }
    // a digit chart: single digits (not white) under the headings, at most one each
    const inSmall = t => small.some(c => Math.abs(t.x - c.x) < c.r && Math.abs(t.y - c.y) < c.r + 4);
    const loose = texts.filter(t => !t.w && DPV_HD[t.s] == null && !inBig(t) && !inSmall(t));
    if (out.heads && !small.length) {
      const colW = hd.length > 1 ? hd[1].x - hd[0].x : 150, dg = {}; let any = false;
      loose.filter(t => /^\d$/.test(t.s) && t.y > hd[0].y && t.y < hd[0].y + 140).forEach(t => { const h = hd.reduce((a, b) => Math.abs(b.x - t.x) < Math.abs(a.x - t.x) ? b : a); if (Math.abs(h.x - t.x) > colW / 2) return; const k = DPV_HD[h.s]; if (dg[k] != null) dg.bad = true; dg[k] = +t.s; any = true; });
      if (dg.bad) return null; if (any) out.digits = dg;
    }
    // equations: rows of text and white answer boxes (rx > 0), read left to right
    const boxes = rects.filter(r => r.rx > 0 && r.fill === 'white' && r.stroke === '#222' && r.w >= 40 && r.w <= 140 && r.h >= 30 && r.h <= 70);
    const eqT = loose.filter(t => !(out.digits && /^\d$/.test(t.s) && out.heads && t.y < hd[0].y + 140 && t.y > hd[0].y));
    const items = eqT.map(t => ({ x: t.x, y: t.y, s: t.s })).concat(boxes.map(b => ({ x: b.x + b.w / 2, y: b.y + b.h / 2 + 13, s: '_' })));
    const rows = []; items.sort((a, b) => a.y - b.y).forEach(it => { const r = rows.find(q => Math.abs(q.y - it.y) < 14); if (r) r.its.push(it); else rows.push({ y: it.y, its: [it] }); });
    rows.forEach(r => { const toks = r.its.sort((a, b) => a.x - b.x).map(q => q.s).join(' ').split(/\s+/); if (toks.includes('=') || toks.includes('+')) out.eqs.push(toks); else out.extra.push(toks.join(' ')); });
    return out;
  }
  // options of a choice: chips (.sch), "a) 63 b) 6.3", "0.6, 0.06, 6.00" or "x, y or z"; strings or null
  function dpvOpts(s, el) {
    const ch = el ? [...el.querySelectorAll('.sch')].map(x => x.textContent.trim().replace(/^[a-d]\)\s*/, '')).filter(Boolean) : [];
    if (ch.length >= 2) return ch;
    if (/a\)/.test(s)) { const o = s.split(/\s*[a-d]\)\s*/).slice(1).map(x => x.trim()).filter(Boolean); return o.length >= 2 ? o : null; }
    const o = s.replace(/\.$/, '').split(/,\s*|\s+or\s+/).map(x => x.trim()).filter(Boolean); return o.length >= 2 ? o : null;
  }
  // words to a whole number below 1,000 ("forty-two"), or null
  const dpvW = w => { const v = pv3FromWords(w); return v != null && v >= 1 && v < 1000 ? v : null; };
  T.push({ id: 'decimal-place-value', match(t, ctx) {
    ctx = ctx || {}; const card = ctx.card || {};
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, ''); if (!/^[345]$/.test(G)) return null;
    const gn = +G, el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null, quick = ctx.mode === 'quick';
    const tagEl = el ? el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/[“”]/g, '"').replace(/’/g, "'").replace(/\s+/g, ' ').trim();
    const cardMk = (card.make || []).join(' ');
    // two items whose words trip the reasoning filter but are plain place value: "Tiny counts 87 hundredths one by one. Exchange ...",
    // "Write the number. Why do we write a 0?" (the 0 step answers the why)
    let tinyU = null, why = false, m0;
    if ((m0 = /^[A-Z][a-z]+ counts (\d{2}) (tenths|hundredths|thousandths) one by one\. Exchange 10 \2 for 1 (one|tenth|hundredth)\. (?:ones?|tenths?|hundredths?) and (\d) \2 \1 \2 =$/.exec(t)) && +m0[1] % 10 === +m0[4]) { tinyU = m0; t = 'UNITS-UP'; }
    if (/^Write the number\. Why do we write a 0\? The number is ?\.?$/.test(t)) { why = true; t = 'Write the number. The number is .'; }
    if (/\b(?:true|false|tiny|says?|said|thinks?|writes|correct|right|wrong|explain|why|because|agree|disagree|compare|greater|greatest|less|least|smallest|largest|order|ascending|descending|round|rounds|nearest|between|riyals?|dh|dirhams?|QR|cm|kg|km|mm|mL|number line|arrow|interval|cards?|sequence|rule|term|percent|halfway|fraction|shaded|count (?:on|back|in)|circle all|all that|different|estimate|money|coins?|equal to)\b/i.test(t)) return null;
    if (/[<>÷−%]/.test(t)) return null;
    const PL = '(tenth|hundredth|thousandth|ten|one|whole)s?';
    const N0 = DPV_NUM;
    let K = null, m;
    const cS = (k, n) => dpvNm(k, n);
    // ---- expanded form with fractions: "7.462 = 7 × 1 + 4 × 1/10 + × 1/100 + × 1/1000" (and words)
    if ((m = new RegExp(`^(?:1\\. )?(?:Complete the expanded form of|Write) ${N0}(?: in expanded form with fractions)?\\.(?: (?:Then write \\1 in words|2\\. Write (?:\\1|it) in words)\\.)?(?: \\1 =)? ((?:\\d? ?× 1(?:/10{1,3})? ?\\+? ?)+)(?:\\d and thousandths)?$`).exec(t))) {
      const N = dpvN(m[1]); const words = /words/.test(t);
      const terms = m[2].trim().split('+').map(x => x.trim()); const pl = terms.map(x => { const q = /^(\d?) ?× 1(?:\/(10{1,3}))?$/.exec(x); return q ? { d: q[1], k: q[2] ? -q[2].length + 1 : 0 } : null; });
      if (N && N.hi === 0 && pl.every(Boolean) && pl.every((p, i) => p.k === -i) && pl.length === 1 - N.lo && pl.some(p => p.d === '') && pl.every(p => p.d === '' || +p.d === N.d[p.k])) K = { k: 'expfrac', N, words, given: pl };
    } else if ((m = /^(?:1\. )?Write (\d{1,2}\.\d{1,3}) in expanded form with fractions\. ((?:\d? ?× 1(?:\/10{1,3})? ?\+? ?)+)$/.exec(t))) {
      const N = dpvN(m[1]); const terms = m[2].trim().split('+').map(x => x.trim()); const pl = terms.map(x => { const q = /^(\d?) ?× 1(?:\/(10{1,3}))?$/.exec(x); return q ? { d: q[1], k: q[2] ? -q[2].length + 1 : 0 } : null; });
      if (N && N.hi === 0 && pl.every(Boolean) && pl.every((p, i) => p.k === -i) && pl.length === 1 - N.lo && pl.every(p => p.d === '' || +p.d === N.d[p.k])) K = { k: 'expfrac', N, words: false, given: pl };
    }
    const fracQ = /^Write (?:the|each) sum as a decimal\. [\d/ +=]+$|^Write \d\/10{1,3} as a decimal\.$/.test(t);
    if (!K && !fracQ && /[×/]/.test(t)) return null;
    // ---- number words
    if (!K) {
      if ((m = new RegExp(`^Write ${N0} in (?:words|word form)\\.(?: (?:tenths|hundredths|thousandths)| \\d{1,2} and (?:tenths|hundredths|thousandths))?$`).exec(t)) && dpvN(m[1]) && dpvN(m[1]).dec) K = { k: 'n2w', N: dpvN(m[1]) };
      else if ((m = new RegExp(`^Write ${N0} in word form and in expanded form\\. (?:\\d{1,2} and )?(?:tenths|hundredths|thousandths) \\1 = ([\\d.+ ]+)$`).exec(t)) && dpvN(m[1])) { K = { k: 'n2w', N: dpvN(m[1]), exp: m[2] }; }
      else if ((m = new RegExp(`^Circle the word form of ${N0}\\. ?(?:\\d+ (?:tenths|hundredths|thousandths) ?){2,4}$`).exec(t))) { const N = dpvN(m[1]); if (N && N.hi === 0 && !N.d[0] && Object.keys(N.d).filter(k => N.d[k]).length === 1) K = { k: 'n2w', N, choose: true }; }
      else if ((m = /^Write (\d{1,2}) and (\d{1,3}) (tenths|hundredths|thousandths) as a decimal\.$/.exec(t))) {   // "Write 4 and 27 hundredths as a decimal."
        const w = +m[1], f = +m[2], k = DPV_KN[m[3].replace(/s$/, '')]; if (w && f && f < 10 ** -k) K = { k: 'w2n', w, f, fw: m[2], ww: m[1], pk: k, N: dpvN(dpvS(w * 1000 + f * 10 ** (3 + k))), nums: true }; }
      else if ((m = /^Write the number: ([a-z -]+?)(?: and ([a-z -]+?))? (tenths?|hundredths?|thousandths?)\.$/.exec(t))) {
        const hasW = !!m[2], w = hasW ? dpvW(m[1]) : 0, f = dpvW(hasW ? m[2] : m[1]), k = DPV_KN[m[3].replace(/s$/, '')];
        if ((!hasW || (w && w < 100)) && f && f < 10 ** -k) { const mm = w * 1000 + f * 10 ** (3 + k); K = { k: 'w2n', w, f, fw: hasW ? m[2] : m[1], ww: hasW ? m[1] : '', pk: k, N: dpvN(dpvS(mm)) }; } }
    }
    // ---- counts: "3 ones, 0 tenths, 4 hundredths", "5 tenths and 7 thousandths", "7 tenths", "2 tens, 0 ones, 6 tenths and 13 hundredths"
    const CNT = '(\\d{1,2}) (tenth|hundredth|thousandth|ten|one)s?\\b';
    const CNTS = `(${CNT}(?:(?:,| and|, and) ${CNT})*)`;
    const counts = s => { const re = new RegExp(`^${CNT}((?:(?:,| and|, and) ${CNT})*)$`); if (!re.test(s)) return null;
      const c = {}, order = []; for (const q of s.matchAll(new RegExp(CNT, 'g'))) { const k = DPV_KN[q[2]]; if (c[k] != null) return null; c[k] = +q[1]; order.push(k); }
      if (!order.some(k => k < 0)) return null;
      const mm = Object.keys(c).reduce((a, k) => a + c[k] * 10 ** (+k + 3), 0); if (!(mm > 0 && mm < 100000)) return null;
      const bigK = Object.keys(c).map(Number).filter(k => c[k] > 9);
      return { c, order, m: mm, mixed: order.some((k, i) => i && k > order[i - 1]), big: bigK, lo: Math.min(...order), hi: Math.max(...order) }; };
    if (!K) {
      let q;
      if ((q = new RegExp(`^(?:Write the number:? |Write )?${CNTS}(?: as a decimal)?(?:\\.|,)?(?: (?:=|The number is \\.?|The number is|Write the number\\.))*$`).exec(t)) && counts(q[1])) K = { k: 'compose', items: [counts(q[1])] };
      else if ((q = new RegExp(`^Write the number: ${CNTS}\\. (\\d{2}) (tenths|hundredths|thousandths) = (tenths?|hundredths?|ones?|one) and (tenths|hundredths|thousandths) The number is \\.?$`).exec(t)) && counts(q[1])) {
        const it = counts(q[1]), kb = DPV_KN[q[q.length - 4].replace(/s$/, '')]; if (it.big.length === 1 && it.c[it.big[0]] === +q[q.length - 5] && kb === it.big[0]) K = { k: 'compose', items: [it] }; }
      else if ((q = new RegExp(`^Complete\\. ((?:${CNT}(?:(?:,| and|, and) ${CNT})* = ?)+)$`).exec(t))) { const segs = q[1].split('=').map(x => x.trim()).filter(Boolean), its = segs.map(counts); if (its.length && its.every(Boolean)) K = { k: 'compose', items: its }; }
      else if ((q = new RegExp(`^(?:Which (?:number|decimal) (?:has|is) |Which is |Circle )${CNTS}(?:\\?|:)? ?(?:Circle (?:it|one|the answer)\\.)? ?(.+)$`).exec(t)) && counts(q[1])) {
        const it = counts(q[1]), op = dpvOpts(q[q.length - 1], el);
        if (op && op.every(x => /^\d{1,2}(?:,\d{3})?(?:\.\d{1,3})?$/.test(x)) && op.filter(x => !/,/.test(x) && dpvN(x) && dpvN(x).m === it.m && x.replace(/0+$/, '') === dpvS(it.m).replace(/0+$/, '')).length === 1 && !it.big.length) K = { k: 'compose', items: [it], pick: true }; }
    }
    // ---- from the parts: "5 + 0.3 + 0.008 =", "0.5 + 0.06 + 0.008 = 0.004 + 0.3 ="
    const partsOf = e => { const ps = e.split('+').map(x => x.trim()); if (ps.length < 2) return null; const c = {}, ks = [];
      for (const p of ps) { const N = dpvN(p); if (!N) return null; const nz = Object.keys(N.d).map(Number).filter(k => N.d[k]); if (nz.length !== 1) return null; const k = nz[0]; if (c[k] != null) return null; c[k] = N.d[k]; ks.push(k); }
      if (!ks.some(k => k < 0)) return null;
      return { c, ps, m: Object.keys(c).reduce((a, k) => a + c[k] * 10 ** (+k + 3), 0), mixed: ks.some((k, i) => i && k > ks[i - 1]) }; };
    // ---- fractions with 10, 100, 1000 as a decimal: "Write the sum as a decimal. 7/10 + 3/100 + 9/1000 =", "Write 7/10 as a decimal."
    const fracDec = x => { const q = /^(\d)\/(10|100|1000)$/.exec(x); if (q) return q[1] === '0' ? null : `0.${'0'.repeat(q[2].length - 2)}${q[1]}`; return /^\d{1,2}$/.test(x) && +x ? x : null; };
    if (!K && fracQ && (m = /^Write (?:the|each) sum as a decimal\. ((?:[\d/]+(?: \+ [\d/]+)+ = ?)+)$/.exec(t))) {
      const its = m[1].split('=').map(x => x.trim()).filter(Boolean).map(e => { const ps = e.split('+').map(x => x.trim()), ds = ps.map(fracDec); if (ds.some(x => !x) || !ps.some(x => /\//.test(x))) return null; const it = partsOf(ds.join(' + ')); return it ? Object.assign(it, { ps, ds }) : null; });
      if (its.length && its.every(Boolean)) K = { k: 'fromExp', items: its, frac: true }; }
    else if (!K && fracQ && (m = /^Write (\d)\/(10|100|1000) as a decimal\.$/.exec(t)) && m[1] !== '0') { const k = -(m[2].length - 1); K = { k: 'compose', items: [{ c: { [k]: +m[1] }, order: [k], m: +m[1] * 10 ** (k + 3), mixed: false, big: [], lo: k, hi: k }], frac: `${m[1]}/${m[2]} is ${m[1]} ${dpvNm(k, +m[1])}.` }; }
    if (!K && (m = /^(?:Write the number\. |Complete\. )?((?:[\d.]+(?: \+ [\d.]+)+ = ?)+)$/.exec(t))) {
      const its = m[1].split('=').map(x => x.trim()).filter(Boolean).map(partsOf); if (its.length && its.every(Boolean)) K = { k: 'fromExp', items: its }; }
    // ---- the value of a digit, the digit in a place, a number with a digit in a place
    if (!K) {
      let D = null, NS = null, opts = null;
      if ((m = new RegExp(`^(?:What is|Write) the value of the (\\d) in ${N0}(?:\\?|\\.)(?: The value is| The \\1 is worth)?\\.?(?: (\\d.*))?$`).exec(t))) { D = m[1]; NS = m[2]; opts = m[3]; }
      else if ((m = new RegExp(`^What is the (\\d) (?:worth )?in ${N0}(?: worth)?(?:\\?|:) ?(.*)$`).exec(t))) { D = m[1]; NS = m[2]; opts = m[3]; }
      else if ((m = new RegExp(`^In ${N0}, what is the (\\d) worth\\? ?(.*)$`).exec(t))) { D = m[2]; NS = m[1]; opts = m[3]; }
      else if ((m = new RegExp(`^${N0}: the (\\d) is worth$`).exec(t))) { D = m[2]; NS = m[1]; }
      else if ((m = new RegExp(`^Write the value of the (\\d)\\. ${N0} The \\1 is worth \\.?$`).exec(t))) { D = m[1]; NS = m[2]; }
      if (D != null) { const N = dpvN(NS); if (N && N.dec) { const ks = Object.keys(N.d).filter(k => String(N.d[k]) === D).map(Number);
        const okO = !opts || (() => { const o = dpvOpts(opts.replace(/\?$/, ''), el); if (!o) return false; const want = [1, 0, -1, -2, -3].map(k => k >= 0 ? String(+D * 10 ** k) : dpvS(+D * 10 ** (k + 3))); return o.every(x => want.includes(x) || /^\d (?:ones?|tenths?|hundredths?|thousandths?|tens?)$/.test(x)); })();
        if (ks.length === 1 && D !== '0' && okO && N.hi <= 1) K = { k: 'value', items: [{ N, D: +D, at: ks[0] }], opts: !!opts }; } }
      if (!K && (m = /^Write the value of the (\d) in each number\. ((?:\d{1,2}(?:\.\d{1,3})?: ?)+)$/.exec(t))) {
        const D2 = +m[1], ns = m[2].split(':').map(x => x.trim()).filter(Boolean).map(dpvN);
        if (ns.length >= 2 && ns.every(N => N && Object.values(N.d).filter(d => d === D2).length === 1) && ns.some(N => N.dec)) K = { k: 'value', items: ns.map(N => ({ N, D: D2, at: +Object.keys(N.d).find(k => N.d[k] === D2) })) }; }
      if (!K && (m = /^Write the value of each digit in (\d{1,2}\.\d{1,3})\. ((?:The \d is worth \. ?)+)$/.exec(t))) {
        const N = dpvN(m[1]), ds = [...m[2].matchAll(/The (\d) is worth/g)].map(q => +q[1]);
        const nz = N ? dpvPlaces(N.hi, N.lo).filter(k => N.d[k]) : [];
        if (N && ds.length === nz.length && ds.every((d, i) => d === N.d[nz[i]]) && new Set(ds).size === ds.length) K = { k: 'value', items: nz.map(k => ({ N, D: N.d[k], at: k })), each: true }; }
      if (!K && ((m = new RegExp(`^(?:What is|Write) the (tens|ones|tenths|hundredths|thousandths) digit (?:in|of) ${N0}(?:\\?|\\.)$`).exec(t)) || (m = new RegExp(`^Which digit of ${N0} is in the (tens|ones|tenths|hundredths|thousandths) place\\? Circle\\. ?(\\d+)$`).exec(t)))) {
        const pk = /\d/.test(m[1]) ? m[2] : m[1], N = dpvN(/\d/.test(m[1]) ? m[1] : m[2]), k = DPV_KN[pk.replace(/s$/, '')];
        if (N && N.dec && k <= N.hi && k >= N.lo) K = { k: 'digit', N, at: k }; }
      if (!K && (m = /^Which number has (?:(\d) in the (tens|ones|tenths|hundredths|thousandths)(?: place)?|(\d) (tens|ones|tenths|hundredths|thousandths))\? Circle (?:it|the answer)\. (.+)$/.exec(t))) {
        const D3 = +(m[1] || m[3]), k = DPV_KN[(m[2] || m[4]).replace(/s$/, '')], op = dpvOpts(m[5], el), ns = op ? op.map(x => cmdNum(x)) : null;
        if (ns && ns.every(Boolean) && ns.length >= 2 && ns.length <= 5 && ns.filter(n => cmdDig(n, k) === D3 && (k >= 0 ? n.hi >= k : n.d[k] != null)).length === 1 && ns.some(n => n.dec)) K = { k: 'pickPlace', ns, D: D3, at: k }; }
    }
    // ---- unit facts: "1 tenth = hundredths", "10 hundredths = tenth", "How many hundredths make 1 tenth?", "0.6 = hundredths",
    //      "Write 7 tenths as hundredths.", "How many hundredths are in 0.73?", "Write 26 hundredths as tenths and hundredths."
    if (!K) {
      const kb = s => DPV_KN[String(s).replace(/s$/, '')];
      const down = (c, b, lab) => { const ks = Object.keys(c).map(Number).filter(k => c[k]); if (!ks.length || Math.min(...ks) < b && false) return null; if (Math.max(...ks) <= b) return null;
        const tot = ks.filter(k => k >= b).reduce((a, k) => a + c[k] * 10 ** (k - b), 0); if (tot > 999) return null; return { k: 'units', dir: 'down', c, b, lab, below: ks.some(k => k < b) }; };
      const up = (n, a, two) => n >= 10 && n <= 99 && a < 1 ? { k: 'units', dir: 'up', n, a, two } : null;
      let q, U = null;
      const PN = 'one|tenth|hundredth|thousandth|ten|whole';
      if (tinyU) { const a = kb(tinyU[2]); if (kb(tinyU[3]) === a + 1) U = Object.assign(up(+tinyU[1], a, true) || {}, { num: true }); if (!U.k) U = null; }
      else if ((q = /^Complete\. 10 counters make 1 counter to the left\. ((?:10 (?:tenths|hundredths|thousandths) = (?:one|tenth|hundredth) ?)+)$/.exec(t))) {   // three facts
        const fs = [...q[1].matchAll(/10 (\w+) = (\w+)/g)].map(x => [kb(x[1]), kb(x[2])]);
        if (fs.length >= 2 && fs.every(([a, b]) => b === a + 1)) U = Object.assign(up(10, fs[0][0]), { rest: fs.slice(1).map(x => x[0]) }); }
      else if ((q = new RegExp(`^10 (tenths|hundredths|thousandths) = (?:1 (${PN})s?, 10 (?:tenths|hundredths|ones) or 1 (${PN})s?|1 : (${PN})s?, (${PN})s? or (${PN})s?)\\?$`).exec(t))) {   // pick the place
        const a = kb(q[1]), want = P10_W[a + 1][0], op = [q[2], q[3], q[4], q[5], q[6]].filter(Boolean).map(x => x === 'whole' ? 'one' : x);
        if (op.filter(x => x === want).length === 1) U = Object.assign(up(10, a), { choose: true }); }
      else if ((q = /^10 (tenths|hundredths|thousandths): is it ([\d.]+) or ([\d.]+)\? Circle one\.(?: [\d.]+)?$/.exec(t))) {   // "10 tenths: is it 0.10 or 1?"
        const a = kb(q[1]), v = a === -1 ? '1' : P10_V(a + 1); if ([q[2], q[3]].filter(x => x === v).length === 1) U = Object.assign(up(10, a), { choose: true }); }
      else if ((q = new RegExp(`^${N0} = (\\d) ${PL} and ${PL}$`).exec(t))) {   // "0.34 = 3 tenths and hundredths"
        const N = dpvN(q[1]), k1 = kb(q[3]), b = kb(q[4]); if (N && N.dec && N.hi === 0 && !N.d[0] && N.lo === b && k1 === b + 1 && N.d[k1] === +q[2] && N.d[b]) U = { k: 'units', dir: 'same', N, b, given: k1 }; }
      else if ((q = new RegExp(`^(\\d{1,2}) ${PL} (?:=|make|makes) (?:how many )?(?:1 )?${PL}\\??(?: :.*)?$`).exec(t)) || (q = new RegExp(`^(\\d{1,2}) ${PL} = ${PL}$`).exec(t))) {
        const n = +q[1], a = kb(q[2]), b = kb(q[3]);
        if (a === b + 1 && n === 1) U = down({ [a]: 1 }, b, `1 ${dpvNm(a, 1)}`);
        else if (b === a + 1 && n === 10 && !/:/.test(t)) U = up(10, a); }
      else if ((q = new RegExp(`^How many ${PL} make (?:1|one) ${PL}\\?$`).exec(t))) { const b = kb(q[1]), a = kb(q[2]); if (a === b + 1) U = down({ [a]: 1 }, b, `1 ${dpvNm(a, 1)}`); }
      else if ((q = new RegExp(`^${N0} = ${PL}$`).exec(t))) { const N = dpvN(q[1]), b = kb(q[2]); if (N && N.dec && b < 0 && N.lo >= b) U = down(Object.assign({}, N.d), b, N.s);
        if (!U && N && N.dec && N.hi === 0 && !N.d[0] && N.lo === b && dpvPlaces(-1, b).filter(k => N.d[k]).length === 1 && N.d[b]) U = { k: 'units', dir: 'same', N, b }; }   // "0.5 = tenths"
      else if ((q = new RegExp(`^Write ${CNTS} as (tenths|hundredths|thousandths)\\.(?: (?:tenths|hundredths|thousandths))?$`).exec(t)) && counts(q[1])) { const it = counts(q[1]), b = kb(q[q.length - 1]); if (it.lo >= b && !it.big.length) U = down(it.c, b, q[1]); }
      else if ((q = new RegExp(`^(?:Write the number of (tenths|hundredths|thousandths) in ${N0}|How many (tenths|hundredths|thousandths) are (?:there )?in ${N0}\\?)(?:\\.)?(?: (?:tenths|hundredths|thousandths))?$`).exec(t))) {
        const b = kb(q[1] || q[3]), N = dpvN(q[2] || q[4]); if (N && N.dec) U = down(Object.assign({}, N.d), b, N.s); }
      else if ((q = new RegExp(`^Write (\\d{2}) (tenths|hundredths|thousandths) as (ones|tenths|hundredths) and \\2\\. ?(?:ones|tenths|hundredths) \\2$`).exec(t))) { const a = kb(q[2]); if (kb(q[3]) === a + 1) U = up(+q[1], a, true); }
      else if ((q = /^There are (\d{2}) (tenths|hundredths|thousandths)\. Exchange 10 \2 for 1 (one|tenth|hundredth)\. Complete\. There (?:are|is) (?:ones?|tenths?|hundredths?) and \2\. The number is \.?$/.exec(t))) { const a = kb(q[2]); if (kb(q[3]) === a + 1) U = Object.assign(up(+q[1], a, true) || {}, { num: true }); if (!U.k) U = null; }
      else if (/^Count the (thousandths|hundredths|tenths)\. Complete\. 10 \1 = (hundredth|tenth|one) The number is$/.test(t)) {
        const r = dpvRead(el), a = kb(t.split(' ')[2].replace(/\.$/, '')); if (r && r.counters && Object.keys(r.counters).length === 1 && r.counters[a] === 10) U = Object.assign(up(10, a), { num: true, fromPic: true }); }
      if (U) K = U;
    }
    // ---- partition, expanded form, missing parts (text, or the card's equations and part-whole models)
    let eqs = null, pw = null, readR = null, m2 = null;
    const R = () => (readR = readR || dpvRead(el) || {});
    const toks = e => { const out = []; e.trim().split(/\s+/).forEach(x => { const op = /^[+=]$/.test(x); if (op && x === '+' && (!out.length || /^[+=]$/.test(out[out.length - 1]))) out.push('_'); else if (op && x === '=' && out.length && out[out.length - 1] === '+') out.push('_'); out.push(x); }); if (/^[+=]$/.test(out[out.length - 1])) out.push('_'); return out; };   // a blank box between two signs, or at the end
    if (!K) {
      let N = null, lead = '';
      if ((m = new RegExp(`^Partition ${N0}(?: another way| into (?:2|3|4) parts| into ones, tenths(?:,)? and hundredths| into ones, tenths, hundredths and thousandths| into tenths and hundredths)?\\.(?: Complete\\.)?(?: (\\1 = [\\d.+ ]+))?$`).exec(t))) {
        N = dpvN(m[1]); if (!N || !N.dec) return null; lead = 'part';
        if (m[2]) eqs = [toks(m[2])]; else { const r = R(); if (r.eqs && r.eqs.length) eqs = r.eqs; else if (r.pws && r.pws.length) pw = r.pws; else eqs = null; }
        if (!eqs && !pw) { const nz = dpvPlaces(N.hi, N.lo).filter(k => N.d[k]); eqs = [[N.s, '='].concat(...nz.map((k, i) => i ? ['+', '_'] : ['_']))]; }
      } else if ((m = new RegExp(`^Write ${N0} in expanded form\\.(?: \\1 = ([\\d.+ ]+))?$`).exec(t))) {
        N = dpvN(m[1]); if (!N || !N.dec) return null; lead = 'exp';
        if (m[2]) eqs = [toks(`${N.s} = ${m[2]}`)]; else { const r = R(); eqs = r.eqs && r.eqs.length ? r.eqs : [[N.s, '='].concat(...dpvPlaces(N.hi, N.lo).filter(k => N.d[k]).map((k, i) => i ? ['+', '_'] : ['_']))]; }
      } else if (/^(?:Complete|Find the missing numbers?)\.$/.test(t) || /^Complete (?:the|each) part-whole model\.$/.test(t) || (m2 = new RegExp(`^Partition ${N0} in 2 ways\\.$`).exec(t))) {
        const r = R();
        if (r.pws && r.pws.length && /part-whole/.test(t)) pw = r.pws; else if (r.eqs && r.eqs.length && !/part-whole/.test(t)) eqs = r.eqs; else if (r.eqs && r.eqs.length && r.pws && r.pws.length) pw = r.pws; else return null;
        if (m2 && eqs && !eqs.every(q => q[0] === m2[1])) return null;
      } else if ((m = /^(?:Complete\. )?((?:\d{1,2}(?:\.\d{1,3})? = [\d.+ ]+?)+)$/.exec(t))) {   // "36.205 = 30 + 6 + + 0.005 8.47 = 8 + +"
        const segs = m[1].split(/(?=(?:^| )\d{1,2}(?:\.\d{1,3})? =)/).map(x => x.trim()).filter(Boolean); eqs = segs.map(toks); lead = 'eq';
      } else if ((m = new RegExp(`^Partition ${N0}\\. Complete\\. (\\1 = [\\d.+ ]+)$`).exec(t))) { eqs = [toks(m[2])]; }
      else if ((m = new RegExp(`^Partition ${N0} in 2 ways\\. Complete\\. (\\1 = [\\d.+ ]+?) (\\1 = [\\d.+ ]+)$`).exec(t))) { eqs = [toks(m[2]), toks(m[3])]; }
      if (pw) { // part-whole models into equations
        eqs = pw.map(p => { if (p.parts.some(x => x && !dpvN(x)) || (p.whole && !dpvN(p.whole))) return null; return [p.whole || '_', '='].concat(...p.parts.map((x, i) => i ? ['+', x || '_'] : [x || '_'])); });
        if (eqs.some(e => !e)) return null; }
      if (eqs) {
        // each: whole = parts (a blank '_' or a number); blanks may be the whole (parts given) or parts
        const parsed = eqs.map(q => { q = q.filter(Boolean); const i = q.indexOf('='); if (i < 0 || q.lastIndexOf('=') !== i) return null;
          let L = q.slice(0, i), Rr = q.slice(i + 1); if (L.length > 1 && Rr.length === 1) { const tmp = L; L = Rr; Rr = tmp; }   // "+ 0.16 = 0.86" → 0.86 = ? + 0.16
          if (L.length !== 1 || !Rr.length || Rr.length % 2 === 0 || Rr.some((x, j) => (j % 2 ? x !== '+' : x === '+'))) return null;
          const W = L[0], ps = Rr.filter((x, j) => !(j % 2)); if (W !== '_' && !dpvN(W)) return null; if (ps.some(x => x !== '_' && !dpvN(x))) return null;
          return { W: W === '_' ? null : dpvN(W), ps: ps.map(x => x === '_' ? null : dpvN(x)), orig: q }; });
        if (parsed.some(p => !p)) return null;
        const items = parsed.map(p => {
          const blanks = p.ps.filter(x => !x).length;
          if (!p.W) { if (blanks) return null; const it = partsOf(p.ps.map(x => x.s).join(' + ')); return it ? { k: 'fromExp', it } : null; }
          const W = p.W, known = p.ps.filter(Boolean), sum = known.reduce((a, x) => a + x.m, 0); if (!blanks || !W.dec) return null;
          const canon = x => { const nz = Object.keys(x.d).map(Number).filter(k => x.d[k]); return nz.length === 1 && W.d[nz[0]] === x.d[nz[0]] ? nz[0] : null; };
          const nzW = dpvPlaces(W.hi, W.lo).filter(k => W.d[k]);
          const M = blanks === 1 && sum < W.m ? W.m - sum : null;
          if (known.every(x => canon(x) != null) && new Set(known.map(canon)).size === known.length && p.ps.length === nzW.length) return { k: 'part', W, ps: p.ps, M, orig: p.orig };
          if (M == null) return null;
          return { k: 'flex', W, ps: p.ps, M, orig: p.orig };
        });
        if (items.some(x => !x)) return null;
        if (items.every(x => x.k === 'fromExp')) K = { k: 'fromExp', items: items.map(x => x.it), pw: !!pw };
        else if (items.every(x => x.k === 'part')) K = { k: 'part', items, pw: !!pw };
        else if (items.every(x => x.k !== 'fromExp' && x.M != null)) K = { k: 'flex', items: items.map(x => Object.assign(x, { k: 'flex' })), pw: !!pw };
        else return null;
      }
    }
    // ---- draw it: "Draw counters to show 3.2.", "Write 7.08 in the chart.", "Write 1.057 in the chart. One digit in each column."
    if (!K) {
      if ((m = new RegExp(`^Draw (?:place value )?counters to show ${N0}\\.(?: (?:ones|tenths|hundredths|thousandths)(?: (?:ones|tenths|hundredths|thousandths))*)?$`).exec(t)) && dpvN(m[1]) && dpvN(m[1]).dec) K = { k: 'draw', N: dpvN(m[1]) };
      else if ((m = new RegExp(`^Write ${N0} in the (?:place value )?chart\\.(?: One digit in each column\\.)?$`).exec(t)) && dpvN(m[1]) && dpvN(m[1]).dec) K = { k: 'draw', N: dpvN(m[1]), chart: true };
      else if ((m = new RegExp(`^Write ${N0} in ((?:ones, )?tenths(?:, hundredths)? and (?:hundredths|thousandths))\\.(?: (?:ones|tenths|hundredths|thousandths))*$`).exec(t))) {   // "Write 4.27 in ones, tenths and hundredths."
        const N = dpvN(m[1]), pl = m[2].split(/, | and /).map(x => DPV_KN[x.replace(/s$/, '')]);
        if (N && N.dec && N.hi === 0 && pl.join() === dpvPlaces(pl[0], N.lo).join() && (pl[0] === 0 || !N.d[0])) K = { k: 'counts', N }; }
    }
    // ---- read the card's own counters or digit chart
    if (!K) {
      const PICQ = /^(?:The (?:tenths|hundredths|ones) (?:are|is) empty\. )?(?:Write the number(?: on the chart| shown on the place value chart)?\.?(?: (?:Look at the empty column|Use a (?:0|zero)(?: for the empty place)?)\.)?(?: (?:ones,? )?(?:tenths,? )?(?:and )?(?:hundredths)?)?(?: The (?:number|decimal) is)? ?\.?|What number is on the chart\?|Complete the sentences\. (?:There (?:are|is) (?:tens? and )?(?:ones? and )?tenths(?: and hundredths)?\. The number is ?\.?|(?:Tens: )?Ones: Tenths: Hundredths:(?: Thousandths:)? The number is ?\.?)|Write the missing zero\. Then write the number\.|The chart shows digits\. Complete\. ones and tenths The number is ?\.?|Circle the decimal the counters show\. ?(.+))$/;
      if ((m = PICQ.exec(t))) { const r = R();
        let cnt = null, digits = false;
        if (r.counters && !r.pws.length && !r.eqs.length) cnt = Object.assign({}, r.counters);
        else if (r.digits && r.heads && !r.counters && !r.pws.length && !r.eqs.length) { cnt = {}; r.heads.forEach(k => { cnt[k] = r.digits[k] != null ? r.digits[k] : 0; }); digits = true; }
        if (cnt && Object.values(cnt).every(n => n <= 9) && Object.keys(cnt).some(k => +k < 0 && cnt[k])) {
          const ks = Object.keys(cnt).map(Number), heads = r.heads || [];
          const hi = Math.max(0, ...ks.filter(k => cnt[k]), ...heads), lo = Math.min(-1, ...ks, ...heads);
          if (heads.length && (Math.max(...ks) > Math.max(...heads) || Math.min(...ks) < Math.min(...heads))) return null;
          const mm = ks.reduce((a, k) => a + cnt[k] * 10 ** (k + 3), 0);
          let pick = false; if (m[1]) { const op = dpvOpts(m[1], el); if (!op || op.filter(x => dpvN(x) && dpvN(x).m === mm).length !== 1) return null; pick = true; }
          if (why && !dpvPlaces(-1, Math.min(...ks.filter(k => cnt[k]))).some(k => !cnt[k])) return null;   // "Why a 0?" needs a 0 that holds a place after the point
          K = { k: 'pic', cnt, hi, lo, digits, loose: r.loose, sent: /^Complete the sentences/.test(t) || /ones and tenths The number/.test(t), pick, zero: /missing zero/.test(t) }; } }
    }
    if (!K) return null;
    /* ------------------------------------------------ steps */
    const make = [], see = []; let qk = null;
    const tool = 'place value counters';
    const sq = /hundred square|small squares?/i.test(cardMk), bars = /strip|tenths bar/i.test(cardMk) && !sq;
    const chartOf = (N, o) => { const cells = {}; dpvPlaces(Math.max(N.hi, 0), Math.min(N.lo, -1)).forEach(k => { cells[k] = N.d[k] != null ? N.d[k] : null; }); return dpvChart(N.hi, N.lo, cells, o); };
    const cntOf = N => { const c = {}; Object.keys(N.d).forEach(k => { c[k] = N.d[k]; }); return c; };
    const placeWords = (hi, lo) => dpvList(dpvPlaces(Math.max(hi, 0), lo).map(k => `the ${P10_W[k][1]}`));
    const out = () => ({ type: 'decimal-place-value', kind: K.k, make: quick ? [] : make, see: quick ? [qk || see[0]] : see, full: gn <= 3 });
    if (K.k === 'compose' || K.k === 'fromExp') {
      const its = K.items, it = its[0], c0 = Object.assign({}, it.c);
      const ks0 = Object.keys(c0).map(Number), lo = Math.min(-1, ...ks0);
      // exchanges from the smallest column up (13 hundredths: 1 more tenth)
      const c = Object.assign({}, c0), ex = []; for (let k = lo; k <= 1; k++) { if ((c[k] || 0) > 9) { const g = Math.floor(c[k] / 10); ex.push({ k, n: c[k], g }); c[k] -= 10 * g; c[k + 1] = (c[k + 1] || 0) + g; } }
      if (Object.values(c).some(n => n > 9)) return null;
      const hi = Math.max(0, ...Object.keys(c).map(Number).filter(k => c[k]));
      const cells = {}, gold = {}, dash = {}, zOnly = {}; dpvPlaces(hi, lo).forEach(k => { dash[k] = ''; if (c[k]) { cells[k] = c[k]; zOnly[k] = ''; } else { cells[k] = 0; gold[k] = true; zOnly[k] = 0; } });   // dashed boxes until the last step
      const zeros = dpvPlaces(hi, lo).filter(k => !c[k]), zIn = zeros.filter(k => k < 0 || k === 0);
      const zLine = zIn.length ? ` Write 0 for no ${dpvList(zIn.map(k => P10_W[k][1]))}.` : '';
      const pts = K.k === 'fromExp' ? it.ps : null;
      if (K.k === 'fromExp') {
        make.push({ text: `Make each part with ${tool}: ${dpvList(pts.map((p, i) => { const N = dpvN(it.ds ? it.ds[i] : p), k = Object.keys(N.d).map(Number).find(q => N.d[q]); return `${p} is ${N.d[k]} ${dpvNm(k, N.d[k])}`; }))}. Put them on a place value chart.`, pic: () => dpvCounters(hi, lo, c) });
        const gapIn = zeros.filter(k => k < 0); if (gapIn.length) make.push({ text: `There are no ${dpvList(gapIn.map(k => P10_W[k][1]))}. That column stays empty.` });
        make.push({ text: 'Count each column, from the biggest place.' });
        see.push({ text: `Write each part's digit in its column.${it.mixed ? ' Start with the biggest place.' : ''}`, pic: () => dpvChart(hi, lo, dash) });
        if (zIn.length) see.push({ text: `${zIn.includes(0) && !hi ? 'There are no whole ones. Write 0 in the ones.' : ''}${zIn.filter(k => k < 0).length ? `${zIn.includes(0) && !hi ? ' ' : ''}There are no ${dpvList(zIn.filter(k => k < 0).map(k => P10_W[k][1]))}. Write 0 there. The 0 holds the place.` : ''}`.trim(), pic: () => dpvChart(hi, lo, zOnly, { gold }) });
        see.push({ text: `Read the digits: ${hi >= 1 ? 'the tens and ones' : 'the ones'}, the decimal point, then the digits after it.`, pic: () => dpvChart(hi, lo, cells, { gold }) });
        qk = { text: `Write each part's digit in its column.${zLine} Put the decimal point after the ones.`, pic: () => dpvChart(hi, lo, cells, { gold }) };
        if (its.length > 1) { const rest = its.slice(1).map(x => x.ps.join(' + ')), trap = its.slice(1).some(x => x.mixed || dpvPlaces(-1, Math.min(...Object.keys(x.c).map(Number))).some(k => !x.c[k])) ? ' Start with the biggest place. Write 0 in an empty column.' : '';
          make.push({ text: `Do the same for ${dpvList(rest)}.` }); see.push({ text: `Do the same for ${dpvList(rest)}.${trap}` }); }
        if (K.pw) see[0].text = 'Write each part\'s digit in its column. The whole goes in the top circle.';
        return out();
      }
      // compose
      const sayC = dpvSay(c0, { ctr: true });
      if (sq && it.m < 1000 && lo >= -2 && !ex.length) {
        make.push({ text: `Shade a hundred square: ${c0[-1] ? `${c0[-1]} column${c0[-1] > 1 ? 's' : ''} for the tenths` : ''}${c0[-1] && c0[-2] ? ' and ' : ''}${c0[-2] ? `${c0[-2]} small square${c0[-2] > 1 ? 's' : ''} for the hundredths` : ''}.`, pic: () => dpvSquare(c0[-1] || 0, c0[-2] || 0) });
        make.push({ text: 'Each column is 1 tenth. Each small square is 1 hundredth.' });
      } else if (bars && it.m < 1000 && lo === -1 && !ex.length) {
        make.push({ text: `Fold a paper strip into 10 equal parts. Shade ${c0[-1]} part${c0[-1] > 1 ? 's' : ''}.`, pic: () => dpvBars(1, 0, c0[-1]) });
        make.push({ text: 'Each part is 1 tenth. The whole strip is 1.' });
      } else {
        make.push({ text: `Take ${sayC}. Put each kind in its own column.`, pic: () => dpvCounters(Math.max(0, ...ks0), lo, c0, { ringRows: ex.length ? { [ex[0].k]: ex[0].g } : null }) });
        ex.forEach((e, i) => make.push({ text: `There are ${e.n} ${P10_W[e.k][1]}. Exchange ${e.g === 1 ? '10' : 'each 10'} ${P10_W[e.k][1]} for 1 ${P10_W[e.k + 1][0]}.`, pic: i === ex.length - 1 ? () => dpvCounters(hi, lo, c) : undefined }));   // after the exchange
        make.push({ text: 'Count each column, from the biggest place.' });
      }
      if (it.mixed) see.push({ text: 'Put each count in its own column. Start with the biggest place.' });
      ex.forEach(e => see.push({ text: `${e.n} ${P10_W[e.k][1]}: ring each 10 ${P10_W[e.k][1]}. Each ring is 1 ${P10_W[e.k + 1][0]}. Add the rings to the ${P10_W[e.k + 1][1]}.` }));
      const exW = ex.length ? ex.map(e => `10 ${P10_W[e.k][1]} make 1 ${P10_W[e.k + 1][0]}. Write the ${P10_W[e.k + 1][1]}, then the ${P10_W[e.k][1]} left.`).join(' ') : '';
      see.push({ text: `${ex.length ? 'Write each count after the exchange in its column.' : 'Write each count in its column.'}${zLine}${zLine ? ' The 0 holds the place.' : ''}`, pic: () => dpvChart(hi, lo, zLine ? zOnly : dash, { gold }) });
      see.push({ text: `Read the digits: ${hi >= 1 ? 'the tens and ones' : 'the ones'}, the decimal point, then the digits after it.${K.pick ? ' Find that number. Circle it.' : ''}`, pic: () => dpvChart(hi, lo, cells, { gold }) });
      qk = { text: `${ex.length ? exW : 'Write each count in its column.'}${zLine} Put the decimal point after the ones.${K.pick ? ' Circle that number.' : ''}`, pic: () => dpvChart(hi, lo, cells, { gold }) };
      if (its.length > 1) { const rest = its.slice(1).map(x => dpvList(x.order.map(k => `${x.c[k]} ${dpvNm(k, x.c[k])}`))), restMx = its.slice(1).some(x => x.mixed) && !it.mixed ? ' Start with the biggest place.' : ''; make.push({ text: `Do the same for ${dpvList(rest)}.` }); see.push({ text: `Do the same for ${dpvList(rest)}.${restMx}` }); qk.text += ` Do the same for ${dpvList(rest)}.`; }
      if (see[0].text.startsWith('Put each') && quick) qk.text = 'Put each count in its own column. ' + qk.text;
      if (K.frac) { see[0].text = `${K.frac} ${see[0].text}`; qk.text = `${K.frac} ${qk.text}`; }
      return out();
    }
    if (K.k === 'value') {
      const its = K.items, a = its[0], N = a.N, nm = P10_W[a.at][1];
      make.push({ text: `Make ${N.s} with ${tool}.`, pic: () => dpvCounters(N.hi, N.lo, cntOf(N)) });
      if (K.each) make.push({ text: 'Count each column. Each counter shows its value.' }); else make.push({ text: a.at >= 0 ? `Find the column with ${a.D} counters. Count them in ${P10_V(a.at)}s.` : `Find the column with ${a.D} counters. Each one is worth ${P10_V(a.at)}. Count them in ${P10_V(a.at)}s.` });
      see.push({ text: K.each ? `Write ${N.s} in a place value chart.` : `Write ${N.s} in a place value chart. Find the ${a.D}.`, pic: () => chartOf(N) });
      if (K.each) {
        see.push({ text: 'Each digit is worth that many of its column. Circle each digit and read its column.', pic: () => chartOf(N, { circ: its.map(b => b.at) }) });
        if (its.some(b => b.at >= 0)) see.push({ text: 'Before the point: write the digit, then a 0 for each place up to the ones.' });
        see.push({ text: 'After the point: write 0 and the decimal point.' });
        see.push({ text: 'Then write a 0 for each empty place, then the digit.' });
        qk = see[1];
        return out();
      }
      see.push({ text: `Find the ${a.D}. Circle its column. Read the heading.`, pic: () => chartOf(N, { ring: a.at }) });
      see.push({ text: dpvHow(a.at) });
      its.slice(1).forEach(b => see.push({ text: `${b.N.s}: find the ${b.D}. Which column is it in?`, pic: () => chartOf(b.N, { ring: null }) }));
      if (its.length > 1) make.push({ text: `Do the same for ${dpvList(its.slice(1).map(b => b.N.s))}.` });
      qk = { text: `Find the ${a.D}. Its column tells what it is worth.`, pic: () => chartOf(N) };
      if (K.opts) see[see.length - 1].text += ' Circle it.';
      return out();
    }
    if (K.k === 'digit') {
      const N = K.N, nm = P10_W[K.at][1];
      make.push({ text: `Make ${N.s} with ${tool}.`, pic: () => dpvCounters(N.hi, N.lo, cntOf(N)) });
      make.push({ text: `Find the ${nm} column. Count the counters there.` });
      see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => chartOf(N) });
      see.push({ text: K.at < 0 ? `Find the ${nm} column: ${K.at === -1 ? 'the first place' : K.at === -2 ? 'the second place' : 'the third place'} after the decimal point. Read the digit there.` : `Find the ${nm} column. Read the digit there.`, pic: () => dpvChart(Math.max(N.hi, 0), Math.min(N.lo, -1), Object.fromEntries(dpvPlaces(Math.max(N.hi, 0), Math.min(N.lo, -1)).map(k => [k, N.d[k] != null ? N.d[k] : null])), { ring: K.at }) });
      qk = { text: `Write ${N.s} in a place value chart. Find the ${nm} column. Read the digit there.`, pic: () => chartOf(N) };
      return out();
    }
    if (K.k === 'pickPlace') {
      const ns = K.ns, hi = Math.max(0, ...ns.map(n => n.hi)), lo = Math.min(-1, ...ns.map(n => n.lo)), nm = P10_W[K.at][1];
      make.push({ text: `Make each number with ${tool}, one under the other. Line up the columns.` });
      make.push({ text: `Look at the ${nm} column. Find the one with ${K.D} counters there.` });
      see.push({ text: 'Write the numbers in a place value chart, one under the other. Line up the decimal points.', pic: () => cmdChart(ns, hi, lo) });
      see.push({ text: `Circle the ${nm} column. Find the number with ${K.D} there. Circle that number.`, pic: () => cmdChart(ns, hi, lo, { ring: K.at }) });
      qk = { text: `Line up the numbers in a place value chart. Look at the ${nm} column.`, pic: () => cmdChart(ns, hi, lo, { ring: K.at }) };
      return out();
    }
    if (K.k === 'units' && K.dir === 'same') {   // "0.5 = tenths", "0.34 = 3 tenths and hundredths": read the digit in that column
      const N = K.N, bn = P10_W[K.b][1], gv = K.given != null ? ` The ${N.d[K.given]} is in the ${P10_W[K.given][1]}.` : '';
      make.push({ text: `Make ${N.s} with ${tool}.`, pic: () => dpvCounters(N.hi, N.lo, cntOf(N)) });
      make.push({ text: `Count the ${bn} counters.` });
      see.push({ text: `Write ${N.s} in a place value chart.${gv}`, pic: () => chartOf(N) });
      see.push({ text: `Find the ${bn} column. Read the digit there.`, pic: () => chartOf(N, { ring: K.b }) });
      qk = { text: `Write ${N.s} in a place value chart.${gv} Read the ${bn} digit.`, pic: () => chartOf(N) };
      return out();
    }
    if (K.k === 'units') {
      if (K.dir === 'down') {
        const c = K.c, b = K.b, ks = Object.keys(c).map(Number).filter(k => c[k]), hi = Math.max(0, ...ks), lo = Math.min(-1, b, ...ks), bn = P10_W[b][1];
        const tot = ks.filter(k => k >= b).reduce((a, k) => a + c[k] * 10 ** (k - b), 0), steps = []; for (let k = Math.max(...ks); k > b; k--) steps.push(k);
        const one = ks.length === 1 && c[ks[0]] === 1;
        let sqQ = null;
        make.push({ text: one ? `Take 1 ${P10_W[ks[0]][0]} counter.` : `Make ${K.lab} with ${tool}.`, pic: () => dpvCounters(hi, lo, c) });
        make.push({ text: one ? `Exchange it for ${bn} counters with the same value.` : steps.map((k, i) => `${i ? 'Then exchange' : 'Exchange'} each ${P10_W[k][0]} for 10 ${P10_W[k - 1][1]}.`).join(' ') });
        make.push({ text: `Count the ${bn} counters${K.below ? ` (not the ${dpvList(ks.filter(k => k < b).map(k => P10_W[k][1]))})` : ''}${tot >= 20 ? (tot % 10 ? ': in 10s, then 1s' : ': in 10s') : ''}.` });
        if (b === -2 && hi === 0 && !c[0] && lo >= -2) {
          if (one) { see.push({ text: 'Draw a hundred square. 1 column is 1 tenth.', pic: () => dpvSquare(1, 0, { gold: true }) }); see.push({ text: 'Count the small squares in 1 column. Each is 1 hundredth.' }); }
          else { see.push({ text: `Shade ${K.lab} on a hundred square: a column for each tenth${c[-2] ? ', a small square for each hundredth' : ''}.`, pic: () => dpvSquare(c[-1] || 0, c[-2] || 0) }); see.push({ text: `Each column is 10 hundredths. Count the small squares: the columns in 10s${c[-2] ? ', then the squares' : ''}.` }); sqQ = `Count the small squares: the columns in 10s${c[-2] ? ', then the squares' : ''}.`; }
        } else if (b === -1 && !K.below && (c[0] || 0) <= 4 && !c[1]) {
          const w = c[0] || 0, p = c[-1] || 0, n = Math.max(1, w + (p ? 1 : 0));
          if (one) { see.push({ text: 'This bar is 1 whole. Each part is 1 tenth.', pic: () => dpvBars(1, 0, 0, { gold: true }) }); see.push({ text: 'Count the parts.' }); }
          else { see.push({ text: `Draw ${n === 1 ? 'a bar' : `${n} bars`} of 10 tenths. Shade ${K.lab}: ${w ? `${w} whole bar${w > 1 ? 's' : ''}` : ''}${w && p ? ' and ' : ''}${p ? `${p} part${p > 1 ? 's' : ''}` : ''}.`, pic: () => dpvBars(n, w, p) }); see.push({ text: `Count the tenths: 10 in each whole bar${p ? ', then the parts' : ''}.` }); }
        } else {
          const N = dpvN(dpvS(ks.reduce((a, k) => a + c[k] * 10 ** (k + 3), 0)));
          see.push({ text: `Write ${K.lab} in a place value chart.`, pic: () => N ? chartOf(N, { heads: Object.fromEntries(steps.map(k => [k, `×10 ${P10_W[k - 1][1]}`])) }) : dpvChart(hi, lo, {}) });
          see.push({ text: `Each ${P10_W[steps[steps.length - 1]][0]} is 10 ${bn}.${steps.length > 1 ? ' Each bigger place is 10 of the next place.' : ''} Count the ${bn} in 10s${K.below ? `. Leave out the ${dpvList(ks.filter(k => k < b).map(k => P10_W[k][1]))}` : ''}.` });
        }
        qk = { text: see[0].text + ' ' + (sqQ || see[1].text), pic: see[0].pic };
        if (one) qk = { text: b === -2 ? 'Think of a hundred square. Count the small squares in 1 column.' : b === -1 ? 'This strip is 1 whole. Each part is 1 tenth. Count the parts.' : `Exchange 1 ${P10_W[b + 1][0]} for ${bn}. Count them.`, pic: see[0].pic };
        return out();
      }
      // up: n of place a, rings of 10 into place a + 1
      const a = K.a, n = K.n, an = P10_W[a][1], bn1 = P10_W[a + 1][0], bnn = P10_W[a + 1][1], rr = Math.floor(n / 10);
      if (K.fromPic) make.push({ text: `Take ${an.replace(/s$/, '')} counters. Make the same as the card.`, pic: () => dpvCounters(Math.max(0, a + 1), Math.min(-1, a), { [a]: n }) });
      else make.push({ text: `Take ${n} ${P10_W[a][0]} counters.`, pic: () => dpvCounters(Math.max(0, a + 1), Math.min(-1, a), { [a]: n }) });
      const ten = n === 10;   // "10 tenths = one": the steps say where the ring goes, not how many it makes
      make.push({ text: ten ? `Ring the 10 ${an}. Exchange the ring for a counter in the ${bnn} column.` : `Ring each group of 10 ${an}. Exchange each ring for 1 ${bn1} counter.`, pic: () => dpvCounters(Math.max(0, a + 1), Math.min(-1, a), { [a]: n }, { ringRows: { [a]: rr } }) });
      make.push({ text: n % 10 ? `Count the ${bnn}. Then count the ${an} that are left.` : `Count the ${bnn}.`, pic: () => dpvCounters(Math.max(0, a + 1), Math.min(-1, a), { [a + 1]: rr, [a]: n % 10 }) });
      see.push({ text: ten ? `Draw the 10 ${an} as a group. Ring the group. The ring goes to the ${bnn} column.` : `Draw the ${an} in groups of 10. Ring each group of 10. Each ring is 1 ${bn1}.`, pic: () => dpvCounters(Math.max(0, a + 1), Math.min(-1, a), { [a]: n }, { ringRows: { [a]: rr } }) });
      see.push({ text: n % 10 ? `Count the rings. Then count the ${an} not in a ring.` : 'Count the rings.' });
      if (K.choose) see[see.length - 1].text += ` That is how many ${bnn}. Circle the answer that matches.`;
      if (K.rest) { const rs = `Do the same for ${dpvList(K.rest.map(q => `10 ${P10_W[q][1]}`))}.`; make.push({ text: rs }); see.push({ text: rs }); }
      if (K.num) see.push({ text: a === -1 ? 'Write the number: the ones before the decimal point, the tenths after it.' : `Write the number: 0 ones, the decimal point, then ${dpvList(dpvPlaces(-1, a).map(k => `the ${P10_W[k][1]}`))}. Write 0 in an empty place.` });
      qk = { text: K.choose ? `Ring the 10 ${an}. The ring goes to the next column to the left. Circle that column's name.` : `Ring each group of 10 ${an}. Count the rings${n % 10 ? `, then the ${an} left` : ''}.`, pic: see[0].pic };
      return out();
    }
    if (K.k === 'part' || K.k === 'flex') {
      const its = K.items, f = its[0], W = f.W, hi = Math.max(0, W.hi), lo = Math.min(-1, W.lo);
      const eqToks = x => x.orig.map(q => q === '_' ? '' : q), eqStr = x => x.orig.map(q => q === '_' ? '?' : q).join(' ');
      const pwPic = x => pv3PW(x.W.s, x.ps.map(p => p ? p.s : ''));
      const formPic = x => K.pw ? pwPic(x) : pv3Sum(eqToks(x));
      if (f.k === 'part') {
        const nz = dpvPlaces(W.hi, W.lo).filter(k => W.d[k]), z0 = dpvPlaces(W.hi, W.lo).filter(k => !W.d[k] && k < 0 && k > W.lo || (!W.d[k] && k === 0 && W.hi > 0));
        make.push({ text: `Make ${W.s} with ${tool}. Each digit tells how many go in its column.`, pic: () => dpvCounters(W.hi, W.lo, cntOf(W)) });
        make.push({ text: `Find the value of each column. Count ${dpvList(nz.map(k => `the ${P10_W[k][1]} in ${P10_V(k)}s`))}.` });
        see.push({ text: `Write ${W.s} in a place value chart.`, pic: () => chartOf(W) });
        z0.forEach(k => see.push({ text: `The ${P10_W[k][1]} digit is 0. There is no ${P10_W[k][1]} part.`, pic: () => chartOf(W, { ring: k }) }));
        see.push({ text: `Write the value of each digit${K.pw ? ' in a part' : ''}.${W.hi >= 1 ? ' For the tens digit, write the digit, then a 0.' : ''}`, pic: () => formPic(f) });
        dpvAfter(W.lo).forEach(x => see.push({ text: x }));
        if (its.length > 1) { const rest = its.slice(1).map(eqStr); make.push({ text: `Do the same for ${dpvList(rest)}.` }); see.push({ text: `Do the same for ${dpvList(rest)}.` }); }
        qk = { text: `Write ${W.s} in a place value chart. Write the value of each digit.`, pic: () => chartOf(W) };
        return out();
      }
      // flex: take the known parts away from the whole, column by column; exchange when a column runs out
      const kn = f.ps.filter(Boolean), kc = {}; kn.forEach(p => Object.keys(p.d).forEach(k => { kc[k] = (kc[k] || 0) + p.d[k]; }));
      const w = cntOf(W); for (let k = 1; k >= -3; k--) w[k] = w[k] || 0;
      const r = Object.assign({}, w), exs = []; let ok = true;
      for (let k = -3; k <= 1; k++) { const need = kc[k] || 0; if (r[k] < need) { let j = k + 1; while (j <= 1 && !r[j]) j++; if (j > 1) { ok = false; break; } for (let i = j; i > k; i--) { r[i] -= 1; r[i - 1] += 10; exs.push(i); } } r[k] -= need; }
      if (!ok || Object.values(r).some(v => v < 0 || v > 9)) return null;
      if (Object.keys(r).reduce((a, k) => a + r[k] * 10 ** (+k + 3), 0) !== f.M) return null;
      const exLine = exs.length ? ` Not enough ${P10_W[exs[exs.length - 1] - 1][1]}? Exchange 1 ${P10_W[exs[exs.length - 1]][0]} for 10 ${P10_W[exs[exs.length - 1] - 1][1]} first.` : '';
      const loK = Math.min(lo, ...kn.map(p => p.lo));
      make.push({ text: `Make ${W.s} with ${tool}: ${dpvSay(cntOf(W))}.`, pic: () => dpvCounters(hi, loK, cntOf(W)) });
      kn.forEach((p, i) => make.push({ text: `Take away ${p.s}: ${dpvSay(cntOf(p))}.${i === kn.length - 1 ? exLine : ''}`, pic: i === kn.length - 1 && !exs.length ? () => { const g = {}; Object.keys(kc).forEach(k => { g[k] = kc[k]; }); return dpvCounters(hi, loK, cntOf(W), { gone: g }); } : undefined }));
      make.push({ text: 'Count the counters that are left. Write their value in the box.' });
      see.push({ text: `${eqStr(f)}. Find the missing part.`, pic: () => formPic(f) });
      const rows = [cmdNum(W.s)].concat(kn.map(p => cmdNum(p.s))), knS = dpvList(kn.map(p => p.s));
      const sq100 = gn === 3 && W.m < 1000 && loK >= -2 && its.every(x => x.W.m < 1000);   // G3 wholes under 1: the card's hundred square
      if (sq100) {
        const wh = W.m / 10, kh = kn.reduce((a2, p) => a2 + p.m / 10, 0), wc = Math.floor(wh / 10), wq = wh % 10;
        see.push({ text: `Shade ${W.s} on a hundred square: a column for each tenth, a small square for each hundredth.`, pic: () => dpvSquare(wc, wq) });
        see.push({ text: `Ring ${knS}: the part you know.`, pic: () => dpvSquare(wc, wq, { ring: kh }) });
        see.push({ text: 'Count the shaded squares not in the ring. Write their value as a decimal in the box.' });
        qk = { text: `${eqStr(f)}. Shade ${W.s} on a hundred square. Ring ${knS}. Count the rest.`, pic: () => dpvSquare(wc, wq, { ring: kh }) };
      } else {
        see.push({ text: `Write ${W.s} in a place value chart. Write ${knS} under it. Take away, column by column.${exs.length ? ` Exchange 1 ${P10_W[exs[exs.length - 1]][0]} for 10 ${P10_W[exs[exs.length - 1] - 1][1]} when a column runs out.` : ''}`, pic: () => dpvTake(rows, hi, Math.min(-1, loK)) });
        see.push({ text: 'Write what is left in each column. Write it as a decimal in the box.' });
        qk = { text: `${eqStr(f)}. Take ${knS} away from ${W.s}, column by column.`, pic: () => dpvTake(rows, hi, Math.min(-1, loK)) };
      }
      if (its.length > 1) { const rest = its.slice(1).map(eqStr); make.push({ text: `Do the same for ${dpvList(rest)}.` }); see.push({ text: `Do the same for ${dpvList(rest)}.` }); }
      return out();
    }
    if (K.k === 'counts') {   // "Write 4.27 in ones, tenths and hundredths."
      const N = K.N;
      make.push({ text: `Make ${N.s} with ${tool}.`, pic: () => dpvCounters(N.hi, N.lo, cntOf(N)) });
      make.push({ text: 'Count the counters in each column.' });
      see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => chartOf(N) });
      see.push({ text: 'Each digit tells how many of its column. Write each digit with its column name.' });
      qk = { text: `Write ${N.s} in a place value chart. Write each digit with its column name.`, pic: () => chartOf(N) };
      return out();
    }
    if (K.k === 'draw') {
      const N = K.N, hi = Math.max(0, N.hi), lo = Math.min(-1, N.lo);
      const empty = {}; dpvPlaces(hi, lo).forEach(k => { empty[k] = ''; });
      if (K.chart) {
        make.push({ text: `Make ${N.s} with ${tool}. Each digit tells how many go in its column.` });
        see.push({ text: `Say each digit of ${N.s} and its place. Before the point: ${placeWords(N.hi, 0)}. After the point: ${dpvList(dpvPlaces(-1, lo).map(k => `the ${P10_W[k][1]}`))}.`, pic: () => dpvChart(hi, lo, empty) });
        see.push({ text: 'Write one digit in each column. The decimal point sits after the ones.' });
        qk = { text: `Say each digit of ${N.s} and its place. Write one digit in each column.`, pic: () => dpvChart(hi, lo, empty) };
        return out();
      }
      make.push({ text: `Make ${N.s} with ${tool}. Each digit tells how many go in its column.`, pic: () => dpvCounters(hi, lo, {}) });
      see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => chartOf(N) });
      see.push({ text: `Draw counters in each column: the digit tells how many. Write the value on each counter: ${dpvList(dpvPlaces(hi, lo).filter(k => N.d[k]).map(k => P10_V(k)))}.` });
      qk = see[0];
      return out();
    }
    if (K.k === 'pic') {
      const cnt = K.cnt, hi = K.hi, lo = K.lo, ks = dpvPlaces(hi, lo), mm = ks.reduce((a, k) => a + (cnt[k] || 0) * 10 ** (k + 3), 0);
      const nzHi = Math.max(...ks.filter(k => cnt[k])), zeros = ks.filter(k => !cnt[k] && k <= Math.max(0, nzHi)), cells = {}, gold = {};
      ks.forEach(k => { cells[k] = ''; }); const zc = {}; ks.forEach(k => { zc[k] = zeros.includes(k) ? 0 : ''; if (zeros.includes(k)) gold[k] = true; });
      const cols = dpvList(ks.filter(k => k <= Math.max(0, nzHi)).map(k => `the ${P10_W[k][1]}`));
      const nzLo = Math.min(...ks.filter(k => cnt[k])), zIn = zeros.filter(k => k > nzLo && !(k === 0 && nzHi < 0)), zTr = zeros.filter(k => k < nzLo && k !== 0);
      const zText = [zIn.length ? 'A column with nothing in it gets a 0. The 0 holds the place.' : '', zeros.includes(0) && nzHi < 0 ? 'No ones: write 0 in the ones.' : '', zTr.length ? `No ${dpvList(zTr.map(k => P10_W[k][1]))}. A 0 at the end changes nothing.` : ''].filter(Boolean).join(' ');
      if (K.digits) {
        make.push({ text: 'Make the number with place value counters: the digit in each column tells how many.', pic: () => dpvCounters(hi, lo, cnt) });
        see.push({ text: `Read the digit in each column.${K.zero ? ' ' + zText.replace('with nothing in it', 'with no digit') : ''}`, pic: () => dpvChart(hi, lo, zc, { gold }) });
      } else {
        make.push({ text: K.loose ? 'Take the same counters as the card. Put each one in its column on a place value chart.' : 'Take place value counters. Make the same as the card.', pic: K.loose ? () => dpvCounters(hi, lo, cnt) : undefined });
        make.push({ text: `Count each column: ${cols}.` });
        see.push({ text: 'Draw a place value chart. Count the counters in each column. Write the count in its box.', pic: () => dpvChart(hi, lo, cells) });
        if (zeros.length) see.push({ text: zText, pic: () => dpvChart(hi, lo, zc, { gold }) });
      }
      const w0 = nzHi >= 1 ? 'the tens and ones' : 'the ones';
      see.push({ text: K.sent ? `Write each count in the sentences. Then write the number: ${w0}, the decimal point, then the digits after it.` : `Write the number: ${w0}, the decimal point, then the digits after it.${K.pick ? ' Circle it.' : ''}` });
      qk = { text: 'Count the counters in each column. Write 0 for an empty column. Put the decimal point after the ones.', pic: () => dpvChart(hi, lo, zc, { gold }) };
      return out();
    }
    if (K.k === 'n2w' || K.k === 'expfrac') {
      const N = K.N, f = dpvPlaces(-1, N.lo), last = P10_W[N.lo][1];
      make.push({ text: `Make ${N.s} with ${tool}.`, pic: () => dpvCounters(N.hi, N.lo, cntOf(N)) });
      make.push({ text: 'Point to each column as you say its part.' });
      if (K.k === 'expfrac') {
        const heads = { 0: '× 1', '-1': '× 1/10', '-2': '× 1/100', '-3': '× 1/1000' };
        see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => chartOf(N, { heads }) });
        see.push({ text: 'Each digit times its place: the ones × 1, the tenths × 1/10, the hundredths × 1/100, the thousandths × 1/1000.'.replace(/, the thousandths × 1\/1000/, N.lo <= -3 ? ', the thousandths × 1/1000' : '').replace(/, the hundredths × 1\/100(?=[.,])/, N.lo <= -2 ? ', the hundredths × 1/100' : '') });
        see.push({ text: 'Write each digit in its box.' });
        qk = see[1];
      } else {
        see.push({ text: `Write ${N.s} in a place value chart.`, pic: () => chartOf(N) });
        if (N.m >= 1000) see.push({ text: 'Say the whole number before the point. Then say "and".' });
        see.push({ text: `Say the digits after the point as one number.${N.d[-1] === 0 ? ' Do not say a 0 at the front.' : ''} The last digit is in the ${last} column: say "${last}".` });
        qk = { text: `Write ${N.s} in a place value chart. Say the digits after the point as one number, then "${last}".${N.d[-1] === 0 ? ' Do not say a 0 at the front.' : ''}`, pic: () => chartOf(N) };
        if (K.choose) see[see.length - 1].text += ' Circle the words that match.';
      }
      if (K.words) { see.push({ text: `Then the words: ${N.m >= 1000 ? 'say the whole number, then "and". ' : ''}Say the digits after the point as one number, then "${last}".${N.d[-1] === 0 ? ' Do not say a 0 at the front.' : ''}` }); }
      if (K.exp) { const it = { W: N, ps: K.exp.split('+').map(x => x.trim()).map(x => x ? dpvN(x) : null) }; if (it.ps.some((p, i) => p === null && K.exp.split('+')[i].trim()) || it.ps.length !== dpvPlaces(N.hi, N.lo).filter(k => N.d[k]).length) return null;
        see.push({ text: 'Then the expanded form: write the value of each digit.', pic: () => pv3Sum([N.s, '='].concat(...it.ps.map((p, i) => (i ? ['+'] : []).concat([p ? p.s : ''])))) }); dpvAfter(N.lo).forEach(x => see.push({ text: x })); }
      return out();
    }
    if (K.k === 'w2n') {
      const N = K.N, k = K.pk, hi = Math.max(0, N.hi), lo = Math.min(-1, k), cells = {}, gold = {};
      const wd = K.w ? p10Dig(String(K.w)) : { 0: 0 }; dpvPlaces(hi, lo).forEach(q => { cells[q] = q >= 0 ? (wd[q] != null ? wd[q] : null) : ''; });
      if (!K.w) gold[0] = true;
      make.push({ text: `Take ${K.w ? `${K.w} one counter${K.w > 1 ? 's' : ''} and ` : ''}${K.f} ${P10_W[k][K.f === 1 ? 0 : 1].replace(/s$/, '')} counter${K.f === 1 ? '' : 's'}.`, pic: () => dpvCounters(hi, lo, Object.assign(K.w ? cntOf(dpvN(String(K.w))) : {}, { [k]: K.f })) });
      const wc = K.w ? cntOf(dpvN(String(K.w))) : {}, fr = Math.floor(K.f / 10);
      if (K.f >= 10) { make.push({ text: `Ring each 10 ${P10_W[k][1]}. Exchange each ring for 1 ${P10_W[k + 1][0]}.`, pic: () => dpvCounters(hi, lo, Object.assign({}, wc, { [k]: K.f }), { ringRows: { [k]: fr } }) });
        make.push({ text: 'Count each column.', pic: () => dpvCounters(hi, lo, Object.assign({}, wc, { [k + 1]: fr, [k]: K.f % 10 })) }); }
      else make.push({ text: 'Count each column.' });
      if (K.w) see.push({ text: `${K.nums ? K.ww : `"${K.ww}"`} is the whole number. Write it before the decimal point.`, pic: () => dpvChart(hi, lo, cells) });
      else see.push({ text: 'There is no whole number. Write 0 before the decimal point.', pic: () => dpvChart(hi, lo, cells, { gold }) });
      const gapW = dpvPlaces(-1, k + 1).some(q => !N.d[q]);
      see.push({ text: `${K.nums ? `${K.fw} ${P10_W[k][1]}` : `"${K.fw} ${P10_W[k][1]}"`}: write ${K.f} so the last digit is in the ${P10_W[k][1]} column.${gapW ? ' Write 0 in the empty place after the point.' : ''}` });
      qk = { text: `Write the whole number before the point. The last digit goes in the ${P10_W[k][1]} column.${gapW ? ' Write 0 in the empty place.' : ''}`, pic: () => dpvChart(hi, lo, cells, { gold }) };
      return out();
    }
    return null;
  } });

  /* ---------------------------------------------------------------- tell-time: read and show the time on a clock (K-G5, most K-G2)
     Reads the card's own clock (red long hand, blue short hand, from the hand lines) or digital clock, or the time in the words
     ("Show quarter to 3", "Show 10:40", "The long hand is on 12. The short hand is on 9."). Make it: a geared clock. See it: the clock
     drawn big, the 5-minute marks, the long hand counted in 5s (back from 12 for "to"), the short hand "just past" or "nearly at".
     Wording follows the card: o'clock, half past, quarter past / to, minutes past / to, digital. A hand-drawing problem never shows
     the hands (the card's empty clock instead). Elapsed time, 24-hour times, a.m. or p.m. choices, stories, true or false, turns and
     clocks to choose between stay out. */
  const TT_W = { 1: 'one', 2: 'two' };
  // the clocks on the card: analog {h, m, hands, roman, ok} and digital {h, m}
  function ttRead(el) {
    const out = { clocks: [], dig: [] }; if (!el || !el.querySelectorAll) return out;
    const skip = n => n.closest && n.closest('.answer, .kd, .ps-layer, .cpa-pill, .cpa-chips');
    el.querySelectorAll('circle').forEach(c => {
      const r = +c.getAttribute('r'), cx = +c.getAttribute('cx'), cy = +c.getAttribute('cy'); if (skip(c) || !(r >= 60)) return;
      const sv = c.closest('svg'); if (!sv || out.clocks.some(q => q.sv === sv)) return;
      const tx = [...sv.querySelectorAll('text')].filter(x => x.closest('svg') === sv).map(x => x.textContent.trim());
      const roman = tx.filter(x => /^[IVX]+$/.test(x)).length >= 12, nums = new Set(tx.filter(x => /^(1[0-2]|[1-9])$/.test(x)));
      if (!roman && nums.size < 12 && !(nums.size === 4 && ['12', '3', '6', '9'].every(x => nums.has(x)))) return;   // a clock face has the numbers 1 to 12 (or just 12, 3, 6, 9)
      const ls = [...sv.querySelectorAll('line')].filter(l => l.closest('svg') === sv && Math.abs(+l.getAttribute('x1') - cx) < .6 && Math.abs(+l.getAttribute('y1') - cy) < .6)
        .map(l => { const dx = +l.getAttribute('x2') - cx, dy = cy - +l.getAttribute('y2'); let a = Math.atan2(dx, dy) * 180 / Math.PI; return { a: a < 0 ? a + 360 : a, len: Math.hypot(dx, dy) }; })
        .filter(l => l.len > r * .2);
      const lab = /clock showing (\d{1,2}):(\d\d)/.exec(sv.getAttribute('aria-label') || '');
      const q = { sv, roman, hands: ls.length === 2, h: null, m: null, ok: ls.length === 0 || ls.length === 2 };
      if (q.hands) { const [hd, mn] = ls.slice().sort((x, y) => x.len - y.len); if (mn.len < hd.len * 1.15) q.ok = false;
        q.m = Math.round(mn.a / 6) % 60; const hp = hd.a / 30 - q.m / 60; q.h = ((Math.round(hp) % 12) + 12) % 12 || 12;
        if (Math.abs(hp - Math.round(hp)) > 0.25 || Math.abs(mn.a / 6 - Math.round(mn.a / 6)) > 0.3) q.ok = false;   // a hand off its mark
        if (lab && ((+lab[1] % 12 || 12) !== q.h || +lab[2] !== q.m)) q.ok = false; }
      out.clocks.push(q);
    });
    el.querySelectorAll('rect').forEach(r => { if (skip(r) || (r.getAttribute('fill') || '').toLowerCase() !== '#3b4a5a') return;
      const sv = r.closest('svg'), tx = sv ? [...sv.querySelectorAll('text')].map(x => x.textContent.trim()).find(x => /^\d{1,2}:\d\d$/.test(x)) : null;
      if (tx) { const [h, m] = tx.split(':').map(Number); if (h >= 1 && h <= 12 && m < 60) out.dig.push({ h, m, s: tx }); } });
    return out;
  }
  // a time in words: {h, m, say} (o'clock, half past, quarter past / to, n minutes past / to, 4:30)
  function ttWords(s) {
    let m;
    if ((m = /\b(\d{1,2}) o['’]clock\b/i.exec(s))) return { h: +m[1], m: 0, say: 'oc', raw: `${m[1]} o’clock` };
    if ((m = /\bhalf past (\d{1,2})\b/i.exec(s))) return { h: +m[1], m: 30, say: 'half', raw: m[0] };
    if ((m = /\bquarter past (\d{1,2})\b/i.exec(s))) return { h: +m[1], m: 15, say: 'qp', raw: m[0] };
    if ((m = /\bquarter to (\d{1,2})\b/i.exec(s))) return { h: +m[1] === 1 ? 12 : +m[1] - 1, m: 45, say: 'qt', to: +m[1], raw: m[0] };
    if ((m = /\b(\d{1,2}) minutes? past (\d{1,2})\b/i.exec(s)) && +m[1] > 0 && +m[1] <= 30) return { h: +m[2], m: +m[1], say: 'past', raw: m[0] };
    if ((m = /\b(\d{1,2}) minutes? to (\d{1,2})\b/i.exec(s)) && +m[1] > 0 && +m[1] < 30) return { h: +m[2] === 1 ? 12 : +m[2] - 1, m: 60 - +m[1], say: 'to', to: +m[2], raw: m[0] };
    if ((m = /\b(\d{1,2}):(\d\d)\b(?!\s*[ap]\.?m)/i.exec(s)) || (m = /\b(\d{1,2}):(\d\d)\s*[ap]\.?m\.?/i.exec(s))) { if (+m[1] >= 1 && +m[1] <= 12 && +m[2] < 60) return { h: +m[1], m: +m[2], say: 'dig', raw: m[0] }; }
    return null;
  }
  const ttNext = h => h % 12 + 1;
  const ttRom = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
  // the clock drawn big: o.hands ('both' | 'none'), o.roman, o.shade [from, to] minutes, o.quarters (dashed lines 12-6, 3-9),
  // o.ring {dir: 1 past | -1 back, n: 5s shown, ask: the last is a ? box, all: every 5 round the face}, o.ones {from, n, back} small marks in gold, o.arc [a, b]
  function ttClock(h, m, o) {
    o = o || {}; const far = !!(o.onesAsk && o.ring), C0 = far ? 230 : 200, cx = C0, cy = C0, R = 136, P = (mn, r) => [cx + r * Math.sin(mn / 60 * 2 * Math.PI), cy - r * Math.cos(mn / 60 * 2 * Math.PI)];
    let s = defs;
    if (o.shade) { const [a, b] = o.shade, [ax, ay] = P(a, R), [bx, by] = P(b, R); s += `<path d="M${cx} ${cy}L${ax} ${ay}A${R} ${R} 0 ${b - a > 30 ? 1 : 0} 1 ${bx} ${by}Z" fill="#FFE08A" opacity=".75"/>`; }
    s += `<circle cx="${cx}" cy="${cy}" r="${R}" fill="${o.shade ? 'none' : '#fff'}" stroke="${INK}" stroke-width="5"/>`;
    if (o.quarters) s += `<path d="M${cx} ${cy - R}V${cy + R}M${cx - R} ${cy}H${cx + R}" stroke="${MUTE}" stroke-width="3" stroke-dasharray="10 8"/>`;
    for (let i = 0; i < 60; i++) { const gold = o.ones && (o.ones.back ? ((o.ones.from - i + 60) % 60 > 0 && (o.ones.from - i + 60) % 60 <= o.ones.n) : ((i - o.ones.from + 60) % 60 > 0 && (i - o.ones.from + 60) % 60 <= o.ones.n));
      const [ax, ay] = P(i, R - 3), [bx, by] = P(i, R - (i % 5 ? (gold ? 24 : 10) : 20)); s += `<line x1="${ax}" y1="${ay}" x2="${bx}" y2="${by}" stroke="${gold ? GOLD : INK}" stroke-width="${i % 5 ? (gold ? 6 : 1.6) : 3.4}" stroke-linecap="round"/>`; }
    for (let k = 1; k <= 12; k++) { const [x, y] = P(k * 5, R - 40); s += txt(x, y + 1, o.roman ? ttRom[k] : k, { size: o.roman ? (k === 8 || k === 12 ? 18 : 22) : 28 }); }
    if (o.arc) { const [a, b] = o.arc, r = R + 10, [ax, ay] = P(a, r), [bx, by] = P(b, r); const big = ((b - a + 60) % 60) > 30;
      s += `<path d="M${ax} ${ay}A${r} ${r} 0 ${big ? 1 : 0} ${o.arc[2] ? 0 : 1} ${bx} ${by}" fill="none" stroke="${GOLD}" stroke-width="5" marker-end="url(#cpaAh)"/>`; }
    if (o.ring) { const g = o.ring, n = g.all ? (g.dir < 0 ? 6 : 12) : g.n;   // back from 12: only 5 to 30, the "to" side
      for (let k = 1; k <= n; k++) { const mn = g.dir < 0 ? 60 - k * 5 : k * 5, [x, y] = P(mn, R + 38), last = g.ask && k === n;
        if (last) s += `<rect x="${x - 22}" y="${y - 18}" width="44" height="36" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>` + txt(x, y + 1, '?', { size: 22 });
        else s += `<rect x="${x - 21}" y="${y - 15}" width="42" height="30" rx="7" fill="#FFF3CC" stroke="${GOLD}" stroke-width="1.6"/>` + txt(x, y + 1, k * 5, { size: 18, fill: '#6E4300' }); } }
    if (o.onesAsk) { const [x, y] = P(o.onesAsk, far ? R + 74 : R + 38);   // one ring further out than the 5s, so the box never covers a label
      s += `<rect x="${x - 22}" y="${y - 18}" width="44" height="36" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.6"/>` + txt(x, y + 1, '?', { size: 22 }); }
    if (o.hands !== 'none') { const hm = ((h % 12) + m / 60) * 5, [hx, hy] = P(hm, R * .44), [mx, my] = P(m, R - 60), d = Math.abs(hm - m) % 60;
      const HB = `<line x1="${cx}" y1="${cy}" x2="${hx}" y2="${hy}" stroke="${BLUE}" stroke-width="14" stroke-linecap="round"/>`, HR = `<line x1="${cx}" y1="${cy}" x2="${mx}" y2="${my}" stroke="${RED}" stroke-width="7" stroke-linecap="round"/>`;
      s += Math.min(d, 60 - d) < 3 ? HR + HB : HB + HR; }   // hands close together: the short blue hand on top
    s += `<circle cx="${cx}" cy="${cy}" r="9" fill="${INK}"/>`;
    return svg(2 * C0, 2 * C0, s);
  }
  // a digital clock showing s (or empty boxes: h ':' mm)
  function ttDigital(s) {
    const w = Math.max(240, s.length * 40 + 60);
    return svg(w, 144, `<rect x="4" y="4" width="${w - 8}" height="122" rx="18" fill="#3b4a5a" stroke="${INK}" stroke-width="3"/><rect x="20" y="20" width="${w - 40}" height="90" rx="8" fill="#eef7e8"/>` + txt(w / 2, 68, s, { size: 60 }));
  }
  T.push({ id: 'tell-time', match(t, ctx) {
    ctx = ctx || {}; const el = ctx.el && ctx.el.querySelectorAll ? ctx.el : null, quick = ctx.mode === 'quick';
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase().replace(/^G/, ''), gn = G === 'K' ? 0 : +G;
    const tagEl = el ? el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s+/g, ' ').trim();
    // left out: claims, stories, elapsed time, 24-hour times, a.m. or p.m. choices, turns and angles, order, clocks to choose between
    if (/true or false|\bexplain|\bsays?\b|\bwho\b|\bwrong\b|\bright\?|correct|\bdraws\b|\border\b|earliest|latest|earlier|\blater\b|lasts|\bstarts?\b|\bends?\b|duration|24-hour|\bturns?\b|angle|degrees|timetable|\bbus\b|\btrain\b|how many (hours|days|minutes in)|minutes in|in a day|a\.m\. or p\.m\.|\bor p\.m\.|longer|shorter|faster|asleep|in the (morning|day) or|\b\d+ (minutes?|hours?) (after|before)\b|\bhours? after\b|\bafter \d|2 ways|another way|all the (clocks|ways)|the clock that|the clocks|same time|the same|pattern|next\?|\bbetter\b/i.test(t)) return null;
    const card = ctx.card || {}, cardAll = [card.tp || '', ...(card.make || []), ...(card.see || [])].join(' ');
    const R = ttRead(el), an = R.clocks.filter(q => q.hands), blank = R.clocks.filter(q => !q.hands);
    if (R.clocks.some(q => !q.ok)) return null;   // a hand off its mark, or the picture and its label do not agree
    const roman = R.clocks.some(q => q.roman);
    const named = /hour hand|minute hand/i.test(t), LH = named ? 'minute hand' : 'long hand', SH = named ? 'hour hand' : 'short hand';
    const out = (kind, make, see, qk, key) => ({ type: 'tell-time', kind, key, make: quick ? [] : make, see: quick ? [qk || see[0]] : see });
    const CL = (h, m, o) => () => qfBig(ttClock(h, m, Object.assign({ roman }, o || {})));
    const EMPTY = o => () => qfBig(ttClock(12, 0, Object.assign({ roman, hands: 'none' }, o || {})));
    const pad = m => String(m).padStart(2, '0'), rn = n => roman ? `${ttRom[n]} (${n})` : `${n}`;
    const fives = n => { const a = []; for (let k = 1; k < n; k++) a.push(k * 5); a.push('☐'); return a.join(', '); };
    // ---- the minute steps for a time h:m read in style st ('oc' | 'half' | 'qp' | 'qt' | 'past' | 'to' | 'dig')
    function minuteSee(h, m, st, pic) {
      if (st === 'dig' && m === 0) return { text: `The ${LH} points to ${rn(12)}. That is o’clock: 0 minutes.`, pic: pic({}) };
      if (st === 'oc') return { text: `The ${LH} points to ${rn(12)}. That is o’clock.`, pic: pic({}) };
      if (st === 'half') return { text: `The ${LH} points to ${rn(6)}. It has gone half way round: half past.`, pic: pic({ shade: [0, 30] }) };
      if (st === 'qp') return { text: `The ${LH} points to 3. It has gone a quarter of the way round: quarter past.`, pic: pic({ shade: [0, 15] }) };
      if (st === 'qt') return { text: `The ${LH} points to 9. It has a quarter of the way to go to 12: quarter to.`, pic: pic({ shade: [45, 60] }) };
      if (st === 'to') { const b = 60 - m, k = Math.floor(b / 5), r = b % 5;
        if (!r) return { text: `The ${LH} is on the left: the “to” side. Count back in 5s from 12 to it: ${fives(k)}.`, pic: pic({ ring: { dir: -1, n: k, ask: true }, shade: [30, 60] }) };
        if (!k) return { text: `The ${LH} is just before 12. Count back the small marks from 12 in 1s: ☐.`, pic: pic({ ones: { from: 0, n: r, back: true }, onesAsk: 60 - r }) };
        return { text: `Count back in 5s from 12: ${Array.from({ length: k }, (_, i) => (i + 1) * 5).join(', ')}. Then keep going back in 1s, one small mark at a time: ☐.`, pic: pic({ ring: { dir: -1, n: k }, ones: { from: 60 - k * 5, n: r, back: true }, onesAsk: 60 - b }) }; }
      const k = Math.floor(m / 5), r = m % 5;   // past, dig: count on from 12
      if (!r) return { text: `Count in 5s from 12 to the ${LH}: ${fives(k)}.`, pic: pic({ ring: { dir: 1, n: k, ask: true } }) };
      if (!k) return { text: `The ${LH} is just past 12. Count the small marks from 12 in 1s: ☐.`, pic: pic({ ones: { from: 0, n: r }, onesAsk: m }) };
      return { text: `Count in 5s from 12: ${Array.from({ length: k }, (_, i) => (i + 1) * 5).join(', ')}. Then count on the small marks in 1s: ☐.`, pic: pic({ ring: { dir: 1, n: k }, ones: { from: k * 5, n: r }, onesAsk: m }) };
    }
    function hourSee(h, m, st, pic) {
      if (m === 0) return { text: `Look at the ${SH}. Which number does it point to? That is the hour.` };
      if (m === 30 && /hour hand is between and/i.test(t)) return { text: `The ${SH} is halfway between 2 numbers. Which 2 numbers? Which one has it gone past? That is the hour.` };
      if (m === 30 && (st === 'half' || gn <= 1)) return { text: `The ${SH} is halfway between 2 numbers. Which number has it gone past? That is the hour.` };
      if (m === 30) return { text: `The ${SH} is halfway between 2 numbers. Which number has it gone past? That is the hour.` };
      if ((st === 'qt' || st === 'to') && m < 45) return { text: `The ${SH} is going to the next number. Which number? That is the hour it is going to.` };
      if (st === 'qt' || st === 'to') return { text: `The ${SH} is nearly at a number. Which number? That is the hour it is going to.` };
      if (m >= 50) return { text: `The ${SH} is nearly at a number, but not there yet. Which number has it gone past? That is the hour.` };
      if (m > 30) return { text: `The ${SH} is between 2 numbers. Which number has it gone past? That is the hour.` };
      if (m > 10) return { text: `The ${SH} is between 2 numbers. Which number has it gone past? That is the hour.` };   // "just past" only for about 1-10 minutes, as the cards do
      return { text: `The ${SH} has just gone past a number. Which number? That is the hour.` };
    }
    const sayLast = { oc: 'Say the time: ☐ o’clock.', half: 'Say the time: half past ☐.', qp: 'Say the time: quarter past ☐.', qt: 'Say the time: quarter to ☐.', past: 'Say the time: ☐ minutes past ☐.', to: 'Say the time: ☐ minutes to ☐.', dig: 'Write the hour, then :, then the minutes. The minutes always have 2 digits.' };
    // ---- 1. read the card's clock (one clock with hands, no other clock)
    const asks = /what time|^circle past or to\b|write the (digital )?time|write it on the digital|the time\b|circle the time|^it is half past|^it is \S+ o['’]clock/i.test(t) || /^It is half past\s*\.?$/i.test(t);
    let rd = null;
    if (an.length === 1 && blank.length === 0 && !R.dig.length && asks) rd = an[0];
    // the hands in words: "The long hand is on 12. The short hand is on 9." / "The short hand is between 3 and 4." / "the hour hand is near 5, the minute hand on 9"
    let fromWords = null;
    if (!rd && !R.clocks.length && !R.dig.length && /write the time|what time is it/i.test(t)) {
      const lm = /(?:long|minute) hand (?:is )?on (\d{1,2})/i.exec(t), sm = /(?:short|hour) hand (?:is |points )?(on|to|just past|between|near|nearly at) (\d{1,2})(?: and (\d{1,2}))?/i.exec(t);
      if (lm && sm) { const mm = (+lm[1] % 12) * 5, hn = +sm[2];
        let h = null; if (sm[1] === 'on' || sm[1] === 'to') h = mm === 0 ? hn : null; else if (sm[1] === 'just past') h = mm > 0 && mm < 30 ? hn : null;
        else if (sm[1] === 'between') h = sm[3] && +sm[3] === ttNext(hn) && mm > 0 ? hn : null; else h = mm > 30 ? (hn === 1 ? 12 : hn - 1) : null;
        if (h) { fromWords = { h, m: mm, lm: +lm[1], sm }; rd = { h, m: mm }; } }
    }
    if (rd) {
      const { h, m } = rd, rest = t.replace(/^.*?\?\s*/, '');
      let st = null;
      const choice = /circle the time|\bor\b.*\?|half past \d+ or|o['’]clock or/i.test(t);
      if (/^Circle past or to\. Write the hour\. quarter past quarter to$/i.test(t)) st = 'circlept';
      else if (/minutes past\s*(?:___)?\s*to\b|past\s+to\s*$/i.test(t)) st = 'pastto';
      else if (choice) st = 'choice';
      else if (/minutes past/i.test(rest)) st = 'past'; else if (/minutes to/i.test(rest)) st = 'to';
      else if (/quarter past/i.test(rest)) st = 'qp'; else if (/quarter to/i.test(rest)) st = 'qt';
      else if (/half past/i.test(rest)) st = /:\s*$/.test(t) ? 'half+dig' : 'half';
      else if (/o['’]clock/i.test(rest)) st = 'oc';
      else if (/digital|:\s*$|[ap]\.m\.\s*$/i.test(t)) st = 'dig';
      else st = 'free';
      // the card's words must fit the clock
      const fit = { oc: m === 0, half: m === 30, 'half+dig': m === 30, qp: m === 15, qt: m === 45, past: m > 0 && m <= 30, to: m >= 30 && m < 60, pastto: m > 0 && m !== 30 && m % 5 === 0, circlept: m === 15 || m === 45, dig: true, free: true, choice: true }[st];
      if (!fit) return null;
      if (/hour hand is between and/i.test(t) && m !== 30) return null;
      // the style the steps read in
      let sty = st;
      if (st === 'pastto') sty = m < 30 ? 'past' : 'to';
      if (st === 'half+dig') sty = 'half';
      if (st === 'free' || st === 'choice') { const ch = st === 'choice' ? t : t.replace(/^.*?(?:Circle the time\.?|\?)\s*/i, ''), chq = ch + (st === 'free' && !/\d{1,2}:\d\d/.test(card.tp || '') ? ' ' + (card.tp || '') : '');
        if (m === 0) sty = 'oc'; else if (m === 30 && (gn <= 1 || /half past/i.test(chq))) sty = 'half';
        else if (m === 15 && (gn <= 1 || /quarter/i.test(chq))) sty = 'qp'; else if (m === 45 && (gn <= 1 || /quarter/i.test(chq))) sty = 'qt';
        else if (/minutes to/i.test(ch) && m > 30) sty = 'to'; else if (/minutes past/i.test(ch)) sty = 'past';
        else sty = gn <= 1 ? (m <= 30 ? 'past' : 'to') : 'dig'; }
      if (sty === 'past' && m > 30 || sty === 'to' && m <= 30) return null;
      const P = o => CL(h, m, o), mk = [], see = [];
      if (st === 'pastto' || st === 'circlept') {   // the child picks past or to: the side is asked first, never told
        const side = m < 30 ? 1 : -1, k = (side > 0 ? m : 60 - m) / 5;
        mk.push({ text: `Set a geared clock to look like the card’s clock.`, pic: P({}) }, { text: `Turn the ${LH} to 12 the short way. ${st === 'pastto' ? 'Count in 5s.' : `Watch the ${SH} move too.`}` });
        see.push({ text: `Is the ${LH} on the right, the “past” side, or on the left, the “to” side?`, pic: P({}) });
        if (st === 'pastto') see.push({ text: `Count in 5s from 12 to the ${LH}, the short way: ${fives(k)}.`, pic: P({ ring: { dir: side, n: k, ask: true } }) });
        see.push({ text: `Past: which number has the ${SH} gone past? To: which number is it going to?` });
        see.push({ text: st === 'pastto' ? 'Say the time: ☐ minutes past or to ☐.' : 'Circle quarter past or quarter to. Write the hour: ☐.' });
        return out(st === 'pastto' ? 'read' : 'read-choice', mk, see, { text: `${see[0].text} ${see[1].text}`, pic: P({}) }, `${h}:${pad(m)}`);
      }
      if (fromWords) mk.push({ text: `Set a geared clock: the ${LH} on ${fromWords.lm}, the ${SH} ${fromWords.sm[1]} ${fromWords.sm[2]}${fromWords.sm[3] ? ` and ${fromWords.sm[3]}` : ''}.`, pic: P({}) });
      else mk.push({ text: `Set a geared clock to look like the card’s clock.`, pic: P({}) });
      if (sty === 'oc' || m === 0) mk.push({ text: `Put a finger on the ${SH}. Follow it to the number.` });
      else if (sty === 'half') mk.push({ text: `Turn the ${LH} back to 12. Now turn it slowly to 6 again: half way round. Watch the ${SH} move too.` });
      else if (sty === 'qp') mk.push({ text: `Turn the ${LH} back to 12. Now turn it to 3 again: a quarter of the way round. Watch the ${SH} move too.` });
      else if (sty === 'qt') mk.push({ text: `Turn the ${LH} on to 12. It goes a quarter of the way round. Watch the ${SH} move too.` });
      else if (sty === 'to') mk.push({ text: `Turn the ${LH} on to 12. ${!((60 - m) % 5) ? 'Count as it goes: in 5s past each number.' : 60 - m < 5 ? 'Count the small marks in 1s.' : 'Count every small mark it passes.'}` });
      else if (m < 5) mk.push({ text: `Turn the ${LH} back to 12. Turn it slowly on again to where it was. Count the small marks in 1s.` });
      else mk.push({ text: `Turn the ${LH} back to 12. Turn it slowly on again to where it was. Count as it goes${m % 5 ? ': in 5s past each number, then in 1s past the small marks' : ': in 5s past each number'}.` });
      see.push(minuteSee(h, m, sty, P), hourSee(h, m, sty, P));
      let last;
      if (st === 'pastto') last = `Is the ${LH} on the right, the “past” side, or on the left, the “to” side? Say the time: ☐ minutes past or to ☐.`;
      else if (st === 'choice') last = /Circle/i.test(t) ? 'Circle the time that matches.' : 'Say the time that matches.';
      else if (st === 'free') last = sty === 'dig' ? 'Say the hour, then the minutes past.' : 'Say the time.';
      else if (st === 'half+dig') last = 'Say the time: half past ☐. Half past is 30 minutes. Now write it: the hour, then :, then the minutes.';
      else if (/hour hand points to/i.test(t)) last = 'Write the number. Say the time: ☐ o’clock.';
      else last = sayLast[sty === 'dig' || st === 'dig' ? 'dig' : sty];
      if (st === 'dig' && sty !== 'dig') last = sayLast.dig;
      see.push({ text: last });
      const ms = see[0], qk = { text: `${ms.text} ${see[1].text}`, pic: ms.pic || P({}) };
      return out(fromWords ? 'hands-words' : st === 'choice' ? 'read-choice' : 'read', mk, see, qk, `${h}:${pad(m)}`);
    }
    // ---- 2. draw the hands: "Draw the hands. Show 20 minutes past 3." / "Show the time." (the card's digital clock) on the card's empty clock
    if (/^draw the hands\b/i.test(t) && an.length === 0 && blank.length <= 1) {
      let w = null;
      if (/show the time\.?$/i.test(t) && R.dig.length === 1) { const d = R.dig[0]; w = { h: d.h, m: d.m, say: 'dig', raw: d.s, fromDig: true }; }
      else { const sh = /\b(?:show|to show)\s+(.+?)\.?$/i.exec(t); if (sh && !R.dig.length) w = ttWords(sh[1]); }
      if (!w || /[ap]\.m\./i.test(t) && w.say !== 'dig') return null;
      const { h, m } = w; let sty = w.say;
      if (sty === 'dig') { if (m === 0) sty = 'oc'; else if (m === 30 && gn <= 1) sty = 'half'; }
      const ph = w.say === 'dig' ? w.raw.replace(/\s*[ap]\.?m\.?/i, '') : w.raw, mk = [], see = [], E = EMPTY;
      if (w.fromDig) mk.push({ text: `Read the digital clock: ${w.raw}. The hour is before the :. The minutes are after it.`, pic: () => ttDigital(w.raw) });
      mk.push({ text: `Take a geared clock. You will show ${ph}.`, pic: E({}) });
      let hourT;
      let minT;
      if (sty === 'oc') { mk.push({ text: `O’clock: where does the ${LH} go? Turn it there. Then turn the ${SH} to the hour.` });
        see.push({ text: `O’clock: the ${LH} has gone all the way round, back to the top. Where is that?`, pic: E({}) }); minT = `the ${LH} points to 12`; hourT = `the ${SH} points to ${h}`; }
      else if (sty === 'half') { mk.push({ text: `Half past: turn the ${LH} half way round from 12. The ${SH} moves half way to the next number.` });
        see.push({ text: `${w.say === 'dig' ? `${ph} is half past ${h}. ` : ''}Half past: the ${LH} goes half way round from 12. Where does it stop?`, pic: E({ shade: [0, 30] }) }); minT = `the ${LH} points to ${rn(6)}`; hourT = `the ${SH} is halfway between ${rn(h)} and ${rn(ttNext(h))}`; }
      else if (sty === 'qp') { mk.push({ text: `Quarter past: turn the ${LH} a quarter of the way round from 12.` });
        see.push({ text: `Quarter past: the ${LH} goes a quarter of the way round from 12. Where does it stop?`, pic: E({ shade: [0, 15] }) }); minT = `the ${LH} points to 3`; hourT = `the ${SH} has gone past ${h}: it is between ${h} and ${ttNext(h)}`; }
      else if (sty === 'qt') { mk.push({ text: `Quarter to: turn the ${LH} three quarters of the way round. A quarter is left to go to 12.` });
        see.push({ text: `Quarter to: the ${LH} is a quarter of the way before 12. Where is that?`, pic: E({ shade: [45, 60] }) }); minT = `the ${LH} points to 9`; hourT = `the ${SH} is nearly at ${w.to}`; }
      else if (sty === 'to') { const b = 60 - m; if (b % 5) return null;
        mk.push({ text: `Turn the ${LH} back from 12 in 5s: ${Array.from({ length: b / 5 }, (_, i) => (i + 1) * 5).join(', ')}.` });
        see.push({ text: `The “to” side is the left side. Count back in 5s from 12 to ${b}. Stop at that number.`, pic: E({ ring: { dir: -1, all: true }, shade: [30, 60] }) }); minT = `the ${LH} points to ${(12 - b / 5) || 12}`; hourT = `the ${SH} is nearly at ${w.to}`; }
      else { const k = Math.floor(m / 5), r = m % 5;   // past or digital
        mk.push({ text: `Turn the ${LH} from 12 in 5s: ${Array.from({ length: k }, (_, i) => (i + 1) * 5).join(', ')}${r ? `. Then ${r} small ${r === 1 ? 'mark' : 'marks'} more` : ''}.` });
        see.push({ text: `${w.say === 'dig' ? `${ph} is ${m} minutes past ${h}. ` : ''}Count in 5s from 12 to ${k * 5}.${r ? ` Then count on ${r} small ${r === 1 ? 'mark' : 'marks'}.` : ''} Stop there.`, pic: E({ ring: { dir: 1, all: true } }) });
        minT = r ? `the ${LH} points ${r} small ${r === 1 ? 'mark' : 'marks'} past ${k || 12}` : `the ${LH} points to ${k || 12}`;
        hourT = m <= 10 ? `the ${SH} has just gone past ${h}` : m === 30 ? `the ${SH} is halfway between ${h} and ${ttNext(h)}` : `the ${SH} has gone past ${h}: it is between ${h} and ${ttNext(h)}`; }
      see.push({ text: `${ph[0].toUpperCase() + ph.slice(1)}: ${minT}, and ${hourT}. Draw both hands: the ${LH} long and thin, the ${SH} short and thick.` });
      const qk = { text: see[see.length - 1].text, pic: E({}) };
      return out('draw', mk, see, qk, `${h}:${pad(m)}`);
    }
    // ---- 3. where the hands point at a time: "At quarter to 5, the minute hand points to . The hour hand is between and ."
    //         "Quarter past 3. The minute hand points to ." "At half past, where does the minute hand point? Circle." "The minute hand points to 3: how many minutes past?"
    if (an.length <= 1 && !R.dig.length) {
      let m; t = t.replace(/^Complete the sentences?\.\s*/i, '');
      if ((m = /^The minute hand points to (\d{1,2}): how many minutes past\??$/i.exec(t))) { const k = +m[1]; if (k < 1 || k > 11) return null;
        const see = [{ text: `Count in 5s from 12 to ${k}: ${fives(k)}.`, pic: EMPTY({ ring: { dir: 1, n: k, ask: true } }) }];
        return out('where', [{ text: `Take a geared clock. Turn the minute hand from 12 to ${k}. Count in 5s as it passes each number.`, pic: EMPTY({}) }], see.concat([{ text: 'How many minutes past is that?' }]), see[0], `${k * 5}`); }
      const wh = /(?:^At ([^,?]+?),?\s*(?:where|the minute hand)|^(Quarter past \d+|Quarter to \d+|Half past \d+)\. The minute hand)/i.exec(t);
      if (wh && /minute hand/i.test(t)) {
        const ph = (wh[1] || wh[2]).trim(); let w = ttWords(ph);
        if (!w) { const g = /^(o['’]clock|half past|quarter past|quarter to)$/i.exec(ph); if (!g) return null; const k = g[1].toLowerCase().replace(/’/, "'");
          w = { h: null, m: k === "o'clock" ? 0 : k === 'half past' ? 30 : k === 'quarter past' ? 15 : 45, say: k === "o'clock" ? 'oc' : k === 'half past' ? 'half' : k === 'quarter past' ? 'qp' : 'qt' }; }
        if (!['oc', 'half', 'qp', 'qt'].includes(w.say)) return null;
        const hourQ = /hour hand is between/i.test(t); if (hourQ && w.h == null) return null;
        const say = { oc: 'o’clock', half: 'half past', qp: 'quarter past', qt: 'quarter to' }[w.say];
        const rule = { oc: 'At o’clock the minute hand has gone all the way round, back to the top.', half: 'At half past the minute hand has gone half way round from 12.', qp: 'At quarter past the minute hand has gone a quarter of the way round from 12.', qt: 'At quarter to the minute hand has a quarter of the way to go to 12.' }[w.say];
        const mk = [{ text: `Take a geared clock. Start at 12 o’clock.`, pic: EMPTY({}) }, { text: `Turn the minute hand ${w.say === 'oc' ? 'all the way round' : w.say === 'half' ? 'half way round' : w.say === 'qp' ? 'a quarter of the way round' : 'three quarters of the way round'}.${w.say === 'qt' ? ' A quarter is left to 12.' : ''}` }];
        const qtr = gn >= 2 || /quarter/i.test((window.LESSON || {}).title || '') || w.say === 'qp' || w.say === 'qt';   // K, and G1 outside the quarter lessons: no quarters
        const see = [qtr ? { text: `Split the clock into 4 quarters. ${rule}`, pic: EMPTY({ quarters: w.say !== 'oc' }) } : { text: rule, pic: EMPTY(w.say === 'half' ? { shade: [0, 30] } : {}) }];
        see.push({ text: /Circle/i.test(t) ? 'Which number does it point to? Circle it.' : 'Which number does the minute hand point to?' });
        if (hourQ) see.push({ text: `${say[0].toUpperCase() + say.slice(1)} ${w.to || w.h}: ${w.say === 'qt' ? `it is not ${w.to} o’clock yet. The hour hand is nearly at ${w.to}` : `the hour hand has gone past ${w.h}`}. Which 2 numbers is it between?` });
        return out('where', mk, see, { text: `${rule} Which number does it point to?`, pic: see[0].pic }, `${w.m}`);
      }
    }
    // ---- 4. words to digital: "Write quarter to 9 in digits." "Half past 7 is 7: " "Write the digital time for quarter past 9 in the evening."
    //         "Circle the digital time for 20 minutes to 3." "41 minutes past 1 is minutes to 2."
    if (!R.clocks.length && !R.dig.length) {
      let m, w = null, kind = 'w2d', pick = false;
      if ((m = /^Write (.+?) in digits\.?$/i.exec(t)) || (m = /^Write the digital time for (.+?)(?: in the (?:morning|afternoon|evening)| at night)?\.(?:\s*[ap]\.m\.)?$/i.exec(t)) || (m = /^((?:Half|Quarter) past \d{1,2}|Quarter to \d{1,2}) is \d{1,2}:\s*$/i.exec(t))) w = ttWords(m[1]);
      else if ((m = /^Circle the digital time for (.+?)\.\s/i.exec(t))) { w = ttWords(m[1]); pick = true; }
      if (w && ['half', 'qp', 'qt', 'past', 'to', 'oc'].includes(w.say)) {
        const { h, m: mm } = w, k = mm / 5;
        if (mm % 5) return null;
        const mk = [{ text: `Set a geared clock to ${w.raw}.`, pic: CL(h, mm, {}) }, { text: `Turn the ${LH} back to 12. Turn it on again to where it was. Count in 5s.` }];
        const see = [];
        if (w.say === 'qt' || w.say === 'to') see.push({ text: `${w.raw[0].toUpperCase() + w.raw.slice(1)} is before ${w.to} o’clock. The ${SH} has not reached ${w.to} yet. Which number has it gone past? That is the hour.`, pic: CL(h, mm, {}) });
        else see.push({ text: `${w.raw[0].toUpperCase() + w.raw.slice(1)}: the hour is ${h}.`, pic: CL(h, mm, {}) });
        if (mm && (w.say === 'qt' || w.say === 'to')) see.push({ text: `${w.raw[0].toUpperCase() + w.raw.slice(1)}: 60 − ${60 - mm} = ☐. These are the minutes past.`, pic: CL(h, mm, { ring: { dir: 1, n: k, ask: true } }) });
        else if (mm) see.push({ text: `Count in 5s from 12 all the way to the ${LH}: ${fives(k)}. These are the minutes past.`, pic: CL(h, mm, { ring: { dir: 1, n: k, ask: true } }) });
        see.push({ text: pick ? 'Write the hour, then :, then the minutes. Circle that time.' : 'Write the hour, then :, then the minutes.' });
        const qk = { text: `${see[0].text} ${see[1] ? see[1].text : ''}`.trim(), pic: see[see.length > 1 ? 1 : 0].pic };
        return out(pick ? 'w2d-choice' : kind, mk, see, qk, `${h}:${pad(mm)}`);
      }
      if ((m = /^(?:Find the minutes to\.\s*)?(\d{1,2}) minutes past (\d{1,2}) is minutes to (\d{1,2})\b/i.exec(t)) && +m[1] > 30 && +m[1] < 60 && +m[3] === ttNext(+m[2])) {
        const a = +m[1], h = +m[2];
        const mk = [{ text: `Set a geared clock to ${a} minutes past ${h}.`, pic: CL(h, a, {}) }, { text: `Turn the ${LH} on to 12. Count the small marks it passes.` }];
        const see = [{ text: `1 hour is 60 minutes. The ${LH} is at ${a}. Count on to 60, the 12.`, pic: CL(h, a, { arc: [a, 60] }) }, { text: `60 − ${a} = ☐. That many minutes to ${m[3]}.` }];
        return out('past2to', mk, see, see[0], `${60 - a}`);
      }
    }
    // ---- 5. the digital clock in words: "Circle the time the digital clock shows. a) 15 minutes past 9 ..."
    if (R.dig.length === 1 && !R.clocks.length && /^Circle the time the digital clock shows/i.test(t)) {
      const d = R.dig[0], mk = [{ text: `Read the digital clock: ${d.s}.`, pic: () => ttDigital(d.s) }, { text: `Set a geared clock to ${d.s}. Count in 5s as the ${LH} turns from 12.` }];
      const see = [{ text: `The number before the : is the hour. The number after it is the minutes past.`, pic: () => ttDigital(d.s) }, { text: 'Find the words that say the same. Circle them.' }];
      return out('d2w-choice', mk, see, see[0], `${d.h}:${pad(d.m)}`);
    }
    return null;
  } });

  /* ---------------------------------------------------------------- money-calculation: add, subtract and give change with money (G1-G5)
     Qatari riyals (QR) and dirhams (dh): QR 1 = 100 dh. Kinds: total (add 2 to 4 prices or amounts), change (pay, then
     count up from the price to the money paid), left (has, spends: count up from what is spent to what there was), diff
     (the difference: count up from the smaller amount), total-change and total-left (add the prices first), gain-left (has,
     gets more, spends), times (the cost of 2 to 8 things at one price), share (share an amount equally), and columns (the
     card says "in columns": 1 dh, 10 dh coins and QR 1 notes stand for ones, tens and hundreds).
     Make it (always: play money is the model): put down the money biggest first; to subtract, play shop: put down the
     price and count up with coins to the next riyal, then with notes to the money paid; 100 dh is exchanged for QR 1.
     See it: a bar model (the total on top, the prices as parts) or an empty number line counting up from the price to the
     money paid, with an empty box over every jump. No step and no picture shows the answer. */
  const MC_A = String.raw`(?:\bQR ?(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d\d))?(?: and (\d{1,2}) ?dh\b)?|\b(\d{1,3}(?:,\d{3})+|\d{1,4}) ?(?:dh|dirhams?)\b)`;
  // the amounts in s, in order: {v: value in dh, lab: as written, dec: written with a point, at, end}
  function mcAmts(s) {
    const out = [];
    for (const m of s.matchAll(new RegExp(MC_A, 'g'))) {
      let v, lab, dec = false;
      if (m[1] != null) { const r = +m[1].replace(/,/g, ''); v = r * 100 + (m[2] != null ? +m[2] : 0) + (m[3] != null ? +m[3] : 0); dec = m[2] != null;
        lab = dec ? `QR ${m[1]}.${m[2]}` : m[3] != null ? `QR ${m[1]} and ${+m[3]} dh` : `QR ${m[1]}`; }
      else { v = +m[4].replace(/,/g, ''); lab = `${m[4]} dh`; }
      out.push({ v, lab, dec, at: m.index, end: m.index + m[0].length });
    }
    return out;
  }
  // play money for v dh, biggest first: notes QR 100, 50, 10, 5, 1; coins 50, 25, 10, 5, 1 dh
  function mcItems(v) {
    const out = []; let r = Math.floor(v / 100), c = v % 100;
    [100, 50, 10, 5, 1].forEach(q => { while (r >= q) { out.push({ dh: q * 100, note: true }); r -= q; } });
    [50, 25, 10, 5, 1].forEach(q => { while (c >= q) { out.push({ dh: q, note: false }); c -= q; } });
    return out;
  }
  const mcSum = a => a.reduce((x, y) => x + y, 0);
  // a bar model: o.whole (label, or '?'), o.parts [{v, lab}] (lab '?' for the unknown part); widths follow the values
  function mcBar(o) {
    const W = 600, x0 = 20, bw = W - 2 * x0, tot = o.wv || mcSum(o.parts.map(p => p.v)) || 1, n = o.parts.length;
    let ws = o.parts.map(p => Math.max(p.lab && / and /.test(p.lab) ? 104 : Math.max(80, String(p.lab).length * 12 + 16), bw * p.v / tot)); const k = bw / mcSum(ws); ws = ws.map(w => w * k);
    let s = '', y = 20;
    if (o.whole != null) { const q = o.whole === '?';
      s += `<rect x="${x0}" y="${y}" width="${bw}" height="56" rx="4" fill="${q ? '#FFF8E1' : '#E8F0FB'}" stroke="${q ? GOLD : BLUE}" stroke-width="3"/>` + txt(W / 2, y + 29, q ? '?' : cmNb(o.whole), { size: q ? 30 : 24, fill: q ? '#6E4300' : BLUE });
      y += 66; }
    let x = x0; const many = o.same && n >= 6;   // 6 or more equal parts: label the first only, a bracket names the parts
    o.parts.forEach((p, i) => { const q = p.lab === '?', c = q ? GOLD : i === 0 && !o.same ? RED : o.same ? RED : BLUE;
      if (many && i > 0 && !q) p = Object.assign({}, p, { lab: '' });
      s += `<rect x="${x}" y="${y}" width="${ws[i]}" height="56" rx="4" fill="${q ? '#FFF8E1' : c === RED ? '#FDECEC' : '#E8F0FB'}" stroke="${c}" stroke-width="3"/>`;
      const lab = q ? '?' : String(p.lab), two = !q && / and /.test(lab) && ws[i] < lab.length * 12 + 16;
      if (two) [lab.replace(/ and .*/, ' and'), lab.replace(/^.* and /, '')].forEach((r, k) => { s += txt(x + ws[i] / 2, y + 18 + k * 21, cmNb(r), { size: 17, fill: c }); });
      else s += txt(x + ws[i] / 2, y + 29, q ? '?' : cmNb(lab), { size: q ? 30 : many ? Math.min(18, Math.floor(ws[i] / (lab.length * 0.66))) : lab.length > 9 && ws[i] < 140 || ws[i] < lab.length * 11 + 8 ? 16 : 21, fill: q ? '#6E4300' : c });
      x += ws[i]; });
    if (many) { const k = o.parts.filter(p => p.lab !== '?').length, xe = x0 + mcSum(ws.slice(0, k)), yb = y + 66;
      s += `<path d="M${x0} ${yb}L${x0} ${yb + 10}L${xe} ${yb + 10}L${xe} ${yb}" fill="none" stroke="${INK}" stroke-width="2.4"/>` + txt((x0 + xe) / 2, yb + 32, `${k} parts`, { size: 20 });
      return svg(W, y + 124, s); }
    return svg(W, y + 76, s);
  }
  // an empty number line: stops (labels), equally spaced; jumps between them with empty boxes; cur: the jump being made (gold); back: jumps go left
  function mcLine(labs, cur, back, jl) {
    const n = labs.length - 1, W = 600, x0 = 70, X = i => back ? W - x0 - i * (W - 2 * x0) / n : x0 + i * (W - 2 * x0) / n, Y = 150;
    let s = defs + `<line x1="${x0 - 40}" x2="${W - x0 + 40}" y1="${Y}" y2="${Y}" stroke="${INK}" stroke-width="3"/>`;
    labs.forEach((l, i) => { const end = i === 0 || i === n, c = i === 0 ? RED : i === n ? BLUE : INK;
      s += `<line x1="${X(i)}" x2="${X(i)}" y1="${Y - 12}" y2="${Y + 12}" stroke="${INK}" stroke-width="${end ? 3.5 : 2.4}"/>`;
      if (l === '☐') { s += `<rect x="${X(i) - 40}" y="${Y + 18}" width="80" height="40" rx="6" fill="#fff" stroke="${INK}" stroke-width="2.4" stroke-dasharray="6 4"/>`; return; }   // where you land: an empty box
      const two = l.length > 10 && / and /.test(l), fs = two ? 18 : l.length > 8 ? 17 : 20;
      const rows = (two ? [l.replace(/ and .*/, ' and'), l.replace(/^.* and /, '')] : [l]).map(cmNb);
      rows.forEach((r, k) => { s += txt(X(i), Y + 34 + k * 20, r, { size: fs, w: end ? 800 : 600, fill: c }); }); });
    for (let i = 0; i < n; i++) { const a = X(i), b = X(i + 1), mx = (a + b) / 2, now = cur === i || cur === 'all', col = now ? GOLD : MUTE;
      s += `<path d="M${a} ${Y - 8}Q${mx} ${Y - 80} ${b} ${Y - 8}" fill="none" stroke="${col}" stroke-width="${now ? 4 : 3}" ${now ? 'marker-end="url(#cpaAh)"' : ''}/>`;
      if (jl) { const w = Math.max(68, jl[i].length * 12 + 16); s += `<rect x="${mx - w / 2}" y="${Y - 82}" width="${w}" height="34" rx="6" fill="${now ? '#FFE08A' : '#EEF1F5'}" stroke="${col}" stroke-width="2"/>` + txt(mx, Y - 64, cmNb(jl[i]), { size: 18, fill: now ? '#6E4300' : '#5F6B7A' }); }
      else s += `<rect x="${mx - 34}" y="${Y - 82}" width="68" height="34" rx="6" fill="#fff" stroke="${col}" stroke-width="2.4" stroke-dasharray="6 4"/>`; }
    return svg(W, labs.some(l => l.length > 10 && / and /.test(l)) ? 240 : 215, s);
  }
  // play money in columns: QR 1 notes, 10 dh coins and 1 dh coins (hundreds, tens, ones); counts [h, t, o]
  function mcPV(cnt, k) {
    const big = cnt[0] > 0, cw = 180, x0 = 20, hd = (k === 100 ? ['QR 100', 'QR 10', 'QR 1'] : ['QR 1', '10 dh', '1 dh']).slice(big ? 0 : 1), W = x0 * 2 + cw * hd.length, rows = Math.max(1, ...cnt.map(c => Math.ceil(c / 3)));
    const H = 60 + rows * 46 + 20; let s = '';
    hd.forEach((h, j) => { const x = x0 + j * cw, i = j + (big ? 0 : 1), note = k === 100 || i === 0, q = k === 100 ? [100, 10, 1][i] : 1;
      s += `<rect x="${x}" y="10" width="${cw}" height="40" fill="#EEF1F5" stroke="${INK}" stroke-width="2.4"/>` + txt(x + cw / 2, 31, cmNb(h), { size: 19 });
      s += `<rect x="${x}" y="50" width="${cw}" height="${H - 60}" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`;
      for (let n = 0; n < cnt[i]; n++) { const cx = x + 36 + (n % 3) * 54, cy = 74 + Math.floor(n / 3) * 46;
        if (note) s += `<rect x="${cx - 24}" y="${cy - 16}" width="48" height="32" rx="4" fill="#fff" stroke="${CM_NOTE[q]}" stroke-width="2.4"/>` + txt(cx, cy + 1, String(q), { size: 18, fill: CM_NOTE[q] });
        else s += `<circle cx="${cx}" cy="${cy}" r="19" fill="#eab98a" stroke="${INK}" stroke-width="1.8"/>` + txt(cx, cy + 1, i === 1 ? '10' : '1', { size: 15 }); } });
    return svg(W, H, s);
  }
  // a column sum: rows of digits (dirhams), op, an empty answer row; heads H T O
  function mcCols(a, b, op) {
    const L = Math.max(String(a).length, String(b).length), cw = 74, x0 = 90, W = x0 + L * cw + 40, hd = ['H', 'T', 'O'].slice(3 - L);
    let s = '';
    hd.forEach((h, i) => { s += txt(x0 + i * cw + cw / 2, 26, h, { size: 20, fill: '#5F6B7A' }); });
    const row = (v, y, c) => { const d = String(v).padStart(L, ' '); [...d].forEach((ch, i) => { if (ch !== ' ') s += txt(x0 + i * cw + cw / 2, y, ch, { size: 40, w: 800, fill: c }); }); };
    row(a, 74, RED); row(b, 134, BLUE); s += txt(x0 - 40, 134, op, { size: 40, w: 800 });
    s += `<line x1="${x0 - 60}" x2="${x0 + L * cw + 10}" y1="166" y2="166" stroke="${INK}" stroke-width="3"/>`;
    for (let i = 0; i < L; i++) s += `<rect x="${x0 + i * cw + 12}" y="178" width="${cw - 24}" height="52" rx="6" fill="#fff" stroke="#8893A0" stroke-width="2.4" stroke-dasharray="6 4"/>`;
    return svg(W, 250, s);
  }
  // copies of the same play money, one row each (the cost of n things at one price)
  function mcCopies(items, n) {
    const gx = 104, rh = 80, W = Math.max(300, items.length * gx + 40); let s = '';
    for (let r = 0; r < n; r++) items.forEach((it, i) => { s += cmItem(it, 20 + gx / 2 + i * gx, 46 + r * rh); });
    return svg(W, 12 + n * rh, s);
  }
  // the stops when counting up from a to b (dh): the next 10 dh (dirham problems only), the next riyal (100 dh), whole riyals, then the dirhams
  function mcStops(a, b, unit) {
    const st = [a]; let c = a; const u = unit || 1, push = v => { if (v > c && v <= b) { st.push(v); c = v; } };
    if (u === 100) { push(Math.ceil(c / 1000) * 1000); push(Math.floor(b / 1000) * 1000); push(b); return st; }   // whole riyals: next QR 10, the tens of riyals, then on
    if (u === 'dh') push(Math.ceil(c / 10) * 10);
    push(Math.ceil(c / 100) * 100); push(Math.floor(b / 100) * 100);
    if (u === 'dh') push(Math.floor(b / 10) * 10);
    push(b); return st;
  }
  T.push({ id: 'money-calculation', match(t, ctx) {
    const r = mcMatch(t, ctx || {}); if (r) r.make.concat(r.see).forEach(x => { x.text = x.text.replace(/\bQR (?=\d)/g, 'QR\u00a0').replace(/(\d) dh\b/g, '$1\u00a0dh'); });
    return r;
  } });
  function mcMatch(t, ctx) {
    const el = ctx.el && ctx.el.querySelector ? ctx.el : null, quick = ctx.mode === 'quick';
    const tagEl = el ? el.querySelector('.wtag') : null, tag = tagEl ? tagEl.textContent.trim() : '';
    if (tag && t.startsWith(tag)) t = t.slice(tag.length).trim();
    t = t.replace(/^[★\s]+/, '').replace(/\s+/g, ' ').trim();
    t = t.replace(/^Find the total: ((?:\d+, )+\d+) and (\d+) dh\.?$/i, (m, a, b) => a.split(', ').concat(b).map(x => `${x} dh`).join(' + ') + ' =');   // "Find the total: 10, 10 and 5 dh."
    if (/who has more|\d ?− ?\d+ ?= ?_* ?− ?\d|write: _* ?× ?_* ?=/i.test(t) || /(?:add|subtract)[-_ ]decimals/i.test(String((window.LESSON || {}).id || ''))) return null;   // compare first; take away twice (a subtract lesson); a times sentence to write; decimal columns
    if (!/\bQR ?\d|\d ?dh\b|\d dirhams?\b|= ?(?:dh|QR)\b/.test(t)) return null;
    // left out: claims, choices of things, estimates, fractions and percents, unknown prices, rates, savings, missing parts
    if (/true|false|\bsays?\b|explain|\bright\b|\bwrong\b|which|enough|estimate|\bround|about QR|nearest|halfway|times as|\d ?\/ ?\d|%|percent|budget|profit|cheaper|formula|expression|equation|\bweeks?\b|\bsaves?\b|missing|complete|bar model|could buy|can buy|circle (?:\d|all|two|three|coins|notes)|how many|\bper\b|\bkg\b|\bmeters?\b|\bmean\b|half|double|off the total|more than QR|\bQR ?\d+ more than|than the|ticket.*student|calculation|profit|owes?|\bif\b|\bdelivery|\bjoin|a day|for each|in a box|money box|these|count each|circle who|circle the group|more money:|, or\b|same as|square|cost of each|\b\d+(?:\.\d+)? (?:m|kg|g|cm|L|ml)\b|gets? (?:QR|\d)[^.]*change|how much (?:does|do|did) (?:the|a|an) [a-z ]+ cost\?|\?.*\?.*\?/i.test(t)) return null;
    if (/[×÷*]|\bx\b/.test(t) && !/each|how much do \d+ [a-z]+ cost/i.test(t)) return null;
    if (/\bcoins?\b|\bnotes? of\b.*\bnotes? of\b|\b\d+ ?dh, \d|QR ?\d+, QR/i.test(t)) return null;   // counting coins and notes (count-money), lists of money
    if (/\bnotes?\b/i.test(t.replace(/\b(?:with|pays?|pay with) (?:a |an )?QR ?\d+ note\b/gi, '').replace(/\b(?:\d+|two|three|four|five) notes of QR ?\d+/gi, ''))) return null;
    const cols = /in columns/i.test(t), back = /count back/i.test(t);
    if (/proportion/i.test(String((window.LESSON || {}).id || ''))) return null;   // proportion lessons: unit cost and scaling, a later type
    const G = String(ctx.grade || (window.LESSON || {}).grade || '').toUpperCase();
    // the words before the answer frame and the choices
    let cut = t.length; const cm = /\bCircle the (?:answer|total|change)\b/i.exec(t); if (cm) cut = Math.min(cut, cm.index);
    // an explicit sum in the words or the answer frame: "QR 5 + QR 2 =", "50 dh − 20 dh =", "30 − 22 = dh"; the story stops where it starts
    const N = String.raw`(?:${MC_A}|(\d{1,4})(?![\d.,]))`;
    const eqm = new RegExp(`${N}\\s*([+−-])\\s*${N}(?!\\s*[+−×÷-])`).exec(t);
    const miss = new RegExp(`(${MC_A})\\s*\\+\\s*(?:QR|dh)?\\s*=\\s*(${MC_A})`).exec(t);   // "32 dh + dh = 100 dh", "QR 4 and 65 dh + QR = QR 7"
    const chain = new RegExp(`^${MC_A}(?:\\s*\\+\\s*${MC_A}){2,3}\\s*=?`).exec(t);   // "QR 1 + 50 dh + 25 dh ="
    const fr = [eqm, miss, chain].filter(Boolean).map(m => m.index); if (fr.length) cut = Math.min(cut, ...fr);
    const qe = t.lastIndexOf('?') + 1; if (qe > 0 && qe < cut && /=/.test(t.slice(qe))) cut = qe;   // an answer frame after the question: "QR 3.29 × 5 = QR QR 20 − QR = QR"
    const story = t.slice(0, cut).replace(/\b(\d+|two|three|four|five) notes of QR ?(\d+)\b/gi, (m, n, q) => `QR ${cmN(n) * +q}`);
    const choose = !!cm, ask = story + (cm ? ' ' + cm[0] : '');
    const A = mcAmts(story);
    if (A.some(a => a.v > 10000 || a.v <= 0)) return null;   // past QR 100: a written method, not play money
    const qr0 = A.length && A.every(a => a.v % 100 === 0 && !/dh/.test(a.lab)), dh0 = A.length && A.every(a => /dh$/.test(a.lab) && !/QR/.test(a.lab));
    if (/\bneeds?\b|\bwants?\b/i.test(t) && !miss || /\b(?!dh\b)[a-z]{2,} = QR/.test(t)) return null;
    let eq = null;
    if (eqm) { const xa = mcAmts(eqm[0]); const op = eqm[6];
      if (xa.length === 2) eq = { a: xa[0].v, b: xa[1].v, la: xa[0].lab, lb: xa[1].lab, op };
      else if (eqm[5] && eqm[11]) { const u = /=\s*(dh|QR)\b/.exec(t.slice(eqm.index)); const k = u ? (u[1] === 'dh' ? 1 : 100) : (dh0 ? 1 : qr0 ? 100 : 0);
        if (k) eq = { a: +eqm[5] * k, b: +eqm[11] * k, la: k === 1 ? `${eqm[5]} dh` : `QR ${eqm[5]}`, lb: k === 1 ? `${eqm[11]} dh` : `QR ${eqm[11]}`, op, bare: true }; } }
    if (chain) { const xa = mcAmts(chain[0]); eq = { chain: xa.map(a => ({ v: a.v, lab: a.lab })), op: '+', a: xa[0].v, b: xa[1].v }; }
    const mA = miss ? mcAmts(miss[0]) : [];
    const picA = !A.length && !eq && !mA.length && el ? mcPicPrices(el) : [];
    if (!A.length && !eq && !mA.length && !picA.length) return null;
    const AL = A.concat(eq ? (eq.chain || [{ v: eq.a, lab: eq.la }, { v: eq.b, lab: eq.lb }]) : [], mA, picA);
    if (AL.some(a => a.v > 10000 || a.v <= 0)) return null;
    const dec = A.some(a => a.dec), allQR = AL.every(a => a.v % 100 === 0 && !/dh/.test(a.lab)), allDh = AL.every(a => /dh$/.test(a.lab) && !/QR/.test(a.lab));
    const unitOf = L => L.every(a => a.v % 100 === 0 && !/dh/.test(a.lab)) ? 100 : L.every(a => /dh$/.test(a.lab) && !/QR/.test(a.lab)) || (L.every(a => a.v <= 100) && L.some(a => /dh/.test(a.lab))) ? 'dh' : 1;
    let unit = unitOf(AL);
    const withPic = pp => { unit = unitOf(AL.concat(pp)); return pp; };   // prices read from the picture change how to count up
    const F = v => { if (unit === 'dh') return `${fmt(v)} dh`; if (dec) return v % 100 ? `QR ${Math.floor(v / 100)}.${String(v % 100).padStart(2, '0')}` : `QR ${v / 100}`;
      return v % 100 === 0 ? `QR ${v / 100}` : v < 100 ? `${v} dh` : `QR ${Math.floor(v / 100)} and ${v % 100} dh`; };
    const S = story;
    // the price items: "for QR 2 each" twice for "2 drinks"; "costs QR 3"; "buys a ball for QR 6"
    const W = '(?:\\d+|a|an|one|two|three|four|five|six|seven|eight)';
    const isPay = a => new RegExp(`pa(?:y|ys|id)(?: with)?(?: a| an)? $`, 'i').test(S.slice(Math.max(0, a.at - 16), a.at)) || /^ (?:for|to pay)\b/.test(S.slice(a.end, a.end + 7)) && /\bPay $/i.test(S.slice(Math.max(0, a.at - 4), a.at));
    const isHave = a => /\b(?:has|have|had|is)(?: a| an)? $/i.test(S.slice(Math.max(0, a.at - 8), a.at));
    const isGet = a => /\b(?:gives \w+|gets|earns|is given|finds)(?: a| an)? $/i.test(S.slice(Math.max(0, a.at - 22), a.at)) && !/change/i.test(S.slice(a.end, a.end + 8));
    const eachN = a => { const after = S.slice(a.end, a.end + 6); if (!/^ each\b/i.test(after)) return 1;
      const m = new RegExp(`\\b(${W}) [a-z]+(?: [a-z]+)? (?:for|at|cost)? ?$`, 'i').exec(S.slice(Math.max(0, a.at - 40), a.at)); if (m) return cmN(m[1]);
      const m2 = new RegExp(`^ each\\.? [^.?]*?\\b(?:buys|of|for) (${W}) [a-z]+`, 'i').exec(S.slice(a.end, a.end + 60)); return m2 ? cmN(m2[1]) : 0; };
    const askChange = /\bchange\b/i.test(ask) || cols && A.some(isPay), askLeft = /\bleft\b|\bnow\b/i.test(S), askTotal = /total|altogether|in all|how much (?:does|do|did) [A-Z]?\w+(?: \w+)? (?:spend|pay)\b|how much do they|add the money|find the cost of|how much do \d+ [a-z]+ cost|^add\b|\bspend\?/i.test(ask);
    const askDiff = /difference|how much more|how much less|who has more|count on to find|count up to subtract|^subtract\b|subtract the money/i.test(ask);
    const share = /\bshare\b.*\bequally|\bequally\b/i.exec(S);
    const out = (kind, make, see, qk, key) => key > 10000 ? null : ({ type: 'money-calculation', kind, key, make: quick ? [] : make, see: quick ? [qk || see[0]] : choose ? see.concat([{ text: 'Find your answer in the list. Circle it.' }]) : see });
    const row = v => () => cmRow(mcItems(v));
    const tooMany = v => mcItems(v).length > 12;

    // ---- the Make it steps that count up from lo to hi with coins and notes
    const upUnit = (lo, hi) => unit === 1 && dec && hi <= 100 ? 'dh' : unit;   // QR 0.45 to QR 1: like 45 dh to 100 dh
    const upSteps = (lo, hi, lHi) => {
      const su = upUnit(lo, hi), st = mcStops(lo, hi, su), o2 = [];
      for (let i = 1; i < st.length; i++) { const from = st[i - 1], to = st[i], L2 = i === st.length - 1 ? lHi : F(to);
        if (su === 'dh' && to % 100 === 0) o2.push(from % 10 ? `Add coins to make ${L2}.` : from % 100 ? `Add 10 dh coins to make ${L2}.` : `Add QR 1 notes to make ${L2}. Each is 100 dh.`);
        else if (to % 100 === 0 && from % 100 && Math.ceil(from / 100) * 100 === to) o2.push(i === st.length - 1 ? `Add coins to make ${L2}.` : `Add coins to make the next riyal, ${L2}.`);
        else if (to % 1000 === 0 && su === 100 && Math.ceil(from / 1000) * 1000 === to && from % 1000) o2.push(to - from === 100 ? `Add a note to make ${L2}.` : `Add QR 1 notes to make ${L2}.`);
        else if (to % 100 === 0) o2.push(`Add notes to make ${L2}.`);
        else if (to % 10 === 0 && from % 10) o2.push(`Add 1 dh coins to make ${L2}.`);
        else if (to % 10 === 0 && from % 10 === 0) o2.push(`Add 10 dh coins to make ${L2}.`);
        else o2.push(`Add coins to make ${L2}.`); }
      return o2;
    };
    // the dirhams added when counting up (the jumps that are not whole riyals) make 100 dh or more: one more exchange
    const upDh = (lo, hi) => { if (upUnit(lo, hi) !== 1) return 0; const st = mcStops(lo, hi, 1); let d = 0; for (let i = 1; i < st.length; i++) if (st[i] % 100 || st[i - 1] % 100) d += st[i] - st[i - 1]; return d; };
    // ---- count up from lo to hi: the Make it and See it steps (what: the change, what is left, the difference)
    const countUp = (lo, hi, lLo, lHi, what, first, paidAs) => {
      if (!(hi > lo)) return null;
      const st = mcStops(lo, hi, upUnit(lo, hi)), labs = st.map((v, i) => i === 0 ? lLo : i === st.length - 1 ? lHi : F(v));
      const make = [], see = [], dd = st.length > 2 ? upDh(lo, hi) : 0;
      make.push(first || { text: `Play shop. Put down ${lLo} in play money.`, pic: row(lo) });
      if (/change/.test(what)) make.push({ text: `${paidAs || 'The money paid'} is ${lHi}.`, pic: row(hi) });
      upSteps(lo, hi, lHi).forEach(x => make.push({ text: x }));
      if (dd >= 100) make.push({ text: `Put the coins you added together. Exchange 100 dh for a QR 1 note.` });
      make.push({ text: `Count the money you added. That is ${what}.` });
      if (dec && lo < 100 && hi <= 100) see.push({ text: `${lLo} is ${lo} dh.` });
      see.push({ text: `Draw a number line. Write ${lLo} at the start and ${lHi} at the end.`, pic: () => mcLine(labs, -1) });
      for (let i = 1; i < st.length; i++) see.push({ text: `Jump from ${labs[i - 1]} to ${labs[i]}. Write the jump in the box.`, pic: () => mcLine(labs, i - 1) });
      if (st.length > 2) see.push({ text: `Add the jumps.` });
      if (dd >= 100) see.push({ text: `100 dh or more? Exchange 100 dh for QR 1.` });
      const qk = { text: st.length > 2 ? `Count up from ${lLo} to ${lHi}: ${st.slice(1).map(v => F(v)).join(', then ')}. Add the jumps.` : `Count up from ${lLo} to ${lHi}. How big is the jump?`, pic: () => mcLine(labs, 'all') };
      return { make, see, qk };
    };
    // ---- take away by parts: riyals from riyals, dirhams from dirhams (hi and lo both have riyals; hi has dirhams)
    const takeParts = (hi, lo, lHi, lLo, startAs) => {
      const R = Math.floor(hi / 100), D = hi % 100, r = Math.floor(lo / 100), d = lo % 100, ex = d > D;
      const pv = [].concat(Array.from({ length: R }, () => ({ dh: 100, note: true })), Array.from({ length: Math.floor(D / 10) }, () => ({ dh: 10, note: false })), Array.from({ length: D % 10 }, () => ({ dh: 1, note: false })));
      const make = [{ text: `Put down ${lHi} in play money.${startAs ? ' ' + startAs : ''}`, pic: () => { const pn = pv.slice(0, R).concat(mcItems(D)); return cmRow(pv.length <= 12 ? pv : pn.length <= 12 ? pn : mcItems(hi)); } }];   // QR 1 notes, 10 dh and 1 dh coins when they fit
      if (r) make.push({ text: `Take away QR ${r} in notes.` });
      if (d && ex) make.push({ text: `Not enough dirhams. Exchange a QR 1 note for 100 dh in coins.` });
      if (d) make.push({ text: `Take away ${d} dh in coins.` });
      make.push({ text: `Count what is left.` });
      const see = [{ text: `Draw a bar model. The whole is ${lHi}. One part is ${lLo}. The other part is what is left.`, pic: () => mcBar({ whole: lHi, wv: hi, parts: [{ v: lo, lab: lLo }, { v: Math.max(hi - lo, hi * .2), lab: '?' }] }) }];
      if (ex) see.push({ text: `${D} dh is less than ${d} dh. Exchange QR 1 for 100 dh: QR ${R - 1} and ${D + 100} dh.` });
      see.push({ text: `Subtract the riyals: QR ${ex ? R - 1 : R} − QR ${r} = QR ☐.` });
      if (d) see.push({ text: `Subtract the dirhams: ${ex ? D + 100 : D} dh − ${d} dh = ☐ dh.` });
      return { make, see, qk: { text: `Subtract the riyals, then the dirhams.${ex ? ' Exchange QR 1 for 100 dh first.' : ''}`, pic: see[0].pic } };
    };
    // ---- take away in one unit (dirhams only or riyals only, no exchange): put down, take away, jump back on the line
    const takeAway = (hi, lo, lHi, lLo, what) => {
      if (unit !== 'dh' && unit !== 100 || tooMany(hi)) return null;
      const u = unit === 'dh' ? 1 : 100, a = String(hi / u), b = String(lo / u).padStart(a.length, '0');
      if ([...b].some((c, i) => +c > +a[i])) return null;
      const labs = [lHi, '☐'], jl = [`−${lLo}`];
      const dg = [...a].reverse(), qs = u === 1 ? [{ dh: 1, note: false }, { dh: 10, note: false }, { dh: 100, note: true }] : [{ dh: 100, note: true }, { dh: 1000, note: true }, { dh: 10000, note: true }];
      const pv = [].concat(...dg.map((c, i) => Array.from({ length: +c }, () => qs[i]))).reverse();   // one piece a digit: 50 dh is five 10 dh coins
      const make = [{ text: `Put down ${lHi} in play money.`, pic: () => cmRow(pv.length <= 12 ? pv : mcItems(hi)) }, { text: what ? `Take away ${lLo}, ${what}.` : `Take away ${lLo}.` }, { text: `Count what is left.` }];
      const see = [{ text: `Draw a number line. Write ${lHi} at the end.`, pic: () => mcLine(labs, -1, true, jl) }, { text: `Jump back ${lLo}. Write where you land.`, pic: () => mcLine(labs, 0, true, jl) }];
      return { make, see, qk: { text: `Start at ${lHi}. Take away ${lLo}.`, pic: see[0].pic } };
    };
    // ---- count back from hi by lo (the card says count back): riyals first, then the dirhams
    const countBack = (hi, lo, lHi, lLo) => {
      const r = Math.floor(lo / 100) * 100, d = lo % 100; if (!r || !d) return null;
      const labs = [lHi, '☐', '☐'], jl = [`−${F(r)}`, `−${d} dh`];
      const see = [{ text: `Draw a number line. Write ${lHi} at the end.`, pic: () => mcLine(labs, -1, true, jl) },
        { text: `Jump back ${F(r)}. Write where you land.`, pic: () => mcLine(labs, 0, true, jl) },
        { text: `Jump back ${d} dh more. Write where you land.`, pic: () => mcLine(labs, 1, true, jl) }];
      const make = [{ text: `Put down ${lHi} in play money.`, pic: row(hi) }, { text: `Take away ${F(r)} in notes.` },
        { text: `Exchange a QR 1 note for 100 dh in coins.` }, { text: `Take away ${d} dh.` }, { text: `Count what is left.` }].filter(x => hi % 100 < d || !/^Exchange/.test(x.text));
      return { make, see };
    };
    // ---- add the parts: Make it and See it (parts [{v, lab}]); chained: the frame adds the first two, then the next
    const chained = new RegExp(`\\d\\s*\\+\\s*\\d+\\s*=\\s*_*\\s*\\+\\s*\\d+\\s*=`).test(t);
    const addUp = (parts, wholeLab) => {
      const make = [], see = [], all = [].concat(...parts.map(p => mcItems(p.v))).sort((x, y) => y.dh - x.dh);
      const notes = all.filter(x => x.note), coins = all.filter(x => !x.note), cdh = mcSum(coins.map(x => x.dh)), lots = all.length > 12;
      const same = parts.every(p => p.v === parts[0].v) && parts.length > 2;
      if (same && (mcItems(parts[0].v).length > 6 || parts.length > 4)) make.push({ text: `Put down ${parts[0].lab} in play money.`, pic: row(parts[0].v) }, { text: `Picture ${parts.length} rows like this.` });
      else if (same) make.push({ text: `Put down ${parts[0].lab} in play money. Do it ${parts.length} times, one row each.`, pic: () => mcCopies(mcItems(parts[0].v), parts.length) });
      else parts.forEach((p, i) => make.push({ text: i === 0 ? `Put down ${p.lab} in play money.` : `Put down ${p.lab} next to it.`, pic: row(p.v) }));
      const pk = o => lots ? {} : { pic: () => cmRow(all, o) };   // past 12 pieces: no picture of all the money
      if (notes.length && coins.length) {
        make.push(Object.assign({ text: `Put the notes together. Count the riyals.` }, pk({ ring: i => i < notes.length })));
        make.push(Object.assign({ text: `Put the coins together. Count the dirhams.` }, pk({ ring: i => i >= notes.length })));
        if (cdh >= 100) make.push({ text: cdh >= 200 ? `Exchange each 100 dh for a QR 1 note.` : `100 dh or more? Exchange 100 dh for a QR 1 note.` });
      } else if (notes.length) make.push(Object.assign({ text: `Put the notes together, the biggest first. Count on.` }, pk()));
      else { make.push(Object.assign({ text: `Put the coins together, the biggest first. Count on.` }, pk()));
        if (cdh >= 100 && !allDh) make.push({ text: cdh >= 200 ? `Exchange each 100 dh for a QR 1 note.` : `100 dh or more? Exchange 100 dh for a QR 1 note.` }); }
      const andy = parts.some(p => / and /.test(p.lab));   // "QR 5 and 20 dh": one part a sentence
      const barTxt = same ? `Draw a bar model with ${parts.length} equal parts of ${parts[0].lab}. The whole is the total.`
        : andy && parts.length === 2 ? `Draw a bar model. One part is ${parts[0].lab}. The other part is ${parts[1].lab}. The whole is the total.`
        : andy ? `Draw a bar model. The parts are the ${parts.length} amounts. The whole is the total.`
        : `Draw a bar model. The parts are ${parts.map(p => p.lab).join(parts.length > 2 ? ', ' : ' and ').replace(/, ([^,]*)$/, ' and $1')}. The whole is the total.`;
      see.push({ text: barTxt, pic: () => mcBar({ whole: wholeLab || '?', parts: parts.map(p => ({ v: p.v, lab: p.lab })), same }) });
      const rs = parts.map(p => allDh ? 0 : Math.floor(p.v / 100)), ds = parts.map(p => allDh ? p.v : p.v % 100);
      if (same && parts.length > 2) {
        if (rs[0]) see.push({ text: ds[0] ? `Multiply the riyals: ${parts.length} × QR ${rs[0]} = QR ☐.` : `Multiply: ${parts.length} × QR ${rs[0]} = QR ☐.` });
        if (ds[0]) see.push({ text: `Multiply the dirhams: ${parts.length} × ${ds[0]} dh = ☐ dh.` });
      } else if (rs.some(x => x) && ds.some(x => x)) {
        see.push({ text: `Add the riyals: ${rs.map(x => `QR ${x}`).join(' + ')} = QR ☐.` });
        see.push({ text: `Add the dirhams: ${ds.map(x => `${x} dh`).join(' + ')} = ☐ dh.` });
      } else if (chained && parts.length === 3) {
        const u = rs.some(x => x) ? x => `QR ${x}` : x => `${x} dh`, v = rs.some(x => x) ? rs : ds, bx = rs.some(x => x) ? 'QR ☐' : '☐ dh';
        see.push({ text: `Add the first two: ${u(v[0])} + ${u(v[1])} = ${bx}.` }, { text: `Add ${u(v[2])} to that: ${bx} + ${u(v[2])} = ${bx}.` });
      } else if (rs.some(x => x)) see.push({ text: `Add: ${rs.map(x => `QR ${x}`).join(' + ')} = QR ☐.` });
      else see.push({ text: `Add: ${ds.map(x => `${x} dh`).join(' + ')} = ☐ dh.` });
      const dsum = same ? ds[0] * parts.length : mcSum(ds);
      if (rs.some(x => x) && dsum >= 100 && !allDh) see.push({ text: dsum >= 200 ? `Exchange each 100 dh for QR 1. Add them to the riyals.` : `Exchange 100 dh for QR 1. Add it to the riyals.` });
      else if (!rs.some(x => x) && dsum >= 100 && !allDh) see.push({ text: `Exchange 100 dh for QR 1.` });
      if (dec && dsum % 100) see.push({ text: `Write the total with a point: the riyals, a point, then the dirhams in 2 digits.` });
      // quick: start at the biggest and count on; past 10 and more than one digit that is not 0: add by place value
      const big = parts.slice().sort((x, y) => y.v - x.v), tie = big.length > 1 && big[0].v === big[1].v, num = p => /dh$/.test(p.lab) && !/QR/.test(p.lab) ? p.v : p.v / 100;
      const pvAdd = big.slice(1).some(p => num(p) > 10 && String(num(p)).replace(/0/g, '').length > 1 && mcItems(p.v).length > 1), hund = parts.some(p => num(p) >= 100);
      const start = `Start at ${big[0].lab}${tie ? '' : parts.length > 2 ? ', the biggest amount' : ', the bigger amount'}.`;
      const coinRow = !lots && (allDh || allQR) && !same && !pvAdd ? () => cmRow(all) : see[0].pic;   // quick coin totals: the coins in a row, biggest first
      const qk = { text: rs.some(x => x) && ds.some(x => x) ? `Add the riyals, then the dirhams.${dsum >= 100 ? ' Exchange 100 dh for QR 1.' : ''}` : same ? see[see.length - 1].text
        : pvAdd ? (hund ? `Add the hundreds, then the tens, then the ones.` : `Add the tens, then the ones.`) : `${start} Count on ${big.slice(1).map(p => p.lab).join(', then ')}.`, pic: coinRow };
      return { make, see, qk };
    };
    // ---- columns: 1 dh, 10 dh and QR 1 stand for ones, tens and hundreds
    const columns = (a, b, op, la, lb) => {
      const k = allQR ? 100 : 1; a /= k; b /= k;
      if (a >= 1000 || b >= 1000 || (op === '−' && b >= a)) return null;
      const cnt = v => [Math.floor(v / 100), Math.floor(v / 10) % 10, v % 10], ca = cnt(a), cb = cnt(b), mix = /QR/.test(la + lb) && k === 1;
      const [H, Tn, O] = k === 100 ? ['QR 100 notes', 'QR 10 notes', 'QR 1 notes'] : ['QR 1 notes', '10 dh coins', '1 dh coins'], one = x => 'a ' + x.replace(/s$/, '');
      const big = Math.max(a, b) >= 100;
      const make = [{ text: ca[1] || ca[2] ? `Make ${la} with ${big ? `${H}, ${Tn} and ${O}` : `${Tn} and ${O}`}.` : `Put down ${la}: ${ca[0] === 1 ? one(H) : `${ca[0]} ${H}`}.`, pic: () => mcPV(ca, k) }];
      if (op === '+') { make.push({ text: `Make ${lb} the same way, under it.`, pic: () => mcPV(cb, k) });
        make.push({ text: `Put the ${O} together. 10 or more? Exchange ten of them for ${one(Tn)}.` });
        make.push({ text: `Put the ${Tn} together. 10 or more? Exchange ten of them for ${one(H)}.` });
        make.push({ text: `Count the money.` }); }
      else {   // one exchange a step; take away the digits of lb: "Take away 7 coins of 1 dh."
        const nm = (i, n) => k === 100 ? `${n} note${n > 1 ? 's' : ''} of QR ${[100, 10, 1][i]}` : i === 0 ? `${n} note${n > 1 ? 's' : ''} of QR 1` : `${n} coin${n > 1 ? 's' : ''} of ${i === 1 ? 10 : 1} dh`;
        const ex1 = ca[2] < cb[2], tensNow = ca[1] - (ex1 ? 1 : 0) + (ex1 && ca[1] === 0 ? 10 : 0);
        make.push({ text: `Take away ${lb}. Start with the ${O}.` });
        const theH = ca[0] === 1 ? 'the ' + H.replace(/s$/, '') : one(H);
        if (ex1 && ca[1]) make.push({ text: `Not enough ${O}. Exchange ${one(Tn)} for ten ${O}.` });
        else if (ex1) make.push({ text: `Not enough ${O} and no ${Tn}. Exchange ${theH} for ten ${Tn}.` }, { text: `Exchange ${one(Tn)} for ten ${O}.` });
        if (cb[2]) make.push({ text: `Take away ${nm(2, cb[2])}.` });
        if (ca[0] && tensNow < cb[1]) make.push({ text: `Not enough ${Tn}. Exchange ${one(H)} for ten ${Tn}.` });
        if (cb[1] || cb[0]) make.push({ text: `Take away ${[cb[1] ? nm(1, cb[1]) : '', cb[0] ? nm(0, cb[0]) : ''].filter(Boolean).join(', then ')}.` });
        make.push({ text: `Count what is left.` }); }
      const see = [];
      if (mix) see.push({ text: `Write both amounts in dirhams: QR 1 is 100 dh.` });
      see.push({ text: `Write ${a} above ${b}. Line up the ones.`, pic: () => mcCols(a, b, op) });
      const ord = `the ones, then the tens${big ? ', then the hundreds' : ''}`, d = (v, i) => Math.floor(v / [100, 10, 1][i]) % 10;
      const work = [];
      if (op === '+') { const c1 = d(a, 2) + d(b, 2) >= 10, c2 = d(a, 1) + d(b, 1) + (c1 ? 1 : 0) >= 10;
        work.push({ text: `Add ${ord}.` });
        if (c1 || c2) work.push({ text: `10 or more in a column? Exchange ${[c1 ? '10 ones for 1 ten' : '', c2 ? '10 tens for 1 hundred' : ''].filter(Boolean).join(', and ')}.` }); }
      else { const e1 = d(a, 2) < d(b, 2), e2 = d(a, 1) - (e1 ? 1 : 0) < d(b, 1);
        if (e1 && d(a, 1) === 0) work.push({ text: `Not enough ones on top, and no tens. Exchange 1 hundred for 10 tens.` }, { text: `Exchange 1 ten for 10 ones.` });
        else if (e1) work.push({ text: `Not enough ones on top? Exchange 1 ten for 10 ones.` });
        if (e2 && !(e1 && d(a, 1) === 0)) work.push({ text: `Not enough tens on top? Exchange 1 hundred for 10 tens.` });
        work.push({ text: `Subtract ${ord}.` }); }
      see.push(...work);
      if (/QR and dh/.test(t)) see.push({ text: `Write the dirhams as riyals and dirhams: 100 dh is QR 1.` });
      return { make, see, qk: { text: work.map(x => x.text).join(' '), pic: see.find(x => x.pic).pic } };
    };

    // ---- the missing amount: "32 dh + dh = 100 dh" (how much more makes QR 1), "QR 4 and 65 dh + QR = QR 7"
    if (miss) {
      if (mA.length !== 2 || A.some(a => a.v !== mA[0].v && a.v !== mA[1].v) || tooMany(mA[1].v)) return null;
      const more = /how much more|still need/i.test(story);
      const c = countUp(mA[0].v, mA[1].v, mA[0].lab, mA[1].lab, more ? 'how much more you need' : 'the missing amount', { text: `Put down ${mA[0].lab} in play money.`, pic: row(mA[0].v) });
      if (!c) return null;
      c.make.splice(1, 0, { text: `Count up to ${mA[1].lab}.` });
      return out('missing', c.make, c.see, c.qk, mA[1].v - mA[0].v);
    }
    // ---- share: "5 friends share QR 15 and 50 dh equally"
    if (share) {
      const m = new RegExp(`\\b(${W}) [a-z]+(?: [a-z]+)? share\\b`, 'i').exec(S); if (!m || A.length !== 1) return null;
      const n = cmN(m[1]), v = A[0].v; if (!(n >= 2 && n <= 10) || v % n || tooMany(v)) return null;
      const r = Math.floor(v / 100), d = v % 100, rl = r % n;
      const nts = mcItems(r * 100), D2 = d + rl * 100, cu = D2 % (10 * n) === 0 ? 10 : 1;   // one idea a step: piles, exchange, share
      const make = [{ text: `Put down ${A[0].lab} in play money.`, pic: row(v) }, { text: `Make ${n} piles.` }];
      if (r && nts.some(x => x.dh > 100)) make.push({ text: `Exchange ${nts.length === 1 ? `the QR ${nts[0].dh / 100} note` : 'the notes'} for ${r <= 20 ? 'QR 1 notes' : 'QR 10 notes and QR 1 notes'}.` });
      if (r) make.push({ text: `Share the notes into the piles, one at a time.` });
      if (rl) make.push({ text: `Exchange each QR 1 note left over for ${cu === 10 ? '10 coins of 10 dh' : '100 dh in coins'}.` });
      if (d && mcItems(d).some(x => x.dh !== cu)) make.push({ text: `Exchange the coins for ${cu} dh coins.` });
      if (D2) make.push({ text: `Share the coins into the piles, one at a time.` });
      make.push({ text: `Count the money in one pile.` });
      const see = [{ text: `Draw a bar model: ${A[0].lab} in ${n} equal parts.`, pic: () => mcBar({ whole: A[0].lab, parts: Array.from({ length: n }, (_, i) => ({ v: 1, lab: i === 0 ? '?' : '' })), same: true }) }];
      if (r) see.push({ text: rl ? `Share the riyals: QR ${r} ÷ ${n} = QR ☐, with QR ${rl} left over.` : `Share the riyals: QR ${r} ÷ ${n} = QR ☐.` });
      if (rl) see.push({ text: `Exchange the QR ${rl} left over for ${rl * 100} dh.` });
      if (d || rl) see.push({ text: `Share the dirhams: ${d + rl * 100} dh ÷ ${n} = ☐ dh.` });
      return out('share', make, see, { text: see[1] ? see.slice(1).map(x => x.text).join(' ') : see[0].text, pic: see[0].pic }, v / n);
    }
    // ---- the prices and amounts in the story, by role
    const pay = A.filter(isPay), have = A.filter(a => isHave(a) && !isPay(a)), gets = A.filter(a => isGet(a) && !isPay(a) && !isHave(a));
    const used = new Set([...pay, ...have, ...gets]), rest = A.filter(a => !used.has(a));
    const parts = []; for (const a of rest) { const k = eachN(a); if (!k || k > 8) return null; for (let i = 0; i < k; i++) parts.push({ v: a.v, lab: a.lab }); }
    const nbuy = new RegExp(`\\bbuys? (${W})(?: [a-z]+)?\\b`, 'i').exec(S), nB = nbuy ? cmN(nbuy[1]) : 0;
    if (nB >= 2 && parts.length === rest.length) { if (parts.length !== 1 || nB > 8) return null; for (let i = 1; i < nB; i++) parts.push({ v: parts[0].v, lab: parts[0].lab }); }
    const cof = /\bcost of (\d+) [a-z]+|how much do (\d+) [a-z]+ cost/i.exec(S);
    const cn = cof ? +(cof[1] || cof[2]) : 0;
    if (cof && parts.length === 1 && /^(?:1|one|a|an) [a-z]+(?: [a-z]+){0,2} costs\b/i.test(S) && cn >= 2 && cn <= 8) for (let i = 1; i < cn; i++) parts.push({ v: parts[0].v, lab: parts[0].lab });
    if (parts.some(p => tooMany(p.v))) return null;
    const P = p => ({ v: p.v, lab: p.lab });

    // ---- change: pay, then count up (one price, or add the prices first)
    const boxU = ps => unit === 'dh' ? '☐ dh' : dec || unit === 100 ? 'QR ☐' : ps.some(p => p.v % 100) ? 'QR ☐ and ☐ dh' : 'QR ☐';   // the empty answer box, with its unit
    // count up from an unknown total (an empty box on the line) to hi: Make it steps and the See it line
    const upFrom = (cost, hi, lHi, what) => {
      const st = mcStops(cost, hi, upUnit(cost, hi)), labs = st.map((v, i) => i === 0 ? '☐' : i === st.length - 1 ? lHi : F(v)), dd = st.length > 2 ? upDh(cost, hi) : 0;
      const make = upSteps(cost, hi, lHi).map(x => ({ text: x }));
      if (dd >= 100) make.push({ text: `Put the coins you added together. Exchange 100 dh for a QR 1 note.` });
      make.push({ text: `Count the money you added. That is ${what}.` });
      return { make, pic: () => mcLine(labs, 'all') };
    };
    const notesOf = /\b(\d+|two|three|four|five) notes of QR ?(\d+)\b/i.exec(t);   // "2 notes of QR 10": count them first
    if (askChange && (!askTotal || pay.length || have.length === 1)) {
      let paid = pay[0] || (have.length === 1 && askChange ? have[0] : null), prices = parts;
      if (!paid && eq && eq.op !== '+') { paid = { v: eq.a, lab: eq.la }; prices = [{ v: eq.b, lab: eq.lb }]; }
      if (!paid && !prices.length) return null;
      if (!prices.length && el) { const pp = mcPicPrices(el); if (pp.length >= 1 && pp.length <= 3) prices = withPic(pp.map(P)); }
      if (!paid || !prices.length || prices.length > 4 && !prices.every(p => p.v === prices[0].v) || prices.length > 8 || pay.length > 1 || gets.length) return null;
      if (eq && eq.op !== '+' && !eq.bare && (eq.a !== paid.v || (prices.length === 1 && eq.b !== prices[0].v))) return null;
      const cost = mcSum(prices.map(p => p.v)); if (cost >= paid.v || tooMany(paid.v)) return null;
      const paidAs = pay.includes(paid) || !have.includes(paid) ? 'the money paid' : 'the money at the start';
      if (prices.length === 1) {
        if (cols) { const c = columns(paid.v, cost, '−', paid.lab, prices[0].lab); return c ? out('columns', c.make, c.see, c.qk, paid.v - cost) : null; }
        const c = countUp(cost, paid.v, prices[0].lab, paid.lab, 'the change', null, paidAs === 'the money paid' ? 'The money paid' : 'The money at the start'); return c ? out('change', c.make, c.see, c.qk, paid.v - cost) : null; }
      const a = addUp(prices), same = prices.every(p => p.v === prices[0].v), u = upFrom(cost, paid.v, paid.lab, 'the change');
      const make = a.make.concat([{ text: `That is the total cost. Count up from it to ${paid.lab}, ${paidAs}.` }], u.make);
      const see = [{ text: `Draw a bar model. The whole is ${paid.lab}, ${paidAs}. The parts are the ${same ? 'cost' : 'prices'} and the change.`, pic: () => mcBar({ whole: paid.lab, wv: paid.v, parts: prices.map(P).concat([{ v: Math.max(paid.v - cost, paid.v * .18), lab: '?' }]), same }) },
        { text: same ? `Find the total cost: ${prices.length} × ${prices[0].lab} = ${boxU(prices)}.` : `Add the prices: ${prices.map(p => p.lab).join(' + ')} = ${boxU(prices)}. That is the total cost.` },
        { text: `Count up from the total cost to ${paid.lab}. That gap is the change.`, pic: u.pic }];
      return out(same && prices.length > 1 ? 'times-change' : 'total-change', make, see, { text: `${see[1].text} ${see[2].text}`, pic: see[0].pic }, paid.v - cost);
    }
    // ---- left: has, spends (take away, or count up), or has, gets more, spends
    if (askLeft && !have.length && !pay.length && eq && eq.op !== '+' && /has this money/i.test(S) && parts.length === 1 && parts[0].v === eq.b) have.push({ v: eq.a, lab: eq.la });
    if (askLeft && have.length === 1 && !pay.length) {
      const H = have[0]; let spent = parts;
      if (!spent.length && eq && eq.op !== '+' && eq.a === H.v) spent = [{ v: eq.b, lab: eq.lb }];
      if (!spent.length && gets.length && gets.length <= 3) { const a = addUp([P(H)].concat(gets.map(P))); return out('total', a.make, a.see, a.qk, H.v + mcSum(gets.map(g => g.v))); }   // "Amna has 57 dh. She gets 6 dh. Then she gets 5 dh."
      if (!spent.length && el) { const pp = mcPicPrices(el); if (pp.length === 1) spent = withPic(pp.map(P)); }
      if (!spent.length || spent.length > 3 && !spent.every(p => p.v === spent[0].v) || spent.length > 8 || gets.length > 1) return null;
      const cost = mcSum(spent.map(p => p.v));
      if (gets.length) {   // "Saad has QR 15. Mom gives Saad QR 12. Then Saad buys a ball for QR 17."
        const G1 = gets[0]; if (spent.length !== 1 || cost >= H.v + G1.v) return null;
        const a = addUp([P(H), P(G1)]);
        const make = a.make.concat([{ text: `Take away ${spent[0].lab} from the money. Exchange a note for smaller money when you need to.` }, { text: `Count the money that is left.` }]);
        const see = [{ text: `Draw a bar model. The parts are ${H.lab} and ${G1.lab}. The whole is all the money.`, pic: () => mcBar({ whole: '?', parts: [P(H), P(G1)] }) },
          { text: `Add: ${H.lab} + ${G1.lab} = ${boxU([H, G1])}.` }, { text: `Take away ${spent[0].lab} from that total.` }];
        return out('gain-left', make, see, { text: `${see[1].text} ${see[2].text}`, pic: see[0].pic }, H.v + G1.v - cost);
      }
      if (cost >= H.v || tooMany(H.v)) return null;
      if (spent.length === 1) {
        if (cols) { const c = columns(H.v, cost, '−', H.lab, spent[0].lab); return c ? out('columns', c.make, c.see, c.qk, H.v - cost) : null; }
        if (H.v > 100 && H.v % 100 && cost >= 100 && !dec) { const c = takeParts(H.v, cost, H.lab, spent[0].lab, 'That is the money at the start.'); return out('subtract', c.make, c.see, c.qk, H.v - cost); }
        const tw = takeAway(H.v, cost, H.lab, spent[0].lab, 'the money spent');
        if (tw && !notesOf) return out('take-away', tw.make, tw.see, tw.qk, H.v - cost);
        const c = countUp(cost, H.v, spent[0].lab, H.lab, 'what is left', { text: `Put down ${spent[0].lab} in play money. That is the money spent.`, pic: row(cost) });
        if (!c) return null;
        c.make.splice(1, 0, { text: `Count up to ${H.lab}, the money there was at the start.` });
        if (notesOf) { const n = cmN(notesOf[1]), q = `QR ${notesOf[2]}`, sum = Array(n).fill(q).join(' + ');
          if (n * +notesOf[2] * 100 === H.v && n <= 5) { c.make.unshift({ text: `Put down ${n} notes of ${q}. Count them: ${sum} = QR ☐.`, pic: row(H.v) }); c.see.unshift({ text: `Add the notes: ${sum} = QR ☐.` }); } }
        return out('left', c.make, c.see, c.qk, H.v - cost); }
      const a = addUp(spent), u = upFrom(cost, H.v, H.lab, 'what is left'), same = spent.every(p => p.v === spent[0].v);
      const make = a.make.concat([{ text: `That is the money spent. Count up from it to ${H.lab}.` }], u.make);
      const see = [{ text: `Draw a bar model. The whole is ${H.lab}. The parts are the money spent and what is left.`, pic: () => mcBar({ whole: H.lab, wv: H.v, parts: spent.map(P).concat([{ v: Math.max(H.v - cost, H.v * .18), lab: '?' }]), same }) },
        { text: same ? `Find the money spent: ${spent.length} × ${spent[0].lab} = ${boxU(spent)}.` : `Add the money spent: ${spent.map(p => p.lab).join(' + ')} = ${boxU(spent)}.` }, { text: `Count up from that to ${H.lab}. That gap is what is left.`, pic: u.pic }];
      return out(same ? 'times-left' : 'total-left', make, see, { text: `${see[1].text} ${see[2].text}`, pic: see[0].pic }, H.v - cost);
    }
    if (pay.length || have.length > 2 || gets.length || askChange || askLeft) return null;
    // ---- difference: count up from the smaller amount (or count back, in columns, or take away when the card subtracts)
    if (askDiff || (eq && eq.op !== '+' && !askTotal)) {
      let two = A.length === 2 ? A.map(P) : eq ? [{ v: eq.a, lab: eq.la }, { v: eq.b, lab: eq.lb }] : null;
      if (!two && have.length === 2) two = have.map(P);
      if (!two || two[0].v === two[1].v) return null;
      if (eq && (eq.a !== Math.max(two[0].v, two[1].v) || eq.b !== Math.min(two[0].v, two[1].v))) return null;
      two.sort((x, y) => y.v - x.v); const [hi, lo] = two; if (tooMany(hi.v)) return null;
      if (cols) { const c = columns(hi.v, lo.v, '−', hi.lab, lo.lab); return c ? out('columns', c.make, c.see, c.qk, hi.v - lo.v) : null; }
      const upCue = /difference|how much more|how much less|count on|count up|who has/i.test(ask);
      if (!upCue && !back && !dec && hi.v > 100 && hi.v % 100 && lo.v >= 100) { const c = takeParts(hi.v, lo.v, hi.lab, lo.lab); return out('subtract', c.make, c.see, c.qk, hi.v - lo.v); }   // "Subtract the money": riyals from riyals, dirhams from dirhams
      if (!upCue && !back && eq && A.length === 0) { const tw = takeAway(hi.v, lo.v, hi.lab, lo.lab, ''); if (tw) return out('take-away', tw.make, tw.see, tw.qk, hi.v - lo.v); }   // "QR 7 − QR 3 =": take away
      const c = countUp(lo.v, hi.v, lo.lab, hi.lab, 'the difference', { text: `Put down ${lo.lab} in play money. It is the smaller amount.`, pic: row(lo.v) });
      if (!c) return null;
      c.make.splice(1, 0, { text: `Count up to ${hi.lab}, the bigger amount.` });
      if (back) { const b = countBack(hi.v, lo.v, hi.lab, lo.lab); if (!b) return null; return out('diff-back', b.make, b.see, { text: `${b.see[1].text} ${b.see[2].text}`, pic: b.see[0].pic }, hi.v - lo.v); }
      return out('diff', c.make, c.see, c.qk, hi.v - lo.v);
    }
    // ---- total: add 2 to 4 amounts
    if (askTotal || (eq && eq.op === '+')) {
      let ps = parts.length ? parts : have.length === 2 ? have.map(P) : [];
      if (eq && eq.op === '+' && !eq.chain) { const e2 = [{ v: eq.a, lab: eq.la }, { v: eq.b, lab: eq.lb }];
        if (!ps.length || (ps.length === 2 && mcSum(ps.map(p => p.v)) === eq.a + eq.b)) ps = e2; else if (ps.length !== 2 && !(ps.length > 2 && ps[0].v === eq.a && ps[1].v === eq.b)) return null; }
      let fromPic = false;
      if (!ps.length && el && !A.length) { const pp = mcPicPrices(el); if (pp.length >= 2 && pp.length <= 3) { ps = withPic(pp.map(P)); fromPic = true; } }
      if (eq && eq.chain && !ps.length) ps = eq.chain;
      if (ps.length < 2 || ps.length > 4 && !ps.every(p => p.v === ps[0].v) || ps.length > 8 || ps.length !== A.length + (parts.length - rest.length) && !eq && !fromPic) return null;
      if (cols && ps.length === 2) { const c = columns(ps[0].v, ps[1].v, '+', ps[0].lab, ps[1].lab); return c ? out('columns', c.make, c.see, c.qk, ps[0].v + ps[1].v) : null; }
      const a = addUp(ps); const same = ps.length > 2 && ps.every(p => p.v === ps[0].v);
      return out(same ? 'times' : 'total', a.make, a.see, a.qk, mcSum(ps.map(p => p.v)));
    }
    return null;
  }
  // the prices on the card's own picture: price tags only ("QR 2" "and 20 dh", "63 dh", "QR 8 and 50 dh"), or []
  function mcPicPrices(el) {
    const svgs = [...el.querySelectorAll('svg')].filter(x => !(x.closest && x.closest('.cpa-pill, .cpa-chips, .ps-layer, .answer, button, .pm')) && !(x.parentElement && x.parentElement.closest && x.parentElement.closest('svg')));
    if (svgs.length !== 1) return [];
    const ts = [...svgs[0].querySelectorAll('text')].map(x => x.textContent.trim()).filter(Boolean);
    if (!ts.length || ts.some(s => !/^(?:QR \d+(?: and)?|and \d+ dh|\d+ dh|QR \d+ and \d+ dh)$/.test(s))) return [];
    return mcAmts(ts.join(' ').replace(/\band (\d+ dh)/g, 'and $1'));
  }

  /* ==== TYPES 1-10 of the 19 Dec phase (Tim's main project): new T.push blocks go ABOVE this line ==== */

  /* ==== TYPES 11-20 of the 19 Dec phase (Tim's other account): new T.push blocks go ABOVE this line ==== */

  /* ---------------------------------------------------------------- API */
  // the problem's own words (no answers, no buttons), as text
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
