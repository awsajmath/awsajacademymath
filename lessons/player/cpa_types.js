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

  /* ---------------------------------------------------------------- API */
  // the problem's own words (no answers, no buttons), as text
  function words(el) {
    const c = el.cloneNode(true); c.querySelectorAll('.answer, .kd, .bar, .badge, button, svg, .pm, style, script').forEach(x => x.remove());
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
