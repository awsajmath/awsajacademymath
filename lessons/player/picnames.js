/* A name for each picture on a slide (audit #38, 26 Dec), so a screen reader says what it is instead of reading loose numbers.
   The name is the kind of picture and the words and numbers printed in it, never the answer: a picture inside a hidden answer
   says only that it is the answer picture. A picture that has a name keeps it.
   Attributes only (role, aria-label): nothing on the screen changes. */
(function () {
  if (window.AwsajPicNames) return;
  const PLACE = /^(millions|thousands|hundreds|tens|ones|tenths|hundredths|thousandths)$/i;
  const LONG = 160;

  const words = svg => [...svg.querySelectorAll('text')].filter(t => !t.closest('[aria-hidden="true"], [visibility="hidden"], .answer, .aval') && t.style.display !== 'none')
    .map(t => ({ s: t.textContent.replace(/\s+/g, ' ').trim(), y: Math.round(+t.getAttribute('y') || 0) })).filter(w => w.s);

  function kind(svg, W) {
    if (W.filter(w => PLACE.test(w.s)).length > 1) return 'Place value chart';
    const nums = W.filter(w => /^\d{1,2}$/.test(w.s)).map(w => +w.s);
    if (svg.classList.contains('aclock') || nums.length === 12 && nums.every(n => n > 0 && n < 13) && new Set(nums).size === 12 && svg.querySelector('circle')) return 'Clock';
    const rows = {}; W.forEach(w => { if (/^[\d,.\-−]+$/.test(w.s)) (rows[w.y] = rows[w.y] || []).push(w); });
    const row = Object.values(rows).some(r => r.length > 2);
    if (row && svg.querySelectorAll('line').length > 3 && !svg.querySelector('rect:not([width="100%"])')) return 'Number line';
    return 'Picture';
  }

  function name(svg) {
    if (svg.closest('.answer, .aval, .a')) return 'Answer picture';
    const W = words(svg), k = kind(svg, W); let t = W.map(w => w.s).join(', ');
    if (t.length > LONG) t = t.slice(0, LONG).replace(/, [^,]*$/, '') + ' and more';
    return t ? `${k}. It shows: ${t}` : k;
  }

  function run(root) {
    (root || document).querySelectorAll('section[data-sec] svg').forEach(s => {
      if (s.parentElement.closest('svg') || s.closest('button, a, [aria-hidden="true"]')) return;
      if (s.hasAttribute('aria-label') || s.hasAttribute('aria-labelledby') || s.getAttribute('aria-hidden') === 'true' || s.querySelector(':scope > title')) return;
      s.setAttribute('role', 'img'); s.setAttribute('aria-label', name(s)); });
    (root || document).querySelectorAll('section[data-sec] img:not([alt])').forEach(i => { i.alt = 'Picture'; });
  }

  window.AwsajPicNames = { run, name };
  // after the lesson is up, so the first slide is never held back by it
  const go = () => run(document);
  if (window.requestIdleCallback) requestIdleCallback(go, { timeout: 4000 }); else setTimeout(go, 1500);
})();
