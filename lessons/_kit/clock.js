/* The ONE analog clock drawing (Tim, 4 Dec): the JS twin of lessons/_kit/clock.py (same geometry and numbers; keep the two
   in step). Documented in handoff/picture-fixes/MANIPULATIVES.md.

     clockSVG(h, m, opts) -> an <svg> string
     opts: size (CSS length or px number, default '3.5cm', the paper minimum), hands (false = blank face), hourHand,
           minuteHand (false = leave that hand off), numbers (false = ticks only), hourCol, minCol, face, label.

   Rules: large numbers 1 to 12 drawn last with a white halo, so a hand never hides a digit; hands stop short of the number
   ring; the hour hand is thick (11) and clearly shorter (40) than the minute hand (5.5, 62) and moves with the minutes;
   60 minute ticks, the 5-minute ticks longer. Works in the browser (window.AwsajClock) and in Node (module.exports). */
(function (root) {
  const INK = '#222', HOUR_COL = '#1f3a93', MIN_COL = '#B3261E';
  const pt = (c, r, deg) => { const a = (deg - 90) * Math.PI / 180; return [c + r * Math.cos(a), c + r * Math.sin(a)]; };
  const f = v => v.toFixed(2);

  function clockSVG(h = 3, m = 0, o = {}) {
    const size = o.size == null ? '3.5cm' : o.size, w = typeof size === 'number' ? size + 'px' : size;
    const c = 100, hands = o.hands !== false, nums = o.numbers !== false;
    const label = o.label || `clock showing ${h}:${String(m).padStart(2, '0')}`;
    const out = [`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="${w}" height="${w}" role="img" aria-label="${label}" class="aclock">`,
      `<circle cx="${c}" cy="${c}" r="94" fill="${o.face || 'white'}" stroke="${INK}" stroke-width="5"/>`];
    for (let i = 0; i < 60; i++) {
      const five = i % 5 === 0, [x1, y1] = pt(c, 90, i * 6), [x2, y2] = pt(c, five ? 80 : 85, i * 6);
      out.push(`<line x1="${f(x1)}" y1="${f(y1)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${INK}" stroke-width="${five ? 3.2 : 1.4}" stroke-linecap="round"/>`);
    }
    if (hands) {
      const hm = (h % 12) * 30 + m * 0.5, mm = m * 6;
      if (o.minuteHand !== false) { const [x, y] = pt(c, 62, mm); out.push(`<line x1="${c}" y1="${c}" x2="${f(x)}" y2="${f(y)}" stroke="${o.minCol || MIN_COL}" stroke-width="5.5" stroke-linecap="round"/>`); }
      if (o.hourHand !== false) { const [x, y] = pt(c, 40, hm); out.push(`<line x1="${c}" y1="${c}" x2="${f(x)}" y2="${f(y)}" stroke="${o.hourCol || HOUR_COL}" stroke-width="11" stroke-linecap="round"/>`); }
      out.push(`<circle cx="${c}" cy="${c}" r="6.5" fill="${INK}"/>`);
    }
    if (nums) for (let n = 1; n <= 12; n++) {
      const [x, y] = pt(c, 66, n * 30);
      out.push(`<text x="${f(x)}" y="${f(y)}" text-anchor="middle" dominant-baseline="central" font-family="Andika, Lexend, Arial, sans-serif" font-weight="700" font-size="24" fill="${INK}" stroke="white" stroke-width="5" paint-order="stroke" stroke-linejoin="round">${n}</text>`);
    }
    out.push('</svg>');
    return out.join('');
  }
  root.AwsajClock = { clockSVG };
  if (typeof module !== 'undefined' && module.exports) module.exports = { clockSVG };
})(typeof window !== 'undefined' ? window : globalThis);
