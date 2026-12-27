/* Planned tools, part 1 (the three model tools of lessons/_kit/handoff/fable/TOOL_SPECS.md, now built): base10 (base-ten
   blocks mat), fractionstrips (fraction wall), countmat (counting mat). Shared helpers, loaded by tools.js after tk/tk.js,
   tk/w1a.js and tk/w2.js and before those tool files; adds tk/p1.css. Additive: the shell (tk.js) is not changed.
   Gives: English number words (Tim, 27 Nov: English only), speech for counting (the browser's own speech, no network),
   the counting mat's pictures (the tools2.js pictures plus the kinds the lessons name: duck, frog, shell, strawberry ...),
   A NEW tool has no old tool to wrap: each tool file registers its key straight into LESSON_TOOLS_EXTRA (it opens the kit
   window whether "New tools (beta)" is on or off). */
(function () {
  'use strict';
  const TK = window.AwsajTK; if (!TK || window.AwsajP1) return;
  const ME = (document.currentScript && document.currentScript.src) || '';
  if (ME && !document.querySelector('link[href*="tk/p1.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = ME.replace(/p1\.js(\?.*)?$/, 'p1.css'); (document.head || document.documentElement).appendChild(l);
  }
  /* ---------- number words (English) */
  const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen',
    'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  function words(n) {
    n = Math.round(Math.abs(n));
    if (n < 20) return ONES[n];
    if (n < 100) return TENS[Math.floor(n / 10)] + (n % 10 ? '-' + ONES[n % 10] : '');
    if (n < 1000) return ONES[Math.floor(n / 100)] + ' hundred' + (n % 100 ? ' and ' + words(n % 100) : '');
    if (n < 1000000) return words(Math.floor(n / 1000)) + ' thousand' + (n % 1000 ? (n % 1000 < 100 ? ' and ' : ' ') + words(n % 1000) : '');
    return String(n);
  }
  // ordinal names of a fraction's parts: halves, thirds, quarters, fifths ... twentieths, twenty-fourths
  const ORD = { 1: 'whole', 2: 'half', 3: 'third', 4: 'quarter', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 11: 'eleventh', 12: 'twelfth',
    13: 'thirteenth', 14: 'fourteenth', 15: 'fifteenth', 16: 'sixteenth', 17: 'seventeenth', 18: 'eighteenth', 19: 'nineteenth' };
  const ORDT = { 20: 'twentieth', 30: 'thirtieth', 40: 'fortieth', 50: 'fiftieth', 60: 'sixtieth', 70: 'seventieth', 80: 'eightieth', 90: 'ninetieth', 100: 'hundredth' };
  function ordinal(d) {
    if (ORD[d]) return ORD[d];
    if (ORDT[d]) return ORDT[d];
    if (d < 100) return TENS[Math.floor(d / 10)] + '-' + (ORD[d % 10] === 'half' ? 'second' : ORD[d % 10] === 'quarter' ? 'fourth' : ORD[d % 10]);
    return d + 'th';
  }
  const partWord = (d, n) => d === 1 ? (n === 1 ? 'whole' : 'wholes') : n === 1 ? ordinal(d) : d === 2 ? 'halves' : ordinal(d) + 's';
  /* ---------- speech: the browser's own voice; a tool passes on = false to stay quiet */
  function say(text, on) {
    if (!on) return false;
    const S = window.speechSynthesis, U = window.SpeechSynthesisUtterance; if (!S || !U) return false;
    try { S.cancel(); const u = new U(String(text)); u.lang = 'en-US'; u.rate = 0.9; S.speak(u); return true; } catch (e) { return false; }
  }
  /* ---------- pictures for the counting mat: tools2.js ICON first, then these (100 × 100 box, edge #1d2a3a = the kit ink) */
  const E = '#1d2a3a', SW = 'stroke="' + E + '" stroke-width="4"';
  const disc = (c, extra = '') => `<circle cx="50" cy="50" r="38" fill="${c}" ${SW}/>${extra}`;
  const MORE = {
    counter: c => disc(c, `<circle cx="50" cy="50" r="26" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4"/>`),
    marble: c => disc(c, `<ellipse cx="37" cy="36" rx="11" ry="7" fill="#fff" opacity=".7" transform="rotate(-30 37 36)"/><path d="M30 64q20 12 40-6" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="5"/>`),
    dot: c => `<circle cx="50" cy="50" r="30" fill="${c}" ${SW}/>`,
    bead: c => disc(c, `<circle cx="50" cy="50" r="11" fill="#fff" ${SW}/>`),
    button: c => disc(c, `<circle cx="50" cy="50" r="27" fill="none" stroke="${E}" stroke-width="2" opacity=".5"/>${[[40, 40], [60, 40], [40, 60], [60, 60]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" fill="${E}"/>`).join('')}`),
    coin: c => disc(c, `<circle cx="50" cy="50" r="28" fill="none" stroke="${E}" stroke-width="2" stroke-dasharray="3 4"/>`),
    cookie: c => disc(c, [[36, 38], [60, 34], [56, 60], [38, 62], [66, 50]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" fill="#5a3416"/>`).join('')),
    stone: c => `<path d="M16 58c-4-20 14-36 34-36 22 0 38 12 36 32-2 18-18 28-38 26-18-2-30-8-32-22z" fill="${c}" ${SW}/><path d="M34 44q8-6 16-4" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="4"/>`,
    raisin: c => `<path d="M24 50c0-18 12-30 26-30s26 12 26 30-12 30-26 30-26-12-26-30z" fill="${c}" ${SW}/><path d="M38 38q10 8 4 22M58 34q-6 14 4 26" fill="none" stroke="${E}" stroke-width="2.5" opacity=".6"/>`,
    date: c => `<ellipse cx="50" cy="52" rx="22" ry="38" fill="${c}" ${SW}/><path d="M42 26q8 26 0 52" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="4"/><path d="M50 14v-8" stroke="${E}" stroke-width="4"/>`,
    beanbag: c => `<rect x="14" y="18" width="72" height="64" rx="22" fill="${c}" ${SW}/><path d="M14 50h72M50 18v64" stroke="#fff" stroke-opacity=".5" stroke-width="3" stroke-dasharray="5 5"/>`,
    pompom: c => `<g fill="${c}" ${SW}>${Array.from({ length: 12 }, (_, i) => { const a = i * Math.PI / 6; return `<circle cx="${50 + 26 * Math.cos(a)}" cy="${50 + 26 * Math.sin(a)}" r="14"/>`; }).join('')}</g><circle cx="50" cy="50" r="26" fill="${c}"/>`,
    bun: c => `<path d="M12 66c0-26 18-42 38-42s38 16 38 42z" fill="${c}" ${SW} stroke-linejoin="round"/><rect x="12" y="64" width="76" height="14" rx="6" fill="${c}" ${SW}/>${[[34, 44], [50, 36], [66, 46]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="3" ry="2" fill="#fff8e0"/>`).join('')}`,
    duck: c => `<path d="M20 60c0-14 12-22 30-20l6-14c4-10 22-10 26 2 2 6 0 10-4 14l10 4-12 4c4 26-10 36-30 36-18 0-26-10-26-26z" fill="${c}" ${SW} stroke-linejoin="round"/><circle cx="68" cy="26" r="4" fill="${E}"/><path d="M84 34l12 4-12 4" fill="#f28c28" stroke="${E}" stroke-width="3" stroke-linejoin="round"/><path d="M34 62q14 10 28 0" fill="none" stroke="${E}" stroke-width="3"/>`,
    chick: c => `<circle cx="50" cy="58" r="30" fill="${c}" ${SW}/><circle cx="50" cy="30" r="18" fill="${c}" ${SW}/><circle cx="44" cy="27" r="3.5" fill="${E}"/><circle cx="57" cy="27" r="3.5" fill="${E}"/><path d="M45 35l5 7 5-7z" fill="#f28c28" stroke="${E}" stroke-width="2" stroke-linejoin="round"/>`,
    frog: c => `<ellipse cx="50" cy="62" rx="38" ry="26" fill="${c}" ${SW}/><circle cx="32" cy="34" r="13" fill="${c}" ${SW}/><circle cx="68" cy="34" r="13" fill="${c}" ${SW}/><circle cx="32" cy="34" r="5" fill="${E}"/><circle cx="68" cy="34" r="5" fill="${E}"/><path d="M32 64q18 14 36 0" fill="none" stroke="${E}" stroke-width="3.5"/>`,
    sheep: c => `<g fill="${c}" ${SW}>${[[30, 44], [50, 36], [70, 44], [76, 62], [56, 70], [34, 68], [24, 58]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="16"/>`).join('')}</g><ellipse cx="50" cy="54" rx="26" ry="18" fill="${c}"/><ellipse cx="18" cy="50" rx="10" ry="13" fill="#4a4a4a" ${SW}/><path d="M36 80v14M62 80v14" stroke="${E}" stroke-width="6"/>`,
    camel: c => `<path d="M10 52l10-14c4-4 10-2 10 4v10c4-18 12-26 20-14 6-12 14-10 18 2 4 8 4 14 10 16l8-10c4-4 10 0 8 6l-8 12v12H76V62H40v14H28V64c-8 0-14-4-18-12z" fill="${c}" ${SW} stroke-linejoin="round"/><circle cx="86" cy="48" r="3" fill="${E}"/>`,
    crab: c => `<ellipse cx="50" cy="60" rx="30" ry="20" fill="${c}" ${SW}/><path d="M22 52l-12-14M78 52l12-14M24 66l-14 8M76 66l14 8M28 74l-8 14M72 74l8 14" stroke="${E}" stroke-width="4" stroke-linecap="round"/><circle cx="10" cy="34" r="8" fill="${c}" ${SW}/><circle cx="90" cy="34" r="8" fill="${c}" ${SW}/><circle cx="42" cy="50" r="4" fill="${E}"/><circle cx="58" cy="50" r="4" fill="${E}"/>`,
    shell: c => `<path d="M50 88L14 46c0-20 16-34 36-34s36 14 36 34z" fill="${c}" ${SW} stroke-linejoin="round"/><path d="M50 88L28 24M50 88V12M50 88L72 24M50 88L16 46M50 88L84 46" stroke="${E}" stroke-width="2.5" opacity=".7"/>`,
    strawberry: c => `<path d="M50 92C26 76 14 56 18 40c4-14 20-16 32-12 12-4 28-2 32 12 4 16-8 36-32 52z" fill="${c}" ${SW} stroke-linejoin="round"/><path d="M30 26l10 6 10-12 10 12 10-6-6 12H36z" fill="#2fb36b" stroke="${E}" stroke-width="3" stroke-linejoin="round"/>${[[36, 50], [50, 46], [64, 50], [42, 64], [58, 64], [50, 78]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="2" ry="3.5" fill="#ffe08a"/>`).join('')}`,
    banana: c => `<path d="M16 30c8 34 40 52 72 36l4 8C56 96 10 66 8 30z" fill="${c}" ${SW} stroke-linejoin="round"/><path d="M8 30l-2-10 10 2z" fill="#6b4a1a" stroke="${E}" stroke-width="3"/>`,
    pencil: c => `<path d="M20 86l6-22 50-50 16 16-50 50z" fill="${c}" ${SW} stroke-linejoin="round"/><path d="M20 86l6-22 16 16z" fill="#f3d9a4" stroke="${E}" stroke-width="3" stroke-linejoin="round"/><path d="M20 86l3-10 7 7z" fill="${E}"/><path d="M70 20l16 16" stroke="${E}" stroke-width="3"/>`,
    brick: c => `<rect x="10" y="28" width="80" height="44" rx="4" fill="${c}" ${SW}/><path d="M10 50h80M36 28v22M64 50v22" stroke="#fff" stroke-opacity=".55" stroke-width="3"/>`,
    candle: c => `<rect x="36" y="34" width="28" height="58" rx="4" fill="${c}" ${SW}/><path d="M50 8c8 10 8 18 0 22-8-4-8-12 0-22z" fill="#f5c518" stroke="${E}" stroke-width="3"/><path d="M50 30v6" stroke="${E}" stroke-width="3"/>`,
    bowl: c => `<path d="M8 44h84c0 26-18 42-42 42S8 70 8 44z" fill="${c}" ${SW} stroke-linejoin="round"/><path d="M20 56q30 10 60 0" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="4"/>`,
    pinecone: c => `<path d="M50 8c18 10 30 34 26 56-4 18-14 28-26 28S28 82 24 64C20 42 32 18 50 8z" fill="${c}" ${SW}/><path d="M30 36q20 10 40 0M26 52q24 12 48 0M28 68q22 12 44 0" fill="none" stroke="${E}" stroke-width="3" opacity=".7"/>`,
    child: c => `<circle cx="50" cy="22" r="14" fill="#f2c9a0" ${SW}/><path d="M28 92V54c0-12 10-18 22-18s22 6 22 18v38z" fill="${c}" ${SW} stroke-linejoin="round"/><circle cx="45" cy="21" r="2.5" fill="${E}"/><circle cx="55" cy="21" r="2.5" fill="${E}"/>`,
    finger: c => `<rect x="38" y="10" width="24" height="56" rx="12" fill="#f2c9a0" ${SW}/><rect x="26" y="56" width="48" height="36" rx="14" fill="#f2c9a0" ${SW}/><path d="M42 18h16" stroke="${E}" stroke-width="2" opacity=".5"/>`,
  };
  const KIND_ALIAS = { bear: 'teddy', starfish: 'star', 'pom-pom': 'pompom', 'pine cone': 'pinecone', pinecone: 'pinecone', counters: 'counter', cubes: 'cube', apples: 'apple', ducks: 'duck' };
  const KIND_COL = { counter: '#e53935', marble: '#3b7dd8', dot: '#1f5fbf', bead: '#9b59b6', button: '#2fb36b', coin: '#d9d9d9', cookie: '#c98d4a', stone: '#9aa4ae', raisin: '#5b3a6b',
    date: '#7a4a1e', beanbag: '#f28c28', pompom: '#ec7fb0', bun: '#e0a95a', duck: '#f5c518', chick: '#f5d04a', frog: '#2fb36b', sheep: '#f2f2f2', camel: '#d9a55b', crab: '#e5484d',
    shell: '#f4b6a6', strawberry: '#e5484d', banana: '#f5d04a', pencil: '#f28c28', brick: '#c0533a', candle: '#ec7fb0', bowl: '#3b7dd8', pinecone: '#8a5a2a', child: '#3b7dd8',
    finger: '#f2c9a0', teddy: '#9c6b3f', star: '#f5c518', apple: '#e5484d', ball: '#3b7dd8', car: '#e5484d', flower: '#ec7fb0', fish: '#f28c28', cup: '#3b7dd8', spoon: '#2fb36b', cube: '#e5484d', sock: '#9b59b6', leaf: '#2fb36b' };
  const KIND_STAR = { starfish: '#f28c28' };
  const kindOf = k => { const s = String(k == null ? '' : k).trim().toLowerCase(); return KIND_ALIAS[s] || s || 'counter'; };
  const ICONS = () => Object.assign({}, (window.AwsajTools2 || {}).ICON || {}, MORE, (window.AwsajSlide || {}).icons);      // the slides' own drawings win
  const hasKind = k => !!ICONS()[kindOf(k)];
  // the picture of `kind` (any word the lessons use; an unknown one is a counter), at x, y, size s
  function pic(kind, fill, x, y, s) {
    const I = ICONS(), k = kindOf(kind), f = I[k] || MORE.counter;
    return `<svg class="w2-pic p1-pic" x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 100 100" overflow="visible">${f(fill)}</svg>`;
  }
  const slideCol = k => window.AwsajSlide ? window.AwsajSlide.main(k) : '';
  const kindCol = raw => KIND_STAR[String(raw || '').toLowerCase()] || slideCol(kindOf(raw)) || KIND_COL[kindOf(raw)] || '#e53935';
  // the kind's own word, singular / plural ("duck", "ducks"; "strawberries", "pom-poms")
  function kindWord(raw, n) {
    let w = String(raw == null || raw === '' ? 'counter' : raw).trim().toLowerCase();
    if (n === 1) return w;
    if (w === 'fish' || w === 'sheep') return w;
    if (/(s|x|ch|sh)$/.test(w)) return w + 'es';
    if (/[^aeiou]y$/.test(w)) return w.slice(0, -1) + 'ies';
    if (w === 'child') return 'children'; if (w === 'sheep') return 'sheep'; if (w === 'starfish' || w === 'fish') return w;
    return w + 's';
  }
  window.AwsajP1 = { words, ordinal, partWord, say, pic, kindOf, kindCol, kindWord, hasKind, MORE };
})();
