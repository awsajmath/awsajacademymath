const check = (rec) => {
  const hits = []; const H = (c, d) => hits.push([c, d]);
  if (!rec.opened) { H(1, 'Steps would not open'); return hits; }
  const S = rec.S, M = rec.M, P = rec.prompt;
  const nums = s => (String(s).match(/\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?/g) || []).map(x => +x.replace(/,/g, ''));
  // a list in the words ("35, 40, 45, □"): its numbers; else every number in the words
  const lst = (P.match(/(?:(?:\d[\d,.]*|□)\s*,\s*){2,}(?:\d[\d,.]*|□)/g) || []).sort((a, b) => b.length - a.length)[0];
  const pn = lst ? nums(lst.replace(/,\s/g, ' ; ')) : nums(P), key = rec.keys.map(x => String(x).replace(/,/g, ''));
  const seq = pn.length >= 3 && /□|_/.test(rec.prompt + (S[0] && S[0].glyph ? '□' : '')) && (() => { const d = pn[1] - pn[0]; return d && pn.every((x, i) => !i || x - pn[i - 1] === d); })();
  // 2: every step changes the picture
  S.forEach((s, i) => { if (i && s.html === S[i - 1].html) H(2, `step ${i + 1} leaves the picture unchanged`); });
  if (S.some(s => !s.html || +String(s.html).split(':')[0] < 30)) H(2, 'a step with no picture');
  // 3: the problem's own picture, big; no thumbnail
  if (rec.hasPic && /^(chips|eq|count|groups|b10)$/.test(rec.vis)) H(3, `card picture, Steps draw ${rec.vis} instead`);
  if (rec.hasPic && rec.vis === 'pv' && /hundreds|tens|ones|flats?|rods?|cubes?|jars?|count/i.test(P)) H(3, 'card picture of pieces, Steps draw a generic chart and blocks');
  if (S[0].thumb && S[0].thumb < (rec.cardArea != null ? rec.cardArea * 0.8 : 60000)) H(3, 'the problem picture is a thumbnail in the problem line');
  // 3b: the picture fills the drawing area (at least 80% of its width or of its height; Tim, 5 Dec)
  // (the whole picture, as on the last step: step 1 of a number line shows only its start)
  const fl = S.filter(s => s.fill).map(s => s.fill), fw = fl.length ? Math.max(...fl.map(f => f[0])) : 1, fh = fl.length ? Math.max(...fl.map(f => f[1])) : 1;
  if (rec.vis !== 'chips' && Math.max(fw, fh) < 0.8) H(3, `the picture uses under 80% of the drawing area (${fw} x ${fh})`);
  // 4: starts from the beginning
  const eq0 = /(\d[\d,]*)\s*[+−-]\s*(\d[\d,]*|□)/.exec(P);
  const first = lst ? pn[0] : eq0 ? +eq0[1].replace(/,/g, '') : null;
  // addition counts on from the larger number (Tim, 6 Dec): 2 + 9 starts at 9
  const big0 = !lst && eq0 && /\+/.test(eq0[0]) && /^\d/.test(eq0[2]) ? Math.max(first, +eq0[2].replace(/,/g, '')) : first;
  if (/^(hops|seq)$/.test(rec.vis) && first != null && !S[0].texts.some(t => { const v = +t.replace(/[,−]/g, ''); return v === first || v === big0; })) H(4, `number line does not start at ${big0}`);
  // 5: one hop / one piece per Next; running total
  S.forEach((s, i) => { if (s.nl && i) { const prev = S[i - 1].nl ? S[i - 1].nl.hops : 0; if (s.nl.hops - prev > 1 && !s.together) H(5, `step ${i + 1} adds ${s.nl.hops - prev} hops`); } });
  if (/hundreds|tens|ones/i.test(P) && /^(pv|pic|b10|b10pic)$/.test(rec.vis) && key.length === 1 && +key[0] >= 10) {
    const d = String(key[0]).split('').map(Number), want = d.reduce((a, x) => a + (x <= 5 ? x : 3), 0);
    if (M < Math.min(want, 4)) H(5, `base-ten counted in ${M} steps (${key[0]}: one piece per Next)`);
  }
  // 6: never the answer early
  const noteOf = (s, i) => String(s.note || '').startsWith(String(i + 1)) ? String(s.note).slice(String(i + 1).length) : String(s.note || '');   // the DOM note starts with its step number
  const ansSeen = k => S.slice(0, k + 1).some((s, i) => key.some(a => nums(noteOf(s, i)).some(x => String(x) === a)));
  S.forEach((s, i) => { if (i === M - 1 || !key.length || /^(pic|b10pic)$/.test(rec.vis)) return;
    const joined = s.texts.filter(t => /^\d$/.test(t)).join('');
    const shows = key.filter(a => a.length && !nums(P).some(x => String(x) === a) && (s.texts.some(t => t.replace(/[,\s]/g, '') === a) || (a.length > 1 && joined.includes(a))));
    if (shows.length && !ansSeen(i)) H(6, `step ${i + 1} picture shows the answer ${shows[0]}`); });
  // 7: predict step for sequences
  if (seq && !S.slice(0, -1).some(s => s.dashed && s.qmark)) H(7, 'no "What comes next?" step with a dashed hop to ?');
  
  // 8: number lines
  const last = S[M - 1];
  S.forEach((s, i) => { if (!s.nl) return; if (s.nl.unl) H(8, `step ${i + 1}: ${s.nl.unl} unlabelled ticks`); });
  if (last.nl) {
    // a context range (Tim, 6 Dec): 0 to 10, 0 to 20 or the surrounding ten or hundred, not only the start and the end
    const nlab = new Set(last.nl.labCol.map(x => x[0]).filter(t => /^[\d,.]+$/.test(t))).size;
    if (nlab <= 2) H(8, `the line shows only ${nlab} numbers (the start and the end): no context range`);
    if (last.nl.rules < last.nl.hops) H(8, `${last.nl.hops - last.nl.rules} hops without a rule label`);
    const un = t => t.replace(/^[+−-]\s?/, '').replace(/,/g, ''), signed = t => /^[+−-]/.test(t);
    const givenNotBlue = last.nl.labCol.filter(([t, c]) => pn.includes(+un(t)) && !key.includes(un(t)) && c !== '#1565C0' && !(signed(t) && /^#(2E7D32|6E4300|C98A00)$/.test(c)));
    if (givenNotBlue.length) H(8, `given numbers not blue: ${givenNotBlue.map(x => x[0]).join(' ')}`);
    if (key.length && !last.nl.labCol.some(([t, c]) => key.includes(t.replace(/^[+−-]\s?/, '').replace(/,/g, '')) && c === '#2E7D32')) H(8, 'the answer is not green on the line');
  }
  // 9: shape and colour patterns
  if (/pattern|comes next|repeat/i.test(P) && rec.hasPic && !seq && rec.vis !== 'pattern') H(9, 'pattern: no ring per repeat, predict, fill');
  // 10: art
  if (S.some(s => s.grey)) H(10, 'grey placeholder pieces');
  if (rec.vis === 'pv' && /hundreds|tens|ones/i.test(P) && !S.some(s => s.styleA)) H(10, 'base-ten pieces not in style A');
  if (S.some(s => s.clock && !s.sharedClock)) H(10, 'own clock, not the shared clock');
  if (S.some(s => s.ratio[0] < 0.55 && s.ratio[1] < 0.45)) H(10, 'picture small in the Steps area');
  // 11: problem line
  if (/[□☐▢]|_{2,}/.test(P)) H(11, 'placeholder glyph (□ or ?) in the problem line');
  if (!S[0].abox.length && /□/.test(P)) H(11, 'no answer box in the problem line');
  // 12: last step writes the answer in the problem's box (green), and it is right
  if (S[0].abox.length && !last.abox.some(b => b.t && b.green)) H(12, 'the last step does not fill the answer box');
  // (the point / comma of a decimal is a drawn separator, not text)
  else if (key.length && !last.abox.some(b => key.some(k => k.replace(/[^0-9]/g, '') === b.t.replace(/[^0-9]/g, '')))) H(12, `answer box ${last.abox.map(b => b.t).join(' ')} is not the key ${key.join(' ')}`);
  if (key.length && !key.some(a => last.texts.concat([rec.steps[M - 1] || '']).join(' ').replace(/,/g, '').includes(a)) && !(rec.vis === 'seq' || rec.vis === 'b10' || rec.vis === 'b10pic')) H(12, `answer differs from the key ${key.join(' ')}`);
  // 13: fit
  S.forEach((s, i) => { if (s.over) H(13, `step ${i + 1}: runs past the Steps view`); });
  if (!last.inView) H(13, 'the last step is not scrolled into view');
  // 14: the guide follows each step
  const nosay = rec.said.map((x, i) => x ? -1 : i + 1).filter(i => i > 0);
  if (rec.said.length !== M) H(14, `guide got ${rec.said.length} of ${M} steps`); else if (nosay.length) H(14, `no SAY on step ${nosay.join(',')}`);
  // 15: the problem's picture in the centre, big; never a thumbnail beside a dashed "?" stand-in
  if (rec.hasPic && S.some(s => s.thumb) && S.some(s => s.qmark && s.dashed)) H(15, 'corner thumbnail of the picture and a "?" placeholder in the middle');
  // (the whole picture, as on the last step: an early step draws part of a picture that keeps its place)
  if (last.cen != null && last.cen > 0.12 && rec.vis !== 'chips') H(15, `the drawing is off centre (${last.cen} of the width)`);
  // 16: every step shows what it says: a number the step names (new on that step, not the step number) is drawn on that step
  if (!/^(chips|eq)$/.test(rec.vis)) S.forEach((s, i) => { const said = nums(noteOf(s, i)), before = new Set([].concat(...S.slice(0, i).map((x, j) => nums(noteOf(x, j)))));
    const drawn = s.texts.join(' ').replace(/,/g, ''), miss = said.filter(x => !before.has(x) && x > 1 && !drawn.split(/[^\d.]+/).includes(String(x)));
    if (miss.length && i < M - 1) H(16, `step ${i + 1} says ${miss.join(', ')} but does not draw it`); });
  // 17: a comparison (same size? equal? <, > or =) ends with a clear visual verdict
  if (/same size|are (the parts|they) equal|equal parts\?|<, > or =|compare|is it fair|does this show (a|one|1) /i.test(P) && !S.some(s => s.verdict)) H(17, 'comparison with no visual verdict (=, ≠, <, >)');
  // 18: the strategy the lesson teaches: equal groups one hop each on one line; no split hop the lesson does not teach
  const rg = /(?:^|[^\d])(\d+)((?:\s*\+\s*\1(?![\d]))+)/.exec(P), bridgeL = /bridg|make[- ](a[- ])?(10|ten)\b|(across|through|cross(ing)?)[- ](a[- ]|the[- ])?(10|ten)\b/i.test(rec.lessonT || '');
  if (rg && (rg[2].match(/\+/g) || []).length >= 2 && (S.some(s => s.nparts > 1) || S.some(s => s.carry))) H(18, 'equal groups split into parts with "carry down" (one line, one hop per group)');
  const one = /(?:^|[^\d,])(\d+)\s*([+−-])\s*(\d)(?![\d,])\s*=/.exec(P);
  if (one && !bridgeL && !/\b(make|makes|made) (a )?(10|ten)\b|\bbridg/i.test((rec.steps || []).join(" ")) && last.nl && last.nl.sizes && last.nl.sizes.length === 2 && last.nl.sizes[0] + last.nl.sizes[1] === +one[3]) H(18, `${one[1]} ${one[2]} ${one[3]} split through a ten in a lesson that does not teach bridging`);
  // 18 (Tim, 6 Dec; sped-strategy audit S2, S3, D1): count on from the larger number; no counting in ones past 3 from
  // grade 1; the picture is the lesson's own model (column or base-ten lessons get the column, not hops)
  const ab = /(?:^|[^\d,.])(\d{1,3})\s*\+\s*(\d{1,3})\s*=\s*(?:□|$)/.exec(P);
  if (ab && rec.vis === 'hops' && +ab[2] > +ab[1] && S[0] && S[0].texts.includes(ab[1]) && !S[0].texts.includes(ab[2])) H(18, `${ab[1]} + ${ab[2]} counts on from the smaller number`);
  const g0 = rec.slug ? rec.slug.split('-')[0] : '';
  if (last.nl && last.nl.sizes && !/^(pk|k)$/.test(g0) && !/count/i.test(rec.lessonT || '') && last.nl.sizes.filter(x => x === 1).length > 3) H(18, 'counts in ones past 3');
  const big = /(\d{2,})\s*[+−-]\s*(\d{2,})/.exec(P);
  if (big && /^(column|pv)$/.test(rec.lmodel || '') && rec.vis === 'hops') H(18, `the lesson's model is ${rec.lmodel === 'pv' ? 'base ten / place value' : 'the column method'}, Steps draw a number line`);
  // multiplication and division facts 0 to 12 (Tim, 6 Dec): skip counting, not anchor or derived facts
  const mf = /\b(\d{1,2})\s*[×x]\s*(\d{1,2})\b/.exec(P);
  if (mf && +mf[1] <= 12 && +mf[2] <= 12 && /\b(known fact|derive|double (it|the)|half of|use \d+\s*[×x]\s*\d+ to|\d+\s*[×x]\s*\d+ is \d+, so)\b/i.test((rec.steps || []).join(' ')) && !/skip|count in/i.test((rec.steps || []).join(' '))) H(18, `${mf[1]} × ${mf[2]}: a derived fact, not skip counting`);
  if (rec.lmodel === 'bar' && /^(hops|chips|groups)$/.test(rec.vis || '') && (P.match(/[a-z]{3,}/gi) || []).length >= 8) H(18, `the lesson's model is the bar model, Steps draw ${rec.vis}`);
  // 19: arrows: a filled head on each hop, ending within 2 px of its tick, inside the view, no labels overlapping
  S.forEach((s, i) => { const n = s.nl; if (!n || !n.hops) return;
    if (n.heads < n.hops) H(19, `step ${i + 1}: ${n.hops - n.heads} hops without a filled arrowhead`);
    if (n.endOff > 2) H(19, `step ${i + 1}: an arrow ends ${n.endOff} px from its tick`);
    if (n.outView) H(19, `step ${i + 1}: ${n.outView} arcs leave the view`);
    if (n.lapLab) H(19, `step ${i + 1}: ${n.lapLab} labels overlap`); });
  // 20: a placeholder run (Tim, 5 Dec: "placeholder step by step explanations that are really nothing"): a generic drawing
  // (a row of counters or dots, a "?" box, a number badge) where the problem has its own picture, steps that never change the
  // picture, or steps with no picture at all
  const ph = placeholder(rec); if (ph) H(20, `placeholder (${ph}): ${typeOf(rec)}`);
  // 21: visual mismatch (Tim, 5 Dec): the Steps picture is not the problem's own picture (another kind of drawing)
  const mm = mismatch(rec); if (mm && !ph) H(21, `visual mismatch: ${mm}`);
  // 22: the main idea (Tim, 5 Dec): step 1 names what we find or decide; the last step answers the question in its own words
  const W = (rec.steps || []).map(String);
  if (W.length) { const m = mainIdea(rec, W); if (m) H(22, m); }
  // 23: atomized: one small thinking move per step, no skipped reasoning, no padding
  if (W.length) atoms(rec, W).forEach(d => H(23, d));
  return hits;
};
// the Steps drawings that are the card's own picture; a drawing of the same kind as the card's (a number line, a clock)
const OWN = /^(pic|b10pic|split|rcgrid|tally|plane)$/;
function mismatch(rec) {
  if (!rec.hasPic || OWN.test(rec.vis || '')) return '';
  const k = rec.cardKind || '';
  if (k === 'number line' && /^(hops|seq|round)$/.test(rec.vis)) return '';
  if (k === 'clock' && rec.vis === 'clock') return '';
  return `the card shows ${k || 'a picture'}, Steps draw ${rec.vis}`;
}
check.mismatch = mismatch;
function placeholder(rec) {
  const S = rec.S || [];
  if (!S.length) return '';
  if (S.every(s => !s.html || +String(s.html).split(':')[0] < 30)) return 'text only';
  if (rec.hasPic && /^(chips|count|eq)$/.test(rec.vis)) return 'generic ' + rec.vis + ' drawing, not the problem picture';
  if (S.some(s => s.qmark && s.dashed && s.vis === 'chips')) return '"?" box';
  if (S.length > 1 && S.every((s, i) => !i || s.html === S[i - 1].html)) return 'the picture never changes';
  if (rec.vis === 'chips' && S.every(s => s.texts.length <= 2)) return 'a number badge';
  return '';
}
// the kind of problem, for the counts by type
function typeOf(rec) {
  const t = (rec.prompt + ' ' + (rec.steps || []).join(' ')).toLowerCase();
  const T = [['tally', /tally/], ['clock', /clock|o'clock|half past|quarter (past|to)|minutes? past|\d:\d\d/], ['money', /coins?|notes?|dirhams?|cents?|\$|dollars?|fils/],
    ['parts and fractions', /equal parts|same size|half|halves|third|quarter|fraction|shade/], ['rows, columns, arrays', /rows?|columns?|array/],
    ['chart or graph', /chart|graph|pictogram|table|tally|block diagram/], ['shapes', /shape|triangle|square|circle|rectangle|sides?|corners?|vertices|faces|edges/],
    ['measure', /length|cm\b|metres?|\bm\b|mass|kg\b|\bg\b|capacity|litres?|ml\b|ruler|scale/], ['base-ten', /hundreds|tens|ones|place value|base.ten/],
    ['number line', /number line|jump|hop/], ['pattern', /pattern|comes next|sequence/], ['groups', /groups?|shares?|each/],
    ['add or subtract', /[+−-]|add|sum|total|more|less|difference|take away/]];
  for (const [n, r] of T) if (r.test(t)) return n;
  return 'other';
}
// 22 and 23 (Tim, 5 Dec): the pedagogy of the step words
const STOP = new Set('a an the is are was were be of in on at to and or for with this that these those it its how many much what which who do does did you we your our there here each one can will show write find look count number numbers answer box total same than then so'.split(' '));
const words = t => (String(t).toLowerCase().match(/[a-z]{3,}/g) || []).filter(w => !STOP.has(w)).map(w => w.replace(/(es|s)$/, ''));
const EQ = /\d[\d,.]*\s*[+−\-×x÷*/]\s*\d[\d,.]*\s*=\s*\d/g;
const FIND = /\b(find|work out|decide|check|we need|how many|how much|what|which|is it|are (the|they|both)|does|do the|compare|question|ask|start|look at|count)\b/i;
function mainIdea(rec, W) {
  const P = String(rec.prompt || ''), M = W.length, last = W[M - 1], first = W[0];
  const pw = new Set(words(P)), key = (rec.keys || []).map(k => String(k).replace(/,/g, '')).filter(Boolean);
  const shares = t => words(t).some(w => pw.has(w));
  // the run only computes: every step is an equation or a bare number
  if (M > 1 && W.every(t => !/[a-z]{3,}/i.test(t.replace(EQ, '')))) return 'only computes: no step says what we find or why';
  // the run only describes: no step has a number, a sign or a verdict
  if (key.length && W.every(t => !/\d|[<>=≠]|\b(yes|no|true|false)\b/i.test(t))) return 'only describes: no step works toward the answer';
  if (!rec.goal) return 'no "We find" goal line';   // the house style (Tim, 6 Dec): every run has one
  if (M > 1 && !rec.goal && !FIND.test(first) && !shares(first) && !/\d/.test(first)) return 'step 1 does not name what we find or decide';
  // the last step answers in the problem's own words: the answer (or verdict) and a word of the question, or "so"
  const verdict = /\b(yes|no|true|false)\b|[<>=≠]/i.test(last);
  const hasKey = !key.length || key.some(k => last.replace(/,/g, '').includes(k)) || verdict;
  if (!hasKey) return 'the last step does not give the answer';
  // a number sentence: the last step writes the problem's own sum with its answer ("300 + 600 = 900")
  const ex = /(\d[\d,.]*\s*[+−\-×x÷]\s*\d[\d,.]*)/.exec(P), flat = x => String(x).replace(/[\s,]/g, '');
  const ownSum = ex && flat(last).includes(flat(ex[1])) && /=/.test(last);
  if (M > 1 && !ownSum && !shares(last) && !/\bso\b|\bbecause\b/i.test(last)) return 'the last step gives the answer but does not tie it to the question';
  // Tim, 6 Dec: every run ends with one Why prompt the student answers by pointing
  if (!/^Why\?.*\b(point|show)\b/i.test(String(rec.why || ''))) return 'no Why prompt to answer by pointing at the end';
  return '';
}
function atoms(rec, W) {
  const out = [], P = String(rec.prompt || '').toLowerCase(), M = W.length, all = W.join(' ').toLowerCase();
  W.forEach((t, i) => {
    const eqs = (String(t).replace(/(^|[.!?]\s+)So\b[^]*$/, '').match(EQ) || []).length;   // the "So ..." line ties back to the question: not a move
    if (eqs >= 2) out.push(`step ${i + 1} makes ${eqs} moves (${eqs} sums in one step)`);
    else if (/\b(and then|, then|then)\b/i.test(t) && /\d/.test(t) && (t.match(/\d+/g) || []).length >= 4) out.push(`step ${i + 1} makes two moves ("then")`);
    if (i && t.trim().toLowerCase() === W[i - 1].trim().toLowerCase()) out.push(`step ${i + 1} repeats step ${i} (padding)`);
  });
  const key = (rec.keys || []).map(k => String(k).replace(/,/g, '')).filter(Boolean);
  const opP = /\d\s*[+−\-×÷]\s*\d|how many|how much|total|altogether|left/.test(P);
  if (M === 1 && opP) out.push('one step from the problem to the answer');
  else if (M === 2 && opP && key.length === 1 && key.some(k => W[0].replace(/,/g, '').includes(k))) out.push('jumps from the picture to the answer in step 1');
  // readability (Atomisation planner): one action verb per line, at most 8 words per line (a line is a sentence)
  const VERB = /^(count|add|write|read|circle|draw|move|take|find|put|shade|fill|colou?r|start|stop|look|check|jump|hop|split|share|make|subtract|multiply|divide|line|compare|cross|ring|match|sort|order|round|measure|underline|exchange|carry|regroup|double|halve|try|show|use|work|say|point|tick|join|partition|swap|fold|mark)$/i;
  W.forEach((t, i) => String(t).replace(/\bSo\b[^]*$/, '').split(/(?<=[.!?])\s+/).forEach(line => {
    const w = line.match(/[A-Za-z]+(?:['’][a-z]+)?|\d[\d,.]*(?:\s*[+−\-×÷=<>]\s*[\d□?][\d,.]*)*/g) || [];   // an equation counts as one word (Tim, 6 Dec)
    if (w.length > 8) out.push(`step ${i + 1}: a line of ${w.length} words (at most 8)`);
    const v = line.split(/[,;:]?\s+(?:and|then)\s+|;\s*/i).filter(seg => VERB.test((seg.trim().match(/^[A-Za-z]+/) || [''])[0]));
    if (v.length >= 2) out.push(`step ${i + 1}: two actions on one line`);
  }));
  // house words (sped-strategy W6, W8): exchange, not carry or borrow; groups of, not lots of; no vague step
  W.forEach((t, i) => { const m = /\b(carry|carried|borrow|bus stop|lots of|magic|trick|crocodile|friendly number|hop|hops|hopped|hopping)\b/i.exec(t); if (m) out.push(`step ${i + 1}: "${m[1].toLowerCase()}" is not a house word`);
    if (/^\s*not this\b/i.test(t)) out.push(`step ${i + 1}: a "Not this" step (it belongs in the Guide card)`);
    if (/\b(total|altogether|in all|left|fewer|more than|each|share) (means|tells us to) (add|subtract|take away|multiply|divide|times)/i.test(t)) out.push(`step ${i + 1}: a key-word rule`);
    if (/^\s*(work it out|solve it|check|the answer)\.?\s*$/i.test(t)) out.push(`step ${i + 1}: a vague step`); });
  // word problems (Read, Circle, Draw, Write, Solve): a number sentence is written before the answer
  const wp = (P.match(/[a-z]{3,}/g) || []).length >= 10 && (P.match(/\d[\d,.]*/g) || []).length >= 2 && /how many|how much|what is the (mass|length|total|cost|difference)|how (long|far|heavy)/.test(P) && !/says|agree|true or false|estimate|count in|shaded|jar|circle (yes|true)/.test(P);
  if (wp && M > 1 && !W.some(t => /\d\s*[+−\-×÷]\s*\d[^=]*=/.test(t))) out.push('word problem: no number sentence (Write it) before the answer');
  // misconception S6 (subtract the smaller digit from the larger): a column subtraction that needs an exchange shows it
  const sub = /(\d{2,})\s*[−-]\s*(\d{2,})/.exec(P);
  if (sub && +sub[1].slice(-1) < +sub[2].slice(-1) && +sub[1] > +sub[2] && !/exchange|regroup|borrow|trade|break|count on|count back|jump|hop|bridge|10 more|make/.test(all)) out.push('subtraction with an exchange: no exchange step (misconception S6)');
  // the model's moves for the kind of problem
  if (/fraction|half|halves|third|quarter|fourth|eighth|sixth/.test(P) && /shade|shaded|what fraction/.test(P)) {
    const need = [['name the whole', /whole/], ['check the parts are equal', /equal|same size/], ['count the parts', /\bparts?\b/], ['count the shaded parts', /shaded/]];
    need.filter(([, r]) => !r.test(all)).forEach(([n]) => out.push(`fraction: no step to ${n}`));
  }
  if (/<\s*,\s*>|\bcompare\b|which (is|are|one is) (the )?(greater|bigger|smaller|larger|less|more|heavier|lighter|longer|shorter|taller)|greater than or less than/.test(P)) {
    if (!/[<>=]|greater|less|more|fewer|heavier|lighter|longer|shorter|taller/.test(W[M - 1].toLowerCase())) out.push('compare: the last step does not decide');
    if (M < 3) out.push('compare: fewer than 3 moves (each amount, line up, decide)');
  }
  if (rec.vis === 'column' && /exchange|carry|regroup/.test(all)) {
    const o = W.findIndex(t => /\bones\b/i.test(t)), tn = W.findIndex(t => /\btens\b/i.test(t));
    if (o < 0 || (tn >= 0 && tn < o)) out.push('regrouping: the ones are not done first');
  }
  return out;
}
check.mainIdea = mainIdea; check.atoms = atoms;
check.placeholder = placeholder; check.typeOf = typeOf;

module.exports = check;
