/* New numbers in the slide: "Round 73 to the nearest 10." with or without its number line (kit for newnums.js; read README.md first).
   Levels: 1 = 2-digit numbers, 2 = 3-digit, 3 = 4-digit, 4 = 5 or 6-digit; a halfway 5 comes from level 2 up. */
(function (reg) { if (typeof module !== 'undefined' && module.exports) module.exports = reg; else reg(window.AwsajNewNums.core); })(function (C) {
  'use strict';
  const { fmt, tokens, boxHTML, pick } = C, num = s => +String(s).replace(/,/g, '');
  const text = h => h.replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
  const up = (n, p) => Math.floor(n / p + .5) * p, NAME = { 10: 'tens', 100: 'hundreds', 1000: 'thousands' };
  const level = n => n < 100 ? 1 : n < 1000 ? 2 : n < 10000 ? 3 : n < 1000000 ? 4 : 0;

  // the number line: only lines and number labels, every label a step of the line; { lo, step, n, gap: the label left out (the number to place) }
  function line(svg, P, n) {
    if ((svg.replace(/<\/\w+>/g, '').match(/<\w+/g) || []).some(t => !/^<(?:svg|line|text)$/.test(t))) return null;
    const T = [...svg.matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map(m => m[1]); if (T.some(t => !/^[\d,]+$/.test(t))) return null;
    const lo = Math.floor(n / P) * P, vs = T.map(num); if (vs.some(v => v < lo || v > lo + P || (v - lo) % (P / 10)) || !vs.includes(lo) && !vs.includes(lo + P)) return null;
    return { svg, lo, gap: vs.length > 3 && !vs.includes(n) };                  // the label of the number itself is left out: its place stays the same
  }
  const redraw = (l, lo) => l.svg.replace(/(<text[^>]*>)([\d,]+)(<\/text>)/g, (m, a, v, z) => a + fmt(num(v) - l.lo + lo) + z);

  function read(at) {
    const all = at.blocks.map(b => text(b.html.replace(/<span[^>]*class="[^"]*\bjbox\b[\s\S]*$/, ' '))).join(' '), m = /Round ([\d,]+) to the nearest (10|100|1,000|1000)\b/.exec(all); if (!m) return null;
    const n = num(m[1]), P = num(m[2]), D = { n, P, key: n + '|' + P, how: [] }; let box = 0;
    for (const b of at.blocks) {
      if (/^<svg/.test(b.html)) { const l = line(b.html, P, n); if (!l || /<svg/.test(b.html.slice(5))) return null; D.how.push({ k: 'svg', l }); D.line = l; continue; }
      if (/\bwtag\b/.test(b.cls)) { if (/\d/.test(text(b.html)) && !new RegExp('nearest ' + m[2]).test(text(b.html))) return null; D.how.push(null); continue; }
      const tok = tokens(b.html); let nBox = 0;
      for (const t of tok) if (t.t === 'n') { if (t.box) { if (t.v !== null && t.v !== up(n, P)) return null; nBox++; } else if (t.v !== n && t.v !== P) return null; } else if (t.t === 'o' && t.v !== '=') return null;
      if (/<(?:svg|img|table|aw-)|class="s(?:ch|pick)/.test(b.html) || tok.some(t => t.t === 'h' && /[≈]/.test(t.raw) && 0)) return null;
      if (/(?:round|nearest|rounds|to|the|is|[★☆.:=≈,]|\s)*/i.exec(text(tok.filter(t => t.t === 'h').map(t => t.raw).join(' ')))[0].length < text(tok.filter(t => t.t === 'h').map(t => t.raw).join(' ')).length) return null;
      box += nBox; D.how.push({ k: 'txt', tok });
    }
    if (box !== 1 || n % P === 0) return null;
    D.harder = Math.log10(n) + ((n % P) === P / 2 ? .3 : 0); D.lv = level(n); if (!D.lv) return null; D.lo = P === 10 ? 1 : P === 100 ? 2 : 3; D.hi = 4; return D;
  }
  function make(D, lv) {
    const { P } = D, max = [0, 99, 999, 9999, 99999][lv], min = [0, 11, 101, 1001, 10001][lv]; let n, lo;
    lo = Math.floor((min + Math.random() * (max - min)) / P) * P; if (lo < P && P > 10 || lo < min - P) return null;
    if (D.line && D.line.gap) n = lo + D.n % P;                                    // the picture has one empty place: the number goes there
    else { const s = P / 10, d = pick(lv === 1 ? [1, 2, 3, 6, 7, 8, 9] : [1, 2, 3, 4, 5, 6, 7, 8, 9]); n = lo + d * s + (P > 10 && !D.line ? Math.floor(Math.random() * s) : 0); }
    if (n < min || n > max || n === D.n) return null;
    const hi = lo + P, r = up(n, P), half = lo + P / 2, up1 = r === hi, N = fmt(n), R = fmt(r), pl = NAME[P], other = fmt(up1 ? lo : hi), mid = n === half;
    const blocks = D.how.map(h => !h ? null : h.k === 'svg' ? redraw(h.l, lo) : h.tok.map(t => t.t !== 'n' ? t.raw : t.box ? boxHTML(t, r) : fmt(t.v === D.n ? n : t.v)).join(''));
    const ln = { k: 'line', lo, hi, step: P / 10, jumps: [] }, near = mid ? `${N} is halfway. Halfway rounds up.` : `${N} is closer to ${R}.`;
    return { key: n + '|' + P, blocks, answers: [R], goal: `${N} to the nearest ${fmt(P)}`, eqs: [`${N} rounds to ${R}`], plain: `Round ${N} to the nearest ${fmt(P)} = ${R}`,
      harder: Math.log10(n) + (mid ? .3 : 0),
      tools: { best: [{ k: 'rounding', n, place: P }, { k: 'numberline', lo, hi, step: P / 10, mark: n }], hands: [], see: [{ k: 'numberline', lo, hi, step: P / 10, mark: n }] },
      talk: { intro: `In this problem we round ${N} to the nearest ${fmt(P)}.`, point: `${N} is between ${fmt(lo)} and ${fmt(hi)}. Halfway is ${fmt(half)}. ${near}`,
        steps: [`Find the two ${pl}: ${fmt(lo)} and ${fmt(hi)}.`, `Find halfway: ${fmt(half)}.`, near, `Write ${R}.`],
        idea: `${N} is between *${fmt(lo)} and ${fmt(hi)}*. / ${mid ? 'Halfway rounds up.' : `It is closer to ${R}.`}`, last: `${N} rounds to [${R}].`,
        ask: `Which two ${pl} is ${N} between?`, no: `Writes ${other}: the ${mid ? 'halfway number was rounded down' : 'wrong ' + pl.slice(0, -1)}.`, fix: mid ? `${fmt(half)} is halfway. Halfway rounds up.` : `Which is closer to ${N}: ${fmt(lo)} or ${fmt(hi)}?`,
        tier: `Give the two ${pl}: ${fmt(lo)} and ${fmt(hi)}. Students point to the closer one.`, why: mid ? 'Halfway always rounds up.' : `${N} is ${n < half ? 'less' : 'more'} than halfway, so it rounds ${n < half ? 'down' : 'up'}.`,
        hands: [`Make a number line on the table from ${fmt(lo)} to ${fmt(hi)}.`, `Put a counter on ${N}.`, 'Move it to the closer end.'], draw: [`Draw a number line from ${fmt(lo)} to ${fmt(hi)}.`, `Mark halfway: ${fmt(half)}.`, `Mark ${N}.`],
        show: [[`${N} is between ${fmt(lo)} and ${fmt(hi)}.`, ln], [`Halfway is ${fmt(half)}. ${near}`, ln], [`So ${N} rounds to ${R}.`, [`${N} rounds to ${R}`]]] } };
  }
  C.kit('place', { read, make });
});
