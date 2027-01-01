/* The best tools of each MW4K sheet (Tim, 23 Dec: "Tools on all"), for the Tools tab of the sheet page (lessons/sheet/):
   home/mw4k_tools.json { t: [tool set-ups], s: { sheet Drive id: [indexes into t] } }, up to 3 for a sheet. Then, on every
   sheet that adds, subtracts, multiplies or divides, the Column method, and the Area model when it multiplies or divides
   (Ana, 29 Dec 2026: always there), so such a sheet can have 4 or 5.
   A tool is named only when it can work the sheet's own kind of problem (Tim's rule, 22 Dec), so some sheets get 1 or 2 and
   a few none (cut and paste of other things, a maze). The sheets are known by topic, title and grade: the PDFs are not read.
   MW4K money sheets use US coins, and our Money tool has QR and dh only, so money sheets get number tools.
   usage: (python3 -m http.server 8811 from the repo root) node lessons/_kit/build_mw4k_tools.js [port] [--list] */
const T = {
  col: op => ({ k: 'column', op }), nl: (from, to, step) => ({ k: 'numberline', from, to, step }), nlf: (to, den) => ({ k: 'numberline', from: 0, to, den }),
  nld: (to, step) => ({ k: 'numberline', from: 0, to, step, decimals: String(step).split('.')[1].length }),
  conv: pair => ({ k: 'convert', pair })
};
const { col, nl, nlf, nld, conv } = T, BAR = 'barmodel', PW = 'partwhole', TF = 'tenframe', PV = 'pvchart', B10 = 'base10', AM = 'areamodel', EG = 'sharemat', H = 'hundred', FB = 'fractionbar', FS = 'fractionstrips', FL = 'fractionlines', MF = 'mixedfrac', DG = 'decimalgrid', FC = 'fractioncircles';
const GRID = { k: 'grid', cols: 10, rows: 10 }, DIAL = { k: 'scale', mode: 'dial' }, ODD = { k: 'sorter', sort: 'even', items: [12, 15, 20, 7, 18, 31], groups: ['even', 'odd'] }, MIX = { k: 'mixedfrac', shape: 'circle' };
// each topic: [title pattern, tools]; the first that fits is used. g = PK K G1 ... G6 as a number (PK -1, K 0)
const LINE = (g, n) => g <= 0 ? nl(0, 10, 1) : g === 1 ? nl(0, 20, 1) : n || nl(0, 100, 10);
const addSub = (op, t, g) => {
  const line = (g, n) => g <= 0 && /\b20\b/.test(t) ? nl(0, 20, 1) : LINE(g, n);
  const dig = Math.max(0, ...(t.match(/\d(?=[- ]digits?)/gi) || []).map(Number), /two-digit/i.test(t) ? 2 : 0, /three-digit/i.test(t) ? 3 : 0, /four-digit/i.test(t) ? 4 : 0, /large|multi-digit/i.test(t) ? 6 : 0);
  if (/number lines?\b|hops/i.test(t)) return [line(g), op === '+' ? 'rekenrek' : 'numbertrack', TF].slice(0, g > 1 ? 1 : 3).concat(g > 1 ? [PW, H] : []);
  if (/ten frames|making ten/i.test(t)) return [TF, 'rekenrek', PW];
  if (/dice|domino/i.test(t)) return ['dice', 'counters', PW];
  if (/cube|blocks|place value model/i.test(t)) return [B10, PV, col(op)];
  if (/across zero|powers of 10/i.test(t)) return [col(op), PV, B10].slice(0, dig > 4 ? 2 : 3);
  if (/missing digit/i.test(t)) return [col(op), PV];
  if (/doubles?\b/i.test(t)) return [TF, 'cube', 'rekenrek'];
  if (/repeated addition/i.test(t)) return ['equalgroups', 'array', BAR];
  if (/missing addend|missing number|decompos|breaking apart|number bond/i.test(t) && dig < 2) return [PW, g > 1 ? BAR : TF, line(g)];
  if (/propert|associative|commutative|identity|equivalent|matching equ/i.test(t)) return ['equationbalance', PW, 'cube'];
  if (/in and out/i.test(t)) return ['ruletable', line(g, nl(0, 100, 10)), H];
  if (/word problem/i.test(t)) return dig >= 2 || g > 1 ? [BAR, col(op), dig > 3 ? PV : B10] : [BAR, PW, line(g)].map(x => g <= 0 && x === BAR ? 'storymat' : x);
  if (dig >= 5 || (g >= 4)) return [col(op), PV, BAR];
  if (/riddle|treasure|dart/i.test(t) && g <= 1) return [TF, PW, line(g)];
  if (dig >= 2 || /regroup|column addition drills with|more addends|list of numbers|large/i.test(t)) return dig === 2 && !/column|standard/i.test(t) ? [B10, col(op), H] : [col(op), B10, PV];
  if (g <= 0) return [/picture|object|count|color|cross/i.test(t) ? 'counters' : TF, op === '+' ? PW : TF, line(g)].filter((x, i, a) => a.indexOf(x) === i).concat(op === '-' && !/picture|object|count|cross/i.test(t) ? ['counters'] : []);
  return g === 1 ? [TF, line(g), PW] : [col(op), PW, line(g)];
};
const RULES = {
  'Addition': (t, g) => / minus \d/i.test(t) ? [PV, BAR] : addSub('+', t, g),
  'Subtraction': (t, g) => addSub('-', t, g),
  'Word Problems': (t, g) => /within|add/i.test(t) ? (/within/i.test(t) ? [BAR, PW, nl(0, 20, 1)] : [BAR, col('+'), B10]) : [BAR],
  'Multiplication': (t, g) => /area model|box method/i.test(t) ? [AM, col('x'), 'multchart'] : /lattice/i.test(t) ? [AM, col('x'), 'multchart']
    : /distributive/i.test(t) ? [AM, 'array'] : /associative|identity|propert|commutative/i.test(t) ? ['array', 'equalgroups', 'multchart']
    : /array/i.test(t) ? ['array', 'equalgroups', 'multchart'] : /equal groups|drawing groups|pictures|repeated addition/i.test(t) ? ['equalgroups', 'array', nl(0, 50, 5)]
    : /zeros|multiples of 10/i.test(t) ? ['pvslide', PV, col('x')] : /digit|large/i.test(t) && !/^single-digit/i.test(t) ? (/word/i.test(t) ? [BAR, AM, col('x')] : [col('x'), AM, 'multchart'])
    : /word|theme/i.test(t) ? [BAR, 'equalgroups', 'multchart'] : /icon|missing|equivalent/i.test(t) ? ['multchart', 'array', 'equalgroups'] : ['multchart', 'array', 'countingstick'],
  'Division': (t, g) => /function machine|input or output|write the rule/i.test(t) ? ['functionmachine', 'ruletable', 'multchart'] : /unit price/i.test(t) ? [col('÷'), BAR]
    : /bar model/i.test(t) ? [BAR, col('÷'), 'multchart'] : /area model/i.test(t) ? [{ k: 'areamodel', mode: 'divide' }, col('÷'), 'multchart'] : /shar|distribut/i.test(t) ? [EG, 'array', BAR]
    : /repeated subtraction/i.test(t) ? [nl(0, 50, 5), EG, 'array'] : /3 models/i.test(t) ? ['array', nl(0, 50, 5), EG] : /propert/i.test(t) ? ['array', EG, 'multchart']
    : /digit|large|grids|riddle|standard|divide and check|determining/i.test(t) && g >= 3 ? (/word/i.test(t) ? [BAR, col('÷'), 'multchart'] : /standard/i.test(t) && g < 4 ? [col('÷'), 'multchart', EG] : [col('÷'), 'multchart', { k: 'areamodel', mode: 'divide' }])
    : /word|theme/i.test(t) ? [BAR, g < 4 ? EG : col('÷'), 'multchart'] : ['multchart', 'array', EG],
  'Fact Families': (t, g) => /multiplic|array/i.test(t) ? ['array', 'multchart', BAR] : /bar model/i.test(t) ? [BAR, 'factfamily', nl(0, 20, 1)] : ['factfamily', BAR, g < 3 ? TF : PW],
  'Factors & Multiples': (t) => /divisib/i.test(t) ? ['sorter', 'multchart', col('÷')] : /lcm|common multiple/i.test(t) ? ['multchart', H, 'sortcircles'] : /gcf|common factor/i.test(t) ? ['factorpairs', 'sortcircles', 'multchart']
    : ['factorpairs', 'array', 'multchart'],
  'GCF & LCM': () => ['multchart', H, 'factorpairs'],
  'Fractions': (t, g) => {
    if (/set|word problem/i.test(t) && /halves/i.test(t)) return ['partition', FC, FB];
    if (/decimals/i.test(t)) return [DG, 'doublenumberline', PV];
    if (/equal parts|divide and color/i.test(t)) return ['partition', 'paperfold', FB];
    if (/real-life/i.test(t)) return ['fracamount', FB];
    if (/word problem/i.test(t)) return /divid/i.test(t) ? [BAR, FB, 'paperfold'] : /multipl/i.test(t) ? [BAR, { k: 'areamodel', mode: 'fraction' }, FB] : [BAR, FS, nlf(2, 8)];
    if (/dividing/i.test(t)) return /whole numbers by/i.test(t) ? [FB, nlf(4, 4), BAR] : ['paperfold', FB, BAR];
    if (/equivalent|simpl|gcf|missing parts|numerators or/i.test(t)) return /number line|plotting/i.test(t) ? [FL, FS, nlf(1, 8)] : /simpl/i.test(t) ? [FS, FB, 'factorpairs'] : [FS, FB, FL];
    if (/multipl|product/i.test(t)) return /arrays/i.test(t) ? ['fracamount', BAR, 'counters'] : /two fractions|area models|mixed review|using models/i.test(t) ? [{ k: 'areamodel', mode: 'fraction' }, 'paperfold', FB] : /mixed/i.test(t) ? [{ k: 'areamodel', mode: 'fraction' }, MF] : [FB, nlf(4, 4), BAR];
    if (/compar|order/i.test(t)) return /number line/i.test(t) ? [FL, FS, nlf(1, 8)] : /pie/i.test(t) ? [FC, FS, FL] : [FS, FL, FB];
    if (/number lines/i.test(t)) return [nlf(/mixed/i.test(t) ? 4 : 1, 4), FL, FB];
    if (/add|sub|hops|making a whole|like fractions/i.test(t)) { const mx = /mixed num/i.test(t) && !/sentence - mixed/i.test(t); return /hops/i.test(t) ? [nlf(4, 4), mx ? MF : FB, FS] : /pie/i.test(t) ? [FC, FB, FS] : mx ? [MF, nlf(4, 4), FS] : [FS, FB, nlf(2, 8)]; }
    if (/convert|improper|mixed/i.test(t)) return [/pie/i.test(t) ? MIX : MF, nlf(4, 4), FB];
    return [FB, FC, nlf(1, 4)];
  },
  'Decimals': (t, g) => {
    if (/millionth/i.test(t)) return [];   // our chart and cards stop at thousandths
    if (/word problem/i.test(t)) return [BAR, col('+'), PV];
    if (/divid|division sentence|quotient/i.test(t) && !/multiplication/i.test(t)) return /ruler|hops/i.test(t) ? [nld(2, .1), DG, col('÷')] : /grid|visual|basic|by tenths/i.test(t) ? [DG, col('÷'), nld(2, .1)] : [col('÷'), PV, DG];
    if (/multiplication division/i.test(t)) return ['pvslide', col('x'), col('÷')];
    if (/without actual|10, 100/i.test(t)) return ['pvslide', PV];
    if (/multipl|product (?!form)/i.test(t)) return /models/i.test(t) ? [DG, { k: 'areamodel', mode: 'decimal', a: 1.2, b: 0.4 }, col('x')] : [DG, col('x'), PV];
    if (/compar|order|greatest/i.test(t)) return /blocks/i.test(t) ? [B10, DG, PV] : [PV, 'zoomline', DG];
    if (/number line|hops|ruler/i.test(t)) return [nld(2, .1), 'zoomline', DG].slice(0, /add|sub/i.test(t) ? 1 : 2).concat(/sub/i.test(t) ? [col('-'), DG] : /add|hops/i.test(t) ? [col('+'), DG] : []);
    if (/subtract|column sub/i.test(t)) return /block|with regrouping|without regrouping/i.test(t) ? [B10, col('-'), DG] : /grid/i.test(t) ? [DG, col('-'), nld(2, .1)] : [col('-'), PV, DG];
    if (/add/i.test(t)) return /block|regrouping/i.test(t) ? [B10, col('+'), DG] : [col('+'), PV, DG];
    if (/missing|two addends/i.test(t)) return [nld(2, .1), 'zoomline', col('+')];
    if (/expanded/i.test(t)) return /exponential/i.test(t) ? [PV] : [PV, 'arrowcards'];
    return /represent|tenths|hundredths|identify the decimals/i.test(t) ? [DG, PV, 'zoomline'] : [PV, 'arrowcards', 'zoomline'];
  },
  'Place Value': (t, g) => /ten more/i.test(t) ? [H, B10, PV] : /increasing/i.test(t) ? ['numcards', nl(0, 20, 1), 'numbertrack'] : /ten frames|comparing groups|counting and comparing/i.test(t) ? [TF, 'compare', 'cube']
    : /compar/i.test(t) ? [B10, PV, 'compare'].slice(0, /3-digit/i.test(t) ? 2 : 3) : /block|unit|bundl|grouping|composing/i.test(t) && !/form|review/i.test(t) ? (/thousands/i.test(t) ? [B10, PV, 'arrowcards'] : g <= 1 ? ['bundles', B10, PV] : [B10, PV, 'arrowcards'])
    : /number words|numbers in words up|reading 1 to 20/i.test(t) && g <= 1 ? [TF, 'countmat', 'numbertrack'] : /exponential/i.test(t) ? [PV] : /comma|million/i.test(t) ? [PV, 'arrowcards'].slice(0, 2) : [PV, 'arrowcards', B10].slice(0, g >= 4 || /[456]-digit|thousands/i.test(t) ? 2 : 3),
  'Comparing & Ordering Numbers': (t, g) => {
    if (/container|holds|liquid/i.test(t)) return ['pour', 'jug'];
    if (/height/i.test(t)) return [{ k: 'unitmeasure', mode: 'height' }, 'matchline'];
    if (/big vs|biggest|sizes|bigger|smaller shapes/i.test(t)) return ['matchline'];
    if (/measurement|real-life units/i.test(t)) return ['compare', nl(0, 20, 1)];
    if (/price/i.test(t)) return [PV, nl(0, 100, 10)];
    if (/coins/i.test(t)) return [nl(0, 100, 10), H];
    if (/balancing/i.test(t)) return ['compare', 'balance', 'cube'];
    if (/10 more/i.test(t)) return [H, PV, nl(0, 100, 10)];
    if (g <= 0 || /up to 10$|up to 20|single-digit|1-20|ten frames|groups/i.test(t)) return /order|arrang/i.test(t) ? ['numcards', 'numbertrack', nl(0, 20, 1)] : /ten frames/i.test(t) ? [TF, 'compare', 'cube'] : /group|object|quantit|most|fewer/i.test(t) ? ['matchline', 'counters', TF] : ['compare', 'cube', nl(0, 20, 1)];
    if (/number lines?/i.test(t)) return [/2-digit/i.test(t) ? nl(0, 100, 10) : /3-digit/i.test(t) ? nl(0, 1000, 100) : nl(0, 10000, 1000), PV];
    const big = g >= 3 || /[3-6]-digit|multi|1000|large|1,000/i.test(t);
    return big ? [PV, /4-digit|10000$/i.test(t) ? nl(0, 10000, 1000) : /3-digit|1000$/i.test(t) ? nl(0, 1000, 100) : 'arrowcards'].concat(/3-digit|1000$/i.test(t) ? [B10] : []) : [B10, PV, nl(0, 100, 10)];
  },
  'Counting': (t, g) => /chart|1 to 100|51 to 100|120|train|snake/i.test(t) && !/1 to 20/.test(t) ? [H, nl(0, 100, 10)] : /ten frame/i.test(t) ? [TF, 'counters', 'numbertrack'] : /backward|forward|by ones|on by|patterns/i.test(t) ? ['numbertrack', LINE(g), TF]
    : /equal groups/i.test(t) ? ['matchline', 'counters', TF] : ['countmat', TF, 'numbertrack'],
  'Number Recognition': t => /sequence|missing/i.test(t) ? ['numbertrack', 'numcards', nl(0, 30, 1)] : ['numeralwrite', TF, 'countmat'],
  'Number Lines': (t, g) => /add/i.test(t) ? [LINE(g), TF, PW] : [LINE(g), H],
  'Number Sense': (t, g) => /roman/i.test(t) ? ['roman'] : /ordinal/i.test(t) ? ['numbertrack'] : /dogs and pups/i.test(t) ? [] : /product odd/i.test(t) ? [ODD, 'multchart'] : /odd|even|pairs/i.test(t) && !/odd one/i.test(t) ? [ODD, 'cube', H]
    : /odd one|same object|match(ing)? same|color.*object|drawing shapes|^cut and glue|under the sea/i.test(t) ? (/odd one|same/i.test(t) ? ['objects'] : []) : /grouping the items/i.test(t) ? ['objects', 'counters'] : /before|after|between/i.test(t) ? [(g >= 1 && !/20/.test(t)) || /99/.test(t) ? H : 'numbertrack', /99/.test(t) ? nl(0, 100, 10) : LINE(g)]
    : /input/i.test(t) ? ['functionmachine', 'ruletable'] : /one (more|less)/i.test(t) ? [TF, 'cube', 'numbertrack'] : /2-digit/i.test(t) ? [B10, PV, 'compare'] : /chart/i.test(t) ? [H] : /order|series|numbers up to 20$|complete the pattern/i.test(t) ? ['numcards', 'numbertrack', LINE(g)] : /compar/i.test(t) ? ['compare', 'cube', TF]
    : /double/i.test(t) ? [TF, 'cube', 'rekenrek'] : /sum and diff/i.test(t) ? [BAR, PW] : /word|name|match the|count/i.test(t) ? (g <= 1 || /up to [12]0/.test(t) ? [TF, 'countmat', 'numbertrack'] : [PV, 'arrowcards']) : [PV],
  'Skip Counting': t => { const m = /(\d+)s\b/.exec(t), n = m ? +m[1] : 0; if (/2s and|5s, 10s/.test(t) || !n) return [H, 'countingstick', /1000/.test(t) ? nl(0, 1000, 100) : nl(0, 100, 10)];
    return n >= 100 ? [nl(0, 1000, 100), { k: 'countingstick', step: 100 }, PV] : n === 10 && /picture|dime/i.test(t) ? [B10, { k: 'countingstick', step: 10 }, { k: 'hundred', multiples: 10 }] : [{ k: 'countingstick', step: n }, { k: 'hundred', multiples: n }].concat(/picture/i.test(t) ? ['equalgroups'] : [nl(0, n * 10, n)]); },
  'Money': (t, g) => /round|estimat/i.test(t) ? ['rounding', nl(0, 100, 10)] : /word(s| form)|figures/i.test(t) && !/problem/i.test(t) ? [PV] : /unit conversion|converting|cents to/i.test(t) ? ['pvslide', { k: 'convert', from: 'dollars', to: 'cents', factor: 100, rows: [1, 2, 3, 4] }] : /compar|greatest|order/i.test(t) && !/add/i.test(t) ? [PV, nl(0, 100, 10)]
    : /change|saved/i.test(t) ? [nl(0, 100, 10), col('-'), BAR] : /subtract/i.test(t) ? [col('-'), nl(0, 100, 10), BAR] : /multiply/i.test(t) ? [col('x'), col('÷'), BAR] : /add|receipt|shopping|total|enough/i.test(t) ? [col('+'), nl(0, 100, 10), BAR]
    : /identify|coins and bills chart/i.test(t) ? [] : /number of american/i.test(t) ? ['counters', TF] : [H, nl(0, 100, 10), { k: 'countingstick', step: 5 }],
  'Rounding & Estimation': t => /front end|leading/i.test(t) ? [PV, col('+')] : /quotient/i.test(t) ? ['rounding', 'multchart', col('÷')] : /product/i.test(t) ? ['rounding', 'multchart', col('x')] : /sum|estimate the value|and estimate|riddle vet/i.test(t) ? ['rounding', col('+'), PV] : /decimal|tenth|hundredth|whole number$|mixed number/i.test(t) ? ['rounding', 'zoomline', PV] : ['rounding', /number line/i.test(t) ? nl(0, 100, 10) : 'zoomline', PV],
  'Order of Operations': t => /missing number|comparing/i.test(t) ? ['expression', 'equationbalance'] : ['expression'], 'Expressions': t => /table/i.test(t) ? ['ruletable', 'functionmachine'] : /rectangle|linear/i.test(t) ? [] : ['expression'],
  'Equations': t => /translat|what number/i.test(t) ? [BAR, 'equationbalance'] : /multiplication/i.test(t) ? [BAR] : ['equationbalance', BAR], 'Exponents': t => /square/i.test(t) ? ['array', 'multchart'] : [],
  'Integers': t => /temperature/i.test(t) ? [{ k: 'thermometer', min: -20, max: 40, step: 5, value: 0 }, nl(-10, 10, 1)] : [nl(-10, 10, 1), { k: 'thermometer', min: -20, max: 40, step: 5, value: 0 }],
  'Percents': t => /convert|worksheets/i.test(t) ? [DG, 'doublenumberline', PV] : [BAR, 'doublenumberline', DG], 'Statistics': () => [DG, 'doublenumberline'],
  'Rates': () => ['doublenumberline', BAR, col('÷')], 'Ratios': () => [BAR, 'doublenumberline', 'counters'],
  'Patterns': t => /number line/i.test(t) ? [nl(0, 50, 5), 'countingstick'] : /multiply|two-rule|rules|math patterns|addition or/i.test(t) ? ['ruletable', 'countingstick', nl(0, 100, 10)] : /growing/i.test(t) ? ['cube', 'patternmaker'] : ['patternmaker', 'patternblocks'],
  'Position & Direction': t => /inside/i.test(t) ? ['position', 'placescene'] : ['placescene', 'position'], 'Position Words': () => ['placescene', 'position'], 'Positional Words': () => ['placescene', 'position'],
  'Coordinate Plane': t => /all quadrants|quadrant|axes/i.test(t) && !/first quadrant/i.test(t) ? [] : ['coordgrid'], 'Coordinate Planes': () => [],   // our grid has the first quadrant only
  'Angles': t => /clock/i.test(t) ? ['clock', 'angle', 'protractor'] : /measur|protractor|scale|draw|increment/i.test(t) ? ['protractor', 'angle'] : /shapes/i.test(t) ? ['shapes2d', 'angle'] : /unknown|addition|adjacent|pairs|multiple rays/i.test(t) ? [{ k: 'angle', deg: 90, split: 35 }, BAR].slice(0, /unknown|addition/i.test(t) ? 2 : 1) : ['angle', 'protractor'],
  'Area & Perimeter': t => /surface/i.test(t) ? [{ k: 'shapes3d', shape: 'cuboid', show: ['net'] }, 'areatiles'] : /perimeter/i.test(t) ? ['walkedge', 'geoboard', /grid/i.test(t) ? GRID : BAR] : /triangle|parallelogram/i.test(t) ? ['geoboard', GRID] : /word/i.test(t) ? ['areatiles', 'walkedge', 'geoboard'] : ['areatiles', 'geoboard', AM].slice(0, /rectangle|square set/i.test(t) ? 3 : 2),
  'Capacity': (t, g) => { const p = /cups?,? .*quart/i.test(t) || /cups and pints/i.test(t) ? 'pt-c' : /pints and quarts/i.test(t) ? 'qt-pt' : /gallon/i.test(t) ? 'gal-qt' : /millilit/i.test(t) ? 'l-ml' : ''; if (p) return [conv(p)].concat(/jug/i.test(t) || p === 'l-ml' ? ['jug'] : []).concat(['doublenumberline']);
    return /mixed review/i.test(t) ? [conv(g > 4 ? 'l-ml' : 'gal-qt'), 'jug'] : /reading|liquid|cylinder/i.test(t) ? ['jug'] : /small containers|describing/i.test(t) ? ['pourfill', 'jug'] : ['jug', 'pour']; },
  'Length': (t, g) => { const p = /centimeter and milli/i.test(t) ? 'cm-mm' : /feet and miles|yards, & miles/i.test(t) ? 'mi-ft' : /feet and yards/i.test(t) ? 'yd-ft' : /inches and feet|inches, feet/i.test(t) ? 'ft-in' : /inches and yards/i.test(t) ? 'yd-in' : /kilometer/i.test(t) ? 'km-m' : /meter(s)?(,| and) centimeter/i.test(t) ? 'm-cm' : /mixed review/i.test(t) ? 'ft-in' : '';
    if (p && !/ruler/i.test(t)) return [conv(p), 'doublenumberline', 'pvslide'].slice(0, /mm|km|m-cm/.test(p) ? 3 : 2);
    if (/cube|clip|block/i.test(t)) return ['unitmeasure', 'cube']; if (/long|short|order/i.test(t) && g <= 1) return ['matchline', 'unitmeasure']; if (/suitable|best unit|estimation/i.test(t)) return ['ruler'];
    if (/^convert/i.test(t)) return [conv('m-cm'), 'doublenumberline'];
    return [{ k: 'ruler', unit: /customary|inch/i.test(t) ? 'in' : 'cm' }]; },
  'Measurement': (t, g) => /gram/i.test(t) ? [conv('kg-g'), 'scale'] : /weigh/i.test(t) ? [DIAL] : /capacity/i.test(t) ? ['jug'] : /height|tall|short/i.test(t) ? [{ k: 'unitmeasure', mode: 'height' }, 'matchline'] : /heavy/i.test(t) ? ['balance'] : /top and/i.test(t) ? ['placescene', 'position'] : /bigger|small|ordering|compare and/i.test(t) ? ['matchline'] : /cut and glue/i.test(t) ? [] : /ruler|best unit/i.test(t) ? [{ k: 'ruler', unit: 'in', marks: 4 }] : RULES.Length(t, g),
  'Weight & Mass': (t, g) => { const p = /gram/i.test(t) ? 'kg-g' : /ounce/i.test(t) ? 'lb-oz' : /mixed review|revision/i.test(t) ? 'lb-oz' : ''; return p ? [conv(p), 'scale'].concat(/mixed|revision/i.test(t) ? [] : ['doublenumberline']) : /tons/i.test(t) ? [{ k: 'convert', from: 'tons', to: 'pounds', factor: 2000, rows: [1, 2, 3, 4] }, 'doublenumberline'] : /estimat|measuring/i.test(t) ? [DIAL] : ['balance']; },
  'Temperature': t => [{ k: 'thermometer', min: /-50/.test(t) ? -50 : 0, max: /100/.test(t) ? 100 : 50, step: 10, value: 20, unit: /fahren/i.test(t) ? '°F' : '°C' }, nl(/-50/.test(t) ? -50 : 0, /100/.test(t) ? 100 : 50, 10)],
  'Time': (t, g) => /calendar/i.test(t) && !/week|months of|season/i.test(t) ? [/yearly/i.test(t) ? { k: 'calendar', mode: 'year' } : 'calendar'] : /week|months|season/i.test(t) ? [{ k: 'ordercards', set: /season/i.test(t) && !/days/i.test(t) ? 'seasons' : /month/i.test(t) && !/week/i.test(t) ? 'months' : 'days' }, 'calendar'] : /24|12-hour/i.test(t) ? ['clock', 'timeline'] : /days/i.test(t) ? [conv('d-h')] : /minutes and seconds|minutes to seconds/i.test(t) ? [conv('min-s')] : /hours (and minutes )?(to minutes|mixed)|time conversion/i.test(t) ? [conv('h-min'), 'clock']
    : /estimat|less than more/i.test(t) ? ['timer', 'clock'] : /elapsed|start|end time|adding hours|subtracting hours/i.test(t) ? ['timeline', 'clock', BAR].slice(0, /word/i.test(t) ? 3 : 2) : /roman/i.test(t) ? ['clock', 'roman'] : ['clock'],
  'Volume': t => /compound/i.test(t) ? ['volume'] : ['volume', col('x')],
  'Data & Graphs': (t, g) => /mean/i.test(t) ? (/decimal/i.test(t) ? [col('+'), col('÷')] : ['cube', col('+'), col('÷')]) : /protractor|degree/i.test(t) ? ['protractor', FC] : /pie|percent|either fraction|fraction to whole/i.test(t) ? [/percent/i.test(t) ? DG : FC, BAR] : /two-way|frequency/i.test(t) ? ['datatable', 'tally'] : /line plot/i.test(t) ? ['lineplot'] : /line graph/i.test(t) ? ['linegraph'] : /tally/i.test(t) ? (/bar/i.test(t) ? ['tally', 'barchart'] : /picto/i.test(t) ? ['tally', 'picturegraph'] : ['tally', 'barchart'])
    : /pict|standard|convert/i.test(t) ? ['picturegraph', 'tally', 'barchart'].slice(0, /pict/i.test(t) ? 2 : 3) : /bar|title|scal/i.test(t) ? ['barchart', 'tally'] : /classif|sort|cut|group|counting up/i.test(t) ? ['objects', 'tally'] : /survey/i.test(t) ? ['tally', 'barchart', 'picturegraph'] : /make and interpret/i.test(t) ? ['lineplot'] : ['barchart', 'tally'],
  'Lines & Symmetry': t => /mirror|symmetr|complete the shape/i.test(t) ? ['symmetry', 'paperfold'].slice(0, /mirror|complete/i.test(t) ? 1 : 2) : /parallel|perpend/i.test(t) ? ['geoboard', 'angle'] : [],
  'Geometry': t => /3D Shapes/.test(t) ? (/net/i.test(t) ? [{ k: 'shapes3d', shape: 'cube', show: ['net'] }] : ['shapes3d']) : /3D/.test(t) && /basic/i.test(t) ? ['shapes3d', 'shapehunt'] : /above|beside/i.test(t) ? ['placescene', 'position'] : /mirror|reflect/i.test(t) ? ['symmetry', 'geoboard'].slice(0, /axes|across/i.test(t) ? 1 : 2) : /turn|transform|flip|rule/i.test(t) ? ['turns', 'symmetry'] : /triang/i.test(t) && /classif/i.test(t) ? ['shapes2d', 'geoboard', 'angle']
    : /polygon|quadril|parallelogram|trapez|rectangle set|properties/i.test(t) ? ['shapes2d', 'geoboard'] : /real-life|rectangular objects/i.test(t) ? ['shapehunt', 'shapes2d'] : /robot/i.test(t) ? ['shapepicture', 'patternblocks'] : /circle/i.test(t) ? ['shapes2d'] : ['shapes2d', 'geoboard'],
  'Shapes': () => ['shapes2d', 'geoboard', 'angle'],
  'Holiday & Themed Math': t => /odd and even/i.test(t) ? [ODD, H] : /by 3s/.test(t) ? [{ k: 'countingstick', step: 3 }, { k: 'hundred', multiples: 3 }] : /10, 100/.test(t) ? ['pvslide', PV] : /symmetry/i.test(t) ? ['symmetry'] : []
};
RULES['Geometry - 2D Shapes'] = RULES.Geometry;
function pick(full, grade) {
  const i = full.indexOf(' · '), topic = full.slice(0, i).replace(/^Math - (?!Geom)/, '').replace(/^Math - /, ''), t = full.slice(i + 3).replace(/^\d+\s+/, ''), g = grade === 'PK' ? -1 : grade === 'K' ? 0 : +String(grade).slice(1);
  if (!RULES[topic]) return null;
  const seen = new Set(), list = RULES[topic](t, g).map(x => typeof x === 'string' ? { k: x } : x).filter(x => !seen.has(x.k + (x.op || '')) && seen.add(x.k + (x.op || ''))).slice(0, 3);
  ALWAYS(topic, t).forEach(c => { if (!list.some(x => x.k === c.k && (x.op || '') === (c.op || '') || x.k === c.k && c.k === 'areamodel')) list.push(c); });
  return list;
}
// the signs a sheet works with, by its topic and title: fractions, a sheet about one sign only in its words, and numbers past our charts have none
function ALWAYS(topic, t) {
  if (/fraction|numerator|mixed number|millionth/i.test(t) || /^(Fractions|Integers|Percents|Ratios|Exponents)$/.test(topic)) return [];
  const TOPIC = { Addition: '+', Subtraction: '-', Multiplication: 'x', Division: '÷' }, one = TOPIC[topic]; let ops = one ? [one] : [];
  if (/^(Decimals|Money|Fact Families|Word Problems|Order of Operations|Holiday & Themed Math|Number Lines|Data & Graphs|Rounding & Estimation|Volume|Area & Perimeter|Equations|Number Sense)$/.test(topic)) {
    if (/\badd(?!ress|ing zero)|\bsums?\b|total|perimeter/i.test(t)) ops.push('+'); if (/subtract|differen|\bchange\b/i.test(t)) ops.push('-'); if (/multipl(?:y|ic)|\bproduct(?! odd)|\bvolume\b|\barea of (?:a )?(?:rect|square)/i.test(t)) ops.push('x'); if (/divi(?!sib)|quotient/i.test(t)) ops.push('÷');
  }
  if (/subtract/i.test(t) && one === '+' ) ops.push('-'); if (/addition|\badd\b/i.test(t) && one === '-') ops.push('+'); if (/division/i.test(t) && one === 'x') ops.push('÷'); if (/multiplication/i.test(t) && one === '÷') ops.push('x');
  const md = ops.filter(o => o === 'x' || o === '÷'), dec = topic === 'Decimals';
  return [...new Set(ops)].slice(0, 1).map(col).concat(md.length ? [md.includes('x') ? (dec ? { k: 'areamodel', mode: 'decimal', a: 1.2, b: 0.4 } : { k: AM }) : { k: AM, mode: 'divide' }] : []);
}
module.exports = { pick };
if (require.main === module) (async () => {
  const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto(`http://localhost:${/^\d+$/.test(process.argv[2]) ? process.argv[2] : 8811}/index.html`, { waitUntil: 'load' });
  await p.waitForFunction(() => window.WORKSHEETS && window.WORKSHEETS.s.length);
  const all = await p.evaluate(() => WORKSHEETS.s.map(s => [s[0], s[1], s[2]]));
  await b.close();
  const t = [], at = {}, s = {}; let none = 0;
  all.forEach(([id, n, g]) => { const r = pick(n, g); if (!r) throw new Error('no rule for the topic of: ' + n);
    if (process.argv.includes('--list')) console.log([g, n, r.map(c => JSON.stringify(c)).join(' ')].join('\t'));
    if (!r.length) { none++; return; }
    s[id] = r.map(c => { const k = JSON.stringify(c); if (!(k in at)) { at[k] = t.length; t.push(c); } return at[k]; }); });
  fs.writeFileSync(path.resolve(__dirname, '..', '..', 'home', 'mw4k_tools.json'), JSON.stringify({ t, s }));
  console.error(`${all.length} sheets, ${none} with no tool, ${t.length} set-ups`);
})();
