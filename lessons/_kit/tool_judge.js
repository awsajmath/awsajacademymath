// Does a tool's Show me end on the problem's answer? Reads words only, so the same rules run in the check and in its test.
//   judge(problem, tool) -> { is: 'fits' | 'word' | 'read' | 'off', why }
//   fits  it says the whole answer
//   word  the sum is right, but a yes / no / true / false problem never hears that word (stays on, goes on the list to fix)
//   read  a script cannot tell: somebody reads it (stays on, goes on the list to read)
//   part  it says a part of the answer, and the other tools of the problem say the rest (judgeRow; stays on, goes on the list to fix)
//   copy  a button after the first three that shows the very same steps as one before it (comes off the row)
//   off   the answer, or a part of it, is never said (comes off the lesson, goes on the list to fix)
const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
const TENS = 'twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
const NUMW = new RegExp('\\b(?:(?:' + ONES.concat(TENS).join('|') + '|hundred|thousand)(?:[ -]+(?:and )?(?=(?:' + ONES.concat(TENS).join('|') + '|hundred|thousand)\\b)|\\b))+', 'gi');
function wordValue(t) {
  let all = 0, cur = 0;
  for (const w of t.toLowerCase().split(/[^a-z]+/)) {
    const i = ONES.indexOf(w), j = TENS.indexOf(w);
    if (i >= 0) cur += i; else if (j >= 0) cur += 20 + 10 * j; else if (w === 'hundred') cur = (cur || 1) * 100; else if (w === 'thousand') { all += (cur || 1) * 1000; cur = 0; }
  }
  return all + cur;
}
const FRACW = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fourth: 4, fourths: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, seventh: 7, sevenths: 7, eighth: 8, eighths: 8, ninth: 9, ninths: 9, tenth: 10, tenths: 10, twelfth: 12, twelfths: 12, hundredth: 100, hundredths: 100, thousandth: 1000, thousandths: 1000 };
const tidy = t => String(t || '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\u2044/g, '/').replace(/\u00a0/g, ' ').replace(/[–—]/g, '−').replace(/(\d) (?=\d{3}\b(?!\/))/g, (m, d, i, s) => m).replace(/\s+/g, ' ').trim();
// every number a text says: 7,640  0.35  3/4  2 1/3  forty-one  3 fourths  a half
function numbers(t, words = true) {
  t = tidy(t); const out = [];
  t.replace(/(\d+) (\d+)\s?\/\s?(\d+)|(\d+)\s?\/\s?(\d+)|(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?|\.\d+/g, (m, w, a, b, n, d, i, f) => {
    if (w) { out.push(+w + a / b, a / b, +w); if (a.length + b.length < 5) out.push(+a, +b); }
    else if (n) { out.push(n / d); }
    else out.push(parseFloat(m.replace(/,/g, ''))); return m; });
  if (words) {
    (t.match(NUMW) || []).forEach(w => out.push(wordValue(w)));
    t.replace(/(\d+|\b(?:a|one|two|three|four|five|six|seven|eight|nine)\b) (half|halves|thirds?|quarters?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?|hundredths?|thousandths?)\b/gi, (m, n, d) => { const v = /\d/.test(n) ? +n : Math.max(1, ONES.indexOf(n.toLowerCase())); out.push(v / FRACW[d.toLowerCase()]); return m; });
    if (/\bhalf\b/i.test(t)) out.push(0.5);
  }
  return out.filter(Number.isFinite);
}
// the numbers an answer key asks for, as written (3/4 is one number, 2 1/3 is one number)
function asked(t) {
  const out = [];
  tidy(t).replace(/(\d+) (\d+)\s?\/\s?(\d+)|(\d+)\s?\/\s?(\d+)|(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?|\.\d+/g, (m, w, a, b, n, d) => { out.push(w ? +w + a / b : n ? n / d : parseFloat(m.replace(/,/g, ''))); return m; });
  return out;
}
const near = (a, b) => Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(a), Math.abs(b)) + 5e-7;
const has = (L, v) => L.some(x => near(x, v));
const STOP = new Set('a an the is are was were be of to in on at and or so it its this that there then than has have had with for from by as each every all one two you we they he she his her their your our do does did not no yes true false because circle write draw find show make count can will must also both same which who what how many much answer number numbers eg example word words shape'.split(' '));
const stem = w => w.replace(/ies$/, 'y').replace(/(ch|sh|x|ss)es$/, '$1').replace(/s$/, '').replace(/(..)(?:er|est|ed|ing)$/, '$1').replace(/(.)\1$/, '$1');
const content = t => [...new Set((tidy(t).toLowerCase().replace(/’s\b|'s\b/g, '').match(/[a-z]{2,}/g) || []).filter(w => !STOP.has(w)).map(stem))];
const VERDICT = /^\W*(?:answer:?\s*)?(yes|no|true|false|agree|disagree|correct|incorrect|right|wrong)\b/i;
const SAYS = { yes: /\b(?:yes|true|right|correct|agree|equal)\b/i, no: /\b(?:no|not|false|wrong|incorrect|disagree|unequal|isn.t|never|cannot|≠)\b|≠/i };
const isYes = w => /^(yes|true|agree|correct|right)$/i.test(w);

function judge(p, tool) {
  const parts = (tool.parts || []).filter(Boolean); if (!parts.length) return { is: 'none', why: tool.none || tool.err || 'no Show me' };
  const key0 = tidy(p.key || p.said), said = tidy(p.said);
  if (!key0) return { is: 'read', why: 'the problem has no written answer' };
  const ends = parts.map(x => x.steps[x.steps.length - 1] + ' ' + (x.eq || '')).join(' '), all = parts.map(x => x.steps.join(' ') + ' ' + (x.eq || '')).join(' ');
  const N = numbers(all), E = numbers(ends), given = asked(p.words || p.text);
  // riyals and dirhams: QR 4 and 35 dh may be said as 435 dh, and hours and minutes as minutes
  const pair = (x, y) => has(N, x * 100 + y) || has(N, x + y / 100) || has(N, x * 60 + y) || has(N, x * 12 + y) || has(N, x * 1000 + y);
  let core = key0.replace(/\([^()]*\)/g, ' ').replace(/^\s*[a-e]\)\s*/i, '').replace(/\b(?:e\.g\.|for example,?|any|such as)\b.*$/i, ' ').replace(/\s+/g, ' ').trim();
  // where a mark stands ("40: the 4th mark after 0", "61: 1 mark after 60") is a tip for the teacher, and "The next 2 numbers are" counts them
  core = core.replace(/(?:the )?\d+(?:st|nd|rd|th) mark(?: (?:after|before) \d+)?|\b\d+ marks? (?:after|before) \d+/gi, ' ').replace(/\b(next|last|first|missing) \d (numbers|times|terms)\b/gi, '$1 $2').replace(/(\d tens?(?: and)?) 0 ones/g, '$1').replace(/\s+/g, ' ').trim();
  // "How many?  2 tens and 8 ones is 28": the 28 is asked for, unless the problem talks about tens
  if (!/\btens?\b/i.test(p.words || p.text || '')) core = core.replace(/^\d+ tens?(?: and \d+ ones?)? (?:is|are|make) (?=\d+\.?$)/i, '');
  // "the 3rd coin (1 dh)": which one it is, not a number to say
  core = core.replace(/\b(the )\d+(?:st|nd|rd|th) (?=[a-z])/gi, '$1');
  // half past 10 is 10:30
  { const h = core.match(/^half past (\d+); \1:30\.?$/i); if (h) core = 'half past ' + h[1]; }
  // the jumps on the way ("−20 to 508 · −40 to 468 · 468"): the answer is the last number
  if (/^(?:[+−]\d[\d,]* to \d[\d,]* · )+\d[\d,]*$/.test(core)) core = core.split(' · ').pop();
  // "33. 7 + 6 = 13: write 3 ones ...": the answer is said first, the rest explains it
  const lead = core.match(/^((?:QR )?[\d.,/]*\d(?: ?[a-z%°²]+)?(?:(?:[;,·] ?| and )[\d.,/]*\d(?: ?[a-z%°²]+)?)*)\. (.+)$/i); if (lead && (lead[2].match(/[a-z]{2,}/gi) || []).length > 2) core = lead[1];
  // "Draw the money", "Draw the hands", "Draw a bar": the amount or the time is the answer, the rest says how the drawing looks
  if (/\bdraw\b/i.test(p.words || p.text || '')) core = core.replace(/^((?:QR \d+)?(?: and )?(?:\d+ dh)?): .*\+.*$/, '$1').replace(/^(\d+:\d\d)\. (?:Short|Long) hand.*$/i, '$1').replace(/\bbar from 0 to\b/i, 'bar to');
  // "9 ones, 0 tenths and 4 hundredths": an empty place need not be said when the whole number is
  if (/\b0 (?:ones|tens|hundreds|tenths|hundredths)\b/.test(core) && given.length === 1 && has(E, given[0])) core = core.replace(/\b0 (?:ones|tens|hundreds|tenths|hundredths)\b,?/g, ' ');
  const open = /\b(?:e\.g\.|for example|any |such as|answers? (?:may|can|will)|sample|more than one (?:answer|way)|one way:)/i.test(key0) || /\bfind (?:\d|two|three) (?:different |more )?(?:ways|numbers|totals|amounts|answers|pairs)\b/i.test(p.words || p.text || '') || /^check:|\balso works?\b|\bdo(?:es)? not (?:work|fit|count)\b/i.test(key0), v = key0.match(VERDICT);
  // what each sum of the key comes to
  const sums = [...core.replace(/(\d),(?=\d{3}\b)/g, '$1').matchAll(/[+−×÷*x][^=.;·]*?=\s*(?:QR\s*)?((?:\d+ )?\d+\/\d+|\d+(?:\.\d+)?)(?![\d/]|\s*[+−×÷])/g)].map(m => asked(m[1])[0]);
  const say = L => [...new Set(L)].map(x => String(+x.toFixed(4))).join(', ');

  // points ("(2, 4), (2, 2)"): every one is said
  const pts = !v && /^\W*(?:[A-Z]\W*)?\(\s*\d+(?:\.\d+)?, ?\d+(?:\.\d+)?\)/.test(key0) ? key0.match(/\(\s*\d+(?:\.\d+)?, ?\d+(?:\.\d+)?\s*\)/g).map(x => x.replace(/\s/g, '')) : [];
  if (pts.length) { const t = all.replace(/\s/g, ''), miss = pts.filter(x => !t.includes(x)); return miss.length ? { is: 'off', why: 'never says ' + miss.map(x => x.replace(',', ', ')).join(' ') } : { is: 'fits', why: '' }; }

  if (v) {
    const vs = key0.replace(/\([^()]*\)/g, ' ').match(/\b(?:true|false|yes|no)\b/gi) || [], lines = vs.filter((w, i) => /^(true|false)$/i.test(w)).length;
    let miss = sums.filter(x => !has(N, x)); if (miss.length && has(N, sums[sums.length - 1])) miss = [];
    const lastN = asked(core).pop(); if (miss.length && lines < 2 && /\d\D*$/.test(core) && !has(given, lastN) && has(E, lastN)) miss = [];      // "No. ... 3 + 1 = 4 hundreds. 450."
    if (miss.length) return { is: 'off', why: 'never says ' + say(miss) };
    if (lines > 1) { const got = parts.map(x => x.steps.join(' ').replace(/\bWhy\?.*?(?=Class echo|$)/g, ' ')).join(' ').match(/\b(?:true|false|right|wrong|yes|no|not)\b/gi) || []; if (got.length < lines) return { is: parts.length >= lines ? 'word' : 'off', why: parts.length >= lines ? 'no True or False at the end' : `works ${parts.length} of ${lines} lines` }; return { is: 'fits', why: '' }; }
    const y = isYes(v[1]), end = ends.replace(/\bWhy\?.*?(?=Class echo|$)/g, ' ');
    if ((y ? SAYS.yes : SAYS.no).test(end)) return { is: 'fits', why: '' };
    const c = asked(core); if (sums.length || (c.length && c.every(x => has(N, x)))) return { is: 'word', why: `never says ${v[1].toLowerCase()}` };
    return { is: 'read', why: `never says ${v[1].toLowerCase()}` };
  }
  if (open) {
    const L = asked(key0); return !L.length || L.some(x => has(E, x) && !has(given, x)) || content(key0).some(w => content(ends).includes(w) && !/^\d/.test(w)) && !L.length ? { is: 'fits', why: '' } : { is: 'read', why: 'the answer is open: any right answer' };
  }
  if (/\bor\b/.test(core) && /\d/.test(core)) {
    // "8 × 2, 2 × 8, 4 × 4, 16 × 1 or 1 × 16": one of them is enough
    const each = core.split(/\bor\b|,/).map(x => x.trim()).filter(Boolean), ways = (each.length > 2 && each.every(x => /\d [+−×÷] \d/.test(x)) ? each : core.split(/\bor\b/)).map(x => asked(x).filter(n => !has(given, n))).filter(x => x.length); if (ways.some(w => w.every(x => has(N, x)))) return { is: 'fits', why: '' };
  }
  const range = key0.match(/accept(?:s|ed)?[^\d]*([\d,.]*\d) ?(?:to|−|-) ?([\d,.]*\d)/i);
  if (range && E.some(x => x >= asked(range[1])[0] && x <= asked(range[2])[0])) return { is: 'fits', why: '' };
  const units = /\b(?:kg|g|km|m|cm|mm|L|mL)\b/.test(core), hasU = x => has(N, x) || (units && [10, 100, 1000].some(u => has(N, x * u) || has(N, x / u)));
  const EX = '((?:\\d+ )?\\d+/\\d+|\\d[\\d,]*(?:\\.\\d+)?(?: [+−×÷] \\d[\\d,]*(?:\\.\\d+)?)*)', sign = [...core.matchAll(new RegExp(EX + '\\s*(?:kg|g|km|m|cm|mm|L|mL|dh)?\\s*([<>])\\s*' + EX, 'g'))];
  // "3 + 6 > 7 + 1" may be compared as 9 > 8
  const worth = t => { const q = t.replace(/,/g, '').split(/ ([+−×÷]) /), o = [+q[0]]; for (let i = 1; i < q.length; i += 2) { const n = +q[i + 1]; if (q[i] === '×') o[o.length - 1] *= n; else if (q[i] === '÷') o[o.length - 1] /= n; else o.push(q[i] === '+' ? n : -n); } return o.reduce((x, y) => x + y, 0); };
  const hasX = t => (/ [+−×÷] /.test(t) ? has(N, worth(t)) || asked(t).every(x => has(N, x)) : hasU(asked(t)[0]));
  let need = sums.length ? sums : asked(core), fresh = need.filter(x => !has(given, x)); if (fresh.length) need = fresh;
  if (sign.length && !sums.length) {
    const w = sign.filter(m => !(hasX(m[1]) && hasX(m[3])));
    if (w.length) return { is: 'off', why: 'never compares ' + w.map(m => m[1] + ' and ' + m[3]).join(' · ') };
    return /[<>]|greater|less|more|fewer|smaller|bigger|longer|shorter|heavier|lighter|least|most/i.test(ends) ? { is: 'fits', why: '' } : { is: 'read', why: 'does not compare at the end' };
  }
  if (need.length) {
    let miss = need.filter(x => !has(N, x));
    if (miss.length && /\b(?:QR|riyals?|dh|dirhams?|hours?|h|min|minutes?|cm|m|ft|in|kg|g|L|mL)\b|:/.test(core)) { const A = asked(core); A.forEach((x, i) => { if (i + 1 < A.length && pair(x, A[i + 1])) miss = miss.filter(y => y !== x && y !== A[i + 1]); }); }
    // riyals compared as dirhams: QR 11 > QR 5 and 75 dh is 1,100 > 575
    if (/QR [\d,]+(?: and \d+ dh)? [<>] QR/.test(core)) miss = miss.filter(x => !has(E, x * 100));
    // "7 tenths" may be said as 7/10
    if (miss.length) tidy(core).replace(/(\d+) (thirds?|quarters?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?|hundredths?|thousandths?)\b/gi, (m, n, d) => { const f = n / FRACW[d.toLowerCase()]; if (has(N, f) && !has(given, f)) miss = miss.filter(x => x !== +n); return m; });
    // the tool ends on the last answer, and what it leaves out is only a step on the way there (46 + 4 = 50, 50 + 3 = 53)
    const A0 = asked(core), last = A0[A0.length - 1], way = A0.slice(0, -1), exp = p.words ? tidy(p.words).match(/\d[\d,]*(?:\.\d+)?(?: [+−×÷] \d[\d,]*(?:\.\d+)?)+/g) || [] : [];
    // the sum the problem asks for stands there twice ("Find 638 ÷ 3. 600 ÷ 3 = ... 638 ÷ 3 ="): the tool works out that one
    const twice = exp.length > 2 && exp.lastIndexOf(exp[0]) > 0 ? exp[0] : null;
    // one sum and nothing else to write: the tool ends on that sum, whatever way the key works it out ("742 ÷ 2": 7 ÷ 2 = 3 r 1 ...)
    const flat = t => t.replace(/QR |,/g, ''), one = [...new Set((flat(tidy(p.words)).match(/\d+(?:\.\d+)? [+−×÷] \d+(?:\.\d+)?/g) || []))];
    if (miss.length && one.length === 1 && (p.words.match(/=/g) || []).length <= 1 && !/:\s*$/.test(p.words.trim()) && flat(tidy(ends)).includes(one[0] + ' = ' + last)) miss = [];
    if (miss.length && twice && tidy(ends).includes(twice) && has(E, last)) miss = [];
    if (miss.length && way.length && !miss.includes(last) && has(E, last)) {
      const eqs = core.split(/[,;·]|\. /).filter(x => x.includes('=')), used = eqs.length > 1 ? asked(eqs[eqs.length - 1].split('=')[0]) : [];
      if (miss.every(x => has(used, x)) || near(way.reduce((a, b) => a + b, 0), last) || near(way.reduce((a, b) => a * b, 1), last) || (last > 0 && miss.every(x => x > 0 && Number.isInteger(Math.round(Math.log10(last / x) * 1e9) / 1e9) && last > x)) || (way.length === 2 && near(Math.abs(way[0] - way[1]), last))) miss = [];
    }
    if (miss.length) {
      // numbers in a sentence that explains ("B. It has 1 circle and 1 point.") are not the answer
      if (!sums.length && /[a-z]{3,}.*[a-z]{3,}.*[a-z]{3,}.*[a-z]{3,}/i.test(core) && !/^\W*(?:QR )?[\d.,/ ]+/.test(core)) {
        const s = asked(said.replace(/\([^()]*\)/g, ' ')).filter(x => !has(given, x));
        if (!s.length || s.every(x => has(N, x))) { const k = content(core), w = content(ends); return k.filter(x => w.includes(x)).length >= Math.max(1, k.length / 3) ? { is: 'fits', why: '' } : { is: 'read', why: 'never says ' + say(miss) }; }
      }
      // only numbers the problem itself gives, or the answer said in another way ("2 kg (1,200 g + 800 g = 2,000 g)")
      const other = (key0.match(/\([^()]*\)/g) || []).join(' ').match(/= *([\d,.]*\d)/g) || [];
      const about = /^(?:\w+ )?(?:is )?about\b/i.test(core) && need.length === 1 && E.some(x => Math.abs(x - need[0]) <= need[0] * 0.1);
      if (about || (!sums.length && !fresh.length) || other.some(x => has(E, asked(x)[0]))) return { is: 'read', why: 'never says ' + say(miss) };
      return { is: 'off', why: 'never says ' + say(miss) + (miss.length < need.length ? ' (says ' + say(need.filter(x => !miss.includes(x))) + ')' : '') };
    }
    const kw = content(core), ew = content(ends);
    const part = []; tidy(core).replace(/(\d+) (thirds?|quarters?|fourths?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|twelfths?|hundredths?|thousandths?)\b/gi, (m, n, d) => { part.push(n / FRACW[d.toLowerCase()]); return m; });
    return need.concat(part).some(x => has(E, x)) || parts.length > 1 || (kw.length && kw.filter(x => ew.includes(x)).length >= kw.length / 3) ? { is: 'fits', why: '' } : { is: 'read', why: 'says ' + say(need) + ', but not at the end' };
  }
  // only signs ("<", "=. <."): as many comparings at the end of the parts, with the same signs in the same order
  const signs = core.replace(/\band\b/g, ' ').replace(/[.,;·\s]/g, '');
  if (/^[<>=]+$/.test(signs)) {
    const eq = parts.map(x => (x.eq + ' ' + x.steps[x.steps.length - 1]).match(/[<>=]/g) || []);
    if (parts.length >= signs.length ? [...signs].every((c, i) => eq[i].includes(c)) : signs.length === 1 && eq[0].includes(signs)) return { is: 'fits', why: '' };
    // one Show me for all the pairs: its line on top holds every sign, in order ("1 week < 8 days , 12 months = 1 year")
    if (signs.length > 1 && parts.length === 1 && (parts[0].eq.match(/[<>=]/g) || []).join('') === signs) return { is: 'fits', why: '' };
    // the same pair may be said the other way round (the tool puts the greater number first)
    if (signs.length === 1 && given.length >= 2 && /[<>]/.test(signs) && eq[0].some(c => /[<>]/.test(c))) return { is: 'fits', why: '' };
    if (signs.length === 1 && signs !== '=' && given.length >= 2 && given.slice(0, 2).every(x => has(N, x)) && /greater|less|more|fewer/i.test(ends)) return { is: 'fits', why: '' };
    return signs.length > 1 && parts.length < signs.length ? { is: 'read', why: `works ${parts.length} of ${signs.length} pairs` } : { is: 'read', why: 'does not compare at the end' };
  }
  // only letters ("B", "A and C", "c) 1 m"): the same letters at the end
  const let0 = key0.replace(/\([^()]*\)/g, ' ').match(/^\W*([A-F](?:\s*(?:,|and|·|&)\s*[A-F])*)\b(?![’'])/) || null;
  if (let0) { const L = let0[1].match(/[A-F]/g), g = ends.replace(/\bA(?= (?!and\b|or\b)[a-z])/g, ' '); if (L.every(x => new RegExp('\\b' + x + '\\b').test(g))) return { is: 'fits', why: '' }; }
  // Roman numerals ("LV · LXXII · XLI"): each one is said
  const rom = core.match(/\b(?=[IVXLCDM]{2,}\b|[VX]\b)[IVXLCDM]+\b/g) || []; if (rom.length && !/[a-z]{2,}/.test(core)) { const miss = rom.filter(x => !new RegExp('\\b' + x + '\\b').test(all)); return miss.length ? { is: 'word', why: 'never says ' + miss.join(', ') } : { is: 'fits', why: '' }; }
  // a unit ("m"), or the one shape to circle ("the circle")
  const unit = core.match(/^\W*(mm|cm|m|km|g|kg|mL|L|in|ft)\W*$/); if (unit && new RegExp('\\b(?:is|is a|unit is|unit : ?\\d*) ?' + unit[1] + '\\b|\\d ' + unit[1] + ' (?:long|tall|wide|heavy|high)|: \\d+ ' + unit[1] + '\\b', 'i').test(ends)) return { is: 'fits', why: '' };
  if (/^\W*the circle\b/i.test(core) && /\b(?:the|a) circle\b/i.test(ends)) return { is: 'fits', why: '' };
  const k = content(core), w = content(ends), aw = content(all), hit = k.filter(x => w.includes(x));
  // letters of any kind ("a), b) and d)", "S", "p.m."): the same ones at the end
  if (!k.length) { const one = core.replace(/\b(?:and|circle|the|is|are|answer)\b/gi, ' ').match(/[a-z]+/gi) || []; if (one.length && one.every(x => new RegExp('\\b' + x + '\\b' + (x === 'a' ? '(?! [a-z]{3})' : '')).test(ends))) return { is: 'fits', why: '' }; }
  // points only ("(−3, 2)", "(1, −1) (3, −1)", "a) (8, 3)"): every number at the end, each with its own sign
  if (!k.length && /\([^()]*\d[^()]*,[^()]*\d[^()]*\)/.test(key0)) { const pts = t => (tidy(t).match(/\( ?[−-]?\d+(?:\.\d+)? ?, ?[−-]?\d+(?:\.\d+)? ?\)/g) || []).map(x => x.replace(/[ ()]/g, '').replace(/-/g, '−')), want = pts(key0), got = pts(ends + ' ' + parts.map(x => x.eq || '').join(' ')); if (want.length && want.every(x => got.includes(x))) return { is: 'fits', why: '' }; }
  if (!k.length) return { is: 'read', why: 'the answer is a letter or a picture' };
  if (hit.length >= Math.max(1, k.length / 3)) return { is: 'fits', why: '' };
  return { is: 'read', why: k.some(x => aw.includes(x)) ? 'the answer is not in the last step' : 'the words of the answer are never said' };
}
// all tools of a problem. Two tools that share the work (one shows 5 × 8, the other 4 × 8) say the whole answer together: they stay on
// The tools after the first three (at: x...) are judged one by one: a tool there has to say the whole answer itself
const isExtra = t => /^x/.test(String(t.at));
function judgeRow(p) {
  if (p.tools.some(isExtra)) { const M = p.tools.filter(t => !isExtra(t)), J = judgeRow(Object.assign({}, p, { tools: M })); const seen = {};
    // a button after the first three with the same tool and the very same steps as a button before it: one of them is enough
    return p.tools.map(t => { const r = isExtra(t) ? judge(p, t) : J[M.indexOf(t)], k = t.k + '|' + JSON.stringify((t.parts || []).filter(Boolean)); if (r.is !== 'fits') return r; if (seen[k] && isExtra(t)) return { is: 'copy', why: 'the same steps as another button' }; seen[k] = 1; return r; }); }
  const R = p.tools.map(t => judge(p, t)), off = R.map((r, i) => (r.is === 'off' ? i : -1)).filter(i => i >= 0);
  if (off.length > 1 && judge(p, { parts: off.flatMap(i => p.tools[i].parts) }).is === 'fits') off.forEach(i => { R[i] = { is: 'part', why: R[i].why + '; the other tools of this problem do' }; });
  return R;
}
module.exports = { judge, judgeRow, isExtra, numbers, asked };
