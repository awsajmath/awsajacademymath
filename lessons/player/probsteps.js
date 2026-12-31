/* probsteps: step by step on the problem (Tim, 4-5 Dec; handoff/player-requests/PROBSTEPS_SPEC.md, part 1).
   A "Steps" button on each lesson problem that has steps. Each press of Next shows the next step: one small idea, a
   visual change on the problem (hops on a number line, a highlighted place, a column step, a filled bar, circled
   groups, a clock hand, coins added up) and the step's note under it. Earlier steps stay, muted; the last step states
   the answer. Multi-part problems: one number line per part, the result carried down, part tabs across the top
   (handoff/mockups/multistep/B-with-A-tabs.png). Color key: lessons/player/PROBSTEPS.md.
   Where the steps come from, best first:
     1. the Regenerate engine's own steps for THIS problem (regen_matches.json gives the type; the slide's numbers are
        put into the engine's values and the problem it builds is checked against the slide: same numbers, same signs);
     2. the lesson's warm-up / homework papers (lessons/papers/<slug>/*.json steps_detail), when an item is this problem;
     3. the lesson guide's "How to do it" list for this problem (its own numbers);
     4. a worked example of the same kind from the engine (Regen.example), shown in the pop-up and labeled as an example.
   Where it plays: in place over the problem when the problem is big enough on screen for the picture, a note and the
   buttons (400 x 300 px or more: a one-problem slide, a Check or Exit box on most screens); else (fast facts, warm-up
   boxes, You Do list rows, small screens) a full-screen pop-up with Back / Step N of M / Next and Close; either one scrolls when the steps are taller than the room, and each Next / Back scrolls the
   current step into view.
   Hooks for later parts: window event 'probsteps:step' {problem, part, step, total} on every step change, and
   window.AwsajSteps = {open, next, back, startOver, close, state, has, list, sheet}.
   Part 3: the Guide panel follows the steps (each step's SAY / ASK / LOOK FOR; guide3.js draws them): stepGuide(),
   AwsajSteps.guide(q), current(), go(k).
   Part 2: the PDF (sheet) view's Steps buttons (the matching slide problem in the pop-up) and the pen on the steps (ink
   per step, kept for the session); see the sections below and lessons/player/PROBSTEPS.md. */
(function () {
  'use strict';
  if (window.AwsajSteps) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  const L = window.LESSON || {};
  const TOUCH = 46;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const icon = n => { const I = window.AwsajIcons; return I && I.has && I.has(n) ? I.svg(n, { cls: 'lu' }) : ''; };

  /* an assessment question with help on (lessons/paper/paper.js, L.paper.asks): the problem as its lesson shows it. Its lesson slide
     is kept off the screen, and the types (cpa_types.js) and the Steps read the problem there, as they do in the lesson:
     AwsajAsk(q) = {el, tpl, slug, q, id, grade, title}, or null when the question has none. */
  const ASKS = {};
  window.AwsajAsk = q => {
    if (q in ASKS) return ASKS[q];
    const a = L.paper && L.paper.asks && L.paper.asks[q]; if (!a || !a.html || !document.body) return a ? null : (ASKS[q] = null);
    const h = document.createElement('div'); h.className = 'ask-src'; h.setAttribute('aria-hidden', 'true'); h.inert = true;
    h.style.cssText = 'position:fixed;left:-20000px;top:0;width:1600px;height:900px;visibility:hidden;pointer-events:none'; h.innerHTML = a.html;
    const sec = h.firstElementChild; if (!sec) return (ASKS[q] = null);
    sec.style.display = 'block'; document.body.appendChild(h);
    const L0 = a.at ? [...sec.querySelectorAll(a.at)] : [], el = a.at ? L0[a.i] : sec, tpl = el && el.tagName === 'LI' ? [...sec.querySelectorAll('template.ypop')][a.i] || null : null;
    return (ASKS[q] = el ? Object.assign({}, a, { el, tpl }) : null);
  };
  let ASK = null;   // the ask of the problem whose steps are being made

  /* ---------------------------------------------------------------- colors: one per role (PROBSTEPS.md) */
  const C = {
    given: '#1565C0',          // the numbers given in the problem (grid blue x): + underline
    now: '#C98A00', nowFill: '#FFE08A', nowText: '#6E4300',   // the step shown now: gold, thick, "now" marker
    res: '#0D47A1',            // the running result and the answer: bold blue, boxed, no fill (Tim, 11 Dec: "the answer box no shade but blue bold text")
    carry: '#D32F2F',          // carried / exchanged amounts (grid red y): small circled digit, "exchange" label
    done: '#5F6B7A',           // earlier steps: gray, thinner (text stays AA)
    line: '#222', soft: '#E9EDF3',
    part: ['#6A1B9A', '#00737D', '#8E3B00']   // Part 1, 2, 3 (tabs filled, part lines)
  };
  const PLACE = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands'];
  const PLACE_SHORT = ['O', 'T', 'H', 'Th', 'TTh', 'HTh'];

  /* ---------------------------------------------------------------- text helpers */
  const NUM = '\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?';
  const NUM_RE = new RegExp(NUM, 'g');
  const nums = s => (String(s || '').match(NUM_RE) || []).map(x => +x.replace(/,/g, ''));
  // the same numbers with their minus sign: "−18, −12" and "(4, −3)", not "7 − 3" or "5-10" (a minus right before a number, after a space or a bracket)
  const SNUM_RE = new RegExp('(^|[\\s(\\[,:;=<>])[−-](?=\\d)|(?:' + NUM + ')', 'g');
  const snums = s => { const out = []; let neg = false; String(s || '').replace(SNUM_RE, (m) => { if (/\d/.test(m)) { const n = +m.replace(/,/g, ''); out.push(neg && n ? -n : n); neg = false; } else neg = true; return m; }); return out; };
  const fmt = n => { if (n == null || isNaN(n)) return ''; const r = Math.round(n * 1000) / 1000, s = String(Math.abs(r)), [w, d] = s.split('.');
    return (r < 0 ? '−' : '') + w.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (d ? '.' + d : ''); };
  const normOps = s => String(s || '').replace(/[−–]/g, '-').replace(/×/g, '*').replace(/÷/g, '/').replace(/(\d)\s*[xX]\s*(\d)/g, '$1 * $2');
  const cleanRaw = s => String(s || '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/\s+/g, ' ').trim();
  // the slide's decimal point (<b class="gdp">.</b>) kept in its number: 2.48, never "2 . 48"
  // only real tags go (a letter after the <): a step that compares, "So 56 < 65, 71 > 70", keeps its signs (L5 compare pass, 18 Dec)
  const clean = s => String(s || '').replace(/<b class="gdp"[^>]*>\s*\.\s*<\/b>/g, '.').replace(/<!--[\s\S]*?-->|<\/?[a-zA-Z][^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/\s+/g, ' ').trim();
  // a slide fraction (<span class="sfrac"><span class="fn">1</span><span class="fd">4</span></span>) read as "1⁄4" (the
  // fraction slash: never read as a division; shown stacked in the Steps, "1/4" in the Guide panel), never "1 4"
  const FRS = '\u2044';
  const SFRAC_RE = /<span class="sfrac"[^>]*>\s*<span class="fn"[^>]*>([^<]*)<\/span>\s*<span class="fd"[^>]*>([^<]*)<\/span>\s*<\/span>/g;
  const unfrac = h => String(h || '').replace(SFRAC_RE, (m, n, d) => ` ${n.trim()}${FRS}${d.trim()} `);
  function fracNodes(c) { c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd');
    if (n && d) f.replaceWith(' ' + n.textContent.trim() + FRS + d.textContent.trim() + ' '); }); return c; }
  // an element's text with its fractions as "1⁄4" (the answer key: "3 3⁄4", never "334")
  const textFr = el => el ? fracNodes(el.cloneNode(true)).textContent : '';
  // an answer that is an improper fraction or a mixed number, both ways ("15\u20444 = 3 3\u20444", its unit after); else ''
  function bothWays(a) {
    let m = /^\s*(\d+)\s*\u2044\s*(\d+)\s*([A-Za-z]+)?\.?\s*$/.exec(String(a || ''));
    if (m && +m[2] > 0 && +m[1] > +m[2] && +m[1] % +m[2]) return `${m[1]}\u2044${m[2]} = ${Math.floor(m[1] / m[2])} ${m[1] % m[2]}\u2044${m[2]}` + (m[3] ? ' ' + m[3] : '');
    m = /^\s*(\d+)\s+(\d+)\s*\u2044\s*(\d+)\s*([A-Za-z]+)?\.?\s*$/.exec(String(a || ''));
    if (m && +m[1] > 0 && +m[3] > 0 && +m[2] < +m[3]) return `${m[1] * m[3] + +m[2]}\u2044${m[3]} = ${m[1]} ${m[2]}\u2044${m[3]}` + (m[4] ? ' ' + m[4] : '');
    return '';
  }
  const words = s => new Set(String(s || '').toLowerCase().match(/[a-z']+/g) || []);
  const OPW = { '+': 'add', '-': 'take away', '*': 'multiply', '/': 'divide' };
  const OPS = { '+': '+', '-': '−', '*': '×', '/': '÷' };
  const calc = (a, op, b) => op === '+' ? a + b : op === '-' ? a - b : op === '*' ? a * b : b ? a / b : NaN;
  const near = (a, b) => Math.abs(a - b) < 1e-9;

  // equations "a op b (op c) = r" (any operand may be the blank □), in reading order
  const EQ_RE = new RegExp(`(${NUM}|□)\\s*([-+*/])\\s*(${NUM}|□)(?:\\s*([-+*/])\\s*(${NUM}|□))?\\s*=\\s*(${NUM}|□)`, 'g');
  const EX_RE = new RegExp(`(?:^|[^\\d.,])(${NUM})\\s+([-+*/])\\s+(${NUM})(?:\\s+([-+*/])\\s+(${NUM}))?(?![\\d])`, 'g');
  const nv = x => x === '□' || x == null ? null : +String(x).replace(/,/g, '');
  // the whole first, written right to left ("5 = 2 + □", "10 = □ + 7"): read as 2 + □ = 5
  const EQ_RL = new RegExp(`(?:^|[^\\d.,+*/=-])(${NUM}|□)\\s*=\\s*(${NUM}|□)\\s*([-+*/])\\s*(${NUM}|□)(?![\\d.,]|\\s*[-+*/=])`, 'g');
  // the answer is the size of the jump ("8 + □ = 10", "10 = □ + 8": count on from 8 to 10), not a number on the line
  const hopIsAns = p => p.blank === 'b' || (p.blank === 'a' && p.op === '+' && !!p.eq && p.eq.op === '+');
  // a match that is part of a fraction ("2⁄7 ÷ 3 = □⁄□" is never 7 ÷ 3 = □): skipped
  const inFr = (t, m, a) => { const i = m.index + m[0].indexOf(a); return /\u2044\s*$/.test(t.slice(0, i)) || /^\s*\u2044/.test(t.slice(m.index + m[0].length)); };
  function equations(s) {
    const t = normOps(s), out = []; let m; EQ_RE.lastIndex = 0;
    while ((m = EQ_RE.exec(t))) if (!inFr(t, m, m[1])) out.push({ a: nv(m[1]), op: m[2], b: nv(m[3]), op2: m[4] || null, c: nv(m[5]), r: nv(m[6]) });
    if (!out.length) { EQ_RL.lastIndex = 0; while ((m = EQ_RL.exec(t))) if (!inFr(t, m, m[1])) out.push({ a: nv(m[2]), op: m[3], b: nv(m[4]), op2: null, c: null, r: nv(m[1]) }); }
    return out;
  }
  function expressions(s) {
    const t = normOps(s), out = []; let m; EX_RE.lastIndex = 0;
    while ((m = EX_RE.exec(t))) if (!inFr(t, m, m[1])) out.push({ a: nv(m[1]), op: m[2], b: nv(m[3]), op2: m[4] || null, c: nv(m[5]), r: null });
    return out;
  }
  // solve one equation (fill the blank or the result); null if it does not add up
  function solve(e) {
    const q = Object.assign({}, e);
    if (q.op2) {
      if ([q.a, q.b, q.c].some(x => x == null)) return null;
      const r1 = calc(q.a, q.op, q.b), r = calc(r1, q.op2, q.c);
      if (q.r != null && !near(q.r, r)) return null; q.r = r; q.r1 = r1; return q;
    }
    const miss = [q.a, q.b, q.r].filter(x => x == null).length; if (miss > 1) return null;
    if (q.r == null) q.r = calc(q.a, q.op, q.b);
    else if (q.a == null) { q.a = q.op === '+' ? q.r - q.b : q.op === '-' ? q.r + q.b : q.op === '*' ? q.r / q.b : q.r * q.b; q.blank = 'a'; }
    else if (q.b == null) { q.b = q.op === '+' ? q.r - q.a : q.op === '-' ? q.a - q.r : q.op === '*' ? q.r / q.a : q.a / q.r; q.blank = 'b'; }
    if (!isFinite(q.r) || !isFinite(q.a) || !isFinite(q.b)) return null;
    if (!near(calc(q.a, q.op, q.b), q.r)) return null;
    return q;
  }

  // the answer itself, without its working: "277 · 277 − 40 = 237 dirhams (...)" -> "237 dirhams"
  // the answer written beside the last step: the whole key without its notes in brackets ("True. True (6 > 5). False (B is
  // 5)." gives "True. True. False."; "2; 28 cm"; a pair "(2, 8)" stays), or each part's result ("40 + 20 = 60 · 60 − 30 = 30" gives "60 · 30"),
  // as long as it is short; else its core (S17 fix 4)
  // main writes a key's parts with ";" now ("x: 0, 1, 2; y: 0, 4, 8"): read as " · " parts when every part has a number
  const semi = a => { const t = String(a || ''), ps = t.split(/\s*;\s*/); return ps.length > 1 && ps.every(x => /\d/.test(x) && x.length <= 48) ? ps.join(' · ') : t; };
  function ansShow(a) { a = semi(a);
    const core = ansCore(a), whole = clean(a).replace(/^answer:\s*/i, '').replace(/\s*\((?!\s*-?[\d.]+\s*,\s*-?[\d.]+\s*\))[^)]*\)/g, '').replace(/\s+([.;])/g, '$1').replace(/\s+,(?!\s*\d)/g, ',').replace(/\s+/g, ' ').trim();
    if (!/[·=<>]/.test(whole) && whole.length <= 40 && whole.length > core.length) return whole;
    const parts = ansNums(whole).replace(/\s+/g, ' ').trim();
    if (/·/.test(whole) && parts.length <= 60 && nums(parts).length > nums(core).length) return parts;
    return core;
  }
  function ansCore(a) { a = semi(a);
    let t = clean(a).replace(/^answer:\s*/i, '').split(/\s*[(;]/)[0].trim();
    // "Answer: 5. 3 + 5 = 8": the answer said first, then its number sentence (the 5, never the 8)
    const lead = /^(\d[\d,]*(?:\.\d+)?(?:\s+[a-z]+)?)\.\s+[^=·]*\d[^=·]*=\s*[\d,.]+\s*[a-z]*\.?$/i.exec(t); if (lead) return lead[1];
    const seg = t.split(/\s*·\s*/); t = seg[seg.length - 1];
    if (/=/.test(t) && !/^[^=]*[<>]/.test(t)) t = t.slice(t.lastIndexOf('=') + 1).trim();
    return t;
  }
  /* ---------------------------------------------------------------- the model: what the visual shows */
  // src: { prompt (text, blanks as □), answer (text), steps: [{text, change}], kind (paper item kind), type (engine type) }
  function buildModel(src) { const m = buildModel0(src); let c = null; try { c = decAtoms(src) || colAtoms(src, m); } catch (e) { } return c || m; }
  /* column addition and subtraction as atoms (Tim, 6 Dec; Atomisation planner): line up; for each column, add (or find
     that there are not enough ones and exchange first); make a ten and write the ones digit; carry the 1; then the next
     column with the carried 1; last, the answer and "So ...". One thinking move per step, on the same column drawing. */
  function colAtoms(src, m) {
    if (src.example) return null;
    if (src.from === 'write' && (String(src.prompt).match(/\d+\s?[+\u2212-]\s?\d+\s?=/g) || []).length > 1) return null;   // a card with two sums keeps its own steps: the column words work out only the first
    const p = m && m.kind === 'parts' && m.parts.length === 1 && !m.check ? m.parts[0] : null;
    if (!p || p.vis !== 'column' || (p.op !== '+' && p.op !== '-') || p.blank) return null;
    // only where the lesson works column by column (never over a strategy the lesson teaches: count on, compensate)
    const LS = (src.steps || []).map(x => (x.text || '') + ' ' + (x.change || '')).join(' \n ');
    if (!/(^|\n\s*)(ones|tens|hundreds|thousands)\b|column|exchange|regroup|carry|line up/i.test(LS) || /count on|count back|too many|compensat|round|bridge/i.test(LS)) return null;
    const { a, b, r, op } = p; if (![a, b, r].every(x => Number.isInteger(x) && x >= 0) || a < 10 || b < 10) return null;
    const D = String(Math.max(a, b, r)).length, dig = (n, j) => { const t = String(n); return j < t.length ? +t[t.length - 1 - j] : 0; };
    const NAME = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands'], Cap = x => x[0].toUpperCase() + x.slice(1);
    const script = [], views = [], w = [], c = [], ex = [], done = [];
    const step = (x, v) => { script.push(x); views.push(Object.assign({ now: [], done: done.slice(), w: w.slice(), c: c.slice(), ex: ex.slice() }, v)); };
    step({ text: `Line up the digits. ${Cap(NAME[0])} under ${NAME[0]}.`, say: `We write ${fmt(b)} under ${fmt(a)}: ones under ones, tens under tens.`, ask: 'Which column do we start with?', look: { right: 'Ones under ones, tens under tens.', mistake: 'Lining up the numbers on the left.' }, lit: [a, b] }, {});
    if (op === '+') {
      let carry = 0, regroups = 0;
      for (let j = 0; j < D; j++) {
        const x = dig(a, j), y = dig(b, j), sum = x + y + carry, last = j === D - 1, terms = [x, y].concat(carry ? [carry] : []).join(' + ');
        if (sum >= 10 && !last) {
          regroups++;
          step({ text: `${Cap(NAME[j])}: ${terms} = ${sum}.`, say: `Add the ${NAME[j]}: ${terms} is ${sum}.`, ask: `Is ${sum} more than 9?`, lit: [sum] }, { now: [j], sum: [j, sum] });
          w.push(j);
          step({ text: `Exchange 10 ${NAME[j]} for 1 ${NAME[j + 1].replace(/s$/, '')}. Write ${sum - 10}.`, say: `${sum} ${NAME[j]} make 1 ${NAME[j + 1].replace(/s$/, '')} and ${sum - 10} ${NAME[j]}. We write ${sum - 10} in the ${NAME[j]} column.`, ask: `How many ${NAME[j]} are left after we make a ten?`, look: { right: `Write ${sum - 10}, not ${sum}.`, mistake: `Writing ${sum} in one column.` }, lit: [sum - 10] }, { now: [j] });
          c.push(j);
          step({ text: `Write a small 1 under the ${NAME[j + 1]}.`, say: `The new ${NAME[j + 1].replace(/s$/, '')} goes to the ${NAME[j + 1]} column: a small 1 under the line.`, ask: `Where does the 1 go?`, lit: [] }, { now: [j + 1] });
          done.push(j); carry = 1;
        } else {
          w.push(j);
          step({ text: `${Cap(NAME[j])}: ${terms} = ${sum}. Write ${sum}.`, say: `Add the ${NAME[j]}${carry ? ', with the new 1' : ''}: ${terms} is ${sum}.`, ask: carry ? `What do we do with the small 1?` : '', lit: [sum] }, { now: [j] });
          done.push(j); carry = 0;
        }
      }
      if (!regroups) return null;   // no ten to make: the lesson's own steps are already one move each
    } else {
      // subtraction: exchange first when the top digit is too small; zeros to exchange across keep the lesson's steps
      const A2 = []; for (let j = 0; j < D; j++) A2[j] = dig(a, j);
      let exch = 0;
      for (let j = 0; j < D; j++) {
        const y = dig(b, j);
        if (j >= String(a).length) break;
        if (A2[j] < y) {
          if (j + 1 >= D || A2[j + 1] === 0) return null;
          exch++;
          step({ text: `${Cap(NAME[j])}: ${A2[j]} − ${y}. Not enough ${NAME[j]}.`, say: `${A2[j]} take away ${y}: there are not enough ${NAME[j]}.`, ask: `Can we take ${y} from ${A2[j]}?`, look: { right: 'Exchange first.', mistake: `Taking ${A2[j]} from ${y} instead (${y - A2[j]}).` }, lit: [] }, { now: [j] });
          A2[j + 1]--; A2[j] += 10; ex.push(j);
          step({ text: `Exchange 1 ${NAME[j + 1].replace(/s$/, '')} for 10 ${NAME[j]}. Now ${A2[j]} ${NAME[j]}.`, say: `We exchange 1 ${NAME[j + 1].replace(/s$/, '')} for 10 ${NAME[j]}. ${A2[j + 1] + 1} ${NAME[j + 1]} become ${A2[j + 1]}; we have ${A2[j]} ${NAME[j]}.`, ask: `How many ${NAME[j]} now?`, lit: [A2[j]] }, { now: [j + 1, j] });
        }
        w.push(j);
        step({ text: `${Cap(NAME[j])}: ${A2[j]} − ${y} = ${A2[j] - y}. Write ${A2[j] - y}.`, say: `Take away the ${NAME[j]}: ${A2[j]} − ${y} is ${A2[j] - y}.`, lit: [A2[j] - y] }, { now: [j] });
        done.push(j);
      }
      if (!exch || A2.some((x, j) => x - dig(b, j) < 0)) return null;
    }
    // the answer is a step of its own: the last column keeps its words (Audit 3.0: "Tens: 3 + 2 + 1 = 6" was never said)
    step({ text: `So ${fmt(a)} ${OPS[op]} ${fmt(b)} = ${fmt(r)}.`, say: `So ${fmt(a)} ${OPS[op]} ${fmt(b)} = ${fmt(r)}.`, ask: op === '+' ? 'Which column did we add last?' : 'How can we check the answer?', lit: [r], fill: [0] }, { now: [], final: true });
    return { kind: 'column', vis: 'column', a, b, r, op, views, script, ans: String(r), atoms: true };
  }
  /* M16 (Tim, 8 Dec): money and decimal addition and subtraction in columns. The points lined up (riyals under riyals,
     dirhams under dirhams; or ones under ones, tenths under tenths), each place added (or taken away) from the right with
     the exchange shown (the same atoms and the same crossed-out style as whole numbers), the point brought straight down,
     then the last place and "So ..."; the answer box is filled on the last step only. Every money or decimal + / − with
     two amounts, even with no exchange, unless the lesson's steps teach a mental strategy (count on, make 1, jumps,
     round and adjust) or the lesson is about one; QR a and b dh (riyals and dirhams apart) keeps its own steps.
     handoff/money-column/LIST.md; mockup /tmp/mk/m16all.png. */
  function decAtoms(src) {
    if (window.AWSAJ_DECCOL_OFF) return null;   // a worked example (the engine's twin) goes in columns too
    const P = normOps(clean(src.decText || src.prompt || '')).replace(/(\d) \. (?=\d)/g, '$1.').replace(/(\d),(?=\d{3}\b)/g, '$1'), keys = src.keys || [];   // the slide's point read apart (5 . 75)
    const skip = why => { src.decSkip = why; return null; };
    if (!/\d\.\d|\bQR\b/i.test(P)) return null;
    if (/\d\s*(dh|dirhams?)\b|□\s*(dh|dirhams?)\b/i.test(P)) return skip('riyals and dirhams written apart (QR 3 and 45 dh)');
    if (/⁄/.test(P)) return skip('a fraction');
    if ((P.match(/□/g) || []).length > 1 || keys.length > 1) return skip('more than one box');
    if (/(^|\s)[a-d]\)\s|true or false|\bcircle\b|\bcorrect\b|\bright\?|says|[<>]|\bestimat|\bround|\bnearest|\bcompare|\bdigits?\b|[*/]|\beach\b|\btimes\b|\bhalf\b|\bper\b|\bsequence|\brule\b|\bterm\b/i.test(P)) return skip('not a plain + or − (a choice, a claim, a missing digit, × or ÷)');
    const AM = /(QR\s*)?(\d+(?:\.\d+)?)/g, amts = [];
    let mm; while ((mm = AM.exec(P))) amts.push({ s: mm[2], qr: !!mm[1], i: mm.index, end: mm.index + mm[0].length });
    const money = amts.some(x => x.qr);
    // the sum or difference written out ("QR 2.50 + QR 1.25 = □"), or two amounts in words and the key says which
    const EXP = /(?:^|[^\d.+\-=])(QR\s*)?(\d+(?:\.\d+)?)\s*([+-])\s*(QR\s*)?(\d+(?:\.\d+)?)(?!\d|\.\d)(\s*[+-]\s*(?:QR\s*)?\d)?(\s*=\s*(?:QR\s*)?(□|\d|$))?/g;
    const ex = []; while ((mm = EXP.exec(P))) ex.push(mm);
    let A, B, op;
    const key = keys.length ? keys[0] : ansCore(src.answer || ''), kn = nums(String(key).replace(/QR/gi, '')), kv = kn.length === 1 ? kn[0] : null;
    if (ex.length) {
      if (ex.length > 1 && ex.some(e => e[2] !== ex[0][2] || e[5] !== ex[0][5])) return skip('more than one calculation');
      const e = ex[0]; if (e[6]) return skip('three amounts');
      if (e[8] && e[8] !== '□') return skip('a calculation to check, not to work out');
      if (!/□/.test(P) && e[8] !== '' && !/^\s*(add|subtract|find|work out|calculate|use)\b/i.test(P) && !src.answer) return skip('no answer to find');
      A = e[2]; B = e[5]; op = e[3];
      if (e[8] === '□' && P.slice(0, e.index).includes('□')) return skip('the missing number is not the answer');
    } else {
      // a word problem: exactly two amounts (riyals or decimals), the key is their sum or difference
      const am = amts.filter(x => x.qr || /\./.test(x.s));
      if (am.length !== 2 || amts.length !== 2 || kv == null) return skip('not two amounts');
      const [x, y] = am.map(z => +z.s);
      if (near(x + y, kv)) { A = am[0].s; B = am[1].s; op = '+'; }
      else if (near(Math.abs(x - y), kv)) { [A, B] = x >= y ? [am[0].s, am[1].s] : [am[1].s, am[0].s]; op = '-'; }
      else return skip('the key is not their sum or difference');
    }
    if (!/\./.test(A + B) && !(money && kv != null && !Number.isInteger(kv))) return skip('whole numbers');
    // a strategy the lesson teaches (its steps or its title): its own steps stay
    const LS = (src.steps || []).map(x => (x.text || '') + ' ' + (x.change || '')).join(' \n ') + ' \n ' + P;
    const TT = ((location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || '').replace(/-/g, ' ') + ' ' + document.title;
    if (/count(ing)? (on|up|back)|compensat|\bround|adjust|bridg|\bmake (a )?(1|one|whole|10|ten)\b(?!\s+(in|tenths?|hundredths?|ones?|tens?)\b)|\bjump|number line|close to|\bnear(ly)?\b|complement|inverse|\b(get|gets|back|down|up|jump) to 1\b|greater number|start (at|from) (QR\s*)?\d|estimat|double|halve/i.test(LS)) return skip('the lesson\'s steps teach a mental strategy');
    if (/strateg|across 1|complements?|make a whole|mental|estimat|count up|known facts to add/i.test(TT)) return skip('a mental strategy lesson');
    const dpOf = s => (s.split('.')[1] || '').length;
    let dp = Math.max(dpOf(A), dpOf(B), kv != null ? dpOf(String(key).replace(/[^\d.]/g, '')) : 0);
    if (money && dp) dp = Math.max(dp, 2);
    if (!dp || dp > 3) return skip('no decimal places, or more than 3');
    const sc = Math.pow(10, dp), ia = Math.round(+A * sc), ib = Math.round(+B * sc), ir = op === '+' ? ia + ib : ia - ib;
    if (ir < 0) return skip('a negative answer');
    if (kv != null && !near(kv * sc, ir)) return skip('the key (' + key + ') is not ' + (ir / sc).toFixed(dp));
    const pad = s => { const [w, d = ''] = s.split('.'); return w + '.' + d.padEnd(dp, '0'); };
    const sA = pad(A), sB = pad(B), sR = (ir / sc).toFixed(dp);
    const D = Math.max(String(ia).length, String(ib).length, String(ir).length, dp + 1);
    if (D - dp > 5) return skip('too many places');
    const dig = (n, j) => Math.floor(n / Math.pow(10, j)) % 10, has = (s, j) => j < dp || j - dp < s.split('.')[0].length;
    const DEC = ['tenths', 'hundredths', 'thousandths'], NM = j => j < dp ? DEC[dp - 1 - j] : PLACE[j - dp], one = j => NM(j).replace(/s$/, '');
    const Cap = x => x[0].toUpperCase() + x.slice(1), Q = money ? 'QR ' : '', fA = Q + A, fB = Q + B;
    const keyS = kv != null && /^\s*(QR\s*)?[\d.,]+\s*$/i.test(String(key)) ? String(key).replace(/QR\s*/i, '').trim() : sR;
    const So = `So ${fA} ${OPS[op]} ${fB} = ${Q}${keyS}.`;
    const padded = [[A, sA], [B, sB]].filter(([x, y]) => x.replace(/^.*?(\.|$)/, '').length < dp && /\./.test(y)).map(([x, y]) => `${x} as ${y}`);
    // the drawing's state, copied into each step's view
    const top = [], hist = [], res = {}, cAbove = {};
    for (let j = 0; j < D; j++) { top[j] = dig(ia, j); hist[j] = []; }
    let ptDown = false;
    const script = [], views = [];
    const step = (x, v) => { script.push(x); views.push(Object.assign({ top: top.slice(), hist: hist.map(h => h.slice()), res: Object.assign({}, res), cAbove: Object.assign({}, cAbove), ptDown }, v)); };
    step({ text: `Line up the points. ${money ? 'Riyals under riyals, dirhams under dirhams.' : `Ones under ones, ${NM(dp - 1)} under ${NM(dp - 1)}.`}${padded.length ? ` Write ${padded.join(' and ')}.` : ''}`,
      say: `We write ${fB} under ${fA}. The points go in one column${money ? ': riyals under riyals, dirhams under dirhams' : ': ones under ones, tenths under tenths'}.${padded.length ? ` A 0 holds the empty place: ${padded.join(', ')}.` : ''}`,
      ask: 'Where do the points go?', look: { right: 'The points in one column.', mistake: 'Lining up the last digits, not the points.' }, lit: [+A, +B] }, { lit: 'pt', pads: true });
    const pointStep = () => { ptDown = true; step({ text: 'Bring the point straight down.', say: 'The point in the answer goes straight under the other points.', ask: 'Where does the point go in the answer?', lit: [] }, { lit: 'pt' }); };
    if (op === '+') {
      let carry = 0;
      for (let j = 0; j < D; j++) {
        if (j === dp) pointStep();
        const x = dig(ia, j), y = dig(ib, j), inA = has(sA, j), inB = has(sB, j), last = j === D - 1;
        if (!inA && !inB && !carry) continue;
        const sum = x + y + carry, terms = [inA ? x : null, inB ? y : null].filter(v => v != null).concat(carry ? [carry] : []);
        if (sum >= 10 && !last) {
          step({ text: `${Cap(NM(j))}: ${terms.join(' + ')} = ${sum}.`, say: `Add the ${NM(j)}: ${terms.join(' + ')} is ${sum}.`, ask: `Is ${sum} more than 9?`, lit: [] }, { lit: j, sum: [j, sum] });
          res[j] = sum - 10;
          step({ text: `Exchange 10 ${NM(j)} for 1 ${one(j + 1)}. Write ${sum - 10}.`, say: `${sum} ${NM(j)} make 1 ${one(j + 1)} and ${sum - 10} ${NM(j)}. We write ${sum - 10} in the ${NM(j)} column.`, ask: `How many ${NM(j)} are left after the exchange?`, look: { right: `Write ${sum - 10}, not ${sum}.`, mistake: `Writing ${sum} in one column.` }, lit: [] }, { lit: j });
          cAbove[j + 1] = 1;
          step({ text: `Write the new 1 above the ${NM(j + 1)}.`, say: `The new ${one(j + 1)} goes to the ${NM(j + 1)} column: a small 1 on top.`, ask: 'Where does the 1 go?', lit: [] }, { lit: j });
          carry = 1;
        } else {
          res[j] = sum;
          const t = terms.length > 1 ? `${Cap(NM(j))}: ${terms.join(' + ')} = ${sum}.` : carry ? `${Cap(NM(j))}: write the new 1.` : `${Cap(NM(j))}: bring down the ${sum}.`;
          step({ text: t, say: terms.length > 1 ? `Add the ${NM(j)}${carry ? ', with the new 1' : ''}: ${terms.join(' + ')} is ${sum}.` : `Only one number has ${NM(j)}: we write ${sum}.`, ask: carry ? 'What do we do with the small 1?' : '', lit: [] }, { lit: j });
          carry = 0;
        }
      }
    } else {
      const A2 = top.slice(), topJ = String(ia).length - 1;
      for (let j = 0; j < D; j++) {
        if (j === dp) pointStep();
        const y = dig(ib, j), inB = has(sB, j);
        if (j > topJ && j >= dp + 1) break;
        if (A2[j] < y) {
          let k = j + 1; while (k < D && A2[k] === 0) k++;
          if (k >= D) return skip('nothing to exchange');
          step({ text: `${Cap(NM(j))}: ${A2[j]} − ${y}. Not enough ${NM(j)}.${k > j + 1 ? ` No ${Array.from({ length: k - j - 1 }, (_, i) => NM(j + 1 + i)).join(' or ')} to exchange: go to the ${NM(k)}.` : ''}`, say: `${A2[j]} take away ${y}: there are not enough ${NM(j)}.`, ask: `Can we take ${y} from ${A2[j]}?`, look: { right: 'Exchange first.', mistake: `Taking ${A2[j]} from ${y} instead (${y - A2[j]}).` }, lit: [] }, { lit: j });
          for (let q = k; q > j; q--) {
            hist[q].push(A2[q]); A2[q]--; top[q] = A2[q]; hist[q - 1].push(A2[q - 1]); A2[q - 1] += 10; top[q - 1] = A2[q - 1];
            step({ text: `Exchange 1 ${one(q)} for 10 ${NM(q - 1)}. Now ${A2[q - 1]} ${NM(q - 1)}.`, say: `We exchange 1 ${one(q)} for 10 ${NM(q - 1)}. ${A2[q] + 1} ${NM(q)} become ${A2[q]}; we have ${A2[q - 1]} ${NM(q - 1)}.`, ask: `How many ${NM(q - 1)} now?`, lit: [] }, { lit: q - 1, from: q });
          }
        }
        const d = A2[j] - y; res[j] = d;
        // a leading 0 left after an exchange (10.00 − 6.40: the tens) is not written
        if (j > dp && j === topJ && d === 0 && !inB) { delete res[j]; continue; }
        step({ text: inB ? `${Cap(NM(j))}: ${A2[j]} − ${y} = ${d}.` : `${Cap(NM(j))}: bring down the ${d}.`, say: inB ? `Take away the ${NM(j)}: ${A2[j]} − ${y} is ${d}.` : `Nothing to take from the ${NM(j)}: we write ${d}.`, lit: [] }, { lit: j });
      }
    }
    step({ text: So, say: So, ask: op === '+' ? 'Why do we line up the points?' : 'How can we check the answer?', lit: [], fill: [0] }, { final: true });   // a step of its own, as in colAtoms
    const why = op === '+' ? (money ? 'We line up the points, so riyals add to riyals and dirhams to dirhams.' : `We line up the points, so ones add to ones and ${NM(dp - 1)} to ${NM(dp - 1)}.`)
      : `Check: ${sR} + ${sB} = ${sA}.`;
    return { kind: 'column', vis: 'column', dec: true, money, dp, D, op, a: +A, b: +B, r: ir / sc, sA, sB, sR, views, script, why, ans: Q + keyS };
  }
  /* ---------------------------------------------------------------- M12 (Tim, 8 Dec; mockups m-jobs/m12-mockups, 12 Dec):
     a missing addend or a missing subtrahend (58 + ? = 75, ? + 58 = 75, 75 = 58 + ?, 70 − ? = 47, and a "find the difference"
     word problem: its number sentence written first) is found with the inverse: (1) "58 + ? = 75, so ? = 75 − 58" with the
     part-whole bar; (2) the column subtraction, one column a step, the exchange shown (drawColumn as it is); (3) the check,
     adding back (58 + 17 = 75), Why: addition and subtraction undo each other. A gap of 8 or less counts on in jumps of 1 on
     a number line that shows both numbers (a hops part, checked by nlMisfit). Grades: K and G1 keep their own steps (count
     on, make 10); columns from G2 (tens and ones), hundreds from G3. Bonds (to 10, 20, 100, 1,000), tens-and-ones splits
     (57 = 50 + ?), decimals and an exchange across a zero keep their own steps. handoff/inverse-ops/LIST.md. */
  function invGrade() {
    const L0 = window.LESSON || {}, g0 = String(L0.grade || '').toUpperCase().replace(/^GRADE\s*/, 'G');
    let h = ''; try { h = decodeURIComponent(location.pathname + ' ' + location.search); } catch (e) { h = location.pathname + ' ' + location.search; }
    const m = /(?:lessons|papers|tests)\/(pk|k|g\d)[-\/]/i.exec(h) || /^(PK|K|G\d)$/.exec(g0);
    if (!m) return null; const g = m[1].toUpperCase(); return g === 'PK' || g === 'K' ? 0 : +g.slice(1);
  }
  function invParse(src) {
    const raw = clean(src.shownPrompt || src.prompt || ''), skip = why => { src.invSkip = why; return null; };
    const P = normOps(raw).replace(/(\d),(?=\d{3}\b)/g, '$1').replace(/_{2,}|\[\s*\]|\?(?=\s*[+\-=])|(?<=[+\-=]\s*)\?/g, '□');
    const N = '(\\d+)', B = '□', S = '\\s*';
    const pats = [
      [new RegExp('(?<![\\d.□])' + N + S + '([+-])' + S + B + S + '=' + S + N + '(?![\\d□])(?!\\s*[+\\-]\\s*[\\d□])'), m => ({ k: +m[1], op: m[2], r: +m[3], form: m[2] === '+' ? 'a?c' : 'a-?c' })],
      [new RegExp('(?<![\\d.□]|[+\\-=]\\s*)' + B + S + '\\+' + S + N + S + '=' + S + N + '(?![\\d□])(?!\\s*[+\\-]\\s*[\\d□])'), m => ({ k: +m[1], op: '+', r: +m[2], form: '?bc' })],
      [new RegExp('(?<![\\d.□]|[+\\-]\\s*)' + N + S + '=' + S + N + S + '([+-])' + S + B + '(?![\\d□])(?!\\s*[+\\-=]\\s*[\\d□])'), m => ({ k: +m[2], op: m[3], r: +m[1], form: m[3] === '+' ? 'c=a?' : 'c=a-?' })],
      [new RegExp('(?<![\\d.□]|[+\\-]\\s*)' + N + S + '=' + S + B + S + '\\+' + S + N + '(?![\\d□])(?!\\s*[+\\-=]\\s*[\\d□])'), m => ({ k: +m[2], op: '+', r: +m[1], form: 'c=?b' })]];
    const found = []; pats.forEach(([re, f]) => { const g = new RegExp(re.source, 'g'); let m; while ((m = g.exec(P))) found.push(Object.assign(f(m), { s: m[0] })); });
    let e = null, wp = false;
    const plain = () => !/\d\.\d|⁄|[*\/×÷%<>]|\btrue\b|\bfalse\b|\bcircle\b|\bcorrect\b|\bmistake\b|\bwrong\b|\bdigits?\b/i.test(P);
    if (found.length && !plain()) return skip('not a plain + or − (a decimal, a fraction, a choice, a claim, a missing digit)');
    if (found.length && (src.keys || []).length > 1) return skip('more than one box');
    if (found.length === 1 && (P.match(/□/g) || []).length === 1) e = found[0];
    else if (found.length) return skip(found.length > 1 ? 'more than one missing number' : 'more than one box');
    else {
      // a "find the difference" word problem with no number sentence: the sentence is written first (smaller + ? = larger)
      if (!/\bdifference\b|\bhow (?:many|much) (?:more|fewer|less|longer|shorter|taller|heavier|lighter)\b/i.test(P) || /□|=/.test(P)) return null;
      if (!plain() || (src.keys || []).length > 1) return null;
      if (/\b(altogether|in all|total|sum|each|times|groups?|double|half|share)\b/i.test(P) || (src.choices || []).length) return skip('a word problem that is not one difference');
      const t = P.replace(/^\s*\d{1,2}[.)]?\s+(?=[A-Z])/, ''), ns = (t.match(/\d+/g) || []).map(Number);
      if (ns.length !== 2) return skip('a word problem without exactly two numbers');
      const lo = Math.min(...ns), hi = Math.max(...ns); if (lo === hi) return null;
      e = { k: lo, op: '+', r: hi, form: 'a?c', s: `${lo} + □ = ${hi}`, word: true }; wp = true;
    }
    const W = e.op === '+' ? e.r : e.k, K = e.op === '+' ? e.k : e.r, x = W - K;
    if (!(x > 0) || !(K > 0) || ![W, K, x].every(Number.isInteger)) return skip('no missing number to find');
    // the problem's own answer is the missing number
    const key = (src.keys || [])[0] || ansCore(src.pageAns || src.answer || ''), kn = nums(String(key));
    if (kn.length !== 1 || !near(kn[0], x)) return skip('the key (' + key + ') is not ' + x);
    if ([10, 20, 100, 1000].includes(W)) return skip('a bond');
    // a place value split (57 = 50 + ?, 522 = 500 + ?, 36 − ? = 30) or a lesson that partitions (53 = 40 + ?): its own steps
    const tp = n => Math.pow(10, String(n).length);
    if (K % tp(x) === 0 || x % tp(K) === 0 || /\b((?:partition|break (?:it |them )?apart)|split|break|tens and ones|place value)/i.test(P)) return skip('a tens-and-ones split');
    const u = '?', sent = { 'a?c': `${fmt(e.k)} + ${u} = ${fmt(e.r)}`, '?bc': `${u} + ${fmt(e.k)} = ${fmt(e.r)}`, 'c=a?': `${fmt(e.r)} = ${fmt(e.k)} + ${u}`, 'c=?b': `${fmt(e.r)} = ${u} + ${fmt(e.k)}`, 'a-?c': `${fmt(e.k)} − ${u} = ${fmt(e.r)}`, 'c=a-?': `${fmt(e.r)} = ${fmt(e.k)} − ${u}` }[e.form];
    const filled = sent.replace(u, fmt(x)), check = e.op === '+' ? filled : `${fmt(K)} + ${fmt(x)} = ${fmt(W)}`;
    return { W, K, x, op: e.op, form: e.form, sent, filled, check, word: wp };
  }
  function invModel(src) {
    if (src.example || window.AWSAJ_INV_OFF) return null;
    const e = invParse(src); if (!e) return null;
    const g = invGrade(), skip = why => { src.invSkip = why; return null; };
    if (g == null || g < 2) return skip('K and G1 keep count on and make 10');
    const { W, K, x } = e, why = 'Why? Addition and subtraction undo each other.', goal = 'We find: ' + e.sent;
    const first = e.word ? `Write the number sentence: ${e.sent}. ` : '';
    if (x <= 8) {
      // a small gap: count on in jumps of 1 from the part we know to the whole; the jumps (and so the answer) on the last step
      const hops = []; for (let v = K; v < W; v++) hops.push({ from: v, to: v + 1, size: 1, step: 2 });
      const steps = [
        { text: `${first || 'We find the missing number. '}${fmt(K)} and ${fmt(W)} are close together.`, say: `${e.word ? `We write ${e.sent}. ` : ''}${fmt(K)} and ${fmt(W)} are close together. We find how far apart they are on a number line.`, ask: 'Which number do we start at?', look: { right: `Start at ${fmt(K)}.`, mistake: `Starting at 0.` }, lit: [K, W] },
        { text: `Start at ${fmt(K)}.`, change: 'start at ' + fmt(K), say: `Put your finger on ${fmt(K)}, the number we know.`, ask: `Where do we stop?`, look: { right: `At ${fmt(W)}.`, mistake: '' }, lit: [K] },
        { text: `Jump 1 at a time to ${fmt(W)}: ${x} ${x === 1 ? 'jump' : 'jumps'}. So ${e.filled}.`, say: `Count the jumps as we go: ${hops.map((h, i) => i + 1).join(', ')}. ${fmt(K)} + ${x} = ${fmt(W)}.`, ask: `How far apart are ${fmt(K)} and ${fmt(W)}?`, look: { right: `${x} jumps`, mistake: 'Counting the start as a jump.' }, lit: [W], fill: [0] }];
      return { kind: 'parts', inv: 'hops', parts: [{ vis: 'hops', start: K, hops, end: W, ans: x, op: '+', blank: 'b', words: true, startStep: 1 }], steps, ans: String(x), why: `Why? Counting on from ${fmt(K)} to ${fmt(W)} finds how far apart they are.`, goal };
    }
    // the column subtraction W − K
    const D = String(W).length;
    if (g === 2 && D > 2) return skip('G2: hundreds columns start in G3');
    if (D > 6) return skip('too many places');
    const dig = (n, j) => { const t = String(n); return j < t.length ? +t[t.length - 1 - j] : 0; }, hasK = j => j < String(K).length;
    const NAME = PLACE, one = j => NAME[j].replace(/s$/, ''), Cap = s => s[0].toUpperCase() + s.slice(1), amt = (n, j) => `${n} ${n === 1 ? one(j) : NAME[j]}`;
    const A2 = []; for (let j = 0; j < D; j++) A2[j] = dig(W, j);
    { const t = A2.slice(); for (let j = 0; j < D; j++) { if (t[j] < dig(K, j)) { if (j + 1 >= D || t[j + 1] === 0) return skip('an exchange across a zero'); t[j + 1]--; t[j] += 10; } } }
    const script = [], views = [], w = [], ex = [], done = [];
    const step = (s, v) => { script.push(s); views.push(Object.assign({ pic: 'col', col: { now: [], done: done.slice(), w: w.slice(), c: [], ex: ex.slice() } }, v)); };
    script.push({ text: `${first}We find the missing number: we use the inverse. ${e.sent}, so ? = ${fmt(W)} − ${fmt(K)}.`, say: `${e.word ? `We write ${e.sent}. ` : ''}We know the whole, ${fmt(W)}, and one part, ${fmt(K)}. The missing part is the whole take away the part: ${fmt(W)} − ${fmt(K)}.`, ask: 'What is the whole? What part do we know?', look: { right: `? = ${fmt(W)} − ${fmt(K)}`, mistake: `Adding: ${fmt(W)} + ${fmt(K)}.` }, lit: [K, W] });
    views.push({ pic: 'bar' });
    const under = D >= 4 ? 'ones under ones, tens under tens, hundreds under hundreds' : D === 3 ? 'hundreds under hundreds, tens under tens, ones under ones' : 'tens under tens, ones under ones';
    step({ text: `Write ${fmt(W)} − ${fmt(K)} in columns: ${under}.`, say: `We write ${fmt(K)} under ${fmt(W)}: ${under}.`, ask: 'Which column do we start with?', look: { right: 'Ones under ones.', mistake: 'Lining up the numbers on the left.' }, lit: [W, K] }, {});
    for (let j = 0; j < D; j++) {
      const y = dig(K, j);
      if (A2[j] < y) {
        A2[j + 1]--; A2[j] += 10; ex.push(j);
        step({ text: `${Cap(NAME[j])}: ${A2[j] - 10} − ${y}? Not enough ${NAME[j]}. Exchange 1 ${one(j + 1)} for 10 ${NAME[j]}: ${amt(A2[j + 1], j + 1)} and ${amt(A2[j], j)}.`,
          say: `${A2[j] - 10} take away ${y}: there are not enough ${NAME[j]}. We exchange 1 ${one(j + 1)} for 10 ${NAME[j]}. Now we have ${amt(A2[j + 1], j + 1)} and ${amt(A2[j], j)}.`,
          ask: `Can we take ${y} from ${A2[j] - 10}?`, look: { right: 'Exchange first.', mistake: `Taking ${A2[j] - 10} from ${y} instead.` }, lit: [] }, { col: { now: [j], done: done.slice(), w: w.slice(), c: [], ex: ex.slice() } });
      }
      const d = A2[j] - y;
      if (j === D - 1 && j > 0 && d === 0 && !hasK(j)) break;   // a leading 0 is not written
      w.push(j);
      step({ text: hasK(j) ? `${Cap(NAME[j])}: ${A2[j]} − ${y} = ${d}.` : `${Cap(NAME[j])}: nothing to take away. Bring down the ${d}.`, say: hasK(j) ? `Take away the ${NAME[j]}: ${A2[j]} − ${y} is ${d}.` : `There are no ${NAME[j]} to take away: we write ${d}.`, lit: [] },
        { col: { now: [j], done: done.slice(), w: w.slice(), c: [], ex: ex.slice() } });
      done.push(j);
    }
    script.push({ text: `Check: add back. ${e.check}. ${e.filled === e.check ? `The missing number is ${fmt(x)}` : `So ${e.filled}`}.`, say: `We add back: ${e.check}. It works, so the missing number is ${fmt(x)}.`, ask: 'How do we know it is right?', look: { right: e.check, mistake: '' }, lit: [K, W], fill: [0] });
    views.push({ pic: 'check', final: true });
    return { kind: 'inv', vis: 'inv', W, K, x, op: e.op, sent: e.sent, filled: e.filled, checkS: e.check, word: e.word, views, script, ans: String(x), why, goal, inv: 'col' };
  }
  // the inverse picture: the part-whole bar and the sentence (step 1), the columns (drawColumn as it is), the bar again with
  // the answer and the check (the last step)
  function drawInv(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)] || p.views[0];
    if (v.pic === 'col') return drawColumn({ vis: 'column', a: p.W, b: p.K, r: p.x, op: '-', views: [v.col] }, { k: 0, now: [], done: [], lit: [] });
    const fin = v.pic === 'check', H = 600, X0 = 110, X1 = 890, BW = X1 - X0;
    const tx = (x, y, s, o) => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}"${o || ''}>${esc(s)}</text>`;
    let s = svgOpen(H, 'ps-inv', 'part-whole bar: the whole, the part we know and the missing part');
    s += tx(X0, 44, 'the whole', ` font-size="28" font-weight="700" fill="${C.done}"`);
    s += `<rect x="${X0}" y="58" width="${BW}" height="92" rx="8" fill="#E3F0FD" stroke="${C.given}" stroke-width="5" class="inv-whole"/>` + tx(X0 + BW / 2, 122, fmt(p.W), ` text-anchor="middle" font-size="58" font-weight="800" fill="${C.given}"`);
    const kw = Math.round(BW * Math.max(0.3, Math.min(0.75, p.K / p.W))), mx = X0 + kw;
    s += `<rect x="${X0}" y="174" width="${kw}" height="92" rx="8" fill="#fff" stroke="${C.given}" stroke-width="5" class="inv-part"/>` + tx(X0 + kw / 2, 238, fmt(p.K), ` text-anchor="middle" font-size="58" font-weight="800" fill="${C.given}"`);
    s += fin ? `<rect x="${mx + 6}" y="174" width="${BW - kw - 6}" height="92" rx="8" fill="#fff" stroke="${C.res}" stroke-width="5" class="inv-miss"/>` + tx(mx + 6 + (BW - kw - 6) / 2, 238, fmt(p.x), ` text-anchor="middle" font-size="58" font-weight="800" fill="${C.res}" class="inv-ans"`)
      : `<rect x="${mx + 6}" y="174" width="${BW - kw - 6}" height="92" rx="8" fill="${C.nowFill}" stroke="${C.now}" stroke-width="5" stroke-dasharray="14 9" class="inv-miss"/>` + tx(mx + 6 + (BW - kw - 6) / 2, 240, '?', ` text-anchor="middle" font-size="62" font-weight="800" fill="${C.nowText}"`);
    s += tx(X0, 302, 'the part we know', ` font-size="26" font-weight="700" fill="${C.done}"`) + tx(X1, 302, 'the missing part', ` text-anchor="end" font-size="26" font-weight="700" fill="${C.done}"`);
    // the number sentence, big: the given numbers blue, the ? gold (the answer blue on the last step)
    const sentence = (str, y, fs, ansAt) => { const parts = str.split(/(\?|\d[\d,]*)/).filter(z => z !== ''), cw = fs * 0.6;
      const wd = parts.reduce((a, z) => a + (/^[\d,]+$/.test(z) ? z.length * cw : z === '?' ? cw : z.replace(/\s/g, '').length ? cw * 1.1 * z.trim().length + cw * 0.5 : cw * 0.35), 0);
      let x = 500 - wd / 2, o = '';
      parts.forEach(z => { const isN = /^[\d,]+$/.test(z), isQ = z === '?', w = isN ? z.length * cw : isQ ? cw : z.trim().length ? cw * 1.1 * z.trim().length + cw * 0.5 : cw * 0.35;
        if (z.trim()) { const isA = ansAt != null && isN && near(+z.replace(/,/g, ''), ansAt.v) && ansAt.i-- === 0;
          o += tx(x + w / 2, y, z.trim(), ` text-anchor="middle" font-size="${fs}" font-weight="800" fill="${isQ ? C.nowText : isA ? C.res : isN ? C.given : C.line}"`); }
        x += w; });
      return { svg: o, right: x }; };
    if (!fin) {
      s += sentence(p.sent, 400, 66).svg + tx(500, 452, 'so', ` text-anchor="middle" font-size="28" font-weight="700" fill="${C.done}"`);
      s += `<rect x="330" y="478" width="340" height="96" rx="14" fill="#FFF7DA" stroke="${C.now}" stroke-width="4"/>` + sentence(`? = ${fmt(p.W)} − ${fmt(p.K)}`, 546, 58).svg;
    } else {
      // which number in the check is the answer (58 + 17 = 75: the 17; 47 + 23 = 70: the 23)
      const ns = nums(p.checkS), ai = ns.findIndex((n, i) => near(n, p.x) && !(near(n, p.K) && i === 0 && !near(p.K, p.x)));
      const c = sentence(p.checkS, 440, 72, { v: p.x, i: ns.slice(0, Math.max(0, ai)).filter(n => near(n, p.x)).length });
      s += c.svg + `<path d="M${(c.right + 24).toFixed(1)} 418 l18 20 l34 -42" fill="none" stroke="#2E7D32" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" class="inv-tick"/>`;
      s += tx(500, 530, 'Addition and subtraction undo each other.', ` text-anchor="middle" font-size="30" font-weight="700" fill="${C.done}"`);
    }
    return s + '</svg>';
  }
  /* ---------------------------------------------------------------- rounding (M14; Tim, 8 Dec: mockup D, locked in;
     handoff/mockups/rounding/D3.png, D4.png). On every rounding problem: the number written large, the digit in the place
     we round to circled, the digit next to it (the neighbor) underlined; the rule card ("5 or more, up the score. 4 or less, let it rest."; the rhyme
     went, Tim 18 Dec: no rhymes), the Rounding mountain (0 to 4 rest, 5 to 9 roll over), the student decides Rest or Up before anything
     moves; then the digit rolls up (or rests) in a place value chart and every digit after it turns to 0; the number line is
     the second way to check. Five steps a number; a problem with several numbers ("Round each number ...") gives the first
     number all five and each next number three (circle and underline, decide, roll and check). */
  const RP_WORD = { ten: 1, tens: 1, hundred: 2, hundreds: 2, thousand: 3, thousands: 3, 'ten thousand': 4, 'ten thousands': 4, 'hundred thousand': 5, 'hundred thousands': 5, million: 6,
    'whole number': 0, whole: 0, one: 0, ones: 0, riyal: 0, dollar: 0, tenth: -1, tenths: -1, hundredth: -2, hundredths: -2 };
  const RP_NAME = { '-3': ['thousandth', 'thousandths'], '-2': ['hundredth', 'hundredths'], '-1': ['tenth', 'tenths'], 0: ['one', 'ones'], 1: ['ten', 'tens'], 2: ['hundred', 'hundreds'], 3: ['thousand', 'thousands'], 4: ['ten thousand', 'ten thousands'], 5: ['hundred thousand', 'hundred thousands'], 6: ['million', 'millions'] };
  const RP_SHORT = { '-3': 'th', '-2': 'h', '-1': 't', 0: 'O', 1: 'T', 2: 'H', 3: 'Th', 4: 'TTh', 5: 'HTh', 6: 'M' };
  const RP_NEAR = '(1,?000,?000|100,?000|10,?000|1,?000|100|10|million|ten thousand|hundred thousand|ten|hundred|thousand|whole number|whole|one|tenth|hundredth|riyal|dollar)(?![\\d,]*\\d)';
  const RP_NUM = '(QR\\s*\\d+\\s+and\\s+\\d+\\s*dh|QR\\s*\\d+(?:\\.\\d+)?|\\$\\s?\\d[\\d,]*(?:\\.\\d+)?|\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)';
  const rpPlace = s => { s = String(s).toLowerCase().replace(/,/g, ''); if (/^\d+$/.test(s)) { const e = Math.log10(+s); return Number.isInteger(e) && e >= 1 ? e : null; } return RP_WORD[s] != null ? RP_WORD[s] : null; };
  const rpWord = (e, d) => (RP_NAME[e] || ['', ''])[d === 1 ? 0 : 1];
  // one number to round: its digits by place (exponent), the neighbor, Rest or Up, the answer
  function rpItem(raw, e) {
    raw = String(raw).trim();
    let pre = '', post = '', s = raw;
    const qr = /^QR\s*(\d+)\s+and\s+(\d+)\s*dh$/i.exec(raw);
    if (qr) { pre = 'QR '; s = qr[1] + '.' + ('0' + qr[2]).slice(-2); }
    else if (/^QR\s*\d/i.test(raw)) { pre = 'QR '; s = raw.replace(/^QR\s*/i, ''); }
    else if (/^\$/.test(raw)) { pre = '$'; s = raw.replace(/^\$\s?/, ''); }
    const t = s.replace(/,/g, ''); if (!/^\d+(\.\d+)?$/.test(t)) return null;
    const [ip, dp = ''] = t.split('.'), I = ip.replace(/^0+(?=\d)/, '');
    const dig = {}; for (let i = 0; i < I.length; i++) dig[I.length - 1 - i] = +I[i]; for (let j = 0; j < dp.length; j++) dig[-(j + 1)] = +dp[j];
    const top = I.length - 1, bot = dp.length ? -dp.length : 0;
    if (e - 1 < bot) return null;                       // no digit after the place: nothing to round
    if (e > top + 1) return null;                       // 46 to the nearest 1,000: not a rounding problem we draw
    const at = x => dig[x] != null ? dig[x] : 0;
    const r = at(e), dd = at(e - 1), up = dd >= 5;
    // the answer, in units of 10^e: the digits from the place up, plus 1 when it rolls up
    let units = 0; for (let x = Math.max(top, e); x >= e; x--) units = units * 10 + at(x);
    units += up ? 1 : 0;
    const uS = String(units), ansDig = {}; for (let i = 0; i < uS.length; i++) ansDig[e + uS.length - 1 - i] = +uS[i];
    for (let x = e - 1; x >= Math.min(bot, e - 1); x--) ansDig[x] = 0;
    const aTop = e + uS.length - 1;
    const ansV = units * Math.pow(10, e), ansN = e >= 0 ? ansV : +ansV.toFixed(-e);
    const cm = v => String(v).replace(/^\d+/, i => fmt(+i));   // 3086.2 reads 3,086.2, as the steps say it
    const ansS = e >= 0 ? fmt(ansN) : cm(ansN.toFixed(-e));
    const lo = Math.floor(+t / Math.pow(10, e) + 1e-9) * Math.pow(10, e), hi = lo + Math.pow(10, e), dec = Math.max(0, -e, dp.length);
    const fx = v => e >= 0 ? fmt(v) : cm((+v.toFixed(dec)).toFixed(-e));
    return { raw, pre, post, shown: qr ? raw : pre + raw.replace(/^\$\s?/, ''), n: +t, e, r, dd, up, half: dd === 5 && [...Array(Math.max(0, e - 1 - bot))].every((_, i) => at(e - 2 - i) === 0),
      dig, ansDig, top: Math.max(top, e, aTop), aTop, bot: Math.min(bot, e - 1), ansN, ansS: pre + ansS, lo, hi, loS: pre + fx(lo), hiS: pre + fx(hi),
      midS: pre + (e >= 1 ? fmt(lo + Math.pow(10, e) / 2) : cm((lo + Math.pow(10, e) / 2).toFixed(1 - e))), mid: lo + Math.pow(10, e) / 2,
      pad: e > top };
  }
  const rpLabel = x => x.e === 0 && x.pre === 'QR ' ? 'riyal' : x.e === 0 ? (x.bot < 0 ? 'whole number' : 'one') : x.e > 0 ? fmt(Math.pow(10, x.e)) : rpWord(x.e, 1);
  // the rounding tasks in a problem's words: [{raw, e}] (one, or each number of "Round each number ..."), or null
  function rpTasks(P) {
    const t = clean(P).replace(/−/g, '-').replace(/(\d) \. (\d)/g, '$1.$2');   // the slide's decimal point read raw: 6 . 7
    if (!/\bround|\bnearest\b|decimal place/i.test(t)) return null;
    // not a plain rounding: estimating a sum, which numbers round to a number, a yes or no about someone's answer
    if (/estimat|\bfirst\b|then add|by rounding|\d\s*[+\-×÷x*]\s*\d|true or false|\bright\?|\bcorrect\?|\bsays?\b|\bexplain|rounds? to (?!\d+\s+decimal)(?:QR\s*)?\d|that rounds?\b|nearest:/i.test(t)) return null;
    const NEAR = `(?:the\\s+)?nearest\\s+${RP_NEAR}\\b|\\b(1|2|one|two)\\s+decimal\\s+places?\\b`;
    const placeOf = m => m[1] ? rpPlace(m[1]) : -({ 1: 1, one: 1, 2: 2, two: 2 })[m[2].toLowerCase()];
    const nb = (t.match(/□/g) || []).length;
    // one number to several places: "to the nearest 10: □ to the nearest 100: □", "nearest tenth: □", "to the nearest 10,
    // 100 and 1,000. 10: □ 100: □ 1,000: □"
    const mp = [...t.matchAll(new RegExp(`nearest\\s+${RP_NEAR}\\s*:\\s*□`, 'gi'))];
    const lst = new RegExp(`nearest\\s+${RP_NEAR}((?:\\s*,\\s*(?:the\\s+nearest\\s+)?${RP_NEAR.replace(/\(\?!.*$/, '')})*\\s*,?\\s*(?:and|or)\\s+(?:the\\s+nearest\\s+)?${RP_NEAR.replace(/\(\?!.*$/, '')})`, 'i').exec(t);
    const n0 = new RegExp(`round\\s+${RP_NUM}`, 'i').exec(t);
    if (mp.length >= 2 && mp.length === nb) { const es = mp.map(m => rpPlace(m[1])); return n0 && es.every(e => e != null) ? es.map(e => ({ raw: n0[1], e })) : null; }
    if (lst && n0) { const es = [lst[1]].concat((lst[2].match(new RegExp(RP_NEAR.replace(/\(\?!.*$/, ''), 'gi')) || [])).map(rpPlace);
      if (es.length >= 2 && es.length === nb && es.every(e => e != null) && !new RegExp(`${RP_NUM}\\s*(?:→|rounds\\s+to)\\s*□`, 'i').test(t)) return es.map(e => ({ raw: n0[1], e })); }
    const nearAll = [...t.matchAll(new RegExp(NEAR, 'gi'))]; if (!nearAll.length) return null;
    const places = [...new Set(nearAll.map(placeOf))];
    if (places.some(e => e == null)) return null;
    // each number with its own box: "4.2 rounds to □ 13.7 rounds to □", "64,500 → □ 185,000 → □", "6.4: □ 6.85: □"; the place
    // is the one named after the number ("Round 4,996 to the nearest 100 and 2,006 to the nearest 1,000. 4,996 → □ 2,006 → □")
    const per = [...t.matchAll(new RegExp(`${RP_NUM}\\s*(?:rounds\\s+to|→|:)\\s*□`, 'gi'))].filter(m => !/nearest\s+$/i.test(t.slice(0, m.index)));
    if (per.length && per.length === nb) {
      const out = per.map(m => { const raw = m[1], at = t.indexOf(raw), nx = nearAll.find(n => n.index > at && n.index < m.index) || (places.length === 1 ? nearAll[0] : null);
        return nx ? { raw, e: placeOf(nx) } : null; });
      const firstBox = t.indexOf('□'), lead = t.slice(0, Math.min(per[0].index, firstBox));
      if (out.every(Boolean) && (per.length > 1 || places.length === 1)) return out;
      if (!out.every(Boolean) || !lead) return null;
    }
    if (places.length > 1) return null;                 // several places, not one box each
    const e = places[0], m1 = nearAll[0];
    if (/nearest\s+\S+?\s*(?:,|\band\b|\bor\b)\s+(?:the\s+)?(?:nearest\s+)?\d/i.test(t)) return null;
    const before = t.slice(0, m1.index), after = t.slice(m1.index + m1[0].length);
    // "Round each number to the nearest 10. 34 □ 145 □" (no arrows)
    if (/\beach\b|\bthese\b|\bthe numbers\b/i.test(before)) {
      const ns = [...after.matchAll(new RegExp(RP_NUM, 'g'))].map(x => x[1]);
      return ns.length >= 2 && ns.length <= 6 ? ns.map(raw => ({ raw, e })) : null;
    }
    const nm = new RegExp(`${RP_NUM}\\s*(?:\\)\\s*)?(?:(?:dh|dirhams?|riyals?|cents?|dollars?)\\s+)?(?:rounded\\s+)?to\\s*$`, 'i').exec(before.replace(/\s+$/, ' '));
    if (nm) return [{ raw: nm[1], e }];
    // "Round to the nearest 10: 73" / "Round to the nearest 10. 73 rounds to □"
    if (/round\s*$/i.test(before.replace(/\s*(it\s*)?$/i, '').trim()) || /^\s*round\b/i.test(before.replace(/^\s*\d+\s+/, ''))) {
      const ns = [...after.matchAll(new RegExp(RP_NUM, 'g'))].map(x => x[1]);
      if (ns.length === 1) return [{ raw: ns[0], e }];
    }
    // a story with one number in it ("36,482 people come to a match. Round the number of people to the nearest 1,000."); the
    // same place said again is fine ("Round 427,241 to the nearest 10,000. Rounded to the nearest 10,000: □")
    let rest = t; nearAll.forEach(n => { rest = rest.replace(n[0], ' '); });
    const all = [...new Set([...rest.replace(/^\s*\d+\s+(?=round)/i, '').matchAll(new RegExp(RP_NUM, 'g'))].map(x => x[1]))];
    if (all.length === 1 && /\bround/i.test(t)) return [{ raw: all[0], e }];
    return null;
  }
  // the rounding model: its steps (script) and one view per step; null when the problem's own answer is not what we find
  function roundModel(src) {
    const P0 = src.shownPrompt || src.prompt || '', tasks = rpTasks(P0); if (!tasks) return null;
    const its = tasks.map(x => rpItem(x.raw, x.e)); if (its.some(x => !x)) return null;
    // the problem's own answer: its boxes' keys, else the page's answer, else the source's (an engine's answer can be off)
    const boxes = (String(P0).match(/□/g) || []).length;
    const keys = boxes ? (src.keys || []).filter(Boolean) : [], A = nums(ansCore(src.pageAns || '')).length ? ansCore(src.pageAns) : ansCore(src.answer || '');
    if (its.length > 1) {
      // one box per number, and the answers are the problem's own
      if (boxes && boxes !== its.length) return null;
      const want = keys.length === its.length ? keys.map(k => nums(k)[0]) : nums(A);
      if (want.length && !its.every((x, i) => near(want[i], x.ansN))) return null;
    } else {
      const x = its[0], want = keys.length ? nums(keys[keys.length - 1]) : nums(A);
      if (want.length && !want.some(v => near(v, x.ansN))) return null;
    }
    // L5 Write it (rounding pass, 18 Dec): the written steps stay, as L6's See it teaches it (the two multiples, halfway,
    // before or after halfway, the nearer one); the picture is the number line alone, one view per written step: the
    // number it talks about, halfway from the step that names it, the green jump to the answer from the step that finds it
    if (src.from === 'write' && src.steps && src.steps.length) {
      const esc2 = t => String(t).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), has = (t, w) => new RegExp('(^|[^\\d.,])' + esc2(w) + '(?![\\d]|[.,]\\d)').test(t);
      let cur = 0, half = false; const fin = {};
      const views = src.steps.map((st0, i) => { const t = String(st0.text || '');
        let best = -1, bs = 0; its.forEach((x, j) => { if (fin[j] && its.length > 1 && j !== cur && !has(t, x.shown)) return; let sc = 0; if (has(t, x.shown)) sc += 2; if (has(t, x.loS) && has(t, x.hiS)) sc += 2; if (t.includes('nearest ' + rpLabel(x))) sc += 1; if (sc > bs || (sc && sc === bs && j === cur)) { bs = sc; best = j; } });
        if (best >= 0 && best !== cur) { cur = best; half = false; }
        if (/\bhalf(way)?\b/i.test(t)) half = true;
        const x = its[cur], last = i === src.steps.length - 1, done = last || (has(t, x.ansS) && /\b(rounds?( up| down)? to|nearer|closer|round (it )?(up|down))\b|→/i.test(t));   // each item turns green on the step that says its nearer one (review 18 Dec: "34 is between 30 and 40, before 35. It is nearer 30.")
        if (done) fin[cur] = 1;
        return { item: cur, k: 0, line: true, half, final: !!done }; });
      return { kind: 'round', vis: 'round', line: true, items: its, views, ans: its.map(x => x.ansS).join(' · '), why: null, goal: '' };
    }
    const script = [], views = [];
    const step = (o, v) => { script.push(o); views.push(v); };
    its.forEach((x, j) => {
      const pw = rpWord(x.e, 2), D = x.dd, R = x.r, up = x.up, first = j === 0, fill = its.length > 1 ? { fill: [j] } : {};
      const newR = up ? R + 1 : R, rowTo = up ? (newR === 10 ? `${R} ${rpWord(x.e, R)} rolls up to 10 ${rpWord(x.e, 10)}: exchange 10 ${rpWord(x.e, 10)} for 1 ${rpWord(x.e + 1, 1)}.` : `${R} ${rpWord(x.e, R)} rolls up to ${newR} ${rpWord(x.e, newR)}.`) : `${R} ${rpWord(x.e, R)} rests: it stays ${R} ${rpWord(x.e, R)}.`;
      const decided = up ? `${D} is 5 or more. Up the score!` : `${D} is 4 or less. Let it rest.`;
      const zeros = x.e > 0 ? 'Every digit after it turns to 0.' : x.e === 0 && x.bot < 0 ? 'Every digit after it turns to 0, so we drop them.' : 'Every digit after it turns to 0, so we drop them.';
      const nearer = x.half ? `${x.shown} is halfway, and halfway goes up to ${x.ansS}.` : `${x.shown} is nearer ${x.ansS} than ${up ? x.loS : x.hiS}.`;
      const lit = [x.n];
      const V = (k, o) => Object.assign({ item: j, k, first }, o);
      if (first) {
        step({ text: `Circle the ${pw} digit: ${R}.`, say: `We round to the nearest ${rpLabel(x)}, so we circle the ${pw} digit: ${R}.`, ask: `Which digit is in the ${pw} place?`, look: { right: `${R} circled`, mistake: 'Circling the first digit instead of the digit in the place we round to.' }, lit }, V(0));
        step({ text: `Underline its neighbor: ${D}.`, say: `The digit next to it decides. We underline ${D}.`, ask: 'Which digit decides?', look: { right: `${D} underlined`, mistake: 'Looking at the wrong digit.' }, lit }, V(1));
        step({ text: `You decide: look at ${D}. Let it rest, or up the score?`, say: `Compare ${D} with 5. 5 or more, up the score. 4 or less, let it rest. Look at ${D}. Let it rest, or up the score?`, ask: `Look at ${D}. Let it rest, or up the score? Point to ${D} on the Rounding mountain.`, look: { right: up ? 'Up the score' : 'Let it rest', mistake: up ? 'Let it rest: the neighbor was not compared with 5.' : 'Up the score: the neighbor was not compared with 5.' }, decide: { d: D, up }, lit: [] }, V(2));
        step({ text: `${decided} ${rowTo}`, say: `${decided} ${rowTo}`, lit: [] }, V(3));
        step(Object.assign({ text: `${zeros} So ${x.shown} rounds to ${x.ansS}.`, say: `${zeros} ${x.shown} rounds to ${x.ansS}. Check on the number line: ${nearer}`, lit: [] }, fill), V(4, { final: true }));
      } else if (its[j - 1].raw === x.raw) {
        step({ text: `Now to the nearest ${rpLabel(x)}: circle the ${pw} digit ${R}, underline its neighbor ${D}.`, say: `Now we round ${x.shown} to the nearest ${rpLabel(x)}. Circle the ${pw} digit, ${R}. Underline its neighbor, ${D}.`, lit }, V(1));
      } else {
        step({ text: `Next: ${x.shown}${its[j - 1].e !== x.e ? ` to the nearest ${rpLabel(x)}` : ''}. Circle the ${pw} digit ${R}, underline its neighbor ${D}.`, say: `Next number: ${x.shown}. Circle the ${pw} digit, ${R}. Underline its neighbor, ${D}.`, lit }, V(1));
      }
      if (!first) {
        step({ text: `You decide: look at ${D}. Let it rest, or up the score?`, say: `Look at ${D}. Let it rest, or up the score?`, ask: `Look at ${D}. Let it rest, or up the score?`, look: { right: up ? 'Up the score' : 'Let it rest', mistake: 'The neighbor was not compared with 5.' }, decide: { d: D, up }, lit: [] }, V(2));
        step(Object.assign({ text: `${decided} ${rowTo.replace(/\.$/, ',')} and every digit after it turns to 0: ${x.ansS}. Check: ${nearer}`, say: `${decided} ${x.shown} rounds to ${x.ansS}. ${nearer}`, lit: [] }, fill), V(4, { final: true, merged: true }));
      }
    });
    const x0 = its[0], why = its.length > 1 ? 'Why? Point to each neighbor: 5 or more goes up, 4 or less rests.'
      : `Why? Check on the number line: ${x0.half ? `${x0.shown} is halfway, and halfway goes up` : `${x0.shown} is nearer ${x0.ansS} than ${x0.up ? x0.loS : x0.hiS}`}.`;
    const same = its.every(x => x.raw === x0.raw);
    const goal = its.length === 1 ? `We find: ${x0.shown} to the nearest ${rpLabel(x0)}` : same ? `We find: ${x0.shown} to the nearest ${its.slice(0, -1).map(rpLabel).join(', ')} and ${rpLabel(its[its.length - 1])}` : `We find: each number to the nearest ${rpLabel(x0)}`;
    return { kind: 'round', vis: 'round', items: its, views, script, ans: its.map(x => x.ansS).join(' · '), why, goal };
  }
  // the picture (viewBox 1000 wide): the number big (circled place, underlined neighbor), the rule card, the Rounding
  // mountain, the place value chart (from the roll up step), the number line (the answer green on the last step)
  const RD = { blue: '#1565C0', orange: '#C25E00', ball: '#E07B00', green: '#2E7D32', olive: '#6B5B00', ink: '#1F2937', soft: '#5F6B7A', hill: '#FFF6E0' };
  // the arrow beside the rounded number: up in orange, down in blue (as in the Rounding tool); none when the number did not change
  const rdArrow = (X, Y, x) => { if (Math.abs(x.n - (x.up ? x.hi : x.lo)) < 1e-9) return ''; const d = x.up ? 1 : -1; return `<path data-ud="${x.up ? 'up' : 'down'}" d="M${(+X).toFixed(1)},${Y - d * 25} l17,${d * 21} h-11 v${d * 29} h-12 v${-d * 29} h-11z" fill="${x.up ? RD.orange : RD.blue}"/>`; };
  // the Write it number line (L5 rounding): the number, the two multiples, halfway, the green jump to the nearer one
  const midSay = x => String(x.shown).includes('dh') ? String(x.midS).replace(/^(QR [\d,]+)\.(\d)0?$/, '$1 and $20 dh') : x.midS;   // "QR 6 and 50 dh", as the step says it
  function drawRoundLine(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)] || p.views[0], x = p.items[v.item];
    const tx = (X, Y, s, o) => `<text x="${(+X).toFixed(1)}" y="${(+Y).toFixed(1)}"${o || ''}>${esc(s)}</text>`;
    let s = svgOpen(330, 'ps-round ps-round-line', 'rounding: a number line with the two multiples, halfway and the number');
    const lng = Math.max(String(x.loS).length, String(x.hiS).length) >= 7, LF = lng ? 32 : 38;   // "700,000", "1,000,000": ends further in and smaller, so the labels stay inside
    const L0 = lng ? 130 : 90, R0 = lng ? 870 : 910, NY = 190, NX = val => L0 + (val - x.lo) / (x.hi - x.lo) * (R0 - L0), fin = !!v.final, ansHi = x.up;
    s += `<line x1="${L0 - 30}" y1="${NY}" x2="${R0 + 30}" y2="${NY}" stroke="${RD.ink}" stroke-width="5"/>`;
    for (let i = 0; i <= 10; i++) { const X = L0 + i * (R0 - L0) / 10, big = i % 5 === 0; s += `<line x1="${X}" y1="${NY - (big ? 20 : 10)}" x2="${X}" y2="${NY + (big ? 20 : 10)}" stroke="${v.half && i === 5 ? RD.olive : RD.ink}" stroke-width="${big ? 5 : 3}"/>`; }
    if (v.half) s += tx((L0 + R0) / 2, NY + 64, 'halfway ' + midSay(x), ` text-anchor="middle" font-size="30" font-weight="700" fill="${RD.olive}" class="rd-half"`);
    const endLab = (X, str, isAns) => fin && isAns ? tag(X, NY + 62, str, 'res', LF) : tx(X, NY + 66, str, ` text-anchor="middle" font-size="${LF}" font-weight="800" fill="${RD.ink}"`);
    s += endLab(L0, x.loS, !ansHi) + endLab(R0, x.hiS, ansHi);
    if (fin) { const t = String(ansHi ? x.hiS : x.loS); s += rdArrow(ansHi ? R0 - t.length * LF * 0.3 - 46 : L0 + t.length * LF * 0.3 + 46, NY + 62, x); }
    const nX = NX(x.n);
    if (fin) s += hopArc(nX, ansHi ? R0 : L0, NY, RD.green, 6, 70, ' class="ps-hop rd-ans"').svg;
    s += `<circle cx="${nX.toFixed(1)}" cy="${NY}" r="16" fill="${RD.ball}" stroke="#fff" stroke-width="3"/>` + tx(Math.min(Math.max(nX, 30 + String(x.shown).length * 11), 970 - String(x.shown).length * 11), NY - (fin ? 96 : 36), x.shown, ` text-anchor="middle" font-size="${String(x.shown).length >= 7 ? 32 : 38}" font-weight="800" fill="${RD.orange}"`);
    return s + '</svg>';
  }
  function drawRound(p, st) {
    if (p.line) return drawRoundLine(p, st);
    const v = p.views[Math.min(st.k, p.views.length - 1)] || p.views[0], x = p.items[v.item], k = v.k;
    const tx = (X, Y, s, o) => `<text x="${(+X).toFixed(1)}" y="${(+Y).toFixed(1)}"${o || ''}>${esc(s)}</text>`;
    let s = svgOpen(690, 'ps-round', 'rounding: the number, the rule, the Rounding mountain, the number line');
    /* the number, big: one slot per character, the place circled, the neighbor underlined */
    const ds = []; const nTop = Math.max(x.e, ...Object.keys(x.dig).map(Number));
    for (let e = nTop; e >= Math.min(...Object.keys(x.dig).map(Number), x.e - 1); e--) { ds.push({ e, d: x.dig[e] != null ? x.dig[e] : 0, ghost: x.dig[e] == null });
      if (e > 0 && e % 3 === 0) ds.push({ sep: ',' }); if (e === 0 && Object.keys(x.dig).some(z => +z < 0)) ds.push({ sep: '.' }); }
    const pre = x.pre ? x.pre.trim() : '';
    const slot = c => c.sep ? 0.36 : c.e === x.e || c.e === x.e - 1 ? 1.12 : 0.72, units = ds.reduce((a, c) => a + slot(c), 0) + (pre ? 0.7 * pre.length + 0.3 : 0);
    const fs = Math.min(124, 440 / units), y0 = 24 + fs * 0.92;
    let cx = 20 + (pre ? (0.7 * pre.length + 0.3) * fs : 0);
    if (pre) s += tx(20, y0, pre, ` font-size="${(fs * 0.7).toFixed(1)}" font-weight="700" fill="${RD.ink}"`);
    ds.forEach(c => { const w = slot(c) * fs, mx = cx + w / 2; c.x = mx; cx += w;
      if (c.sep) { s += tx(mx, y0, c.sep, ` text-anchor="middle" font-size="${fs.toFixed(1)}" font-weight="700" fill="${RD.ink}"`); return; }
      const isR = c.e === x.e, isD = c.e === x.e - 1;
      const col = isR ? RD.blue : isD && k >= 1 ? RD.orange : c.ghost ? '#B0B8C4' : c.e < x.e - 1 ? RD.soft : RD.ink;
      s += tx(mx, y0, c.d, ` text-anchor="middle" font-size="${fs.toFixed(1)}" font-weight="800" fill="${col}"${isR ? ' class="rd-place"' : isD ? ' class="rd-decider"' : ''}`); });
    const cR = ds.find(c => c.e === x.e), cD = ds.find(c => c.e === x.e - 1), lab = Math.max(22, Math.min(30, fs * 0.22));
    s += `<circle cx="${cR.x.toFixed(1)}" cy="${(y0 - fs * 0.36).toFixed(1)}" r="${(fs * 0.52).toFixed(1)}" fill="none" stroke="${RD.blue}" stroke-width="${Math.max(5, fs * 0.05).toFixed(1)}" class="rd-circle"/>`;
    // the two labels under their digits, pushed apart when they would touch
    const lw = t => t.length * lab * 0.52, need = (lw('round this') + lw('neighbor')) / 2 + 12, gap = cD.x - cR.x;
    let rX = cR.x, dX0 = cD.x; if (gap < need) { rX -= (need - gap) / 2; dX0 += (need - gap) / 2; if (rX - lw('round this') / 2 < 2) { rX = lw('round this') / 2 + 2; dX0 = rX + need; } }
    const ly = y0 + fs * 0.14 + lab + 6;
    s += tx(rX, ly, 'round this', ` text-anchor="middle" font-size="${lab.toFixed(1)}" font-weight="700" fill="${RD.blue}"`);
    if (k >= 1) { s += `<line x1="${(cD.x - fs * 0.34).toFixed(1)}" y1="${(y0 + fs * 0.13).toFixed(1)}" x2="${(cD.x + fs * 0.34).toFixed(1)}" y2="${(y0 + fs * 0.13).toFixed(1)}" stroke="${RD.orange}" stroke-width="${Math.max(6, fs * 0.07).toFixed(1)}" class="rd-under"/>`;
      s += tx(dX0, ly, 'neighbor', ` text-anchor="middle" font-size="${lab.toFixed(1)}" font-weight="700" fill="${RD.orange}"`); }
    /* the rule card (no rhyme) */
    s += `<rect x="480" y="18" width="516" height="150" rx="18" fill="#1F2937"/>`;
    s += tx(500, 80, '5 or more, up the score', ` font-size="32" font-weight="800" fill="#FDBA4D" style="stroke:none"`);
    s += `<path d="M962,52 l20,22 h-12 v18 h-16 v-18 h-12 z" fill="#FDBA4D"/>`;
    s += tx(500, 138, '4 or less, let it rest', ` font-size="32" font-weight="800" fill="#9CC3FF" style="stroke:none"`);
    /* the Rounding mountain: 0 to 9 over the top, the neighbor's ball on its number from the decide step */
    const MX0 = 40, MX1 = 560, MY = 458, PK = 300, ay = X => MY - (PK > 0 ? (MY - PK) * (1 - Math.pow((X - (MX0 + MX1) / 2) / ((MX1 - MX0) / 2), 2)) : 0);
    s += tx((MX0 + MX1) / 2, 226, 'Rounding mountain', ` text-anchor="middle" font-size="27" font-weight="800" fill="${RD.olive}"`);
    let hp = `M${MX0},${MY}`; for (let X = MX0; X <= MX1; X += 10) hp += ` L${X},${ay(X).toFixed(1)}`;
    s += `<path d="${hp} Z" fill="${RD.hill}"/><path d="${hp}" fill="none" stroke="#8A7300" stroke-width="5" stroke-linecap="round"/>`;
    s += `<line x1="${(MX0 + MX1) / 2}" y1="${PK - 10}" x2="${(MX0 + MX1) / 2}" y2="${MY}" stroke="#9AA3AE" stroke-width="3" stroke-dasharray="8 7"/>`;
    const dX = i => MX0 + 22 + (MX1 - MX0 - 44) * (i + 0.5) / 10;
    for (let i = 0; i < 10; i++) { const X = dX(i), Y = ay(X); if (k >= 2 && i === x.dd) continue; s += tx(X - (i < 5 ? 14 : -14), Y - 16, i, ` text-anchor="middle" font-size="34" font-weight="800" fill="${i < 5 ? RD.blue : RD.orange}"`); }
    s += tx(MX0 + (MX1 - MX0) * 0.25, MY + 36, '0 to 4: let it rest', ` text-anchor="middle" font-size="27" font-weight="800" fill="${RD.blue}"`);
    s += tx(MX0 + (MX1 - MX0) * 0.75, MY + 36, '5 to 9: up the score', ` text-anchor="middle" font-size="27" font-weight="800" fill="${RD.orange}"`);
    if (k >= 2) { const X = dX(x.dd), Y = ay(X);
      /* the arrow down its own side, over the digits: the lowest curve that stays clear of them, a head that points straight down */
      if (k >= 3) { const dir = x.up ? 1 : -1, sx = X + dir * 14, sy = Y - 34, col = x.up ? RD.orange : RD.blue; let best = null;
        for (const o of [20, 26]) for (let lift = 0; lift <= 30; lift += 5) for (const q of [0.7, 0.85, 1, 1.15]) {
          const ex = (x.up ? MX1 : MX0) + dir * o, c1 = [sx + (ex - sx) * 0.55, sy - lift], c2 = [ex, MY - (MY - sy) * q], e = [ex, MY - 23]; let gap = 99;
          for (let i = 0; i <= 40; i++) { const t = i / 40, u = 1 - t, at = j => u * u * u * [sx, sy][j] + 3 * u * u * t * c1[j] + 3 * u * t * t * c2[j] + t * t * t * e[j];
            for (let g = x.up ? x.dd + 1 : 0; g < (x.up ? 10 : x.dd); g++) { const GX = dX(g) + dir * 14, GY = ay(dX(g)) - 16; gap = Math.min(gap, Math.hypot(Math.max(Math.abs(at(0) - GX) - 11, 0), Math.max(GY - 25 - at(1), 0, at(1) - GY))); } }
          const cost = Math.max(0, 10 - gap) * 100 + lift + o + Math.abs(q - 0.85) * 20;
          if (!best || cost < best.cost) best = { cost, ex, d: `M${sx.toFixed(1)},${sy.toFixed(1)} C${c1.map(n => n.toFixed(1))} ${c2.map(n => n.toFixed(1))} ${e}` }; }
        s += `<path d="${best.d}" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round" class="rd-over"/><path d="M${best.ex},${MY - 5} l-11,-19 h22z" fill="${col}" stroke="${col}" stroke-width="2" stroke-linejoin="round"/>`; }
      s += `<circle cx="${X.toFixed(1)}" cy="${Y.toFixed(1)}" r="27" fill="${RD.ball}" stroke="#fff" stroke-width="4" class="rd-ball"/>` + tx(X, Y + 12, x.dd, ` text-anchor="middle" font-size="34" font-weight="800" fill="#fff" style="stroke:none"`); }
    /* the place value chart: the number, then the rolled up (or resting) row; the digits after it turn to 0 */
    if (k >= 3) {
      const cols = []; for (let e = x.top; e >= x.bot; e--) { cols.push({ e }); if (e === 0 && x.bot < 0) cols.push({ pt: true }); }
      const nC = cols.filter(c => !c.pt).length, ptW = 26, full = nC <= 2, cw = Math.min(120, (380 - (x.bot < 0 ? ptW : 0)) / nC), TX0 = 610, TY = 222, HH = 46, RH = 92;
      let X = TX0; cols.forEach(c => { c.x = X; c.w = c.pt ? ptW : cw; X += c.w; });
      const W = X - TX0;
      s += `<rect x="${TX0}" y="${TY}" width="${W.toFixed(1)}" height="${HH + RH * 2}" fill="#fff" stroke="#B8C0CC" stroke-width="3" class="rd-chart"/>`;
      s += `<line x1="${TX0}" y1="${TY + HH}" x2="${TX0 + W}" y2="${TY + HH}" stroke="#B8C0CC" stroke-width="3"/><line x1="${TX0}" y1="${TY + HH + RH}" x2="${TX0 + W}" y2="${TY + HH + RH}" stroke="#B8C0CC" stroke-width="3"/>`;
      const dfs = Math.min(70, cw * 0.62);
      cols.forEach((c, i) => {
        if (i) s += `<line x1="${c.x.toFixed(1)}" y1="${TY}" x2="${c.x.toFixed(1)}" y2="${TY + HH + RH * 2}" stroke="#B8C0CC" stroke-width="${c.pt || (cols[i - 1] || {}).pt ? 1.5 : 3}"/>`;
        const mx = c.x + c.w / 2;
        if (c.pt) { s += tx(mx, TY + HH + RH * 0.7, '.', ` text-anchor="middle" font-size="${dfs}" font-weight="800" fill="${RD.ink}"`) + tx(mx, TY + HH + RH * 1.7, '.', ` text-anchor="middle" font-size="${dfs}" font-weight="800" fill="${RD.green}"`); return; }
        const name = full ? rpWord(c.e, 2).replace(/^./, z => z.toUpperCase()) : RP_SHORT[c.e];
        s += tx(mx, TY + HH * 0.7, name, ` text-anchor="middle" font-size="${full ? 26 : Math.min(26, cw * 0.38).toFixed(1)}" font-weight="700" fill="${RD.ink}"`);
        const d1 = x.dig[c.e], isR = c.e === x.e, isD = c.e === x.e - 1;
        if (d1 != null || isR) s += tx(mx, TY + HH + RH * 0.72, d1 != null ? d1 : 0, ` text-anchor="middle" font-size="${dfs.toFixed(1)}" font-weight="800" fill="${isR ? RD.blue : isD ? RD.orange : d1 == null ? '#B0B8C4' : RD.ink}"`);
        if (isR) s += `<circle cx="${mx.toFixed(1)}" cy="${(TY + HH + RH * 0.5).toFixed(1)}" r="${Math.min(40, cw * 0.42).toFixed(1)}" fill="none" stroke="${RD.blue}" stroke-width="5"/>`;
        if (isD) s += `<line x1="${(mx - dfs * 0.32).toFixed(1)}" y1="${(TY + HH + RH * 0.84).toFixed(1)}" x2="${(mx + dfs * 0.32).toFixed(1)}" y2="${(TY + HH + RH * 0.84).toFixed(1)}" stroke="${RD.orange}" stroke-width="6"/>`;
        const a = x.ansDig[c.e], yy = TY + HH + RH * 1.72;
        if (c.e >= x.e) { if (a != null) { const changed = a !== (x.dig[c.e] != null ? x.dig[c.e] : 0) || isR; s += tx(mx, yy, a, ` text-anchor="middle" font-size="${dfs.toFixed(1)}" font-weight="800" fill="${changed ? RD.green : RD.ink}"${isR ? ' class="rd-new"' : ''}`); } }
        else { s += `<rect x="${(mx - cw * 0.36).toFixed(1)}" y="${(TY + HH + RH + 10).toFixed(1)}" width="${(cw * 0.72).toFixed(1)}" height="${RH - 20}" rx="6" fill="none" stroke="${RD.green}" stroke-width="4" stroke-dasharray="9 7"/>`;
          if (v.final) s += tx(mx, yy, '0', ` text-anchor="middle" font-size="${dfs.toFixed(1)}" font-weight="800" fill="${RD.green}" class="rd-zero"`); }
      });
    }
    /* the number line: the two ends, halfway, the number; on the last step the jump to the answer, green */
    const L0 = 70, R0 = 930, NY = 572, NX = val => L0 + (val - x.lo) / (x.hi - x.lo) * (R0 - L0);
    s += `<line x1="${L0 - 26}" y1="${NY}" x2="${R0 + 26}" y2="${NY}" stroke="${RD.ink}" stroke-width="5"/>`;
    for (let i = 0; i <= 10; i++) { const X = L0 + i * (R0 - L0) / 10, big = i % 5 === 0; s += `<line x1="${X}" y1="${NY - (big ? 18 : 10)}" x2="${X}" y2="${NY + (big ? 18 : 10)}" stroke="${RD.ink}" stroke-width="${big ? 5 : 3}"/>`; }
    const fin = !!v.final, ansHi = x.up, nX = NX(x.n);
    /* "halfway" keeps to the side the jump does not use, so the jump never crosses it */
    const hw = ('halfway ' + midSay(x)).length * 12.5, hx = ansHi ? Math.min((L0 + R0) / 2, nX - 24 - hw / 2) : Math.max((L0 + R0) / 2, nX + 24 + hw / 2);
    s += tx(+hx.toFixed(1), NY - 30, 'halfway ' + midSay(x), ` text-anchor="middle" font-size="24" fill="${RD.soft}"`);
    const endLab = (X, str, isAns) => fin && isAns ? tag(X, NY + 56, str, 'res', 36) : tx(X, NY + 62, str, ` text-anchor="middle" font-size="36" font-weight="800" fill="${RD.ink}"`);
    s += endLab(L0, x.loS, !ansHi) + endLab(R0, x.hiS, ansHi);
    if (fin) { const arc = hopArc(nX, ansHi ? R0 : L0, NY, RD.green, 6, 60, ' class="ps-hop rd-ans"'); s += arc.svg; }
    const aw = String(ansHi ? x.hiS : x.loS).length * 11 + 46, AX = ansHi ? R0 - aw : L0 + aw; if (fin) s += rdArrow(AX, NY + 56, x);
    const nearEnd = Math.min(Math.abs(nX - L0), Math.abs(nX - R0)) < 26 * Math.max(3, x.shown.length) * 0.62 || (fin && Math.abs(nX - (ansHi ? R0 : L0)) < aw + 26 + x.shown.length * 11);
    s += `<circle cx="${nX.toFixed(1)}" cy="${NY}" r="15" fill="${RD.ball}" stroke="#fff" stroke-width="3"/>` + tx(nX, NY + (nearEnd ? 104 : 62), x.shown, ` text-anchor="middle" font-size="34" font-weight="800" fill="${RD.orange}"`);
    return s + '</svg>';
  }
  function buildModel0(src) {
    const P = src.prompt || '', A = src.answer || '', S = src.steps.map(s => s.text + ' ' + (s.change || '')).join(' \n ');
    CUR_S = S;
    const low = (P + ' ' + A).toLowerCase(), all = (P + ' ' + A + ' ' + S);
    const allLow = all.toLowerCase();
    const type = src.type || '';
    const picM = () => ({ kind: 'pic', pic: src.pic, acts: picActs(src.pic, src.steps, A), deal: dealOf(src.pic, src.steps), ans: ansCore(A) });
    // rounding: mockup D on every rounding problem, whatever its source's own steps say (M14)
    { const rm = roundModel(src); if (rm) return rm; }
    // scripted: a number sequence from its first number; base-ten pieces counted one by one (Tim, 5 Dec, night)
    // 2D and 3D shapes: count the problem's own shape's edges, faces, vertices, sides or corners one per Next (M10; shapes3d.js)
    if (!src.example && window.AwsajShapes) { const shm = window.AwsajShapes.model(src); if (shm) return shm; }
    if (!src.example) { const keys = src.keys || [];
      const sq = seqOf(src, P, keys); if (sq) return sq;
      const pw = src.pvType && src.from === 'write' && PVLEAD.test(String((src.steps[0] || {}).text || '')) ? pvWrite(src, P, A) : null; if (pw && pw.none) return { kind: 'words', ans: ansCore(A), html: '' };   // the See it picture stays beside the words; "1 hundred = □ tens": 10 strips, never one ten rod
      const bt = b10Of(src, P, A, keys); if (bt) return bt;
      if (pw) return pw;   // also in place of the card's own empty boxes or circles: they never filled in, and "351 = 300 + 50 + □" was drawn as 300 + 50 = 350
      const sm = sumOf(src, P, keys); if (sm) return sm;
      const amm = amountModel(src, P, A); if (amm) return amm;
      const spm = splitModel(src, P, A); if (spm) return spm;
      const rcm = rcModel(src, P, keys); if (rcm) return rcm;
      const tm = tallyModel(src, P, keys); if (tm) return tm;
      const cm0 = cmpModel(src, P, A); if (cm0) return cm0; }
    // coordinates: a point on the plane (its pair in the answer, or the pair to plot): start at 0, hop across, hop up
    const plane = planeOf(src, P, A, S);
    if (plane) return plane;
    // clock
    const tm = /(\d{1,2}):(\d{2})/.exec(A) || /(\d{1,2}):(\d{2})/.exec(S);
    if (src.kind === 'time' || (tm && /clock|time|o'clock|half past|quarter/.test(allLow)) || /o'clock|half past|quarter (past|to)/.test(low)) {
      let h = null, mi = null;
      if (tm) { h = +tm[1]; mi = +tm[2]; }
      else { const w = /(\d{1,2})\s*o'clock/.exec(allLow), hp = /half past (\d{1,2})/.exec(allLow), qp = /quarter past (\d{1,2})/.exec(allLow), qt = /quarter to (\d{1,2})/.exec(allLow);
        if (w) { h = +w[1]; mi = 0; } else if (hp) { h = +hp[1]; mi = 30; } else if (qp) { h = +qp[1]; mi = 15; } else if (qt) { h = (+qt[1] + 11) % 12 || 12; mi = 45; } }
      if (h != null) return { kind: 'clock', h: h % 12 || 12, m: mi };
    }
    // coins: several amounts with a money unit
    const cm = [...P.matchAll(/(\d+)\s*(?:dh|dirhams?|fils|¢|cents?|p\b)/gi)].map(x => +x[1]);
    if ((src.kind === 'money' || /\bcoins?\b|count the money|how much money|notes and coins/.test(low)) && cm.length >= 2 && !/spend|spends|spent|gets|change/.test(low)) return { kind: 'coins', coins: cm, unit: (/(dh|dirham|fils|¢|cent|p\b)/i.exec(P) || ['', ''])[1] };
    // fractions
    const fr = /(\d+)\s*\/\s*(\d+)/.exec(P) || /(\d+)\s*\/\s*(\d+)/.exec(A);
    const ofm = /(?:of|×)\s*(\d+)/.exec(P);
    const fword = /\b(half|halves|third|quarter|fourth|fifth|sixth|eighth|tenth)s?\b/.exec(low);
    if (/^fractions_(of_amount|whole)$/.test(type) || (fr && +fr[2] <= 12 && +fr[2] > 0 && !/\d\s*\/\s*\d+\s*=\s*\d/.test(normOps(P).replace(/\s/g, ' ')) && /fraction|shade|of|part|whole|\/|equal/.test(low)) || (fword && /shade|part|whole|of \d/.test(low))) {
      let n = fr ? +fr[1] : 1, d = fr ? +fr[2] : ({ half: 2, halves: 2, third: 3, quarter: 4, fourth: 4, fifth: 5, sixth: 6, eighth: 8, tenth: 10 })[fword && fword[1]] || 2;
      const fr2 = fr ? new RegExp('(\\d+)\\s*\\/\\s*' + d + '\\D[^]*?(\\d+)\\s*\\/\\s*' + d).exec(P) : null;
      if (d <= 12 && n <= d * 3) {
        const of = ofm && /\bof\b/.test(low) ? +ofm[1] : null;
        return { kind: 'bar', n, d, of: of && of % d === 0 ? of : null, add: fr2 && /\+/.test(P) ? +fr2[2] : null, ans: nums(A)[0] };
      }
    }
    // equations: from the problem, then the steps, then the answer
    const fromP = equations(P).map(solve).filter(Boolean), fromS = equations(S).map(solve).filter(Boolean), fromA = equations(A).map(solve).filter(Boolean);
    const exP = expressions(P).map(solve).filter(Boolean);
    // steps that work column by column ("Ones: 5 + 7 = 12") are not the whole problem
    const colSteps = src.steps.some(s => /^(ones|tens|hundreds|thousands)\b|column/i.test(s.text));
    const fromSw = colSteps ? [] : fromS;
    let eqs = fromP.length ? fromP : exP.length ? exP : fromA.length ? fromA : fromSw;
    // equal groups added (4 + 4 + 4, Tim 5 Dec): one number line from 0, one hop per group (+4, +4, +4), the running total
    // at each landing, then the answer; never Part 1 / Part 2 with "carry down", never a hop split through a ten
    const rg = src.pic && /perimeter|sides?\b/.test(low) ? null : repeatedAdd(P);   // a shape's sides: its own picture
    if (rg) return { kind: 'parts', parts: [{ vis: 'hops', start: 0, hops: Array.from({ length: rg.k }, (_, i) => ({ from: i * rg.n, to: (i + 1) * rg.n, size: rg.n })), ans: rg.n * rg.k, end: rg.n * rg.k, op: '+', groups: true }] };
    // two independent sides then a sign: Part 1 the left, Part 2 the right, then Check
    const signAns = /[<>=]/.exec(A + ' ' + (src.steps.length ? src.steps[src.steps.length - 1].text + ' ' + src.steps[src.steps.length - 1].change : ''));
    if (/write <, > or =|<, > or =|compare/i.test(P) && fromS.length >= 2 && !fromP.length) {
      const [l, r] = fromS; return { kind: 'parts', parts: [partOf(l, type, colSteps), partOf(r, type, colSteps)], check: { a: l.r, b: r.r, sign: l.r > r.r ? '>' : l.r < r.r ? '<' : '=' } };
    }
    // a chain: a op b op c, or two equations where the second starts from the first's result
    const three = eqs.find(e => e.op2) || fromSw.find(e => e.op2);
    if (three && three.op === three.op2 && (three.op === '+' || three.op === '-') && [three.a, three.b, three.c].every(Number.isInteger) && !nums(S).some(x => near(x, three.r1))) {
      // one line, two jumps (300 + 90 + 2: +90 then +2) when the steps never stop at the middle result
      const p1 = hopsPart({ a: three.a, op: three.op, b: three.b, r: three.r1 }), p2 = hopsPart({ a: three.r1, op: three.op2, b: three.c, r: three.r });
      return { kind: 'parts', parts: [{ vis: 'hops', start: three.a, hops: p1.hops.concat(p2.hops), ans: three.r, end: three.r, op: three.op, eq: three }] };
    }
    if (three) return { kind: 'parts', parts: [partOf({ a: three.a, op: three.op, b: three.b, r: three.r1 }, type, colSteps), partOf({ a: three.r1, op: three.op2, b: three.c, r: three.r }, type, colSteps)] };
    // the steps split the problem's own jump (25 + 7: 25 + 5 = 30, 30 + 2 = 32): one line with the steps' jumps
    if (eqs[0] && !eqs[0].op2 && (eqs[0].op === '+' || eqs[0].op === '-') && fromSw.length >= 2 && eqs !== fromSw) {
      const e = eqs[0], ch = []; let x = e.blank === 'a' ? null : e.a;
      for (const f of fromSw) { if (x != null && near(f.a, x) && f.op === e.op) { ch.push({ from: x, to: f.r, size: f.b }); x = f.r; } }
      if (ch.length >= 2 && near(x, e.r) && Number.isInteger(e.a) && Number.isInteger(e.r) && Math.max(e.a, e.r) < 1000)
        return { kind: 'parts', parts: [{ vis: 'hops', start: e.a, hops: ch, ans: e.r, end: e.r, op: e.op, eq: e }] };
    }
    if (fromSw.length >= 2 && ((!fromP.length && !exP.length) || (fromP.length === 1 && near(fromSw[0].a, fromP[0].a) && near(fromSw[0].b, fromP[0].b) && fromSw[0].op === fromP[0].op))) { const e1 = fromSw[0], e2 = fromSw.find((e, i) => i > 0 && (near(e.a, e1.r) || near(e.b, e1.r)) && !near(e.r, e1.r) && !near(e.r, e1.a) && !near(e.r, e1.b));   // not the inverse check (335 + 185 = 520)
      if (e2) return { kind: 'parts', parts: [partOf(e1, type, colSteps), partOf(near(e2.a, e1.r) ? e2 : { a: e1.r, op: e2.op, b: e2.a, r: e2.r }, type, colSteps)] }; }
    // one equation with no picture of its own (boxes): the card's picture when it has one (a scale, a number line, loops)
    if (eqs.length) { const an = src.from === 'write' ? nums(ansCore(src.answer))[0] : null, e = (eqs[0].op === '÷' || eqs[0].op === '/') && an != null && !near(eqs[0].r, an) ? eqs.concat(fromS).find(x => !x.op2 && x.op === eqs[0].op && near(x.r, an)) || eqs[0] : eqs[0]; const p = partOf(e, type, colSteps); if (p && (p.vis === 'eq' || p.vis === 'groups') && src.pic && !(SKIPN && sumPic(src.pic))) return picM(); if (p) return { kind: 'parts', parts: [p] }; }
    // more / less than
    const ml = /(\d[\d,]*)\s+(more|less|fewer)\s+than\s+(\d[\d,]*)/i.exec(P) || /(\d[\d,]*)\s+(more|less|fewer)\s+than\s+(\d[\d,]*)/i.exec(S);
    if (ml) { const d = nv(ml[1]), s0 = nv(ml[3]), op = /more/i.test(ml[2]) ? '+' : '-'; return { kind: 'parts', parts: [partOf({ a: s0, op, b: d, r: calc(s0, op, d) }, type, colSteps)] }; }
    // a problem with a number below 0 keeps every minus sign ("Count on in 6s": the 6 is the jump, not one of the numbers)
    const signed = snums(P).some(x => x < 0), pn = signed ? snums(P.replace(/\b(?:in|by) \d+s\b/g, '')) : nums(P), an = signed ? snums(A) : nums(A);
    // a counting sequence: equal jumps between the numbers shown
    if (pn.length >= 3) { const d = pn[1] - pn[0];
      if (signed && an.length === 1 && near(an[0], pn[pn.length - 1] + d)) pn.push(an[0]);   // the last jump lands on the answer, on its own step
      if (d && pn.every((x, i) => !i || near(x - pn[i - 1], d)) && Math.abs(d) <= 1000 && pn.length <= 12)
      return { kind: 'parts', parts: [{ vis: 'hops', start: pn[0], hops: pn.slice(1).map((x, i) => ({ from: pn[i], to: x, size: d })), ans: pn[pn.length - 1] + d, seq: true, signed, op: d > 0 ? '+' : '-' }] }; }
    // compare / order: the numbers in a place-value chart
    const ints = arr => [...new Set(arr.filter(x => Number.isInteger(x) && x < 1e6))];
    let cmpNums = ints(pn).filter(x => x >= 10); if (cmpNums.length < 2) cmpNums = ints(nums(A + ' ' + S)).filter(x => x >= 10).slice(0, 4);
    if (!signed && /compare|greater|less|smallest|greatest|largest|order|<|>/.test(low) && cmpNums.length >= 2 && cmpNums.length <= 4 && cmpNums.every(x => x >= 10))
      return { kind: 'pv', list: cmpNums, ans: A, sign: signAns ? signAns[0] : null };
    // place value: one number (tens and ones, partition, digit value, write the number)
    if (!signed && /tens|ones|hundreds|thousands|digit|value|(?:partition|break (?:it |them )?apart)|write the number|place/.test(allLow)) {
      if (src.from === 'write') { const w = pvWrite(src, P, A); if (w && (src.pvType || !w.none)) return w.none ? { kind: 'words', ans: ansCore(A), html: '' } : w; }
      const n = ints(an.length ? an : pn).concat(ints(nums(S))).find(x => x >= 10 && x < 1e6);
      if (n != null) return { kind: 'pv', list: [n], ans: A, blocks: n < 1000, hide: !pn.some(x => near(x, n)) };
    }
    // the problem's own choices (no picture of its own): cross out, then circle
    // (not when every written step names its own picture: those pictures show, step by step)
    const kept = src.write && Array.isArray(src.write.keep) && src.write.keep.length === src.steps.length;
    if (!src.pic && !src.example && !kept) { const chm = choiceModel(src, P, A); if (chm) return chm; }
    // counting objects
    const last = src.steps.length ? nums(src.steps[src.steps.length - 1].text + ' ' + src.steps[src.steps.length - 1].change) : [];
    const cnt = an[0] != null ? an[0] : last[last.length - 1];
    if (/how many|count/.test(low) && cnt != null && Number.isInteger(cnt) && cnt > 0 && cnt <= 40) return src.pic ? picM() : { kind: 'count', n: cnt };
    // a problem about its own picture: the steps play on the card's picture
    if (src.pic) return picM();
    // otherwise: the problem's numbers as boxes, each lit when its step uses it
    const chips = ints(pn.length ? pn : nums(S)).slice(0, 8);
    return { kind: 'chips', signed, list: chips, ans: A || (last.length ? fmt(last[last.length - 1]) : '') };
  }
  // a coordinate pair "(3, 2)" (or "(−3, 2)") with plane words: the point, its name, the plane's range (from the card's own
  // grid when it has one: src.grid {x: [lo, hi], y: [lo, hi]})
  const PAIR_RE = /\(\s*([-−]?\d+)\s*,\s*([-−]?\d+)\s*\)/;
  function planeOf(src, P, A, S) {
    const all = P + ' ' + A + ' ' + S;
    // "Draw 1 line down the middle" and "1 line across" are lines to draw, not moves on a plane
    const moves = /\bacross\b/i.test(S) && /\b(up|down)\b/i.test(S) && !/\blines? (across|up and down|down)( through)? the middle/i.test(S);
    if (!/coordinates?|ordered pair|\bplot\b|\bpoint\b|x[- ]axis|\borigin\b/i.test(all) && !moves) return null;
    const lastS = src.steps.length ? src.steps[src.steps.length - 1] : null;
    let m = PAIR_RE.exec(A) || (/\b(plot|mark|put|draw)\b/i.test(P) && PAIR_RE.exec(P)) || (lastS && PAIR_RE.exec(lastS.text + ' ' + lastS.change));
    // no pair written: the steps' one move across and one move up ("Go across 7." "Go up 2.")
    if (!m && moves) { const ax = [...S.matchAll(/\bacross\b\D{0,3}?([-−]?\d+)\b|([-−]?\d+)\s+across\b/gi)], up = [...S.matchAll(/\b(?:up|down)\b\D{0,3}?([-−]?\d+)\b|([-−]?\d+)\s+(?:up|down)\b/gi)];
      if (ax.length === 1 && up.length === 1) { const sg = /\bdown\b/i.test(up[0][0]) && !/[-−]/.test(up[0][0]) ? '-' : ''; m = [null, ax[0][1] || ax[0][2], sg + (up[0][1] || up[0][2])]; } }
    if (!m) return null;
    const n = v => +String(v).replace('−', '-').replace('--', '-'), x = n(m[1]), y = n(m[2]);
    if (Math.abs(x) > 20 || Math.abs(y) > 20) return null;
    const nm = /\bpoint\s+([A-Z])\b/.exec(P) || /\bcoordinates of\s+([A-Z])\b/.exec(P) || /\b([A-Z])\s*\(\s*[-−]?\d/.exec(A);
    const g = src.grid || {}, rng = (r, v) => { let lo = Math.min(0, v, r ? r[0] : 0), hi = Math.max(v, r ? r[1] : 0, 1);
      if (!r) { hi = Math.max(hi, v + 1, 5); if (lo < 0) lo = Math.min(lo, v - 1); } return [lo, hi]; };
    return { kind: 'plane', x, y, name: nm ? nm[1] : '', xr: rng(g.x, x), yr: rng(g.y, y) };
  }
  // the card's own grid: its x labels (blue) and y labels (red)
  function gridOf(el) {
    const sv = el && el.querySelector('svg'); if (!sv) return null;
    const xs = [], ys = [];
    sv.querySelectorAll('text').forEach(t => { const v = t.textContent.trim().replace('−', '-'); if (!/^-?\d+$/.test(v)) return;
      const f = (t.getAttribute('fill') || '').toLowerCase();
      if (/^#(2f6fd0|1565c0|1f5fa8|1e6fd9)$/.test(f)) xs.push(+v); else if (/^#(d62828|d32f2f|c0392b|c62828)$/.test(f)) ys.push(+v); });
    if (xs.length < 2 || ys.length < 2) return null;
    return { x: [Math.min(0, ...xs), Math.max(...xs)], y: [Math.min(0, ...ys), Math.max(...ys)] };
  }
  /* ---------------------------------------------------------------- equal parts? (Tim, 5 Dec: "Are the parts the same size?")
     The card's own shape (a bar or a rectangle cut by lines, a circle cut through its centre) drawn big in the middle. The
     steps: number each part; light the small part, then the big part; put them side by side with a big ≠ (or every part side by
     side with =); then the answer. A fraction named in the question ("Does this show a quarter?") also needs the right count. */
  function splitOf(box) {
    const sv = box && box.querySelector('svg'); if (!sv || sv.querySelector('[transform], text, image, use, g g')) return null;
    const vb = sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width) return null;
    const A = (e, k) => parseFloat(e.getAttribute(k) || '0');
    const shapes = [...sv.querySelectorAll('rect, circle, ellipse, polygon, path, polyline')], lines = [...sv.querySelectorAll('line')];
    // cells drawn one by one (rects side by side that tile a bar or a grid, some shaded)
    if (!lines.length && shapes.length >= 2 && shapes.length <= 12 && shapes.every(e => /^(rect|polygon)$/.test(e.tagName.toLowerCase()))) {
      const cells = shapes.map(e => { const fill = e.getAttribute('fill') || '#fff';
        if (e.tagName.toLowerCase() === 'polygon') {
          const n = (e.getAttribute('points') || '').trim().split(/[\s,]+/).map(Number), P = []; for (let i = 0; i + 1 < n.length; i += 2) P.push([n[i], n[i + 1]]);
          let ar = 0; P.forEach(([x1, y1], i) => { const [x2, y2] = P[(i + 1) % P.length]; ar += x1 * y2 - x2 * y1; });
          const xs = P.map(q => q[0]), ys = P.map(q => q[1]), x = Math.min(...xs), y = Math.min(...ys), w = Math.max(...xs) - x, h = Math.max(...ys) - y;
          return { x, y, w, h, poly: true, area: Math.abs(ar) / 2, cx: xs.reduce((a, b) => a + b, 0) / P.length, cy: ys.reduce((a, b) => a + b, 0) / P.length, bx: x, by: y, bw: w, bh: h, d: 'M' + P.map(q => q.join(',')).join('L') + 'Z', fill };
        }
        const x = A(e, 'x'), y = A(e, 'y'), w = A(e, 'width'), h = A(e, 'height');
        return { x, y, w, h, area: w * h, cx: x + w / 2, cy: y + h / 2, bx: x, by: y, bw: w, bh: h, d: `M${x},${y}h${w}v${h}h${-w}Z`, fill }; });
      const x0 = Math.min(...cells.map(c => c.x)), y0 = Math.min(...cells.map(c => c.y)), x1 = Math.max(...cells.map(c => c.x + c.w)), y1 = Math.max(...cells.map(c => c.y + c.h));
      const tot = cells.reduce((a, c) => a + c.area, 0), t2 = Math.max(x1 - x0, y1 - y0) * 0.02;
      if (Math.abs(tot - (x1 - x0) * (y1 - y0)) > (x1 - x0) * (y1 - y0) * 0.03) return null;
      for (let i = 0; i < cells.length; i++) for (let j = i + 1; j < cells.length; j++) { const a = cells[i], b = cells[j]; if (a.poly || b.poly) continue;
        if (Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) > t2 && Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) > t2) return null; }
      cells.sort((a, b) => Math.abs(a.y - b.y) > t2 ? a.y - b.y : a.x - b.x);
      const kind = cells.some(c => c.poly) ? 'grid' : cells.every(c => Math.abs(c.y - y0) < t2 && Math.abs(c.h - (y1 - y0)) < t2) ? 'cols' : cells.every(c => Math.abs(c.x - x0) < t2 && Math.abs(c.w - (x1 - x0)) < t2) ? 'rows' : 'grid';
      const f0 = cells.map(c => c.fill).sort((a, b) => cells.filter(c => c.fill === b).length - cells.filter(c => c.fill === a).length)[0];
      return { cells, kind, out: { x: x0, y: y0, w: x1 - x0, h: y1 - y0, d: `M${x0},${y0}h${x1 - x0}v${y1 - y0}h${x0 - x1}Z` }, fill: f0 === 'none' ? '#fff' : f0, stroke: shapes[0].getAttribute('stroke') || '#222' };
    }
    if (shapes.length !== 1 || !lines.length || lines.length > 11) return null;
    const sh = shapes[0], tg = sh.tagName.toLowerCase(), tol = Math.max(vb.width, vb.height) * 0.025;
    const fill = sh.getAttribute('fill') || '#fff', stroke = sh.getAttribute('stroke') || '#222';
    let cells = [], kind, out;
    if (tg === 'rect') {
      const x = A(sh, 'x'), y = A(sh, 'y'), w = A(sh, 'width'), h = A(sh, 'height'), xs = [], ys = [];
      for (const l of lines) {
        const x1 = A(l, 'x1'), y1 = A(l, 'y1'), x2 = A(l, 'x2'), y2 = A(l, 'y2');
        if (Math.abs(x1 - x2) < 0.5 && Math.abs(Math.min(y1, y2) - y) < tol && Math.abs(Math.max(y1, y2) - y - h) < tol && x1 > x + tol && x1 < x + w - tol) xs.push(x1);
        else if (Math.abs(y1 - y2) < 0.5 && Math.abs(Math.min(x1, x2) - x) < tol && Math.abs(Math.max(x1, x2) - x - w) < tol && y1 > y + tol && y1 < y + h - tol) ys.push(y1);
        else return null;
      }
      const X = [x, ...xs.sort((a, b) => a - b), x + w], Y = [y, ...ys.sort((a, b) => a - b), y + h];
      for (let j = 0; j + 1 < Y.length; j++) for (let i = 0; i + 1 < X.length; i++) {
        const c = { x: X[i], y: Y[j], w: X[i + 1] - X[i], h: Y[j + 1] - Y[j] };
        cells.push(Object.assign(c, { area: c.w * c.h, cx: c.x + c.w / 2, cy: c.y + c.h / 2, bx: c.x, by: c.y, bw: c.w, bh: c.h, d: `M${c.x},${c.y}h${c.w}v${c.h}h${-c.w}Z` }));
      }
      kind = ys.length ? (xs.length ? 'grid' : 'rows') : 'cols'; out = { x, y, w, h, d: `M${x},${y}h${w}v${h}h${-w}Z` };
    } else if (tg === 'circle') {
      const cx = A(sh, 'cx'), cy = A(sh, 'cy'), r = A(sh, 'r'), ang = [];
      const at = (px, py) => Math.atan2(py - cy, px - cx);
      for (const l of lines) {
        const x1 = A(l, 'x1'), y1 = A(l, 'y1'), x2 = A(l, 'x2'), y2 = A(l, 'y2');
        const d1 = Math.hypot(x1 - cx, y1 - cy), d2 = Math.hypot(x2 - cx, y2 - cy);
        if (d1 < tol && Math.abs(d2 - r) < tol) ang.push(at(x2, y2));
        else if (d2 < tol && Math.abs(d1 - r) < tol) ang.push(at(x1, y1));
        else if (Math.abs(d1 - r) < tol && Math.abs(d2 - r) < tol && Math.abs((x2 - x1) * (cy - y1) - (y2 - y1) * (cx - x1)) / Math.hypot(x2 - x1, y2 - y1) < tol) ang.push(at(x1, y1), at(x2, y2));
        else return null;
      }
      const u = [...new Set(ang.map(a => Math.round(((a + 2 * Math.PI) % (2 * Math.PI)) * 1000) / 1000))].sort((a, b) => a - b);
      if (u.length < 2) return null;
      u.forEach((a0, i) => {
        const a1 = i + 1 < u.length ? u[i + 1] : u[0] + 2 * Math.PI, m = (a0 + a1) / 2, P = a => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
        const [px0, py0] = P(a0), [px1, py1] = P(a1), big = a1 - a0 > Math.PI ? 1 : 0;
        cells.push({ area: r * r * (a1 - a0) / 2, cx: cx + r * 0.55 * Math.cos(m), cy: cy + r * 0.55 * Math.sin(m), bx: cx - r, by: cy - r, bw: 2 * r, bh: 2 * r,
          d: `M${cx},${cy}L${px0.toFixed(2)},${py0.toFixed(2)}A${r},${r} 0 ${big} 1 ${px1.toFixed(2)},${py1.toFixed(2)}Z` });
      });
      kind = 'circle'; out = { x: cx - r, y: cy - r, w: 2 * r, h: 2 * r, d: `M${cx - r},${cy}a${r},${r} 0 1 0 ${2 * r},0a${r},${r} 0 1 0 ${-2 * r},0Z` };
    } else return null;
    if (cells.length < 2 || cells.length > 12) return null;
    return { cells, kind, out, fill: fill === 'none' ? '#fff' : fill, stroke };
  }
  /* ---------------------------------------------------------------- rows and columns of squares (Tim, 5 Dec: "Draw the lines
     across to make 4 rows. Count the squares."): on the card's own rectangle, each line to draw appears one per Next (gold), then
     the rows are counted, then one row, then every square is numbered with the running total, one row per Next; then the answer. */
  function rcOf(box) {
    const sv = box && box.querySelector('svg'); if (!sv || sv.querySelector('[transform], text, image, use, circle, polygon, path')) return null;
    const vb = sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width) return null;
    const rects = [...sv.querySelectorAll('rect')], lines = [...sv.querySelectorAll('line')]; if (rects.length !== 1) return null;
    const A = (e, k) => parseFloat(e.getAttribute(k) || '0'), R = rects[0], x = A(R, 'x'), y = A(R, 'y'), w = A(R, 'width'), h = A(R, 'height');
    const tol = Math.max(w, h) * 0.02, xs = [], ys = [], tx = [], ty = [];
    for (const l of lines) {
      const x1 = A(l, 'x1'), y1 = A(l, 'y1'), x2 = A(l, 'x2'), y2 = A(l, 'y2'), lo = Math.min, hi = Math.max;
      if (Math.abs(x1 - x2) < 0.5) {                      // up and down: a column line, or a tick mark at the top / bottom edge
        if (Math.abs(lo(y1, y2) - y) < tol && Math.abs(hi(y1, y2) - y - h) < tol) xs.push(x1);
        else if (Math.abs(lo(y1, y2) - y) < tol || Math.abs(hi(y1, y2) - y - h) < tol) { if (!tx.some(v => Math.abs(v - x1) < 0.5)) tx.push(x1); }
        else return null;
      } else if (Math.abs(y1 - y2) < 0.5) {               // across: a row line, or a tick mark at the left / right edge
        if (Math.abs(lo(x1, x2) - x) < tol && Math.abs(hi(x1, x2) - x - w) < tol) ys.push(y1);
        else if (Math.abs(lo(x1, x2) - x) < tol || Math.abs(hi(x1, x2) - x - w) < tol) { if (!ty.some(v => Math.abs(v - y1) < 0.5)) ty.push(y1); }
        else return null;
      } else return null;
    }
    const X = [x, ...xs, ...tx, x + w].sort((a, b) => a - b), Y = [y, ...ys, ...ty, y + h].sort((a, b) => a - b);
    const nr = Y.length - 1, nc = X.length - 1; if (nr * nc < 2 || nr > 10 || nc > 10) return null;
    return { x, y, w, h, X, Y, nr, nc, xs, ys, tx: tx.sort((a, b) => a - b), ty: ty.sort((a, b) => a - b), fill: R.getAttribute('fill') || '#fff', stroke: R.getAttribute('stroke') || '#222' };
  }
  function rcModel(src, P, keys) {
    const g = src.rc; if (!g) return null;
    const low = P.toLowerCase(); if (!/\brows?\b|\bcolumns?\b|squares|tiles/.test(low) || /\bright\b|\bwrong\b|\bsays\b|perimeter/.test(low)) return null;
    const N = g.nr * g.nc, K = keys.map(k => +String(k).replace(/,/g, ''));
    if (!K.length || !K.every(Number.isFinite) || !K.includes(N)) return null;
    // which box holds what: the rows, the squares in a row (or the columns), the total (in the order the problem asks)
    const used = new Set(), boxOf = v => { const i = K.findIndex((k, j) => k === v && !used.has(j)); if (i >= 0) used.add(i); return i; };
    const tB = boxOf(N), rB = /\brows?\b/.test(low) ? boxOf(g.nr) : -1, cB = /in (each|one) row|columns?/.test(low) ? boxOf(g.nc) : -1;
    const script = [], views = [], drawn = { x: [], y: [] }, nums = {};
    const view = o => Object.assign({ drawn: { x: drawn.x.slice(), y: drawn.y.slice() }, nums: Object.assign({}, nums) }, o);
    const step = (o, v) => { script.push(o); views.push(view(v)); };
    // the lines to draw, one per Next
    g.ty.forEach((yy, i) => { drawn.y.push(yy); step({ text: `Draw line ${i + 1} across.`, say: `Draw line ${i + 1} across, from mark to mark.${i === g.ty.length - 1 ? ` Now there are ${g.nr} rows.` : ''}`, ask: i ? '' : 'Where does the line go?', lit: [] }, { now: { y: yy } }); });
    g.tx.forEach((xx, i) => { drawn.x.push(xx); step({ text: `Draw line ${i + 1} down.`, say: `Draw line ${i + 1} down, from mark to mark.${i === g.tx.length - 1 ? ` Now there are ${g.nc} columns.` : ''}`, ask: i ? '' : 'Where does the line go?', lit: [] }, { now: { x: xx } }); });
    // count the rows, then one row
    if (rB >= 0 || g.nr > 1) step({ text: `Count the rows: ${g.nr}.`, say: `Count the rows: ${Array.from({ length: g.nr }, (_, i) => i + 1).join(', ')}. ${g.nr} rows.`, ask: 'How many rows?', fill: rB >= 0 ? [rB] : null, lit: [g.nr] }, { rows: true });
    step({ text: `Count one row: ${g.nc} squares.`, say: `Count the squares in one row: ${Array.from({ length: g.nc }, (_, i) => i + 1).join(', ')}. ${g.nc} in each row.`, ask: 'How many squares in one row?', fill: cB >= 0 ? [cB] : null, lit: [g.nc] }, { rows: true, row: 0, one: true });
    // every square numbered, one row per Next (the running total at the end of the row)
    for (let r = 0; r < g.nr; r++) {
      for (let c = 0; c < g.nc; c++) nums[r * g.nc + c] = r * g.nc + c + 1;
      const run = (r + 1) * g.nc, last = r === g.nr - 1;
      step({ text: r ? `Row ${r + 1}: count on to ${run}.` : `Count all the squares. Row 1: ${run}.`,
        say: r ? `Row ${r + 1}: we count on to ${run}.` : `Now count every square. Row 1: ${Array.from({ length: g.nc }, (_, c) => c + 1).join(', ')}.`, ask: r === 1 ? 'What number will the next row end on?' : '', lit: [run] }, { rows: true, row: r, final: false });
    }
    views[views.length - 1].final = true;
    script[script.length - 1] = Object.assign({}, script[script.length - 1], { text: script[script.length - 1].text + ` ${N} squares.`, say: script[script.length - 1].say + ` There are ${N} squares.`, fill: [tB] });
    return { kind: 'grid', vis: 'rcgrid', g, views, script, ans: String(N) };
  }
  function drawRC(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)], g = p.g;
    const k = Math.min(760 / g.w, 420 / g.h), W = g.w * k, H = g.h * k, L = 70, sx = x => L + (x - g.x) * k, sy = y => (y - g.y) * k;
    let s = `<rect x="${L}" y="0" width="${W.toFixed(1)}" height="${H.toFixed(1)}" fill="${g.fill}" stroke="${g.stroke}" stroke-width="4"/>`;
    // the row being counted: tinted
    if (v.row != null) s += `<rect x="${L}" y="${sy(g.Y[v.row]).toFixed(1)}" width="${W.toFixed(1)}" height="${(sy(g.Y[v.row + 1]) - sy(g.Y[v.row])).toFixed(1)}" fill="${C.nowFill}" stroke="${C.now}" stroke-width="5" class="ps-now"/>`;
    g.ys.forEach(yy => { s += `<line x1="${L}" y1="${sy(yy)}" x2="${L + W}" y2="${sy(yy)}" stroke="${g.stroke}" stroke-width="3"/>`; });
    g.xs.forEach(xx => { s += `<line x1="${sx(xx)}" y1="0" x2="${sx(xx)}" y2="${H}" stroke="${g.stroke}" stroke-width="3"/>`; });
    // the marks to draw from, then the lines drawn so far (gold, the one drawn now thicker)
    g.ty.forEach(yy => { s += `<line x1="${L}" y1="${sy(yy)}" x2="${L + 14}" y2="${sy(yy)}" stroke="${g.stroke}" stroke-width="3"/><line x1="${L + W - 14}" y1="${sy(yy)}" x2="${L + W}" y2="${sy(yy)}" stroke="${g.stroke}" stroke-width="3"/>`; });
    g.tx.forEach(xx => { s += `<line x1="${sx(xx)}" y1="0" x2="${sx(xx)}" y2="14" stroke="${g.stroke}" stroke-width="3"/><line x1="${sx(xx)}" y1="${H - 14}" x2="${sx(xx)}" y2="${H}" stroke="${g.stroke}" stroke-width="3"/>`; });
    v.drawn.y.forEach(yy => { const now = v.now && v.now.y === yy; s += `<line x1="${L}" y1="${sy(yy)}" x2="${L + W}" y2="${sy(yy)}" stroke="${now ? C.now : '#8A6A00'}" stroke-width="${now ? 8 : 5}" stroke-linecap="round"${now ? ' class="ps-now"' : ''}/>`; });
    v.drawn.x.forEach(xx => { const now = v.now && v.now.x === xx; s += `<line x1="${sx(xx)}" y1="0" x2="${sx(xx)}" y2="${H}" stroke="${now ? C.now : '#8A6A00'}" stroke-width="${now ? 8 : 5}" stroke-linecap="round"${now ? ' class="ps-now"' : ''}/>`; });
    // the row numbers on the left
    if (v.rows) for (let r = 0; r < g.nr; r++) { const yc = (sy(g.Y[r]) + sy(g.Y[r + 1])) / 2; s += tag(L / 2 - 4, yc + 12, String(r + 1), v.row === r && !Object.keys(v.nums).length ? 'now' : 'done', 30); }
    // one row: its squares numbered 1, 2, 3 ...; all the squares: the running count, the row's last number boxed
    const cw = Math.min(...g.X.slice(1).map((x, i) => x - g.X[i])) * k, chh = Math.min(...g.Y.slice(1).map((y, i) => y - g.Y[i])) * k, fs = Math.max(20, Math.min(44, Math.min(cw, chh) * 0.42));
    if (v.one) for (let c = 0; c < g.nc; c++) { const xc = (sx(g.X[c]) + sx(g.X[c + 1])) / 2, yc = (sy(g.Y[0]) + sy(g.Y[1])) / 2; s += T(xc, yc + fs * 0.36, String(c + 1), ` text-anchor="middle" font-size="${fs.toFixed(0)}" font-weight="700" fill="${C.nowText}"`); }
    Object.keys(v.nums).forEach(i => { const r = Math.floor(i / g.nc), c = i % g.nc, n = v.nums[i], xc = (sx(g.X[c]) + sx(g.X[c + 1])) / 2, yc = (sy(g.Y[r]) + sy(g.Y[r + 1])) / 2;
      const endRow = c === g.nc - 1, role = v.final && n === g.nr * g.nc ? 'res' : endRow && r === v.row ? 'now' : 'done';
      s += endRow ? tag(xc, yc + fs * 0.36, String(n), role, fs) : T(xc, yc + fs * 0.36, String(n), ` text-anchor="middle" font-size="${fs.toFixed(0)}" font-weight="700" fill="${r === v.row ? C.nowText : C.done}"`); });
    return `<svg class="ps-svg ps-rc" viewBox="-10 -14 ${(L + W + 24).toFixed(1)} ${(H + 28).toFixed(1)}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="rows and columns of squares" font-family="Lexend, Andika, sans-serif">${s}</svg>`;
  }
  /* ---------------------------------------------------------------- tally marks (Tim, 5 Dec: "How many tally marks?"): the
     card's own marks, big; each gate of 5 ringed with the running total; then the single marks counted on one by one; the answer */
  function tallyOf(box) {
    const sv = box && box.querySelector('svg'); if (!sv || sv.querySelector('[transform], rect, circle, polygon, path, text, image, use')) return null;
    const A = (e, k) => parseFloat(e.getAttribute(k) || '0');
    const L = [...sv.querySelectorAll('line')].map(l => ({ x1: A(l, 'x1'), y1: A(l, 'y1'), x2: A(l, 'x2'), y2: A(l, 'y2') }));
    const marks = L.filter(l => Math.abs(l.x1 - l.x2) < 0.5 && Math.abs(l.y1 - l.y2) > 10), slash = L.filter(l => Math.abs(l.x1 - l.x2) >= 0.5 && Math.abs(l.y1 - l.y2) >= 0.5);
    if (!marks.length || marks.length + slash.length !== L.length || marks.length > 60) return null;
    marks.sort((a, b) => a.x1 - b.x1);
    const gates = slash.map(g => { const lo = Math.min(g.x1, g.x2), hi = Math.max(g.x1, g.x2); return { g, m: marks.filter(m => m.x1 >= lo - 1 && m.x1 <= hi + 1) }; });
    if (gates.some(t => t.m.length !== 4)) return null;
    const inG = new Set([].concat(...gates.map(t => t.m))), singles = marks.filter(m => !inG.has(m));
    gates.sort((a, b) => a.m[0].x1 - b.m[0].x1);
    const ys = L.map(l => [l.y1, l.y2]).flat(), xs = L.map(l => [l.x1, l.x2]).flat();
    return { gates, singles, n: gates.length * 5 + singles.length, x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys), sw: +(sv.querySelector('line').getAttribute('stroke-width') || 3) };
  }
  function tallyModel(src, P, keys) {
    const t = src.tally; if (!t || !/tally/i.test(P)) return null;
    const K = keys.map(k => +String(k).replace(/,/g, '')); if (K.length !== 1 || K[0] !== t.n) return null;
    const script = [], views = [];
    t.gates.forEach((g, i) => { const run = (i + 1) * 5;
      script.push(i ? { text: `Another gate: ${run}.`, say: `Another gate of 5. We count on: ${run}.`, lit: [run] } : { text: 'A gate is 5.', say: 'Look at the gate: 4 marks and a line across. A gate is 5.', ask: 'How many marks in a gate?', lit: [5] });
      views.push({ gates: i + 1, singles: 0 }); });
    if (t.singles.length) { const from = t.gates.length * 5, list = t.singles.map((_, i) => from + i + 1);
      // one mark per Next when there are few; a long run of singles together
      if (t.singles.length <= 4 && t.gates.length) t.singles.forEach((_, i) => { script.push({ text: i ? `${list[i]}.` : `Count on the single marks: ${list[i]}.`, say: i ? `${list[i]}.` : `Now the single marks. We count on from ${from}: ${list[i]}.`, lit: [list[i]] }); views.push({ gates: t.gates.length, singles: i + 1 }); });
      else { script.push({ text: `Count the marks: ${list.join(', ')}.`, say: `We count the marks: ${list.join(', ')}.`, lit: [list[list.length - 1]] }); views.push({ gates: t.gates.length, singles: t.singles.length }); } }
    script.push({ text: `Write ${t.n}.`, say: `There are ${t.n} tally marks. We write ${t.n}.`, fill: [0], lit: [t.n] });
    views.push({ gates: t.gates.length, singles: t.singles.length, final: true });
    return { kind: 'tally', vis: 'tally', t, views, script, ans: String(t.n) };
  }
  function drawTally(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)], t = p.t, prev = st.k > 0 ? p.views[st.k - 1] : { gates: 0, singles: 0 };
    const k = Math.min(900 / (t.x1 - t.x0), 300 / (t.y1 - t.y0)), X = x => 40 + (x - t.x0) * k, Y = y => 20 + (y - t.y0) * k, H = (t.y1 - t.y0) * k, sw = Math.max(6, t.sw * k * 0.8);
    const line = (l, col, w) => `<line x1="${X(l.x1).toFixed(1)}" y1="${Y(l.y1).toFixed(1)}" x2="${X(l.x2).toFixed(1)}" y2="${Y(l.y2).toFixed(1)}" stroke="${col}" stroke-width="${w.toFixed(1)}" stroke-linecap="round"/>`;
    let s = '';
    t.gates.forEach((g, i) => { const done = i < v.gates, now = done && i >= prev.gates && !v.final, xs = g.m.map(m => m.x1).concat([g.g.x1, g.g.x2]);
      const a = X(Math.min(...xs)) - 14, b = X(Math.max(...xs)) + 14, run = (i + 1) * 5;
      if (done) s += `<rect x="${a.toFixed(1)}" y="${(Y(t.y0) - 14).toFixed(1)}" width="${(b - a).toFixed(1)}" height="${(H + 28).toFixed(1)}" rx="18" fill="${now ? C.nowFill : '#fff'}" stroke="${now ? C.now : C.done}" stroke-width="${now ? 6 : 3}"${now ? ' class="ps-now"' : ''}/>`;
      g.m.forEach(m => { s += line(m, '#222', sw); }); s += line(g.g, '#222', sw);
      if (done) s += tag((a + b) / 2, Y(t.y1) + 62, String(run), v.final && run === t.n ? 'res' : now ? 'now' : 'done', 40); });
    t.singles.forEach((m, i) => { const done = i < v.singles, now = done && (i >= prev.singles) && !v.final, n = t.gates.length * 5 + i + 1;
      s += line(m, done ? (now ? C.now : '#8A6A00') : '#222', done ? sw * 1.25 : sw);
      if (done) s += tag(X(m.x1), Y(t.y1) + 62, String(n), v.final && n === t.n ? 'res' : now ? 'now' : 'done', 40); });
    // a big running number beside the marks: the tally "equals" it, and it changes with each Next (Tim, 5 Dec)
    const run = v.gates * 5 + v.singles, bx = (t.x1 - t.x0) * k + 100, by = 20 + H / 2 + 56;
    s += `<text class="ps-run" x="${bx.toFixed(1)}" y="${by.toFixed(1)}" font-size="150" font-weight="700" fill="${v.final ? C.res : C.nowText}" stroke="#fff" stroke-width="6" paint-order="stroke">= ${run}</text>`;
    const W = bx + 170 + String(t.n).length * 96;
    return `<svg class="ps-svg ps-tally" viewBox="0 0 ${W.toFixed(1)} ${(H + 120).toFixed(1)}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="tally marks" font-family="Lexend, Andika, sans-serif">${s}</svg>`;
  }
  /* ---------------------------------------------------------------- compare two amounts ("Write <, > or =. 3 m  3 cm"): two bars
     to scale, one per Next (the second in gold); different units changed to one unit first; then a big sign between them; the answer */
  const UNIT = { mm: ['length', 1], cm: ['length', 10], m: ['length', 1000], km: ['length', 1e6], g: ['mass', 1], kg: ['mass', 1000],
    ml: ['capacity', 1], l: ['capacity', 1000], s: ['time', 1], sec: ['time', 1], seconds: ['time', 1], second: ['time', 1], min: ['time', 60], minute: ['time', 60], minutes: ['time', 60],
    h: ['time', 3600], hr: ['time', 3600], hour: ['time', 3600], hours: ['time', 3600], day: ['time', 86400], days: ['time', 86400] };
  const QTY = /(\d[\d,]*(?:\.\d+)?)\s*(mm|cm|km|kg|ml|mL|m|g|L|l|seconds?|sec|minutes?|min|hours?|hr|h|days?)?\b(?:\s+(\d[\d,]*(?:\.\d+)?)\s*(mm|cm|m|g|ml|mL|minutes?|min|seconds?))?/g;
  function cmpModel(src, P, A) {
    if (!/<\s*,\s*>\s*(,\s*)?or\s*=|>\s*,\s*<|compare/i.test(P)) return null;
    const lastT = src.steps.length ? src.steps[src.steps.length - 1].text : '';
    const sign = /[<>=]/.exec(ansCore(A)) || /\bwrite\s*([<>=])/i.exec(lastT); if (!sign) return null;
    if (sign[1]) sign[0] = sign[1];
    const tail = P.replace(/^[\s\S]*?(<\s*,\s*>\s*,?\s*or\s*=|>\s*,\s*<\s*,?\s*or\s*=)\.?/i, '').replace(/\d[\d,]*\s*[a-zA-Z]+\s*=[\s\S]*$/, '');
    const qs = []; let m; QTY.lastIndex = 0;
    while ((m = QTY.exec(tail)) && qs.length < 3) {
      const u = (m[2] || '').toLowerCase(), v = +m[1].replace(/,/g, ''), u2 = (m[4] || '').toLowerCase();
      if (u && !UNIT[u]) return null;
      const q = { txt: m[0].trim(), v, u, us: u ? [u] : [], base: u ? v * UNIT[u][1] : v, dim: u ? UNIT[u][0] : '' };
      if (u2 && UNIT[u2] && UNIT[u2][0] === q.dim) { q.base += +m[3].replace(/,/g, '') * UNIT[u2][1]; q.us.push(u2); }
      qs.push(q);
    }
    if (qs.length !== 2 || qs[0].dim !== qs[1].dim || !(qs[0].base >= 0 && qs[1].base >= 0)) return null;
    const [a, b] = qs, real = a.base > b.base ? '>' : a.base < b.base ? '<' : '=';
    // plain numbers (153 and 160) keep the place value model: bars to scale are for amounts with units
    if (!a.u && !b.u) return null;
    if (real !== sign[0]) return null;
    const same = a.u === b.u && !/\s\d/.test(a.txt + ' ' + b.txt), script = [], views = [];
    // the smaller unit the two share: both written in it
    const su = !same ? a.us.concat(b.us).sort((x, y) => UNIT[x][1] - UNIT[y][1])[0] || null : null;
    const inU = q => su ? `${fmt(q.base / UNIT[su][1])} ${su === 'l' ? 'L' : su === 'ml' ? 'mL' : su}` : q.txt;
    script.push({ text: `Read the first: ${a.txt}.`, say: `The first amount is ${a.txt}.`, lit: [a.v] }); views.push({ n: 1 });
    script.push({ text: `Read the second: ${b.txt}.`, say: `The second amount is ${b.txt}.`, lit: [b.v] }); views.push({ n: 2 });
    if (!same && su) { script.push({ text: `Same unit: ${inU(a)} and ${inU(b)}.`, say: `Change them to the same unit: ${a.txt} is ${inU(a)}, ${b.txt} is ${inU(b)}.`, ask: 'Which unit is bigger?', look: { right: `${inU(a)} and ${inU(b)}`, mistake: 'Comparing the numbers without the units.' }, lit: [] }); views.push({ n: 2, conv: true }); }
    const word = real === '>' ? 'more than' : real === '<' ? 'less than' : 'the same as';
    script.push({ text: `${inU(a)} is ${word} ${inU(b)}. Write ${real}.`, say: `${inU(a)} is ${word} ${inU(b)}, so we write ${real}.`, fill: [0], lit: [] }); views.push({ n: 2, conv: !same && !!su, sign: real, final: true });
    return { kind: 'cmp', vis: 'cmp', a, b, su, inU, views, script, ans: real };
  }
  function drawCmp(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)], mx = Math.max(p.a.base, p.b.base) || 1, W = 560, x0 = 40, lw = p.views.some(x => x.conv) ? 330 : 40;
    let s = '';
    [p.a, p.b].forEach((q, i) => { if (i >= v.n) return;
      const y = 40 + i * 190, w = Math.max(8, q.base / mx * W), now = i === v.n - 1 && !v.conv && !v.sign;
      const col = i ? C.now : C.given, fill = i ? C.nowFill : '#BBDEFB';
      s += `<rect x="${x0}" y="${y}" width="${w.toFixed(1)}" height="110" rx="14" fill="${fill}" stroke="${col}" stroke-width="${now ? 7 : 4}"${now ? ' class="ps-now"' : ''}/>`;
      s += T(x0 + 18, y + 72, q.txt, ` font-size="46" font-weight="700" fill="${i ? C.nowText : C.given}"`);
      if (v.conv && p.inU(q) !== q.txt) s += T(x0 + w + 20, y + 72, '= ' + p.inU(q), ` font-size="46" font-weight="700" fill="${C.carry}"`); });
    if (v.sign) s += `<text class="ps-verdict" x="${x0 + W + lw + 90}" y="${40 + 95 + 72 + 60}" text-anchor="middle" font-size="200" font-weight="700" fill="${v.final ? C.res : C.nowText}" stroke="#fff" stroke-width="6" paint-order="stroke">${v.sign === '<' ? '&lt;' : v.sign === '>' ? '&gt;' : '='}</text>`;
    return `<svg class="ps-svg ps-cmp" viewBox="0 0 ${x0 + W + lw + 200} 400" preserveAspectRatio="xMidYMid meet" role="img" aria-label="two amounts compared" font-family="Lexend, Andika, sans-serif">${s}</svg>`;
  }
  /* ---------------------------------------------------------------- choose an answer (the problem's own choices, .sch / .spick):
     the choices as big cards; the lesson's thinking steps cross out a wrong choice each; the right one ringed green at the end */
  function choiceModel(src, P, A) {
    const ch = (src.choices || []).map(t => t.replace(/\s+/g, ' ').trim()).filter(Boolean);
    if (ch.length < 2 || ch.length > 6 || ch.some(t => t.length > 40)) return null;
    const norm = t => t.toLowerCase().replace(/^[a-f]\)\s*/, '').replace(/[.“”"']/g, '').trim();
    const lastT = src.steps.length ? src.steps[src.steps.length - 1].text : '', ans = (ansCore(A) || '').toLowerCase(), lt = lastT.toLowerCase();
    const letter = (/^([a-f])\)/.exec(ans) || /\bcircle\s+([a-f])\b/.exec(lt) || [])[1];
    let right = letter ? ch.findIndex(t => t.toLowerCase().startsWith(letter + ')')) : -1;
    if (right < 0) { const hits = ch.map((t, i) => [i, norm(t)]).filter(([, t]) => t && (ans.includes(t) || new RegExp(`\\b${t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`).test(lt))); if (hits.length === 1) right = hits[0][0]; }
    if (right < 0) return null;
    const wrong = ch.map((_, i) => i).filter(i => i !== right), mid = src.steps.slice(0, -1), script = [], views = [], out = [];
    script.push({ text: `Read the choices: ${ch.join(', ')}.`, say: `Read each choice: ${ch.join(', ')}.`, ask: 'Which one fits? How do you know?', lit: [] }); views.push({ out: [], now: -1 });
    mid.forEach((m, j) => { const w = wrong[j]; if (w != null && j < mid.length) out.push(w);
      script.push({ text: m.text + (m.change ? ' ' + m.change : ''), say: m.text, lit: null }); views.push({ out: out.slice(), now: w != null ? w : right, hint: w == null }); });
    // any wrong choice left: crossed out on the last step
    const all = wrong.slice();
    script.push({ text: `Circle ${ch[right]}.`, say: `The answer is ${ch[right]}. We circle it.`, fill: [0], lit: [] }); views.push({ out: all, now: right, final: true });
    return { kind: 'choice', vis: 'choice', ch, right, views, script, ans: ch[right] };
  }
  function drawChoice(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)], n = p.ch.length;
    const fs = 54, cw = Math.max(...p.ch.map(t => t.length)) * fs * 0.56 + 70, ch = 120, gx = 50, gy = 60, R = AREA_R || 1.6;
    // as many per row as draws the cards biggest in the area's shape
    let per = n, best = 0; for (let q = 1; q <= n; q++) { const r = Math.ceil(n / q), W = q * cw + (q - 1) * gx + 80, H = r * (ch + gy) + 80, k = Math.min(R / W, 1 / H); if (k > best * 1.001) { best = k; per = q; } }
    const rows = Math.ceil(n / per);
    let s = '';
    p.ch.forEach((t, i) => { const r = Math.floor(i / per), c = i % per, x = c * (cw + gx), y = r * (ch + gy) + 20;
      const isOut = v.out.includes(i), isRight = v.final && i === p.right, isNow = !v.final && i === v.now;
      const stroke = isRight ? C.res : isNow ? C.now : isOut ? '#B0B7C3' : '#5F6B7A', fill = isRight ? "#fff" : isNow ? C.nowFill : '#fff';
      s += `<rect x="${x}" y="${y}" width="${cw.toFixed(1)}" height="${ch}" rx="26" fill="${fill}" stroke="${stroke}" stroke-width="${isRight ? 10 : isNow ? 7 : 4}"${isNow || isRight ? ' class="ps-now"' : ''}/>`;
      s += T(x + cw / 2, y + ch / 2 + fs * 0.36, t, ` text-anchor="middle" font-size="${fs}" font-weight="700" fill="${isOut ? '#9AA3AF' : isRight ? C.res : '#222'}"`);
      if (isOut) s += `<path d="M${x + 16},${y + 16} L${(x + cw - 16).toFixed(1)},${y + ch - 16} M${(x + cw - 16).toFixed(1)},${y + 16} L${x + 16},${y + ch - 16}" stroke="${C.carry}" stroke-width="7" stroke-linecap="round" class="ps-out"/>`;
      if (isRight) s += `<ellipse cx="${(x + cw / 2).toFixed(1)}" cy="${y + ch / 2}" rx="${(cw / 2 + 22).toFixed(1)}" ry="${ch / 2 + 22}" fill="none" stroke="${C.res}" stroke-width="8" class="ps-verdict-ring"/>`; });
    const W = per * cw + (per - 1) * gx, H = rows * (ch + gy) + 20;
    return `<svg class="ps-svg ps-choice" viewBox="-40 -30 ${(W + 80).toFixed(1)} ${(H + 60).toFixed(1)}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="the choices" font-family="Lexend, Andika, sans-serif">${s}</svg>`;
  }
  /* ---------------------------------------------------------------- the same amount? (Tim, 5 Dec: "True or false? The shaded parts
     are the same amount."): both of the problem's wholes big, side by side; one set of identical pieces fills the first shaded part,
     one piece per Next; the same pieces move to the second shaded part and fit exactly (or leave a gap, or are too many); each whole
     holds n of those parts; then a big = (or ≠) and the answer */
  const WHITE = /^(white|#fff|#ffffff|none|transparent|)$/i;
  function amountOf(box) {
    const sv = box && box.querySelector('svg'); if (!sv) return null;
    const subs = [...sv.children].filter(e => e.tagName.toLowerCase() === 'svg'); if (subs.length < 2 || subs.length > 3) return null;
    const A = (e, k) => parseFloat(e.getAttribute(k) || '0');
    const shapes = subs.map(ss => {
      if (ss.querySelector('circle, ellipse, polygon, path, text, image, [transform]')) return null;
      const vb = ss.viewBox && ss.viewBox.baseVal; if (!vb || !vb.width) return null;
      const ox = A(ss, 'x'), oy = A(ss, 'y'), sc = (A(ss, 'width') || vb.width) / vb.width;
      const X = x => ox + (x - vb.x) * sc, Y = y => oy + (y - vb.y) * sc;
      const rects = [...ss.querySelectorAll('rect')].map(r => ({ x: X(A(r, 'x')), y: Y(A(r, 'y')), w: A(r, 'width') * sc, h: A(r, 'height') * sc, f: (r.getAttribute('fill') || '').trim() }));
      const whole = rects.filter(r => WHITE.test(r.f)).sort((a, b) => b.w * b.h - a.w * a.h)[0]; if (!whole) return null;
      const shaded = rects.filter(r => !WHITE.test(r.f) && r.w * r.h < whole.w * whole.h * 0.999); if (!shaded.length) return null;
      const tol = Math.max(whole.w, whole.h) * 0.02, xs = [], ys = [];
      for (const l of ss.querySelectorAll('line')) { const x1 = X(A(l, 'x1')), y1 = Y(A(l, 'y1')), x2 = X(A(l, 'x2')), y2 = Y(A(l, 'y2'));
        if (Math.abs(x1 - x2) < 0.5 && Math.abs(Math.min(y1, y2) - whole.y) < tol && Math.abs(Math.max(y1, y2) - whole.y - whole.h) < tol) xs.push(x1);
        else if (Math.abs(y1 - y2) < 0.5 && Math.abs(Math.min(x1, x2) - whole.x) < tol && Math.abs(Math.max(x1, x2) - whole.x - whole.w) < tol) ys.push(y1);
        else return null; }
      const GX = [whole.x, ...xs.sort((a, b) => a - b), whole.x + whole.w], GY = [whole.y, ...ys.sort((a, b) => a - b), whole.y + whole.h], cells = [];
      for (let j = 0; j + 1 < GY.length; j++) for (let i = 0; i + 1 < GX.length; i++) cells.push({ x: GX[i], y: GY[j], w: GX[i + 1] - GX[i], h: GY[j + 1] - GY[j] });
      return { whole, shaded, cells, fill: shaded[0].f };
    });
    return shapes.every(Boolean) ? shapes : null;
  }
  function gcdF(a, b, eps) { a = Math.abs(a); b = Math.abs(b); while (b > eps) { const t = a % b; a = b; b = t < eps || b - t < eps ? 0 : t; } return a; }
  function amountModel(src, P, A) {
    const sh = src.amount; if (!sh || sh.length !== 2) return null;
    if (!/same amount|same size|equal|equivalent|the same|true or false/i.test(P)) return null;
    const ac = (ansCore(A) || '').toLowerCase(), lastT = ((src.steps[src.steps.length - 1] || {}).text || '').toLowerCase();
    const yn = /^(true|false|yes|no)\b/.exec(ac) || /\b(true|false|yes|no)\b/.exec(lastT); if (!yn) return null;
    const all = [].concat(...sh.map(s => s.shaded)), eps = Math.max(...all.map(r => Math.max(r.w, r.h))) * 0.004;
    const tw = all.reduce((g, r) => gcdF(g, r.w, eps), 0), th = all.reduce((g, r) => gcdF(g, r.h, eps), 0); if (!tw || !th) return null;
    const tiles = s => [].concat(...s.shaded.map(r => { const out = [], nx = Math.round(r.w / tw), ny = Math.round(r.h / th);
      for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) out.push({ x: r.x + i * tw, y: r.y + j * th, w: tw, h: th }); return out; }));
    const T0 = tiles(sh[0]), T1 = tiles(sh[1]), k0 = T0.length, k1 = T1.length;
    if (!k0 || !k1 || k0 > 8 || k1 > 12) return null;
    const equal = k0 === k1, truthy = /^(true|yes)$/.test(yn[1]); if (equal !== truthy) return null;
    const Ans = yn[1][0].toUpperCase() + yn[1].slice(1), script = [], views = [];
    const sa = sh.map(s => s.shaded.reduce((a, r) => a + r.w * r.h, 0)), wa = sh.map(s => s.whole.w * s.whole.h), nIn = sa.map((a, i) => wa[i] / a);
    const parts = Number.isInteger(Math.round(nIn[0] * 1000) / 1000) && Math.abs(nIn[0] - nIn[1]) < 1e-3 ? Math.round(nIn[0]) : null;
    const PW = { 2: 'halves', 3: 'thirds', 4: 'fourths (quarters)', 5: 'fifths', 6: 'sixths', 8: 'eighths' };
    const step = (o, v) => { script.push(o); views.push(Object.assign({ p0: 0, p1: 0 }, v)); };
    step({ text: 'Look at both wholes. Each has a shaded part.', say: 'Here are the two wholes. They are the same size. Look at the shaded part of each.', ask: 'Do the shaded parts look the same? How can we check?', lit: [] }, { ring: true });
    const one = k0 <= 4;
    if (one) for (let j = 0; j < k0; j++) step({ text: j ? `Piece ${j + 1} fits.` : 'Fill the first shaded part with pieces: piece 1.', say: j ? `Piece ${j + 1} fits.` : 'We fill the first shaded part with small pieces, all the same size. Piece 1.', lit: [] }, { p0: j + 1 });
    else step({ text: `Fill the first shaded part: ${k0} pieces.`, say: `${k0} pieces, all the same size, fill the first shaded part.`, lit: [k0] }, { p0: k0 });
    if (equal) step({ text: `Move the same ${k0} pieces: they fit the second shaded part exactly.`, say: `We move the same ${k0} pieces to the second shaded part. They fit exactly: no gap, nothing left over.`, ask: 'Is there a gap? Is a piece left over?', lit: [k0] }, { p0: k0, p1: k0 });
    else if (k0 < k1) step({ text: `Move the same ${k0} pieces: they leave a gap.`, say: `We move the same ${k0} pieces to the second shaded part. They do not fill it: there is a gap.`, lit: [k0] }, { p0: k0, p1: k0, gap: true });
    else step({ text: `Move the same ${k0} pieces: only ${k1} fit.`, say: `We move the same ${k0} pieces to the second shaded part. Only ${k1} fit: ${k0 - k1} are left over.`, lit: [k0, k1] }, { p0: k0, p1: k1, over: k0 - k1 });
    if (equal && parts && parts <= 8) step({ text: `Each whole holds ${parts} of these parts: ${PW[parts] || parts + 'ths'}.`, say: `Each whole holds ${parts} parts this size, so each shaded part is 1 of ${parts} equal parts.`, lit: [parts] }, { p0: k0, p1: k0, cells: true });
    step({ text: equal ? `The same amount: =. ${Ans}.` : `Not the same amount: ≠. ${Ans}.`, say: equal ? `The shaded parts are the same amount. ${Ans}.` : `The shaded parts are not the same amount. ${Ans}.`, fill: [0], lit: [] },
      { p0: k0, p1: equal ? k0 : Math.min(k0, k1), gap: !equal && k0 < k1, over: !equal && k0 > k1 ? k0 - k1 : 0, sign: equal ? '=' : '≠', final: true, cells: equal && parts && parts <= 8 });
    return { kind: 'amount', vis: 'amount', sh, T0, T1, views, script, ans: Ans, parts };
  }
  function drawAmount(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)], [s0, s1] = p.sh;
    const S = Math.min(380 / Math.max(s0.whole.w, s1.whole.w), 380 / Math.max(s0.whole.h, s1.whole.h)), gap = 260;
    const ox = [0, s0.whole.w * S + gap], R = (s, i, r) => ({ x: ox[i] + (r.x - s.whole.x) * S, y: 20 + (r.y - s.whole.y) * S, w: r.w * S, h: r.h * S });
    let out = '';
    p.sh.forEach((s, i) => { const W = R(s, i, s.whole);
      out += `<rect x="${W.x}" y="${W.y}" width="${W.w}" height="${W.h}" fill="#fff" stroke="#222" stroke-width="5"/>`;
      s.shaded.forEach(r => { const q = R(s, i, r); out += `<rect x="${q.x}" y="${q.y}" width="${q.w}" height="${q.h}" fill="${s.fill}" stroke="${v.ring ? C.now : 'none'}" stroke-width="${v.ring ? 7 : 0}"${v.ring ? ' class="ps-now"' : ''}/>`; });
      s.cells.forEach(c => { const q = R(s, i, c); out += `<rect x="${q.x}" y="${q.y}" width="${q.w}" height="${q.h}" fill="none" stroke="#222" stroke-width="3"/>`; });
    });
    // the pieces: gold, one size; the second whole gets the same pieces
    const piece = (q, cls, now) => `<rect x="${(q.x + 4).toFixed(1)}" y="${(q.y + 4).toFixed(1)}" width="${(q.w - 8).toFixed(1)}" height="${(q.h - 8).toFixed(1)}" rx="8" fill="${C.nowFill}" stroke="${C.now}" stroke-width="${now ? 7 : 4}" class="${cls}${now ? ' ps-now' : ''}"/>`;
    const prev = st.k > 0 ? p.views[st.k - 1] : { p0: 0, p1: 0 };
    p.T0.slice(0, v.p0).forEach((t, j) => { out += piece(R(s0, 0, t), 'ps-piece', !v.final && j >= prev.p0); });
    p.T1.slice(0, v.p1).forEach((t, j) => { out += piece(R(s1, 1, t), 'ps-piece', !v.final && j >= prev.p1); });
    if (v.gap) p.T1.slice(v.p1).forEach(t => { const q = R(s1, 1, t); out += `<rect x="${q.x + 4}" y="${q.y + 4}" width="${q.w - 8}" height="${q.h - 8}" fill="none" stroke="${C.carry}" stroke-width="5" stroke-dasharray="12 8" class="ps-gap"/>` + T(q.x + q.w / 2, q.y + q.h / 2 + 14, 'gap', ` text-anchor="middle" font-size="34" font-weight="700" fill="${C.carry}"`); });
    if (v.over) { const W1 = R(s1, 1, s1.whole), t0 = p.T0[0], w = t0.w * S, h = t0.h * S;
      for (let j = 0; j < v.over; j++) out += `<rect x="${(W1.x + W1.w + 20 + j * (w + 10)).toFixed(1)}" y="${W1.y}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="8" fill="${C.nowFill}" stroke="${C.carry}" stroke-width="5" stroke-dasharray="12 8" class="ps-over"/>`;
      out += T(W1.x + W1.w + 20, W1.y + h + 44, 'left over', ` font-size="34" font-weight="700" fill="${C.carry}"`); }
    // each whole holds n of these parts: the parts numbered on top of everything
    if (v.cells) p.sh.forEach((s, i) => s.cells.forEach((c, j) => { const q = R(s, i, c);
      out += `<circle cx="${(q.x + q.w / 2).toFixed(1)}" cy="${(q.y + q.h / 2).toFixed(1)}" r="27" fill="#fff" stroke="${C.res}" stroke-width="4"/>` + T(q.x + q.w / 2, q.y + q.h / 2 + 14, String(j + 1), ` text-anchor="middle" font-size="40" font-weight="700" fill="${C.res}"`); }));
    const W0 = R(s0, 0, s0.whole), right = ox[1] + s1.whole.w * S + (v.over || p.views.some(x => x.over) ? 40 + 3 * p.T0[0].w * S : 0);
    if (v.sign) { out += `<text class="ps-verdict" x="${(W0.x + W0.w + gap / 2).toFixed(1)}" y="${(W0.y + W0.h / 2 + 60).toFixed(1)}" text-anchor="middle" font-size="190" font-weight="700" fill="${v.sign === '=' ? C.res : C.carry}" stroke="#fff" stroke-width="6" paint-order="stroke">${v.sign}</text>`;
      out += tag(W0.x + W0.w + gap / 2, W0.y + W0.h + 90, p.ans, 'res', 56); }
    const H = 20 + Math.max(s0.whole.h, s1.whole.h) * S + 120;
    return `<svg class="ps-svg ps-amount" viewBox="-20 -10 ${(right + 40).toFixed(1)} ${H.toFixed(1)}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="two wholes, their shaded parts compared with pieces" font-family="Lexend, Andika, sans-serif">${out}</svg>`;
  }
  const FRW = { half: 2, halves: 2, third: 3, thirds: 3, quarter: 4, quarters: 4, fourth: 4, fourths: 4, fifth: 5, fifths: 5, sixth: 6, sixths: 6, eighth: 8, eighths: 8 };
  function splitModel(src, P, A) {
    const sp = src.split; if (!sp) return null;
    const low = P.toLowerCase();
    if (/shad|colou?r|draw|how many|write|name/.test(low)) return null;
    if (!/same size|(parts?|they|pieces?) (are |is )?(all )?equal|equal (parts|pieces|shares)\b|\bfair\b|\b(show|shows|is it|is this|split into|cut into|in) (a |an |one |1 )?(halves|half|thirds?|quarters?|fourths?|fifths?|sixths?|eighths?)\b/.test(low)) return null;
    const ac = ansCore(A).toLowerCase(), lastT = (src.steps[src.steps.length - 1] || {}).text || '';
    const yn = /^(yes|no)\b/.exec(ac) || /\b(yes|no)\b/i.exec(lastT); if (!yn) return null;
    const C0 = sp.cells, n = C0.length, ar = C0.map(c => c.area), mx = Math.max(...ar), mn = Math.min(...ar), equal = mx / mn <= 1.06;
    const nInto = /(?:into|in) (\d+) equal/.exec(low);
    const fw = /\b(halves|half|thirds?|quarters?|fourths?|fifths?|sixths?|eighths?)\b/.exec(low), need = fw ? FRW[fw[1]] : nInto ? +nInto[1] : null;
    const yes = equal && (!need || need === n);
    if (yes !== (yn[1].toLowerCase() === 'yes')) return null;
    const Ans = yes ? 'Yes' : 'No', script = [], views = [];
    const step = (o, v) => { script.push(o); views.push(v); };
    const words = sp.kind === 'cols' ? ['thin', 'wide'] : sp.kind === 'rows' ? ['thin', 'thick'] : ['small', 'big'];
    step({ text: `Look at each part: ${n} parts.`, say: `Look at each part. We number them: ${Array.from({ length: n }, (_, i) => i + 1).join(', ')}. There are ${n} parts.`, ask: 'How many parts? Do they look the same size?', lit: [] },
      { num: true, ring: C0.map((_, i) => i) });
    if (need && need !== n) {
      step({ text: fw ? `A ${fw[1].replace(/s$/, '').replace(/^halve$/, 'half')} needs ${need} equal parts. This has ${n}.` : `We need ${need} parts. This has ${n}.`, say: `To show ${fw ? fw[1] : need + ' equal parts'}, the whole needs ${need} equal parts. This shape has ${n} parts. ${n} is not ${need}.`, lit: [n, need] },
        { num: true, count: [n, need], sign: '≠' });
    } else if (!equal) {
      const si = ar.indexOf(mn), bi = ar.indexOf(mx);
      step({ text: `Part ${si + 1} is ${words[0]}.`, say: `Part ${si + 1} is ${words[0]}. It is the smallest part.`, ask: `Which part is the smallest?`, lit: [] },
        { num: true, hi: { [si]: 'now' }, lab: { [si]: words[0] } });
      step({ text: `Part ${bi + 1} is ${words[1]}.`, say: `Part ${bi + 1} is ${words[1]}. It is the biggest part.`, ask: `Which part is the biggest?`, lit: [] },
        { num: true, hi: { [si]: 'a', [bi]: 'now' }, lab: { [si]: words[0], [bi]: words[1] } });
      step({ text: `Side by side: part ${si + 1} ≠ part ${bi + 1}.`, say: `Put them side by side. Part ${si + 1} is not the same size as part ${bi + 1}. Not equal.`, ask: 'Are they the same size?',
        look: { right: 'No, one is smaller.', mistake: 'Counting the parts only: 3 parts, so thirds.' }, lit: [] },
        { num: true, hi: { [si]: 'a', [bi]: 'b' }, cmp: [si, bi], sign: '≠' });
    } else {
      step({ text: `Side by side: all ${n} parts are the same size.`, say: `Put the parts side by side. They match: every part is the same size.`, ask: 'Are they the same size?', lit: [] },
        { num: true, hi: Object.fromEntries(C0.map((_, i) => [i, i % 2 ? 'b' : 'a'])), cmp: C0.map((_, i) => i), sign: '=' });
    }
    const last = views[views.length - 1];
    const wrongN = need && need !== n;
    step({ text: yes ? `The parts are equal. ${Ans}.` : wrongN ? `${n} parts, not ${need}. ${Ans}.` : `The parts are not equal. ${Ans}.`, say: yes ? `All the parts are the same size, so the answer is yes.` : wrongN ? `There are ${n} parts, not ${need}, so the answer is no.` : `The parts are not the same size, so the answer is no.`, fill: [0], lit: [] },
      Object.assign({}, last, { final: true }));
    return { kind: 'split', vis: 'split', sp, views, script, ans: Ans, yes };
  }
  function drawSplit(p, st) {
    // one frame for every step (the shape keeps its size and place from Next to Next): the biggest of the steps' drawings
    const all = p.views.map(v => splitView(p, v, p.views)), cur = all[Math.min(st.k, all.length - 1)] || all[all.length - 1];
    const R = Math.max(...all.map(r => r.right)), B = Math.max(...all.map(r => r.bottom));
    return `<svg class="ps-svg ps-split" viewBox="-10 -20 ${(R + 20).toFixed(1)} ${(B + 40).toFixed(1)}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="the parts of the shape" font-family="Lexend, Andika, sans-serif">${cur.s}</svg>`;
  }
  function splitView(p, v, views) {
    const sp = p.sp, O = sp.out, C0 = sp.cells, gap = 120;
    const k = Math.min(620 / O.w, 340 / O.h), W = O.w * k, H = O.h * k;
    // the row of copies: at most 1.3 times the shape's width (smaller copies when there are many); one width for every step
    const rowW = vv => vv.cmp ? vv.cmp.reduce((a, i) => a + C0[i].bw * k, 0) : 0, rowG = vv => vv.cmp ? gap * (vv.cmp.length - 1) : 0;
    const fOf = vv => vv.cmp ? Math.min(1, (Math.max(W, 620) * 1.3 - rowG(vv)) / rowW(vv)) : 1;
    const TW = Math.max(W, ...views.map(vv => rowW(vv) * fOf(vv) + rowG(vv))), ox = (TW - W) / 2;
    const sx = x => (x - O.x) * k + ox, sy = y => (y - O.y) * k;
    const tr = `transform="translate(${(ox - O.x * k).toFixed(2)},${(-O.y * k).toFixed(2)}) scale(${k.toFixed(4)})"`, sw = 3 / k;
    const fillOf = (r, c) => r === 'now' ? C.nowFill : r === 'a' ? '#BBDEFB' : r === 'b' ? C.nowFill : (c && c.fill) || sp.fill;
    const strokeOf = r => r === 'now' ? C.now : r === 'a' ? C.given : r === 'b' ? C.now : sp.stroke;
    let g = `<path d="${O.d}" fill="${sp.fill}" stroke="${sp.stroke}" stroke-width="${(4 / k).toFixed(3)}"/>`;
    C0.forEach((c, i) => { const r = v.hi && v.hi[i]; g += `<path d="${c.d}" fill="${fillOf(r, c)}" stroke="${r ? strokeOf(r) : sp.stroke}" stroke-width="${((r ? 7 : 3) / k).toFixed(3)}" stroke-linejoin="round"${r ? ' class="ps-part-hi"' : ''}/>`; });
    let s = `<g ${tr}>${g}</g>`, bottom = H;
    const fs = Math.max(30, Math.min(48, Math.min(...C0.map(c => Math.min(c.bw, c.bh))) * k * 0.5));
    if (v.num) C0.forEach((c, i) => { const x = sx(c.cx), y = sy(c.cy), r = v.hi && v.hi[i];
      s += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(fs * 0.62).toFixed(1)}" fill="#fff" stroke="${r ? strokeOf(r) : C.done}" stroke-width="3" class="ps-partnum"/>` + T(x, y + fs * 0.34, String(i + 1), ` text-anchor="middle" font-size="${fs.toFixed(0)}" font-weight="700" fill="${r ? (r === 'a' ? C.given : C.nowText) : C.done}"`); });
    // the size word under (beside, for rows) the part, with a bracket over its width
    if (v.lab) Object.keys(v.lab).forEach(i => { const c = C0[i], r = v.hi[i], col = r === 'a' ? C.given : C.now;
      if (sp.kind === 'rows' || sp.kind === 'grid' || sp.kind === 'circle') { const x = ox + W + 18, y0 = sy(c.by), y1 = sy(c.by + c.bh);
        s += `<path d="M${x},${y0 + 4} h12 V${y1 - 4} h-12" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round"/>` + T(x + 24, (y0 + y1) / 2 + 12, v.lab[i], ` font-size="34" font-weight="700" fill="${col}"`); }
      else { const y = H + 22, x0 = sx(c.bx), x1 = sx(c.bx + c.bw);
        s += `<path d="M${x0 + 4},${y} v12 H${x1 - 4} v-12" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round"/>` + T((x0 + x1) / 2, y + 52, v.lab[i], ` text-anchor="middle" font-size="34" font-weight="700" fill="${col}"`);
        bottom = Math.max(bottom, y + 64); } });
    // side by side: copies of the parts at the same scale, a big = or ≠ between them
    let right = TW;
    if (v.cmp) {
      const kc = k * fOf(v), y0 = bottom + 40, items = v.cmp.map(i => C0[i]); let x = 0, row = '';
      const hMax = Math.max(...items.map(c => c.bh)) * kc;
      items.forEach((c, q) => {
        const r = v.hi[v.cmp[q]] || 'a', dx = x - c.bx * kc, dy = y0 + hMax - (c.by + c.bh) * kc;
        row += `<g transform="translate(${dx.toFixed(2)},${dy.toFixed(2)}) scale(${kc.toFixed(4)})"><path d="${c.d}" fill="${fillOf(r)}" stroke="${strokeOf(r)}" stroke-width="${(6 / kc).toFixed(3)}" stroke-linejoin="round" class="ps-part-copy"/></g>`;
        row += T(x + c.bw * kc / 2, y0 + hMax + 44, 'part ' + (v.cmp[q] + 1), ` text-anchor="middle" font-size="30" font-weight="700" fill="${strokeOf(r)}"`);
        x += c.bw * kc;
        if (q < items.length - 1) { row += T(x + gap / 2, y0 + hMax / 2 + 34, v.sign, ` text-anchor="middle" font-size="128" font-weight="700" class="ps-verdict" fill="${v.sign === '=' ? C.res : C.carry}"`); x += gap; }
      });
      const off = (TW - x) / 2;
      s += `<g transform="translate(${off.toFixed(1)},0)">${row}</g>`; right = Math.max(right, x); bottom = y0 + hMax + 56;
    }
    if (v.count) {   // "3 parts ≠ 4 parts"
      const y = bottom + 90; s += T(TW / 2, y, `${v.count[0]} parts  ${v.sign}  ${v.count[1]} parts`, ` text-anchor="middle" font-size="56" font-weight="700" class="ps-verdict" fill="${C.carry}"`); bottom = y + 20;
    }
    if (v.final) { s += tag(TW / 2, bottom + 80, p.ans, 'res', 56); bottom += 110; }
    return { s, bottom, right: Math.max(right, ox + W + (sp.kind !== 'cols' && v.lab ? 160 : 0)) };
  }
  /* ---------------------------------------------------------------- scripted steps (Tim, 5 Dec, night: "Steps start from the
     beginning", "Base-ten counting in Steps", "Steps never give the answer early")
     Some problems follow a fixed teaching order whatever the lesson's own step list says: a number sequence starts at its
     first number and hops one rule step per Next, then "What comes next?" (a dashed hop to ?), then the answer; base-ten
     pieces are counted one piece per Next with the running total and the place value chart filling as it goes. These
     models carry their own steps (model.script: {text, say, ask, look, fill, lit}) and one view per step (model.views). */
  const SEQ_RE = new RegExp(`(?:(?:${NUM}|□)\\s*,\\s*){2,}(?:${NUM}|□)`, 'g');
  const sgn = d => d < 0 ? '−' : '+';
  // a list of numbers with a blank ("35, 40, 45, □", "35, □, 45, 50"): equal steps; null when it is not one
  function seqOf(src, P, keys) {
    let m, best = null; SEQ_RE.lastIndex = 0;
    while ((m = SEQ_RE.exec(P))) {
      const toks = [...m[0].matchAll(new RegExp(`${NUM}|□`, 'g'))].map(x => x[0] === '□' ? null : +x[0].replace(/,/g, ''));
      if (toks.length >= 3 && toks.some(x => x == null) && toks.filter(x => x != null).length >= 2 && (!best || toks.length > best.length)) best = toks;
    }
    if (best && /[+×÷=]|\s[-−]\s|\bof\b/.test(P.replace(SEQ_RE, ' '))) best = null;   // a sum, not a list
    // no list in the words: a number track in the picture (its boxes in order, the empty ones to fill)
    // (a Kindergarten mixed review day has its own 2 short steps for a track)
    const L = window.LESSON || {}, short = L.review && /^K_/.test(L.id || '');
    if (!best && !short && src.pic && /count|missing|track|next|pattern|sequence|fill/i.test(P)) best = trackOf(src.pic);
    if (!best || best.length > 14) return null;
    const kn = best.map((v, i) => [i, v]).filter(x => x[1] != null);
    let d = null;
    for (let i = 0; i + 1 < kn.length && d == null; i++) if (kn[i + 1][0] === kn[i][0] + 1) d = kn[i + 1][1] - kn[i][1];
    if (d == null) { const [[i0, v0], [i1, v1]] = kn; d = (v1 - v0) / (i1 - i0); }
    if (!d || !isFinite(d) || Math.abs(d - Math.round(d * 1000) / 1000) > 1e-9) return null;
    const a0 = kn[0][1] - d * kn[0][0], vals = best.map((_, i) => Math.round((a0 + d * i) * 1000) / 1000);
    if (!kn.every(([i, v]) => near(vals[i], v))) return null;
    const blanks = best.map((v, i) => v == null ? i : -1).filter(i => i >= 0);
    // the lesson's key: each blank's box holds its number
    if (keys.length === blanks.length && !keys.every((k, j) => near(+String(k).replace(/,/g, ''), vals[blanks[j]]))) return null;
    return seqScript(vals, blanks, d);
  }
  function trackOf(pic) {
    let O = pic.objs.filter(o => o.label === '' || /^[\d,.]+$/.test(String(o.label).trim()));
    // cubes drawn over the track have no number: they are not boxes to fill (audit 3: 5 cubes over "2, 4, 6" counted back to −8)
    { const rowOf = o => Math.round((o.y + o.h / 2) / 10), R = {}; O.forEach(o => { (R[rowOf(o)] = R[rowOf(o)] || []).push(o); }); const L = Object.values(R).filter(r => r.some(o => o.label !== '')); if (L.length === 1 && Object.keys(R).length > 1 && L[0].length >= 3) O = L[0]; }
    if (O.length < 3) return null;
    const med = a => a.slice().sort((x, y) => x - y)[Math.floor(a.length / 2)], mw = med(O.map(o => o.w)), mh = med(O.map(o => o.h));
    const cells = O.filter(o => Math.abs(o.w - mw) <= mw * 0.35 && Math.abs(o.h - mh) <= mh * 0.35);
    if (cells.length < 3 || cells.length !== O.length) return null;
    const toks = cells.map(o => o.label === '' ? null : +String(o.label).replace(/,/g, ''));
    return toks.some(x => x == null) && toks.filter(x => x != null).length >= 2 ? toks : null;
  }
  // "200 + 50 = □" whose own steps say nothing ("Box 1.", "The answer."): start at the first number, hop, land on the answer
  const EMPTY_STEP = /^\s*(box \d+|the answer|answer|work it out|solve|done)\.?\s*$/i;
  function sumOf(src, P, keys) {
    const m = /^\s*(\d[\d,]*)\s*([+−-])\s*(\d[\d,]*)\s*=\s*□\s*\.?\s*$/.exec(P); if (!m) return null;
    if (src.steps.some(x => !EMPTY_STEP.test(x.text || ''))) return null;
    const a = +m[1].replace(/,/g, ''), b = +m[3].replace(/,/g, ''), d = m[2] === '+' ? b : -b, r = a + d;
    if (!b || r < 0 || (keys.length && !near(+String(keys[0]).replace(/,/g, ''), r))) return null;
    const M = seqScript([a, r], [1], d), op = d > 0 ? '+' : '−';
    M.script[0] = Object.assign({}, M.script[0], { say: `We start at ${fmt(a)}.`, ask: 'Where do we start? How big is the jump?' });
    M.script[1] = Object.assign({}, M.script[1], { text: `Jump ${op} ${fmt(b)}. Where do we land? ${fmt(a)} ${op} ${fmt(b)} = ?`, say: `We jump ${op} ${fmt(b)} from ${fmt(a)}. Where do we land?`, ask: 'Where do we land?',
      look: { right: fmt(r), mistake: `Jumping ${op} 1 instead of ${op} ${fmt(b)}.` } });
    M.script[2] = Object.assign({}, M.script[2], { say: `${fmt(a)} ${op} ${fmt(b)} = ${fmt(r)}. We write ${fmt(r)}.` });
    return M;
  }
  function seqScript(vals, blanks, d) {
    const n = vals.length, isB = i => blanks.includes(i), s0 = vals.findIndex((_, i) => !isB(i)), D = Math.abs(d), op = sgn(d);
    const script = [], views = [], ticks = {}, hops = [];
    let rule = null;
    const snap = (extra) => { views.push(Object.assign({ ticks: Object.assign({}, ticks), hops: hops.map(h => Object.assign({}, h)), rule }, extra || {})); };
    const settle = () => { Object.keys(ticks).forEach(i => { if (ticks[i] === 'now') ticks[i] = isB(+i) ? 'res' : 'given'; if (ticks[i] === 'q') delete ticks[i]; });
      hops.forEach(h => { if (h.role === 'now') h.role = h.ans ? 'res' : 'done'; }); for (let i = hops.length - 1; i >= 0; i--) if (hops[i].role === 'dash') hops.splice(i, 1); };
    const step = (o, extra) => { script.push(o); snap(extra); settle(); };
    const ruleTxt = `${op} ${fmt(D)}`, more = d > 0 ? `${fmt(D)} more` : `${fmt(D)} less`;
    // a blank before the last given number: find the rule from a pair we know first (Tim, 5 Dec: 45 to 50 is + 5)
    const gapIn = blanks.some(b => b < Math.max(...vals.map((_, i) => isB(i) ? -1 : i)));
    if (gapIn) {
      let p = -1; for (let i = 0; i + 1 < n; i++) if (!isB(i) && !isB(i + 1)) { p = i; break; }
      if (p >= 0) {
        ticks[p] = 'now'; ticks[p + 1] = 'now'; hops.push({ from: p, to: p + 1, role: 'now', lab: ruleTxt });
        step({ text: `Find the rule. ${fmt(vals[p])} to ${fmt(vals[p + 1])} is ${ruleTxt}.`, say: `Find the rule first. ${fmt(vals[p])} to ${fmt(vals[p + 1])} is ${ruleTxt}. Each number is ${more}.`,
          ask: 'Which two numbers next to each other do we know? What is the rule?', look: { right: `The rule is ${ruleTxt}.`, mistake: 'Taking the rule from two numbers that are not next to each other.' }, lit: [vals[p], vals[p + 1]] });
        rule = ruleTxt; Object.keys(ticks).forEach(k => delete ticks[k]); hops.length = 0;
      }
    }
    // start at the first number
    ticks[s0] = 'now';
    step({ text: `Start at ${fmt(vals[s0])}.`, say: `We start at the first number, ${fmt(vals[s0])}.`, ask: gapIn ? '' : 'Where do we start? What is the rule?', lit: [vals[s0]] });
    // numbers before the first given one (a blank at the start): hop back
    for (let i = s0 - 1; i >= 0; i--) {
      ticks[i] = 'q'; hops.push({ from: i + 1, to: i, role: 'dash', lab: (d > 0 ? '−' : '+') + ' ' + fmt(D) });
      step({ text: `What comes before? ${fmt(vals[i + 1])} ${d > 0 ? '−' : '+'} ${fmt(D)} = ?`, say: `What comes before ${fmt(vals[i + 1])}? We go back ${fmt(D)}.`, ask: 'What comes before?', look: { right: fmt(vals[i]), mistake: `Going on ${op} ${fmt(D)} instead of back.` } }, { predict: true });
      ticks[i] = 'now'; hops.push({ from: i + 1, to: i, role: 'now', lab: (d > 0 ? '−' : '+') + ' ' + fmt(D), ans: true });
      step({ text: `${fmt(vals[i + 1])} ${d > 0 ? '−' : '+'} ${fmt(D)} = ${fmt(vals[i])}. Write ${fmt(vals[i])}.`, fill: [blanks.indexOf(i)], lit: [vals[i + 1]] });
    }
    // then forward: given hops one per Next (a long run: the first 2, then the rest together), a blank: predict, then fill
    let i = s0 + 1;
    while (i < n) {
      if (isB(i)) {
        ticks[i] = 'q'; hops.push({ from: i - 1, to: i, role: 'dash', lab: ruleTxt });
        step({ text: `What comes next? Each number is ${more}. ${fmt(vals[i - 1])} ${op} ${fmt(D)} = ?`, say: `What comes next? The rule is ${ruleTxt}, so we jump ${ruleTxt} from ${fmt(vals[i - 1])}.`,
          ask: 'What comes next? How do you know?', look: { right: `${fmt(vals[i])}, because ${fmt(vals[i - 1])} ${op} ${fmt(D)} = ${fmt(vals[i])}.`, mistake: `${fmt(vals[i - 1] + (d > 0 ? 1 : -1))}: counting on 1 instead of ${fmt(D)}.` }, lit: [vals[i - 1]] }, { predict: true });
        ticks[i] = 'now'; hops.push({ from: i - 1, to: i, role: 'now', lab: ruleTxt, ans: true });
        step({ text: `${fmt(vals[i - 1])} ${op} ${fmt(D)} = ${fmt(vals[i])}. Write ${fmt(vals[i])}.`, fill: [blanks.indexOf(i)], lit: [] });
        i++; continue;
      }
      // a run of given numbers
      let j = i; while (j < n && !isB(j)) j++;
      const run = j - i, afterGap = isB(i - 1);
      for (let q = i; q < j; q++) {
        const together = run > 3 && q - i >= 2;
        if (together && q > i + 2) continue;
        if (together) {
          for (let r = q; r < j; r++) { ticks[r] = 'now'; hops.push({ from: r - 1, to: r, role: 'now', lab: ruleTxt }); }
          const list = vals.slice(q, j).map(fmt).join(', ');
          step({ text: `Keep going ${ruleTxt}: ${list}.`, say: `We keep jumping ${ruleTxt}: ${list}.`, lit: vals.slice(q, j) }, { together: true });
          break;
        }
        ticks[q] = 'now'; hops.push({ from: q - 1, to: q, role: 'now', lab: ruleTxt, check: afterGap && q === i });
        step(afterGap && q === i ? { text: `Check: ${fmt(vals[q - 1])} ${op} ${fmt(D)} = ${fmt(vals[q])}. It fits.`, say: `Check it: ${fmt(vals[q - 1])} ${op} ${fmt(D)} = ${fmt(vals[q])}. It fits the rule.`, lit: [vals[q]] }
          : { text: `${fmt(vals[q - 1])} ${op} ${fmt(D)} = ${fmt(vals[q])}.`, say: `${fmt(vals[q - 1])} ${op} ${fmt(D)} is ${fmt(vals[q])}. One jump of ${ruleTxt}.`, lit: [vals[q]] });
      }
      i = j;
    }
    // the answer stays green on the last step
    const last = views[views.length - 1]; last.final = true;
    return { kind: 'seq', vis: 'seq', vals, blanks, d, views, script, ans: blanks.map(b => fmt(vals[b])).join(', ') };
  }
  // one hop on a number line (Tim, 5 Dec: "improve our arrows"): a round arc above the line that starts on the first tick
  // and comes down onto the landing tick; a filled arrowhead pointing down with its tip just above the line (never on the
  // tick or its label); the height grows with the hop and is capped (cap) so a long hop stays in the view. Returns the
  // drawing and the top of the arc (for the rule label, centred on it).
  function hopArc(x1, x2, Y, col, sw, cap, extra) {
    const w = Math.abs(x2 - x1), h = Math.max(18, Math.min(cap, w / 2)), k = h * 4 / 3;
    const a = Math.max(5, Math.min(7 + sw * 1.6, w / 5)), tip = Y - 3, base = tip - a * 1.5;     // the arrowhead: as wide as the stroke allows, tip above the line; a short hop (one unit) gets a smaller head, so the head never covers the hop (L5, 13 Dec)
    const yEnd = base + 2, ky = Math.max(0, (Y - yEnd));
    const d = `M${x1.toFixed(1)},${Y} C${x1.toFixed(1)},${(Y - k).toFixed(1)} ${x2.toFixed(1)},${(Y - k).toFixed(1)} ${x2.toFixed(1)},${(Y - ky).toFixed(1)}`;
    const head = `<path class="ps-ah" d="M${x2.toFixed(1)},${tip} L${(x2 - a).toFixed(1)},${base.toFixed(1)} L${(x2 + a).toFixed(1)},${base.toFixed(1)} Z" fill="${col}" stroke="${col}" stroke-width="2" stroke-linejoin="round"/>`;
    return { svg: `<path d="${d}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round"${extra || ''}/>` + head, top: Y - h - sw / 2, h };
  }
  function drawSeq(p, st) {
    const v = p.views[st.k] || p.views[p.views.length - 1], n = p.vals.length;
    const H = 260, L0 = 70, R0 = 930, X = i => L0 + (n > 1 ? i * (R0 - L0) / (n - 1) : (R0 - L0) / 2), Y = 160;
    let s = svgOpen(H, 'ps-hops ps-seq', 'number line');
    s += `<line x1="${L0 - 40}" y1="${Y}" x2="${R0 + 40}" y2="${Y}" stroke="${C.line}" stroke-width="4"/>`;
    if (v.rule) s += T(16, 36, 'rule: ' + v.rule, ` font-size="28" font-weight="700" fill="${C.given}"`);
    const fin = !!(st.final);
    v.hops.forEach(h => {
      const x1 = X(h.from), x2 = X(h.to), mx = (x1 + x2) / 2;
      const role = h.role === 'res' || (fin && h.ans) ? 'res' : h.role;
      const col = role === 'now' ? C.now : role === 'res' ? C.res : role === 'dash' ? C.done : C.given, sw = role === 'now' ? 6 : 5;
      const arc = hopArc(x1, x2, Y, col, sw, 80, `${role === 'dash' ? ' stroke-dasharray="14 10"' : ''} class="ps-hop${role === 'now' ? ' ps-now' : ''}${role === 'dash' ? ' ps-predict' : ''}"`);
      s += arc.svg;
      s += role === 'now' ? tag(mx, arc.top - 12, h.lab, 'now', 28) : T(mx, arc.top - 8, h.lab, ` text-anchor="middle" font-size="26" font-weight="700" fill="${col}"`);
    });
    Object.keys(v.ticks).forEach(k => {
      const i = +k, x = X(i), role = v.ticks[k] === 'now' ? (p.blanks.includes(i) ? 'resnow' : 'givennow') : v.ticks[k];
      s += `<line x1="${x}" y1="${Y - 16}" x2="${x}" y2="${Y + 16}" stroke="${C.line}" stroke-width="4"/>`;
      if (role === 'q') { s += `<rect x="${x - 34}" y="${Y + 26}" width="68" height="50" rx="10" fill="#fff" stroke="${C.now}" stroke-width="4" stroke-dasharray="8 6"/>` + T(x, Y + 64, '?', ` text-anchor="middle" font-size="34" font-weight="700" fill="${C.nowText}"`); return; }
      s += tag(x, Y + 62, fmt(p.vals[i]), role, 30);
    });
    return s + '</svg>';
  }

  /* base-ten counting: the pieces counted one per Next (100, 200, 300; 310 ... 360; 361 ... 364), the place value chart
     filling as each place is counted; on the problem's own picture when it has one (jars of 100, rods, cubes, counters),
     else the pieces drawn big in the site's base-ten look (style A: green flats, yellow rods, red cubes, 3D faces) */
  const B10V = [100, 10, 1], B10W = ['hundred', 'ten', 'one'], B10C = [['#8cc63f', '#b5df7c', '#6b9e2a', '#4d7a1c'], ['#f2c300', '#ffe066', '#c29c00', '#8a6d00'], ['#d62828', '#ef6b6b', '#a51d1d', '#6e1210']];
  const B10T = ['#d6ecd0', '#fdeebd', '#f8cfca'];
  function b10Value(o) {
    const l = String(o.label || '').replace(/[,\s]/g, '');
    if (/^(1|10|100)$/.test(l)) return +l;
    if (o.color === 'green') return 100; if (o.color === 'yellow' || o.color === 'orange') return 10; if (o.color === 'red' || o.color === 'pink') return 1;
    return null;
  }
  function chartPieces(pic, N) {
    const O = pic.objs, H = { hundreds: 100, tens: 10, ones: 1 }, out = [];
    const heads = O.filter(o => H[String(o.label || '').trim().toLowerCase()]);
    if (heads.length < 2) return null;
    for (const h of heads) {
      const v = H[h.label.trim().toLowerCase()], cx = h.x + h.w / 2;
      const col = O.filter(o => o !== h && o.y >= h.y + h.h * 0.5 && o.x <= cx && o.x + o.w >= cx).sort((a, b) => a.y - b.y)[0];
      if (!col) continue;
      const inside = (pic.parts || []).filter(q => q.x >= col.x - 1 && q.y >= col.y - 1 && q.x + q.w <= col.x + col.w + 1 && q.y + q.h <= col.y + col.h + 1 && q.w * q.h < col.w * col.h * 0.5);
      inside.forEach(q => out.push({ v, box: q }));
    }
    return out.length && out.reduce((a, x) => a + x.v, 0) === N ? out.sort((a, b) => b.v - a.v) : null;
  }
  function b10Of(src, P, A, keys) {
    const low = P.toLowerCase();
    let N = keys.length === 1 && /^\d[\d,]*$/.test(keys[0]) ? +String(keys[0]).replace(/,/g, '') : null;
    if (N == null && !keys.length) { const a = ansCore(A).replace(/,/g, ''); if (/^\d+$/.test(a)) N = +a; }
    // "□ hundreds □ tens □ ones. The number is □": a box per place, then the number (the places' boxes fill as each is counted)
    let boxAt = null;
    if (N == null && keys.length >= 3 && keys.length <= 4 && keys.every(k => /^\d+$/.test(k))) {
      const ks = keys.map(Number), last = ks[ks.length - 1], ds = ks.slice(0, -1);
      if (ds.every(d => d < 10) && +ds.join('') === last && /hundreds?|tens/.test(low)) { N = last; boxAt = [null, null, null]; ds.forEach((d, i) => { boxAt[3 - ds.length + i] = i; }); boxAt.n = ds.length; }
      // "□ + □ + □ = □" with the places' values (200 + 30 + 3 = 233)
      const pj = x => x >= 100 && x % 100 === 0 && x < 1000 ? 0 : x >= 10 && x % 10 === 0 && x < 100 ? 1 : x >= 1 && x < 10 ? 2 : -1;
      if (N == null && ds.every(x => pj(x) >= 0) && ds.reduce((t, x) => t + x, 0) === last && new Set(ds.map(pj)).size === ds.length && ds.every((x, i) => !i || pj(x) > pj(ds[i - 1])) && /[+]/.test(P)) {
        N = last; boxAt = [null, null, null]; ds.forEach((x, i) => { boxAt[pj(x)] = i; }); boxAt.n = ds.length; boxAt.expanded = true; }
    }
    if (N == null || N < 1 || N >= 1000 || !Number.isInteger(N)) return null;
    if (nums(P).some(x => near(x, N))) return null;
    if (/compare|greater|less|round|(?:partition|break (?:it |them )?apart)|value of|digit|more than|fewer|order|biggest|smallest|\d\s*[+×÷−-]\s*\d|which number is (not|shown in)|true or false|odd|even/.test(low)) return null;
    // the places the problem states ("4 hundreds", "3 hundred-counters, 0 ten-counters, 6 one-counters")
    const stated = [...low.matchAll(/(\d+)\s+(hundred|ten|one)s?(?:[- ]counters?)?\b/g)];
    const sum = stated.reduce((a, x) => a + +x[1] * ({ hundred: 100, ten: 10, one: 1 })[x[2]], 0);
    const counters = /counters?/.test(low);
    // the problem's own picture: every object is a piece of 100, 10 or 1, and they make N
    let own = null;
    if (src.pic && src.pic.objs.length) {
      const vs = src.pic.objs.map(b10Value);
      if (vs.every(v => v != null) && vs.reduce((a, v) => a + v, 0) === N) own = vs.map((v, i) => ({ v, box: src.pic.objs[i] }));
      // a place value chart: a column under each header ("Hundreds", "Tens", "Ones") holds that many counters or pieces
      if (!own) own = chartPieces(src.pic, N);
    }
    if (own && !own.some(x => x.v >= 10)) own = null;
    // the problem's own numbers are only the places it states (a story with other numbers is not counting pieces)
    const statedN = stated.map(x => +x[1]);
    if (!own && nums(P).some(x => !statedN.some(y => near(x, y)))) return null;
    const about = /write the number shown|count the|what number is|the number is|number shown|base[- ]?ten|\bflats?\b|\brods?\b|\bcubes?\b|blocks|counters?|hundreds?|tens\b|\bones\b|how many/.test(low);
    const b10w = /hundreds?|tens\b|\bones\b|\bflats?\b|\brods?\b|\bcubes?\b|base[- ]?ten|counters?/.test(low + ' ' + src.steps.map(s => s.text).join(' ').toLowerCase());
    if (N < 10 || /how many (hundreds|tens|ones)\b/.test(low)) return null;
    if (!own && !(stated.length && sum === N) && !(about && b10w)) return null;
    return b10Script(N, own, src.pic, counters, stated.length > 0 && sum === N && !own, boxAt);
  }
  function b10Script(N, own, pic, counters, statedOnly, boxAt) {
    const fillAt = j => boxAt && boxAt[j] != null ? { fill: [boxAt[j]] } : {};
    const dig = [Math.floor(N / 100), Math.floor(N / 10) % 10, N % 10], top = dig[0] ? 0 : dig[1] ? 1 : 2;
    // the pieces in counting order: hundreds, then tens, then ones (the picture's own objects in reading order)
    const pieces = [[], [], []];
    if (own) own.forEach((x, i) => pieces[B10V.indexOf(x.v)].push(i));
    else dig.forEach((d, j) => { for (let q = 0; q < d; q++) pieces[j].push(q); });
    const script = [], views = [], shown = [0, 0, 0], chart = [null, null, null];
    let run = 0, nowP = -1, nowSet = [];
    const snap = (extra) => views.push(Object.assign({ shown: shown.slice(), chart: chart.slice(), run, nowP, nowSet: nowSet.slice() }, extra || {}));
    const W = j => B10W[j], Ws = (j, d) => d === 1 ? W(j) : W(j) + 's', piece = j => counters ? 'counter' : own ? 'piece' : ['flat', 'rod', 'cube'][j];
    for (let j = top; j < 3; j++) {
      const d = dig[j];
      if (!d) {
        if (dig.slice(j + 1).some(x => x)) { chart[j] = 0; nowP = j; nowSet = [];
          script.push(Object.assign({ text: `No ${W(j)}s. Write 0 in the ${W(j)}s.`, say: `There are no ${W(j)}s, so we write 0 in the ${W(j)}s place.`, ask: `How many ${W(j)}s are there?` }, fillAt(j))); snap(); }
        continue;
      }
      for (let q = 0; q < d; q++) {
        const together = d > 5 && q >= 2;
        const upto = together ? d : q + 1, from = q;
        const vals = []; for (let r = from; r < upto; r++) vals.push(run + (r - from + 1) * B10V[j]);
        run = vals[vals.length - 1]; shown[j] = upto; chart[j] = upto; nowP = j; nowSet = Array.from({ length: upto - from }, (_, r) => from + r);   // positions in the place (roleOf counts by position)
        const first = q === 0, lastOfPlace = upto === d, head = first ? (j === top ? `Count the ${W(j)}s. ` : `Count on the ${W(j)}s. `) : together ? 'Keep counting: ' : '';
        const tail = lastOfPlace ? ` ${d} ${Ws(j, d)}.` : '';
        const one = first ? (own ? `Each ${piece(j)} is ${fmt(B10V[j])}. ` : `One ${piece(j)} is ${fmt(B10V[j])}. `) : '';
        script.push({ text: `${head}${vals.map(fmt).join(', ')}.${tail}`, say: `${first ? one : ''}${together ? 'We count on together: ' : ''}${vals.map(fmt).join(', ')}.${tail}`,
          ask: first && j === top ? `What is one ${piece(j)} worth? How many are there?` : first ? `We have ${fmt(run - B10V[j])}. Now we count on in ${fmt(B10V[j])}s. What comes next?` : '',
          look: lastOfPlace ? { right: `${d} ${Ws(j, d)}: the ${W(j)}s digit is ${d}.`, mistake: j < 2 ? `Counting each ${piece(j)} as 1.` : '' } : null, lit: [], ...(lastOfPlace ? fillAt(j) : {}) });
        snap({ together });
        if (together) break;
      }
    }
    chart.forEach((c, j) => { if (j >= top && c == null) chart[j] = 0; });
    nowP = -1; nowSet = [];
    script.push({ text: `The number is ${fmt(N)}. Write ${fmt(N)}.`, say: `${dig.slice(top).map((d, i) => `${d} ${Ws(top + i, d)}`).join(', ')} make ${fmt(N)}. We write ${fmt(N)}.`, look: { right: fmt(N), mistake: '' }, fill: [boxAt ? boxAt.n : 0] });
    snap({ final: true });
    return { kind: 'b10', vis: own ? 'b10pic' : 'b10', N, dig, top, own: !!own, ownP: own || null, pic: own ? pic : null, pieces, counters, views, script, ans: fmt(N) };
  }
  // one base-ten piece in style A (3D faces): k 0 a flat (a slab, seen from above), 1 a rod (standing), 2 a cube
  function b10Piece(k, x, y, lab, role, big) {   // big: the size of the total under a rod or a cube
    const [f, t, sd, ln] = B10C[k], o = ' stroke="#222" stroke-width="2" stroke-linejoin="round"';
    let s = '';
    if (k === 0) {        // a flat: top face with the 10 x 10 grid, front and side faces; (x, y) is the front-left bottom corner
      const FW = 240, DX = 80, DY = 56, TH = 22, y0 = y - TH;
      s += `<path d="M${x},${y0} l${DX},${-DY} h${FW} l${-DX},${DY} z" fill="${t}"${o}/>`;
      let g = ''; for (let i = 1; i < 10; i++) { g += `M${x + FW * i / 10},${y0} l${DX},${-DY} `; g += `M${x + DX * i / 10},${y0 - DY * i / 10} h${FW} `; }
      s += `<path d="${g}" stroke="${ln}" stroke-width="1.3" fill="none"/>`;
      s += `<rect x="${x}" y="${y0}" width="${FW}" height="${TH}" fill="${f}"${o}/>`;
      let fl = ''; for (let i = 1; i < 10; i++) fl += `M${x + FW * i / 10},${y0} v${TH} `; s += `<path d="${fl}" stroke="${ln}" stroke-width="1.2"/>`;
      s += `<path d="M${x + FW},${y0} l${DX},${-DY} v${TH} l${-DX},${DY} z" fill="${sd}"${o}/>`;
      if (lab != null) s += tag(x + FW + DX + 58, y0 - DY / 2 + 22, lab, role, 30);
      return s;
    }
    if (k === 1) {        // a rod: 10 cubes tall, front face, top and side; (x, y) bottom-left
      const RW = 34, RH = 300, DX = 12, DY = 10, y0 = y - RH;
      s += `<path d="M${x},${y0} l${DX},${-DY} h${RW} l${-DX},${DY} z" fill="${t}"${o}/>`;
      s += `<path d="M${x + RW},${y0} l${DX},${-DY} v${RH} l${-DX},${DY} z" fill="${sd}"${o}/>`;
      s += `<rect x="${x}" y="${y0}" width="${RW}" height="${RH}" fill="${f}"${o}/>`;
      let g = ''; for (let i = 1; i < 10; i++) g += `M${x},${y0 + RH * i / 10} h${RW} `; s += `<path d="${g}" stroke="${ln}" stroke-width="1.4"/>`;
      if (lab != null) s += tag(x + RW / 2 + 6, y + 44, lab, role === 'done' ? 'given' : role, big || 24);
      return s;
    }
    const CW = 40, DX = 10, DY = 9, y0 = y - CW;   // a cube
    s += `<path d="M${x},${y0} l${DX},${-DY} h${CW} l${-DX},${DY} z" fill="${t}"${o}/>`;
    s += `<path d="M${x + CW},${y0} l${DX},${-DY} v${CW} l${-DX},${DY} z" fill="${sd}"${o}/>`;
    s += `<rect x="${x}" y="${y0}" width="${CW}" height="${CW}" fill="${f}"${o}/>`;
    if (lab != null) s += tag(x + CW / 2 + 4, y + 42, lab, role === 'done' ? 'given' : role, big || 24);
    return s;
  }
  // a place value counter (100, 10, 1) in the slides' colours
  function b10Counter(k, cx, cy, lab, role) {
    const col = ['#3f9b3a', '#f2b705', '#e04a3a'][k], r = 34;
    let s = `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col}" stroke="#222" stroke-width="2.5"/>` + T(cx, cy + 10, fmt(B10V[k]), ` text-anchor="middle" font-size="${k ? 28 : 24}" font-weight="700" fill="${k === 1 ? '#222' : '#fff'}" stroke-width="0"`);
    if (lab != null) s += tag(cx, cy + r + 34, lab, role, 24);
    return s;
  }
  function drawB10(p, st) {
    const v = p.views[st.k] || p.views[p.views.length - 1], fin = !!v.final;
    // the running totals of the pieces counted so far
    const runOf = [], dig = p.dig; let acc = 0;
    for (let j = p.top; j < 3; j++) { runOf[j] = []; for (let q = 0; q < dig[j]; q++) { acc += B10V[j]; runOf[j].push(acc); } }
    const roleOf = (j, q) => fin && j === lastPlace && q === dig[j] - 1 ? 'res' : v.nowP === j && v.nowSet.includes(q) ? 'now' : 'done';
    const lastPlace = [2, 1, 0].find(j => dig[j]);
    // the left part: the pieces (drawn) or the problem's own picture; the right part: the chart and the total
    let left = '', LW = 0, LH = 0, pvb = null;
    if (!p.own) {
      let x = 20; const base = p.counters ? 0 : 420; const parts = [];
      for (let j = p.top; j < 3; j++) {
        if (!dig[j]) continue;
        let g = '';
        if (p.counters) {
          const per = 3, rows = Math.ceil(dig[j] / per);
          for (let q = 0; q < v.shown[j]; q++) g += b10Counter(j, x + 40 + (q % per) * 84, 50 + Math.floor(q / per) * 118, q === v.shown[j] - 1 || roleOf(j, q) !== 'done' ? fmt(runOf[j][q]) : null, roleOf(j, q));
          for (let q = v.shown[j]; q < dig[j]; q++) g += `<circle cx="${x + 40 + (q % per) * 84}" cy="${50 + Math.floor(q / per) * 118}" r="34" fill="none" stroke="#c9d3e0" stroke-width="2" stroke-dasharray="6 6"/>`;
          LH = Math.max(LH, rows * 118 + 20); x += Math.min(per, dig[j]) * 84 + 40;
        } else if (j === 0) {          // flats stacked one on another, the running total beside each
          for (let q = 0; q < v.shown[0]; q++) g += b10Piece(0, x, base - q * 44, fmt(runOf[0][q]), roleOf(0, q));
          LH = Math.max(LH, base + 50); x += 240 + 80 + 120;
        } else if (j === 1) {          // rods side by side
          for (let q = 0; q < v.shown[1]; q++) g += b10Piece(1, x + q * 52, base, (q === v.shown[1] - 1 || roleOf(1, q) !== 'done') ? fmt(runOf[1][q]) : null, roleOf(1, q), v.nowP === 1 && v.nowSet.length > 1 ? 24 : 34);
          LH = Math.max(LH, base + 60); x += Math.max(1, dig[1]) * 52 + 50;
        } else {                       // cubes in rows of 5
          for (let q = 0; q < v.shown[2]; q++) g += b10Piece(2, x + (q % 5) * 64, base - (Math.ceil(dig[2] / 5) - 1 - Math.floor(q / 5)) * 100, (q === v.shown[2] - 1 || roleOf(2, q) !== 'done') ? fmt(runOf[2][q]) : null, roleOf(2, q), v.nowP === 2 && v.nowSet.length > 1 ? 24 : 34);   // the rows go down, so the last total stands under them
          LH = Math.max(LH, base + 60); x += Math.min(5, dig[2]) * 64 + 30;
        }
        parts.push(g);
      }
      LW = x; left = `<g class="ps-b10">${parts.join('')}</g>`;
      // the pieces' own height (the stack of flats, the rods, the rows of cubes), not the room for more
      const topY = p.counters ? 0 : Math.min(...[0, 1, 2].filter(j => j >= p.top && dig[j]).map(j => j === 0 ? base - (dig[0] - 1) * 44 - 22 - 56 - 30 : j === 1 ? base - 300 - 40 : base - Math.floor((dig[2] - 1) / 5) * 100 - 90));
      pvb = [0, topY, Math.max(LW, 300), Math.max(LH - topY, 200)];
    } else {
      const [x0, y0, W, H0] = p.pic.vb, U = Math.max(W, H0) / 100, m = U * 4, O = p.pic.objs;
      let g = p.pic.inner;
      const pad = U * 1.4;
      const inOne = [0, 1, 2].map(j => (p.pieces[j] || []).some((a, i) => p.pieces[j].some((b, z) => { if (z <= i) return false; const A = p.ownP[a].box, B = p.ownP[b].box, t = 2 * pad + U; return A.x < B.x + B.w + t && B.x < A.x + A.w + t && A.y < B.y + B.h + t && B.y < A.y + A.h + t; })));
      for (let j = p.top; j < 3; j++) if (inOne[j] && v.shown[j]) {   // one ring round all of them
        const B = p.pieces[j].slice(0, v.shown[j]).map(oi => p.ownP[oi].box), x1 = Math.min(...B.map(b => b.x)), y1 = Math.min(...B.map(b => b.y)), x2 = Math.max(...B.map(b => b.x + b.w)), y2 = Math.max(...B.map(b => b.y + b.h)), role = roleOf(j, v.shown[j] - 1);
        g += `<rect class="ps-ring" x="${(x1 - pad).toFixed(1)}" y="${(y1 - pad).toFixed(1)}" width="${(x2 - x1 + 2 * pad).toFixed(1)}" height="${(y2 - y1 + 2 * pad).toFixed(1)}" rx="${(pad * 1.5).toFixed(1)}" fill="none" stroke="${role === 'now' ? C.now : role === 'res' ? C.res : C.given}" stroke-width="${(role === 'done' ? U * 0.5 : U * 1).toFixed(1)}"/>`;
      }
      for (let j = p.top; j < 3; j++) p.pieces[j].forEach((oi, q) => {
        if (q >= v.shown[j]) return; const o = p.ownP[oi].box, role = roleOf(j, q);
        const col = role === 'now' ? C.now : role === 'res' ? C.res : C.given;
        if (!inOne[j]) g += `<rect class="ps-ring" x="${(o.x - pad).toFixed(1)}" y="${(o.y - pad).toFixed(1)}" width="${(o.w + 2 * pad).toFixed(1)}" height="${(o.h + 2 * pad).toFixed(1)}" rx="${(Math.min(o.w, o.h) / 5 + pad).toFixed(1)}" fill="none" stroke="${col}" stroke-width="${(role === 'done' ? U * 0.5 : U * 1).toFixed(1)}"/>`;
        // the running total under it, only where it is not printed on another piece (the total beside the chart always shows it)
        const ly = o.y + o.h + pad, lw = fmt(runOf[j][q]).length * U * 1.3, onOther = p.ownP.some((z, zi) => zi !== oi && z.box && z.box.x < o.x + o.w / 2 + lw && z.box.x + z.box.w > o.x + o.w / 2 - lw && z.box.y < ly + U * 5 && z.box.y + z.box.h > ly);
        // thin pieces side by side (rods): only the last count of the step is printed, the counts before it would lie on it
        const cramped = p.pieces[j].some((oj, z) => { if (z <= q || z >= v.shown[j] || roleOf(j, z) === 'done') return false; const b = p.ownP[oj].box;
          return Math.abs(b.x + b.w / 2 - o.x - o.w / 2) < fmt(runOf[j][z]).length * U * 2.8 && Math.abs(b.y + b.h - o.y - o.h) < U * 5; });
        if (role !== 'done' && !onOther && !cramped) g += `<text class="ps-cnt" x="${(o.x + o.w / 2).toFixed(1)}" y="${(o.y + o.h + pad + U * 4.2).toFixed(1)}" text-anchor="middle" font-size="${(U * 4.2).toFixed(1)}"${roleTxt(role)}>${fmt(runOf[j][q])}</text>`;
      });
      left = `<g class="ps-b10">${g}</g>`; pvb = [x0 - m, y0 - m, W + 2 * m, H0 + 2 * m + U * 5];
    }
    // the chart: hundreds / tens / ones, empty until a place is counted; the running total under it
    const cols = 3 - p.top, cw = Math.min(124, 372 / cols), cx0 = (372 - cols * cw) / 2;
    let ch = '';
    for (let j = p.top; j < 3; j++) {
      const x = cx0 + (j - p.top) * cw, now = v.nowP === j;
      ch += `<rect x="${x}" y="0" width="${cw}" height="58" fill="${B10T[j]}" stroke="#9AA5B4" stroke-width="2"/>` + T(x + cw / 2, 38, B10W[j] + 's', ` text-anchor="middle" font-size="${cw < 110 ? 22 : 24}" font-weight="700" fill="#222" stroke-width="0"`);
      ch += `<rect x="${x}" y="58" width="${cw}" height="104" fill="${now ? C.nowFill : '#fff'}" stroke="${now ? C.now : '#9AA5B4'}" stroke-width="${now ? 5 : 2}"/>`;
      if (v.chart[j] != null) ch += T(x + cw / 2, 132, String(v.chart[j]), ` text-anchor="middle" font-size="64" font-weight="700"` + roleTxt(fin ? 'res' : now ? 'now' : 'given'));
    }
    const tot = v.run ? T(0, 0, 'total', ` text-anchor="middle" font-size="26" fill="${C.done}"`) + tag(0, 66, fmt(v.run), fin ? 'res' : 'now', 54) : '';
    // the picture as big as the Steps area allows (Tim, 5 Dec): beside the chart, or across the top with the chart under
    // it, whichever draws the picture bigger in the area's shape (AREA_R: its width / height)
    const a = pvb[2] / pvb[3], R = AREA_R || 1.8, G = 30;
    let best = null;
    for (const lay of ['side', 'under']) for (let ph = 200; ph <= 2400; ph += 25) {
      const pw = a * ph, W = lay === 'side' ? pw + G + 372 : Math.max(pw, 372 + G + 240), H = lay === 'side' ? Math.max(ph, 340) : ph + G + 162;
      const k = Math.min(R / W, 1 / H), chartW = 372 * k / R;
      if (chartW < (lay === 'side' ? 0.3 : 0.4)) continue;   // the chart stays readable
      if (!best || ph * k > best.sc) best = { lay, ph, pw, W, H, sc: ph * k };
    }
    if (!best) best = { lay: 'side', ph: 440, pw: a * 440, W: a * 440 + G + 372, H: 440 };
    const { lay, ph, pw, W, H } = best;
    const px = lay === 'side' ? 0 : (W - pw) / 2, py = lay === 'side' ? (H - ph) / 2 : 0;
    const pic = `<svg x="${px.toFixed(1)}" y="${py.toFixed(1)}" width="${pw.toFixed(1)}" height="${ph.toFixed(1)}" viewBox="${pvb.map(x => (+x).toFixed(1)).join(' ')}" preserveAspectRatio="xMidYMid meet" class="ps-b10pic">${left}</svg>`;
    const cx = lay === 'side' ? pw + G : (W - (372 + G + 240)) / 2, cy = lay === 'side' ? (H - 340) / 2 : ph + G;
    const chart = `<g transform="translate(${cx.toFixed(1)},${cy.toFixed(1)})">${ch}</g>`;
    const total = tot ? `<g transform="translate(${(lay === 'side' ? cx + 186 : cx + 372 + G + 120).toFixed(1)},${(lay === 'side' ? cy + 220 : cy + 40).toFixed(1)})">${tot}</g>` : '';
    return `<svg class="ps-svg ps-b10v" viewBox="0 0 ${W.toFixed(1)} ${H.toFixed(1)}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="base-ten pieces and a place value chart" font-family="Lexend, Andika, sans-serif">${pic}${chart}${total}</svg>`;
  }

  /* ---------------------------------------------------------------- the card's own picture (Tim, 4 and 5 Dec: steps use the picture)
     A problem about its own picture ("Look at the 3 shapes", "Circle the square", "Count each plate") that has no number
     picture of its own plays on a copy of the card's picture: the objects in it are found (shapes that overlap are one
     object: a plate with its candies, a box with its word), and each step lights what it names: "count" numbers the
     objects one by one under each, "circle / find / point to" rings the object named (its word, its number, its shape,
     the tallest / most ...), "look / read / name each" outlines every object (with the shape's name for "name"); the last
     step rings the answer in green. */
  const SHAPE_W = ['triangle', 'square', 'rectangle', 'circle', 'oval', 'pentagon', 'hexagon', 'octagon', 'rhombus', 'star', 'heart', 'kite', 'trapezium', 'semicircle'];
  function picOf(vis) {
    const sv = vis && vis.querySelector('svg'); if (!sv) return null;
    const vb = sv.viewBox && sv.viewBox.baseVal && sv.viewBox.baseVal.width ? sv.viewBox.baseVal : null; if (!vb) return null;
    // measure a copy laid out off screen at one px per unit (the card may be on a slide that is not shown)
    const box = document.createElement('div'); box.style.cssText = 'position:fixed;left:-20000px;top:0;visibility:hidden;pointer-events:none';
    const c = sv.cloneNode(true); c.setAttribute('width', vb.width); c.setAttribute('height', vb.height); c.style.cssText = 'width:' + vb.width + 'px;height:' + vb.height + 'px;max-width:none;max-height:none;display:block';
    box.appendChild(c); document.body.appendChild(box);
    try {
      const R = c.getBoundingClientRect(); if (!R.width) return null;
      const kx = vb.width / R.width, ky = vb.height / R.height;
      const bb = el => { const r = el.getBoundingClientRect(); return { x: vb.x + (r.left - R.left) * kx, y: vb.y + (r.top - R.top) * ky, w: r.width * kx, h: r.height * ky }; };
      const LEAF = 'circle, ellipse, rect, polygon, polyline, path, line, text, image, use, svg';
      // the shapes drawn right in the picture; a picture inside it (a nested svg) is one shape
      // a big picture inside the picture (a nested svg over most of it) is opened up: its own shapes are the leaves
      const open = new Set([c]);
      for (let grew = true; grew;) { grew = false; c.querySelectorAll('svg').forEach(n => { if (open.has(n) || !open.has(n.parentElement.closest('svg'))) return;
        const b = bb(n); if (b.w * b.h > vb.width * vb.height * 0.3) { open.add(n); grew = true; } }); }
      const leaves = [...c.querySelectorAll(LEAF)].filter(e => !open.has(e) && open.has(e.parentElement.closest('svg')) && !e.closest('defs, clipPath, mask, marker, pattern, symbol'));
      const area = vb.width * vb.height, items = [];
      leaves.forEach(e => {
        const b = bb(e); if (b.w < 1 && b.h < 1) return;
        const tg = e.tagName.toLowerCase();
        if ((b.w * b.h > area * 0.5 && /^(rect|image)$/.test(tg)) || (b.w > vb.width * 0.9 && b.h < vb.height * 0.1 && tg !== 'text') || (b.h > vb.height * 0.6 && b.w < vb.width * 0.02 && /^(line|path|polyline)$/.test(tg))) return;     // the background, a frame, a base line
        items.push({ e, b, tag: e.tagName.toLowerCase() }); });
      if (!items.length || items.length > 400) return null;
      // the plates, pots and bar parts with nothing on them yet (dealOf fills them)
      const deep = [...c.querySelectorAll('circle, ellipse, rect, polygon, path, image, use, text')].filter(e => !e.closest('defs, clipPath, mask, marker, pattern, symbol')).slice(0, 400).map(e => ({ e, b: bb(e), tag: e.tagName.toLowerCase() })).filter(i => i.b.w * i.b.h < area * .5);
      const boxes = emptyBoxes(deep, area), dots = deep.filter(i => i.tag === 'circle' && !boxes.light(i.e)).map(i => Object.assign({ color: colorName(getComputedStyle(i.e).fill) }, i.b));
      // a chart or a grid of cells: the empty (white) cells and the axis numbers are not things to find or count
      const fillOf = e => { const f = getComputedStyle(e).fill || ''; return /^none$|rgba\([^)]*,\s*0\)/.test(f) ? 'none' : f; };
      if (items.filter(i => i.tag === 'rect').length > 12) {
        const keep = items.filter(i => i.tag !== 'rect' || !/^(none|rgb\(255, 255, 255\))$/.test(fillOf(i.e)));
        if (keep.some(i => i.tag === 'rect')) items.splice(0, items.length, ...keep);
      }
      const numT = items.filter(i => i.tag === 'text' && /^-?\d+$/.test(i.e.textContent.trim()));
      const axis = new Set(); numT.forEach(i => { const sx = numT.filter(j => Math.abs((j.b.x + j.b.w) - (i.b.x + i.b.w)) < 3), sy = numT.filter(j => Math.abs(j.b.y - i.b.y) < 3);
        if (sx.length >= 5) sx.forEach(j => axis.add(j)); if (sy.length >= 5 && sy.length === numT.length && numT.length > 6) sy.forEach(j => axis.add(j)); });
      if (axis.size) items.splice(0, items.length, ...items.filter(i => !axis.has(i)));
      if (!items.length) return null;
      // a fill's colour (a gradient: its middle stop)
      const colorOf = e => { let f = getComputedStyle(e).fill || ''; const u = /url\(["']?#([^"')]+)/.exec(f);
        if (u) { const g = c.querySelector('#' + CSS.escape(u[1])) || document.getElementById(u[1]), st = g ? [...g.querySelectorAll('stop')] : [];
          f = st.length ? getComputedStyle(st[Math.floor(st.length / 2)]).stopColor : ''; }
        return colorName(f); };
      // shapes that overlap are one object (union-find)
    const group = tol => {
      const par = items.map((_, i) => i), f = i => par[i] === i ? i : (par[i] = f(par[i]));
      const ov = (a, b) => Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) > tol && Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) > tol;
      // touching (tol < 0): only shapes of the same fill join (the blocks of one column, not the next column)
      const fl = items.map(i => i.tag === 'text' ? 'text' : fillOf(i.e)), strict = (a, b) => Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) > 0.5 && Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) > 0.5;
      for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++)
        if (tol >= 0 ? ov(items[i].b, items[j].b) : strict(items[i].b, items[j].b) || (fl[i] === fl[j] && fl[i] !== 'text' && ov(items[i].b, items[j].b))) par[f(i)] = f(j);
      const groups = {}; items.forEach((it, i) => (groups[f(i)] = groups[f(i)] || []).push(it));
      return Object.values(groups).map(g => {
        const x0 = Math.min(...g.map(i => i.b.x)), y0 = Math.min(...g.map(i => i.b.y)), x1 = Math.max(...g.map(i => i.b.x + i.b.w)), y1 = Math.max(...g.map(i => i.b.y + i.b.h));
        const label = g.filter(i => i.tag === 'text').map(i => i.e.textContent.trim()).join(' ').trim();
        const shapes = g.filter(i => i.tag !== 'text');
        // how many things are on it: the shapes that overlap each other, without the biggest one (a plate, a box) when it holds them
        let n = shapes.length, sub = shapes.length ? [shapes] : [];
        if (shapes.length > 1) { const big = shapes.reduce((m, i) => i.b.w * i.b.h > m.b.w * m.b.h ? i : m), rest = shapes.filter(i => i !== big);
          const pr = rest.map((_, i) => i), ff = i => pr[i] === i ? i : (pr[i] = ff(pr[i]));
          for (let i = 0; i < rest.length; i++) for (let j = i + 1; j < rest.length; j++) if (ov(rest[i].b, rest[j].b)) pr[ff(i)] = ff(j);
          const sg = {}; rest.forEach((it, i) => (sg[ff(i)] = sg[ff(i)] || []).push(it)); sub = Object.values(sg); n = sub.length; }
        const parts = sub.map(g2 => { const bx = g2.reduce((m, i) => i.b.w * i.b.h > m.b.w * m.b.h ? i : m);
          const X0 = Math.min(...g2.map(i => i.b.x)), Y0 = Math.min(...g2.map(i => i.b.y));
          return { x: X0, y: Y0, w: Math.max(...g2.map(i => i.b.x + i.b.w)) - X0, h: Math.max(...g2.map(i => i.b.y + i.b.h)) - Y0, color: colorOf(bx.e) }; });
        const big0 = shapes.length ? shapes.reduce((m, i) => i.b.w * i.b.h > m.b.w * m.b.h ? i : m) : null;
        return { x: x0, y: y0, w: x1 - x0, h: y1 - y0, label, n, parts, color: big0 ? colorOf(big0.e) : '', shape: shapes.length === 1 ? shapeName(shapes[0], bb) : '' };
      }).filter(o => o.w * o.h > area * 0.0008 || o.label);
    };
      // too many small pieces (cubes in a rod, the squares of a block): pieces that touch are one object too
      let objs = group(0.5); if (objs.length > 30) objs = group(-1.5); if (objs.length > 30) objs = group(-Math.max(vb.width, vb.height) * 0.012);
      if (objs.length < 1 || objs.length > 30) return null;
      // reading order: rows (by the middle), then left to right
      const hMed = objs.map(o => o.h).sort((a, b) => a - b)[Math.floor(objs.length / 2)];
      objs.sort((a, b) => Math.abs((a.y + a.h / 2) - (b.y + b.h / 2)) > hMed * 0.6 ? (a.y + a.h / 2) - (b.y + b.h / 2) : a.x - b.x);
      const parts = [].concat(...objs.map(o => o.parts)).filter(q => q.w * q.h > area * 0.0004);
      parts.sort((a, b) => Math.abs((a.y + a.h / 2) - (b.y + b.h / 2)) > Math.min(a.h, b.h) * 0.6 ? (a.y + a.h / 2) - (b.y + b.h / 2) : a.x - b.x);
      objs.forEach(o => { delete o.parts; });
      return { vb: [vb.x, vb.y, vb.width, vb.height], inner: sv.innerHTML, objs, parts, boxes: boxes.list, dots };
    } catch (e) { return null; } finally { box.remove(); }
  }
  function emptyBoxes(items, area) {
    const light = e => { const c = getComputedStyle(e), f = c.fill || ''; if (/^none$|rgba\([^)]*,\s*0\)/.test(f)) return true; const m = /rgba?\((\d+)[, ]+(\d+)[, ]+(\d+)/.exec(f); return !!m && Math.min(+m[1], +m[2], +m[3]) > 205; };
    const round = i => /^(circle|ellipse)$/.test(i.tag), box = items.filter(i => (round(i) || i.tag === 'rect') && light(i.e) && i.b.w > 3 && i.b.h > 3);
    const inside = (i, o) => { const x = i.b.x + i.b.w / 2, y = i.b.y + i.b.h / 2; return x > o.b.x && x < o.b.x + o.b.w && y > o.b.y && y < o.b.y + o.b.h; };
    // a rim (a second light oval or box on the same middle) does not make a plate full
    const rim = (i, o) => box.includes(i) && Math.abs(i.b.x + i.b.w / 2 - o.b.x - o.b.w / 2) < o.b.w * .06 && Math.abs(i.b.y + i.b.h / 2 - o.b.y - o.b.h / 2) < o.b.h * .06;
    const list = box.filter(o => o.b.w * o.b.h > area * .01 && !items.some(i => i !== o && inside(i, o) && !rim(i, o))).map(o => ({ x: o.b.x, y: o.b.y, w: o.b.w, h: o.b.h, round: round(o) }));
    return { list, light };
  }
  // a fill colour's everyday name (for "Find a red button", "Count the blue ones")
  const COLW = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink', 'brown', 'black', 'white', 'grey', 'gray'];
  function colorName(f) {
    const m = /rgba?\(\s*(\d+)[,\s]+(\d+)[,\s]+(\d+)(?:[,\s/]+([\d.]+))?/.exec(f || ''); if (!m || (m[4] != null && +m[4] < 0.3)) return '';
    const r = m[1] / 255, g = m[2] / 255, b = m[3] / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn;
    if (d < 0.12) return l > 0.85 ? 'white' : l < 0.2 ? 'black' : 'grey';
    let h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h = (h * 60 + 360) % 360;
    if ((h < 15 || h >= 330) && l > 0.6) return 'pink';
    if (h < 15 || h >= 345) return 'red';
    if (h < 45) return l < 0.4 ? 'brown' : 'orange';
    if (h < 70) return 'yellow';
    if (h < 170) return 'green';
    if (h < 255) return 'blue';
    if (h < 300) return 'purple';
    return 'pink';
  }
  function shapeName(it, bb) {
    if (it.tag === 'svg' && bb) {           // a small picture of one shape: its biggest shape
      const k = [...it.e.querySelectorAll('circle, ellipse, rect, polygon, polyline')].map(e => ({ e, tag: e.tagName.toLowerCase(), b: bb(e) })).sort((a, b) => b.b.w * b.b.h - a.b.w * a.b.h)[0];
      return k ? shapeName(k) : '';
    }
    const e = it.e, t = it.tag, b = it.b, sq = Math.abs(b.w - b.h) <= Math.max(b.w, b.h) * 0.08;
    if (t === 'circle') return 'circle';
    if (t === 'ellipse') return sq ? 'circle' : 'oval';
    if (t === 'rect') return sq ? 'square' : 'rectangle';
    if (t === 'polygon' || t === 'polyline') { const n = ((e.getAttribute('points') || '').trim().split(/[\s,]+/).length / 2) | 0;
      return ({ 3: 'triangle', 4: sq ? 'square' : 'rectangle', 5: 'pentagon', 6: 'hexagon', 8: 'octagon', 10: 'star' })[n] || ''; }
    return '';
  }
  // what each step does on the picture
  function picActs(pic, steps, ans) {
    const O = pic.objs, all = O.map((_, i) => i), acts = [];
    let lastRing = [], lastP = false;
    const norm = s => String(s || '').toLowerCase().replace(/[“”"'‘’.,!?:;]/g, ' ').replace(/\s+/g, ' ').trim();
    const byLabel = toks => all.filter(i => O[i].label && toks.some(t => norm(O[i].label) === t));
    // "circle" the verb ("Circle the square", "Circle 5") is not the shape
    const noVerb = t => t.replace(/(^|[.!?]\s*)circle\b/g, '$1').replace(/\bcircle(?=\s+(the|a|an|both|all|each|it|them|one|your|true|false|yes|no|\d|[“"‘']))/g, '');
    const SIDES = { triangle: 3, square: 4, rectangle: 4, rhombus: 4, kite: 4, trapezium: 4, pentagon: 5, hexagon: 6, octagon: 8 };
    const byShape = t => { t = noVerb(t); const w = SHAPE_W.filter(s => new RegExp('\\b' + s + 's?\\b').test(t)); if (w.length) return all.filter(i => w.includes(O[i].shape));
      const sd = /(\d+)\s+(?:straight\s+)?sides/.exec(t); if (sd) { const r = all.filter(i => SIDES[O[i].shape] === +sd[1]); return /all the same|equal/.test(t) ? r.filter(i => O[i].shape !== 'rectangle') : r; }
      if (/\bno (straight )?sides|curved?\b|round\b/.test(t)) return all.filter(i => /circle|oval|semicircle/.test(O[i].shape));
      return []; };
    const most = t => { const m = /\b(tallest|highest|longest|biggest|largest|most|shortest|lowest|smallest|fewest|least)\b/.exec(t); if (!m) return [];
      const k = m[1], v = i => /tall|high|short|low/.test(k) ? O[i].h : /long/.test(k) ? O[i].w : /most|fewest|least/.test(k) ? O[i].n : O[i].w * O[i].h;
      const big = /tallest|highest|longest|biggest|largest|most/.test(k), best = big ? Math.max(...all.map(v)) : Math.min(...all.map(v));
      const r = all.filter(i => Math.abs(v(i) - best) < 0.5); return r.length < all.length ? r : []; };
    // base ten: rods (tens) are long, cubes (ones) small and square, flats (hundreds) big and square
    const byKind = t => { const sq = i => Math.abs(O[i].w - O[i].h) <= Math.max(O[i].w, O[i].h) * 0.25, A0 = i => O[i].w * O[i].h;
      const maxA = Math.max(...all.map(A0));
      let r = /\b(rods?|tens|sticks?|towers?)\b/.test(t) ? all.filter(i => Math.max(O[i].w, O[i].h) > 3 * Math.min(O[i].w, O[i].h))
        : /\b(cubes?|ones)\b/.test(t) ? all.filter(i => sq(i) && A0(i) < maxA * 0.2)
        : /\b(flats?|hundreds)\b/.test(t) ? all.filter(i => sq(i) && A0(i) >= maxA * 0.5) : [];
      return r.length && r.length < all.length ? r : []; };
    const NW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
    const numWords = l => l.concat(l.map(x => NW[+x] || (NW.indexOf(x) >= 0 ? String(NW.indexOf(x)) : '')).filter(Boolean));
    const quoted = t => [...t.matchAll(/[“"‘']([^”"’']{1,20})[”"’']/g)].map(m => norm(m[1]));
    const PP = pic.parts || [];
    // colour words: the objects of that colour (a red button), else the things on them (the red counters on a plate)
    const colorParts = t => { const w = COLW.filter(c => new RegExp('\\b' + c + '\\b').test(t)).map(c => c === 'gray' ? 'grey' : c);
      if (!w.length) return null; const ro = all.filter(i => w.includes(O[i].color)); if (ro.length && ro.length < all.length) return { objs: ro };
      const r = PP.map((_, i) => i).filter(i => w.includes(PP[i].color)); return r.length && (r.length < PP.length || PP.length === 1) ? { objs: r, p: true } : null; };
    const target = (raw, k) => {
      const t = raw.toLowerCase(), tn = norm(raw);
      let r = byLabel(quoted(raw)); if (r.length) return r;
      // a word or number after the verb ("Circle 5", "Find the word for 3" -> labels "3" or "three")
      const after = /\b(?:circle|find|choose|point to|(?:tick|check(?: off)?)|colou?r|ring|pick|show)\s+(?:the\s+)?(?:word\s+for\s+|number\s+)?([a-z0-9]+)/.exec(tn);
      if (after) { r = byLabel(numWords([after[1]])); if (r.length) return r; }
      r = byLabel(nums(raw).map(String).concat((tn.match(/\b(zero|one|two|three|four|five|six|seven|eight|nine|ten)\b/g) || []))); if (r.length && r.length < all.length) return r;
      r = most(t); if (r.length) return r;
      r = byKind(t); if (r.length) return r;
      // a set by its place: the top / bottom row, the left / right side
      const cy = i => O[i].y + O[i].h / 2, cx = i => O[i].x + O[i].w / 2, my = (Math.min(...all.map(cy)) + Math.max(...all.map(cy))) / 2, mx = (Math.min(...all.map(cx)) + Math.max(...all.map(cx))) / 2;
      const pl = /\b(top|bottom|left|right)\b(?:\s+(?:set|row|group|one|line|side))?/.exec(t);
      if (pl) { r = all.filter(i => pl[1] === 'top' ? cy(i) < my : pl[1] === 'bottom' ? cy(i) > my : pl[1] === 'left' ? cx(i) < mx : cx(i) > mx); if (r.length && r.length < all.length) return r; }
      r = byShape(t); if (r.length && r.length < all.length) return r;
      if (/\b(both|them|it|that one|this one)\b/.test(t) && lastRing.length && !lastP) return lastRing;
      // "one has 3": the object with that many parts
      const n = nums(raw); if (n.length === 1 && O.some(o => o.n > 1)) { r = all.filter(i => O[i].n === n[0]); if (r.length && r.length < all.length) return r; }
      return [];
    };
    // a solid's flat drawing is not its name (a cuboid was named "rectangle", 22 Dec)
    const SOLID = /\b(solids?|3d|3-d|cubes?|(?:cuboid|rectangular prism)s?|cones?|pyramids?|prisms?|cylinders?|spheres?)\b/i.test(steps.map(s => s.text || '').join(' '));
    // "Name each angle", "Name the parts": the shapes' names are written only when the steps or the answer say one of them (an
    // angle's dot was named "circle" and its letter card "rectangle", 23 Dec)
    const SAID = noVerb((steps.map(x => x.text || '').join('. ') + '. ' + (ans || '')).toLowerCase()), NAMED = O.some(o => o.shape && new RegExp('\\b' + o.shape + 's?\\b').test(SAID));
    // "Count ..." with nothing named in the picture: only real things get a number. Words, letters and headings in the
    // picture (N, E, S, W, "Tally") never do, and sides, faces or minutes are not the objects (22 Dec): those are outlined
    const countAll = (raw, t) => {
      const plain = all.filter(i => !O[i].label), part = /\b(sides?|corners?|faces?|edges?|vert(?:ex|ices)|angles?|minutes?|hours?|turns?|clockwise)\b/.test(t);
      if (!part && plain.length === all.length) return { type: 'count', objs: all };
      const said = nums(raw).concat(nums(ans)); if (!part && plain.length > 1 && said.includes(plain.length)) return { type: 'count', objs: plain };
      return { type: 'all', objs: plain.length ? plain : all };
    };
    steps.forEach((s, k) => {
      const raw = (s.text || '') + ' ' + (s.change || ''), t = raw.toLowerCase(), last = k === steps.length - 1;
      let a = { type: 'none', objs: [] };
      const cp = colorParts(t);
      // "Write each count" is about a number already found, not "count these"
      if (/\bcount/.test(t.replace(/\b(?:each|the|your|its|this|that) counts?\b/g, ''))) { const sh = byKind(t).length ? byKind(t) : /\b(them|these|those)\b/.test(t) && lastRing.length > 1 && !lastP ? lastRing : byShape(t);
        a = cp ? { type: 'count', objs: cp.objs, p: cp.p } : sh.length > 1 ? { type: 'count', objs: sh } : all.length === 1 && PP.length > 1 ? { type: 'count', objs: PP.map((_, i) => i), p: true } : countAll(raw, t); }
      else if (cp && /\b(circle|find|choose|point|(?:tick|check(?: off)?)|ring|pick|look|show|which|where|colou?r)\b/.test(t)) a = { type: 'ring', objs: cp.objs, p: cp.p };
      else if (/\b(circle|find|choose|point to|(?:tick|check(?: off)?)|colou?r|ring|pick|which|match|is it)\b/.test(t)) { const r = target(raw, k); if (r.length) a = { type: 'ring', objs: r }; else if (/\bpoint to the parts|each\b/.test(t)) a = { type: 'all', objs: all }; }
      else if (/\b(name)\b/.test(t)) a = { type: SOLID || (!NAMED && !/\bshapes?\b/.test(t)) ? 'all' : 'name', objs: all };
      else if (/\b(look|read|say|each|all|see)\b/.test(t)) { const r = target(raw, k); a = r.length ? { type: 'ring', objs: r } : { type: 'all', objs: all }; }
      else { const r = target(raw, k); if (r.length) a = { type: 'ring', objs: r }; }
      if (a.type === 'none' && cp) a = { type: 'ring', objs: cp.objs, p: cp.p };      // "Yellow: 11."
      if (last && a.type !== 'ring') { const r = target(raw + ' ' + (ans || ''), k); if (r.length) a = { type: 'ring', objs: r, keep: a }; }
      if (a.type === 'ring') { lastRing = a.objs; lastP = !!a.p; }
      const by = /\bin (2|5|10|3|4)s\b/.exec(t); if (a.type === 'count' && by) a.by = +by[1];
      // the shaded parts of two pictures, one above the other, cut into parts of a different size (halves and fourths) are never counted on as one
      if (a.type === 'count' && !a.p && /\b(parts?|shaded|numerator|denominator)\b/.test(t)) { const w = a.objs.map(i => O[i].w), y = a.objs.map(i => O[i].y); if (Math.max(...w) > 1.3 * Math.min(...w) && Math.max(...y) - Math.min(...y) > 0.8 * O[a.objs[0]].h) a = { type: 'all', objs: a.objs }; }
      // the numbers under the objects never disagree with the step ("Count the gaps: 5" over 3 objects): outline them instead
      if (a.type === 'count') { const ns = nums(raw).filter(x => Number.isInteger(x) && x > 0), tot = a.objs.length * (a.by || 1);
        // "Count on along the bottom row: 4, 5, 6" over 4 hands and an arrow (1 to 5): the last number counted must be the last number under the picture
        const run = (raw.match(/\d+(?:\s*,\s*\d+)+(?!\d)/g) || []).map(r => +r.split(',').pop()).pop();
        if ((ns.length && !ns.some(x => x === tot) || run != null && run !== tot && !raw.includes('...') && !raw.includes('…')) && !(a.by == null && ns.length >= 2 && ns.every((x, i) => x === i + 1))) a = { type: 'all', objs: a.objs, p: a.p }; }
      acts.push(a);
    });
    return acts;
  }
  /* SHARING AND GROUPING ON THE PROBLEM'S OWN PICTURE (audit 26-04a-02, 27 Dec). The plates stayed empty while the words said
     "5 in each group", and a ring went round every single counter while the words said "5 groups".
     share: { g plates, each } -> counters on every plate, one round at a time, then all of them, then plate 1 is counted
     group: { sets, size } -> a ring round each group, numbered 1, 2, 3 or with the running count 3, 6, 9
     Only when the numbers of the picture and of the steps agree; else null and the picture works as before. */
  function dealOf(pic, steps) {
    const T = steps.map(s => String(s.text || '') + ' ' + String(s.change || '')), all = T.join(' '), low = T.map(t => t.toLowerCase());
    const eq = [...all.matchAll(/(\d+) ÷ (\d+) = (\d+)/g)].map(m => m.slice(1).map(Number)).filter(([a, b, c]) => a === b * c && b > 0 && c > 0), O = pic.objs;
    // "Share equally means divide: 27 ÷ 9." and later "Each tank has 3."
    if (!eq.length) [...all.matchAll(/(\d+) ÷ (\d+)/g)].forEach(m => { const a = +m[1], b = +m[2]; if (b > 1 && a % b === 0 && new RegExp('\\b' + a / b + '\\b').test(all)) eq.push([a, b, a / b]); });
    // a number split into parts (60 ÷ 2 and 6 ÷ 2), short division, or a grid cut by lines has its own picture and its own words
    if (new Set(eq.map(e => e[0])).size > 1 || /\bunder the (division )?bar\b|\bdraw (\d+ )?lines?\b|\bL shapes?\b|\bby \d+ square\b/i.test(all)) return null;
    const same = L => L.length && Math.max(...L.map(o => o.w)) < 1.15 * Math.min(...L.map(o => o.w)) && Math.max(...L.map(o => o.h)) < 1.15 * Math.min(...L.map(o => o.h));
    // the things of one size together
    const alike = L => { const G = []; L.forEach(o => { const g = G.find(z => Math.abs(z[0].w - o.w) < .06 * o.w && Math.abs(z[0].h - o.h) < .06 * o.h); if (g) g.push(o); else G.push([o]); }); return G; };
    const plain = O.filter(o => !o.label), loose = (() => { if (!plain.length) return []; return alike(plain).sort((a, b) => b.length - a.length)[0]; })();
    // 1 shared onto the empty plates, or into the empty parts of a bar
    const dealt = /\b(deal|dealt|shared?|draw 1|put 1|1 at a time|around)\b/;
    for (const [a, b, c] of eq.slice(-1)) {
      const P = alike(pic.boxes || []).filter(L => L.length === b).sort((x, y) => y[0].w * y[0].h - x[0].w * x[0].h)[0];
      if (!P || b < 2 || /\b(circle|ring) \d+\b|\bgroups of\b/i.test(all) && !dealt.test(low.join(' '))) continue;
      const deals = low.some(t => dealt.test(t) || /\bcount 1 (box|group|plate|part|bag|pot|team)\b/.test(t)), num = c > 12 || !deals || /\bput 1 ten\b/i.test(all); let lev = 0, seen = false;
      const at = low.map((t, k) => { const last = k === T.length - 1;
        if (num) { if (last || new RegExp('\\b(write|put|try|draw) ' + c + ' (in|on) (each|every)\\b').test(t) || /\bfind 1 part\b/.test(t) || new RegExp('\\beach (part|group|plate|box) (is|has|gets) ' + c + '\\b').test(t)) lev = c; return lev; }
        if (lev === c) return lev;
        if (dealt.test(t) && !seen && !/^(so|share equally means)\b/.test(t) && !/\bcount (1|one|the)\b|\buntil\b|\bstop\b|\bnone\b|\ball \d+/.test(t)) { seen = true; lev = 1; }
        else if (seen || last || /\bcount 1 (box|group|plate|part|bag|pot|team)\b/.test(t) || dealt.test(t) && !/^share equally means/.test(t) && /\bcount\b|\buntil\b|\bstop\b|\bnone\b|\ball \d+/.test(t)) { seen = true; lev = c; }
        return lev; });
      // the counters that wait above the plates fade as they are dealt
      const wait = [loose].concat(alike(pic.dots || [])).find(L => L.length === a && L.every(o => !P.some(z => o.x < z.x + z.w && o.x + o.w > z.x && o.y < z.y + z.h && o.y + o.h > z.y))) || [];
      return { kind: 'share', P: P.slice().sort((x, y) => Math.abs(x.y - y.y) > x.h / 2 ? x.y - y.y : x.x - y.x), each: c, num, at, used: wait, count: low.map(t => /\bcount (1|one|the \w+ (in|on) (1|one))\b/.test(t)) };
    }
    // 2 rings round equal groups of the loose counters. Tens and ones: a group of 12 is 1 ten and 2 ones, both rings with the same number
    const tens = O.filter(o => o.label === '10'), ones = O.filter(o => o.label === '1'), e10 = eq.find(e => e[0] === tens.length * 10 + ones.length && tens.length === e[2] && ones.length === (e[1] - 10) * e[2]);
    if (e10 && tens.length > 1 && ones.length) { const u = e10[1] - 10, sets = tens.map((t, i) => [t].concat(ones.slice(i * u, i * u + u))); let n = 0;
      const at = low.map((t, k) => (n = /\buntil\b|\bhow many groups\b/.test(t) || k === T.length - 1 ? sets.length : /\bmake a group\b/.test(t) ? Math.max(1, n) : n));
      return { kind: 'group', sets, over: [], at, tags: at.map((v, k) => v > 1 && !/\buntil\b/.test(low[k]) ? 'n' : ''), left: [], split: true }; }
    if (loose.length < 4 || !same(loose)) return null;
    const rows = []; loose.slice().sort((x, y) => x.y - y.y).forEach(o => { const r = rows[rows.length - 1]; if (r && Math.abs(r[0].y - o.y) < o.h / 2) r.push(o); else rows.push([o]); }); rows.forEach(r => r.sort((x, y) => x.x - y.x));
    const N = loose.length, R = rows.length, W = rows[0].length, full = rows.every(r => r.length === W), pairs = !eq.length && /\b(in pairs|(around|round) each pair)\b/i.test(all) && /\b(loop|ring|circle)\b/i.test(all) && new RegExp('\\b' + N + ' (dots|counters)\\b').test(all);
    const E = eq.find(e => e[0] === N), byRow = !!E && /\brows?\b/i.test(all) && full && R > 1 && (E[1] === R || E[1] === W);
    if (!E && !pairs) return null;
    const ringing = /\b(circle|ring) (\d|groups?|each|every)|\b(circled|ringed|loop|groups? of|put a ring)\b/i.test(all), shared = !!E && !ringing && /\b(share|deal)/i.test(all);
    if (!byRow && !pairs && !ringing && !shared) return null;
    const size = pairs ? 2 : byRow ? W : shared ? E[2] : E[1]; if (size < 2) return null;
    let sets = null, over = [];
    if (byRow || shared && full && R === E[1]) sets = rows;
    else if (R === size && full) sets = rows[0].map((_, i) => rows.map(r => r[i]));
    else if (pairs && R === 2 && Math.abs(rows[1][0].x - rows[0][0].x) < rows[0][0].w / 2) { sets = rows[1].map((o, i) => [rows[0][i], o]); over = rows[0].slice(rows[1].length); }
    else if (rows.every(r => r.length % size === 0)) sets = [].concat(...rows.map(r => Array.from({ length: r.length / size }, (_, i) => r.slice(i * size, i * size + size))));
    else if (full) for (let h = Math.min(R, size); h > 1 && !sets; h--) { const w = size / h; if (R % h || !Number.isInteger(w) || W % w) continue;
      sets = []; for (let y = 0; y < R; y += h) for (let x = 0; x < W; x += w) sets.push([].concat(...rows.slice(y, y + h).map(r => r.slice(x, x + w)))); }
    if (!sets) return null;
    let on = false, one = false;
    const at = low.map((t, k) => { if (!on && (byRow ? /\brows?\b|÷/ : shared ? /\b(share|deal)/ : /\b(circle|ring|loop|make|count)\b/).test(t)) {
      const nx = low[k + 1] || ''; one = !byRow && !pairs && /\b(circle|ring) \d+\b/.test(t) && !/\bmore\b|\buntil\b|:|\bat a time\b/.test(t) && /\bmore\b|\buntil\b/.test(nx); on = true; return one ? 1 : sets.length; }
      return on || k === T.length - 1 ? sets.length : 0; });
    // the numbers on the rings: the running count while the step counts in 3s, else 1, 2, 3
    const run = Array.from({ length: sets.length }, (_, i) => (i + 1) * size).join(', '), tags = low.map((t, k) => at[k] < 2 ? '' : t.includes(run) ? 'run' : /\bcount\b|\brows?: \d|^so\b/.test(t) && !pairs && !shared ? 'n' : '');
    // "4 columns of 3" of the same array: that step rings the columns
    const cols = byRow ? low.map(t => /\bcolumns?\b/.test(t) && !/\brows?\b/.test(t)) : [], up = cols.some(Boolean) ? rows[0].map((_, i) => rows.map(r => r[i])) : null;
    return { kind: 'group', sets, up, cols, over, at, tags, left: low.map(t => /\bleft over\b|\bat the end\b/.test(t)) };
  }
  const DEALROWS = { 1: [1], 2: [2], 3: [1, 2], 4: [2, 2], 5: [2, 1, 2], 6: [3, 3], 7: [2, 3, 2], 8: [3, 2, 3], 9: [3, 3, 3], 10: [3, 4, 3], 11: [4, 3, 4], 12: [4, 4, 4] };
  // where the n counters of one plate lie: like the dots of a dice, inside the plate
  function dealSpots(o, n) {
    // a long flat box: one row, or two
    const wide = o.round ? 1 : o.w / o.h, rows = wide > n * .8 && n > 3 ? [n] : wide > 2.2 && n > 4 ? [Math.ceil(n / 2), Math.floor(n / 2)] : DEALROWS[n], pts = []; rows.forEach((c, r) => { for (let i = 0; i < c; i++) pts.push([i - (c - 1) / 2, (r - (rows.length - 1) / 2) * (rows.length > 2 && n === 5 ? 1 : .95)]); });
    if (n === 5 && rows.length > 2) pts.forEach(q => { q[0] *= 1.6; });
    const A = o.w / 2, B = o.h / 2, fits = d => pts.every(q => { const x = Math.abs(q[0] * d) + d * .42, y = Math.abs(q[1] * d) + d * .42; return o.round ? (x / A) ** 2 + (y / B) ** 2 <= .92 : x <= A * .92 && y <= B * .9; });
    let d = Math.min(A, B) * (n === 1 ? .9 : 1.05); while (d > .5 && !fits(d)) d *= .97;
    return pts.map(q => ({ x: o.x + A + q[0] * d, y: o.y + B + q[1] * d, r: d * .42 }));
  }
  function drawDeal(p, st, k, U, fs) {
    const D = p.deal, f1 = v => v.toFixed(1), DK = '#1A1614', FILL = { blue: '#2A6FDB', yellow: '#F2B807', green: '#2E9E5B', orange: '#F08A24', purple: '#8250C4' };
    const num = (x, y, f, t, role) => `<text class="ps-cnt" x="${f1(x)}" y="${f1(y + f * .36)}" text-anchor="middle" font-size="${f1(f)}"${roleTxt(role)}>${esc(t)}</text>`;
    // a step that is done keeps what it drew
    const kk = k >= 0 ? k : st.done.length ? Math.max(...st.done) : -1; if (kk < 0) return '';
    let h = '';
    if (D.kind === 'share') {
      const n = D.at[kk], cnt = D.count[kk] && n === D.each && k >= 0; if (!n) return '';
      if (D.num && kk === D.at.length - 1 && !st.final && k >= 0) return '';   // the answer still waits for "See the answer"
      if (D.num) { D.P.forEach(o => { h += num(o.x + o.w / 2, o.y + o.h / 2, Math.min(o.h * .6, o.w * .5), D.each, st.final ? 'res' : 'now'); }); return h; }
      D.used.slice(0, n * D.P.length).forEach(o => { h += `<rect class="ps-used" x="${f1(o.x - U * .4)}" y="${f1(o.y - U * .4)}" width="${f1(o.w + U * .8)}" height="${f1(o.h + U * .8)}" fill="#fff" opacity=".72"/>`; });
      const fill = FILL[(D.used[0] || {}).color] || '#D92B2B';
      D.P.forEach((o, j) => { dealSpots(o, D.each).slice(0, n).forEach((c, i) => { h += `<circle class="ps-dealt" cx="${f1(c.x)}" cy="${f1(c.y)}" r="${f1(c.r)}" fill="${fill}" stroke="${DK}" stroke-width="${f1(Math.max(U * .25, c.r * .1))}"/>`;
        if (cnt && !j) { const f = c.r * 1.4; h += `<text class="ps-dn" x="${f1(c.x)}" y="${f1(c.y + f * .36)}" text-anchor="middle" font-size="${f1(f)}" font-weight="800" fill="#fff">${i + 1}</text>`; } }); });
      if (cnt) { const o = D.P[0], g = U * 1.2; h += o.round ? `<ellipse class="ps-ring" cx="${f1(o.x + o.w / 2)}" cy="${f1(o.y + o.h / 2)}" rx="${f1(o.w / 2 + g)}" ry="${f1(o.h / 2 + g)}" fill="none" stroke="${C.now}" stroke-width="${f1(U * 1.1)}"/>`
        : `<rect class="ps-ring" x="${f1(o.x)}" y="${f1(o.y)}" width="${f1(o.w)}" height="${f1(o.h)}" fill="none" stroke="${C.now}" stroke-width="${f1(U * 1.1)}"/>`; }
      return h;
    }
    // the space between the counters is shared by the rings on both sides, so two rings never cross
    const L = [].concat(...D.sets), gap = (a, w) => { let g = 1e9; L.forEach(q => L.forEach(z => { const d = z[a] - q[a] - q[w]; if (d > -q[w] * .2 && d < g) g = d; })); return g === 1e9 ? U * 3 : Math.max(0, g); };
    const px = Math.min(U * 1.6, gap('x', 'w') * .42), py = Math.min(U * 1.6, gap('y', 'h') * .42), w = Math.max(U * .5, Math.min(U * 1, Math.min(px, py) * .7));
    const col = k < 0 ? C.done : st.final ? C.res : C.now, turn = !!D.up && D.cols[kk], sets = turn ? D.up : D.sets;
    if (D.split) { const box = L => { const x = Math.min(...L.map(o => o.x)) - px, y = Math.min(...L.map(o => o.y)) - py, X = Math.max(...L.map(o => o.x + o.w)) + px, Y = Math.max(...L.map(o => o.y + o.h)) + py; return { x, y, X, Y, c: (x + X) / 2 }; };
      D.sets.slice(0, D.at[kk]).forEach((S, i) => { const a = box(S.slice(0, 1)), b = box(S.slice(1)), r = z => `<rect class="ps-ring ps-group" x="${f1(z.x)}" y="${f1(z.y)}" width="${f1(z.X - z.x)}" height="${f1(z.Y - z.y)}" rx="${f1((z.Y - z.y) * .32)}" fill="none" stroke="${col}" stroke-width="${f1(w)}"/>`;
        const f = S[0].h * .42, tag = z => `<rect x="${f1(z.x - f * .3)}" y="${f1(z.y - f * .4)}" width="${f1(f * 1.3)}" height="${f1(f * 1.24)}" rx="${f1(f * .35)}" fill="#fff" stroke="${col}" stroke-width="${f1(f * .1)}"/>` + num(z.x + f * .35, z.y + f * .22, f, String(i + 1), st.final ? 'res' : k < 0 ? 'done' : 'now');
        h += r(a) + r(b) + tag(a) + tag(b); });
      return h; }
    sets.slice(0, turn ? sets.length : D.at[kk]).forEach(S => { const x = Math.min(...S.map(o => o.x)) - px, y = Math.min(...S.map(o => o.y)) - py, X = Math.max(...S.map(o => o.x + o.w)) + px, Y = Math.max(...S.map(o => o.y + o.h)) + py;
      h += `<rect class="ps-ring ps-group" x="${f1(x)}" y="${f1(y)}" width="${f1(X - x)}" height="${f1(Y - y)}" rx="${f1(Math.min(X - x, Y - y) * .32)}" fill="none" stroke="${col}" stroke-width="${f1(w)}"/>`; });
    // the number of a group never covers a counter: under the ring when all the rings stand side by side, else on its corner
    const line = sets.every(S => Math.abs(S[0].y - sets[0][0].y) < S[0].h / 2);
    if (D.tags[kk] || turn) sets.forEach((S, i) => { const t = String(!turn && D.tags[kk] === 'run' ? (i + 1) * S.length : i + 1), o = S[0], x0 = Math.min(...S.map(q => q.x)), x1 = Math.max(...S.map(q => q.x + q.w)), y0 = Math.min(...S.map(q => q.y)), y1 = Math.max(...S.map(q => q.y + q.h)), role = st.final ? 'res' : k < 0 ? 'done' : 'now';
      if (line) { const f = Math.min(fs * 1.1, (x1 - x0) * (t.length > 1 ? .75 : 1)); h += num((x0 + x1) / 2, y1 + py + f * .75, f, t, role); return; }
      const f = Math.min(o.h * .42, fs * .9), W = f * (.7 + .6 * t.length), x = x0 - px + W * .28, y = y0 - py + f * .3;
      h += `<rect x="${f1(x - W / 2)}" y="${f1(y - f * .62)}" width="${f1(W)}" height="${f1(f * 1.24)}" rx="${f1(f * .35)}" fill="#fff" stroke="${col}" stroke-width="${f1(f * .1)}"/>` + num(x, y, f, t, role); });
    if (D.left[kk] && D.over.length && k >= 0) D.over.forEach(o => { h += `<rect class="ps-ring" x="${f1(o.x - px)}" y="${f1(o.y - py)}" width="${f1(o.w + 2 * px)}" height="${f1(o.h + 2 * py)}" rx="${f1(o.w * .3)}" fill="none" stroke="${C.now}" stroke-width="${f1(w)}" stroke-dasharray="${f1(U * 2)} ${f1(U * 1.4)}"/>`; });
    return h;
  }
  function drawPic(p, st) {
    const [x0, y0, W, H0] = p.pic.vb, O0 = p.pic.objs, U = Math.max(W, H0) / 100;
    const fs = Math.max(4 * U, Math.min(8 * U, H0 / 6)), band = fs * 3.5, H = H0 + band, m = U * 3.6;   // m: room for the rings
    const k = st.now.length ? st.now[0] : -1, past = st.done;
    let s = `<svg class="ps-svg ps-pic" viewBox="${(x0 - m).toFixed(1)} ${(y0 - m).toFixed(1)} ${(W + 2 * m).toFixed(1)} ${(H + m).toFixed(1)}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="the problem's picture" font-family="Lexend, Andika, sans-serif">` + p.pic.inner;
    const pad = U * 1.6, sw = U * 0.9;
    const ring = (o, col, w, dash) => `<rect class="ps-ring" x="${(o.x - pad).toFixed(1)}" y="${(o.y - pad).toFixed(1)}" width="${(o.w + 2 * pad).toFixed(1)}" height="${(o.h + 2 * pad).toFixed(1)}" rx="${(Math.min(o.w, o.h) / 5 + pad).toFixed(1)}" fill="none" stroke="${col}" stroke-width="${w.toFixed(1)}"${dash ? ` stroke-dasharray="${(U * 2).toFixed(1)} ${(U * 1.5).toFixed(1)}"` : ''}/>`;
    const single = (p.pic.inner.match(/<circle/g) || []).length === O0.length && !/<(rect|ellipse|path|polygon|image)/.test(p.pic.inner);
    const tight = O0.some(o => O0.some(z => z !== o && Math.abs(z.x + z.w / 2 - o.x - o.w / 2) < (z.w + fs) / 2 && z.y > o.y + o.h / 2 && z.y < o.y + o.h + pad + fs * 1.05));
    const under = (o, txt, role) => { const y = Math.min(y0 + H0 + fs * 1.6, o.y + o.h + pad + fs * 1.05), x = o.x + o.w / 2;
      // rows close together: a number under a counter would lie on the one below. All the numbers then go inside their own
      // counters; on a group (a box of 3, a ten frame) the number is a small tag on its corner
      if (tight && /^\d+$/.test(String(txt))) {
        if (single) { const f = Math.min(fs * 1.1, o.h * .62, o.w * .42);
          return `<text class="ps-cnt" x="${x.toFixed(1)}" y="${(o.y + o.h / 2 + f * .36).toFixed(1)}" text-anchor="middle" font-size="${f.toFixed(1)}" font-weight="800" fill="#fff" stroke="#1A1614" stroke-width="${(f * .16).toFixed(1)}" stroke-linejoin="round" paint-order="stroke">${esc(txt)}</text>`; }
        const f = Math.min(fs * .85, o.h * .4), w = f * (.7 + .62 * String(txt).length), cx = o.x - pad + w * .3, cy = o.y - pad + f * .3;
        return `<rect x="${(cx - w / 2).toFixed(1)}" y="${(cy - f * .62).toFixed(1)}" width="${w.toFixed(1)}" height="${(f * 1.24).toFixed(1)}" rx="${(f * .35).toFixed(1)}" fill="#fff" stroke="${C.now}" stroke-width="${(f * .09).toFixed(1)}"/><text class="ps-cnt" x="${cx.toFixed(1)}" y="${(cy + f * .36).toFixed(1)}" text-anchor="middle" font-size="${f.toFixed(1)}"${roleTxt(role)}>${esc(txt)}</text>`; }
      return `<text class="ps-cnt" x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" font-size="${fs.toFixed(1)}"${roleTxt(role)}>${esc(txt)}</text>`; };
    // the shapes' names: only on a single shape with no letter of its own, and only when no name would lie on another name
    // or on another object (a card "A" was named "rectangle", 23 Dec)
    const named = a => { const N = a.objs.filter(i => O0[i].shape && !O0[i].label && !(O0[i].n > 1)), B = N.map(i => { const o = O0[i], w = fs * .62 * o.shape.length, x = o.x + o.w / 2; return { i, l: x - w / 2, r: x + w / 2, t: o.y + o.h + pad + fs * .2, b: o.y + o.h + pad + fs * 1.25 }; });
      const hit = (p, l, r, t, b) => p.l < r && p.r > l && p.t < b && p.b > t;
      return B.some((p, k) => B.some((q, j) => j > k && hit(p, q.l, q.r, q.t, q.b)) || O0.some((o, j) => j !== p.i && hit(p, o.x, o.x + o.w, o.y, o.y + o.h))) ? [] : N; };
    const show = (a, role) => {
      if (!a) return '';
      let h = ''; const O = a.p ? p.pic.parts : O0;
      if (a.type === 'count') a.objs.forEach((i, n) => { h += ring(O[i], role === 'now' ? C.now : C.done, role === 'now' ? sw : sw * 0.6) + under(O[i], (n + 1) * (a.by || 1), role === 'now' ? (n === a.objs.length - 1 ? 'res' : 'now') : 'done'); });
      else if (a.type === 'ring') a.objs.forEach(i => { h += ring(O[i], role === 'res' ? C.res : role === 'now' ? C.now : C.done, role === 'done' ? sw * 0.7 : sw * 1.5); });
      else if (a.type === 'all' || a.type === 'name') { const NM = a.type === 'name' ? named(a) : []; a.objs.forEach(i => { h += ring(O[i], role === 'now' ? C.now : C.done, sw * 0.6, true) + (NM.includes(i) ? under(O[i], O[i].shape, role === 'now' ? 'now' : 'done') : ''); }); }
      return h;
    };
    if (p.deal) { s += drawDeal(p, st, k, U, fs); if (st.final && p.ans && String(p.ans).length <= 24) s += tag(x0 + W / 2, y0 + H - fs * 0.45, String(p.ans), 'res', fs); return s + '</svg>'; }
    // the steps before: muted (only the last ring stays, so the picture does not fill up)
    const lastDone = past.length ? Math.max(...past) : -1;
    if (k < 0 || p.acts[k].type === 'none') s += show(p.acts[lastDone], 'done');
    if (k >= 0) { const a = p.acts[k]; s += show(a.keep, 'now'); s += show(a, st.final && a.type === 'ring' ? 'res' : 'now');
      // the last step: the answer in its green box under the picture (unless a green ring already marks it)
      if (st.final && a.type !== 'ring' && p.ans && String(p.ans).length <= 24) s += tag(x0 + W / 2, y0 + H - fs * 0.45, String(p.ans), 'res', fs); }
    return s + '</svg>';
  }
  // one part (one equation): which picture fits it
  // the lesson's own Key model (its guide's "Key model" paragraph), read once: the Steps draw what the lesson teaches
  // (sped-strategy audit, item 1: never pick the picture from the size of the numbers alone)
  let LMODEL = null;
  function lessonModel() {
    if (LMODEL != null) return LMODEL;
    let t = ''; try { const g = (window.LESSON || {}).guide || {}; for (const k in g) { const m = /<h4>Key model<\/h4>\s*<p>([\s\S]*?)<\/p>/.exec(String(g[k] || '')); if (m) { t = clean(m[1]).toLowerCase(); break; } } } catch (e) { }
    const found = [['column', /column (method|addition|subtraction)|written column|in columns|column with/], ['pv', /base 10|base ten|place value (chart|counters)/], ['bar', /bar model|part[- ]whole bar/], ['hops', /number line/]]
      .map(([k, r]) => { const m = r.exec(t); return m ? [m.index, k] : null; }).filter(Boolean).sort((x, y) => x[0] - y[0]);
    return (LMODEL = found.length ? found[0][1] : '');
  }
  // L5 Q2/Q3 (Ana, 13 Dec): a Write it run that skip counts ("Count in 5s, 6 times", "Count up in 4s to 24") draws the
  // jumps on a number line, not equal groups; SKIP is the size it counts in, set while that run's model is built
  let SKIPN = 0, SHARES = false;   // SHARES: the written steps deal or share, so the parts are the people or plates, not groups of that size
  const bareP = /^\s*\d+\s*×\s*\d+\s*=?\s*□?\s*$/;   // "10 × 7 =" and nothing else
  const sumPic = pc => !!pc && !/<(circle|ellipse|image|path|polygon)\b/.test(pc.inner || '') && /^\s*\d+\s*×\s*\d[\d\s=□?]*$/.test(String(pc.inner || '').replace(/<[^>]*>/g, ' '));   // a picture that only writes the sum again
  function skipOf(src) { if (!src || src.from !== 'write') return 0; if ((src.pic && !sumPic(src.pic)) || src.steps.some(x => /\b(rows?|columns?|arrays?|bars?|plates?|share|shared|deal|ten frames?|groups?)\b/i.test(String(x.text || '').replace(/\bgroups? of\b/gi, bareP.test(src.prompt || '') ? '' : '$&')))) return 0;   // an array, a bar or sharing keeps its own picture
    for (const x of src.steps || []) { const m = /\bcount (?:up )?in (\d+)s\b/i.exec(String(x.text || '')); if (m) return +m[1]; } return 0; }
  // "10 × 3 =" with nothing else to look at (no picture, or a picture of the sum itself), and steps that count in jumps
  function bareFact(it, src) { if (!bareP.test(String(src.prompt || '')) || !skipOf(src) || !/\bjumps?\b|\bcount in \d+s, \d+ times/i.test(src.steps.map(x => x.text).join(' '))) return false;
    const t = String(cardPicHTML(it) || ''); return !t || (!/<(circle|image|img|ellipse)\b/.test(t) && /^\s*\d+\s*×\s*\d[\d\s=□?]*$/.test(t.replace(/<[^>]*>/g, ' '))); }
  function partOf(e, type, colSteps) {
    if (!e || e.a == null || e.b == null || e.r == null) return null;
    const { a, op, b, r } = e, int = [a, b, r].every(Number.isInteger);
    if ((op === '+' || op === '-') && int) {
      const LM = lessonModel();
      const col = colSteps || /column/.test(type || '') || ((LM === 'column' || LM === 'pv') && LM !== 'hops') || (LM !== 'hops' && ((a >= 100 && b >= 100) || Math.max(a, b) >= 1000));
      if (col && a >= 10 && b >= 10) return { vis: 'column', a, op, b, r, blank: e.blank };
      return hopsPart(e);
    }
    if (op === '*' && int && SKIPN && (SKIPN === b || SKIPN === a) && r <= 144 && (SKIPN === 10 || ![10, 100, 1000].includes(a) && ![10, 100, 1000].includes(b))) { const sz = SKIPN, n = r / sz;
      if (Number.isInteger(n) && n >= 1 && n <= 12) return { vis: 'hops', start: 0, hops: Array.from({ length: n }, (_, i) => ({ from: i * sz, to: (i + 1) * sz, size: sz })), ans: r, op: '+', skip: true, groups: true, wskip: true, a: n, b: sz }; }
    if (op === '/' && int && SKIPN === b && r >= 1 && r <= 12) return { vis: 'hops', start: 0, hops: Array.from({ length: r }, (_, i) => ({ from: i * b, to: (i + 1) * b, size: b })), ans: r, op: '+', skip: true, wskip: true, a, b, div: true };
    if (op === '*' && int) {
      if ([10, 100, 1000].includes(b) || [10, 100, 1000].includes(a)) return { vis: 'shift', a: [10, 100, 1000].includes(b) ? a : b, k: [10, 100, 1000].includes(b) ? b : a, r, op };
      if (r <= 60 && Math.min(a, b) <= 12) return { vis: 'groups', g: a, each: b, r, op, blank: e.blank };
      if (a <= 12 && b <= 12 * 10 && r <= 1000) return { vis: 'hops', start: 0, hops: Array.from({ length: a }, (_, i) => ({ from: i * b, to: (i + 1) * b, size: b })), ans: r, op: '+', skip: true, groups: true, a, b };
      return { vis: 'column', a, op, b, r };
    }
    if (op === '/' && int) {
      if (SHARES && a <= 60 && b <= 12) return { vis: 'groups', g: b, each: r, r, op, total: a, blank: e.blank };
      if (a <= 60 && b <= 12) return { vis: 'groups', g: r, each: b, r, op, total: a, blank: e.blank };
      if (r <= 12) return { vis: 'hops', start: 0, hops: Array.from({ length: r }, (_, i) => ({ from: i * b, to: (i + 1) * b, size: b })), ans: r, op: '+', skip: true, a, b, div: true };
    }
    return { vis: 'eq', a, op, b, r };
  }
  // "4 + 4 + 4 =" (three or more equal addends, the whole sum or its blank after =): {n, k}
  function repeatedAdd(P) {
    const t = normOps(P).replace(/,(?=\d{3})/g, '');
    const m = /(?:^|[^\d.])(\d+)((?:\s*\+\s*\1(?![\d.]))+)\s*(?:=\s*(\d+|□)?|$|[^\d+\-*/])/.exec(t);
    if (!m) return null;
    const n = +m[1], k = 1 + (m[2].match(/\+/g) || []).length;
    if (k < 3 || k > 12 || !n || n * k > 1000) return null;
    if (m[3] && m[3] !== '□' && +m[3] !== n * k) return null;
    return { n, k };
  }
  // the lesson teaches bridging through 10 (make 10, add / subtract across 10): only then a one-digit hop is split at the ten
  let BRIDGE = null;
  function teachesBridge() {
    if (BRIDGE != null) return BRIDGE;
    const h1 = document.querySelector('#stage section[data-sec="Title"] h1, h1'), ican = document.querySelector('.ican, .stem-ican');
    const t = [(location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || '', document.title, h1 ? h1.textContent : '', ican ? ican.textContent : ''].join(' ').toLowerCase().replace(/-/g, ' ');
    BRIDGE = /bridg|make (a )?(10|ten)\b|making (a )?(10|ten)\b|(across|through|crossing|cross) (a |the )?(10|ten)\b|(across|through) (tens|10s)\b|number bonds? to 10.*(add|subtract)|(?:partition|break (?:it |them )?apart)(ing)? to (10|ten)\b/.test(t);
    return BRIDGE;
  }
  // hops for a ± b: the place-value chunks of b, smallest place first (45 + 28: +8 then +20), or the hops the step words name; a missing part: from a to the whole
  let CUR_S = '';   // the steps being built (their own words can ask for a bridge through 10)
  // the hops the steps' own words go through: "72 − 2 = 70. 70 − 6 = 64. 64 − 20 = 44." -> [2, 6, 20]; null when the words do not get there
  function saidHops(start, sign, amount) {
    const eqs = [...CUR_S.replace(/(\d),(?=\d{3})/g, '$1').matchAll(/(\d+) ([+−-]) (\d+)(?= = (\d+)|)/g)].filter(m => (m[2] === '+' ? 1 : -1) === sign), out = []; let x = start, left = amount;
    eqs.forEach(m => { const n = +m[3]; if (+m[1] === x && n && n <= left && n !== amount) { out.push(n); x += sign * n; left -= n; } });
    return left === 0 && out.length > 1 ? out : null;
  }
  function hopsPart(e) {
    let { a, op, b, r, blank } = e;
    let start = a, sign = op === '+' ? 1 : -1, amount = b;
    if (blank === 'b') { amount = Math.abs(r - a); sign = r >= a ? 1 : -1; }
    if (blank === 'a') { start = op === '+' ? b : r; amount = op === '+' ? r - b : a - r; sign = op === '+' ? 1 : 1; if (op === '-') { start = r; } }
    // count on from the larger number (Tim, 6 Dec): 7 + 9 starts at 9 and hops + 7; a make-10 lesson bridges from 9
    if (op === '+' && !blank && b > a) { start = b; amount = a; }
    const chunks = []; let rest = Math.abs(amount), p = Math.pow(10, Math.max(0, String(Math.floor(rest)).length - 1));
    if (rest <= 10) chunks.push(rest);
    else { while (rest > 0 && p >= 1) { const c = Math.floor(rest / p) * p; if (c) chunks.unshift(c); rest -= c; p /= 10; } }
    const said = chunks.length > 1 && saidHops(start, sign, Math.abs(amount)); if (said) chunks.splice(0, chunks.length, ...said);
    // bridge through a ten (68 + 6: +2 then +4) when a one-digit jump crosses a ten
    if (chunks.length === 1 && chunks[0] < 10 && chunks[0] > 1 && (teachesBridge() || /\b(make|makes|made) (a )?(10|ten)\b|\bbridg/i.test(CUR_S))) { const t = sign > 0 ? Math.ceil((start + 0.5) / 10) * 10 : Math.floor((start - 0.5) / 10) * 10, d = Math.abs(t - start);
      if (d > 0 && d < chunks[0] && start % 10 !== 0) { chunks.splice(0, 1, d, chunks[0] - d); } }
    const hops = []; let x = start;
    chunks.forEach(c => { hops.push({ from: x, to: x + sign * c, size: c }); x += sign * c; });
    return { vis: 'hops', start, hops, ans: blank ? (blank === 'a' ? a : b) : r, end: x, op: sign > 0 ? '+' : '-', blank, eq: e };
  }

  /* ---------------------------------------------------------------- which step shows which change */
  // each picture has an ordered list of events (one change each) with the numbers or words that name it; a step that
  // names an event shows it; events no step names are spread between their neighbors; the answer is always last
  function mentions(st, signed) {
    const t = (st.text || '') + ' ' + (st.change || '');
    return { n: (signed === true ? snums : nums)(t), w: words(t), t: t.toLowerCase() };
  }
  function assign(events, M, ms) {
    let cur = 0;
    const hit = (e, k) => e.keys.some(x => typeof x === 'number' ? ms[k].n.some(y => near(y, x)) : ms[k].t.includes(x));
    events.forEach(e => { e.step = null; if (e.final) return;
      for (let k = cur; k < M; k++) { if (k === M - 1 && M > 1 && !e.lastOk && !e.optional) break; if (hit(e, k)) { e.step = k; cur = k; break; } }
      // a place no step names is not lit at all (a chart: only the places the steps talk about)
      if (e.step == null && e.optional) { e.step = Infinity; e.named = false; } });
    // spread the unnamed ones between the named ones
    let i = 0;
    while (i < events.length) {
      if (events[i].step != null || events[i].final) { i++; continue; }
      let j = i; while (j < events.length && events[j].step == null && !events[j].final) j++;
      const prev = i > 0 && events[i - 1].step != null, lo = prev ? events[i - 1].step : 0;
      const hi = Math.max(lo, j < events.length && events[j].step != null && !events[j].final ? events[j].step : M - 1), n = j - i;
      // after a named event: strictly between it and the next; from the start: from step 1 on
      for (let q = 0; q < n; q++) events[i + q].step = Math.min(M - 1, Math.round(prev ? lo + (hi - lo) * (q + 1) / (n + 1) : lo + (hi - lo) * q / Math.max(1, n)));
      i = j;
    }
    events.forEach(e => { if (e.final) e.step = M - 1; });
    // never back in time
    let m = 0; events.forEach(e => { if (e.optional && e.named === false) return; if (e.step < m) e.step = m; m = e.step; });
    return events;
  }

  /* ---------------------------------------------------------------- the plan: model + steps -> per-step views */
  function plan(model, steps) {
    // a scripted model: one view per step, its own steps
    if (model.script) { const M = model.script.length, evs = model.script.map((s, i) => ({ part: 0, what: 's', i, step: i, keys: [] }));
      evs.push({ part: 0, what: 'answer', final: true, step: M - 1, keys: [] });
      return { model, parts: [model], evs, ms: model.script.map(mentions), M }; }
    // a last part that only goes back to the whole and counts up (factCheck): the other parts keep their own steps
    const oc = model.kind === 'parts' ? model.parts.findIndex(x => x && x.onlyCheck) : -1;
    if (oc > 0 && steps.length >= 3) {
      const orig = model.parts.slice(0, oc), sub = plan(model._one ? orig[0] : Object.assign({}, model, { parts: orig }), steps.slice(0, -2)), M = steps.length;
      const evs = sub.evs.filter(e => !e.final).concat([{ part: oc, what: 'whole', keys: [], i: 'whole', step: M - 2 }, { part: oc, what: 'check', keys: [], i: 'check', step: M - 1 }, { part: oc, what: 'answer', keys: [], final: true, step: M - 1 }]);
      return { model, parts: model.parts, evs, ms: steps.map(mentions), M };
    }
    const M = steps.length, sg = !!(model.signed || (model.parts || []).some(p => p && p.signed)), ms = steps.map(s => mentions(s, sg)), evs = [];
    const add = (part, what, keys, extra) => evs.push(Object.assign({ part, what, keys: keys.filter(x => x != null && x !== '') }, extra || {}));
    const parts = model.kind === 'parts' ? model.parts : [model];
    parts.forEach((p, pi) => {
      const v = p.vis || p.kind;
      if (v === 'hops') {
        add(pi, 'start', [p.start, 'start', 'find ' + p.start], { lastOk: false });
        p.hops.forEach((h, hi) => add(pi, 'hop', [h.to, h.size !== 1 || p.hops.length === 1 ? h.size : null], { hop: hi, lastOk: pi < parts.length - 1 || model.check }));
        if (pi < parts.length - 1 || model.check) add(pi, 'result', [p.hops.length ? p.hops[p.hops.length - 1].to : p.start], { lastOk: true });
      } else if (v === 'column') {
        const D = String(Math.max(p.a, p.b, p.r)).length;
        add(pi, 'setup', ['line up', 'columns', 'column', 'under']);
        for (let j = 0; j < D; j++) add(pi, 'col', [PLACE[j], j === 0 ? 'ones' : null], { col: j });
      } else if (v === 'groups') {
        const G = p.g;
        for (let g = 0; g < G; g++) add(pi, 'group', [(g + 1) * p.each, g === 0 ? 'group' : null], { g });
      } else if (v === 'arr' && p.onlyCheck) {
        add(pi, 'whole', ['back to the whole'], { i: 'whole' }); add(pi, 'check', ['count up in', 'count in', 'count by'], { i: 'check', lastOk: true });
      } else if (v === 'arr') {          // the lesson's array (arrOf): rows and columns, then the split parts or the rows counted
        add(pi, 'size', [p.unk === 'r' ? null : p.r, p.unk === 'c' ? null : p.c, 'rows', 'row', 'columns', 'array', 'groups'], { i: 'size' });
        if (p.split) { add(pi, 'a', [p.split * p.c], { i: 'a' }); add(pi, 'b', [(p.r - p.split) * p.c], { i: 'b' }); }
        else for (let r = 1; r < p.r; r++) add(pi, 'row', [(r + 1) * p.c], { i: 'r' + r, optional: true });
        if (p.check) { add(pi, 'whole', ['back to the whole'], { i: 'whole' }); add(pi, 'check', ['count up in', 'count in', 'count by'], { i: 'check', lastOk: true }); }
      } else if (v === 'shift') {
        add(pi, 'digits', [p.a, 'digit']); add(pi, 'move', ['move', 'place', 'left', 'zero', '0']);
      } else if (v === 'eq') {
        add(pi, 'a', [p.a]); add(pi, 'b', [p.b]);
      } else if (v === 'pv') {
        const D = String(Math.max(...p.list)).length;
        for (let j = D - 1; j >= 0; j--) add(pi, 'place', [PLACE[j]], { col: j, optional: true });
      } else if (v === 'bar') {
        add(pi, 'split', [p.d, 'equal', 'split', 'parts']); add(pi, 'shade', [p.n, 'shade', 'one part', p.of ? p.of / p.d : null]);
        if (p.add) add(pi, 'shade2', [p.add, '+']);
      } else if (v === 'pwb') {          // the lesson's bar model (pwbOf): each known part, then the whole; the ? is the answer
        if (p.mode === 'eq') { add(pi, 'split', [p.k.unk ? null : p.k.v, 'equal', 'parts', 'split'], { i: 'split' }); add(pi, 'each', [p.e.unk ? null : p.e.v, 'each', 'one part'], { i: 'each' }); }
        else p.parts.forEach((x, i) => { if (!x.unk) add(pi, 'part', [x.v], { i }); });
        if (p.mode === 'pw' && !p.whole.unk) add(pi, 'whole', [p.whole.v, 'whole', 'total', 'altogether', 'in all'], { i: 'whole', lastOk: true });
        if (p.mode === 'cmp') add(pi, 'gap', ['difference', 'gap', 'more than', 'less than', 'fewer', 'longer', 'shorter'], { i: 'gap', lastOk: true });
      } else if (v === 'round') {
        add(pi, 'ends', [p.lo, p.hi, 'between']); add(pi, 'mark', [p.n]); add(pi, 'half', [p.lo + p.p / 2, 'halfway', 'half']);
      } else if (v === 'count') {
        const T = Math.ceil(p.n / 10); for (let t = 0; t < T; t++) add(pi, 'ten', [Math.min(p.n, (t + 1) * 10)], { t });
      } else if (v === 'clock') {
        add(pi, 'hour', ['hour', 'short', p.h]); add(pi, 'minute', ['minute', 'long', p.m || 'o\'clock']);
      } else if (v === 'coins') {
        let run = 0; p.coins.forEach((c, i) => { run += c; add(pi, 'coin', [run, i === 0 ? c : null], { i, run }); });
      } else if (v === 'plane') {
        // start at 0, hop across (x), hop up (y), the point lights, then the pair is written (the answer step)
        const same = Math.abs(p.x) === Math.abs(p.y);
        add(pi, 'start', ['start', 'origin', 'find 0', 'at 0'], { lastOk: false });
        add(pi, 'across', ['across', 'right', 'left', 'x-axis', 'x axis', same ? null : Math.abs(p.x)], { lastOk: false });
        add(pi, 'up', ['go up', 'up:', 'up ', 'down', 'y-axis', 'y axis', same ? null : Math.abs(p.y)], { lastOk: false });
        add(pi, 'point', ['point', 'dot', 'lands', 'land '], { lastOk: true });
      } else if (v === 'chips') {
        p.list.forEach((x, i) => add(pi, 'chip', [x], { i }));
      } else if (v === 'pic' || v === 'frac') {
        for (let i = 0; i < M; i++) add(pi, 'pstep', [], { i });
      }
    });
    add(parts.length - 1 + (model.check ? 1 : 0), 'answer', [], { final: true });
    assign(evs, M, ms);
    const lp = parts[parts.length - 1] || {}, fv = model.check ? null : (lp.vis === 'hops' ? (lp.end != null ? lp.end : lp.hops && lp.hops.length ? lp.hops[lp.hops.length - 1].to : null) : lp.vis === 'groups' ? (lp.op === '/' ? null : lp.r) : lp.vis === 'coins' || lp.kind === 'coins' ? lp.coins.reduce((a, c) => a + c, 0) : lp.kind === 'count' ? lp.n : null);
    if (fv != null && M > 1) {
      const fm = ms.findIndex(m => m.n.some(x => near(x, fv))), lo = fm < 0 ? M - 1 : fm;
      // a step that says the jump ("Add 1 more.", "Jump 3 to 13.") draws it there, even when it lands on the answer (quality
      // check, 11 Dec: the hop came a step late)
      const JV = /\b(jump|jumps|hop|add|adds|take|takes|subtract|count on|count back|more|less|back|forward)\b/;
      evs.forEach(e => { if (!e.final && e.part === parts.length - 1 && e.keys.some(x => typeof x === 'number' && near(x, fv)) && e.step < lo &&
        !(e.what === 'hop' && JV.test(ms[e.step].t) && parts[e.part].hops && ms[e.step].n.some(y => near(y, Math.abs(parts[e.part].hops[e.hop].size || 0))))) e.step = lo; });
    }
    // the plane: one move per step (start, across, up, the point) when the steps' words put two moves on one step
    if (model.kind === 'plane') { const pe = evs.filter(e => !e.final);
      if (pe.some((e, i) => i && e.step <= pe[i - 1].step)) pe.forEach((e, i) => { e.step = Math.min(M - 1, Math.floor(i * Math.max(1, M - (M > pe.length ? 1 : 0)) / pe.length)); }); }
    if (model.kind === 'pic' || (parts[0] || {}).vis === 'frac') evs.forEach(e => { if (!e.final) e.step = e.i; });       // the card's picture: one change per step
    // a line rebuilt from the words: each jump on the step that says it, the start on the step that names it
    parts.forEach((p, pi) => { if (p && p.vis === 'hops' && p.words) evs.forEach(e => { if (e.part !== pi) return;
      if (e.what === 'hop') e.step = Math.min(M - 1, p.hops[e.hop].step); else if (e.what === 'start') e.step = Math.min(M - 1, p.startStep || 0); }); });
    // L5 Q2: a Write it skip count ("Count in 8s, 6 times: 8, 16, ... 48."): each jump on the step that names where it lands
    parts.forEach((p, pi) => { if (!p || p.vis !== 'hops' || !p.wskip) return; const c0 = ms.findIndex(m => /\bcount (?:up )?in \d+s\b/.test(m.t)); if (c0 < 0) return;
      evs.forEach(e => { if (e.part !== pi || e.what !== 'hop') return; const h = p.hops[e.hop]; let k = c0; while (k < M && !ms[k].n.some(x => near(x, h.to))) k++; e.step = k < M ? k : c0; }); });
    return { model, parts, evs, ms, M, steps };
  }

  /* ---------------------------------------------------------------- drawing (SVG, viewBox 1000 wide) */
  const T = (x, y, s, o) => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}"${o || ''}>${esc(s)}</text>`;
  // Tim 11 Dec ("clunky"): no underlines and no gold boxes on numbers; a given number is bold, the one in use bold blue
  const roleTxt = (role) => role === 'givennow' ? ` fill="${C.given}" font-weight="800"` : role === 'resnow' ? ` fill="${C.res}" font-weight="700"` : role === 'now' ? ` fill="${C.nowText}" font-weight="700"` : role === 'res' ? ` fill="${C.res}" font-weight="700"` : role === 'given' ? ` fill="#111" font-weight="700"` : role === 'carry' ? ` fill="${C.carry}" font-weight="700"` : ` fill="${C.done}"`;
  // a label in a rounded box (the current step: gold fill; the answer: green outline)
  function tag(x, y, s, role, size) {
    size = size || 30; const w = Math.max(size * 1.1, String(s).length * size * 0.6 + size * 0.7), h = size * 1.35;
    if (role === 'call') return `<rect x="${(x - w / 2).toFixed(1)}" y="${(y - h * 0.78).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="${(h / 2).toFixed(1)}" fill="#EAF2FC" stroke="#1565C0" stroke-width="2.5"/>` + T(x, y, s, ` text-anchor="middle" font-size="${size}" fill="#0D47A1" font-weight="700"`);
    const box = role === 'resnow' ? `<rect x="${(x - w / 2).toFixed(1)}" y="${(y - h * 0.78).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="${(h / 4).toFixed(1)}" fill="#fff" stroke="${C.res}" stroke-width="3.5"/>`   // the answer as it lands: the plain blue answer box, no gold (Tim 11 Dec)
      : role === 'res' ? `<rect x="${(x - w / 2).toFixed(1)}" y="${(y - h * 0.78).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="${(h / 4).toFixed(1)}" fill="#fff" stroke="${C.res}" stroke-width="3.5"/>` : '';
    return box + T(x, y, s, ` text-anchor="middle" font-size="${size}"` + roleTxt(role));
  }
  const svgOpen = (h, cls, label) => `<svg class="ps-svg ${cls || ''}" viewBox="0 0 1000 ${h}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="${esc(label || '')}" font-family="Lexend, Andika, sans-serif">`;

  const lastTo0 = p => p.hops.length ? p.hops[p.hops.length - 1].to : p.start;
  // a number line with hops; st: { done: [hop indexes], now: [hop indexes], showStart, startRole, endRole, lit: [numbers] }
  function nlRange(lo0, hi0, p) {
    if (p && p.range && p.range[1] > p.range[0]) return lineSteps(p.range[0], p.range[1]);   // the problem's own line
    // L5 Q2: a skip count from 0 (Count in 7s, 6 times): the line runs 0 to one jump past the last, a tick and a label on
    // every multiple, so each landing reads (7, 14, 21, ...) and the jumps fill the line
    if (p && p.wskip && p.hops && p.hops.length) { const d = Math.abs(p.hops[0].size); return { lo: 0, hi: hi0 + d, tick: d, lab: d }; }
    // equal jumps counted one by one (270, 280, ... 330): the line round them, a tick per jump, so every landing has room
    if (p && p.hops && p.hops.length >= 2 && !p.groups && !p.skip && p.hops.every(h => h.size && h.size === p.hops[0].size)) { const d = Math.abs(p.hops[0].size);
      if (d >= 10 && (hi0 - lo0) / d <= 10) { const lo = Math.max(lo0 >= 0 ? 0 : -Infinity, Math.floor(lo0 / d) * d - d), hi = Math.ceil(hi0 / d) * d + d; return { lo, hi, tick: d, lab: d }; } }
    if (lo0 >= 0 && hi0 <= 10) return { lo: 0, hi: 10, tick: 1, lab: 1 };
    // numbers within ten of each other (8 + 4): a ten-wide window round them (5 to 15), so the ticks and their labels are
    // big (quality check, 11 Dec: 0 to 20 made every label tiny); else 0 to 20
    if (lo0 >= 0 && hi0 <= 20 && hi0 - lo0 <= 9) { const a = Math.max(0, Math.floor((lo0 - 1) / 5) * 5); if (a + 10 >= hi0) return { lo: a, hi: a + 10, tick: 1, lab: 1 }; }
    if (lo0 >= 0 && hi0 <= 20) return { lo: 0, hi: 20, tick: 1, lab: 1 };
    const span = Math.max(1, hi0 - lo0); let u = Math.pow(10, Math.ceil(Math.log10(span + 1)));
    u = Math.max(u, 10);
    const rng = u => [Math.floor(lo0 / u) * u, Math.ceil(hi0 / u) * u];
    while (u > 10 && rng(u)[1] - rng(u)[0] > 4 * span && rng(u / 10)[1] > rng(u / 10)[0]) u /= 10;
    let [lo, hi] = rng(u); if (hi === lo) hi = lo + u;
    return lineSteps(lo, hi);
  }
  function lineSteps(lo, hi) {
    const w = hi - lo, u = Math.pow(10, Math.floor(Math.log10(w)));   // a ten, hundred or thousand
    const units = w / u, tick = units * 10 <= 50 ? u / 10 : u / 5 * (units > 25 ? 5 : 1), lab = units <= 2 ? u / 2 : units <= 10 ? u : u * 2;
    return { lo, hi, tick: w / tick <= 50 ? tick : w / 20, lab: lab < 1 ? 1 : lab };
  }
  function drawHops(p, st, color) {
    const H = 230, vals = [p.start].concat(p.hops.map(h => h.to)), lo0 = Math.min(...vals), hi0 = Math.max(...vals);
    // the line over a context range (Tim, 6 Dec): 0 to 10, 0 to 20, or the surrounding ten, hundred or thousand, so the
    // numbers sit where they are in the number system; the jumps are drawn to scale inside it
    const R = nlRange(lo0, hi0, p), lo = R.lo, hi = R.hi;
    const end = v => Math.max(36, fmt(v).length * 9.5 + 4), L0 = end(lo), R0 = 1000 - end(hi), X = v => L0 + (v - lo) / (hi - lo) * (R0 - L0), Y = 150;   // room for a long number at each end (20,000 was cut)
    let s = svgOpen(H, 'ps-hops', 'number line');
    s += `<line x1="${L0 - 30}" y1="${Y}" x2="${R0 + 30}" y2="${Y}" stroke="${C.line}" stroke-width="4"/>`;
    const ctx = [];   // the context ticks and their small labels (a problem's own number gets its big label below)
    for (let v = lo; v <= hi + 1e-9; v += R.tick) { const vv = Math.round(v * 1e6) / 1e6, major = Math.abs(vv / R.lab - Math.round(vv / R.lab)) < 1e-6;
      s += `<line x1="${X(vv)}" y1="${Y - (major ? 12 : 8)}" x2="${X(vv)}" y2="${Y + (major ? 12 : 8)}" stroke="${C.line}" stroke-width="${major ? 3 : 2}" class="ps-ctx"/>`;
      if (major) ctx.push(vv); }
    const shown = new Set([p.start]);
    p.hops.forEach((h, i) => {
      const isNow = st.now.includes(i), isDone = st.done.includes(i); if (!isNow && !isDone) return;
      const x1 = X(h.from), x2 = X(h.to), mx = (x1 + x2) / 2, tiny = Math.abs(x2 - x1) < 34, nx = p.hops[i + 1];
      // tiny jumps (ones on a 0 to 100 line; round 8): only the last of a run gets its number and its label
      const runEnd = !(tiny && nx && Math.abs(X(nx.to) - X(nx.from)) < 34 && (st.now.includes(i + 1) || st.done.includes(i + 1)));
      // a count run (3 or more equal small jumps, "count on 7"; Tim 11 Dec "clunky"): the jumps are numbered 1, 2, 3 so the
      // class counts them, and only the start and the end of the run get big labels (the tick labels show the rest)
      const same = j => p.hops[j] && p.hops[j].size === h.size && Math.abs(X(p.hops[j].to) - X(p.hops[j].from)) < (p.wskip ? 1e9 : 80) && Math.abs(X(p.hops[j].to) - X(p.hops[j].from)) >= 34;
      let r0 = i; while (same(r0 - 1)) r0--; let r1 = i; while (same(r1 + 1)) r1++;
      if (!tiny && same(i) && r1 - r0 >= 2) {
        const drawnNext = st.now.includes(i + 1) || st.done.includes(i + 1);
        if (i === r1 || !drawnNext) shown.add(h.to);
        const col = isNow ? C.now : color, hh = Math.min(64, Math.abs(x2 - x1) * 0.9), d = x2 > x1 ? 1 : -1, top = Y - 4 - hh;
        s += `<path class="ps-hop${isNow ? ' ps-now' : ''}" d="M${x1 + d * 3} ${Y - 4} C${x1 + d * 6} ${top} ${x2 - d * 6} ${top} ${x2 - d * 1} ${Y - 7}" fill="none" stroke="${col}" stroke-width="${isNow ? 4.5 : 4}" stroke-linecap="round"/>`
          + `<path d="M${x2 - d * 10} ${Y - 17} L${x2 - d * 1} ${Y - 6} L${x2 + d * 3} ${Y - 19}" fill="none" stroke="${col}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>`
          + T(mx, top - 6, String(i - r0 + 1), ` text-anchor="middle" font-size="34" fill="${col}" font-weight="700" class="ps-cnt"`);
        return; }
      if (!tiny || runEnd) shown.add(h.to);
      const col = isNow ? C.now : color, sw = isNow ? 6 : 5;
      const arc = hopArc(x1, x2, Y, col, sw, st.final && hopIsAns(p) ? 56 : 96, ` class="ps-hop${isNow ? ' ps-now' : ''}"`);
      s += arc.svg;
      const lab = (p.op === '-' ? '−' : '+') + fmt(h.size);
      // a jump of a size the problem gives ("24 − 10": the 10) is labelled in the given blue
      if (st.final && hopIsAns(p) && p.hops.length === 1) return;   // one jump that is the answer: the green label below names it
      if (tiny && !runEnd) return;
      if (tiny) { let j = i, n = 0; while (j >= 0 && Math.abs(X(p.hops[j].to) - X(p.hops[j].from)) < 34 && p.hops[j].size === h.size) { n++; j--; }
        const tl = (p.op === '-' ? '−' : '+') + fmt(h.size * n), cx = (X(p.hops[j + 1].from) + x2) / 2;
        s += isNow ? tag(cx, arc.top - 12, tl, 'now', 30) : T(cx, arc.top - 8, tl, ` text-anchor="middle" font-size="28" fill="${color}" font-weight="700"`); return; }
      s += isNow ? tag(mx, arc.top - 12, lab, 'now', 30) : T(mx, arc.top - 8, lab, ` text-anchor="middle" font-size="28" fill="${GIVEN.some(g => near(g, h.size)) ? C.given : color}" font-weight="700"`);
    });
    // a missing jump: its size is the answer, green over the hops
    if (st.final && hopIsAns(p) && p.hops.length) s += tag((X(p.start) + X(lastTo0(p))) / 2, 34, (p.op === '-' ? '−' : '+') + fmt(Math.abs(lastTo0(p) - p.start)), 'res', 32);
    // tick labels: the start (given), landings, the answer
    const lastTo = p.hops.length ? p.hops[p.hops.length - 1].to : p.start;
    let placed = [];   // [x, half width, row]: a label that would touch one already placed goes a row lower
    // a tight line (0 to 20): the chips go under the small tick labels, so no tick number is hidden (round 7, 8)
    const pxT = (R0 - L0) / ((hi - lo) / R.tick), dense = pxT < 60 && R.lab === R.tick,
      countRun = p.hops.length >= 3 && p.hops.every(h => h.size === p.hops[0].size && Math.abs(X(h.to) - X(h.from)) >= 34 && Math.abs(X(h.to) - X(h.from)) < 80),
      base = dense && !countRun ? 40 : 0;   // a count run has no chips: its big labels take the tick labels' row
    [...shown].sort((a, b) => a - b).forEach(v => {
      const x = X(v);
      // equal groups: 0 and the running totals are not numbers the problem gives (only the group size is)
      let role = p.groups ? (v === p.start && st.showStart && st.startRole && st.startRole !== 'given' ? st.startRole : 'done') : v === p.start && st.showStart ? (st.startRole || 'given') : GIVEN.some(g => near(g, v)) && (p.blank === 'b' || !near(v, p.ans)) ? 'given' : 'done';
      if (st.lit.some(y => near(y, v))) role = role === 'given' ? 'givennow' : 'now';
      if (st.final && (p.blank === 'a' ? !hopIsAns(p) && near(v, p.ans) : !p.blank && near(v, lastTo))) role = 'res';
      const px = (R0 - L0) / ((hi - lo) / R.tick), fs = countRun ? 36 : px < 50 ? 26 : px < 80 ? 32 : 38, hw = (fmt(v).length * fs * 0.6 + (/^given/.test(role) ? 0 : 21)) / 2 + 4;   // tight ticks (0 to 20): a little smaller
      let row = 0; while (placed.some(([px, pw, r]) => r === row && Math.abs(px - x) < pw + hw)) row++;
      placed.push([x, hw, row]); const dy = row * 44 + base;
      s += `<line x1="${x}" y1="${Y - 14}" x2="${x}" y2="${Y + 14}" stroke="${C.line}" stroke-width="4"/>`;
      s += tag(x, Y + (countRun && !dy ? 45 : 52) + dy, fmt(v), role, countRun && role === 'res' ? 30 : fs);
    });
    // the context labels, small and grey, where no big label sits
    const cfs = (R0 - L0) / ((hi - lo) / R.lab) >= 80 ? 32 : countRun ? 32 : 24;   // a count run: big tick numbers, the picture fills its side (Tim 11 Dec)
    ctx.forEach(v => { const x = X(v), w = fmt(v).length * cfs * 0.55 / 2 + 2; if (dense ? placed.some(([px]) => Math.abs(px - x) < 1) : placed.some(([px, pw, r]) => r === 0 && Math.abs(px - x) < pw + w)) return;
      s += T(x, Y + 44, fmt(v), ` text-anchor="middle" font-size="${cfs}" fill="${C.done}" class="ps-ctxl"`); });
    // labels moved a row lower: the drawing grows to hold them
    const rows = placed.reduce((m, q) => Math.max(m, q[2]), 0);
    if (rows || base) s = s.replace(`viewBox="0 0 1000 ${H}"`, `viewBox="0 0 1000 ${H + rows * 44 + base}"`);
    return s + '</svg>';
  }
  // column method: digits in place columns, the current column lit, carries / exchanges in red
  // M16: the decimal (or money) column: the points in a column of their own, the place names over the digits (riyals over
  // the ones, dirhams over the tenths and hundredths for money), the place of the step lit; exchanges cross the old digit
  // out and write the new amount above it in red, as for whole numbers; the point comes down on its own step
  function drawDecColumn(p, st) {
    const v = p.views[Math.min(st.k, p.views.length - 1)], fin = !!v.final, D = p.D, dp = p.dp, Di = D - dp;
    const cw = 112, pw = 46, sgw = 84, W = sgw + Di * cw + pw + dp * cw, x0 = 500 - W / 2, yo = p.money ? 26 : 0, H = 384 + yo;
    const X = j => j >= dp ? x0 + sgw + (Di - 1 - (j - dp)) * cw + cw / 2 : x0 + sgw + Di * cw + pw + (dp - 1 - j) * cw + cw / 2, XP = x0 + sgw + Di * cw + pw / 2;
    const parts = s => { const [w, d = ''] = s.split('.'); return { w, d }; }, PA = parts(p.sA), PB = parts(p.sB);
    const own = (orig, j) => j >= dp || (dp - 1 - j) < (String(orig).split('.')[1] || '').length;   // a 0 written to hold the place
    const dg = (P, j) => j < dp ? P.d[dp - 1 - j] : P.w[P.w.length - 1 - (j - dp)];
    const DEC = ['tenths', 'hundredths', 'thousandths'], NM = j => j < dp ? DEC[dp - 1 - j] : PLACE[j - dp];
    const lit = fin ? null : v.lit, lit2 = fin ? null : v.from;
    let s = svgOpen(H, 'ps-col ps-deccol', 'column method with the points lined up');
    const litRect = (x, w) => `<rect x="${(x - w / 2 + 4).toFixed(1)}" y="${40 + yo}" width="${w - 8}" height="${H - 54 - yo}" rx="12" fill="${C.nowFill}" stroke="${C.now}" stroke-width="4"/>`;
    if (lit === 'pt') s += litRect(XP, pw + 8);
    for (let j = 0; j < D; j++) if (lit === j || lit2 === j) s += litRect(X(j), cw);
    // money: riyals over the whole places, dirhams over the decimal places
    if (p.money) {
      const band = (xa, xb, t, bg, fg) => `<rect x="${(xa + 6).toFixed(1)}" y="10" width="${(xb - xa - 12).toFixed(1)}" height="30" rx="8" fill="${bg}"/>` + T((xa + xb) / 2, 32, t, ` text-anchor="middle" font-size="21" font-weight="700" fill="${fg}"`);
      s += band(X(D - 1) - cw / 2, X(dp) + cw / 2, 'riyals', '#FDECC8', '#7A4F00') + band(X(dp - 1) - cw / 2, X(0) + cw / 2, 'dirhams', '#DCEFD6', '#2A6320');
    }
    for (let j = 0; j < D; j++) s += T(X(j), 66 + yo, NM(j), ` text-anchor="middle" font-size="${NM(j).length > 9 ? 19 : 21}"` + (lit === j || lit2 === j ? ` fill="${C.nowText}"` : roleTxt('done')));   // not bold: "hundredths" stays inside its column
    // the two numbers; a digit that was exchanged is crossed out, its new amount above it in red
    const yT = 170 + yo, yB = 246 + yo, yL = 272 + yo, yR = 336 + yo, yC = 110 + yo;
    const digit = (P, orig, j, y, row) => { const d = dg(P, j); if (d == null) return '';
      let h = T(X(j), y, d, ` text-anchor="middle" font-size="50"` + (own(orig, j) ? roleTxt('given') : ` fill="${C.given}" font-weight="700"`));
      if (row === 0 && v.hist[j] && v.hist[j].length) {
        const seq = v.hist[j].slice(1).concat([v.top[j]]), n = seq.length, gap = 40;
        h += `<line x1="${X(j) - 22}" y1="${y + 4}" x2="${X(j) + 22}" y2="${y - 38}" stroke="${C.carry}" stroke-width="4"/>`;
        seq.forEach((t, i) => { const x = X(j) + (i - (n - 1) / 2) * gap * (String(t).length > 1 ? 1.2 : 1);
          h += T(x, yC, String(t), ` text-anchor="middle" font-size="30"` + roleTxt('carry'));
          if (i < n - 1) h += `<line x1="${(x - 18).toFixed(1)}" y1="${yC + 4}" x2="${(x + 18).toFixed(1)}" y2="${yC - 24}" stroke="${C.carry}" stroke-width="3"/>`; }); }
      return h; };
    for (let j = 0; j < D; j++) { s += digit(PA, p.a, j, yT, 0) + digit(PB, p.b, j, yB, 1);
      if (v.cAbove[j]) s += `<circle cx="${X(j) + 30}" cy="${yC - 10}" r="18" fill="#fff" stroke="${C.carry}" stroke-width="3"/>` + T(X(j) + 30, yC, '1', ` text-anchor="middle" font-size="26"` + roleTxt('carry')); }
    const dot = (y, fill) => `<circle cx="${XP.toFixed(1)}" cy="${y - 7}" r="6.5" fill="${fill}"/>`;
    s += dot(yT, C.line) + dot(yB, C.line);
    s += T(x0 + sgw / 2, yB, OPS[p.op], ` text-anchor="middle" font-size="50" fill="${C.line}"`);
    s += `<line x1="${x0.toFixed(1)}" y1="${yL}" x2="${(x0 + W).toFixed(1)}" y2="${yL}" stroke="${C.line}" stroke-width="4"/>`;
    // the answer, written place by place; the point once it is brought down
    for (let j = 0; j < D; j++) if (v.res[j] != null) s += T(X(j), yR, String(v.res[j]), ` text-anchor="middle" font-size="50"` + roleTxt(!fin && lit === j ? 'now' : 'res'));
    if (v.ptDown) s += dot(yR, !fin && lit === 'pt' ? C.nowText : C.res);
    if (v.sum) s += tag(X(v.sum[0]), yR - 8, ASKING ? '?' : String(v.sum[1]), 'now', 44);
    if (fin) s += `<rect x="${(x0 + sgw - 10).toFixed(1)}" y="${yL + 12}" width="${(W - sgw + 20).toFixed(1)}" height="66" rx="10" fill="none" stroke="${C.res}" stroke-width="4"/>`;
    return s + '</svg>';
  }
  /* The column plan read from the written steps (23 Dec): each sum ("Ones: 13 - 8 = 5.", "Tens: 4 x 6 + 1 = 25.") lights its own
     column and writes its own digit, each exchange or carry is marked on the step that says it, and nothing is written before its
     words. colFacts = what is true in each column; colEvents = where the words say it; colView = what the picture holds at a step. */
  let COLAT = null;   // while a step asks: how far into its words the question is; 'end': the last question of the step was just answered
  function colFacts(p) {
    let { a, b, r, op } = p; if (![a, b, r].every(x => Number.isInteger(x) && x >= 0)) return null;
    if (op === '*' && a < 10 && b >= 10) [a, b] = [b, a];
    if (op === '*' && (a < 10 || b > 9 || b < 2) || op === '-' && a < b || !/^[-+*]$/.test(op)) return null;
    const dg = (n, j) => { const t = String(n); return j < t.length ? +t[t.length - 1 - j] : 0; }, n = String(op === '+' ? Math.max(a, b) : a).length, cols = [], EX = [], T = Array.from({ length: n }, (_, j) => dg(a, j)); let cin = 0;
    for (let j = 0; j < n; j++) { const y = op === '*' ? b : dg(b, j);
      if (op === '-') { if (T[j] < y) { let q = j + 1; while (q < n && !T[q]) q++; if (q >= n) return null; for (; q > j; q--) { EX.push({ q, j }); T[q]--; T[q - 1] += 10; } } cols.push({ x: T[j], y, v: T[j] - y, cin: 0, c: 0 }); }
      else { const raw = op === '+' ? T[j] + y : T[j] * y, v = raw + cin; cols.push({ x: T[j], y, raw, v, cin, c: Math.floor(v / 10) }); cin = Math.floor(v / 10); } }
    return { a, b, r, op, n, cols, EX };
  }
  const COLPL = '(hundred thousand|ten thousand|million|thousand|hundred|ten|one)s?', COLIX = { one: 0, ten: 1, hundred: 2, thousand: 3, 'ten thousand': 4, 'hundred thousand': 5, million: 6 };
  function colEvents(p, steps) {
    const tx = steps.map(x => String(x.text || '').replace(/[\u00a0\u202f]/g, ' ').replace(/[\u2212\u2013]/g, '-').replace(/\u00d7/g, '*')), key = tx.join('\n');
    if (p._col && p._col.key === key) return p._col.E;
    p._col = { key, E: null }; const F = p.blank || /\b(?:tenths|hundredths|thousandths)\b/i.test(key) ? null : colFacts(p); if (!F) return null;
    const E = [], w = new Set(), n1 = x => +x.replace(/,/g, ''), OP = p.op; let ex = 0, cur = -1, rows = false, bad = 0, tot = -1; const cs = new Set();
    const NUMR = '\\d[\\d,]*', EQ = new RegExp(`(?<![\\d.,/])(${NUMR})((?: ?[-+*] ?(?:the (?:exchanged|new|small) )?${NUMR})+) = (${NUMR})(?![\\d/]|[.,]\\d)`, 'g');
    // parts added on their own rows: "20 × 4 = 80", "40 + 30 = 70" in some step
    const part = F.cols.some((c, i) => i && c.raw && tx.some(t => [OP === '*' ? [c.x * Math.pow(10, i), F.b] : [c.x * Math.pow(10, i), c.y * Math.pow(10, i)], OP === '*' ? [F.b, c.x * Math.pow(10, i)] : [NaN, 0]].some(([u, v]) => new RegExp(`(?<![\\d,])${u} ?[-+*] ?${v} = ${c.raw * Math.pow(10, i)}(?!\\d)`).test(t.replace(/(\d),(?=\d{3})/g, '$1')))));
    tx.forEach((t, k) => { const L = [], put = (s, e, o) => L.push(Object.assign({ k, s, e }, o)); let m;
      EQ.lastIndex = 0; while ((m = EQ.exec(t))) put(m.index, m.index + m[0].length, { t: 'eq?', x: n1(m[1]), ops: [...m[2].matchAll(/([-+*]) ?(?:the \w+ )?(\d[\d,]*)/g)].map(z => [z[1], n1(z[2])]), v: n1(m[3]), at: (new RegExp(`\\b${COLPL.replace(/\?$/, '')}:? $`, 'i').exec(t.slice(0, m.index)) || [])[1] });
      const PL = new RegExp(`(^|[.:?,] )${COLPL}\\b(?=:| \\d)`, 'gi'); while ((m = PL.exec(t))) put(m.index + m[1].length, m.index + m[0].length, { t: 'look', j: COLIX[m[2].toLowerCase()] });
      const BR = new RegExp(`(^|[.] )${COLPL.replace(/\?$/, '')}: (\\d)(?=[.,]|$| (?:are|is) left| stays?\\b)`, 'gi'); while ((m = BR.exec(t))) put(m.index, m.index + m[0].length, { t: 'bring', j: COLIX[m[2].toLowerCase()], v: +m[3] });   // "Hundreds: 2, nothing to take away."
      const WR = /\bwrite (\d)\b(?! ?\d)|(?<=\. )(\d) stays\b/gi; while ((m = WR.exec(t))) put(m.index, m.index + m[0].length, { t: 'bring', j: -1, v: +(m[1] || m[2]) });   // "Millions: only 1,245,630 has a digit. Write 1."
      const LT = /(\d+) (?:is less than|- (\d+)[.?]|is smaller than)/g; while ((m = LT.exec(t))) put(m.index, m.index + m[0].length, { t: 'less' });
      if (OP === '-') { const X = new RegExp(`\\b1 ${COLPL}\\b( for 10\\b)?`, 'gi'); while ((m = X.exec(t))) if (m[2] || /\bexchange\b[^.?:]*$/i.test(t.slice(0, m.index))) put(m.index, m.index + m[0].length, { t: 'ex', q: COLIX[m[1].toLowerCase()] });
        const now = [...t.matchAll(new RegExp(`(?<![\\d,])(\\d+) ${COLPL}\\b`, 'gi'))].map(z => [COLIX[z[2].toLowerCase()], +z[1]]); if (now.length > 1 && !L.some(e => e.t === 'ex') && /\b(?:now|is)\b/i.test(t)) put(0, 0, { t: 'now', now }); }   // "Now 9 hundreds, 9 tens, 10 ones."
      else { const X = /\bexchange (?:\d+ \w+(?: \w+)? for )?(\d)\b(?! ?\d)/gi; while ((m = X.exec(t))) if (!/\bwrite (?:the new|a small) 1\b/i.test(tx[k + 1] || '')) put(m.index, m.index + m[0].length, { t: 'c' });   // "Write the new 1 above the tens." has its own step
        const X2 = /\b(?:new|small|exchanged) 1\b (?:above|on|under|goes)|\b1 (?:ten|hundred|thousand) goes\b/gi; while ((m = X2.exec(t))) put(m.index, m.index + m[0].length, { t: 'c' });
        if (OP === '*') { const A = /\badd (?:the )?(\d)\b[^:.]*: (\d+)/gi; while ((m = A.exec(t))) put(m.index, m.index + m[0].length, { t: 'add', v: +m[2] }); } }
      L.sort((x, y) => x.s - y.s);
      for (const e of L) {
        const next = () => { let j = 0; while (w.has(j)) j++; return j; }, named = e.at ? COLIX[e.at.toLowerCase()] : -1;
        if (e.t === 'look') { if (e.j < F.n) { cur = e.j; E.push(e); } }
        else if (e.t === 'bring' && e.j < 0 && tot >= 0) { if (e.v === F.cols[tot].v % 10) { w.add(tot); cur = tot; E.push(Object.assign(e, { t: 'eq', j: tot, wrote: true })); tot = -1; } }
        else if (e.t === 'bring') { if (e.j < 0) e.j = cur; if (e.j >= 0 && e.j < F.n && !w.has(e.j) && !F.cols[e.j].c && F.cols[e.j].v === e.v && F.cols[e.j].y === 0) { w.add(e.j); cur = e.j; E.push(Object.assign(e, { t: 'eq' })); } }
        else if (e.t === 'now') { const V = Array.from({ length: F.n }, (_, j) => Math.floor(F.a / Math.pow(10, j)) % 10); let hit = -1; for (let i = 0; i < F.EX.length; i++) { V[F.EX[i].q]--; V[F.EX[i].q - 1] += 10; if (i >= ex && e.now.every(([j, v]) => V[j] === v)) { hit = i; break; } }
          if (hit >= 0) { const cols = [...new Set(F.EX.slice(ex, hit + 1).flatMap(x => [x.q, x.q - 1]))]; ex = hit + 1; E.push(Object.assign(e, { t: 'ex', n: ex, cols })); } }
        else if (e.t === 'less') { const j = next(); if (cur < 0 || w.has(cur)) { cur = j; } E.push(Object.assign(e, { t: 'look', j: cur })); }
        else if (e.t === 'ex') { let i = ex; while (i < F.EX.length && F.EX[i].q !== e.q) i++; if (i < F.EX.length && F.EX[i].j === F.EX[ex].j) { ex = i + 1; E.push(Object.assign(e, { n: ex, cols: [e.q, e.q - 1] })); } }
        else if (e.t === 'c') { const j = cur; if (j >= 0 && (w.has(j) || tot === j) && F.cols[j].c && !cs.has(j)) { cs.add(j); E.push(Object.assign(e, { j })); } }
        else if (e.t === 'add') { if (cur >= 0 && !w.has(cur) && F.cols[cur].v === e.v) { w.add(cur); E.push(Object.assign(e, { t: 'eq', j: cur })); } }
        else {
          const y = e.ops[0][1], fits = j => { const c = F.cols[j]; if (!c || w.has(j)) return 0; const plus = e.ops.slice(1), two = e.ops[0][0] === OP && c.x === e.x && c.y === y;
            if (two && !plus.length && c.cin === 0 && e.v === c.v) return 2; if (two && plus.length === 1 && plus[0][0] === '+' && plus[0][1] === c.cin && e.v === c.v) return 2;
            if (OP === '+' && c.cin && c.y === 0 && !plus.length && e.x + y === c.v && e.v === c.v) return 2;
            if (OP === '*' && two && !plus.length && c.cin && e.v === c.raw) return 1;
            if (OP === '*' && !plus.length && e.ops[0][0] === '+' && e.x === c.raw && y === c.cin && e.v === c.v && j === cur) return 2; return 0; };
          let j = named >= 0 && fits(named) ? named : -1; for (let i = 0; j < 0 && named < 0 && i < F.n; i++) if (fits(i)) j = i;
          if (!e.ops[1] && e.ops[0][0] === OP && OP !== '-') { const i = F.cols.findIndex((c, i) => !w.has(i) && (i || rows || part) && c.raw && (OP === '*' ? y === F.b && e.x === c.x * Math.pow(10, i) || e.x === F.b && y === c.x * Math.pow(10, i) : e.x === c.x * Math.pow(10, i) && y === c.y * Math.pow(10, i)) && e.v === c.raw * Math.pow(10, i)); if (i >= 0) { rows = true; w.add(i); cur = i; E.push(Object.assign(e, { t: 'eq', j: i })); continue; } }
          if (j < 0 && rows && e.v === F.r && e.ops.every(o => o[0] === '+')) { E.push(Object.assign(e, { t: 'sum', j: -1 })); continue; }
          if (j < 0) { if (named >= 0 && named < F.n && !w.has(named) && e.ops[0][0] === OP) bad++; continue; }
          cur = j; const f = fits(j);
          if (f === 2 && F.cols[j].c && (j < F.n - 1 || OP === '+' && tx.slice(k + 1).some(z => new RegExp(`\\bexchange\\b.*\\bwrite ${F.cols[j].v % 10}\\b`, 'i').test(z)) && tx.slice(k + 1).some(z => /\bwrite (?:the new|a small) 1\b/i.test(z) && z.includes(['one', 'ten', 'hundred', 'thousand', 'ten thousand', 'hundred thousand', 'million'][j + 1]))) && !/\b(?:write|exchange)\b/i.test(t.slice(e.e)) && tx.slice(k + 1).some(z => new RegExp(`\\bwrite ${F.cols[j].v % 10}\\b`, 'i').test(z))) { tot = j; E.push(Object.assign(e, { t: 'tot', j })); continue; }
          if (f === 2) { w.add(j); let last = -1; F.EX.forEach((x, i) => { if (x.j <= j) last = i + 1; }); ex = Math.max(ex, last); }
          E.push(Object.assign(e, { t: f === 2 ? 'eq' : 'raw', j })); } } });
    // a carry no words name goes up with its own sum; the last column writes all of its sum
    F.cols.forEach((c, j) => { if (c.c && j < F.n - 1 && !cs.has(j) && !rows) { const i = E.findIndex(e => e.t === 'eq' && e.j === j); if (i >= 0) E.splice(i + 1, 0, { k: E[i].k, s: E[i].e, e: E[i].e, t: 'c', j }); } });
    if (bad) return null;   // the words work with other numbers (5,900 − 1,652 as 5,899 − 1,651)
    if (rows ? w.size < F.cols.filter(c => c.raw).length || !E.some(e => e.t === 'sum') : w.size < Math.max(cs.size || ex ? 1 : 2, F.n - 1)) return null;
    return (p._col.E = { F, E, rows, topC: E.some(e => e.t === 'c' && e.j === F.n - 1) });   // topC: 90 + 45: write 3, then the new 1 above the hundreds
  }
  // the picture's state at step k: at = null the whole step, a number = the question that ends there, 'end' = its last question answered
  function colView(p, steps, k, M, at) {
    const C0 = colEvents(p, steps); if (!C0) return null; const { F, E, rows, topC } = C0, fin = k >= M - 1;
    const D = String(Math.max(p.a, p.b, p.r)).length, all = Array.from({ length: D }, (_, j) => j), mine = E.filter(e => e.k === k), sums = mine.filter(e => /^(eq|raw|sum|tot)$/.test(e.t));
    const order = E.filter(e => e.t === 'eq').map(e => e.j);
    if (fin) return { F, rows, topC, order, now: [], done: all, w: all, c: all, exn: F.EX.length, final: true, total: true };
    const q = typeof at === 'number' ? sums.find(e => e.e === at || (e.e === at + 1 && steps[k].text[at] === ',')) : null, upto = q ? mine.slice(0, mine.indexOf(q)) : typeof at === 'number' ? mine.filter(e => e.e <= at) : mine, D0 = E.filter(e => e.k < k).concat(upto);
    const w = [], c = []; let exn = 0, total = false, sum = null; const wr = j => { w.push(j); if (!topC && !rows && F.op !== '-' && j === F.n - 1) for (let i = j + 1; i < D; i++) w.push(i); };
    D0.forEach(e => { if (e.t === 'tot') sum = [e.j, F.cols[e.j].v]; else if (e.t === 'eq') { if (sum && sum[0] === e.j) sum = null; wr(e.j); F.EX.forEach((x, i) => { if (x.j === e.j) exn = Math.max(exn, i + 1); }); } else if (e.t === 'c') c.push(e.j); else if (e.t === 'ex') exn = Math.max(exn, e.n); else if (e.t === 'sum') total = true; });
    let e0 = 0; E.forEach(e => { if (e.k < k) { if (e.t === 'ex') e0 = Math.max(e0, e.n); else if (e.t === 'eq') F.EX.forEach((x, i) => { if (x.j === e.j) e0 = Math.max(e0, i + 1); }); } });   // the exchanges made before this step
    if (q && q.j >= 0) F.EX.forEach((x, i) => { if (x.j === q.j) exn = Math.max(exn, i + 1); });   // "Exchange 1 ten: 16 - 8 = ?"
    const of = e => e.t === 'ex' ? e.cols : e.t === 'c' ? [e.j + 1] : e.j >= 0 ? [e.j] : [], last = upto.filter(e => e.t !== 'c').pop() || upto[upto.length - 1];
    let now = q ? of(q) : at === 'end' ? (last ? of(last) : []) : sums.length ? sums.flatMap(of) : mine.some(e => e.t === 'ex') ? mine.filter(e => e.t === 'ex').flatMap(e => e.cols) : mine.flatMap(of);
    if (!mine.length && k) { const pv = E.filter(e => e.k < k).pop(); if (pv) now = of(pv); }   // a step that only talks: the last change stays lit
    now = [...new Set(now)];
    return { F, rows, topC, order, now, done: w.filter(j => !now.includes(j)), w, c, exn, total, sum: q ? null : sum, wait: q && F.op === '-' && !new RegExp(`(?<!\\d)${q.v}(?!\\d)`).test(steps[k].text.slice(0, q.s)) ? [e0, q.v] : null, ask: q ? (q.t === 'sum' ? 'sum' : q.j) : null };
  }
  function drawColumn(p, st, steps, M) {
    if (p.dec) return drawDecColumn(p, st);
    const wv = !p.views && steps ? colView(p, steps, st.k, M, COLAT) : null;
    if (p.views) { const v = p.views[Math.min(st.k, p.views.length - 1)]; st = Object.assign({}, st, { now: v.now || [], done: v.done || [], final: !!v.final, w: v.w, c: v.c, ex: v.ex, sum: v.sum }); }
    else if (wv) st = Object.assign({}, st, { now: wv.now, done: wv.done, final: !!wv.final, w: wv.w, c: wv.c, exn: wv.exn, sum: wv.sum });
    const wOn = j => st.w ? st.w.includes(j) : (st.done.includes(j) || st.now.includes(j)), cOn = j => st.c ? st.c.includes(j) : (st.done.includes(j) || st.now.includes(j)), exOn = j => st.ex ? st.ex.includes(j) : (st.done.includes(j) || st.now.includes(j));
    if (p.op === '*' && p.a < 10 && p.b >= 10) p = Object.assign({}, p, { a: p.b, b: p.a });   // 6 × 28 is written 28 over 6
    const D = String(Math.max(p.a, p.b, p.r)).length, cw = 92, W = D * cw + cw, x0 = 500 - W / 2 + cw, F = wv ? wv.F : colFacts(p), rows = !!(wv && wv.rows);
    const rest = ASKEND && !st.final && !rows ? Array.from({ length: Math.min(D, String(p.r).length) }, (_, j) => j).filter(j => !wOn(j)) : [], asks = j => rest.length ? rest.includes(j) : wv ? wv.ask === j : ASKING && st.now.includes(j) && wOn(j);
    if (rest.length) st = Object.assign({}, st, { now: rest, done: Array.from({ length: D }, (_, j) => j).filter(j => wOn(j)), c: st.c || st.done.concat(st.now), ex: st.ex || st.done.concat(st.now), sum: null });
    const RO = rows ? wv.order : [], RL = rows ? F.cols.map((c, j) => [j, c.raw * Math.pow(10, j)]).filter(x => x[1]).sort((x, y) => RO.indexOf(x[0]) - RO.indexOf(y[0])) : [], yR = 326, und = !rows && p.op === '+' && (!!p.atoms || !!steps && steps.some(x => /\ba small 1 under\b/i.test(x.text))), H = 380 + (rows ? RL.length * 66 : und ? 28 : 0), dig = (n, j) => { const t = String(n); return j < t.length ? +t[t.length - 1 - j] : null; };
    let s = svgOpen(H, 'ps-col' + (wv && (wv.ask != null || rest.length) ? ' ps-colw' : ''), 'column method'); const X = j => x0 + (D - 1 - j) * cw + cw / 2;
    // place headers; the columns of this step gold, the worked ones gray
    for (let j = 0; j < D; j++) { const lit = st.now.includes(j);
      if (lit) s += `<rect x="${X(j) - cw / 2 + 4}" y="20" width="${cw - 8}" height="${H - 40}" rx="12" fill="${C.nowFill}" stroke="${C.now}" stroke-width="4"/>`;
      else if (st.done.includes(j)) s += `<rect x="${X(j) - cw / 2 + 4}" y="20" width="${cw - 8}" height="${H - 40}" rx="12" fill="${C.soft}"/>`;
      s += T(X(j), 58, PLACE_SHORT[j], ` text-anchor="middle" font-size="28"` + roleTxt(lit ? 'now' : 'done')); }
    // a sum's 1 (or the tens of a product) in a small ring over the next column (under the answer row when the words say "a small 1 under the tens")
    if (F && !rows && (p.op === '+' || wv)) F.cols.forEach((c, j) => { if (c.c && j + 1 < (wv && !wv.topC ? F.n : D) && cOn(j) && (wv || wOn(j)) && !asks(j)) s += `<circle cx="${X(j + 1) + (und ? 0 : 26)}" cy="${und ? 366 : 98}" r="18" fill="#fff" stroke="${C.carry}" stroke-width="3"/>` + T(X(j + 1) + (und ? 0 : 26), und ? 375 : 108, String(c.c), ` text-anchor="middle" font-size="26"` + roleTxt('carry')); });
    // the exchanges done so far (Tim, 11 Dec: the digit crossed out, the new amount above it); a place that gets 10 and then gives 1: 10 crossed out, 9
    if (F && p.op === '-') { const V = F.EX.length ? Array.from({ length: D }, (_, j) => dig(p.a, j) || 0) : [], hist = V.map(() => []), W0 = wv && wv.wait, wait = [];   // wait: 6 hundreds become 5 while the step asks 12 − 7 = ?: the small 5 comes with the answer
      F.EX.forEach((e, i) => { V[e.q]--; V[e.q - 1] += 10; if (st.exn != null ? i < st.exn : exOn(e.j)) { if (W0 && i >= W0[0] && V[e.q] === W0[1]) wait[e.q] = 1; hist[e.q].push(V[e.q]); hist[e.q - 1].push(V[e.q - 1]); } });
      hist.forEach((h, j) => { if (!h.length) return; s += `<line x1="${X(j) - 20}" y1="160" x2="${X(j) + 20}" y2="124" stroke="${C.carry}" stroke-width="4"/>`;
        h.forEach((v, i) => { if (wait[j] && i === h.length - 1) return; const x = X(j) + (h.length > 1 ? (i ? 21 : -21) : 0), hw = String(v).length > 1 ? 19 : 12; s += T(x, 108, String(v), ` text-anchor="middle" font-size="30"` + roleTxt('carry'));
          if (i < h.length - 1) s += `<line x1="${x - hw}" y1="112" x2="${x + hw}" y2="86" stroke="${C.carry}" stroke-width="3"/>`; }); }); }
    for (let j = 0; j < D; j++) { const aj = dig(p.a, j), bj = dig(p.b, j);
      if (aj != null) s += T(X(j), 160, aj, ` text-anchor="middle" font-size="48"` + roleTxt('given'));
      if (bj != null) s += T(X(j), 236, bj, ` text-anchor="middle" font-size="48"` + roleTxt('given')); }
    s += T(x0 - cw / 2, 236, OPS[p.op], ` text-anchor="middle" font-size="48" fill="${C.line}"`);
    s += `<line x1="${x0 - cw}" y1="262" x2="${x0 + D * cw}" y2="262" stroke="${C.line}" stroke-width="4"/>`;
    const put = (j, d, y, role) => { s += T(X(j), y, String(d), ` text-anchor="middle" font-size="48"` + roleTxt(role)); };
    // each part's own row, then the rows added (22 × 4: 8, 80, 88)
    let yA = yR;
    if (rows) { yA = yR + RL.length * 66; RL.forEach(([j, v], i) => { const y = yR + i * 62; if (wv.ask === j) put(j, '?', y, 'now'); else if (st.w.includes(j)) String(v).split('').reverse().forEach((d, z) => put(z, d, y, st.now.includes(j) ? 'now' : 'given')); });
      s += `<line x1="${x0 - cw}" y1="${yA - 48}" x2="${x0 + D * cw}" y2="${yA - 48}" stroke="${C.line}" stroke-width="4"/>`; }
    const top = st.now.length && wv && !rows ? F.n - 1 : -1;   // the last column writes both of its digits (20: 2 thousands, 0 hundreds)
    for (let j = 0; j < String(p.r).length; j++) { if (asks(j) && !rows || rows && wv.ask === 'sum') put(j, '?', yA, 'now'); else if (rows ? wv.total : wOn(j) && !rest.includes(j)) put(j, dig(p.r, j), yA, st.final ? 'res' : st.now.includes(j) || j > top && top >= 0 && st.now.includes(top) ? 'now' : 'res'); }
    if (st.sum) s += tag(X(st.sum[0]), 316, ASKING && !wv ? '?' : String(st.sum[1]), 'now', 44);   // the whole sum inside its column (the 1 of 13 hung off the edge)
    if (st.final) s += `<rect x="${x0 - 8}" y="${yA - 46}" width="${D * cw + 16}" height="64" rx="10" fill="none" stroke="${C.res}" stroke-width="4"/>`;
    return s + '</svg>';
  }
  // the same picture for a problem type that draws its own Write it steps (cpa_types.js): {a, b, r, op}, the steps' words, the step; '' when the words do not work in columns
  let COLQ = { end: false, at: null };
  function colPic(p, all, k, rest) {   // rest: another sum's step: this column asks nothing now
    const steps = all.map(text => ({ text })), M = all.length; if (!colEvents(p, steps)) return ''; const was = [ASKEND, COLAT];
    try { ASKEND = !rest && COLQ.end; COLAT = rest ? null : COLQ.at; return drawColumn(p, { k, now: [], done: [] }, steps, M); } finally { [ASKEND, COLAT] = was; }
  }
  // equal groups: dots in circles; each group circled at its step, the running count under it
  function drawGroups(p, st) {
    const G = p.g, E = p.each, per = Math.min(G, 6), rows = Math.ceil(G / per), gw = 1000 / per, H = rows * 170 + 70;
    let s = svgOpen(H, 'ps-groups', 'equal groups');
    for (let g = 0; g < G; g++) {
      const cx = gw * (g % per) + gw / 2, cy = 90 + Math.floor(g / per) * 170, now = st.now.includes(g), done = st.done.includes(g);
      const cols = Math.ceil(Math.sqrt(E)), r = Math.min(13, (gw - 50) / (cols * 3));
      for (let i = 0; i < E; i++) { const dx = (i % cols - (cols - 1) / 2) * r * 2.6, dy = (Math.floor(i / cols) - (Math.ceil(E / cols) - 1) / 2) * r * 2.6;
        s += `<circle cx="${(cx + dx).toFixed(1)}" cy="${(cy + dy).toFixed(1)}" r="${r.toFixed(1)}" fill="#e63946" stroke="${now ? C.now : done ? C.given : '#6e1210'}" stroke-width="${now || done ? 4 : 2}" class="ps-ctr"/>`; }
      if (now || done) s += `<ellipse cx="${cx}" cy="${cy}" rx="${gw / 2 - 12}" ry="66" fill="none" stroke="${now ? C.now : C.done}" stroke-width="${now ? 6 : 3}"${now ? '' : ' stroke-dasharray="10 6"'}/>`;
      if (now || done) s += tag(cx, cy + 100, fmt((g + 1) * E), st.final && g === G - 1 ? 'res' : now ? 'now' : 'done', 28);
    }
    return s + '</svg>';
  }
  // × 10, 100, 1000: the digits move left in a place chart
  function drawShift(p, st) {
    const D = String(p.r).length, cw = 110, x0 = 500 - D * cw / 2, H = 300; let s = svgOpen(H, 'ps-shift', 'place value chart');
    for (let j = 0; j < D; j++) { const x = x0 + (D - 1 - j) * cw; s += `<rect x="${x}" y="20" width="${cw}" height="${H - 40}" fill="#fff" stroke="#9AA5B4" stroke-width="2"/>` + T(x + cw / 2, 56, PLACE_SHORT[j], ` text-anchor="middle" font-size="28" fill="${C.done}"`); }
    const row = (n, y, role) => { const t = String(n); for (let i = 0; i < t.length; i++) { const j = t.length - 1 - i, x = x0 + (D - 1 - j) * cw + cw / 2; s += T(x, y, t[i], ` text-anchor="middle" font-size="54"` + roleTxt(t[i] === '0' && role !== 'given' && i >= String(p.a).length ? 'carry' : role)); } };
    row(p.a, 130, st.now.includes(0) ? 'now' : 'given');
    if (st.done.includes(1) || st.now.includes(1) || st.final) { row(p.r, 230, st.final ? 'res' : 'now');
      const ax = x0 + D * cw - 30, bx = ax - cw, by = 200, ah = 12;
      s += `<path d="M${ax},150 C${ax - cw * 0.2},176 ${bx + cw * 0.45},${by - 4} ${bx + ah * 1.4},${by - 1}" fill="none" stroke="${C.now}" stroke-width="5" stroke-linecap="round"/>` +
        `<path class="ps-ah" d="M${bx},${by} L${bx + ah * 1.6},${by - ah} L${bx + ah * 1.6},${by + ah} Z" fill="${C.now}" stroke="${C.now}" stroke-width="2" stroke-linejoin="round"/>` + T(x0 + D * cw + 14, 190, '× ' + fmt(p.k), ` font-size="30"` + roleTxt('now')); }
    return s + '</svg>';
  }
  // the Write it chart (22 Dec): it holds the number the written steps work on ("Write 408,056 in a place value chart."), never the
  // answer's first number (400,000), and lights the columns, values and commas each step names. {none}: a unit fact ("Split 1
  // hundred into tens") or an exchange has no digits to read, so the See it picture stays beside its words
  const PVLEAD = /\bplace value chart\b|^Find the \d in \d|^Say \d[\d,]*\. Find the|^(?:Millions|(?:Hundred |Ten )?thousands|Hundreds|Tens): \d|^Split [\d,]+ at the comma|^\d[\d,]* is \d (?:thousands?|hundreds?|tens?)\b|^\d[\d,]* is the (?:thousands|hundreds|tens|ones)\b|^Split 1 (?:hundred|thousand)\b|^Ring (?:a|each) group of 10\b|\b(?:write|goes over the hundreds:) \d/i;
  function pvWrite(src, P, A) {
    const tx = src.steps.map(x => String(x.text || '')), N0 = '(\\d{1,3}(?:,\\d{3})+|\\d+)', v = x => +String(x).replace(/,/g, ''); if (!tx.length) return null;
    const all = tx.join(' '), last = tx[tx.length - 1];
    if (/^(?:Split 1 |Ring (?:a|each) group|Count in \d|Count the (?:hundred|ten|thousand)|10 )|\beach (?:ring|strip|thousand|hundred) is\b|\bexchange/i.test(tx[0]) || /\bexchange\b/i.test(all)) return { none: true };
    let list = tx.map(t => new RegExp('^' + N0 + ': the \\d is ').exec(t)).filter(Boolean).map(m => v(m[1])), m;
    if (!list.length && (m = new RegExp('^(?:Write|Say|Break apart|Read|Split|Look at|Find the \\d in) ' + N0 + '\\b').exec(tx[0])) && v(m[1]) >= 10) list = [v(m[1])];
    if (!list.length && (m = new RegExp('\\bnum(?:ber|eral)s? (?:is|are) ' + N0 + '(?: and ' + N0 + ')?').exec(last))) list = [m[1], m[2]].filter(Boolean).map(v);
    if (!list.length && /^(?:Millions|(?:Ten |Hundred )?thousands|Hundreds|Tens): \d/i.test(tx[0])) list = nums(A).slice(0, 1);
    if (!list.length && /^\d[\d,]* is \d (?:thousands?|hundreds?|tens?)\b/i.test(tx[0]) && (m = new RegExp('= ' + N0 + '\\.?$').exec(last)) && !/\+[^=]*$/.test(last)) list = [v(m[1])];
    if (!list.length && (m = new RegExp('(?:^|[.:] )' + N0 + ' =').exec(P))) list = [v(m[1])];   // "5,830 = 5,000 + 800 + □": the whole number
    list = list.filter(x => Number.isInteger(x) && x >= 10 && x < 1e7); if (!list.length || list.length > 3) return null;
    const D = String(Math.max(...list)).length, pn = nums(P), hide = (!list.every(n => pn.some(x => near(x, n))) && !new RegExp('^(?:Write|Say|Break apart|Read|Split|Look at) ' + N0 + '\\b').test(tx[0])) || /^(?:Four|[A-Z][a-z]+(?: [a-z]+)* (?:million|thousand)):/.test(tx[0]);
    const COL = { million: 6, 'hundred thousand': 5, 'ten thousand': 4, thousand: 3, hundred: 2, ten: 1, one: 0 };
    let row = 0, groups = 0; const seen = {}, steps = tx.map((t, k) => { const now = new Set(), vals = new Set(), L = t.toLowerCase();
      const wr = /\bwrite ((?:\d, )+\d)/i.exec(t), nm = list.findIndex(n => new RegExp('(^|[^\\d,])' + fmt(n) + '(?![\\d]|,\\d)').test(t)); if (list.length > 1 && k < tx.length - 1) { const q = wr ? list.indexOf(+wr[1].replace(/\D/g, '')) : nm; if (q >= 0) row = q; }
      const n = String(list[row]), dg = j => +(n[n.length - 1 - j] || 0);
      const c3 = /\bcount 3 (?:more )?places\b/i.test(t), g1 = /:\s*(?:write )?(\d{1,3})\.|\bwrite (\d{1,3})\.|\bneeds 3 digits/i.exec(t);
      if (c3) { [0, 1, 2].forEach(i => now.add(groups * 3 + i)); groups++; }
      else if (/\bin the millions group\b/.test(L)) now.add(6);
      else if (/\b(?:millions|thousands|ones) (?:group|part): /.test(L)) for (const w of L.matchAll(/\b(millions|thousands|ones) (?:group|part): /g)) { const g = { millions: 2, thousands: 1, ones: 0 }[w[1]]; [0, 1, 2].forEach(i => now.add(g * 3 + i)); }
      else if (hide && g1 && !/\b(?:millions|thousands|hundreds|tens|ones): \d\b/.test(L) && D > 3) { const g = /million/.test(L) ? 2 : /thousand/.test(L) ? 1 : 0; [0, 1, 2].forEach(i => now.add(g * 3 + i)); }
      else for (const w of L.matchAll(/\b(million|hundred thousand|ten thousand|thousand|hundred|ten|one)(s?)\b/g)) { const j = COL[w[1]]; if (w[2] || /\d $/.test(L.slice(0, w.index)) || /\b(?:the|0) $/.test(L.slice(0, w.index)) && /^ (?:digit|place|column|part)/.test(L.slice(w.index + w[0].length))) now.add(j); }
      if (/\blast 2 digits\b/i.test(t)) [1, 0].forEach(j => now.add(j));
      if (k < tx.length - 1 && !/^Split/.test(tx[0])) nums(t).forEach(x => { for (let j = 0; j < n.length; j++) if (dg(j) && x === dg(j) * 10 ** j && (j || new RegExp('(?:\\+|ones (?:is|are)|one is) ' + x + '\\b').test(t)) && x !== list[row]) { now.add(j); vals.add(j); } });
      if (k < tx.length - 1) for (const w of t.matchAll(/(?:^|: |: write |write )(\d{1,3})(?= (?:is|in|before|after)\b|\.)/gi)) { const p = n.length % 3 || 3, i = [n.slice(0, p)].concat(n.slice(p).match(/\d{3}/g) || []).findIndex((x, q, a) => +x === +w[1] && (q ? w[1].length === 3 : true) && !((a.length - 1 - q) * 3 < n.length && seen[row] && seen[row].has((a.length - 1 - q) * 3))); if (D > 3 && i >= 0) { const g = Math.ceil(n.length / 3) - 1 - i; [0, 1, 2].forEach(z => now.add(g * 3 + z)); } }   // "481 is four hundred eighty-one": the thousands group
      if (/\bvalue of each digit|\bwrite each value\b/i.test(t)) for (let j = 0; j < n.length; j++) if (dg(j)) { now.add(j); vals.add(j); }
      if (/\bread the digits\b|\bfrom the left\b/i.test(t) || wr) for (let j = 0; j < n.length; j++) now.add(j);
      if (k === tx.length - 1) { now.clear(); const a = nums(t); for (let j = 1; j < n.length; j++) if (dg(j) && a.some(x => x === dg(j) * 10 ** j) && a.some(x => x !== list[row])) vals.add(j); if (vals.size > 1 && dg(0) && a.includes(dg(0))) vals.add(0);
        list.forEach((n2, i) => { if (list.length > 1) for (let j = 1; j < String(n2).length; j++) { const d = +String(n2)[String(n2).length - 1 - j]; if (d && (seen[i] || new Set()).has(j) && (seen[i] || []).size === 1 && a.includes(d * 10 ** j)) (seen['v' + i] = seen['v' + i] || new Set()).add(j); } });
        if (list.length > 1) vals.clear(); }
      const C2 = [...now].filter(j => j < D); C2.forEach(j => { (seen[row] = seen[row] || new Set()).add(j); }); vals.forEach(j => { (seen['v' + row] = seen['v' + row] || new Set()).add(j); });
      return { now: C2, row, groups, vals: list.map((_, i) => [...(seen['v' + i] || [])]), shown: list.map((_, i) => [...(seen[i] || [])]) }; });
    return { kind: 'pv', list, ans: A, blocks: list.length === 1 && list[0] < 1000, hide, steps, commas: /\bcomma\b/i.test(all) };
  }
  // place-value chart: one row per number, the place shown now lit; base-ten blocks for one number under 1,000
  function drawPV(p, st) {
    const W = p.steps ? p.steps[Math.min(st.k, p.steps.length - 1)] : null;   // the Write it chart: what each step names
    const anyV = W && p.steps.some(x => x.vals.some(a => a.length)), D = String(Math.max(...p.list)).length, sgn = p.list.length === 2 && p.sign, cw = Math.min(150, (D > 5 ? (sgn ? 740 : 860) : 700) / D), x0 = 500 - D * cw / 2 + (D > 5 ? (sgn ? 40 : 0) : 60), rh = anyV ? 116 : 82, H = 80 + p.list.length * rh + (p.blocks ? 190 : 20);
    const PL = PLACE.concat('millions'), on = j => W ? W.now.includes(j) : st.now.includes(j), was = j => W ? W.shown.some(a => a.includes(j)) : st.done.includes(j);
    let s = svgOpen(H, 'ps-pv', 'place value chart');
    for (let j = 0; j < D; j++) { const x = x0 + (D - 1 - j) * cw, now = on(j), done = was(j);
      s += `<rect data-col="${PL[j]}" x="${x}" y="14" width="${cw}" height="${50 + p.list.length * rh}" fill="${now ? C.nowFill : done ? C.soft : '#fff'}" stroke="${now ? C.now : '#9AA5B4'}" stroke-width="${now ? 5 : 2}"/>`;
      const two = PL[j].split(' '), fz = cw < 125 ? 19 : cw < 150 ? 22 : 26, o = ` text-anchor="middle" font-size="${two[1] ? Math.min(fz, 21) : fz}"` + roleTxt(now ? 'now' : 'done');
      s += two[1] ? T(x + cw / 2, 37, two[0], o) + T(x + cw / 2, 58, two[1], o) : T(x + cw / 2, 50, PL[j], o); }
    // the answer: the numbers the answer (or the last step) names; none of the rows: the whole chart framed
    const ansN = nums(p.ans).concat(st.final ? st.lit : []), anyWin = !W && st.final && p.list.length > 1 && p.list.some(n => ansN.includes(n));
    if (!W && st.final && p.list.length > 1 && !anyWin) s += `<rect x="${x0 - 12}" y="8" width="${D * cw + 24}" height="${62 + p.list.length * rh}" rx="14" fill="none" stroke="${C.res}" stroke-width="5"/>`;
    p.list.forEach((n, i) => {
      const t = String(n), y = 64 + i * rh + 64, win = !W && st.final && (ansN.includes(n) && p.list.length > 1);
      if (st.final && p.list.length === 1 && (!W || ansN.includes(n))) s += `<rect x="${x0 - 8}" y="${y - 58}" width="${D * cw + 16}" height="${rh - 6}" rx="12" fill="none" stroke="${C.res}" stroke-width="5"/>`;
      if (win) s += `<rect x="${x0 - 8}" y="${y - 58}" width="${D * cw + 16}" height="${rh - 6}" rx="12" fill="none" stroke="${C.res}" stroke-width="5"/>` + T(x0 + D * cw + 24, y - 8, '✓', ` font-size="40" fill="${C.res}"`);
      for (let k = 0; k < t.length; k++) { const j = t.length - 1 - k, x = x0 + (D - 1 - j) * cw + cw / 2, now = on(j) && (!W || W.row === i);
        if (p.hide && !st.final && !(W ? W.shown[i].includes(j) : st.now.includes(j) || st.done.includes(j))) continue;     // never the answer early: a digit only once its place is read
        s += T(x, y, t[k], ` text-anchor="middle" font-size="52"` + roleTxt(now ? 'now' : 'given'));
        if (W && p.commas && j && j % 3 === 0 && W.groups * 3 >= j) s += T(x + cw / 2, y, ',', ` text-anchor="middle" font-size="60"` + roleTxt(st.final ? 'res' : 'now'));
        if (W && W.vals[i].includes(j)) s += T(x, y + 38, fmt(+t[k] * 10 ** j), ` text-anchor="middle" font-size="${cw < 125 ? 25 : 28}"` + roleTxt(st.final ? 'res' : now ? 'now' : 'given')); }
    });
    if (p.list.length === 2 && st.final && p.sign) s += tag(x0 - 70, 64 + rh * 1.5 + 6, p.sign, 'res', 48);
    if (p.blocks) {   // hundreds as flats, tens as rods, ones as cubes, under their columns
      const n = p.list[0], by = 80 + p.list.length * rh + 30;
      for (let j = 0; j < D; j++) { const d = +String(n)[String(n).length - 1 - j], x = x0 + (D - 1 - j) * cw, lit = on(j) || was(j) || st.final || (W && !p.hide);
        const col = B10C[2 - j] ? B10C[2 - j][0] : C.given, op = lit ? 1 : 0.35;
        for (let q = 0; q < d; q++) {
          if (j === 2) s += `<rect class="ps-b10" x="${x + 8 + (q % 3) * (cw - 16) / 3}" y="${by + Math.floor(q / 3) * (cw - 16) / 3}" width="${(cw - 16) / 3 - 5}" height="${(cw - 16) / 3 - 5}" fill="${col}" opacity="${op}" stroke="#222" stroke-width="2"/>`;
          else if (j === 1) s += `<rect class="ps-b10" x="${x + 8 + q * (cw - 16) / 9.5}" y="${by}" width="${Math.max(6, (cw - 16) / 12)}" height="140" fill="${col}" opacity="${op}" stroke="#222" stroke-width="1.5"/>`;
          else if (j === 0) s += `<rect class="ps-b10" x="${x + 10 + (q % 3) * 30}" y="${by + Math.floor(q / 3) * 30}" width="24" height="24" fill="${col}" opacity="${op}" stroke="#222" stroke-width="1.5"/>`;
        } }
    }
    return s + '</svg>';
  }
  // bar model: split into equal parts, parts shaded, the answer under it
  /* the lesson's own bar model (Tim, 11 Dec, "Safety fix, then bars"; plan guide-lines/pictures/PICTURE_PLAN.md): read from the
     problem's Visual line in the Guide ("Draw a bar of 90. Split it into 62 and a.", "Bar of 1,000 in 4 equal parts.",
     "Draw 2 bars: 70 and 40. Mark the gap."). Three kinds: part-whole (the whole on top, the parts under it), equal parts
     (one bar cut into equal parts, each part's value in it) and compare (two bars from the same start, the gap marked).
     Each part has its own shade; the part the step talks about is gold; the unknown is a ? that becomes the answer, bold
     blue, on the last step. Only when the bar's numbers add up and the unknown is the card's answer; else nothing changes. */
  const PWB_FILL = ['#D6E6FA', '#FBE3C2', '#E3D7F3', '#D3EFE9', '#E8EAED'], PWB_TXT = ['#0D47A1', '#7A4300', '#4A148C', '#00574F', '#263238'];   // [4] = the whole
  function visualOf(q) {
    const h = String((GP[q] || {}).html || ''), m = /<h5>Visual<\/h5>\s*(<ol>[\s\S]*?<\/ol>|<p>[\s\S]*?<\/p>)/.exec(h);
    return m ? clean(m[1]) : '';
  }
  function pwbOf(it, src) {
    const V = visualOf(it.q); if (!V || !/\bbars?\b/i.test(V)) return null;
    if (/shade|fourths?|thirds?|halves|eighths?|sixths?|fifths?|tenths?|ninths?|sevenths?|\d\s*[⁄\/]\s*\d|number line|jump/i.test(V)) return null;   // fraction bars and lines: other pictures
    const N = '(' + NUM + ')', U = '(' + NUM + '|\\?|[a-z])', v = x => x == null || x === '?' || /^[a-z]$/.test(x) ? null : +x.replace(/,/g, '');
    const an = nums(ansCore(src.answer)); if (an.length !== 1) return null;
    const A = an[0]; let m, spec = null;
    const pw = (W, a, b) => {           // the whole W and parts a, b; one of them unknown (null)
      const xs = [W, a, b], unk = xs.filter(x => x == null).length; if (unk > 1) return null;
      if (W == null) W = a + b; else if (a == null) a = W - b; else if (b == null) b = W - a;
      if (!near(W, a + b) || a <= 0 || b <= 0) return null;
      const u = [W, a, b].findIndex(x => near(x, A)); if (u < 0) return null;
      return { mode: 'pw', whole: { v: W, unk: u === 0 }, parts: [{ v: a, unk: u === 1 }, { v: b, unk: u === 2 }] };
    };
    const t = V.replace(/\s+/g, ' ');
    if ((m = new RegExp('whole ' + U + ',? parts? ' + U + ' and ' + U, 'i').exec(t))) spec = pw(v(m[1]), v(m[2]), v(m[3]));
    else if ((m = new RegExp('bar of ' + N + '\\.? (?:split|cut|break) it into ' + U + ' and ' + U, 'i').exec(t))) spec = pw(v(m[1]), v(m[2]), v(m[3]));
    else if ((m = new RegExp(N + ' and ' + N + ' make ' + U, 'i').exec(t))) spec = pw(v(m[3]), v(m[1]), v(m[2]));
    else if ((m = new RegExp(N + ' and ' + N + ' below,? \\? on top', 'i').exec(t))) spec = pw(null, v(m[1]), v(m[2]));
    else if ((m = new RegExp(N + ' on top,? ' + N + ' in (?:a|one) part', 'i').exec(t))) spec = pw(v(m[1]), v(m[2]), null);
    else if ((m = new RegExp('draw 2 bars:? ' + N + ' and ' + N, 'i').exec(t)) && /gap|difference|compare|more|less|longer|shorter/i.test(t)) {
      const a = v(m[1]), b = v(m[2]), g = Math.abs(a - b);
      if (near(g, A) && g > 0) spec = { mode: 'cmp', parts: [{ v: a }, { v: b }], gap: { v: g, unk: true } };
    } else {
      let W = null, K = null, E = null;
      if ((m = new RegExp('bar of ' + N + ' in ' + N + ' (?:equal )?parts', 'i').exec(t))) { W = v(m[1]); K = v(m[2]); }
      else if ((m = new RegExp('bar of ' + N + ' equal parts,? each ' + N, 'i').exec(t))) { K = v(m[1]); E = v(m[2]); }
      else if ((m = new RegExp('draw ' + N + ' bars of ' + N, 'i').exec(t))) { K = v(m[1]); E = v(m[2]); }
      else if ((m = new RegExp('bar of ' + N + '\\.? (?:split|cut) it into parts of ' + N, 'i').exec(t))) { W = v(m[1]); E = v(m[2]); }
      if (W != null || E != null) {
        if (W == null) W = K * E; else if (K == null) K = W / E; else if (E == null) E = W / K;
        if (Number.isInteger(K) && K >= 2 && K <= 12 && near(W, K * E) && E > 0) {
          const u = near(A, W) ? 'w' : near(A, E) ? 'e' : near(A, K) ? 'k' : '';
          if (u) spec = { mode: 'eq', whole: { v: W, unk: u === 'w' }, k: { v: K, unk: u === 'k' }, e: { v: E, unk: u === 'e' } };
        }
      }
    }
    if (!spec) spec = pwbLoose(t, A);
    if (!spec) return null;
    // the ? must be the problem's final answer (not a first step's), and steps that work in columns keep their own picture
    const aAll = nums(src.answer || ''), Ls = src.steps.length ? nums(src.steps[src.steps.length - 1].text || '') : [];
    if (aAll.length && !near(aAll[aAll.length - 1], A)) return null;
    if (Ls.length && !Ls.some(x => near(x, A))) return null;
    if (/\bcolumns?\b|exchange|regroup/i.test([src.prompt, ...src.steps.map(x => x.text)].join(' '))) return null;
    if (spec.mode === 'cmp') { const nm = [], R2 = /([A-Z][a-z]+)[’']s bar|the ([a-z]+(?: [a-z]+)?) bar/g; let k; while ((k = R2.exec(V))) { const x = k[1] || k[2]; if (!nm.includes(x) && !/^(same|long|short|whole|first|second|other)\b/.test(x)) nm.push(x); }
      if (nm.length === 2) spec.names = nm.map(x => x.replace(/ bar$/, '')); }
    return Object.assign(spec, { kind: 'pwb', vis: 'pwb', ans: A, visual: V, why: 'Why? Point to ' + (spec.mode === 'cmp' ? 'the gap between the bars.' : spec.mode === 'eq' ? 'one equal part.' : 'the whole bar.') });
  }
  // the wider reader for bar Visual lines the fixed patterns miss: sentence by sentence from the first one that names a
  // bar, it looks for equal parts, two bars to compare, or a whole and its parts; the sums must check out and the ? must be
  // the answer A
  function pwbLoose(t, A) {
    if (/bar (?:graph|chart)|\bdh\b|pence|%|\bp\b|×|÷|\bx\b/i.test(t)) return null;
    t = t.replace(/step \d+:?/ig, ' ').replace(/QR\s*/g, '').replace(/(\d)\s*(?:°|cm|mm|km|kg|g|ml|mL|l|L|m)\b/g, '$1');
    const sents = t.split(/(?<=[.;])\s+/), i0 = sents.findIndex(x => /\bbars?\b/i.test(x)); if (i0 < 0) return null;
    const num = x => +x.replace(/,/g, ''), R = new RegExp('(' + NUM + ')|\\?', 'g');
    let seg = '';
    for (let j = i0; j < Math.min(sents.length, i0 + 3); j++) {
      seg += ' ' + sents[j];
      const toks = []; let m; R.lastIndex = 0; while ((m = R.exec(seg))) toks.push(m[1] ? num(m[1]) : null);
      if (toks.length < 2) continue;
      const g = (re) => { const x = new RegExp(re, 'i').exec(seg); return x ? num(x[1]) : null; };
      // equal parts
      if (/equal parts|parts of|groups of|\beach\b|in \d+ parts/i.test(seg)) {
        let K = g('(\\d+) (?:equal )?(?:parts|groups)\\b') ?? g('in (\\d+)\\b'), E = g('(?:parts|groups) of (' + NUM + ')') ?? g('each (?:part |group )?(?:is )?(' + NUM + ')') ?? g('(' + NUM + ') in each'),
          W = g('bar (?:of|for) (' + NUM + ')') ?? g('(' + NUM + ') on top') ?? g('whole (' + NUM + ')') ?? g('bar:? (' + NUM + ')');
        if (W != null && K != null && E == null) E = W / K; else if (W != null && E != null && K == null) K = W / E; else if (K != null && E != null && W == null) W = K * E;
        if (K != null && E != null && W != null && Number.isInteger(K) && K >= 2 && K <= 12 && E > 0 && near(W, K * E)) {
          const u = near(A, W) ? 'w' : near(A, E) ? 'e' : near(A, K) ? 'k' : '';
          if (u) return { mode: 'eq', whole: { v: W, unk: u === 'w' }, k: { v: K, unk: u === 'k' }, e: { v: E, unk: u === 'e' } };
        }
        continue;
      }
      const ks = toks.filter(x => x != null);
      // two bars to compare
      if (/\b(?:2|two) bars|gap|difference|longer|shorter|\bmore\b|\bless\b|fewer/i.test(seg) && !/whole|\bparts?\b|on top/i.test(seg) && ks.length >= 2) {
        const [a, b] = ks, gm = new RegExp('(' + NUM + ') (more|longer|taller|heavier|shorter|less|fewer|lighter)\\b', 'i').exec(seg);
        if (gm) {       // "9 shorter", "18 more": that number is the gap, the ? bar is the answer
          const gp = num(gm[1]), o = ks.find(x => !near(x, gp)), up = /more|longer|taller|heavier/i.test(gm[2]);
          if (o != null && near(up ? o + gp : o - gp, A) && A > 0) return { mode: 'cmp', parts: [{ v: o }, { v: A, unk: true }], gap: { v: gp } };
          continue;
        }
        if (near(Math.abs(a - b), A) && a !== b) return { mode: 'cmp', parts: [{ v: a }, { v: b }], gap: { v: Math.abs(a - b), unk: true } };
        if (/\bmore\b|longer/i.test(seg) && near(a + b, A)) return { mode: 'cmp', parts: [{ v: a }, { v: A, unk: true }], gap: { v: b } };
        if (/less|fewer|shorter/i.test(seg) && near(a - b, A) && a > b) return { mode: 'cmp', parts: [{ v: a }, { v: A, unk: true }], gap: { v: b } };
        continue;
      }
      // a whole and its parts
      const W = g('bar (?:of|for) (' + NUM + ')') ?? g('(' + NUM + ') on top') ?? g('whole (?:is )?(' + NUM + ')') ?? g('bar:? (' + NUM + ')');
      if (W != null) {
        const wi = toks.indexOf(W), P = toks.filter((x, k) => k !== wi).slice(0, 4), kn = P.filter(x => x != null), q = P.length - kn.length, sm = kn.reduce((a, b) => a + b, 0);
        if (P.length < 1 || q > 1) continue;
        if (q === 1 && near(W - sm, A) && W - sm > 0) return { mode: 'pw', whole: { v: W }, parts: P.map(x => x == null ? { v: A, unk: true } : { v: x }) };
        if (q === 0 && near(sm, W)) { let ui = -1; P.forEach((x, k) => { if (near(x, A)) ui = k; });
          if (ui >= 0) return { mode: 'pw', whole: { v: W }, parts: P.map((x, k) => ({ v: x, unk: k === ui })) };
          if (near(W, A)) return { mode: 'pw', whole: { v: W, unk: true }, parts: P.map(x => ({ v: x })) }; }
        if (q === 0 && near(W - sm, A) && W - sm > 0 && P.length <= 3) return { mode: 'pw', whole: { v: W }, parts: P.map(x => ({ v: x })).concat([{ v: A, unk: true }]) };
      } else if (/\?/.test(seg) && ks.length >= 2 && ks.length <= 4 && near(ks.reduce((a, b) => a + b, 0), A) && /on top|whole|total|altogether/i.test(seg))
        return { mode: 'pw', whole: { v: A, unk: true }, parts: ks.map(x => ({ v: x })) };
    }
    return null;
  }
  // arrays (Tim's L6 target look, 02 and 09): the lesson's own array from its Visual line ("3 rows of 4 dots", "a 7 by 8
  // array", "4 groups of 5", "split after 5 rows", "split in half"); the ? must be the final answer
  function arrOf(it, src) {
    const V = visualOf(it.q); if (!V) return null;
    const t = V.replace(/\s+/g, ' ').replace(/×/g, 'by');
    if (/\bbars?\b|number line|shade|fraction|cross out|\d\s*[⁄\/]\s*\d|layer|half of|turn/i.test(t)) return null;
    let m, R, Cc, grp = false;
    if ((m = /(\d+) by (\d+) array|array,? (\d+) by (\d+)/i.exec(t))) { R = +(m[1] || m[3]); Cc = +(m[2] || m[4]); }
    else if ((m = /(\d+) rows of (\d+)\b/i.exec(t))) { R = +m[1]; Cc = +m[2]; }
    else if ((m = /(\d+) (?:equal )?groups of (\d+)\b/i.exec(t))) { R = +m[1]; Cc = +m[2]; grp = true; }
    else return null;
    if (!(R >= 2 && Cc >= 2 && R <= 12 && Cc <= 12)) return null;
    if (grp && /circles?|rings?|plates?|bags?|boxes/i.test(t)) return null;   // groups in circles keep the groups picture
    if ((/\barrays\b/i.test(t)) || (t.match(/\d+ (?:by|rows of|groups of) \d+/ig) || []).length > 1) return null;   // two arrays: not this picture
    let split = 0;
    if ((m = /split (?:it )?after (\d+) rows/i.exec(t))) split = +m[1];
    else if (/split (?:it )?in half/i.test(t) && R % 2 === 0) split = R / 2;
    else if (/split|line after|ring each|ring groups/i.test(t) && !/ring each (?:row|group)/i.test(t)) return null;
    if (split && (split <= 0 || split >= R)) return null;
    const an = nums(ansCore(src.answer)); if (an.length !== 1) return null;
    const A = an[0], aAll = nums(src.answer || ''), Ls = src.steps.length ? nums(src.steps[src.steps.length - 1].text || '') : [];
    if (aAll.length && !near(aAll[aAll.length - 1], A)) return null;
    if (Ls.length && !Ls.some(x => near(x, A))) return null;
    const N = R * Cc, unk = near(A, N) ? 'n' : near(A, R) ? 'r' : near(A, Cc) ? 'c' : '';
    if (!unk) return null;
    return { kind: 'arr', vis: 'arr', r: R, c: Cc, n: N, split, grp, unk, ans: A, visual: V,
      why: 'Why? ' + (split ? 'Point to the line that splits the array.' : unk === 'n' ? `Point to one ${grp ? 'group' : 'row'} of ${Cc}.` : unk === 'r' ? `Count the ${grp ? 'groups' : 'rows'}.` : `Count one ${grp ? 'group' : 'row'}.`) };
  }
  // Tim 12 Dec: a fact found from a stand-in fact (split arrays: 5 × 6 + 4 × 6) ends back on the whole, counting up in
  // the card's first number: 9 × 1 = 9 up to 9 × 6 = 54 (the L6 "Check it" look: strips of counters, the facts, the count)
  // Tim 12 Dec: every × fact found from a stand-in fact (double 4 × 7, 10 × 6 − 6, 5 × 8 + 8) ends back on the whole and
  // counts up in the card's first number. A split array gets it in its own picture (arrCheck); other pictures get a last
  // part, the whole array then the strips of counters
  function factCheck(it, src) {
    const d = it.data; if (!d || !d.model) return null;
    const m = d.model; if (m.script || (m.kind === 'parts' && m.check)) return null;
    if (m.kind === 'arr' && m.split) { arrCheck(m, src); return m.check ? m : null; }
    const P = String(src.prompt || ''), fs = [...P.matchAll(/(\d+) × (\d+) = (?:□|\?|_+)/g)]; if (!fs.length) return null;
    const f = fs[fs.length - 1], a = +f[1], b = +f[2], N = a * b;
    if (a < 2 || b < 2 || a > 12 || b > 12) return null;
    const an = nums(src.answer || ''); if (!an.length || !near(an[an.length - 1], N)) return null;
    if (fs.length > 1 || /= (?:□|\?|_+)[\s\S]*= (?:□|\?|_+)/.test(P)) {   // other blanks: only stand-in facts that make N
      const ps = fs.slice(0, -1).map(x => +x[1] * +x[2]); if (ps.length !== (P.match(/= (?:□|\?|_+)/g) || []).length - 1) return null;
      const ok = ps.length && (near(ps.reduce((x, y) => x + y, 0), N) || (ps.length === 2 && near(Math.abs(ps[0] - ps[1]), N)) || (ps.length === 1 && near(ps[0] * 2, N)));
      if (!ok) return null;
    }
    const st = src.steps.map(x => x.text || '').join(' '), all = st + ' ' + P;
    const other = [...all.matchAll(/(\d+)\s*×\s*(\d+)/g)].some(x => !((+x[1] === a && +x[2] === b) || (+x[1] === b && +x[2] === a)));
    if (!other && !/\bdouble|\bhalve|take away|subtract|\b1 more|one more|\b1 less|one less|\bsplit/i.test(all)) return null;
    if (!src._check && (/count (?:up )?in \d+s?[^.]*?(\d+, ){3}/i.test(st) || /\bcheck:/i.test(st))) return null;   // it counts up already
    const v = m.kind === 'parts' ? null : (m.vis || m.kind);
    if (v && !/^(groups|hops|arr|pwb|eq|chips|words)$/.test(v)) return null;
    if (v === 'words' && /<svg|<img/i.test(m.html || '')) return null;
    const chk = { kind: 'arr', vis: 'arr', r: a, c: b, n: N, split: 0, unk: 'n', ans: N, check: { a, b }, onlyCheck: true };
    const list = Array.from({ length: b }, (_, k) => fmt(a * (k + 1)));
    if (src._check !== 2) { src._check = 2;
    src.steps.push({ text: `Back to the whole: ${a} × ${b} = ${fmt(N)}.`, say: `Now the whole array: ${a} × ${b} is ${fmt(N)}.`, ask: `How many rows in the whole array?` });
    src.steps.push({ text: `Check: count up in ${a}s to ${fmt(N)}.`, say: `Count up in ${a}s with me: ${list.join(', ')}.`, ask: `What is ${a} × ${b - 1}? What comes next?` }); }
    if (v === 'words') return Object.assign(chk, { why: `Why? ${b} jumps of ${a} make ${fmt(N)}.` });
    const parts = m.kind === 'parts' ? m.parts.concat([chk]) : [m, chk];
    return Object.assign({}, m.kind === 'parts' ? m : {}, { kind: 'parts', parts, check: undefined, why: m.why, _one: m.kind !== 'parts' });
  }
  function arrCheck(m, src) {
    if (!m.split || m.unk !== 'n') return;
    const pm = /(\d+)\s*[×x]\s*(\d+)/.exec(String(src.prompt || '') + ' ' + String(src.goal || '')); if (!pm) return;
    const a = +pm[1], b = +pm[2]; if (a * b !== m.n || b > 12 || a > 12 || a < 2 || b < 2) return;
    const list = Array.from({ length: b }, (_, k) => fmt(a * (k + 1)));
    m.check = { a, b };
    if (!src._check) { src._check = 1;
      src.steps.push({ text: `Back to the whole: ${a} × ${b} = ${fmt(m.n)}.`, say: `Put the two parts back together. The whole array is ${a} × ${b}: ${fmt(m.n)}.`, ask: `How many rows in the whole array?` });
      src.steps.push({ text: `Check: count up in ${a}s to ${fmt(m.n)}.`, say: `Now the whole ${a} × ${b}. Count up in ${a}s with me: ${list.join(', ')}.`, ask: `What is ${a} × ${b - 1}? What comes next?` }); }
    m.why = `Why? ${b} jumps of ${a} make ${fmt(m.n)}, the same as our two parts.`;
  }
  // L6 Check it rules (Tim): rows come in one at a time and the count line grows with them, the last number bold blue;
  // with 10 or more rows the first 10 join into one "a × 10" block, then the rest come in one at a time
  function drawArrCheck(p, st) {
    const a = p.check.a, b = p.check.b, big = b >= 10;
    const items = big ? [{ k: 10, block: true }].concat(Array.from({ length: b - 10 }, (_, i) => ({ k: 11 + i }))) : Array.from({ length: b }, (_, i) => ({ k: i + 1 }));
    const units = items.reduce((t, x) => t + (x.block ? 2.4 : 1), 0), sh = Math.min(46, 290 / units), rad = Math.min(sh * 0.4, 230 / (a * 2.3)), gap = rad * 2.3, sw = a * gap + 14;
    const x0 = 120, fx = x0 + sw + 40, T0 = 56, H = Math.round(T0 + units * sh + 110), DL = 0.45;
    let s = svgOpen(H, 'ps-array ps-arraychk', 'count up') + `<rect x="${x0 - 70}" y="0" width="${fx + 350 - x0}" height="${H}" fill="none"/>`;
    let y = T0;
    items.forEach((it, i) => {
      const hh = it.block ? sh * 2.4 : sh, cy = y + hh / 2, last = i === items.length - 1, dl = (i * DL).toFixed(2), fsz = Math.min(30, sh * 0.62);
      s += `<g class="ps-ck" data-i="${i}">`;
      s += `<rect x="${x0}" y="${(y + 3).toFixed(1)}" width="${sw.toFixed(1)}" height="${(hh - 6).toFixed(1)}" rx="${(it.block ? 10 : (hh - 6) / 2).toFixed(1)}" fill="#FDECEC" stroke="#B71C1C" stroke-width="2"/>`;
      if (it.block) { const r2 = Math.min(rad, (hh - 12) / 20 * 0.9); for (let rr = 0; rr < 10; rr++) for (let c = 0; c < a; c++) s += `<circle cx="${(x0 + 7 + gap / 2 + c * gap).toFixed(1)}" cy="${(y + 6 + (rr + 0.5) * (hh - 12) / 10).toFixed(1)}" r="${r2.toFixed(1)}" fill="#E53935" stroke="#8E1B19" stroke-width="1"/>`; }
      else for (let c = 0; c < a; c++) s += `<circle cx="${(x0 + 7 + gap / 2 + c * gap).toFixed(1)}" cy="${cy.toFixed(1)}" r="${rad.toFixed(1)}" fill="#E53935" stroke="#8E1B19" stroke-width="1.5"/>`;
      s += `<rect x="${fx}" y="${(cy - sh / 2 + 3).toFixed(1)}" width="250" height="${(sh - 6).toFixed(1)}" rx="6" fill="#fff" stroke="${last ? C.res : '#9AA5B4'}" stroke-width="${last ? 4 : 2}"/>`;
      s += T(fx + 125, cy + Math.min(11, sh * 0.25), `${a} × ${it.k} = ${fmt(a * it.k)}`, ` text-anchor="middle" font-size="${fsz.toFixed(0)}" font-weight="${last ? 800 : 600}" fill="${last ? C.res : '#222'}"`);
      s += '</g>';
      y += hh;
    });
    // the count line grows with the rows
    const ly = y + 52, fs = items.length > 9 ? 28 : 34; let x = x0;
    items.forEach((it, i) => { const last = i === items.length - 1, t = fmt(a * it.k) + (last ? '' : ',');
      s += `<text x="${x.toFixed(1)}" y="${ly}" font-size="${last ? fs + 4 : fs}" font-weight="${last ? 800 : 700}" fill="${last ? C.res : '#222'}" class="ps-ck" data-i="${i}">${t}</text>`;
      x += (t.length + 0.8) * fs * 0.6; });
    return s + '</svg>';
  }
  // the big count-up (Tim 12 Dec: "made quite big and centered, the problem then the solution, then it goes to its place so
  // the whole class can see it"; he chose "teacher taps each fact"): on the count-up step each fact waits big in the
  // middle as "9 × 3 = ?"; a tap (or Next, or the arrow key) shows its answer in blue; the next tap sends it to its place
  // in the list, its row and its number in the count line come in, and the next fact comes up. "Show all" skips to the end.
  function cuStop(st) { const cu = st.cu; if (!cu) return; clearTimeout(cu.t); if (cu.ov) cu.ov.remove(); st.box.classList.remove('ps-cuon'); st.cu = null; }
  function cuShow(cu, i) { cu.svg.querySelectorAll(`.ps-ck[data-i="${i}"]`).forEach(e => e.classList.add('ps-ckon')); }
  function cuStart(st) {
    const svg = st.box.querySelector('.ps-parts svg.ps-arraychk'), gs = svg ? [...svg.querySelectorAll('g.ps-ck')] : [];
    if (!gs.length) return;
    st.box.classList.add('ps-cuon');
    const ov = document.createElement('div'); ov.className = 'ps-cu';
    ov.innerHTML = '<div class="ps-cu-dim"></div><button type="button" class="ps-cu-all">Show all</button>';
    st.box.appendChild(ov);
    st.cu = { svg, gs, i: 0, ph: 0, ov };
    ov.addEventListener('click', e => { e.stopPropagation(); e.preventDefault(); if (e.target.closest('.ps-cu-all')) cuAll(st); else cuTap(st); });
    cuCard(st);
  }
  function cuCard(st) {
    const cu = st.cu, t = cu.gs[cu.i].querySelector('text').textContent, [l, r] = t.split(' = ');
    const c = document.createElement('div'); c.className = 'ps-cu-card';
    c.innerHTML = `<span>${esc(l)} = </span><b class="ps-cu-a">${esc(r)}</b><b class="ps-cu-q">?</b>`;
    cu.ov.appendChild(c); cu.card = c; cu.ph = 0; cu.ov.classList.add('ps-cu-on');
    requestAnimationFrame(() => requestAnimationFrame(() => c.classList.add('ps-in')));
  }
  function cuTap(st) {
    const cu = st.cu; if (!cu) return;
    if (cu.fin) { clearTimeout(cu.t); return cu.fin(); }     // a tap while it moves: land it now
    if (cu.ph === 0) { cu.card.classList.add('ps-ans'); cu.ph = 1; return; }
    const g = cu.gs[cu.i], c = cu.card, i = cu.i, box = g.querySelectorAll('rect')[1], r = box.getBoundingClientRect(), cr = c.getBoundingClientRect(), orr = cu.ov.getBoundingClientRect();
    c.style.left = (r.left + r.width / 2 - orr.left) + 'px'; c.style.top = (r.top + r.height / 2 - orr.top) + 'px';
    c.style.transform = `translate(-50%,-50%) scale(${Math.max(0.05, r.height / cr.height * 1.1).toFixed(3)})`;
    c.classList.add('ps-fly'); cu.ov.classList.remove('ps-cu-on');
    cu.fin = () => { cu.fin = null; cuShow(cu, i); c.remove(); cu.i++;
      if (cu.i < cu.gs.length) cuCard(st); else cuStop(st); };
    cu.t = setTimeout(cu.fin, 700);
  }
  function cuAll(st) { const cu = st.cu; if (!cu) return; cu.fin = null; cu.gs.forEach((g, i) => cuShow(cu, i)); cuStop(st); }
  function drawArr(p, st) {
    if (p.check && (st.now.includes('check') || st.final)) return drawArrCheck(p, st);
    if (p.onlyCheck && !st.now.includes('whole')) return drawArr(Object.assign({}, p, { split: 0, check: null, onlyCheck: false, plain: true }), Object.assign({}, st, { now: [], done: [], final: false }));
    if (p.check && st.now.includes('whole')) return drawArr(Object.assign({}, p, { split: 0, check: null, wholeView: true }), Object.assign({}, st, { now: [], done: [], final: false }));
    const R = p.r, Cn = p.c, d = Math.min(56, 520 / Cn, 280 / R), rad = d * 0.4, w = Cn * d, h = R * d, x0 = 200 + (520 - w) / 2, y0 = 62;
    const H = Math.round(y0 + h + (p.split ? 40 : 90)), lit = i => st.now.includes(i), was = i => st.done.includes(i) || st.final;
    const RED = ['#E53935', '#8E1B19'], GOLD = ['#F6C445', '#8A6400'], unit = p.grp ? 'groups' : 'rows';
    let s = svgOpen(H, 'ps-array', 'array') + `<rect x="${(x0 - 220).toFixed(1)}" y="0" width="${(w + 220 + (p.split ? 290 : 150)).toFixed(1)}" height="${H}" fill="none"/>`;   // keeps the labels inside the fitted box
    const sizeOn = lit('size'), q = k => p.unk === k && !st.final;
    s += T(x0 + w / 2, y0 - 22, q('c') ? '?' : Cn, ` text-anchor="middle" font-size="38" font-weight="800" fill="${p.unk === 'c' && st.final ? C.res : sizeOn ? C.nowText : '#222'}"`);
    for (let r = 0; r < R; r++) {
      const top = !p.split || r < p.split, cl = top ? RED : GOLD, y = y0 + r * d + d / 2;
      const rowOn = p.split ? lit(top ? 'a' : 'b') : (r === 0 ? sizeOn : lit('r' + r));
      if (p.grp || (!p.split && (rowOn || was(r === 0 ? 'size' : 'r' + r)))) s += `<rect x="${(x0 + 4).toFixed(1)}" y="${(y - d / 2 + 4).toFixed(1)}" width="${(w - 8).toFixed(1)}" height="${(d - 8).toFixed(1)}" rx="${(d / 2 - 4).toFixed(1)}" fill="none" stroke="${rowOn ? C.now : '#8A96A8'}" stroke-width="${rowOn ? 5 : 2.5}"/>`;
      for (let c = 0; c < Cn; c++) s += `<circle cx="${(x0 + c * d + d / 2).toFixed(1)}" cy="${y.toFixed(1)}" r="${rad.toFixed(1)}" fill="${cl[0]}" stroke="${cl[1]}" stroke-width="2"/>`;
      if (!p.split && (rowOn || was(r === 0 ? 'size' : 'r' + r)) && R > 1) {
        const last = r === R - 1; s += T(x0 + w + 30, y + 12, fmt((r + 1) * Cn), ` font-size="${Math.min(34, d * 0.7).toFixed(0)}" font-weight="800" fill="${last && st.final && p.unk === 'n' ? C.res : rowOn ? C.nowText : '#37474F'}"`);
      }
    }
    // rows label on the left
    s += T(x0 - 26, y0 + (p.split ? p.split * d / 2 : h / 2) + 12, (q('r') ? '?' : (p.split || R)) + ' ' + (p.split ? 'rows' : unit), ` text-anchor="end" font-size="34" font-weight="800" fill="${p.unk === 'r' && st.final ? C.res : p.split ? RED[1] : sizeOn ? C.nowText : '#222'}"`);
    if (p.split) {
      const ys = y0 + p.split * d, B = R - p.split, aOn = lit('a') || was('a'), bOn = lit('b') || was('b');
      s += `<line x1="${x0 - 14}" y1="${ys}" x2="${x0 + w + 14}" y2="${ys}" stroke="#222" stroke-width="6"/>`;
      s += T(x0 - 26, ys + B * d / 2 + 12, B + ' rows', ` text-anchor="end" font-size="34" font-weight="800" fill="${GOLD[1]}"`);
      s += T(x0 + w + 30, y0 + p.split * d / 2 + 12, aOn ? `${p.split} × ${Cn} = ${fmt(p.split * Cn)}` : `${p.split} rows of ${Cn}`, ` font-size="34" font-weight="800" fill="${lit('a') ? C.nowText : RED[1]}"`);
      s += T(x0 + w + 30, ys + B * d / 2 + 12, bOn ? `${B} × ${Cn} = ${fmt(B * Cn)}` : `${B} rows of ${Cn}`, ` font-size="34" font-weight="800" fill="${lit('b') ? C.nowText : GOLD[1]}"`);
    } else if ((st.final || p.wholeView) && !p.plain) s += T(x0 + w / 2, y0 + h + 58, p.unk === 'n' ? `${R} × ${Cn} = ${fmt(p.n)}` : `${fmt(p.n)} ÷ ${p.unk === 'r' ? Cn : R} = ${fmt(p.ans)}`, ` text-anchor="middle" font-size="40" font-weight="800" fill="${C.res}"`);
    return s + '</svg>';
  }
  function drawPwb(p, st) {
    const x0 = 70, w = 860, lit = i => st.now.includes(i), was = i => st.done.includes(i) || st.final;
    const lab = (x) => x.unk && !st.final ? '?' : fmt(x.v);
    const box = (x, y, bw, bh, i, val, unk, fillI) => {
      const on = lit(i), seen = on || was(i) || unk;
      const fill = on ? C.nowFill : unk && st.final ? '#fff' : seen ? PWB_FILL[fillI % 5] : '#fff';
      const tc = unk && st.final ? C.res : on ? C.nowText : seen ? PWB_TXT[fillI % 5] : '#9AA5B4';
      return `<rect x="${x.toFixed(1)}" y="${y}" width="${bw.toFixed(1)}" height="${bh}" fill="${fill}" stroke="${on ? C.now : C.line}" stroke-width="${on ? 5 : 3}"/>` +
        T(x + bw / 2, y + bh / 2 + 17, unk && !st.final ? '?' : val, ` text-anchor="middle" font-size="${bw < 90 ? 32 : 50}" fill="${tc}" font-weight="${unk && st.final ? 800 : 700}"`);
    };
    let s;
    if (p.mode === 'eq') {
      const K = p.k.v, pw = w / K, H = 300; s = svgOpen(H, 'ps-pwb', 'bar model in equal parts');
      for (let i = 0; i < K; i++) s += box(x0 + i * pw, 60, pw, 110, i === 0 ? 'each' : 'split', p.e.unk && i > 0 && !st.final ? '' : fmt(p.e.v), p.e.unk && i === 0, 0);
      s += `<path d="M${x0},40 v-14 h${w} v14" fill="none" stroke="${C.given}" stroke-width="3"/>` + T(x0 + w / 2, 22, lab(p.whole), ` text-anchor="middle" font-size="34"` + roleTxt(p.whole.unk ? (st.final ? 'res' : 'done') : 'given'));
      s += T(x0 + w / 2, 230, `${p.k.unk && !st.final ? '?' : K} equal parts`, ` text-anchor="middle" font-size="30"` + roleTxt(lit('split') ? 'now' : 'done'));
      return s + '</svg>';
    }
    if (p.mode === 'cmp') {
      const nm = p.names, X0 = nm ? 230 : x0, Wc = nm ? 720 : w;
      const a = p.parts[0].v, b = p.parts[1].v, mx = Math.max(a, b), sc = Wc / mx, H = 330; s = svgOpen(H, 'ps-pwb', 'two bars to compare');
      if (nm) s += T(X0 - 20, 108, nm[0], ` text-anchor="end" font-size="40" font-weight="800" fill="#222"`) + T(X0 - 20, 228, nm[1], ` text-anchor="end" font-size="40" font-weight="800" fill="#222"`);
      s += box(X0, 40, a * sc, 110, 0, fmt(a), !!p.parts[0].unk, 0) + box(X0, 160, b * sc, 110, 1, fmt(b), !!p.parts[1].unk, 1);
      const lo = Math.min(a, b) * sc, gOn = lit('gap');
      s += `<rect x="${(X0 + lo).toFixed(1)}" y="${a < b ? 40 : 160}" width="${((mx - Math.min(a, b)) * sc).toFixed(1)}" height="110" fill="${gOn ? C.nowFill : '#fff'}" stroke="${gOn ? C.now : '#8A96A8'}" stroke-width="3" stroke-dasharray="10 7"/>`;
      s += T(X0 + lo + (mx - Math.min(a, b)) * sc / 2, (a < b ? 40 : 160) + 70, lab(p.gap), ` text-anchor="middle" font-size="50" fill="${!p.gap.unk ? PWB_TXT[2] : st.final ? C.res : C.nowText}" font-weight="800"`);
      return s + '</svg>';
    }
    const W = p.whole.v, H = 330, sc = w / W; s = svgOpen(H, 'ps-pwb', 'part-whole bar model');
    s += box(x0, 30, w, 110, 'whole', fmt(W), p.whole.unk, 4);
    let x = x0; const minW = w * 0.16, ws = p.parts.map(x => Math.max(minW, x.v * sc)), tot = ws.reduce((a, b) => a + b, 0);
    p.parts.forEach((pt, i) => { const bw = ws[i] * w / tot; s += box(x, 160, bw, 110, i, fmt(pt.v), pt.unk, i % 4); x += bw; });
    return s + '</svg>';
  }
  function drawBar(p, st) {
    const H = 230, x0 = 60, w = 880, pw = w / p.d; let s = svgOpen(H, 'ps-bar', 'bar model');
    const split = st.reached('split'), sh = st.reached('shade'), sh2 = st.reached('shade2');
    for (let i = 0; i < p.d; i++) {
      const inA = i < p.n, inB = p.add && i >= p.n && i < p.n + p.add;
      const fill = (inA && sh) ? (st.isNow('shade') ? C.nowFill : '#BBD3F2') : (inB && sh2) ? (st.isNow('shade2') ? C.nowFill : '#E7C7EF') : '#fff';
      s += `<rect x="${x0 + i * pw}" y="40" width="${pw}" height="100" fill="${fill}" stroke="${split ? (st.isNow('split') ? C.now : C.line) : '#8A96A8'}" stroke-width="${st.isNow('split') ? 5 : 3}"/>`;
      if (p.of && st.reached('shade') && i === 0) s += T(x0 + pw / 2, 100, fmt(p.of / p.d), ` text-anchor="middle" font-size="32"` + roleTxt(st.isNow('shade') ? 'now' : 'given'));
    }
    s += `<rect x="${x0}" y="40" width="${w}" height="100" fill="none" stroke="${C.line}" stroke-width="5"/>`;
    if (p.of) s += `<path d="M${x0},164 v16 h${w} v-16" fill="none" stroke="${C.given}" stroke-width="3"/>` + T(x0 + w / 2, 214, fmt(p.of), ` text-anchor="middle" font-size="30"` + roleTxt('given'));
    else s += T(x0 + w / 2, 200, (sh ? (p.n + (sh2 && p.add ? p.add : 0)) : 0) + ' of ' + p.d + ' equal parts', ` text-anchor="middle" font-size="30"` + roleTxt(st.final ? 'res' : 'done'));
    return s + '</svg>';
  }
  // counting: dots in rows of 10, each row counted at its step, the running count beside it
  function drawCount(p, st) {
    const rows = Math.ceil(p.n / 10), H = rows * 70 + 30; let s = svgOpen(H, 'ps-count', 'counters');
    for (let i = 0; i < p.n; i++) { const t = Math.floor(i / 10), now = st.now.includes(t), done = st.done.includes(t);
      s += `<circle cx="${110 + (i % 10) * 64 + (i % 10 >= 5 ? 20 : 0)}" cy="${50 + t * 70}" r="24" fill="#e63946" stroke="${now ? C.now : done ? C.given : '#6e1210'}" stroke-width="${now || done ? 6 : 2}" class="ps-ctr"/>`; }
    for (let t = 0; t < rows; t++) if (st.now.includes(t) || st.done.includes(t)) s += tag(880, 60 + t * 70, fmt(Math.min(p.n, (t + 1) * 10)), st.final && t === rows - 1 ? 'res' : st.now.includes(t) ? 'now' : 'done', 30);
    return s + '</svg>';
  }
  // clock: the hour hand, then the minute hand, then the time
  function drawClock(p, st) {
    const H = 360, cx = 500, cy = 180, R = 170; let s = svgOpen(H, 'ps-clock ps-clock-shared', 'clock');
    const K = window.AwsajClock, ha = ((p.h % 12) + (p.m || 0) / 60) * Math.PI / 6, ma = (p.m || 0) * Math.PI / 30;
    const glow = (ang, len) => `<line x1="${cx}" y1="${cy}" x2="${(cx + Math.sin(ang) * len).toFixed(1)}" y2="${(cy - Math.cos(ang) * len).toFixed(1)}" stroke="${C.nowFill}" stroke-width="30" stroke-linecap="round" class="ps-now"/>`;
    if (st.isNow('hour')) s += glow(ha, R * 0.4 * 0.94 + 6);
    if (st.isNow('minute')) s += glow(ma, R * 0.62 * 0.94 + 6);
    if (K && K.clockSVG) s += K.clockSVG(p.h, p.m || 0, { size: 2 * R }).replace('<svg ', `<svg x="${cx - R}" y="${cy - R}" data-clock="1" `);
    else { const hand = (ang, len, col, w) => `<line x1="${cx}" y1="${cy}" x2="${(cx + Math.sin(ang) * len).toFixed(1)}" y2="${(cy - Math.cos(ang) * len).toFixed(1)}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`;
      s += `<circle cx="${cx}" cy="${cy}" r="${R * 0.94}" fill="#fff" stroke="#222" stroke-width="5"/>`;
      for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6; s += T(cx + Math.sin(a) * R * 0.66, cy - Math.cos(a) * R * 0.66 + 11, i, ` text-anchor="middle" font-size="34" font-weight="700" fill="#222"`); }
      s += hand(ma, R * 0.62, '#D32F2F', 6) + hand(ha, R * 0.4, '#1565C0', 12) + `<circle cx="${cx}" cy="${cy}" r="7" fill="#222"/>`; }
    if (st.isNow('hour')) s += tag(cx - R - 130, cy + 10, 'hour hand', 'now', 28);
    if (st.isNow('minute')) s += tag(cx - R - 140, cy + (st.isNow('hour') ? 56 : 10), 'minute hand', 'now', 28);
    if (st.final) s += tag(cx + R + 120, cy + 14, p.h + ':' + String(p.m || 0).padStart(2, '0'), 'res', 44);
    return s + '</svg>';
  }
  // coins: each coin lights as it is added; the running total hops along a number line (mockup C)
  function drawCoins(p, st) {
    const n = p.coins.length, cw = Math.min(170, 900 / n), H = 400; let s = svgOpen(H, 'ps-coins', 'coins');
    const lit = p.coins.map((c, i) => st.now.includes(i) ? 'now' : st.done.includes(i) ? 'done' : 'off');
    p.coins.forEach((c, i) => { const x = 500 - n * cw / 2 + cw * i + cw / 2, r = cw * 0.4, L = lit[i];
      s += `<circle cx="${x}" cy="90" r="${r}" fill="${L === 'now' ? C.nowFill : L === 'done' ? '#E3EEFB' : '#FFF3C4'}" stroke="${L === 'now' ? C.now : L === 'done' ? C.given : '#9A7B1F'}" stroke-width="${L === 'now' ? 8 : 5}"/>` + T(x, 102, c + (p.unit ? ' ' + p.unit : ''), ` text-anchor="middle" font-size="${Math.min(32, r * 0.7)}" font-weight="700" fill="#111"`); });
    let run = 0; const hops = p.coins.map(c => { const h = { from: run, to: run + c, size: c }; run += c; return h; });
    s += drawHops({ start: 0, hops, op: '+' }, { done: hops.map((h, i) => i).filter(i => lit[i] === 'done'), now: hops.map((h, i) => i).filter(i => lit[i] === 'now'), showStart: true, startRole: 'done', lit: [], final: st.final }, C.given).replace('<svg ', '<svg y="170" height="230" width="1000" ');
    return s + '</svg>';
  }
  // coordinates: the plane (x labels blue, y labels red); start at 0; unit hops across in blue, then up in red, each
  // labeled; the point lights; the last step writes the pair (x blue, y red) in the answer's green box
  function drawPlane(p, st) {
    const [x0, x1] = p.xr, [y0, y1] = p.yr, top = 50, bot = 78, left = 96, right = 70;
    const cell = Math.min((1000 - left - right) / (x1 - x0), 74, 520 / (y1 - y0)), H = Math.round(top + bot + cell * (y1 - y0));
    const gx = left + ((1000 - left - right) - cell * (x1 - x0)) / 2;
    const X = v => gx + (v - x0) * cell, Y = v => top + (y1 - v) * cell;
    const XC = C.given, YC = C.carry, every = (x1 - x0) > 12 || (y1 - y0) > 12 ? 2 : 1;
    const f = v => v < 0 ? '−' + (-v) : String(v), lf = Math.round(Math.min(28, Math.max(18, cell * 0.45))), bs = p.x < 0 ? -1 : 1;
    let s = svgOpen(H, 'ps-plane', 'coordinate plane');
    for (let v = x0; v <= x1; v++) s += `<line x1="${X(v)}" y1="${Y(y0)}" x2="${X(v)}" y2="${Y(y1)}" stroke="#b9c6d3" stroke-width="2"/>`;
    for (let v = y0; v <= y1; v++) s += `<line x1="${X(x0)}" y1="${Y(v)}" x2="${X(x1)}" y2="${Y(v)}" stroke="#b9c6d3" stroke-width="2"/>`;
    // the axes through 0 with arrowheads; x blue, y red
    s += `<line x1="${X(x0)}" y1="${Y(0)}" x2="${X(x1) + 30}" y2="${Y(0)}" stroke="${C.line}" stroke-width="5"/><path d="M${X(x1) + 46},${Y(0)} l-18,-10 v20 z" fill="${C.line}"/>`;
    s += `<line x1="${X(0)}" y1="${Y(y0)}" x2="${X(0)}" y2="${Y(y1) - 26}" stroke="${C.line}" stroke-width="5"/><path d="M${X(0)},${Y(y1) - 42} l-10,18 h20 z" fill="${C.line}"/>`;
    s += T(X(x1) + 40, Y(0) + 44, 'x', ` text-anchor="middle" font-size="34" font-style="italic" font-weight="700" fill="${XC}"`);
    s += T(X(0) - 46, Y(y1) - 28, 'y', ` text-anchor="middle" font-size="34" font-style="italic" font-weight="700" fill="${YC}"`);
    for (let v = x0; v <= x1; v += every) if (v) s += T(X(v), Y(0) + lf + 10, f(v), ` text-anchor="middle" font-size="${lf}" font-weight="700" fill="${XC}"`);
    for (let v = y0; v <= y1; v += every) if (v) s += T(X(0) - 12, Y(v) + lf * 0.36, f(v), ` text-anchor="end" font-size="${lf}" font-weight="700" fill="${YC}"`);
    // start at 0
    const startNow = st.isNow('start');
    s += `<circle cx="${X(0)}" cy="${Y(0)}" r="${startNow ? 16 : 10}" fill="${startNow ? C.nowFill : C.line}" stroke="${startNow ? C.now : C.line}" stroke-width="${startNow ? 6 : 2}" class="ps-start${startNow ? ' ps-now' : ''}"/>`;
    if (startNow) s += tag(X(0) - 34, Y(0) + 46, '0', 'now', 30);
    else if (x0 >= 0 && y0 >= 0) s += T(X(0) - 12, Y(0) + lf + 10, '0', ` text-anchor="end" font-size="${lf}" font-weight="700" fill="${C.line}"`);
    // the hops: one curve per unit with the count at each landing, the move's label in its color (gold box while it is now)
    const hops = (n, axis, col, now) => {
      const sg = n < 0 ? -1 : 1, N = Math.abs(n), big = N > 12; let h = '';
      const pt = i => axis === 'x' ? [X(sg * i), Y(0)] : [X(p.x), Y(sg * i)];
      const seg = big ? [[0, N]] : Array.from({ length: N }, (_, i) => [i, i + 1]);
      const curve = (a, b) => { const [ax, ay] = pt(a), [bx, by] = pt(b); return `M${ax},${ay} ${axis === 'x' ? `Q${(ax + bx) / 2},${ay - cell * 0.7}` : `Q${ax + bs * cell * 0.6},${(ay + by) / 2}`} ${bx},${by}`; };
      if (now) seg.forEach(([a, b]) => { h += `<path d="${curve(a, b)}" fill="none" stroke="${C.nowFill}" stroke-width="16" stroke-linecap="round"/>`; });
      seg.forEach(([a, b]) => { const [ax, ay] = pt(a), [bx, by] = pt(b);
        h += `<path d="${curve(a, b)}" fill="none" stroke="${col}" stroke-width="${now ? 7 : 4}" stroke-linecap="round" class="ps-hop ps-hop-${axis}${now ? ' ps-now' : ''}"/>`;
        h += axis === 'x' ? `<path d="M${bx},${by} l${-sg * 13},-11 M${bx},${by} l${-sg * 2},-17" stroke="${col}" stroke-width="${now ? 6 : 3}" stroke-linecap="round" fill="none"/>`
          : `<path d="M${bx},${by} l${bs * 11},${sg * 13} M${bx},${by} l${bs * 17},${sg * 2}" stroke="${col}" stroke-width="${now ? 6 : 3}" stroke-linecap="round" fill="none"/>`;
        if (!big) h += axis === 'x' ? T((ax + bx) / 2, ay - cell * 0.35 - 6, b, ` text-anchor="middle" font-size="24" font-weight="700" fill="${col}"`)
          : T(ax + bs * (cell * 0.3 + 8), (ay + by) / 2 + 8, b, ` text-anchor="${bs < 0 ? 'end' : 'start'}" font-size="24" font-weight="700" fill="${col}"`); });
      const word = axis === 'x' ? (sg < 0 ? 'left ' : 'across ') + N : (sg < 0 ? 'down ' : 'up ') + N;
      const [ex, ey] = pt(N), [sx, sy] = pt(0);
      // a short move's label keeps off the axis numbers: "down 1" goes under the x numbers; "across 1" goes under them too, or,
      // when the point is below the axis, beside the y numbers
      const row = Y(0) + lf + 48, short = axis === 'x' && N <= 2, under = short && p.y > 0, half = word.length * 8 + 12;
      const lx = axis === 'x' ? Math.max(110, Math.min(890, short && (!under || y0 < 0) ? X(0) + sg * (half + (sg < 0 ? 48 : 10)) : (sx + ex) / 2)) : Math.max(110, Math.min(880, sx + bs * (cell * 0.6 + 96))), ly = axis === 'x' ? (under ? row : Math.max(40, sy - cell * 0.7 - 30)) : sg < 0 ? Math.max(row, (sy + ey) / 2 + 12) : (sy + ey) / 2 + 12;
      if (st.final && axis === 'y' && sg < 0 && N <= 2) return h;      // the pair's box is in this place now
      h += now ? tag(lx, ly, word, 'now', 32) : T(lx, ly, word, ` text-anchor="middle" font-size="30" font-weight="700" fill="${col}"`);
      return h;
    };
    if (st.reached('across') && p.x) s += hops(p.x, 'x', XC, st.isNow('across'));
    if (st.reached('up') && p.y) s += hops(p.y, 'y', YC, st.isNow('up'));
    // the point: muted until it is reached, then lit (gold now, green at the answer)
    const lit = st.reached('point'), px = X(p.x), py = Y(p.y), toRight = px < 760;
    if (lit) s += `<circle cx="${px}" cy="${py}" r="30" fill="${st.final ? '#E3F1E4' : C.nowFill}" stroke="${st.final ? C.res : C.now}" stroke-width="5" class="ps-pt-lit${st.isNow('point') ? ' ps-now' : ''}"/>`;
    s += `<circle cx="${px}" cy="${py}" r="${lit ? 15 : 12}" fill="${lit ? (st.final ? C.res : C.now) : C.done}" class="ps-pt"/>`;
    const nr = toRight && p.x >= 0;      // left of the y-axis its name goes on the left, off the y numbers
    if (p.name && !st.final) s += T(px + (nr ? 36 : -36), p.y < 0 ? Math.max(py + 12, Y(0) + lf + 44) : py - 26, p.name, ` text-anchor="${nr ? 'start' : 'end'}" font-size="34" font-weight="700" fill="${lit ? C.line : C.done}"`);
    // the pair, written last: (x blue, y red) in the answer's green box
    if (st.final) {
      const txt = `${p.name ? p.name + ' ' : ''}(${f(p.x)}, ${f(p.y)})`, w = txt.length * 21 + 40, bh = 58;
      let bx = nr || (toRight && px - 40 - w < 6) ? px + 40 : px - 40 - w, by = py - bh + 6;
      bx = Math.max(6, Math.min(994 - w, bx)); if (p.y < 0) by = Math.max(py - 10, Y(0) + lf + 20);      // under the x numbers, never on them
      by = Math.max(6, Math.min(H - bh - 6, by));
      s += `<rect x="${bx}" y="${by}" width="${w}" height="${bh}" rx="12" fill="#fff" stroke="${C.res}" stroke-width="4" class="ps-pair"/>`;
      s += `<text x="${bx + w / 2}" y="${by + 41}" text-anchor="middle" font-size="36" font-weight="700" fill="${C.res}">${p.name ? esc(p.name) + ' ' : ''}(<tspan fill="${XC}">${f(p.x)}</tspan>, <tspan fill="${YC}">${f(p.y)}</tspan>)</text>`;
    }
    return s + '</svg>';
  }
  // the problem's numbers as boxes: the ones the step uses lit, the answer box filled on the last step
  function drawChips(p, st) {
    if (p.fig) {
      let f = p.fig[st.final ? 1 : 0]; const pl = !st.final && /count (\d+) from the right/i.exec(st.text || '');
      if (pl) {   // "Find the place: count 2 from the right": that place of the chart is lit, as on the last step
        const R = [...f.matchAll(/<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="none" stroke="#444"[^>]*>/g)].sort((a, b) => b[1] - a[1]), c = R[pl[1] - 1];
        if (c) f = f.slice(0, c.index) + `<rect x="${+c[1] + 1}" y="${+c[2] + 1}" width="${c[3] - 2}" height="${c[4] - 2}" rx="5" fill="#FFE45C"/>` + f.slice(c.index);
      }
      return f.replace('<svg', '<svg class="ps-svg ps-chips" role="img"');
    }
    const n = p.list.length + 1, cw = Math.min(200, 940 / n), H = 150; let s = svgOpen(H, 'ps-chips', 'numbers');
    p.list.forEach((x, i) => { const cx = 500 - n * cw / 2 + cw * i + cw / 2, now = st.now.includes(i) || st.lit.some(y => near(y, x)), done = st.done.includes(i);
      s += `<rect x="${cx - cw / 2 + 8}" y="30" width="${cw - 16}" height="86" rx="14" fill="${now ? C.nowFill : '#fff'}" stroke="${now ? C.now : done ? C.done : C.given}" stroke-width="${now ? 6 : 3}"/>` + T(cx, 90, fmt(x), ` text-anchor="middle" font-size="${Math.min(44, cw / (String(x).length * 0.62 + 0.5))}"` + roleTxt(now ? 'now' : 'given')); });
    const cx = 500 - n * cw / 2 + cw * (n - 1) + cw / 2;
    s += `<rect x="${cx - cw / 2 + 8}" y="30" width="${cw - 16}" height="86" rx="14" fill="#fff" stroke="${st.final ? C.res : '#9AA5B4'}" stroke-width="${st.final ? 6 : 3}" stroke-dasharray="${st.final ? '' : '10 8'}"/>`;
    if (st.final) { const at = String(p.ans).replace(/^answer:\s*/i, '');   // the whole answer, smaller when long (never cut inside a number: "2.6, 3.1 and 2")
      s += T(cx, 90, at, ` text-anchor="middle" font-size="${Math.min(40, (cw - 20) / Math.max(1, at.length * 0.55))}"` + roleTxt('res')); }
    else s += T(cx, 90, '?', ` text-anchor="middle" font-size="44" fill="${C.done}"`);
    return s + '</svg>';
  }
  // one equation in boxes (when no other picture fits): a, the sign, b, = and the result
  function drawEq(p, st) {
    return drawChips({ list: [p.a, p.b], ans: fmt(p.r) }, st).replace('ps-chips', 'ps-eq');
  }

  // the view at step k: one picture per part (earlier parts muted, the current part lit), the notes so far
  function partState(pl, pi, k) {
    const evs = pl.evs.filter(e => e.part === pi);
    const done = [], now = [], key = e => e.hop != null ? e.hop : e.col != null ? e.col : e.g != null ? e.g : e.t != null ? e.t : e.i != null ? e.i : e.what;
    // a step with no change of its own keeps the last change lit (it talks about the same thing)
    const last = k < pl.M - 1 && !pl.evs.some(e => e.step === k && !e.final) ? evs.reduce((m, e) => e.step < k && e.step > m ? e.step : m, -1) : -2;
    evs.forEach(e => { if (e.step === k || e.step === last) now.push(key(e)); else if (e.step < k) done.push(key(e)); });
    const reached = w => evs.some(e => e.what === w && e.step <= k) || k === pl.M - 1, isNow = w => evs.some(e => e.what === w && e.step === k);
    const startEv = evs.find(e => e.what === 'start');
    return { k, done, now, reached, isNow, steps: pl.parts.length === 1 && !pl.model.check ? pl.steps : null, M: pl.M, final: k === pl.M - 1 && pi === pl.parts.length - 1, lit: pl.ms[k].n, text: pl.ms[k].t,
      showStart: true, startRole: startEv && startEv.step === k ? 'now' : pi > 0 ? 'res' : 'given' };   // a later part starts from the result carried down
  }
  function partOfStep(pl, k) {
    const at = pl.evs.filter(e => e.step === k && !e.final);
    if (at.length) return at[0].part;
    const before = pl.evs.filter(e => e.step < k && !e.final); if (before.length) { const e = before[before.length - 1]; return e.part; }
    if (k === pl.M - 1) return pl.parts.length - 1 + (pl.model.check ? 1 : 0);
    return 0;
  }
  // the card's own part-whole model beside steps in words: its one empty circle shows "?" and, on the last step, the answer;
  // on a step that adds the ones ("Add the ones: 3 + 4 = 7.") the ones digits of the parts are gold and underlined
  function bondPic(p, st) {
    const html = p.html || ''; if (!/<circle/i.test(html) || !/<line/i.test(html)) return html;
    const d = document.createElement('div'); d.innerHTML = html; const sv = d.querySelector('svg'); if (!sv) return html;
    const cs = [...sv.querySelectorAll('circle')], tx = [...sv.querySelectorAll('text')], A = (e, k) => +e.getAttribute(k) || 0;
    if (cs.length !== 3 || sv.querySelectorAll('line').length !== 2 || cs.some(c => A(c, 'r') < 12)) return html;
    const B = cs.map(c => ({ c, t: tx.filter(t => Math.hypot(A(t, 'x') - A(c, 'cx'), A(t, 'y') - A(c, 'cy')) < A(c, 'r')) })).map(b => Object.assign(b, { s: b.t.map(t => t.textContent.trim()).join('') }));
    const E = B.filter(b => b.s === ''), K = B.filter(b => /^\d+$/.test(b.s)); if (E.length !== 1 || K.length !== 2) return html;
    // the whole is the circle on its own row (above or below the 2 parts)
    const ys = B.map(b => A(b.c, 'cy')), W = B.find((b, i) => ys.every((y, j) => j === i || Math.abs(y - ys[i]) > A(b.c, 'r'))); if (!W || B.filter(b => b !== W).some((b, i, a) => Math.abs(A(b.c, 'cy') - A(a[0].c, 'cy')) > 4)) return html;
    const v = E[0] === W ? +K[0].s + +K[1].s : +W.s - +K.find(b => b !== W).s, an = nums(p.ans);
    if (!(v >= 0) || !(!an.length || an.some(x => near(x, v)) || (an.length === 2 && K.every(b => an.some(x => near(x, +b.s)))))) return html;   // "= 6 + 3" is a key too; an Exit card has none
    const t = K[0].t[0].cloneNode(false), c = E[0].c; t.setAttribute('x', A(c, 'cx')); t.setAttribute('y', A(c, 'cy') + (A(K[0].t[0], 'y') - A(K[0].c, 'cy')));
    t.textContent = st.final ? fmt(v) : '?'; t.setAttribute('fill', st.final ? C.res : '#B77900'); t.setAttribute('font-weight', '800'); t.setAttribute('class', 'ps-bondq'); c.after(t); sv.appendChild(t);
    if (!st.final && /\bones\b[^.]*\d\s*\+\s*\d/.test(st.text || '') && E[0] === W && K.some(b => b.s.length === 2)) K.forEach(b => { const n = b.t[0], q = b.s;
      n.innerHTML = `${q.slice(0, -1)}<tspan fill="#B77900" text-decoration="underline">${q.slice(-1)}</tspan>`; });
    return d.innerHTML;
  }
  /* ---------------------------------------------------------------- fractions: pieces on fraction bars */
  /* A problem that is shown with a fraction (1⁄5 × 6) could reach the picture maker without its line ("1 5 × 6"), so its picture showed
     5 groups of 6, 29 counters for 2⁄9, or a fraction as two number boxes. When the picture of such a problem would be number boxes,
     counters or groups, it is made here from the problem as shown (fracModel): one scene each, drawn by drawFrac.
     add/times/whole/parts: pieces put on bars · take: pieces crossed out · share: 1 share of a bar · area: a part of a part · two: two
     bars to compare · of: a fraction of an amount · nums: the numbers in boxes, each fraction whole */
  const FTOK = /(?<![\d.,/])(?:(\d+)\s+)?(\d+)\/(\d+)(?![\d/])|(?<![\d.,/])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?![\d/]|[.,]\d)/g;
  const fslash = t => clean(t).replace(/\s*\u2044\s*/g, '/').replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').replace(/(\d+)\s+(?=\d+\/)/g, '$1 ').trim();
  const fToks = t => [...String(t).matchAll(FTOK)].filter(m => !m[3] || +m[3] > 0).map(m => m[3] ? { s: m[0], w: +(m[1] || 0), n: +m[2], d: +m[3], v: +(m[1] || 0) + m[2] / m[3], i: m.index } : { s: m[0], w: 0, n: +m[0].replace(/,/g, ''), d: 1, v: +m[0].replace(/,/g, ''), i: m.index });
  const fgcd = (a, b) => b ? fgcd(b, a % b) : a, flcm = (a, b) => a * b / fgcd(a, b);
  const fSay = (n, d) => { const g = fgcd(n, d) || 1, N = n / g, D = d / g, w = Math.floor(N / D), r = N % D; return !r ? String(w) : (w ? w + ' ' : '') + r + '/' + D; };   // 6, 5: "1 1/5"
  // a picture of groups that is right beside a fraction: its two numbers stand in the problem as whole numbers ("5 oranges, each cut into
  // 2 halves": 5 groups of 2; "1⁄4 of 24": 24 shared into 4), never the bottom of a fraction (1⁄5 × 6: 5 groups of 6)
  function fWhole(p, P) {
    const L = fToks(P).filter(t => t.d === 1).map(t => t.v), take = v => { const i = L.findIndex(x => near(x, v)); return i >= 0 && L.splice(i, 1).length > 0; }, div = p.op === '/', A = p.total != null ? p.total : p.a;
    return div ? take(A) && (/ of /.test(' ' + P) || take(A / p.r)) : !/ right\?/.test(P) && take(p.g != null ? p.g : p.a) && take(p.each != null ? p.each : p.b);
  }
  function fracModel(src, shownAns) {
    const P = fslash(src.shownPrompt || src.prompt || ''), S = src.steps.map(x => fslash((x.text || '') + ' ' + (x.change || ''))).join(' ; '), A = fslash(shownAns || src.answer || '').replace(/^answer:\s*/i, '');
    if (!/\d\/\d|(?<!\d)\/\d/.test(P + ' ' + A)) return null;
    const M = x => ({ kind: 'parts', parts: [Object.assign({ vis: 'frac' }, x)] }), int = x => x.d === 1 && Number.isInteger(x.n), un = x => (x.w * x.d + x.n);   // 2 3/5: 13 fifths
    const says = /^[^\d]*? says (?:that )?(.*?)\.?\s+Is [^\d]*? right\?/i.exec(P), B = (says ? says[1] : P).trim(), a1 = fToks(A)[0], av = a1 ? a1.v : null, T = fToks(B);
    // 3/10 of 120; 3/5 of a number is 42
    const of = /(?<![\d/])(\d+)\/(\d+) of (?:(\d[\d,]*)\b(?!\/)|(?:a|the) number is (\d[\d,]*)\b)/.exec(B); if (of && !(says && /\d\/\d/.test(B.slice(of.index + of[0].length)))) {
      const a = +of[1], b = +of[2], N = of[3] ? nums(of[3])[0] : nums(of[4])[0] / a * b; if (a <= b && b <= 12 && Number.isInteger(N / b)) return M({ scene: 'of', b, a, N, find: of[3] ? 'part' : 'whole', ans: fmt(of[3] ? N / b * a : N) }); }
    // a problem of 2 numbers and a sign, or a story that its steps work out with one
    const op1 = /^(\S+(?: \d+\/\d+)?) ([×÷+−-]) (\S+(?: \d+\/\d+)?) =/.exec(B.replace(/^(?:Work out|Find|Multiply|Divide|Add|Subtract)[.:]?\s+/i, ''));
    let op = '', X = null, Y = null, blank = '';
    if (op1 && !/□/.test(op1[1] + op1[3])) { const a = fToks(op1[1])[0], b = fToks(op1[3])[0]; if (a && b && a.s === op1[1] && b.s === op1[3]) { op = op1[2]; X = a; Y = b; } }
    else if (op1 && /[+]/.test(op1[2]) && a1 && T.length === 2) { const k = T[0], t = T[1]; if (Math.abs(av + k.v - t.v) < 1e-9) { op = '+'; blank = op1[1] === '□' ? 'x' : 'y'; X = blank === 'x' ? a1 : k; Y = blank === 'x' ? k : a1; } }
    else if (!op1 && !says && T.length === 2 && av != null && !/□/.test(B)) {
      const [a, b] = T, is = v => Math.abs(v - av) < 1e-9;
      if (a.d > 1 || b.d > 1) {
        if (/ [+] |\badd\b/i.test(S) && is(a.v + b.v)) { op = '+'; X = a; Y = b; }
        else if (/ [−-] |\bsubtract\b/i.test(S) && is(a.v - b.v)) { op = '-'; X = a; Y = b; }
        else if (/ [−-] |\bsubtract\b/i.test(S) && is(b.v - a.v)) { op = '-'; X = b; Y = a; }
        else if (/ × |\bmultiply\b/i.test(S) && is(a.v * b.v)) { op = '×'; X = a; Y = b; }
        else if (/ ÷ |\bdivide\b/i.test(S) && b.v && is(a.v / b.v)) { op = '÷'; X = a; Y = b; }
        else if (/ ÷ |\bdivide\b/i.test(S) && a.v && is(b.v / a.v)) { op = '÷'; X = b; Y = a; }
      } else if (a1.d > 1 && int(a) && int(b)) {
        // "One pitcher fills 2 cups. Sara fills 7 cups.": 7 halves, a bar for each pitcher; "gives away 8 of 40": 1 part of 5
        if (av > 1 && is(b.v / a.v) && a.n > 1 && a.n <= 12 && b.n <= 72) return M({ scene: 'parts', D: a.n, G: Array.from({ length: Math.ceil(b.n / a.n) }, (_, i) => Math.min(a.n, b.n - i * a.n)), ans: a1.s });
        const tot = Math.max(a.n, b.n), part = Math.min(a.n, b.n); if (av < 1 && is(part / tot) && a1.d <= 12) return M({ scene: 'of', b: a1.d, a: a1.n, N: tot, find: 'fr', ans: a1.s }); }
    }
    if (op === '−') op = '-';
    if (op) { const r = op === '×' ? X.v * Y.v : op === '÷' ? X.v / Y.v : op === '+' ? X.v + Y.v : X.v - Y.v, D = flcm(X.d, Y.d);
      const eq = [X.s, op === '-' ? '−' : op, Y.s];
      if (op === '×') { const f = X.d > 1 ? X : Y, w = f === X ? Y : X;
        const part = int(w) && f.d > 1 && !f.w && f.n < f.d && f.d <= 12 && w.n % f.d === 0 && (!/groups? of/i.test(S) && / ÷ /.test(S));   // steps that find 1 part of 24, not 24 groups
        if (!part && int(w) && f.d > 1 && f.d <= 12 && un(f) * w.n <= 72 && w.n >= 1 && Math.ceil(r) <= 15 && !(f.w && w.n === f.d && !op1)) return M({ scene: 'times', D: f.d, G: Array(w.n).fill(un(f)), eq, ans: fSay(un(f) * w.n, f.d) });
        if (int(w) && f.d > 1 && !f.w && f.n < f.d && f.d <= 12 && w.n % f.d === 0) return M({ scene: 'of', b: f.d, a: f.n, N: w.n, find: 'part', ans: fmt(w.n / f.d * f.n) });
        if (X.d > 1 && Y.d > 1 && X.v < 1 && Y.v < 1 && X.d <= 12 && Y.d <= 12) return M({ scene: 'area', x: X, y: Y, eq, ans: fSay(X.n * Y.n, X.d * Y.d) }); }
      if (op === '+' && D <= 24 && r <= 12) { const p = Math.round(X.v * D), q = Math.round(Y.v * D); if (p > 0 && q > 0) return M({ scene: 'add', D, G: [p, q], eq: blank ? (blank === 'x' ? ['?', '+', Y.s, '=', fSay(p + q, D)] : [X.s, '+', '?', '=', fSay(p + q, D)]) : eq, blank, ans: blank ? a1.s : fSay(p + q, D) }); }
      if (op === '-' && D <= 24 && X.v <= 12 && r >= 0) { const p = Math.round(X.v * D), q = Math.round(Y.v * D); if (p > 0 && q > 0) return M({ scene: 'take', D, G: [p], off: q, eq, ans: fSay(p - q, D) }); }
      if (op === '÷' && int(X) && Y.d > 1 && Y.w === 0 && Y.n === 1 && Y.d <= 12 && X.n <= 12) return M({ scene: 'whole', D: Y.d, G: Array(X.n).fill(Y.d), eq, ans: fmt(X.n * Y.d) });
      if (op === '÷' && int(Y) && X.d > 1 && Y.n > 1) { const u = un(X), z = u % Y.n ? Y.n : 1; if (X.d <= 12 && X.v <= 4 && X.d * z <= 72) return M({ scene: 'share', b: X.d, a: u, z, n: Y.n, eq, ans: fSay(u, X.d * Y.n) }); }
    }
    // two amounts to compare, or said to be the same; a number not known yet ("□/10 = 50/100", "10/100 = □/10") is found by the end
    const Q = B.replace(/^(?:Write (?:the sign:?|<, > or =)|Compare|Fill in the box|Circle the sign)[.:]?\s*/i, '').replace(/\?\/(?=\d)/g, '□/').replace(/(^|[=\s])\/(\d+)/g, '$1□/$2').replace(/□\s*\/\s*/g, '□/').replace(/[.]$/, '').trim(), F2 = '(?:\\d+ )?\\d+\\/\\d+|\\d+';
    const tw = new RegExp(`^(${F2}|□\\/\\d+) ?([□=<>]) ?(${F2}|□\\/\\d+)$`).exec(Q);
    if (tw && /\//.test(tw[1] + tw[3])) { const z = [tw[1], tw[3]].map(s => { const m = /^□\/(\d+)$/.exec(s); return m ? { q: true, d: +m[1] } : fToks(s)[0]; }), i = z.findIndex(x => x.q);
      if (i >= 0 && !z[1 - i].q) { const u = z[1 - i].v * z[i].d; if (Math.abs(u - Math.round(u)) < 1e-9) z[i] = { q: true, d: z[i].d, w: 0, n: Math.round(u), v: z[1 - i].v, s: Math.round(u) + '/' + z[i].d }; }
      if (z.every(x => x && x.v != null && x.d <= 100 && x.v > 0) && Math.ceil(Math.max(z[0].v, z[1].v)) <= 8 && !(z.some(x => x.d > 24) && z.some(x => x.v > 1))) return M({ scene: 'two', z, sign: z[0].v > z[1].v + 1e-9 ? '>' : z[0].v < z[1].v - 1e-9 ? '<' : '=', said: tw[2] === '□' || says ? '' : tw[2], q: tw[2] === '□', ans: i >= 0 ? fmt(z[i].n) : ansCore(A) }); }
    // the numbers of the problem in boxes, each fraction whole
    const seen = {}, list = fToks(Q.replace(/□\/\d+/g, m => ' '.repeat(m.length))).concat([...Q.matchAll(/□(\/\d+)/g)].map(m => ({ s: '?' + m[1], i: m.index }))).sort((x, y) => x.i - y.i).map(t => t.s).filter(t => !seen[t] && (seen[t] = 1)).slice(0, 6);
    return list.length ? M({ scene: 'nums', list, ans: ansCore(A).replace(/\s+/g, ' ') }) : null;
  }
  const FR = { ink: '#1A1614', a: '#90CAF9', b: '#FFCC80', c: '#A5D6A7', off: '#8A96A8' };
  // a number as it is read, its fraction with the line: "1 1/5 km"; x: its middle; z: the size of its letters
  function frText(x, y, t, z, col, cls) {
    const P = String(t).split(/((?:□|\?|\d+)\/(?:□|\?|\d+))/).filter(p => p.trim()), wd = p => /^[\d?□]+\/[\d?□]+$/.test(p) ? Math.max(...p.split('/').map(q => q.length)) * z * .66 + z * .2 : p.trim().length * z * .58 + z * .12, W = P.reduce((a, p) => a + wd(p), 0) + (P.length - 1) * z * .14;
    let X = x - W / 2, s = `<g${cls ? ` class="${cls}"` : ''} font-weight="700" fill="${col}">`;
    P.forEach(p => { const w = wd(p), m = X + w / 2; X += w + z * .14; if (/^[\d?□]+\/[\d?□]+$/.test(p)) { const [n, d] = p.split('/'); s += T(m, y - z * .2, n, ` text-anchor="middle" font-size="${z.toFixed(1)}"`) + `<line x1="${(m - w / 2).toFixed(1)}" x2="${(m + w / 2).toFixed(1)}" y1="${y.toFixed(1)}" y2="${y.toFixed(1)}" stroke="${col}" stroke-width="${Math.max(2, z / 11).toFixed(1)}"/>` + T(m, y + z * .9, d, ` text-anchor="middle" font-size="${z.toFixed(1)}"`); } else s += T(m, y + z * .36, p.trim(), ` text-anchor="middle" font-size="${(z * 1.15).toFixed(1)}"`); });
    return { s: s + '</g>', w: W };
  }
  const frAt = (x, y, t, z, col, cls) => frText(x, y, t, z, col, cls).s;
  // a number sentence under a picture: [text, color] one after the other
  function frLine(y, L, z) { const g = z * .5, W = L.map(l => frText(0, 0, l[0], z, '#000').w), tot = W.reduce((a, w) => a + w, 0) + g * (L.length - 1); if (tot > 960) return frLine(y, L, z * 940 / tot); let X = 500 - tot / 2; return L.map((l, i) => { const s = frAt(X + W[i] / 2, y, l[0], z, l[1]); X += W[i] + g; return s; }).join(''); }
  function drawFrac(p, st) {
    const k = st.k, fin = st.final && !st.asking, txt = (st.steps || []).map(x => fslash((x.text || '') + ' ' + (x.change || ''))), said = txt.slice(0, st.asking ? k : k + 1).join(' ; ');
    const has = v => new RegExp('(?<![\\d.,/])(?<!\\d )' + String(v).replace(/[.]/g, '\\.') + '(?![\\d/]|[.,]\\d)').test(said), know = fin || has(p.ans), go = k >= 1 || know, INK = FR.ink, rect = (x, y, w, h, f, o) => `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" fill="${f}"${o || ` stroke="${INK}" stroke-width="3"`}/>`;
    const dash = ` stroke="${FR.off}" stroke-width="2.5" stroke-dasharray="8 6"`, res = C.res, name = p.scene === 'nums' ? 'the numbers of the problem' : p.scene === 'area' ? 'a square cut into equal parts' : 'fraction bars', cls = 'ps-frac ps-frac-' + p.scene + (p.top ? ' ps-frac-top' : '');   // top: shown over the tool picture (cpa.js)

    if (/^(times|add|take|whole|parts)$/.test(p.scene)) {
      const D = p.D, t = p.G.reduce((a, g) => a + g, 0), B = Math.ceil(t / D), cols = B > 8 ? 3 : B > 4 ? 2 : 1, R = Math.ceil(B / cols), bw = [900, 455, 300][cols - 1], x0 = cols > 1 ? 20 : 50, w = bw / D, h = R > 4 ? 76 : 100, runs = p.scene === 'times' || p.scene === 'whole' || p.scene === 'parts', gap = h + (runs || t > D && t % D ? 96 : 62), top = 84;
      const base = top + R * gap, H = base + (p.eq ? 70 : 0) - (runs ? 6 : 0), z = Math.min(36, w * .42), at = i => { const b = Math.floor(i / D); return [x0 + Math.floor(b / R) * (bw + (cols > 2 ? 30 : 50)) + (i % D) * w, top + (b % R) * gap]; };
      let s = svgOpen(H, cls, name), i = 0; const tm = Math.min(.45, 3.6 / p.G.length), off = p.scene === 'take' ? t - p.off : t;
      for (let b = 0; b < B; b++) for (let c = 0; c < D; c++) { const [x, y] = at(b * D + c); s += rect(x, y, w, h, '#fff', dash); }
      // the pieces go on one group at a time, on the first step
      p.G.forEach((n, g) => { s += `<g class="ps-pc${k === 0 ? ' ps-pcin' : ''}" style="--d:${(g * tm).toFixed(2)}s">`; for (let c = 0; c < n; c++, i++) { const [x, y] = at(i), gone = i >= off && go; if (p.blank && !know && (p.blank === 'x') === (g === 0)) { s += rect(x, y, w, h, '#fff', dash); continue; }
        s += rect(x, y, w, h, gone ? '#F4F5F7' : g % 2 ? FR.b : FR.a) + (z >= 26 ? frAt(x + w / 2, y + h / 2, '1/' + D, z, gone ? FR.off : INK) : '') + (gone ? `<path d="M${(x + 5).toFixed(1)} ${y + h - 5}L${(x + w - 5).toFixed(1)} ${y + 5}" stroke="${C.now}" stroke-width="5" stroke-linecap="round"/>` : ''); } s += '</g>'; });
      for (let b = 0; b < B; b++) { const [x, y] = at(b * D); s += rect(x, y, bw, h, 'none', ` stroke="${INK}" stroke-width="5"`); }
      const m = off % D, W = Math.floor(off / D), whole = p.scene === 'whole', last = p.G.length - 1, full = W > 0 && !whole && (know || st.final), cnt = !(st.asking && k < 2);
      if (runs && go) { let u = 0; p.G.forEach((n, g) => { u += n; const [x, y] = at(u - 1); if (full && g !== last) return; const lab = whole ? fmt(u) : g === last && !cnt ? '?/' + D : u + '/' + D; s += frAt(x + w / 2, y + h + 40, whole && g === last && !know ? '?' : lab, whole ? 36 : Math.max(15, Math.min(33, n * w * .4)), g === last ? res : C.done); }); }
      // the bars that are full, and the part past them
      if (full) { for (let b = 0; b < W; b++) { const [x, y] = at(b * D); s += `<rect x="${x - 7}" y="${y - 7}" width="${bw + 14}" height="${h + 14}" rx="10" fill="none" stroke="${res}" stroke-width="7"/>` + T(x + bw / 2, y - 20, '1 whole', ` text-anchor="middle" font-size="38" font-weight="700" fill="${res}"`); }
        if (m) { const [x, y] = at(W * D); s += frAt(x + m * w / 2, y - 42, m + '/' + D, 31, res); } }
      if (whole && !go) for (let b = 0; b < B; b++) { const [x, y] = at(b * D); s += T(x + bw / 2, y - 18, '1 whole', ` text-anchor="middle" font-size="34" font-weight="700" fill="${C.done}"`); }
      if (p.eq) { const c = q => q === p.eq[0] ? '#1565C0' : q === p.eq[2] ? (p.scene === 'take' ? C.now : '#A85B00') : INK, L = p.eq.map((q, j) => [q === '?' && know ? p.ans : q, q === '?' ? (know ? res : INK) : p.scene === 'add' || p.scene === 'take' ? c(q) : INK]); if (!p.blank) L.push(['=', INK], [know ? p.ans : '?', res]); s += frLine(base + 20, L, 38); }
      return s + '</svg>';
    }
    if (p.scene === 'share') {
      const { b, a, z, n } = p, B = Math.ceil(a / b), bw = 900, x0 = 50, h = 110, gap = 170, w = bw / b, c = w / z, u = a * z / n, cut = go; let s = svgOpen(60 + B * gap + 80, cls, name);
      const xy = i => { const q = Math.floor(i / (b * z)); return [x0 + (i % (b * z)) * c, 50 + q * gap]; }, col = [FR.a, FR.b, FR.c, '#CE93D8'];
      for (let i = 0; i < B * b * z; i++) { const [x, y] = xy(i), g = Math.floor(i / u); s += rect(x, y, c, h, i < a * z ? cut ? col[g % 4] : FR.a : '#fff', cut && z > 1 ? ` stroke="${INK}" stroke-width="1.5" stroke-dasharray="6 5"` : ' stroke="none"'); }
      for (let i = 0; i < B * b; i++) { const [x, y] = xy(i * z); s += rect(x, y, w, h, 'none') + (w > 44 && !(cut && z > 1) ? frAt(x + w / 2, y + h / 2, '1/' + b, Math.min(34, w * .4), INK) : ''); }
      if (cut) { for (let i = 0; i < u; i++) { const [x, y] = xy(i); if (!(i % (b * z)) || !i) { const e = Math.min(u - i, b * z - i % (b * z)); s += `<rect x="${(x - 5).toFixed(1)}" y="${y - 5}" width="${(c * e + 10).toFixed(1)}" height="${h + 10}" rx="8" fill="none" stroke="${res}" stroke-width="7"/>`; } } const [x, y] = xy(0); s += T(Math.max(x0 + 60, x + u * c / 2), y + h + 42, '1 share', ` text-anchor="middle" font-size="32" font-weight="700" fill="${res}"`); }
      return s + frLine(50 + B * gap + 50, p.eq.map(q => [q, INK]).concat([['=', INK], [know ? p.ans : '?', res]]), 40) + '</svg>';
    }
    if (p.scene === 'area') {
      const X = p.x, Y = p.y, q = 420, x0 = 290, y0 = 70, cw = q / X.d, rh = q / Y.d, on = go; let s = svgOpen(q + y0 + 130, cls, name);
      for (let r = 0; r < Y.d; r++) for (let c = 0; c < X.d; c++) { const cx = c < X.n, ry = on && r < Y.n; s += rect(x0 + c * cw, y0 + r * rh, cw, rh, cx && ry ? '#81C784' : cx ? FR.a : ry ? '#FFE0B2' : '#fff', on ? ` stroke="${INK}" stroke-width="2"` : ' stroke="none"'); }
      for (let c = 1; c < X.d; c++) s += `<line x1="${(x0 + c * cw).toFixed(1)}" x2="${(x0 + c * cw).toFixed(1)}" y1="${y0}" y2="${y0 + q}" stroke="${INK}" stroke-width="3"/>`;
      s += rect(x0, y0, q, q, 'none', ` stroke="${INK}" stroke-width="5"`) + frAt(x0 + X.n * cw / 2, y0 - 34, X.s, 28, '#1565C0'); if (on) s += frAt(x0 - 44, y0 + Y.n * rh / 2, Y.s, 32, '#A85B00');
      return s + frLine(y0 + q + 62, [[X.s, '#1565C0'], ['×', INK], [Y.s, '#A85B00'], ['=', INK], [know ? p.ans : '?', res]], 40) + '</svg>';
    }
    if (p.scene === 'two') {
      const W = Math.ceil(Math.max(p.z[0].v, p.z[1].v) - 1e-9), bw = Math.min(830, (850 - (W - 1) * 14) / W), h = 100, y0 = 26; let s = svgOpen(390, cls, name);
      p.z.forEach((x, r) => { const y = y0 + r * 140, u = x.w * x.d + x.n, hide = x.q && !know, wh = Math.max(W, 1); s += frAt(62, y + h / 2, hide ? '?/' + x.d : x.s, 34, r ? '#A85B00' : '#1565C0');
        for (let b = 0; b < wh; b++) { const X0 = 130 + b * (bw + 14), w = bw / x.d; if (!hide) s += rect(X0, y, Math.max(0, Math.min(x.d, u - b * x.d)) * w, h, r ? FR.b : FR.a, ' stroke="none"');
          for (let c = 1; c < x.d; c++) s += `<line x1="${(X0 + c * w).toFixed(1)}" x2="${(X0 + c * w).toFixed(1)}" y1="${y}" y2="${y + h}" stroke="${INK}" stroke-width="${w < 14 ? 1 : 2.5}"/>`; s += rect(X0, y, bw, h, 'none', ` stroke="${INK}" stroke-width="4"`); } });
      const [a, b] = p.z, L = x => x.q && !know ? '?/' + x.d : x.s, sg = p.q || !p.said ? (know ? p.sign : '?') : p.said; return s + frLine(345, [[L(a), '#1565C0'], [sg, know ? res : INK], [L(b), '#A85B00']], 38) + '</svg>';
    }
    if (p.scene === 'of') {
      const { a, b, N } = p, one = N / b, w = 900 / b, h = 120, y = 100, s1 = fin || know || has(fmt(one)), tot = p.find !== 'whole' || know, part = p.find === 'fr' || p.find === 'whole' || know; let s = svgOpen(400, cls, name);
      const br = (x, x2, yy, up, t, c) => `<path d="M${x} ${yy + up * 14}V${yy}H${x2.toFixed(1)}V${yy + up * 14}" fill="none" stroke="${c}" stroke-width="4"/>` + T((x + x2) / 2, yy + (up > 0 ? -14 : 42), t, ` text-anchor="middle" font-size="38" font-weight="700" fill="${c}"`);
      for (let i = 0; i < b; i++) s += rect(50 + i * w, y, w, h, i < a ? FR.a : '#fff') + (s1 ? T(50 + i * w + w / 2, y + h / 2 + 13, fmt(one), ` text-anchor="middle" font-size="${Math.min(38, w / (fmt(one).length * .62 + .6)).toFixed(1)}" font-weight="700" fill="${INK}"`) : '');
      s += rect(50, y, 900, h, 'none', ` stroke="${INK}" stroke-width="5"`) + br(50, 950, 74, 1, tot ? fmt(N) : '?', p.find === 'whole' ? res : INK) + br(50, 50 + a * w, y + h + 26, -1, part ? fmt(one * a) : '?', p.find === 'part' ? res : INK);
      return s + frLine(355, [[p.find === 'fr' && !know ? '?' : a + '/' + b, p.find === 'fr' ? res : '#1565C0'], ['of ' + (tot ? fmt(N) : '?') + ' = ' + (part ? fmt(one * a) : '?'), INK]], 38) + '</svg>';
    }
    // the numbers in boxes: a fraction keeps its line; the one that the step uses is lit
    const L = p.list, n = L.length + 1, cw = Math.min(220, 940 / n), H = 190, now = fslash(((st.steps || [])[k] || {}).text || ''), lit = x => new RegExp('(?<![\\d.,/])(?<!\\d )' + x.replace(/[?.]/g, '\\$&') + '(?![\\d/]|[.,]\\d)').test(now); let s = svgOpen(H, cls, name);
    const fit = (x, W) => { const w = frText(0, 0, x, 44, '#000').w; return Math.min(44, 44 * (W - 34) / w); };
    L.concat([null]).forEach((x, i) => { const e = x == null, X0 = 500 - n * cw / 2 + cw * i, on = !e && lit(x), show = e ? (fin ? p.ans : '?') : x.includes('?') && fin && /^\d+$/.test(p.ans) ? x.replace('?', p.ans) : x;
      s += `<rect x="${(X0 + 8).toFixed(1)}" y="25" width="${(cw - 16).toFixed(1)}" height="140" rx="14" fill="${on ? C.nowFill : '#fff'}" stroke="${e ? (fin ? res : '#9AA5B4') : on ? C.now : C.given}" stroke-width="${on || e && fin ? 6 : 3}"${e && !fin ? ' stroke-dasharray="10 8"' : ''}/>` + frAt(X0 + cw / 2, 95, show, fit(show, cw), e && fin ? res : INK); });
    return s + '</svg>';
  }
  function drawPart(p, st, color) {
    const v = p.vis || p.kind;
    if (v === 'frac') return drawFrac(p, st);
    if (v === 'hops') return drawHops(p, st, color);
    if (v === 'column') return drawColumn(p, st, st.steps, st.M);
    if (v === 'pwb') return drawPwb(p, st);
    if (v === 'groups') return drawGroups(p, st);
    if (v === 'arr') return drawArr(p, st);
    if (v === 'shift') return drawShift(p, st);
    if (v === 'pv') return drawPV(p, st);
    if (v === 'bar') return drawBar(p, st);
    if (v === 'round') return drawRound(p, st);
    if (v === 'inv') return drawInv(p, st);   // M12
    if (v === 'count') return drawCount(p, st);
    if (v === 'clock') return drawClock(p, st);
    if (v === 'coins') return drawCoins(p, st);
    if (v === 'plane') return drawPlane(p, st);
    if (v === 'pic') return drawPic(p, st);
    if (v === 'seq') return drawSeq(p, st);
    if (v === 'split') return drawSplit(p, st);
    if (v === 'rcgrid') return drawRC(p, st);
    if (v === 'tally') return drawTally(p, st);
    if (v === 'cmp') return drawCmp(p, st);
    if (v === 'amount') return drawAmount(p, st);
    if (v === 'choice') return drawChoice(p, st);
    if (v === 'shape' && window.AwsajShapes) return window.AwsajShapes.draw(p, st, { C, tag });
    if (v === 'b10' || v === 'b10pic') return drawB10(p, st);
    if (v === 'eq') return drawEq(p, st);
    if (v === 'words') return bondPic(p, st);   // steps in words only (the picture did not fit): the card's own picture, big, in its place
    return drawChips(p, st);
  }
  const partTitle = (p) => p && p.a != null && p.op ? `${fmt(p.a)} ${OPS[p.op]} ${fmt(p.b)}` : p && p.start != null && p.hops ? `${fmt(p.start)} ${p.op === '-' ? '−' : '+'} ${fmt(Math.abs((p.end != null ? p.end : p.ans) - p.start))}` : '';
  const partWord = p => (p && p.op && OPW[p.op]) || (p && p.vis === 'hops' ? 'count on' : 'work it out');

  // a note's numbers in their role colors (given blue + underline, the answer green on the last step)
  function noteHTML(text, given, ansNums, last, carry) {
    return esc(text).replace(new RegExp(NUM, 'g'), (m, at, all) => { const v = +m.replace(/,/g, '');
      const unit = /^\s*(ones?|tens?|hundreds?|thousands?)\b/.test(all.slice(at + m.length));
      // the answer boxed; a given number that equals it ("Count back 4 ... 8 − 4 = 4") only where it is the result (round 8)
      const isRes = !given.some(g => near(g, v)) || /(=|\bis|\bare|:|\bland(?:s|ed)? on|\bstop at|\bmakes?)\s*$/i.test(all.slice(Math.max(0, at - 12), at));
      if (last && ansNums.some(a => near(a, v)) && isRes) return `<b class="ps-r-res">${m}</b>`;
      if (carry && unit && /exchange|regroup|carry|carried|become|make/i.test(text) && !given.some(g => near(g, v))) return `<b class="ps-r-carry">${m}</b>`;
      if (given.some(g => near(g, v))) return `<b class="ps-r-given">${m}</b>`;
      return m; });
  }

  /* ---------------------------------------------------------------- the problems on the page (as regenbtns.js places them, plus the warm-up boxes) */
  let P = null, GP = {}, PM = null;
  const QK = { prereq: 'pre', ido: 'ido', wedo: 'wedo', youdo: 'youdo', exit: 'exit' };
  function places() {
    const secs = P.slides, at = {};
    // a paper (lessons/paper/paper.js): one question per slide; its steps are the paper item's own (GP[q].psteps)
    if (L.paper) { secs.forEach(s => { if (s.dataset.sec === 'Question' && s.dataset.q) at[s.dataset.q] = { el: s, kind: 'slide', ans: (GP[s.dataset.q] || {}).pans || '' }; }); return at; }
    const bar = s => { const b = s.querySelector(':scope > .bar'); return b ? b.textContent.trim() : ''; };
    const keys = p => Object.keys(GP).filter(k => k.startsWith(p + '-')).map(k => +k.split('-')[1]).sort((a, b) => a - b);
    const num = (k, pre) => { const m = new RegExp('^' + pre + ' (\\d+)').exec((GP[k] || {}).label || ''); return m ? +m[1] - 1 : -1; };
    const sl = (sec, extra) => secs.filter(s => s.dataset.sec === sec && (!extra || extra(s)));
    const ansEl = (sec, sel, i) => { const a = sl(sec, s => s.querySelector('.aval'))[0]; const c = a ? a.querySelectorAll(sel)[i] : null; return c ? c.querySelector('.aval') : null; };
    const ansOf = (sec, sel, i) => { const e = ansEl(sec, sel, i); return e ? e.textContent || '' : ''; };
    const wm = sl('Warm-up', s => s.querySelector('.wcell') && !s.querySelector('.aval'))[0];
    const wc = wm ? [...wm.querySelectorAll('.wcell')] : [], wk = keys('warm');
    if (wc.length && wc.length === wk.length) wk.forEach((n, i) => { at['warm-' + n] = { el: wc[i], kind: 'cell', ans: ansOf('Warm-up', '.acell', i), ansEl: ansEl('Warm-up', '.acell', i) }; });
    const chk = sl('Check', s => s.querySelector('.ccell') && !s.querySelector('.aval'))[0];
    const cells = chk ? [...chk.querySelectorAll('.cgrid > .ccell')] : [], pre = keys('pre');
    if (cells.length && cells.length === pre.length) pre.forEach((n, i) => { at['pre-' + n] = { el: cells[i], kind: 'cell', ans: ansOf('Check', '.acell, .ccell', i), ansEl: ansEl('Check', '.acell, .ccell', i) }; });
    [['ido', 'I Do'], ['wedo', 'We Do']].forEach(([part, sec]) => {
      const ss = sl(sec, s => s.querySelector(':scope > .badge.pb')), ks = keys(part);
      if (ss.length === ks.length) ks.forEach((n, i) => { at[part + '-' + n] = { el: ss[i], kind: 'slide' }; });
    });
    const yl = sl('You Do', s => s.querySelector('.ylist') && !s.querySelector('.ylist.ans'))[0];
    const ya = sl('You Do', s => s.querySelector('.ylist.ans'))[0];
    const lis = yl ? [...yl.querySelectorAll('.ylist > li')] : [], yas = ya ? [...ya.querySelectorAll('.ylist.ans > li')] : [];
    const single = sl('You Do', s => s.querySelector(':scope > .badge.pb') && !s.dataset.ms && !/^Extra Practice/.test(bar(s)));
    const yd = Object.keys(GP).filter(k => k.startsWith('youdo-') && /^You Do \d+/.test(GP[k].label));
    const y0 = yd.length ? Math.min(...yd.map(k => num(k, 'You Do'))) : 0;   // a mixed review day numbers its You Do 5 to 8
    yd.forEach(k => { const i = num(k, 'You Do') - y0, key = 'youdo-' + k.split('-')[1];
      if (lis.length === yd.length) at[key] = { el: lis[i], kind: 'row', ans: yas[i] ? (yas[i].querySelector('.a') || {}).textContent || '' : '', ansEl: yas[i] ? yas[i].querySelector('.a') : null, tpl: [...yl.querySelectorAll('template.ypop')][i] };
      else if (single.length === yd.length) at[key] = { el: single[i], kind: 'slide' }; });
    const ex = Object.keys(GP).filter(k => k.startsWith('exit-') && /^Exit \d+/.test(GP[k].label));
    const es = sl('Exit')[0], eb = es ? [...es.querySelectorAll('.egrid > .ecell')] : [];
    if (eb.length === ex.length) ex.forEach(k => { at['exit-' + k.split('-')[1]] = { el: eb[num(k, 'Exit')], kind: 'cell' }; });
    const extra = sl('You Do', s => /^Extra Practice/.test(bar(s)));
    const xp = Object.keys(GP).filter(k => /^Extra Practice \d+/.test(GP[k].label));
    if (extra.length === xp.length) xp.forEach(k => { const part = k.split('-')[0];
      if (part === 'youdo' || part === 'exit') at[part + '-' + k.split('-')[1]] = { el: extra[num(k, 'Extra Practice')], kind: 'slide' }; });
    // Mastery Practice (mastery.js): each problem's slide carries its key
    secs.forEach(s => { const q = s.dataset.msq; if (q && GP[q]) { at[q] = { el: s, kind: 'slide' }; const g = window.AwsajMastery && window.AwsajMastery.sign && window.AwsajMastery.sign(q); if (g) at[q].ans = g; } });
    // Homework (homework.js): one question per slide, with the paper's own steps
    secs.forEach(s => { const q = s.dataset.sec === 'Homework' && s.dataset.q; if (q && GP[q]) at[q] = { el: s, kind: 'slide', ans: GP[q].pans || '' }; });
    return at;
  }
  // the problem's own words (blanks as □; not the badge, tag, buttons, the hidden answer)
  const SKIP = '.bar, .badge, .pp-n, .wtag, .rgb, .psb, .pm, .nnb, .ps-layer, template, .answer, .aval, style, script, svg, .ican, .st, .lead, .np-strip, .stems, .fillwork, .say, .ms-n, .ms-ck, .ms-key, .wk';
  // raw: as main reads it (what decides the steps, the picture and their sources stays the same); else as shown: its
  // fractions as 1⁄4, its decimals whole
  function textOf(el, raw) {
    if (!el) return '';
    const c = el.cloneNode(true);
    c.querySelectorAll('.sbox, .jbox, .kd, .prompt .ms-ln').forEach(b => b.replaceWith(' □ '));
    c.querySelectorAll('.sch, .spick').forEach(x => x.after(' '));   // choice chips side by side: "heavier lighter", not "heavierlighter"
    c.querySelectorAll(SKIP).forEach(x => x.remove());
    if (!raw) {
      c.querySelectorAll('.wansv').forEach(x => x.remove());   // not the answer view a cell may show ("(74 < 94)")
      fracNodes(c);
      c.querySelectorAll('.mglue').forEach(x => x.replaceWith(...x.childNodes));   // the player's no-break wrap can start inside a decimal: 0.<348 = 0>.3
    }
    const t = (raw ? cleanRaw : clean)(c.innerHTML.replace(/<\/(div|p|li)>/g, ' ')).replace(/★/g, '');
    // raw: no list numbers ("1." at the start or after a sentence; keep "than 45."). As shown: every number stays, a list's too. The 5 of
    // "Juice : water = 2 : 5. There are 6 cups" and the 0 of "0. □ □" look the same, and the top of the Steps lost them (Audit 3.0)
    return (raw ? t.replace(/(^|[.?!:]\s)\d{1,2}\.(?=\s)/g, '$1 ') : t).replace(/\s+/g, ' ').trim();
  }
  // the problem's answer boxes, in the order of its □ (the joined digit box, its key in data-an)
  function boxesOf(el) {
    if (!el) return [];
    const c = el.cloneNode(true); c.querySelectorAll(SKIP).forEach(x => x.remove());
    return [...c.querySelectorAll('.sbox, .jbox, .kd')].filter(b => !(b.parentElement && b.parentElement.closest('.sbox, .jbox, .kd')))
      .map(b => ({ an: b.dataset.an || '', cells: b.classList.contains('jbox') ? b.querySelectorAll(':scope > .jd').length : 0, html: b.classList.contains('jbox') ? b.outerHTML : '' }));
  }
  // the problem as its card or its own window (a You Do row's template) holds it, or as its lesson shows it (an assessment question)
  function nodeOf(it) { const a = it.ask, t = a ? a.tpl : it.tpl; if (!t) return a ? a.el : it.el; const d = document.createElement('div'); d.appendChild(t.content.cloneNode(true)); return d; }
  /* the whole problem at the top of the Steps (Ana, 28 Dec: "the problem should still be shown as reference"). A slide often draws its
     number sentence, its story, its table or its chart as a picture, and textOf reads words only, so the top said "Write the answer as a
     mixed number in simplest form" with no 3/4 × 2. headPics: copies of the problem's own pictures, never the finished one (.ms-kp) or a
     mark of Show answer ([data-mg]). kind 'line': words, numbers, signs and empty boxes only, always shown; 'pic': a picture or a table,
     shown unless the step already has the same one large (headSync). lessons/_kit/steps_head_check.js reads every lesson for it. */
  const HEAD_NOT = '.ps-layer, .ps-btn, .talkf, .answer, .aval, .wansv, .ican, .stems, .say, .np-strip, .lead, .bar, .badge, .pp-n, .pm, .nnb, .rgb, .psb, .mg-a, button, template, .ms-kp, .ms-key, .ms-ck, .ms-aid';   // .ms-aid: the first step of a "finish it" problem, worked already (mastery.js, pic)
  const headOut = (v, node) => { const c = v.closest(HEAD_NOT); return !!c && c !== node && node.contains(c); };   // only inside the problem: the page itself has a class stems
  const headTok = t => String(t || '').replace(/\u2044/g, ' ').replace(/[−–]/g, '-').replace(/(\d),(?=\d{3})/g, '$1').toLowerCase().match(/\d+(?:\.\d+)?|[a-z]+|[+×÷=<>%-]/g) || [];
  const headTexts = v => v.tagName.toLowerCase() === 'svg' ? [...v.querySelectorAll('text')].filter(t => !t.querySelector('text') && !t.closest('[data-mg]')) : [];
  const picTok = v => v.tagName.toLowerCase() === 'svg' ? headTexts(v).flatMap(t => headTok(t.textContent)) : headTok(textOf(v));
  // how many of the tokens A are in B, each one used once
  const tokIn = (A, B) => { const c = {}; B.forEach(x => { c[x] = (c[x] || 0) + 1; }); return A.filter(x => c[x]-- > 0).length; };
  // what a drawn number sentence adds to the words: nothing when only its signs, or one number that the words have too, are left ("3/7 + 2/7 = □" drawn again)
  const adds = (A, B) => { const c = {}; B.forEach(x => { c[x] = (c[x] || 0) + 1; }); const l = A.filter(x => !(c[x]-- > 0)), n = l.filter(x => /[\da-z]/.test(x)); return n.length > 1 || n.length === 1 && (l.length > 1 || !B.includes(n[0])); };
  const attr = (e, k) => +e.getAttribute(k) || 0;
  // only words, numbers, signs, fraction bars and empty boxes: a number sentence or a story, not a table, a chart or a number line
  function isLine(v) {
    if (v.tagName.toLowerCase() !== 'svg') return false;
    const T = headTexts(v); if (!T.length || v.querySelector('path, circle, ellipse, polygon, polyline, image, use, foreignObject')) return false;
    const W = v.viewBox.baseVal && v.viewBox.baseVal.width || attr(v, 'width') || 1, sets = v.querySelector('svg, g[transform], text[transform]');
    if (sets) return /[=×÷+−]/.test(T.map(t => t.textContent).join('')) && !v.querySelector('rect');
    if ([...v.querySelectorAll('line')].some(l => Math.abs(attr(l, 'y1') - attr(l, 'y2')) > 1 || Math.abs(attr(l, 'x1') - attr(l, 'x2')) > W * .45)) return false;
    const R = [...v.querySelectorAll('rect')]; if (R.some(r => T.some(t => { const x = attr(t, 'x'), y = attr(t, 'y') - 6; return x > attr(r, 'x') && x < attr(r, 'x') + attr(r, 'width') && y > attr(r, 'y') && y < attr(r, 'y') + attr(r, 'height'); }))) return false;
    return !R.length || T.some(t => /[=×÷+−<>]/.test(t.textContent));   // empty boxes with no sign: a number track
  }
  function headPics(it, said) {
    const node = nodeOf(it), words = headTok(said);
    return [...node.querySelectorAll('svg, img, table')].filter(v => { const o = v.parentElement && v.parentElement.closest('svg, table');
      return !headOut(v, node) && !(o && node.contains(o)) && v.style.display !== 'none' && !v.closest('[data-mg]'); }).map(v => {
      const tok = picTok(v), line = isLine(v), kind = line ? 'line' : 'pic', all = tok.length && tokIn(tok, words) === tok.length;
      if (line && !adds(tok, words) || !line && all && v.closest('.wk') && tok.some(t => /\d/.test(t))) return null;   // the words say it all already; a work space that only repeats its numbers
      return { el: v, kind, tok };
    }).filter(Boolean);
  }
  // the words of the problem line without its tables, which are drawn (headPics), not read out as a row of words; \u0003: a table's box keeps its place
  function headWords(it, t) { const node = nodeOf(it); node.querySelectorAll('table').forEach(e => { const w = textOf(e); if (w && !headOut(e, node) && t.includes(w)) t = t.replace(w, () => w.replace(/[^□]/g, '').replace(/□/g, '\u0003') + ' ').trim(); }); return t; }
  /* the problem line keeps the lines of its slide (Audit 3.0: "128 + □ = □ 128 + □ = □" ran together and broke in the middle). q: the words
     as they come to the window; the same words back with \u0002 ... \u0005 round each line that is a number sentence, a line with answer boxes
     or a line with choices, and \u000e ... \u000f round a choice. A slide that starts with Talk first hides its sentence frame (.tfone, player.css),
     so a frame line that only gives the thinking away ("There are 5 intervals. 500 ÷ 5 = 100 each") is not at the top either; one with a box stays.
     null: the words do not match the slide's, the line stays as it was. */
  function headLines(it, q) {
    const n0 = nodeOf(it); if (!n0) return null;
    const d = n0.cloneNode(true), hid = d.classList.contains('tfone') && !!d.querySelector(':scope > .talkf') && !!d.querySelector('.pvis svg, .pvis img, .pvis table, .gside, .vis');
    d.querySelectorAll('table br, table div, table p, .sfrac br, .jbox br').forEach(e => e.setAttribute('data-nl', ''));
    d.querySelectorAll('.sch, .spick').forEach(e => { e.prepend('\u000e'); e.append('\u000f'); });
    d.querySelectorAll('.tfr > span:nth-child(even)').forEach(e => e.after(' \u0002 '));   // a statement and its True, False
    d.querySelectorAll('br:not([data-nl])').forEach(e => e.replaceWith(' \u0002 '));
    d.querySelectorAll('div:not([data-nl]), p:not([data-nl]), li').forEach(e => { if (hid && e.classList.contains('frame') && !e.classList.contains('tfinfo')) { e.prepend('\u0007 '); e.append(' \u0008'); } e.before(' \u0002 '); e.after(' \u0002 '); });
    const M = []; let line = 0, fr = false; textOf(d).split(' ').forEach(w => { if (w === '\u0002') line++; else if (w === '\u0007') fr = true; else if (w === '\u0008') fr = false; else if (w) M.push({ w, line, fr }); });
    const bare = w => w.replace(/[\u000e\u000f]/g, ''), Q = q.replace(/[\u0002]/g, ' ').split(/\s+/).filter(Boolean), out = []; let m = 0;
    for (const w of Q) {
      if (/^[\u0001\u0003]+$/.test(w)) { out.push({ w, line: out.length ? out[out.length - 1].line : 0 }); continue; }
      let k = m; while (k < M.length && bare(M[k].w) !== w) k++;
      if (k >= M.length || k > m && !/[\u0001\u0003]/.test(q)) return null;
      out.push(M[k]); m = k + 1;
    }
    const L = []; out.forEach(o => { const l = L[L.length - 1]; if (l && l.line === o.line) l.w.push(o.w); else L.push({ line: o.line, fr: o.fr, w: [o.w] }); });
    // a line the slide only broke for room ("50 more than 150" / "is □", "400 → □ →" / "□ → □") is one line here
    for (let i = L.length - 1; i > 0; i--) if (L[i].fr === L[i - 1].fr && (/^(is|are|and|or|=|→)$/.test(L[i].w[0]) || /^[→=+−×÷]$/.test(L[i - 1].w[L[i - 1].w.length - 1]))) { L[i - 1].w.push(...L[i].w); L.splice(i, 1); }
    const has = l => /[□\u000e\u0001\u0003]/.test(l.t); L.forEach(l => { l.t = l.w.join(' '); });
    const F = L.filter(l => l.fr), box = F.some(has), keep = L.filter(l => !l.fr || has(l) || box && /=/.test(l.t));
    if (!keep.length || L.length < 2) return null;
    // a line of numbers (or of choices), short enough to stay whole; a story or an instruction runs on
    const eq = l => l.line !== keep[0].line && /[=→<>≈□\u000e]/.test(l.t) && l.t.length <= (/\u000e/.test(l.t) ? 90 : 60);
    // two sums on one line ("12 + 15 = 27 50 − 27 = 23") are two pieces
    const two = s => s.replace(/(= (?:QR )?(?:□|[\d,.]*\d)(?: (?:dh|cm|m|g|kg|mL|L))?) (?=(?:□|[\d,.]*\d) [+−×÷] [^=]*=)/g, '$1\u0005 \u0002');
    // one long number sentence alone would take 2 lines there anyway: it runs on, so the cards keep their room
    const one = keep.filter(eq), on = l => eq(l) && !(one.length === 1 && l.t.length > 42 && !/\u000e/.test(l.t));
    return keep.map(l => on(l) ? `\u0002${two(l.t.replace(/[\s.]+$/, ''))}\u0005` : l.t).join(' ');
  }
  // the choices of each line as chips, the right one ringed on the last step when the answer names one for each line ("Yes · No (110) · Yes")
  function headChips(h, ans) {
    const G = []; h = h.replace(/\u000e([^\u000f]*)\u000f(?:\s*\u000e[^\u000f]*\u000f)*/g, g => { G.push(g.split('\u000f').map(x => x.replace(/\u000e/g, '').trim()).filter(Boolean)); return `\u000e${G.length - 1}\u000f`; });
    if (!G.length) return h;
    const A = clean(ans || '').replace(/^answer:\s*/i, '').split(/\s*·\s*|[.;]\s+/).map(x => x.trim().toLowerCase()).filter(Boolean), txt = x => x.replace(/<[^>]*>/g, '').trim().toLowerCase();
    const on = G.map((g, i) => A.length === G.length && G.length > 1 || G.length === 1 && g.length === 2 && A.length ? g.findIndex(x => A[i] === txt(x) || A[i].startsWith(txt(x)) && /^[\s.,(:]/.test(A[i].slice(txt(x).length))) : -1), all = on.every(x => x >= 0);
    return h.replace(/\u000e(\d+)\u000f/g, (m, i) => `<span class="ps-chs">${G[i].map((c, j) => `<span class="ps-ch"${all && on[i] === j ? ' data-on="1"' : ''}>${c}</span>`).join('')}</span>`);
  }
  let headN = 0;
  function headCopy(p) {
    const c = p.el.cloneNode(true), n = 'psh' + (++headN) + '-', all = [c, ...c.querySelectorAll('*')], svg = c.tagName.toLowerCase() === 'svg';
    c.querySelectorAll('[data-mg]').forEach(e => e.remove());
    const ids = new Set(all.map(e => e.id).filter(Boolean));   // its own names for its patterns and arrow heads: the slide's are not on screen
    all.forEach(e => { if (e.id) e.id = n + e.id; [...e.classList].filter(x => /^mg-/.test(x)).forEach(x => e.classList.remove(x));
      if (ids.size) [...e.attributes].forEach(a => { const v = a.value.replace(/url\((['"]?)#([^)'"]+)\1\)/g, (m, q, i) => ids.has(i) ? `url(#${n + i})` : m).replace(/^#(.+)$/, (m, i) => /href$/.test(a.name) && ids.has(i) ? '#' + n + i : m); if (v !== a.value) a.value = v; }); });
    c.classList.add('ps-hp');
    // its size, in the letters of the problem line: a number sentence as large as the words, a picture no higher than about 5 lines
    if (svg) {
      const b = p.el.viewBox.baseVal, W = b && b.width || attr(p.el, 'width') || 100, H = b && b.height || attr(p.el, 'height') || 100;
      if (!c.getAttribute('viewBox')) c.setAttribute('viewBox', `0 0 ${W} ${H}`);
      const F = headTexts(p.el).map(t => parseFloat(t.getAttribute('font-size') || (t.closest('[font-size]') || t).getAttribute('font-size') || t.style.fontSize) || 0).filter(Boolean).sort((x, y) => x - y), story = p.kind === 'line' && headTexts(p.el).some(t => /[a-z]{3}/i.test(t.textContent)), f = (story ? F[0] : F[F.length >> 1]) || H / 4;   // a story's words, not its larger fractions, are as large as the line
      const k = Math.min((story ? .95 : p.kind === 'line' ? 1.15 : .8) / f, (story ? 7 : p.kind === 'line' ? 7.2 : p.tok.includes('=') ? 6.6 : 5.2) / H);
      c.removeAttribute('width'); c.removeAttribute('height'); c.setAttribute('style', `width:${(W * k).toFixed(2)}em;aspect-ratio:${W}/${H}`);
    } else c.removeAttribute('style');
    return c;
  }
  // the pictures of the step on screen that hold this one already: its labels, or (a picture with few labels) its shapes
  const shapesOf = v => [...v.querySelectorAll('path, circle, ellipse, polygon, polyline, rect, line, image')].filter(e => !e.closest('defs, [data-mg]')).map(e => e.tagName + ['d', 'points', 'x', 'y', 'cx', 'cy', 'r', 'rx', 'x1', 'y1', 'x2', 'y2', 'width', 'height'].map(a => e.getAttribute(a) || '').join());
  function headSync(st) {
    const L = st.head || []; if (!L.some(p => p.kind === 'pic' && p.node.hidden)) return;
    const seen = [...st.box.querySelectorAll('.ps-parts svg, .ps-parts table, .ps-parts img, .ps-cardpic svg, .ps-cardpic img')].filter(v => !(v.parentElement && v.parentElement.closest('svg, table')) && v.getClientRects().length), all = seen.flatMap(picTok), sh = seen.flatMap(shapesOf);
    L.forEach(p => { if (p.kind !== 'pic' || !p.node.hidden) return;   // once it is needed it stays, so the top does not jump at each step
      const on = p.tok.length >= 4 ? tokIn(p.tok, all) >= p.tok.length * .85 : p.shapes.length > 0 && tokIn(p.shapes, sh) >= p.shapes.length * .85; if (!on) p.node.hidden = false; });
  }
  // the steps the lesson guide gives for this problem ("How to do it"); fr: read with its fractions as shown; card: the
  // problem ({el, tpl, ans}), to check they fit it. The reading chosen for a problem (S.reading) is kept, so the shown
  // re-read (fr) gives the same steps.
  // the problem's Class echo (its ELL access line, lessons/_kit/students_say) for the last step of Steps: the answers are
  // reached by then, so they show filled in (stems.js reads and draws the script)
  function stepSay(q) {
    const SS = window.AwsajStems; if (!SS || !SS.sayOf || !SS.sayHtml) return '';
    const m = /<h4>ELL access<\/h4>\s*<p>([\s\S]*?)<\/p>/.exec((GP[q] || {}).html || ''); if (!m) return '';
    const t = document.createElement('textarea'); t.innerHTML = m[1].replace(/<[^>]+>/g, '');
    const say = SS.sayOf(t.value), hw = window.AwsajCPA && AwsajCPA.homeWhy ? AwsajCPA.homeWhy(q) : ''; return say ? `<span class="ps-sayt">Class echo</span> ${SS.sayHtml(say, true)}${hw}` : '';   // a homework question: its reason under it
  }
  function guideSteps(q, fr, card) {
    const cl = x => fr ? clean(unfrac(x)) : cleanRaw(x);
    const h = (GP[q] || {}).html || '', m = /<h4>How to do it<\/h4>\s*<ol>([\s\S]*?)<\/ol>/.exec(h);
    if (!m) {
      // "How to do it" written as one paragraph: "1. Ones first: ... 2. Tens: ... 3. Read the answers."
      // (or under "Teaching point": "1. Find the 100 counters: 4. 2. Find the 10 counters: 1. ...")
      const pm = /<h4>How to do it<\/h4>\s*<p>([\s\S]*?)<\/p>/.exec(h) || /<h4>Teaching point<\/h4>\s*<p>(1\.\s[\s\S]*?)<\/p>/.exec(h); if (!pm) return null;
      const t = cl(pm[1]);
      const split = re => { const at = []; let want = 1, r;
        while ((r = re.exec(t))) if (+r[1] === want) { at.push([r.index + r[0].length, r.index]); want++; }
        return at.length < 2 ? null : at.map(([a], i) => ({ text: t.slice(a, i + 1 < at.length ? at[i + 1][1] : t.length).trim(), change: '' })).filter(x => x.text); };
      // a step number starts the paragraph or follows the end of a sentence: "= 5. 2. Tens" finds "2." (the older reading ate
      // the space before it), "4 − 1 = 3. 3. Write 37." finds the second "3." (never the answer 3). Those steps only when they
      // fit the card (a note often covers two problems: "Read the answers: 30 and 45" on the card 90 − 60 = 30); else, or
      // when they are not there, the older reading (it stops at "= 5."), as before (S.dropped: the problems where the older
      // reading's numbers do not fit the card either; kept as before, listed to review)
      const NEW = /(?<=^|[.?!)”"’']\s+)(\d{1,2})\.(?=\s+\S)/g, OLD = /(?:^|\s)(\d{1,2})\.\s+(?=\S)/g;
      if (S.reading[q]) return split(S.reading[q] === 'new' ? NEW : OLD);
      const all = split(NEW);
      const why = all && card ? guideMisfit(all, card) : '';
      if (all && !why) { if (card) { S.guideNew.push(q); S.reading[q] = 'new'; } return all; }
      if (all) { S.unfit.push(q); S.unfitWhy[q] = why; }
      const old = split(OLD);
      // the new reading misses part of the answer or its picture, but the older one names numbers not on the card (it
      // would hide the Steps): the new one (its answer is written beside its last step; a picture that does not fit goes)
      if (all && why !== 'numbers' && card && (!old || guideMisfit(old, card) === 'numbers')) { S.guideNew.push(q); S.reading[q] = 'new'; return all; }
      if (card) { S.reading[q] = 'old'; if (old && guideMisfit(old, card) === 'numbers') S.dropped.push(q); }
      return old;
    }
    const li = [...m[1].matchAll(/<li>([\s\S]*?)<\/li>/g)].map(x => cl(x[1])).filter(Boolean).map((t, i) => t.replace(new RegExp('^' + (i + 1) + '\\.\\s+(?=\\S)'), ''));   // not its own list number again ("1. Step: ...")
    return li.length ? li.map(t => ({ text: t, change: '' })) : null;
  }
  // guide steps fit the card ('' when they do, else why not) when they work on the problem the Steps show, give only its
  // answers, reach its whole answer and the Steps can draw it:
  // - numbers (a note often covers two problems: "1. Ones first: 0 − 0 = 0 and 5 − 0 = 5. ... 3. Read the answers: 30 and
  //   45." on the card 90 − 60 = 30). The card's numbers: its words, its answer boxes, the problem the Steps draw (on a card
  //   with two: the one drawn, its parts' numbers); a digit of one of those, and that digit in tens, hundreds (4 gives 40,
  //   400) count too. Each equation of the steps uses only those (or an earlier step's result: its own result then counts
  //   too), and each number of the last step is one of them;
  // - the whole answer: on a card with no answer boxes (the boxes fill on the last step) each number of the answer key (not
  //   its notes in brackets; of a sum, its result) is in the last step or in the short answer the Steps write beside it ("Make a pair from each
  //   column." never ends x: 0, 1, 2 · y: 0, 4, 8 · (0, 0), (1, 4), (2, 8));
  // - the picture: never the place value chart for a problem with its own picture or with no tens and ones in its words
  //   (the area of a shape, groups to count), never plain number chips for a problem with its own picture.
  function guideMisfit(steps, card, picOnly) {
    const node = card.tpl ? (() => { const d = document.createElement('div'); d.appendChild(card.tpl.content.cloneNode(true)); return d; })() : card.el;
    const text = textOf(node, true), keys = boxesOf(node).map(b => b.an).filter(Boolean);
    const ans = (card.ans || (card.el ? (card.el.querySelector('.answer') || {}).textContent || '' : '')).replace(/^\s*answer:\s*/i, '');
    let shown = nums(ans), m = null;
    try { const src = { prompt: text, answer: ans, steps, keys }; if (card.el) cardExtras(src, card.el); m = buildModel(src);
      if (m && m.kind === 'parts') shown = [].concat(...m.parts.map(q => [q.a, q.b, q.c, q.r, q.ans, q.start, q.end].concat((q.hops || []).map(h => h.to)))).filter(x => typeof x === 'number'); } catch (e) { }
    const svgT = card.el ? [...card.el.querySelectorAll('svg text')].filter(t => !t.closest('.pm, button')).map(t => t.textContent).join(' ') : '';   // the labels of its picture count too
    const own = nums(text + ' ' + keys.join(' ') + ' ' + svgT).concat(shown);
    const digits = new Set(own.join('').replace(/\D/g, '').split('').map(Number));
    const fits = n => n == null || own.some(x => near(x, n)) || (Number.isInteger(n) && n >= 0 && digits.has(+String(n).replace(/0+$/, '') || 0) && /^\d0*$/.test(String(n)));
    if (!picOnly) for (const s of steps) for (const e of equations(s.text)) { if (![e.a, e.b, e.c].every(fits)) return 'numbers'; if (e.r != null) own.push(e.r); }
    const last = steps[steps.length - 1].text;
    if (!picOnly && !nums(last).every(fits)) return 'numbers';
    const key = ansCore(ans), lastN = nums(last).concat(key.length <= 40 ? nums(key) : []);
    if (!picOnly && !keys.length && !nums(ansNums(ans)).every(n => lastN.some(x => near(x, n)))) return 'answer';
    // with answer boxes, the boxes and the last step together must hold the whole answer ("60, 600, 6,000" with one box 60
    // and a last step "Count the zeros." does not)
    const boxN = nums(last + ' ' + keys.join(' '));
    if (!picOnly && keys.length && !nums(ansNums(ans)).every(n => boxN.some(x => near(x, n)))) return 'answer';
    // its own picture (not a menu icon, not an svg that only writes numbers: "46  64" to compare)
    const drawn = e => e.tagName !== 'svg' || !!e.querySelector('rect, circle, path, line, polygon, polyline, ellipse, use, image');
    const pic = !!(card.el && [...card.el.querySelectorAll('.wvis, .pvis, .cvis, .evis, .vis, svg, img')].some(e => !e.closest('.pm, button, .ps-layer, .badge, .wtag, .answer') && (e.tagName === 'svg' || e.tagName === 'IMG' ? drawn(e) : [...e.querySelectorAll('svg, img')].some(drawn) || !e.querySelector('svg'))));   // its own picture (not a menu icon)
    const pvWords = /\b(tens?|ones|hundreds?|thousands?|place value|digits?|base[ -](?:10|ten)|rods?|flats?)\b/i.test(text + ' ' + steps.map(x => x.text).join(' '));
    // a yes or no (true or false) answer must be said in the last step, not left at "Explain."
    const yn = /^\s*(yes|no|true|false)\b/i.exec(ans);
    if (!picOnly && yn && !new RegExp('\\b' + yn[1] + '\\b', 'i').test(last)) return 'answer';
    if (m && ((m.kind === 'pv' && (pic || !pvWords)) || ((m.kind === 'chips' || m.kind === 'bar') && pic))) return 'picture';
    // an area or perimeter (square units, cm²): never a number line, a tens and ones chart or a shift (Tim, 10 Dec: the
    // area of a shape drawn as jumps); its own shape shows it
    const areaW = /\b(area|perimeter|square units?|distance around)\b|²/i.test(text + ' ' + ans);
    if (areaW && m && (m.kind === 'pv' || m.kind === 'chips' || (m.kind === 'parts' && m.parts.some(p => p && /^(hops|shift|pv)$/.test(p.vis))))) return 'picture';
    // a tens and ones shift (× 10) only where the card or steps talk place value (not "Draw an array to show 3 × 10")
    if (m && m.kind === 'parts' && !pvWords && m.parts.some(p => p && p.vis === 'shift')) return 'picture';
    // a number line jump must be one the steps work out: its start and end in one of their equations (not "7 − 4 = 3"
    // drawn for steps that work out 34 − 4 and 30 − 3)
    const seqs = [].concat(...steps.map(s => equations(s.text)));
    if (m && m.kind === 'parts' && seqs.length && m.parts.some(p => p && p.vis === 'hops' && !p.seq && !p.groups && !p.skip && p.start != null && p.end != null &&
      !seqs.some(e => { const v = [e.a, e.b, e.c, e.r].filter(x => x != null); return v.some(x => near(x, p.start)) && v.some(x => near(x, p.end)); }))) return 'picture';
    // every answer box the steps work out must be in the picture (not 8 + 2 drawn and 28 + 2 = 30 left out)
    if (m && m.kind === 'parts' && keys.length) {
      const drawn = [].concat(...m.parts.filter(Boolean).map(p => [p.a, p.b, p.r, p.ans, p.start, p.end, p.total, p.g, p.each].concat((p.hops || []).map(h => h.to)))).filter(x => typeof x === 'number');
      const said = nums(last).concat(...seqs.map(e => e.r)).filter(x => x != null), given = nums(text);
      if (nums(keys.join(' ')).some(k => said.some(x => near(x, k)) && !given.some(x => near(x, k)) && !drawn.some(x => near(x, k)))) return picOnly ? 'part' : 'picture';   // part of it drawn: kept (better than no picture)
    }
    return '';
  }
  // a source fits the card ('' when it does, else 'numbers' or 'picture'): its steps work on the card's numbers (guideMisfit),
  // its answer is the card's (the engine's "−3" for 67 + □ = 70 is not), its picture fits. A guide reading that already
  // passed the check (S.reading 'new') or the older reading are checked the same way. The whole answer is not asked here:
  // the last step gets it written beside it.
  // the card's own picture, for steps in words only (no ids; it fills the picture's place)
  // the number line rebuilt from the steps' own words (Tim, 11 Dec: "Strict check now, then rebuild"): each step's jump is
  // read from what it says ("Start at 40.", "Jump back 3.", "Count on: 8, 9.", "40 + 20 = 60", "Jump back 1, 4 times.",
  // "Add 3 tens.", "1 more than 14 is 15.") and drawn on that step; null when the words do not give a line
  function hopsFromWords(src) {
    const S = src.steps || []; if (!S.length || S.length > 12) return null;
    const NW = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
    let start = null, cur = null, startStep = 0; const hops = [];
    const push = (to, k, size) => { if (cur == null || near(to, cur)) return false; hops.push({ from: cur, to, size: Math.abs(size != null ? size : to - cur), step: k }); cur = to; return true; };
    const split = (to, k, d) => { const sg = Math.sign(to - cur), A = Math.abs(to - cur); if (d && A % d === 0 && A / d >= 2 && A / d <= 20) { for (let i = 0, n = A / d; i < n; i++) push(cur + sg * d, k, d); } else push(to, k); };
    const BK = /\b(back|take|takes|subtract|subtracts|down|away|less|fewer|before)\b/;
    for (let k = 0; k < S.length; k++) {
      const t = normOps(String(S[k].text || '')).toLowerCase().replace(/(\d),(?=\d{3}\b)/g, '$1').replace(/\b(one|two|three|four|five|six|seven|eight|nine)\b/g, w => NW[w]);
      if (/\d\s*\/\s*\d|\d\.\d/.test(t)) return null;   // fractions and decimals: not this builder
      let m, did = false;
      const d = (m = /\bin (\d+)s\b/.exec(t)) ? +m[1] : /\bin tens\b|\bjumps? of (?:10|ten)\b|\bone ten at a time\b/.test(t) ? 10 : /\bin hundreds\b/.test(t) ? 100 : /\bin ones\b|\bone at a time\b/.test(t) ? 1 : (m = /\b(?:jumps?|hops?) of (\d+)\b/.exec(t)) ? +m[1] : null;
      // where the line starts
      if ((m = /\b(?:start|begin|starting)\s+(?:at|on|from|with)\s+(?:the\s+(?:larger|bigger|greater|smaller|first|whole)\s+(?:number\s*)?,?\s*)?(\d+)\b/.exec(t)) || (m = /\b(?:find|put (?:your )?finger on|point to|mark)\s+(\d+)\b(?!\s*(?:more|less|jumps?|hops?|times|tens|ones|numbers?|parts?|pairs?|groups?|facts?|digits?|ways?))/.exec(t))) {
        if (start == null || !hops.length) { start = cur = +m[1]; startStep = k; } }
      // a count: "Count on: 8, 9." / "Count back 3: 9, 8, 7." / "Count in 10s: 20, 30, 40."
      const run = /\bcount/.test(t) && (m = /(\d+(?:\s*,\s*\d+)+)/.exec(t.replace(/^.*?\bcount[^:]*?:\s*/, ' '))) ? nums(m[1]) : null;
      if (run && run.length >= 2) { const dd = run[1] - run[0];
        if (dd && run.every((x, i) => !i || near(x - run[i - 1], dd))) {
          if (cur == null) { const fm = /\bfrom (\d+)/.exec(t); start = cur = fm ? +fm[1] : run[0]; startStep = k; }
          if (!run.slice(near(run[0], cur) ? 1 : 0).every(x => (near(Math.abs(x - cur), Math.abs(dd)) && push(x, k, Math.abs(dd))))) return null;
          did = true; } }
      // an equation the step works: "40 + 20 = 60", "13 - 3 = 10"
      if (!did && (m = /(\d+)\s*([+\-])\s*(\d+)\s*=\s*(\d+)/.exec(t))) { const a = +m[1], b = +m[3], c = +m[4], op = m[2];
        if (near(op === '+' ? a + b : a - b, c)) {
          if (cur == null) { start = cur = a; startStep = k; }
          if (near(cur, a)) { split(c, k, d || (/\btens\b/.test(t) && b % 10 === 0 && b <= 90 ? null : null)); did = true; }
          else if (op === '+' && near(cur, b)) { split(c, k, d); did = true; } } }
      // "Jump to 10." / "Count on to 20."
      if (!did && cur != null && (m = /\b(?:jump|hop|count on|count back|count up|go|move)\s+(?:back\s+|on\s+|forward\s+)?to\s+(\d+)\b/.exec(t))) { split(+m[1], k, d); did = true; }
      // "Jump 3 times." / "Jump back 1, 4 times."
      if (!did && cur != null && (m = /\b(?:jump|hop|count)(?:\s+(back|on|forward|up))?\s+(?:1(?:,|\s+each\s+time,)\s*)?(\d+)\s+times\b/.exec(t))) { const n = +m[2], sg = BK.test(m[1] || '') || /\bback\b/.test(t) ? -1 : 1, sz = d || 1;
        if (n > 20) return null; for (let i = 0; i < n; i++) push(cur + sg * sz, k, sz); did = true; }
      // "Draw 3 jumps back." / "Make 4 jumps of 5."
      if (!did && cur != null && (m = /\b(\d+)\s+(?:jumps|hops)\s*(back|on|forward)?(?:\s+of\s+(\d+))?/.exec(t)) && /\b(draw|make|jump|do|take|hop)\b/.test(t)) { const n = +m[1], sz = +m[3] || d || 1, sg = /back/.test(m[2] || '') || BK.test(t) ? -1 : 1;
        if (n > 20) return null; for (let i = 0; i < n; i++) push(cur + sg * sz, k, sz); did = true; }
      // "Jump back 3.", "Count on 5.", "Add 3 tens.", "Take away 4."
      if (!did && (m = /\b(jump|jumps|hop|hops|count on|count back|count up|count down|add|adds|take away|takes away|take|subtract|go back|go on|go forward|move)\s+(back|on|forward|up|down|away)?\s*(\d+)(\s+(?:tens|ones|hundreds|more|less))?\b(?!\s*(?:times|jumps|hops))(?:\s+(?:to|and land on|landing on|onto)\s+(\d+))?/.exec(t))) {
        if (cur == null) return null;
        const n = +m[3] * (/tens/.test(m[4] || '') ? 10 : /hundreds/.test(m[4] || '') ? 100 : 1), sg = BK.test(m[1] + ' ' + (m[2] || '') + ' ' + (m[4] || '')) ? -1 : 1, to = cur + sg * n;
        if (m[5] && !near(+m[5], to)) return null;
        split(to, k, d || (/tens/.test(m[4] || '') && /\b(?:jumps?|hops?|one at a time|in tens)\b/.test(t) ? 10 : null)); did = true; }
      // "Step on 1.", "Move 1 step on.", "Step back 1.", "Step to the next number.", "Say the next number."
      if (!did && cur != null && ((m = /\b(?:step|steps|move)\s+(on|back|forward)?\s*(\d+)\s*(?:steps?|boxe?s?)?\s*(on|back|forward)?\b/.exec(t)) && /\b(on|back|forward)\b/.test((m[1] || '') + ' ' + (m[3] || '') + ' ' + t))) { const n = +m[2], sg = /back/.test((m[1] || '') + (m[3] || '')) ? -1 : 1;
        if (n <= 20) { for (let i = 0; i < n; i++) push(cur + sg, k, 1); did = true; } }
      if (!did && cur != null && /\b(?:the )?next number\b/.test(t) && !/\d+\s+more/.test(t)) { push(cur + 1, k, 1); did = true; }
      if (!did && cur != null && /\b(?:the )?number before\b/.test(t)) { push(cur - 1, k, 1); did = true; }
      // "1 more than 14 is 15."
      if (!did && (m = /\b(\d+)\s+(more|less)\s+than\s+(\d+)\s+is\s+(\d+)\b/.exec(t))) { const a = +m[3], r = +m[4];
        if (near(m[2] === 'more' ? a + +m[1] : a - +m[1], r)) { if (cur == null) { start = cur = a; startStep = k; } if (near(cur, a)) { split(r, k, d); did = true; } } }
      // "Land on 13." checks where we are
      if ((m = /\b(?:land|lands|landed|stop|stops|end|ends)\s+(?:on|at)\s+(\d+)\b/.exec(t)) && cur != null && hops.length && !near(cur, +m[1])) {
        if (did) return null; split(+m[1], k, d); }
    }
    if (start == null || !hops.length || hops.length > 20 || hops.some(h => !(h.size > 0))) return null;
    return { vis: 'hops', start, startStep, hops, end: cur, ans: cur, op: hops[0].to > hops[0].from ? '+' : '-', words: true };
  }
  // why a number line does not match its steps (strict check), or '' when it does
  function nlMisfit(data) {
    const { src, plan: P } = data, ms = P.ms, parts = P.parts, M = P.M;
    // a worked example on another card's numbers (round 5: A15, B14, B17) is not this problem's line
    if (src.example) return 'a worked example, not the card';
    const BACK = /\b(back|take|takes|taking|subtract|minus|less|fewer|down|left|before)\b|−|-\s*\d/i, FWD = /\b(on|forward|add|adds|plus|more|up|right|after)\b|\+/i;
    for (let pi = 0; pi < parts.length; pi++) { const p = parts[pi]; if (!p || p.vis !== 'hops') continue;
      const H = p.hops || []; if (!H.length) return 'no jumps';
      // the line starts where the problem or a step says (round 6: a line from 0 that no step names)
      if (!p.groups && !p.skip && !p.seq && !nums(src.prompt + ' ' + src.steps.map(x => (x.text || '') + ' ' + (x.change || '')).join(' ')).some(x => near(x, p.start))) return `the line starts at ${p.start}, which nothing names`;
      if (H.some(h => h.to === h.from || !(Math.abs(h.size || (h.to - h.from)) > 0))) return 'a jump of 0';
      for (const e of P.evs.filter(e => e.part === pi && e.what === 'hop' && !p.words)) { const h = H[e.hop], m = ms[e.step], sz = Math.abs(h.to - h.from);
        const says = m.n.some(x => near(x, h.to)) || (m.n.some(x => near(x, sz)) && /\b(jump|jumps|hop|hops|count|counts|add|adds|take|takes|subtract|more|less|back|on|forward|times)\b/.test(m.t));
        if (!says) return `jump ${h.from} to ${h.to} on step ${e.step + 1}, whose words do not say it`;
        const bk = BACK.test(m.t), fw = FWD.test(m.t), dir = Math.sign(h.to - h.from);
        if (bk && !fw && dir > 0) return `step ${e.step + 1} says back, the jump goes on`;
        if (fw && !bk && dir < 0 && !/\bcount on\b/.test(m.t)) return `step ${e.step + 1} says on, the jump goes back`; }
      // every jump a step names is drawn on that step ("Jump back 3.", "Count on 5.", "Add 3 tens.", "Draw 3 jumps back.")
      const onK = k => P.evs.filter(e => e.part === pi && e.what === 'hop' && e.step === k).map(e => H[e.hop]);
      for (let k = 0; k < M; k++) { const t = ms[k].t, hk = onK(k), last = k === M - 1;
        const re = /\b(?:jump|jumps|hop|hops|count on|count back|count up|count down|add|take away|subtract)\s+(?:on\s+|back\s+|forward\s+|up\s+)?(\d+)(\s+(?:tens|hundreds|ones))?\b(?!\s*times)/gi; let m;
        while ((m = re.exec(t))) { const n = +m[1] * (/tens/i.test(m[2] || '') ? 10 : /hundreds/i.test(m[2] || '') ? 100 : 1);
          const hkSum = hk.reduce((a, h) => a + Math.abs(h.to - h.from), 0);   // "Count on 3: 62, 63, 64." draws 3 jumps of 1
          if (!H.some(h => near(Math.abs(h.to - h.from), n) || near(h.to, n)) && !(H.length >= 2 && near(Math.abs(H[H.length - 1].to - H[0].from), n)) && !near(hkSum, n)) return `step ${k + 1} says a jump of ${n} the line does not draw`;
          if (!last && !hk.length && !P.evs.some(e => e.part === pi && e.what === 'hop' && e.step < k)) return `step ${k + 1} says a jump of ${n} but draws none`; }
        // "Draw 3 jumps back." / "Jump back 4 times.": that many jumps
        const cm = /\b(\d+)\s+(?:jumps|hops)\b|\b(?:jump|hop|count)(?:\s+(?:back|on|forward|up))?\s+(?:1,\s*)?(\d+)\s+times\b/i.exec(t);
        if (cm && hk.length && hk.length !== +(cm[1] || cm[2]) && H.length !== +(cm[1] || cm[2])) return `step ${k + 1} says ${cm[1] || cm[2]} jumps, the line draws ${hk.length}`;
        // a step that names a jump draws it on that step (round 6: "Step on 1." drew nothing, the hop came a step late)
        if (!last && !hk.length && !(p.wskip && /\b(?:that is|count the|is) \d* ?jumps?\b|\bjumps?\b.*\b\d+\b/i.test(t) && P.evs.some(e => e.part === pi && e.what === 'hop' && e.step < k)) && /\b(jump|jumps|hop|hops|step on|step back|step to|steps? (?:on|back|forward)|move (?:\d+ )?(?:steps? )?(?:on|back|forward)|next number|number before|count on|count back|count up|count down)\b/.test(t)) return `step ${k + 1} names a jump but draws none`;
        if (/\bcount(?:ing)? (?:on|up)\b/.test(t) && !/\bback\b/.test(t) && H.length && H.every(h => h.to < h.from)) return `step ${k + 1} counts on, the jumps go back`;
        // "Count on: 8, 9." names a run of numbers the jumps should land on
        const run = /\bcount(?:s|ing)?\s+(?:on|back|up|down)\b[^.]*?(\d+(?:\s*,\s*\d+)+)/i.exec(t);
        if (run && !hk.length && !last) return `step ${k + 1} counts but draws no jumps`;
        if (run) { const rn = nums(run[1]), d = Math.sign(rn[rn.length - 1] - rn[0]); if (d && H.some(h => Math.sign(h.to - h.from) === -d) && !H.some(h => Math.sign(h.to - h.from) === d)) return `step ${k + 1} counts one way, the jumps go the other`; } } }
    // the line lands on the answer
    const lp = parts[parts.length - 1], end = lp && lp.vis === 'hops' ? (lp.end != null ? lp.end : lp.hops[lp.hops.length - 1].to) : null;
    const keyN = nums(src.keys && src.keys.length ? src.keys.join(' ') : ansNums(src.answer));
    // a count of jumps ("That is 5 jumps.", round 5 B19) is the answer, not the landing
    const nJ = lp && lp.vis === 'hops' && lp.hops.every(h => Math.abs(h.to - h.from) === 1) ? lp.hops.length : -1, lastT = ms[M - 1] ? ms[M - 1].t : '';
    if (end != null && lp.wskip && lp.div && keyN.some(x => near(x, lp.hops.length))) return '';   // L5 Q3: a bare division counts the jumps
    if (end != null && keyN.length === 1 && near(keyN[0], nJ) && /\bjumps?\b/.test(src.steps.map(x => x.text).join(' ').toLowerCase())) return '';
    if (end != null && keyN.length && !data.model.check && !keyN.some(x => near(x, end))) return `the line lands on ${end}, the answer is ${keyN.join(', ')}`;
    return '';
  }
  function cardPicHTML(it) {
    const from = it.ask ? it.ask.el : it.el, pic = from && from.querySelector(it.kind === 'sheet' ? '.vis svg, .vis img' : '.pvis svg, .cvis svg, .evis svg, .wvis svg, .ymini svg, .vis svg, .pvis img, .cvis img, .evis img, .wvis img, :scope > svg, :scope > img');
    if (!pic || pic.closest('.pm, button')) return '';
    const c = pic.cloneNode(true); c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(x => x.removeAttribute('id'));
    c.classList.add('ps-ownpic'); c.removeAttribute('width'); c.removeAttribute('height');
    c.setAttribute('style', 'width:100%;height:auto;max-height:100%;display:block;margin:auto');
    return c.outerHTML;
  }
  function srcMisfit(src, card) {
    const steps = src.steps.map(x => ({ text: String(x.text || x.do || '') + (x.change ? ' ' + x.change : '') }));
    const node = card.tpl ? (() => { const d = document.createElement('div'); d.appendChild(card.tpl.content.cloneNode(true)); return d; })() : card.el;
    const keys = nums(boxesOf(node).map(b => b.an).filter(Boolean).join(' ')), sa = nums(ansCore(src.answer));
    // an answer that is not the card's (the engine's "−3" for 67 + □ = 70, 38 × 47 on the card 24 × 12)
    if (src.from !== 'guide' && keys.length && sa.length && !keys.every(k => sa.some(x => near(x, k)))) return 'numbers';
    const neg = x => /(^|[^\d\w])[-−]\s*\d/.test(String(x || ''));
    if (src.from !== 'guide' && neg(ansCore(src.answer)) && !neg(keys.join(' ') + ' ' + (card.ans || '')) && !neg(textOf(node, true))) return 'numbers';
    // another problem's numbers: the card's numbers are its words, the labels of its picture, its boxes and its answer key;
    // a step's own working counts too (the result of an equation; the parts of a sum that gives a card number: "Add: 6 + 6"
    // for 12 square units; a digit in tens or hundreds). The last step may name only those; a run where most numbers are
    // foreign works on another problem. A strategy's own numbers ("Think 7 × 4 = 28. Double it.") are fine.
    const svgT = card.el ? [...card.el.querySelectorAll('svg text')].filter(t => !t.closest('.pm, button')).map(t => t.textContent).join(' ') : '';
    const ansK = card.ans || (card.el ? (card.el.querySelector('.answer') || {}).textContent || '' : '');
    const own = nums(textOf(node, true) + ' ' + svgT + ' ' + keys.join(' ') + ' ' + ansK + ' ' + (src.from === 'guide' ? '' : ansCore(src.answer)));
    const ok = x => own.some(y => near(x, y));
    // the result of the card's own sum (437 + 218 = on a card with no answer key gives 655)
    try { for (const e of expressions(textOf(node, true))) { const v = e.a != null && e.b != null ? calc(e.a, e.op, e.b) : null; if (v != null && isFinite(v)) { own.push(v); if (e.op2 && e.c != null) { const w = calc(v, e.op2, e.c); if (isFinite(w)) own.push(w); } } } } catch (e) { }
    for (const s of steps) { for (const e of equations(s.text)) if (e.r != null) own.push(e.r);
      for (const e of expressions(s.text)) { const v = e.a != null && e.b != null ? calc(e.a, e.op, e.b) : null; if (v != null && isFinite(v) && ok(v)) own.push(e.a, e.b); } }
    const digits = new Set(own.join('').replace(/\D/g, '').split('').map(Number));
    // a number the card writes with a digit to fill ("6 □ 4" gives 604, 614)
    const holes = [...textOf(node, true).matchAll(/(\d+)\s*□\s*(\d+)/g)].map(m => new RegExp('^' + m[1] + '\\d' + m[2] + '$'));
    const fits = n => ok(n) || holes.some(r => r.test(String(n))) || (Number.isInteger(n) && n >= 0 && /^\d0*$/.test(String(n)) && digits.has(+String(n).replace(/0+$/, '') || 0));
    // counting out loud ("Count in tens: 10, 20, 30, 40", "Try 4: 4, 8, 12, 16, 20"): the numbers of a run with one step size
    for (const s of steps) for (const run of s.text.match(/\d[\d,.]*(?:,\s+\d[\d,.]*){2,}/g) || []) {
      const v = run.split(/,\s+/).map(x => +x.replace(/,/g, '')); if (v.every((x, i) => i < 2 || near(x - v[i - 1], v[1] - v[0]))) own.push(...v); }
    // only strong signs of another problem hide the Steps (Tim, 11 Dec): small numbers (12 or less: counting the picture,
    // a step's own count) never do; the last step gives a result ("= 45", "Write 45", ": 45") that is not the card's; or
    // most of the bigger numbers of the run are not the card's
    const big = n => Math.abs(n) > 12;
    const all = [...new Set(nums(steps.map(s => s.text).join(' ')))].filter(big), bad = all.filter(n => !fits(n));
    const lastT = steps[steps.length - 1].text, lastBad = [...lastT.matchAll(/(?:=|\bwrite\b|:)\s*(\d[\d,]*(?:\.\d+)?)/gi)].map(m => +m[1].replace(/,/g, '')).filter(n => big(n) && !fits(n));
    // Advanced Practice and homework steps are written with their problem, so a number the card does not show is their own working
    // ("6 yards = 18 feet", "7/20 = 35/100", the primes from 40 to 50), never another problem's
    if (!(card.own && /^(guide|paper)$/.test(src.from)) && (lastBad.length || (bad.length >= 3 && bad.length * 3 > all.length * 2))) return 'numbers';
    let pic = ''; try { pic = guideMisfit(steps, card, true); } catch (e) { }
    return pic === 'picture' ? 'picture' : '';
  }
  // the answer key's answers: each part (between ·) after its last "=", without its notes in brackets ("60 − 40 = 20 · 80 − 30
  // = 50" gives 20 · 50; "x: 0, 1, 2 · y: 0, 4, 8 · (0, 0), (1, 4), (2, 8)" all of it)
  const ansNums = a => String(a || '').replace(/\([^)]*[A-Za-z][^)]*\)/g, ' ').split(/\s*·\s*/).map(x => /=/.test(x) && !/[<>]/.test(x) ? x.slice(x.lastIndexOf('=') + 1) : x).join(' · ');
  // what the card's own picture gives the Steps (its grid, objects, split, rows and columns, tally, amount, choices)
  function cardExtras(src, el) {
    const v = el.querySelector('.wvis, .pvis, .cvis, .evis, .vis');
    try { const g = gridOf(v || el); if (g) src.grid = g; } catch (e) { }
    // homework and warm-up papers name the one solid they draw ("How many edges?" under a picture)
    { const so = v ? [...v.querySelectorAll('[data-solid]')] : []; if (so.length === 1) src.solid = so[0].getAttribute('data-solid'); }
    try { const pc = picOf(v); if (pc) src.pic = pc; } catch (e) { }
    try { const sp = splitOf(v); if (sp) src.split = sp; } catch (e) { }
    try { const rc = rcOf(v); if (rc) src.rc = rc; } catch (e) { }
    try { const tl = tallyOf(v); if (tl) src.tally = tl; } catch (e) { }
    try { const am = amountOf(v); if (am) src.amount = am; } catch (e) { }
    src.choices = [...el.querySelectorAll('.sch, .spick')].map(e => e.textContent);
    src.chFrac = !!el.querySelector('.sch .sfrac, .spick .sfrac, .sch svg, .spick svg');
    return src;
  }

  /* ---------------------------------------------------------------- the lesson's papers (warm-up, homework, exit) */
  let papers = null;
  const normP = s => clean(s).replace(/□/g, ' ').replace(/[−–]/g, '-').replace(/×/g, 'x').replace(/÷/g, '/').replace(/\s+/g, ' ').replace(/[ .]+$/, '').trim().toLowerCase();
  function loadPapers() {
    if (papers) return papers;
    const slug = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1];
    papers = (async () => {
      const out = new Map();
      // only a lesson page has a parts.json (the paper player, lessons/paper/, does not: a 404 is a console error there)
      if (!slug || (window.LESSON || {}).review || /^papers?$/.test(slug) || !document.querySelector('#stage section[data-sec="Title"]')) return out;
      try {
        const r = await fetch(DIR + '../papers/' + slug + '/parts.json'); if (!r.ok) return out;
        const d = await r.json(), files = [];
        (d.parts || []).forEach(pt => Object.values(pt.levels || {}).forEach(f => files.push(f)));
        for (const f of [...new Set(files)]) {
          try { const rr = await fetch(DIR + '../../' + f.replace(/^\//, '')); if (!rr.ok) continue; const pj = await rr.json();
            const items = pj.items || [].concat(...(pj.sections || []).map(s => s.items || []));
            items.forEach(it => { const st = paperSteps(it); if (st && it.prompt) { const k = normP(it.prompt); if (k.length >= 3 && /\d/.test(k) && !out.has(k)) out.set(k, { item: it, steps: st, file: f }); } });
          } catch (e) { }
        }
      } catch (e) { }
      return out;
    })();
    return papers;
  }
  // a paper question's own steps (the paper player puts the item's steps_detail / steps in GP[q].psteps)
  function ownPaper(q) {
    const g = (L.paper || /^hw-/.test(q)) && GP[q]; if (!g || !g.psteps) return null;
    const st = paperSteps({ steps_detail: Array.isArray(g.psteps) && g.psteps.length && typeof g.psteps[0] === 'object' ? g.psteps : null, steps: g.psteps });
    return st ? { item: { paper_answer: g.pans || '', kind: g.pkind || '' }, steps: st } : null;
  }
  function paperSteps(it) {
    if (Array.isArray(it.steps_detail) && it.steps_detail.length) return it.steps_detail.map(s => stepOf(s));
    if (Array.isArray(it.steps) && it.steps.length) return it.steps.map(s => typeof s === 'string' ? { text: s.replace(/\s*\(([^)]*)\)\s*$/, ''), change: (/\(([^)]*)\)\s*$/.exec(s) || ['', ''])[1] } : stepOf(s));
    return null;
  }

  // one step (PAPER_ITEM_FORMAT steps: do / change / say / light; part 3 adds ask and look for the Guide panel):
  // look is a string (what is right) or {right, mistake}
  // house words (Tim, 6 Dec): "jump" on number lines, never "hop"; "groups of", never "lots of"
  const HW = { hop: 'jump', hops: 'jumps', hopped: 'jumped', hopping: 'jumping' };
  const house = t => String(t).replace(/\b([Hh])(op|ops|opped|opping)\b/g, (m, h, r) => { const w = HW['h' + r]; return h === 'H' ? w[0].toUpperCase() + w.slice(1) : w; })
    .replace(/\b([Ll])ots of\b/g, (m, l) => (l === 'L' ? 'Groups' : 'groups') + ' of')
    .replace(/(?<![\d,])(\d+) over (\d+)\b(?!,\d)/g, (m, n, d) => fracLesson() ? `${n}/${d}` : m);   // a fraction lesson's "1 over 4" is written 1/4 (stacked)
  const fracLesson = () => { const L = window.LESSON || {}; return /fraction|half|halves|third|quarter|fourth|tenth|hundredth|equal parts|whole/i.test(ASK ? ASK.title + ' ' + ASK.slug : String(L.title || '') + ' ' + String(L.slug || location.pathname)); };
  // fractions in the notes stacked (numerator over denominator), the numbers keep their colours
  const stackFr = h => String(h).replace(/((?:<(?:b|span)[^>]*>)?\d+(?:<\/(?:b|span)>)?)[\/\u2044]((?:<(?:b|span)[^>]*>)?\d+(?:<\/(?:b|span)>)?)(?![\d/\u2044])/g, (m, n, d) => `<span class="ps-fr"><span class="ps-fn">${n}</span><span class="ps-fd">${d}</span></span>`)
    .replace(/((?:<(?:b|span)[^>]*>)?(?:\d+|□|\?)(?:<\/(?:b|span)>)?)\s*\u2044\s*((?:<(?:b|span)[^>]*>)?(?:\d+|□|\?)(?:<\/(?:b|span)>)?)/g, (m, n, d) => `<span class="ps-fr"><span class="ps-fn">${n}</span><span class="ps-fd">${d}</span></span>`)
    .replace(/\u2044/g, '/').replace(/((?:<b[^>]*>)?\d+(?:<\/b>)?)[ \u00a0](<span class="ps-fr"><span class="ps-fn">(?:<b[^>]*>)?[^<]*(?:<\/b>)?<\/span><span class="ps-fd">(?:<b[^>]*>)?[^<]*(?:<\/b>)?<\/span><\/span>)/g, '<span class="st-mx">$1 $2</span>');   // 2 1/8 stays on one line
  function stepOf(s) {
    s = s || {};
    const o = { text: house(s.text || s.do || ''), change: house(s.change || ''), say: house(s.say || '') };
    if (s.ask) o.ask = house(String(s.ask));
    const lk = s.look || s.look_for;
    if (lk) o.look = typeof lk === 'string' ? { right: lk, mistake: '' } : { right: String(lk.right || ''), mistake: String(lk.mistake || '') };
    return o;
  }

  /* ---------------------------------------------------------------- the engine: this problem's own steps */
  // put the slide's numbers into the engine's values for this type, and keep the build that shows the same numbers and
  // signs as the slide (so the steps are this problem's own). It runs in a worker with a time limit: some values the
  // engine was never meant to get (two equal numbers to compare, a jump of 0) make it loop.
  function invertIn(Rg, type, params, hostText) {
    const NUMR = /\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?/g;
    const nums = s => (String(s || '').match(NUMR) || []).map(x => +x.replace(/,/g, ''));
    const normOps = s => String(s || '').replace(/[−–]/g, '-').replace(/×/g, '*').replace(/÷/g, '/').replace(/(\d)\s*[xX]\s*(\d)/g, '$1 * $2');
    const clean = s => String(s || '').replace(/<[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
    const SKIPV = /^(ctx|seed|layout|pic|tier|form|kind|show|labels|id|wrong|why|obj|story)$/;
    const SWAP = [['+', '−'], ['+', '-'], ['more', 'less'], ['up', 'down'], ['×', '÷'], ['greater', 'less']];
    const target = nums(hostText.replace(/□/g, ' ')).filter(x => x < 1e7);
    if (!target.length || target.length > 7) return null;
    const sig = s => normOps(s).replace(/□/g, ' ').match(/[-+*/<>=]/g) || [];
    const tsig = sig(hostText).join(''), tkey = target.slice().sort((a, b) => a - b).join(',');
    let v0; try { v0 = Rg.generate(type, params, 'same', 'v1').values; } catch (e) { return null; }
    if (!v0 || typeof v0 !== 'object') return null;
    const leaves = [], strs = [];
    Object.keys(v0).forEach(k => { if (SKIPV.test(k)) return; const v = v0[k];
      if (typeof v === 'number' && Math.abs(v) < 1e7) leaves.push([k]);
      else if (Array.isArray(v) && v.length <= 6 && v.every(x => typeof x === 'number')) v.forEach((x, i) => leaves.push([k, i]));
      else if (typeof v === 'string' && SWAP.some(p => p.includes(v))) strs.push(k); });
    if (!leaves.length || leaves.length > target.length + 1 || leaves.length > 6) return null;
    const pool = [...new Set(target)], count = {}; target.forEach(x => { count[x] = (count[x] || 0) + 1; });
    // assignments that use each slide number no more often than the slide shows it come first
    const tries = []; const perm = (n, pre) => { if (tries.length > 3000) return; if (pre.length === n) { tries.push(pre); return; } for (const x of pool) perm(n, pre.concat(x)); };
    perm(leaves.length, []);
    const fair = t => { const c = {}; return t.every(x => (c[x] = (c[x] || 0) + 1) <= count[x]); };
    tries.sort((a, b) => fair(b) - fair(a));
    const strCombos = [[]]; strs.forEach(k => { const a = SWAP.find(p => p.includes(v0[k])); const n = strCombos.length; for (let i = 0; i < n; i++) a.forEach(x => strCombos.push(strCombos[i].concat(x))); });
    let loose = null;
    for (const sc of strCombos.filter(c => c.length === strs.length)) for (const t of tries) {
      const v = JSON.parse(JSON.stringify(v0));
      leaves.forEach((lf, i) => { if (lf.length === 1) v[lf[0]] = t[i]; else v[lf[0]][lf[1]] = t[i]; });
      strs.forEach((k, i) => { v[k] = sc[i]; });
      let p; try { p = Rg.build(type, params, v); } catch (e) { continue; }
      if (!p || !p.steps || !p.steps.length) continue;
      const shown = clean((p.prompt || '') + ' ' + String(p.frame || '').replace(/\[\]/g, ' □ ') + ' ' + (p.focus || ''));
      if (nums(shown).filter(x => x < 1e7).sort((a, b) => a - b).join(',') !== tkey) continue;
      if (sig(shown).join('') !== tsig) continue;
      const r = { answer: String(p.answer == null ? '' : p.answer), steps: p.steps.map(s => ({ text: s.text, change: s.change || '', say: s.say || '', ask: s.ask || '', look: s.look || s.look_for || null })) };   // runs in the worker: stepOf is not there
      // the slide's numbers in the slide's order first: 7 + □ = 10 is not 10 + □ = 7 (its answer would be −3)
      if (nums(shown).filter(x => x < 1e7).join(',') === target.join(',')) return r;
      if (!loose) loose = r;
    }
    return loose;
  }
  const ENGINE_FILES = ['pictures/objects.js', 'regen.js', 'banks/banks.js', 'types/truefalse.js', 'types/tiny.js', 'types/match.js', 'types/sort.js', 'types/estimate.js', 'types/story.js', 'strands/addsub.js', 'strands/multdiv.js', 'strands/fractions.js'];
  let workerURL = null;
  // one engine worker, kept for the next problem (loading the engine is the slow part); a call that runs too long ends it
  let engW = null, engQ = Promise.resolve();
  function ownProblem(m, hostText) {
    const run = () => new Promise(res => {
      try {
        if (!workerURL) {
          const base = new URL(DIR + '../regen/', location.href).href;
          const src = `self.window = self; importScripts(${ENGINE_FILES.map(f => JSON.stringify(base + f)).join(',')});\n` +
            `const invertIn = ${invertIn.toString()};\nonmessage = e => { let r = null; try { r = invertIn(self.Regen, e.data.type, e.data.params, e.data.text); } catch (x) { } postMessage(r); };`;
          workerURL = URL.createObjectURL(new Blob([src], { type: 'text/javascript' }));
        }
        if (!engW) engW = new Worker(workerURL);
      } catch (e) { return res(null); }
      const w = engW;
      const done = (r, kill) => { clearTimeout(t); w.onmessage = w.onerror = null; if (kill) { try { w.terminate(); } catch (e) { } if (engW === w) engW = null; } res(r); };
      const t = setTimeout(() => done(null, true), 4000);
      w.onmessage = e => done(e.data || null); w.onerror = () => done(null, true);
      w.postMessage({ type: m.type, params: m.params, text: hostText });
    });
    const p = engQ.then(run, run); engQ = p.catch(() => null); return p;
  }

  /* ---------------------------------------------------------------- each problem: its steps */
  const S = { list: [], byQ: {}, open: null, unfit: [], unfitWhy: {}, guideNew: [], dropped: [], reading: {}, hidden: {}, skipped: {}, words: {} };   // hidden: no source fits (to fix); skipped: a source passed over; words: steps without a picture   // unfit: problems whose guide steps did not fit the card; reading: the guide reading chosen per problem
  // a problem with no steps of its own (no engine, paper or guide steps) that is a number sequence or base-ten pieces to count
  function ownSrc(it) {
    if (it.own !== undefined) return it.own ? Object.assign({}, it.own, { steps: it.own.steps.slice() }) : null;
    it.own = null;
    try {
      const tnode = it.tpl ? (() => { const d = document.createElement('div'); d.appendChild(it.tpl.content.cloneNode(true)); return d; })() : it.el;
      const text = textOf(tnode, true), keys = boxesOf(tnode).map(b => b.an).filter(Boolean);
      // no answer box: a rounding problem whose answer the page gives (a paper's key view; never the student view)
      // a paper's key view writes the answers into the question's lines: its question words only (.pp-pr)
      let pr = !keys.length && it.el.querySelector ? it.el.querySelector('.pp-pr') : null;
      const card = pr && pr.closest('.pp-card');
      if (card && card.querySelector('.pp-box')) { pr = card.cloneNode(true); pr.querySelectorAll('.pp-box').forEach(b => b.replaceWith(' □ ')); pr.querySelectorAll('.pp-n').forEach(b => b.remove()); }
      const shownP = pr ? textOf(pr) : textOf(tnode);
      if (!keys.length && !(rpTasks(shownP) && /\d/.test(it.ans || '')) && !/\d\s*\.\s*\d|\bQR\b/.test(text)) return null;
      const own = { from: 'own', label: 'Steps', prompt: pr ? textOf(pr, true) : text, shownPrompt: shownP, answer: (it.ans || '').replace(/^\s*answer:\s*/i, ''), steps: [{ text: '', change: '' }], keys };
      const pc = picOf(it.el.querySelector('.wvis, .pvis, .cvis, .evis, .vis')); if (pc) own.pic = pc;
      if (keys.length && (seqOf(own, own.prompt, keys) || b10Of(own, own.prompt, own.answer, keys))) it.own = own;
      else if (roundModel(own)) it.own = own;   // a rounding problem: its own numbers in mockup D (M14), never a worked example of another one
      else { own.decText = textOf(tnode); if (decAtoms(Object.assign({}, own))) it.own = own; }   // M16: a money or decimal + / − of its own, in columns
    } catch (e) { }
    return ownSrc(it);
  }
  // L5 (13 Dec): the rewritten Write it steps, goal and Why for a problem, from lessons/steps-write/<slug>.json
  // ({"<q>": {goal, steps[], why}}); a problem listed there uses them first, as its own source
  const WRITE = {};
  function writeOf(q) { const nn = window.AwsajNewNums && window.AwsajNewNums.write && window.AwsajNewNums.write(q); if (nn) return Promise.resolve(nn);   // new numbers in the slide
    if (L.paper && L.paper.write && L.paper.write[q]) return Promise.resolve(L.paper.write[q]); const slug = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1]; if (!slug) return Promise.resolve(null);
    if (!WRITE[slug]) WRITE[slug] = fetch(DIR + '../steps-write/' + slug + '.json').then(r => r.ok ? r.json() : {}).catch(() => ({}));
    return WRITE[slug].then(m => (m && m[q]) || null); }
  async function resolve(it) {
    if (it.data) return it.data;
    // the problem types load beside the page (cpa.js): a problem worked out before them would keep plain words in place of its own steps
    for (let t = 0; !window.AwsajCPA && t < 60 && document.querySelector('script[src*="player/cpa.js"]'); t++) await new Promise(ok => setTimeout(ok, 50));
    if (window.AwsajTypesReady && !window.AwsajCPATypes) await (window.AwsajTypesLoad ? window.AwsajTypesLoad() : window.AwsajTypesReady);
    // the Steps of a rounding or estimating problem draw the Rounding tool's own work (tk/rounding.js), which comes with the tools (tk/later.js)
    if (window.AwsajToolsLoad && !window.AwsajRounding && /\bround(?!ed corner)|\bestimat|\bnearest\b/i.test(document.title + ' ' + document.body.textContent)) await window.AwsajToolsLoad();
    if (it.data) return it.data;
    try { it.el.awsajQ = it.q; } catch (e) { }   // the type gaps-g4-g5 finds the problem's own pictures by it
    const ask = it.ask, from = ask ? ask.el : it.el, tpl = ask ? ask.tpl : it.tpl;   // an assessment question is read as its lesson shows it
    const tnode = tpl ? (() => { const d = document.createElement('div'); d.appendChild(tpl.content.cloneNode(true)); return d; })() : from;
    // the steps, their source and the picture come from the problem as main reads it (text, ans); what the Steps show then
    // reads it again with its fractions and decimals as on the slide (shownText, shownAns; Tim, 10 Dec)
    const text = textOf(tnode, true), shownText = it.text = textOf(tnode);
    it.boxes = boxesOf(tnode);
    const ansNode = it.ansEl || (ask && from.querySelector('.answer')) || (it.ans ? null : it.el.querySelector('.answer'));
    const ans = (ask && ansNode ? ansNode.textContent : it.ans) || (ansNode || {}).textContent || '', shownAns = ansNode ? textFr(ansNode) : ans;
    // the sources in turn (engine, paper, guide, the problem itself); one whose steps do not fit the card (another problem's
    // numbers, an answer that is not the card's) is skipped; when none fits the problem has no Steps and is listed to fix
    // (S.hidden). One whose picture does not fit keeps its steps in words, with the card's own picture (Tim, 11 Dec: split)
    const card = { el: from, tpl, ans, own: /^(mastery|hw)-/.test(it.q) };
    const cands = [
      async () => { const w = await writeOf(it.q); return w && (w.steps || []).length ? { from: 'write', label: 'Steps', prompt: text, answer: ans.replace(/^\s*answer:\s*/i, ''), steps: w.steps.map(t => { const p = String(t).split(/\s*\|\|\s*/); return p.length > 1 ? { text: p.join(' '), split: p[0] } : { text: t }; }), type: it.m ? it.m.type : '', write: w } : null; },
      async () => { if (!it.m) return null; const p = await ownProblem(it.m, text).catch(() => null);
        return p ? { from: 'engine', label: 'Steps', prompt: text, answer: String(p.answer || ''), steps: p.steps.map(s => stepOf(s)), type: it.m.type } : null; },
      // a paper whose steps are only answer keys ("Box 1.", "The answer."; round 4) teaches nothing: the guide's steps instead
      async () => it.paper && !((it.paper.steps || []).length && it.paper.steps.every(x => /^\s*(box \d+|the answer|answer)\s*[.:]?\s*[\d,.\s]*$/i.test(String((x && (x.text || x)) || '')))) ? { from: 'paper', label: 'Steps', prompt: text, answer: String(it.paper.item.paper_answer || it.paper.item.answer || ''), steps: it.paper.steps, kind: it.paper.item.kind } : null,
      async () => it.guide ? { from: 'guide', label: 'Steps', prompt: text, answer: ans.replace(/^\s*answer:\s*/i, ''), steps: it.guide, type: it.m ? it.m.type : '' } : null,
      async () => ownSrc(it),
      // the answer-key-only paper last, when nothing else gives steps (a plane problem that draws its own moves)
      async () => it.paper && (it.paper.steps || []).length ? { from: 'paper', label: 'Steps', prompt: text, answer: String(it.paper.item.paper_answer || it.paper.item.answer || ''), steps: it.paper.steps, kind: it.paper.item.kind } : null];
    let src = null, words = false; const skipped = [];
    for (const c of cands) { const x = await c(); if (!x || !x.steps || !x.steps.length) continue;
      const why = it.kind === 'sheet' ? '' : srcMisfit(x, card);
      if (why === 'numbers' && x.from === 'write') { S.writeOdd = S.writeOdd || {}; S.writeOdd[it.q] = 1; }   // L5's steps are checked by hand against the card
      else if (why === 'numbers') { skipped.push(x.from); continue; }
      src = x; words = why === 'picture'; break; }
    if (!src && skipped.length) { S.hidden[it.q] = skipped.join(', '); return null; }
    if (src && skipped.length) S.skipped[it.q] = skipped.join(', ');
    if (words) S.words[it.q] = src.from;
    // no steps of its own: the problem itself, when it is a sequence or base-ten pieces (never a worked example of another one)
    if (!src && it.m && !skipped.length) {
      try { const Rg = await window.AwsajRegen.engine(); const p = Rg.example(it.m.type, it.m.params, 'v1');
        src = { from: 'example', label: 'Worked example like this one', prompt: clean((p.prompt || '') + ' ' + String(p.frame || '').replace(/\[\]/g, ' □ ')), answer: String(p.answer || ''), steps: p.steps.map(s => stepOf(s)), type: it.m.type, example: true };
      } catch (e) { }
    }
    if (!src || !src.steps || !src.steps.length) return null;
    if (!src.example) { src.pageAns = ans.replace(/^\s*answer:\s*/i, ''); if (!src.shownPrompt) src.shownPrompt = shownText; }   // the problem as shown (a raw read can lose a decimal's digits)
    // one idea per step: the step's words, its number change beside them
    src.steps = src.steps.map(s => Object.assign(stepOf(s), { text: house(String(s.text || s.do || '').trim()), change: house(String(s.change || '').trim()) })).filter(s => s.text || s.change);
    // the last step states the answer: when its words do not give it, the answer goes beside them
    // the whole key without its notes in brackets ("True. True (6 > 5). False (B is 5)." gives "True. True. False.", not
    // only "True. True"; "2; 28 cm" not only "2"; S17 fix 4)
    const lastS = src.steps[src.steps.length - 1], ansT0 = ansCore(src.answer), ansT = ansShow(src.answer);
    if (lastS && ansT && ansT.length <= 60) { const an = nums(ansT), lt = lastS.text + ' ' + lastS.change, ln = nums(lt), signs = ansT.match(/[<>=]/g) || [];
      // a word answer (true, false, yes, no), each one in order, must be said too
      const tf = (ansT.match(/\b(true|false|yes|no)\b/gi) || []).map(w => w.toLowerCase()), tfL = (lt.match(/\b(true|false|yes|no)\b/gi) || []).map(w => w.toLowerCase());
      const dg = t => String(t).replace(/^\s*(for example|e\.g\.)\s*/i, '').replace(/\D/g, ''), sameD = dg(ansT).length > 1 && dg(lt).includes(dg(ansT));   // fractions read two ways (8⁄14 and 814)
      if ((!an.every(x => ln.some(y => near(x, y))) && !sameD) || (signs.length && !an.length && !signs.every(g => (lastS.text + lastS.change).includes(g))) || (tf.length && tf.join(' ') !== tfL.slice(-tf.length).join(' '))) lastS.change = lastS.change ? lastS.change + ' · ' + ansT : ansT; }
    if (!src.example) cardExtras(src, from);
    if (!src.example) src.keys = it.boxes.map(b => b.an).filter(Boolean);
    // M16: a money or decimal + / − goes in columns even where the lesson's own steps were kept in words
    if (!src.example) src.decText = shownText;   // the problem as shown: its decimals whole (the main reading can drop the digits after a slide point)
    let dcm = null; if (words) { try { dcm = decAtoms(src); } catch (e) { } if (dcm) { words = false; delete S.words[it.q]; } }
    // M12: a missing addend or subtrahend is found with the inverse (or counted on in jumps of 1 when the gap is 8 or less)
    let inv = null; if (!dcm) { try { inv = invModel(src); } catch (e) { } if (inv) { words = false; delete S.words[it.q]; S.inv = S.inv || {}; S.inv[it.q] = inv.inv; } }
    if (inv && inv.steps) { src.lesson = src.steps; src.steps = inv.steps.map(x => Object.assign(stepOf(x), { fill: x.fill || null, lit: x.lit || null })); }
    // place value: the chart holds the number the steps work on; an exchange keeps the See it counters (never the card's empty circles)
    // only on a place value problem (cpa_types.js names its type): a column addition also says "Write 46 over 27" and "Exchange 10 ones"
    // a problem with its own checked pictures (type gaps-g4-g5, words + pictures in steps-write) shows its own written steps, word for
    // word: no general model and no steps scripted from one (a cube's faces became "Find 3 on the number line")
    let gp = false;
    try { if (src.from === 'write' && src.write && (src.write.pic || src.write.keep || src.write.seePics || src.write.makePics) && window.AwsajGaps && AwsajGaps.ready) await AwsajGaps.ready(); } catch (e) { }
    try { const cp = !src.example && src.from === 'write' && window.AwsajCPA && AwsajCPA.pre ? AwsajCPA.pre(it.el) : null; src.pvType = !!cp && /^place-value-/.test(cp.type || ''); src.typed = !!cp && /^(money-calculation|teen-numbers)$/.test(cp.type || ''); gp = !!cp && cp.type === 'gaps-g4-g5' && src.steps.length === src.write.steps.length; } catch (e) { }
    let pvw = null; if (src.pvType && !inv && !dcm && PVLEAD.test(String((src.steps[0] || {}).text || ''))) { try { pvw = pvWrite(src, src.prompt || '', src.answer || ''); } catch (e) { } if (pvw && words) { words = false; delete S.words[it.q]; } }
    // the types whose Write it is read off the card's own picture (spot check, 22 Dec): a guessed drawing went wrong there ("missing" drew
    // a number pattern, "10 o'clock" a clock, "count" numbered the shaded squares, "look across from the top" ringed the title)
    const own = gp ? { all: true, html: cardPicHTML(it) || '' } : src.from === 'write' && !src.example ? ownPicOf(it, src) : null;
    if (own && own.all && !pvw) { if (inv && src.lesson) src.steps = src.lesson; words = true; inv = null; dcm = null; }
    // a bare fact whose written steps count jumps ("Count in 10s, 3 times", "That is 3 jumps") draws those jumps, not the turned fact's
    if (words && !own && !inv && !dcm && src.from === 'write' && bareFact(it, src)) { words = false; delete S.words[it.q]; }
    SHARES = src.from === 'write' && (src.steps.some(x => /\b(deal|share|shared)\b/i.test(String(x.text || ''))) || /\bshared?\b/i.test(src.goal || '') || /\bequally (in|into|on|onto|between|among)\b|\bhow many\b[^.?]*\b(in|on) each\b/i.test(String(src.prompt || '')));   // "32 pencils equally into 4 boxes": 4 boxes of 8, not 8 groups of 4
    SKIPN = skipOf(src); ASK = ask || null; let model; try { model = inv || (words ? { kind: 'words', ans: ansCore(src.answer), html: own ? own.html : cardPicHTML(it) || seeOf(it, src) } : dcm || buildModel(src)); } finally { SKIPN = 0; SHARES = false; ASK = null; }
    // steps that count the card's rods, rows or jars keep that picture: the "digits move left" chart is another way
    if (!pvw && src.from === 'write' && !src.example && (modelVis(model) === 'eq' || (modelVis(model) === 'shift' && !/\b(digits?|zero|place value)\b/i.test(src.steps.map(x => x.text).join(' '))))) { const cp = cardPicHTML(it) || seeOf(it, src); if (cp) { words = true; model = { kind: 'words', ans: ansCore(src.answer), html: cp }; } }
    // a two-part story whose steps draw one bar: the bar is the picture, not part 1 worked out in columns from the first step
    if (src.from === 'write' && !src.example && model && model.kind === 'parts' && src.steps.some(x => /^Draw a .*\bbar\b/.test(x.text || ''))) { const cp = cardPicHTML(it) || seeOf(it, src); if (cp) { words = true; model = { kind: 'words', ans: ansCore(src.answer), html: cp, own: true }; } }
    if (own && !pvw && !inv && !dcm && !/^(words|column)$/.test(modelVis(model))) { words = true; model = { kind: 'words', ans: ansCore(src.answer), html: own.html }; }
    if (pvw) { } else if (own && model.kind === 'words') model.own = true; else if (own) model.noCard = true;   // a column drawn big: the wide place value chart of the card is not drawn over the words
    // a number line only for a number line problem (quality check, 11 Dec): its jumps must land on the card's answer, and the
    // steps must not work on another model (a ten frame, a bar, counters, a clock, angles); else the steps in words beside
    // the card's own picture
    try { if (!window.AWSAJ_NLGUARD_OFF && !words && model && model.kind === 'parts' && model.parts.some(p => p && p.vis === 'hops') && !src.example) {
      const keyN = nums(src.keys && src.keys.length ? src.keys.join(' ') : ansNums(src.answer)), land = [];
      model.parts.forEach(p => { if (p && p.vis === 'hops') { land.push(p.ans, p.end, p.start); (p.hops || []).forEach(h => land.push(h.to, h.size)); } });
      const other = /\b(ten[- ]?frames?|bar model|the bar|top bar|clock|o'clock|minutes?|angles?|degrees?|tally|domino(es)?|charts?|graphs?|(?:pictogram|picture graph)s?|triangles?)\b|°/i.test(src.steps.map(x => x.text + ' ' + (x.change || '')).join(' ') + ' ' + src.prompt);
      const lands = keyN.length && keyN.every(n => land.some(x => x != null && near(x, n)));
      const own = cardPicHTML(it);   // only when the card has its own picture to show instead (never a blank side)
      // a number line only where the lesson's method is one (quality check round 3, 11 Dec: 20 of 40 runs drew a line for a
      // bar, column, part-whole, fraction or shape method): counting on or back, jumps, make 10, 1 more or less
      const allT = src.steps.map(x => x.text + ' ' + (x.change || '')).join(' ') + ' ' + src.prompt, slug = it.ask ? it.ask.slug : String((window.LESSON || {}).slug || location.pathname);
      const lineWay = /number ?line|\bjump|\bhop|count(?:s|ing)? (?:on|back|up|in \d|by \d)|skip[- ]count|make (?:a )?(?:10|ten)\b|next (?:10|ten|hundred|100)|bridg|\b\d+ (?:more|less) than\b|\b(?:more|less) than \d/i.test(allT)
        || /number-line|counting|count-|1-more|1-less|more-and-less|more-or-less|across-a?-?10|making-10|make-10|add-10s|subtract-10s/.test(slug)
        // equal jumps for repeated addition (4 + 4 + 4) unless the steps work with groups
        || (model.parts.every(p => !p || p.vis !== 'hops' || p.groups || p.skip) && !/\bgroups?\b/i.test(allT));
      const notLine = /\b(line up|columns?|place value|exchange|build \d|base[- ]?(?:10|ten)|rods?|bar model|compare bar|equal groups bar|part[- ]whole|the whole is|perimeter|area|sides?|pattern|step \d)\b/i.test(allT)
        || (/\d\s*[⁄\/]\s*\d/.test(src.prompt + ' ' + (src.answer || '')) && !/number-line/.test(slug));
      if (other || (keyN.length && !lands) || notLine || !lineWay) {
        // L5: a skip count line that does not fit goes back to the picture the problem had without it (groups, the card's own)
        const back = model.parts.some(p => p && p.wskip) ? (() => { try { return buildModel(src); } catch (e) { return null; } })() : null;
        if (back && !(back.kind === 'parts' && back.parts.some(p => p && p.vis === 'hops'))) model = back;
        else { model = { kind: 'words', ans: ansCore(src.answer), html: own || seeOf(it, src), own: !own }; S.words[it.q] = S.words[it.q] || 'not a number line'; } }
    } } catch (e) { }
    // draw what the words say (quality check, 11 Dec): "Count on 9, 10, 11, 12" is four jumps of 1, not one +4; "Get to
    // 10" breaks a jump across the ten at 10 (8 + 7: +2 to 10, then +5)
    try { if (!words && model && model.kind === 'parts' && !src.example) model.parts.forEach(p => { if (!p || p.vis !== 'hops' || p.seq || p.groups || p.skip || !p.hops) return;   // a missing jump (40 + ? = 100) too: counted in tens (round 4)
      const txt = src.steps.map(x => x.text + ' ' + (x.change || '')).join(' \n '), runs = [];
      (txt.match(/\d+(?:\s*,\s*\d+){1,}/g) || []).forEach(r => runs.push(r.split(/\s*,\s*/).map(Number)));
      const out = [];
      p.hops.forEach(h => { const d = h.to - h.from, n = Math.abs(d), sg = Math.sign(d);
        if (!Number.isInteger(h.from) || !Number.isInteger(h.to) || n < 2) { out.push(h); return; }
        // counting on in ones, tens or hundreds ("Count on 6 tens: 280, 290, ... 330" is six jumps of 10)
        const by = [1, 2, 5, 10, 100, 1000].find(d => n % d === 0 && n / d >= 2 && n / d <= 10 && (() => { const w = []; for (let v = h.from + sg * d; sg > 0 ? v <= h.to : v >= h.to; v += sg * d) w.push(v);
          return runs.some(r => w.every(v => r.includes(v)) && r.indexOf(w[w.length - 1]) - r.indexOf(w[0]) === w.length - 1); })());
        if (by) { const want = []; for (let v = h.from + sg * by; sg > 0 ? v <= h.to : v >= h.to; v += sg * by) want.push(v);
          want.forEach((v, i) => out.push(Object.assign({}, h, { from: i ? want[i - 1] : h.from, to: v, size: by }))); return; }
        const ten = sg > 0 ? Math.ceil((h.from + 1) / 10) * 10 : Math.floor((h.from - 1) / 10) * 10;
        if ((sg > 0 ? ten < h.to : ten > h.to) && new RegExp('\\b(?:get to|gets to|to make|make|makes|stop at|back to|down to|up to|jump to|to)\\s+(?:a\\s+|the\\s+)?(?:' + ten + (ten === 10 ? '|ten' : '') + ')\\b', 'i').test(txt) || new RegExp('\\b' + h.from + '\\s*[+−-]\\s*' + Math.abs(ten - h.from) + '\\s*=\\s*' + ten + '\\b').test(txt)) {
          out.push(Object.assign({}, h, { to: ten, size: Math.abs(ten - h.from) }), Object.assign({}, h, { from: ten, size: Math.abs(h.to - ten) })); return; }
        out.push(h); });
      // counting in equal jumps the words name ("Jump back 5 times", "Count on in 5s", "count on in tens", "Count on from
      // the part to the whole" between two tens): the jumps of that size, one by one (round 4)
      const tot = out.length ? out[out.length - 1].to - out[0].from : 0, sg = Math.sign(tot), A0 = Math.abs(tot), st0 = out.length ? out[0].from : 0;
      const same = out.every(h => Math.sign(h.to - h.from) === sg);
      let d = null, m;
      if ((m = /\bin (\d+)s\b/i.exec(txt))) d = +m[1];
      else if ((m = /\bin (ones|twos|fives|tens|hundreds|thousands)\b/i.exec(txt))) d = { ones: 1, twos: 2, fives: 5, tens: 10, hundreds: 100, thousands: 1000 }[m[1].toLowerCase()];
      else if ((m = /\b(?:jump|hop|count)(?:\s+(?:back|on|forward|up))?\s+(?:1,\s*)?(\d+)\s+times\b/i.exec(txt)) && +m[1] === A0) d = 1;
      else if (/\bcount (?:on|up|back)\b/i.test(txt) && st0 % 10 === 0 && A0 % 10 === 0 && A0 >= 20 && A0 <= 100 && out.length === 1) d = 10;
      if (d && same && A0 && A0 % d === 0 && A0 / d >= 2 && A0 / d <= 12 && !(out.length === A0 / d && out.every(h => Math.abs(h.to - h.from) === d))) {
        const nh = []; for (let i = 0; i < A0 / d; i++) nh.push(Object.assign({}, out[0], { from: st0 + sg * d * i, to: st0 + sg * d * (i + 1), size: d }));
        p.hops = nh; } else if (out.length !== p.hops.length) p.hops = out; }); } catch (e) { }
    // the picture's answer label says the whole answer too ("True. True. False.", not "True. True")
    if (model.kind === 'pic' && model.ans === ansT0 && ansT !== ansT0) model.ans = ansT;
    // a scripted model brings its own steps (the lesson's list is kept as src.lesson)
    if (model.kind === 'round' && src.from !== 'write') src.answer = model.ans;   // a Write it run keeps its own written answer   // the answer the steps find, as they write it (an engine's own can be off; the page's may be a sentence)
    if (!model.script && !src.steps.length) return null;
    if (model.script) { src.lesson = src.steps; src.steps = model.script.map(x => Object.assign(stepOf(x), { fill: x.fill || null, lit: x.lit || null }, x.decide ? { decide: x.decide } : {})); if (!src.answer) src.answer = model.ans; }
    // Tim, 6 Dec: addition counts on from the larger number, even when the lesson's (or the engine's) own steps start
    // from the smaller one: those steps are rewritten from the jumps the model draws (the lesson's are kept as src.lesson)
    try { const lf = largerFirst(src, model); if (lf) { src.lesson = src.steps; src.steps = lf; } } catch (e) { }
    try { const ls = src.typed ? null : lineScript(src, model); if (ls) {   // money and teen numbers draw their own picture for every written step: they keep their own words
      src.lesson = src.lesson || src.steps; src.steps = ls; } } catch (e) { }
    it.data = { src, model, plan: plan(model, src.steps), it };
    // strict check (Tim, 11 Dec: "Strict check now, then rebuild"): a number line stays only when every jump it draws is
    // the jump its step says, in the step's direction, every jump a step names is drawn, and the line lands on the answer;
    // otherwise the steps are shown in words (beside the card's own picture, if it has one)
    try { if (!window.AWSAJ_NLSTRICT_OFF && !model.script && model.kind === 'parts' && model.parts.some(p => p && p.vis === 'hops')) {
      let bad = nlMisfit(it.data);
      // rebuilt from the steps' own words: kept when it passes the same check
      if (bad) { const wp = hopsFromWords(src);
        if (wp) { const keyN = nums(src.keys && src.keys.length ? src.keys.join(' ') : ansNums(src.answer)), tot = Math.abs(wp.end - wp.start);
          if (keyN.length === 1 && !near(keyN[0], wp.end) && near(keyN[0], tot)) { wp.blank = 'b'; wp.ans = tot; }   // the answer is the jump ("how many more")
          const m2 = { kind: 'parts', parts: [wp] }, d2 = { src, model: m2, plan: plan(m2, src.steps), it };
          if (!nlMisfit(d2) || (wp.blank === 'b' && /lands on/.test(nlMisfit(d2)))) { model = m2; it.data = d2; S.rebuilt = S.rebuilt || {}; S.rebuilt[it.q] = bad; bad = ''; } } }
      if (bad) { model = { kind: 'words', ans: ansCore(src.answer), html: cardPicHTML(it) || seeOf(it, src), own: !cardPicHTML(it) }; it.data = { src, model, plan: plan(model, src.steps), it }; S.words[it.q] = 'number line: ' + bad; } } } catch (e) { }
    try { shown(it, src, text, ans, shownText, shownAns); } catch (e) { }
    try { const mk = it.data && it.data.model ? it.data.model.kind : '', own = mk === 'words' && /<svg|<img/i.test(it.data.model.html || ''); if (own) { } else if (/^(words|chips|eq|choice|groups)$/.test(mk) || (mk === 'parts' && it.data.model.parts.every(x => /^(chips|eq|choice|groups)$/.test(x.vis || x.kind || '')))) {
      const pb0 = gp ? null : pwbOf(it, src) || arrOf(it, src); if (pb0) { model = pb0; it.data = { src, model: pb0, plan: plan(pb0, src.steps), it }; S.bars = S.bars || {}; S.bars[it.q] = pb0.kind === 'arr' ? 'arr' + (pb0.split ? '-split' : '') : pb0.mode; } } } catch (e) { }
    try { const pb = picBad(it, text, ans); if (pb.length) { S.picBad = S.picBad || {}; S.picBad[it.q] = pb;
      if (!window.AWSAJ_NO_PICGUARD && !pvw) { const mw = { kind: 'words', ans: ansCore(src.answer), html: cardPicHTML(it) || seeOf(it, src), own: !cardPicHTML(it) }; model = mw; it.data = { src, model: mw, plan: plan(mw, src.steps), it }; S.words[it.q] = 'picture shows ' + pb.map(fmt).join(', '); } } } catch (e) { }
    try { const fm = gp ? null : factCheck(it, src); if (fm) { model = fm; it.data = { src, model: fm, plan: plan(fm, src.steps), it }; S.facts = S.facts || {}; S.facts[it.q] = fm.kind === 'parts' ? 'parts' : fm.kind; } } catch (e) { }
    // a Mastery Practice problem with its own picture (the percent bar, the hundred square): in place of number boxes or bare words;
    // fg[2]: the last step is a column subtraction, so the column stays
    { const fg = !src.example && window.AwsajMastery && window.AwsajMastery.fig && window.AwsajMastery.fig(it.q); if (fg && it.data && !(fg[2] && modelVis(it.data.model) === 'column')) { model = { kind: 'chips', list: [], ans: ansCore(src.answer), fig: fg }; it.data = { src, model, plan: plan(model, src.steps), it }; delete S.words[it.q]; } }
    // a problem with a fraction, and a picture made of its loose numbers (number boxes, counters, groups): drawn again with its fractions whole
    try { const m0 = it.data && it.data.model, mk = modelVis(m0), p0 = m0 && m0.parts && m0.parts[0] || {}, a0 = fToks(fslash(shownAns || src.answer || '').replace(/^answer:\s*/i, ''))[0];
      let fr = !src.example && !gp && (/^(chips|count|groups|eq)$/.test(mk) || mk === 'words' && !m0.html && src.from === 'guide') && !m0.fig ? fracModel(src, shownAns) : null; if (fr && mk === 'words' && fr.parts[0].scene !== 'times') fr = null;   // words only: every fraction × whole number gets its bars
      if (fr && (mk === 'count' && a0 && near(a0.v, m0.n) || /^(groups|eq)$/.test(mk) && fWhole(p0, fslash(src.shownPrompt || src.prompt || '')))) fr = null;   // 5 of the 30 loaves counted, 24 shared into 4 groups: these pictures are right
      if (fr) { if (fr.parts[0].scene === 'times' && src.from === 'guide') fr.parts[0].top = 1; model = fr; it.data = { src, model, plan: plan(model, src.steps), it }; delete S.words[it.q]; } } catch (e) { }
    // the main idea (Tim, 6 Dec; Atomisation planner): the run names what we find or decide, and the last step answers the
    // question in the problem's own words ("So 7 children chose strawberry.")
    try { src.why = whyFit(it, whyOf(it.data)); if (src.steps.some(x => /\bwhy\?/i.test(x.text || ''))) src.why = null;   // the lesson asks its own Why
      const L = src.steps[src.steps.length - 1]; if (src.why && L && !L.ask && !/\bwhy\?/i.test(L.text || '')) askKnow(L, src.why.replace(/^Why\? /, '')); } catch (e) { }
    // a homework question has its own reason (lessons/_kit/homework_why.py): it wins over "Point to ..."
    try { const own = !src.write && (((window.LESSON || {}).guideProblems || {})[it.q] || {}).why, L = src.steps[src.steps.length - 1]; if (own && L) { src.why = 'Why? ' + own; askKnow(L, own); } } catch (e) { }
    try { src.goal = msGoal(it, src) || (model.kind === 'round' || (model.inv && model.goal) ? model.goal : goalOf(src)); const L = src.steps[src.steps.length - 1], so = msSo(it, src, L) || soOf(it.data);
      const flat = t => String(t || '').toLowerCase().replace(/^so\s+/, '').replace(/[^a-z0-9=+−×÷]+/g, ' ').trim();
      if (so && L && flat(L.text).includes(flat(so))) { /* the last step already says it ("1 more than 14 is 15."; round 4) */ }
      else if (so && L) {
        // one clear last sentence (quality check, 11 Dec: "Write 17. So 8 − 1 = 7, 18 − 1 = 17. 7. 17."): a bare "Write 17."
        // gives way to the So sentence, and the key's echo goes when the So sentence holds every number of it
        const sn = nums(so), has = t => nums(t).every(x => sn.some(y => near(x, y))), bare = /^(write|circle|say)\s+[\d,.\s]+\.?$/i.test(String(L.text || '').trim()) && has(L.text);
        // "Count back 1: 2. So 1 less than 3 is 2." / "46. So 40 + 6 = 46.": the bare answer before the So sentence goes (round 3)
        if (!bare && L.text) { const t0 = L.text; L.text = L.text.replace(/:\s*([\d,.]+(?:\s*[⁄\/]\s*\d+)?)\s*\.?\s*$/, (m, v) => has(v) ? '.' : m).replace(/(^|[.!?]\s+)([\d,.]+)\.\s*$/, (m, pre, v) => has(v) ? pre : m).trim();
          if (!L.text) L.text = ''; else if (L.text !== t0 && !/[.!?]$/.test(L.text)) L.text += '.'; }
        L.text = bare || !L.text ? so : L.text.replace(/\s*$/, '').replace(/[\w%²³]$/, '$&.') + ' ' + so; if (L.say) L.say = bare ? so : L.say.replace(/\s*$/, '') + ' ' + so; L.so = so;
        const aT = ansShow(src.answer); if (aT && L.change && L.change.includes(aT) && nums(aT).length && has(aT) && !/\b(true|false|yes|no)\b/i.test(aT)) L.change = L.change.replace(' · ' + aT, '').replace(aT, '').trim(); } } catch (e) { }
    // L5: the written goal and Why win; the last step already holds its So line
    if (src.write) { if (src.write.goal) src.goal = src.write.goal; if (src.write.why) { src.why = 'Why? ' + src.write.why; const L = src.steps[src.steps.length - 1]; if (L) { askKnow(L, src.write.why); L.text = src.write.steps[src.write.steps.length - 1]; L.so = L.text; L.change = ''; } } }
    // a number line run never says "track" or "box" for the line it shows (round 6)
    try { if (it.data.model && it.data.model.kind === 'parts' && it.data.model.parts.some(p => p && p.vis === 'hops'))
      src.steps.forEach(x => { ['text', 'say'].forEach(f => { if (x[f]) x[f] = x[f].replace(/\bnumber track\b/gi, 'number line').replace(/\b(take|takes)\s+(?!away\b)(?=\d)/gi, (m, w) => w + ' away ').replace(/\bon the track\b/gi, 'on the number line').replace(/\b(\d+) box(es)?\b/gi, (m, n) => src.write ? m : n + (n === '1' ? ' jump' : ' jumps')); }); }); } catch (e) { }
    // an improper fraction or mixed number answer: the last step shows it both ways (15/4 = 3 3/4; Tim, 10 Dec), after the
    // picture and the plan are made (they do not change)
    try { const both = src.example ? '' : bothWays(ansCore(src.answer)), L = src.steps[src.steps.length - 1];
      if (both && L) { const seen = (L.text + ' ' + (L.change || '')).replace(/\s*[\/\u2044]\s*/g, '\u2044').replace(/\s+/g, ' ');
        if (!both.split(' = ').every(x => seen.includes(x.replace(/\s+[A-Za-z]+$/, '')))) { const c = L.change || '', a = ansCore(src.answer);
          L.change = c.endsWith(a) ? c.slice(0, c.length - a.length) + both : c ? c + ' · ' + both : both; if (L.say) L.say = L.say.replace(/\s*$/, '') + ' ' + both + '.'; } } } catch (e) { }
    // a question written for one step (steps-write "asks": {"n": how many steps, "2": the question of the third step}): the class
    // answers before the step shows. Left out when the steps are not the ones it was written for (lessons/_kit/steps_ask.py)
    { const Z = src.steps, m = Z.length; if (m > 2 && Z[m - 1].text && Z[m - 1].text === Z[m - 2].text) Z.splice(m - 2, 1); }   // the answer is said once
    try { const A = src.example ? null : ((src.write || await writeOf(it.q)) || {}).asks; if (A && A.n === src.steps.length) src.steps.forEach((x, i) => { if (A[i]) x.own = A[i]; }); } catch (e) { }
    return it.data;
  }
  // the last step's line in the Guide: ASK is a question, and the reason is what the teacher listens for (it stood in ASK itself)
  function askKnow(L, why) { L.ask = 'How do you know?'; L.look = Object.assign({}, L.look, { right: why }); }
  // what the Steps show, once the steps and the picture are made: the problem, its answer and the guide's steps with their
  // fractions as on the slide (1⁄4 stacked, never "1 4"; 3 3⁄4, never "334") and decimals whole (4.62, never "4 . 62");
  // the same steps (the guide read again; only when it gives as many steps), so nothing else changes
  function shown(it, src, text, ans, shownText, shownAns) {
    if (src.example) return;
    if (src.prompt === text) src.prompt = shownText;
    const a0 = ansShow(src.answer);
    if (/\u2044/.test(shownAns || '') && src.answer.replace(/\s+/g, '') === ans.replace(/^\s*answer:\s*/i, '').replace(/\s+/g, '')) src.barAns = shownAns.replace(/^\s*answer:\s*/i, '').replace(/\s+/g, ' ').trim();   // the answer boxes read this one: 8\u204410, never 810
    if (src.barAns && it.data && it.data.model && it.data.model.kind === 'pic' && String(it.data.model.ans).replace(/\s/g, '') === ansShow(src.answer).replace(/\s/g, '')) it.data.model.ans = ansShow(src.barAns).replace(/\s*\u2044\s*/g, '/');   // the label under the picture
    if (src.from === 'guide' || src.from === 'own' || (src.from === 'write' && /\u2044/.test(shownAns))) { const a = shownAns.replace(/^\s*answer:\s*/i, ''); if (src.answer === ans.replace(/^\s*answer:\s*/i, '')) src.answer = a; }
    const a1 = ansShow(src.answer);
    if (src.from === 'guide' && !src.lesson) {
      const g = guideSteps(it.q, true);
      if (g && g.length === src.steps.length) g.forEach((x, i) => { src.steps[i].text = house(String(x.text || '').trim()); });
    }
    // the problem's own choices read out in the steps: as shown (2⁄5, not 25); the cards keep their text
    const m = it.data && it.data.model;
    if (m && m.kind === 'choice' && src.steps.length) {
      const fr = [...it.el.querySelectorAll('.sch, .spick')].map(e => textFr(e).replace(/\s+/g, ' ').trim()).filter(Boolean);
      if (fr.length === m.ch.length && fr.some((x, i) => x !== m.ch[i])) {
        const S0 = src.steps[0], SL = src.steps[src.steps.length - 1];
        if (/^Read the choices:/.test(S0.text)) { S0.text = house(`Read the choices: ${fr.join(', ')}.`); S0.say = house(`Read each choice: ${fr.join(', ')}.`); }
        if (SL.text === house(`Circle ${m.ch[m.right]}.`)) { SL.text = house(`Circle ${fr[m.right]}.`); SL.say = house(`The answer is ${fr[m.right]}. We circle it.`); }
      }
    }
    // the answer written beside the last step: as shown
    const L = src.steps[src.steps.length - 1];
    if (L && L.change && a0 && a1 && a0 !== a1 && L.change.endsWith(a0)) L.change = L.change.slice(0, L.change.length - a0.length) + a1;
    // a fraction answer in two boxes side by side (2/7 ÷ 3 = □ □, the key 2/21): the boxes are its numerator over its denominator
    if (it.boxes.length === 2 && /^\s*\d+\s*\u2044\s*\d+\s*$/.test(a1) && (String(src.prompt).match(/□/g) || []).length === 2) src.prompt = src.prompt.replace(/□\s+□/, '□\u2044□');
  }
  // the question the problem asks: its "?" sentence, the sentence with the answer box, or its first instruction
  // sentences: a decimal point (4.62) does not end one
  function qParts(P) {
    const t = clean(P).replace(/\s+/g, ' ').trim(), sen = (t.match(/(?:[^.?!]|(?<=\d)\.(?=\d))+[.?!]?/g) || []).map(x => x.trim().replace(/^[”“"'’‘\s]+/, '')).filter(Boolean);
    const q = sen.filter(x => /\?$/.test(x) && /[A-Za-z]{3,}/.test(x)).pop() || '';
    const box = sen.find(x => /□/.test(x)) || '';
    const um = /□\s*([a-z]{1,12})\b/i.exec(box), unit = um && !/^(and|or|is|the|hundreds?|tens?|ones?)$/i.test(um[1]) ? um[1] : '';
    const imp = sen.find(x => /^(find|work out|count|circle|shade|draw|show|measure|read|tell|match|sort|make|double|halve|colou?r|order|round|estimate|share|split|add|subtract|multiply|divide)\b/i.test(x)) || '';
    return { t, sen, q, box, unit, imp };
  }
  const mathOnly = x => /\d/.test(x) && /[+−\-×x÷=<>]/.test(x) && (x.match(/[A-Za-z]{2,}/g) || []).filter(w => !/^(mL|L|kg|g|cm|mm|m|km|min|h|s|p|AED|fils|cents?)$/i.test(w)).length === 0;
  const YESNO = /^(is|are|does|do|did|can|will|has|have|was|were|could|should)\b/i;
  // lower case the first word only when it is an ordinary word: a name keeps its capital ("So Eva's number is 11", S16)
  const LOWOK = /^(what|which|who|whom|whose|when|where|why|how|is|are|does|do|did|can|will|has|have|had|was|were|could|should|would|the|a|an|this|that|these|those|there|it|its|they|we|you|he|she|his|her|their|our|your|my|each|every|all|some|many|much|one|two|three|four|five|six|seven|eight|nine|ten|find|work|count|circle|shade|draw|show|measure|read|tell|match|sort|make|double|halve|halving|colou?r|order|round|estimate|share|split|add|subtract|multiply|divide|write|complete|fill|use|look|compare|choose|pick|put|start|in|on|at|of|to|for|from|by|with|if|then|so|and|or|but|not|no|yes|true|false|more|less|fewer|greater|smaller|larger|half|quarter|fourth|third|tick|label|join|name|list|explain|mark|check|solve|calculate|plot|(?:partition|break (?:it |them )?apart)|skip|jump|hop|take|give|buy|pay|cut|fold|build|model|convert|rewrite|simplify|describe|sketch|trace|cross|ring|underline|copy|record|say|think|decide|help|total|altogether|now|after|before|here|both|half|then|first|next|last|number|numbers)$/i;
  const lowF = x => { const w = (/^[A-Za-z]+/.exec(x) || [''])[0]; return !w || LOWOK.test(w) || !/^[A-Z]/.test(w) ? x.replace(/^./, c => c.toLowerCase()) : x; };
  // the claim of a true or false problem ("Saad says: “900 g is heavier than 1 kg.”" gives "900 g is heavier than 1 kg")
  function tfStmt(P) {
    const t = clean(P).replace(/true or false\??/ig, ' ').replace(/\b(true|false)\b/ig, ' ').replace(/□/g, ' ').replace(/^.*?\bsays?:\s*/i, '').replace(/[“”"]/g, '');
    return (qParts(t).sen.find(x => /[A-Za-z]{3,}|\d/.test(x) && !/^(circle|write|(?:tick|check(?: off)?)|explain)\b/i.test(x)) || '').replace(/[.?]$/, '').trim();
  }
  /* one Why prompt at the end of every run, answered by pointing (Tim, 6 Dec: "Point to the 10 we made.") */
  /* the Why fits the steps (Tim, 11 Dec): "Point to one jump of 8" on a doubling run, "Point to one group" on a ruler.
     A Why that names jumps or groups the steps' words never use gives way to "How do we know?" and the problem's Class
     echo idea (the first line of its Students say), which the Guide shows as Look for. */
  function echoIdea(q) {
    const m = /Students say:\s*[“"]([^”"]+)[”"]/.exec(String((GP[q] || {}).html || '')); if (!m) return '';
    const t = m[1].split('|')[0].replace(/\s*\/\s*/g, ' ').replace(/\*/g, '').replace(/\[([^\]]*)\]/g, '$1').replace(/\s+/g, ' ').trim();
    return /_{2,}/.test(t) || t.length > 70 ? '' : t.replace(/[.!]?$/, '.');
  }
  function whyFit(it, why) {
    const data = it.data, src = data.src; if (!why) return why;
    const said = [src.prompt, ...src.steps.map(x => (x.text || '') + ' ' + (x.change || '') + ' ' + (x.say || ''))].join(' ');
    const jumps = /jump/i.test(why) && !/jump|number line|count(?:ing)? (?:on|back|up|in)|skip|hop|\bin \d+s\b|\d+s\b|track|interval/i.test(said);
    const groups = /\bone group\b/i.test(why) && ((data.model || {}).kind === 'chips' || !/group|lots? of|share|×|÷|\btimes\b|array|equal/i.test(said));   // number chips are never groups
    if (!jumps && !groups) return why;
    const idea = echoIdea(it.q), pe = probExpr(data), an = nums(ansCore(src.answer));
    const q = pe && an.length === 1 && near(an[0], pe.v) ? `How do we know ${pe.t} = ${fmt(an[0])}?` : 'How do we know?';
    const L = src.steps[src.steps.length - 1];
    if (!idea) return 'Why? Point to the step that found the answer.';
    if (L && !L.ask && !L.look) { L.ask = q; L.look = { right: '“' + idea + '”', mistake: '' }; }
    return 'Why? ' + q + ' ' + idea;
  }
  /* safety (Tim, 11 Dec, "Safety fix, then bars"): a Steps picture never shows a number that is not on the card, in the
     answer or worked out in a step (8.5 on a remainder problem, 1,357.75 on "do not divide", 0.2 on a times table).
     picBad(it) lists the numbers a picture draws that none of those give; the run then keeps the card's own picture and
     the words. Number lines, columns, objects, patterns and rounding check themselves (their own guards). */
  const GUARD_SKIP = /^(hops|column|pic|seq|round|words|coins)$/;   // coins: their count-on totals are checked in the coins round
  function picBad(it, text, ans) {
    const d = it.data; if (!d || !d.plan || !d.model) return [];
    const m = d.model, kinds = m.kind === 'parts' ? m.parts.map(x => x && (x.vis || x.kind)) : [m.kind];
    if (!kinds.length || kinds.every(k => !k || GUARD_SKIP.test(k)) || m.dec || m.atoms) return [];
    const src = d.src, ok = new Set();
    const add = t => nums(String(t || '').replace(/(\d)\s*[⁄\/]\s*(\d)/g, '$1 $2')).forEach(x => ok.add(Math.round(x * 1000) / 1000));
    [text, ans, src.prompt, src.answer, src.goal, src.why, it.text].forEach(add);
    if (m.kind === 'pwb' || m.kind === 'arr') add(m.visual);   // the lesson's own bar drawing (its Visual line)
    src.steps.forEach(x => { add(x.text); add(x.change); add(x.say); });
    const fixed = kinds.includes('clock') ? 12 : kinds.some(k => /^(count|groups|b10|tally|grid|plane|shape|split|coins|rcgrid|bar|amount)$/.test(k || '')) ? 10 : 1;   // counting labels and faces
    // also fine: a skip count of a card number up to the card's largest (5, 10, 15 under groups of 5), a digit of a card
    // number (a place value chart's 3, 5, 2 for 352), clock minutes, and the tens a count's rows add up to
    const okL = [...ok], small = okL.filter(x => Number.isInteger(x) && x > 0 && x <= 100), top = Math.max(0, ...okL, ...small.flatMap(a => small.map(b => a * b))), digs = new Set(okL.flatMap(x => String(x).replace(/\D/g, '').split('').map(Number)));
    const fine = r => Number.isInteger(r) && (digs.has(r) || (kinds.includes('clock') && r <= 60 && r % 5 === 0) || (kinds.includes('count') && r % 10 === 0 && r <= 100) || (kinds.some(k => /^(grid|plane)$/.test(k || '')) && r <= 20) ||
      (r <= top && okL.some(a => Number.isInteger(a) && a > 1 && r % a === 0 && r / a <= 12)));
    const bad = new Set();
    for (let k = 0; k < d.plan.M; k++) {
      let svg = ''; try { svg = picsAt(d.plan, k, d.plan.M).filter(x => !GUARD_SKIP.test(String(((d.model.kind === 'parts' ? d.model.parts[x.i] : d.model) || {}).vis || ''))).map(x => x.svg).join(''); } catch (e) { return []; }
      (svg.match(/<text[^>]*>[\s\S]*?<\/text>/g) || []).forEach(t => { const v = t.replace(/<[^>]+>/g, ' '); nums(v.replace(/(\d)\s*[⁄\/]\s*(\d)/g, '$1 $2')).forEach(x => {
        const r = Math.round(x * 1000) / 1000; if (ok.has(r) || (Number.isInteger(r) && r >= 0 && r <= fixed) || fine(r)) return; bad.add(r); }); });
    }
    return [...bad];
  }
  function whyOf(data) {
    const m = data.model || {}, src = data.src, A = String(src.answer || '').trim();
    const p = m.kind === 'parts' ? m.parts[m.parts.length - 1] || {} : m, v = p.vis || m.kind;
    const W = x => 'Why? Point to ' + x + '.';
    if (m.kind === 'column' && m.dec) return 'Why? ' + m.why;   // M16: the points lined up; a subtraction is checked by adding back
    if (m.why) return m.why;
    if (m.kind === 'column' && m.atoms) {
      const cv = m.views.find(x => x.c && x.c.length), ev = m.views.find(x => x.ex && x.ex.length), j = cv ? cv.c[0] : ev ? ev.ex[0] : 0;
      const up = ['ten', 'hundred', 'thousand', 'ten thousand', 'hundred thousand'][j] || 'ten';
      return W(m.op === '+' ? `the 1 we wrote under the ${up}s` : `the ${up} we exchanged`);
    }
    if (v === 'hops' && p.hops && p.hops.length) {
      if (p.seq) return W('one jump of the rule');
      if (p.skip || p.groups) return W('one jump of ' + fmt(p.hops[0].size || p.b));
      const sz = p.hops.every(h => h.size === p.hops[0].size) ? Math.abs(p.hops[0].size || 1) : 1, base = sz >= 10 && sz % 10 === 0 ? sz * 10 : 10;   // jumps of 10 make a hundred
      if (p.hops.length > 1 && sz > 1 && sz < 10 && p.hops.every(h => Math.abs(h.size || 0) === sz)) return W('one jump of ' + fmt(sz));   // counting in 5s: one jump, not "the 50 we made"
      const mid = p.hops.slice(0, -1).find(h => h.to % base === 0 && h.to !== 0), all = src.steps.map(x => x.text + ' ' + (x.say || '')).join(' ');
      if (mid) return W('the ' + fmt(mid.to) + ' we made');
      const mk = /\b(?:make|makes|made|to) (\d+0)\b/.exec(all) || (/make (a )?ten\b/i.test(all) ? [0, '10'] : null);
      if (mk && p.hops.some(h => near(h.to, +mk[1]))) return W('the ' + mk[1] + ' we made');   // only a 10 the line shows (quality check, 11 Dec)
      if (p.blank) return W('the jump we found');
      if (p.hops.length > 1 && p.hops.every(h => h.size && h.size === p.hops[0].size && h.size > 1)) return W('one jump of ' + fmt(p.hops[0].size));
      if (p.op === '+' && p.eq && p.eq.a !== p.eq.b && Math.min(p.eq.a, p.eq.b) > 2 && p.start === Math.max(p.eq.a, p.eq.b) && /\b(larger|bigger|greater) number\b/i.test(all)) return W('the larger number');
      // a Why that fits the jumps (quality check, 11 Dec: "where we started" fit no problem); Tim, 6 Dec: every run ends with one
      return p.hops.length === 1 ? W('the jump of ' + fmt(Math.abs(p.hops[0].size || (p.hops[0].to - p.hops[0].from)))) : W('where we landed');
    }
    if (v === 'column' || m.kind === 'pv' || m.kind === 'b10') return W('the tens');
    if (v === 'split') return /^no/i.test(A) ? W('the part that is not the same size') : W('two parts that match');
    if (v === 'amount') return W('the pieces that fit');
    if (v === 'cmp') return /=/.test(A) ? W('the two bars') : W('the longer bar');
    if (v === 'tally') return W('one group of 5');
    if (v === 'rcgrid') return W('one row');
    if (v === 'frac') return W({ times: p.G && p.G.length * p.G[0] > p.D ? 'the part that is past 1 whole' : 'one group', parts: 'the part that is past the full bars', whole: 'one piece', take: 'the part we took away', add: 'the piece we added', share: 'one share', two: /=/.test(p.sign) ? 'the two bars' : 'the longer bar', area: 'the part with both colors', of: 'one equal part', nums: 'the fraction' }[p.scene]);
    if (v === 'groups') return W('one group');
    if (v === 'choice') return W('the right answer');
    if (m.kind === 'clock') return W('the hour hand');
    if (m.kind === 'seq' || v === 'seq') return W('one jump of the rule');
    if (m.kind === 'round') return m.why;
    if (m.kind === 'coins') return W('the coin worth the most');
    if (m.kind === 'count') return W('the last one we counted');
    if (m.kind === 'bar') return W('the whole bar');
    if (m.kind === 'chips') return W('one group');
    if (m.kind === 'words') return m.html ? W('the part of the picture that shows it') : null;
    if (m.kind === 'pic' || m.kind === 'slide' || m.kind === 'cell') return W('the part of the picture that shows it');
    return W('the step that found the answer');
  }
  // a built-in (engine) run on a number line whose steps talk about counters, dots or cubes that are not drawn, or count
  // all the jumps before "Stop at the ten" (round 6): its steps said again in number line words, one jump at a time, and
  // a make 10 bridge in order (to the ten first, then the rest)
  function lineScript(src, model) {
    if (model.script || model.kind !== 'parts' || model.parts.length !== 1 || src.example) return null;
    const p = model.parts[0], e = p.eq; if (!p || p.vis !== 'hops' || p.groups || p.skip || p.seq || p.blank === 'a' || !p.hops.length) return null;
    const all = src.steps.map(x => (x.text || '') + ' ' + (x.change || '')).join(' ');
    if (src.from === 'write' && /\b(pictogram|picture graph|the key)\b/i.test(src.prompt + ' ' + all)) return null;   // a picture graph is read in its rows
    // built-in runs: counters, or all the jumps before "Stop at the ten"; any run (round 7): fingers, bears, dots, coins
    // or boxes the number line does not show
    const OFF = /\b(counters?|dots?|cubes?|fingers?|apples?|bears?|stars?|beads?|dogs?|cats?|cars?|frogs?|marbles?|rows?|dh|dirhams? coins?|cross(?:es)? out|in the box|the (?:red|blue|yellow|green|white|brown)(?: part)?)\b/i;
    const keyOnly = src.steps.length && src.steps.every(x => /^\s*(box \d+|the answer|answer)\s*[.:]?\s*[\d,.\s]*$/i.test(String(x.text || '')));   // "Box 1. The answer." (round 7)
    // Steps writes its own number line words only for runs whose words name what is not shown (off by default for the rest)
    const every = window.AWSAJ_LINEWORDS === true;   // tried for every run (round 8A): 15 of 39, worse than 18, the lessons' own reasoning was lost; so only where the words fail
    if (!every && !keyOnly && (src.from === 'engine' ? !(e && (OFF.test(all) || /\b(stop at the ten|times)\b/i.test(all))) : !OFF.test(all))) return null;
    if (src.from !== 'engine' && p.hops.some(h => Math.sign(h.to - h.from) !== Math.sign(p.hops[0].to - p.hops[0].from))) return null;
    const S = p.start, R = p.hops[p.hops.length - 1].to, A = Math.abs(R - S), sg = Math.sign(R - S); if (!A) return null;
    const T = sg > 0 ? Math.ceil((S + 1) / 10) * 10 : Math.floor((S - 1) / 10) * 10, W = sg > 0 ? 'on' : 'back', O = sg > 0 ? '+' : '−';
    const bridge = /\bten\b|\b10\b/i.test(all) && (sg > 0 ? T < R : T > R) && S % 10 !== 0, unit = !bridge && A <= 10;
    const out = [stepOf({ text: `Find ${fmt(S)} on the number line.`, say: `Put your finger on ${fmt(S)}.` })]; let hops = [];
    if (bridge) { const a = Math.abs(T - S), b = Math.abs(R - T); hops = [{ from: S, to: T, size: a, step: 1 }, { from: T, to: R, size: b, step: 2 }];
      out.push(stepOf({ text: `Jump ${W} ${fmt(a)} to make ${fmt(T)}: ${fmt(S)} ${O} ${fmt(a)} = ${fmt(T)}.`, say: `${fmt(a)} more makes ${fmt(T)}.` }));
      out.push(stepOf({ text: `Jump ${W} ${fmt(b)} more: ${fmt(T)} ${O} ${fmt(b)} = ${fmt(R)}.`, say: `Then ${fmt(b)} more. We land on ${fmt(R)}.` })); }
    else if (unit) { const L = []; for (let i = 1; i <= A; i++) { hops.push({ from: S + sg * (i - 1), to: S + sg * i, size: 1, step: 1 }); L.push(fmt(S + sg * i)); }
      if (src.from === 'write') out.push(stepOf({ text: `Make ${A} ${A === 1 ? 'jump' : 'jumps'} ${sg > 0 ? '' : 'back '}of 1. Say ${A === 1 ? 'the' : 'each'} number.` }), stepOf(src.steps[src.steps.length - 1]));   // the written So line stays its own last step
      else out.push(stepOf({ text: `Count ${W} ${A}: ${L.join(', ')}.`, say: `Count ${W} ${A}. Say each number as you jump.` })); }
    else { let k = 0; for (let i = 0; i < p.hops.length; i++) { const h = p.hops[i], z = Math.abs(h.to - h.from);
        if (z === 1) { const L = []; while (i < p.hops.length && Math.abs(p.hops[i].to - p.hops[i].from) === 1) { hops.push(Object.assign({}, p.hops[i], { step: k + 1 })); L.push(fmt(p.hops[i].to)); i++; } i--;
          out.push(stepOf({ text: L.length > 1 ? `Count ${W} ${L.length}: ${L.join(', ')}.` : `Jump ${W} 1 to ${L[0]}.` })); }
        else { hops.push(Object.assign({}, h, { step: k + 1 })); out.push(stepOf({ text: `Jump ${W} ${fmt(z)} to ${fmt(h.to)}.` })); }
        k++; } }
    if (p.blank === 'b') out.push(stepOf({ text: unit ? `That is ${A} jumps.` : `The jump is ${fmt(A)}.` }));
    else if (src.from !== 'write' || !unit) { const L = out[out.length - 1], so = e && e.r != null && !e.blank ? `So ${fmt(e.a)} ${e.op === '-' ? '−' : '+'} ${fmt(e.b)} = ${fmt(e.r)}.` : `So ${fmt(S)} ${O} ${fmt(A)} = ${fmt(R)}.`;
      L.text = L.text.replace(/\s*$/, ' ') + so; L.say = (L.say || '').replace(/\s*$/, ' ') + so; }
    p.hops = hops; p.words = true; p.startStep = 0; p.end = R;
    return out;
  }
  function largerFirst(src, model) {
    if (src.from === 'write' || model.script || model.kind !== 'parts' || model.parts.length !== 1) return null;   // a written run keeps its own start (its line is rebuilt from its words)
    const p = model.parts[0], e = p.eq;
    if (p.vis !== 'hops' || p.op !== '+' || !e || e.op !== '+' || p.blank || !(e.b > e.a) || p.start !== e.b || !p.hops.length) return null;
    const first = String((src.steps[0] || {}).text || '') + ' ' + String((src.steps[0] || {}).change || '');
    if (!new RegExp('\\b(find|start at|start from|begin at|put your finger on|start)\\s+' + e.a + '\\b', 'i').test(first)) return null;
    // the problem itself says where to start ("Start at 5. Count on 7."): keep its start (Tim, 11 Dec mockups)
    if (new RegExp('\\b(start at|start from|begin at|start on)\\s+' + e.a + '\\b', 'i').test(String(src.prompt || ''))) return null;
    const out = [stepOf({ text: `Start at ${fmt(e.b)}.`, change: 'start at ' + fmt(e.b), say: `Put your finger on ${fmt(e.b)}. It is the larger number.` })];
    p.hops.forEach(h => out.push(stepOf({ text: `Jump +${fmt(h.size)} to ${fmt(h.to)}.`, say: `Jump ${fmt(h.size)} more. We land on ${fmt(h.to)}.` })));
    out.push(stepOf({ text: `${fmt(e.a)} + ${fmt(e.b)} = ${fmt(e.r)}.`, say: `${fmt(e.a)} + ${fmt(e.b)} is ${fmt(e.r)}.` }));
    return out;
  }
  // a problem's own choices at the end of its line ("5 + 5 + 5 = □ 10 15 555", "Yes No"; round 6): the line without them,
  // the choices, and which one is the answer
  // the choices that get the ring on the last step: every one the step names ("So circle 4,500, 4,950 and 5,050.", "Circle b) and d)."), as places in ch
  function ringsOf(ch, last, answer, right) {
    const one = right >= 0 ? [right] : [], norm = t => String(t).toLowerCase().replace(/\u00a0/g, ' ').replace(/(\d)[/⁄](?=\d)/g, '$1').replace(/^[a-f][).]\s+/, '').replace(/[.“”"'‘’]+(?=\s|$)|^[“"'‘]/g, '').trim(), C = ch.map(norm);
    if (new Set(C).size < C.length) return [];   // True or False once for each line: no one ring says which
    const letter = z => { const m = /^([a-f])(?:[).,:]|\s*\(|$)/i.exec(z.trim()); return m ? ch.findIndex(t => new RegExp('^' + m[1] + '(?:[).:]|\\s*\\(|$)', 'i').test(t)) : -1; };
    const list = z => { const L = z.split(/,?\s+and\s+|,\s+|;\s+|\s*·\s*/).map(x => x.replace(/^\s*circle\s+/i, '').trim()).map(x => { const k = letter(x); return k >= 0 ? k : C.indexOf(norm(x.replace(/^the\s+/i, ''))); }); return L.every(k => k >= 0) ? [...new Set(L)] : null; };
    // the choices whose words stand in the sentence, the longest first ("3 right, 3 up and 3 up, 3 right")
    const inside = z => { let t = ' ' + norm(z) + ' '; const L = []; C.map((c, k) => [c, k]).filter(x => x[0]).sort((a, b) => b[0].length - a[0].length).forEach(([c, k]) => { const m = new RegExp('(?<![\\w.,/⁄−])' + c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\w/⁄]|[.,]\\d)').exec(t); if (m) { L.push(k); t = t.slice(0, m.index) + ' | ' + t.slice(m.index + c.length); } }); return L.length ? L.sort((a, b) => a - b) : null; };
    const told = [...last.matchAll(/(?<!\b(?:an?|the|this|each|one|\d+) )\bcircle:?\s+(?!is |has |stands |= )(.+?)\.?(?=\s*$|\.\s)/gi)].map(m => m[1]).pop();
    const A = list(String(answer || '').replace(/^.*:\s*/, '').replace(/\.\s*$/, '')), many = A && A.length > 1 && A.length < ch.length ? A : null;
    if (!told) return /\border is\b/i.test(last) ? [] : many || one;
    const main = told.split(/,\s+(?:not|but|because|and write)\b|:\s|\s+because\b/)[0], k = letter(main);
    if (/^all but\b/i.test(main)) { const X = inside(main); return X ? C.map((_, i) => i).filter(i => !X.includes(i)) : []; }
    if (/^(?:them|these)\b/i.test(main)) return inside(last.replace(/\bcircle (?:them|these)\b.*$/i, '')) || one;
    if (/^the first \d+\b/i.test(main)) return C.map((_, i) => i).slice(0, +/\d+/.exec(main)[0]);
    const G = list(told) || list(main) || (k >= 0 ? [k] : inside(main)); if (!G) return many || (/^(?:the \d|sets?\b|all\b)/i.test(main) ? inside(told) || [] : one);
    return /\d[/⁄]\d/.test(main) && G.length < main.split(/,\s+|\s+and\s+/).length ? [] : G;   // one it names is not found: no half a set of rings
  }
  function chSplit(src) {
    let ch = (src.choices || []).map(t => String(t).replace(/\s+/g, ' ').trim()).filter(Boolean); if (src.chFrac) return null;
    const p = String(src.prompt || '').replace(/\s+/g, ' ').trim();
    let tail = ch.join(' '), i = ch.length >= 2 ? p.lastIndexOf(tail) : -1;
    // choices written in the line ("13 − 3: circle 10, 13 or 16."; round 7)
    if (ch.length < 2) { const m = /\bcircle\s+((?:[\w,.]+\s*,\s*)+[\w,.]+?\s+or\s+[\w.,]+?)(?=[.?!]?\s*$|[.?!]\s)/i.exec(p);
      if (!m) return null; ch = m[1].split(/\s*,\s*|\s+or\s+/).map(x => x.trim()).filter(Boolean); tail = m[1]; i = m.index + m[0].length - m[1].length; }
    if (ch.length < 2 || ch.length > 6 || i < 0) return null;
    const a = String(ansCore(src.answer || '') || (src.keys || [])[0] || '').toLowerCase().replace(/[.“”"']/g, '').trim(), norm = t => t.toLowerCase().replace(/^[a-f]\)\s*/, '').replace(/[.“”"']/g, '').trim();
    let right = ch.findIndex(t => norm(t) === a); if (right < 0) { const h = ch.map((t, j) => [j, norm(t)]).filter(([, t]) => t && new RegExp('(^|\\s)' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[\\s.,])').test(a)); if (h.length === 1) right = h[0][0]; }
    const steps = src.steps || [], rights = ringsOf(ch, String((steps[steps.length - 1] || {}).text || ''), src.answer, right);
    return { stem: p.slice(0, i).trim(), after: p.slice(i + tail.length).trim(), ch, right, rights };
  }
  const noChoices = (src, cs) => Object.assign({}, src, { prompt: (cs.stem + ' ' + cs.after).trim() });
  function goalOf(src) { const g = goalOf1(src); if (g !== 'We find the answer.') return g;
    // round 6: never the empty "We find the answer." when the line has a number sentence or an order to follow
    const eg = eqGoal(/\u2044/.test(src.shownPrompt || '') ? src.shownPrompt : src.prompt); if (eg) return eg; const P = clean(src.prompt || '');
    const m = /(?:^|[.!?]\s+)((?:write|find|work out|count|say|draw|show|make)\b[^.!?□]{3,60})[.!?]/i.exec(P);
    return m ? 'We ' + lowF(m[1]).trim() + '.' : g; }
  function eqGoal(P0) { const f = /^\s*((?:\d+ )?\d+\s*(?:\u2044\s*\d+)?\s*[+−×÷]\s*(?:\d+ )?\d+\s*(?:\u2044\s*\d+)?)\s*=\s*$/.exec(clean(P0 || '')); if (f && /\u2044/.test(f[1])) return 'We find: ' + f[1].replace(/\s*\u2044\s*/g, '\u2044') + ' = ?'; const e = /(\d[\d,.]*(?:\s*[+−\-×÷x*\/]\s*\d[\d,.]*)+)\s*(?:=\s*(?:□|$)|:)/.exec(clean(P0 || '')); return e ? 'We find: ' + e[1].trim() + ' = ?' : ''; }
  function goalOf1(src) { const cs = chSplit(src); if (cs) { const g = goalOf0(noChoices(src, cs)) || eqGoal(cs.stem); return g ? (/\?$/.test(g) ? g : g.replace(/[.]?$/, '.')) + (cs.right >= 0 ? ' Then we circle it.' : '') : 'We find the answer and circle it.'; } return goalOf0(src) || (src.example ? 'We look at a worked example.' : 'We find the answer.'); }   // every run has a goal line (Tim, 6 Dec)
  function goalOf0(src) {
    if (src.example) return '';
    const P = src.prompt || '', { q, box, imp } = qParts(P);
    if (/<\s*,\s*>\s*,?\s*or\s*=/.test(P)) return 'We decide: <, > or =?';
    if (/true or false/i.test(P)) { const st = tfStmt(P); return st ? `We decide: is it true? ${st.replace(/^./, c => c.toUpperCase())}.` : 'We decide: true or false?'; }
    if (q) return (YESNO.test(q) || /true or false|yes or no/i.test(q) ? 'We decide: ' : 'We find: ') + lowF(q.replace(/□/g, '?'));

    if (box && mathOnly(box)) return 'We find: ' + box.replace(/□/g, '?').replace(/[.]$/, '');
    if (imp) return 'We ' + lowF(imp).replace(/□/g, '?').replace(/[.]$/, '') + '.';
    return box ? 'We find the missing number' + ((box.match(/□/g) || []).length > 1 ? 's.' : '.') : '';
  }
  // a Mastery Practice task of one sentence is its own goal: "We write 10.186 in expanded form.", "We find 10 times 5,000."
  function msGoal(it, src) {
    if (!/^mastery/.test(it.q) || src.example) return '';
    const P = (src.prompt || '').trim(), low = t => t.charAt(0).toLowerCase() + t.slice(1); let m;
    if ((m = /^(Write the next 2 numbers|Find the missing number): /.exec(P))) return `We ${low(m[1])}.`;
    if ((m = /^(What is|Write|Round) (?!<)([^?!:]+?)[.?]?$/.exec(P)) && !/[.] [A-Z]/.test(m[2])) return `We ${m[1] === 'What is' ? 'find' : low(m[1])} ${m[2]}.`;
    // "How many parts does Ali walk?" is "find how many parts Ali walks", "How many cups can it fill?" "how many cups it can fill"
    if ((m = /(?:^|[.] )How (many|much|far|long)( [a-z ]+?)? (does|do|did|can) (it|they|[A-Z][a-z]+|each [a-z]+|the [a-z]+) ([a-z]+)([^?.]*)\?$/.exec(P))) {
      const v = m[5], w = m[3] === 'does' ? (v === 'have' ? 'has' : v.replace(/([^aeiou])y$/, '$1ie').replace(/(s|sh|ch|x|o)$/, '$1e') + 's') : v;
      if (m[3] !== 'did' && !/^(do|does|is|are)$/.test(v)) return `We find how ${m[1]}${m[2] || ''} ${m[4]} ${m[3] === 'can' ? 'can ' : ''}${w}${m[6]}.`;
    }
    if ((m = /(?:^|[.] )How (long|far|heavy|tall) is ((?:it|[A-Z][a-z]+|each [a-z]+|the [a-z]+))( [a-z ]+)?\?$/.exec(P))) return `We find how ${m[1]} ${m[2]} is${m[3] || ''}.`;
    if ((m = /(?:^|[.] )How (many [a-z ]+?|much [a-z ]+?) (are|is) there( [^?.]*)?\?$/.exec(P))) return `We find how ${m[1]} there ${m[2]}${m[3] || ''}.`;
    return '';
  }
  // a Mastery Practice word problem ends in one plain sentence that always reads right: "So the answer is 4 3/8 km."
  function msSo(it, src, L) {
    if (/^Write: [^=]+$/.test(L && L.text || '') && L.text.includes(ansCore(src.answer))) return '';
    const nx = !src.example && L && /^mastery/.test(it.q) && /Write the next (\d) numbers/.exec(src.prompt || '');     // the last step says only the last number
    if (nx && !(L.text || '').includes(ansCore(src.answer))) return `So the next ${nx[1]} numbers are ${ansCore(src.answer)}.`;
    if (!/^mastery/.test(it.q) || src.example || !L || !/\?\s*$/.test(src.prompt || '') || /^Answer:|(^|[.!?]\s+)So\b/.test(L.text || '') || YESNO.test(qParts(src.prompt).q || '')) return '';
    const a = ansCore(src.answer); return /\d/.test(a) ? `So the answer is ${a}.` : '';
  }
  function soOf(data) {
    const cs = chSplit(data.src); if (!cs) return soOf0(data);
    const so = soOf0(Object.assign({}, data, { src: noChoices(data.src, cs) })), r = cs.right >= 0 ? cs.ch[cs.right] : '';
    const L = data.src.steps[data.src.steps.length - 1] || {};
    if (/^(true|false|yes|no)$/i.test(r) && /^So it is (true|false)/.test(so || '')) return so;   // the verdict says it; the ring shows it
    if (!r || (/\bcircle\b/i.test(L.text || '') && !/^\s*circle\s+[\w,.\s]+$/i.test(L.text || ''))) return so;   // a bare "Circle 15." gives way to the So sentence, which circles
    return so && !/^So:/.test(so) ? so.replace(/[.]?$/, '.') + ' Circle ' + r + '.' : 'Circle ' + r + '.';   // never "So: is it a leap year? Yes. Circle Yes."
  }
  function soOf0(data) {
    const src = data.src; if (src.example) return '';
    const P = src.prompt || '', { q, box, unit, imp, sen } = qParts(P);
    const nb = (data.it.boxes || []).length || 1, vals = []; for (let i = 0; i < nb; i++) vals.push(String(ansVal(data, i) || '').trim());
    if (!vals.length || !vals[0]) return '';
    // two questions and one answer ("Find how many now. Find how many are left."): which one it answers is not known
    if (nb < 2 && sen.filter(x => /\?$/.test(x) || /^(find|work out)\b/i.test(x)).length > 1) return '';
    const L = src.steps[src.steps.length - 1] || {}, lt = (L.text || '') + ' ' + (L.change || '');
    if (/(^|[.!?]\s+)so\b/i.test(L.text || '')) return '';
    const v = vals[0], vu = unit && !/[A-Za-z]/.test(v) ? v + ' ' + unit : v;
    // a comparison: the two amounts with the sign between them
    if (/<\s*,\s*>\s*,?\s*or\s*=/.test(P)) { const tail = P.replace(/^[\s\S]*?or\s*=\.?/i, '').trim(); return /^[<>=]$/.test(v) && /□/.test(tail) && tail.length < 50 ? 'So ' + tail.replace('□', v).replace(/[.]$/, '') + '.' : ''; }
    // true or false: the claim and its verdict; a yes or no question: the question and its answer
    if (/true or false/i.test(P)) { if ((String(src.answer || '').match(/\b(true|false)\b/gi) || []).length > 1) return '';   // several claims: no one verdict
      const vd = /\b(true|false)\b/i.exec(lt + ' ' + v); if (!vd) return '';
      const stmt = tfStmt(P);
      return stmt ? `So ${/^t/i.test(vd[1]) ? 'it is true' : 'it is false'}: ${lowF(stmt)}.` : ''; }
    if (q && YESNO.test(q)) { const vd = /\b(yes|no)\b/i.exec(lt + ' ' + v); return vd ? `So: ${lowF(q)} ${vd[1][0].toUpperCase() + vd[1].slice(1).toLowerCase()}.` : ''; }
    // a number sentence with its boxes: the sentence with the answers in them
    const bx = box.replace(/^(work out|find|calculate|solve|what is|complete)[:.]?\s+/i, ''), wds = (bx.match(/[A-Za-z]{2,}/g) || []).filter(w => !/^(mL|L|kg|g|cm|mm|m|km|min|h|s|p|AED|fils|cents?|double|half|halve|of|is)$/i.test(w)).length;
    if (bx && /=|\bis\b/.test(bx) && /\d/.test(bx) && wds === 0 && (bx.match(/□/g) || []).length === vals.length && vals.every(Boolean)) { let i = 0; const f = bx.replace(/□/g, () => vals[i++]).replace(/[.]$/, '').replace(/(=\s*[\d,.]+(?:\s*r\s+\d+|\s*(?!r\b)[a-zA-Z]+)?)\s+(?=\d)(?![\d]*\s*\u2044)/g, '$1, ').replace(/(\d)\s+(?=\d+(?!\d*\s*[\u2044\/])\s*[+−\-×÷=])/g, '$1, ').trim(); if (/[+−\-×÷]\s*=|=\s*$/.test(f)) return ''; return lt.replace(/\s/g, '').includes(f.replace(/\s/g, '')) ? '' : 'So ' + f + '.'; }
    if (vals.length > 1 || /[A-Za-z]{3,}/.test(v)) return boxSo(box, vals, imp, lt);
    const Q = q || imp; let m;
    // "How much longer is the pencil than the crayon?" gives "So the pencil is 5 cm longer than the crayon." (round 3)
    if ((m = /^how (?:much|many \w+) (longer|shorter|taller|heavier|lighter|more|less|fewer|older|younger|further|farther|wider)\s+(?:is|are|was|were)\s+(.+?)(\s+than\s+.+?)?\?$/i.exec(Q))) return `So ${m[2]} ${/^(is|are)$/i.test(m[2]) ? '' : /s$/.test(m[2].split(' ').pop()) && !/ss$/.test(m[2]) ? 'are' : 'is'} ${vu} ${m[1].toLowerCase()}${m[3] || ''}.`.replace(/\s+/g, ' ');
    if ((m = /how (?:many|much)\s+([a-z]+)\s+(are there|is there|were there|was there)\s*(.*?)[?.]$/i.exec(Q))) return `So there ${m[2].split(' ')[0].toLowerCase()} ${v} ${m[1]}${m[3] ? ' ' + m[3] : ''}.`;
    if ((m = /how (?:many|much)\s+([a-z]+(?: [a-z]+)?)\s+(do|does|did)\s+(.+)\s+([a-z]+)\s*[?.]$/i.exec(Q))) { const d = m[2].toLowerCase(), w = m[4].toLowerCase(), vb = d === 'does' ? (w === 'have' ? 'has' : w.replace(/(s|sh|ch|x)$/, '$1e') + 's') : w; return `So ${m[3]} ${vb} ${v} ${m[1]}.`; }
    if ((m = /how (?:many|much)\s+(.+?)[?.]$/i.exec(Q)) && m[1].split(' ').length <= 3 && !/\b(are|is|were|was|have|has|had|do|does|did|can|will|make|makes|chose|like|likes|left|in|on|of|to|from|than)\b|ed\b/i.test(m[1])) return String(v).trim() === '1' && /[^s]s$/.test(m[1]) && !/ies$|ves$|ices$/.test(m[1]) ? `So there is 1 ${m[1].replace(/([a-z])s$/, '$1')}.` : `So there ${/^(much)/i.test(Q.replace(/^.*?how /i, '')) ? 'is' : 'are'} ${v} ${m[1]}.`;
    if ((m = /how (?:many|much)\s+([a-z]+)\s+(.+?)[?.]$/i.exec(Q))) return `So ${v} ${m[1]} ${m[2]}.`;
    if ((m = /^how (long|tall|heavy|wide|far|high|old|deep|light|short)\s+(?:is|are|was)\s+(.+?)\?$/i.exec(Q))) return `So ${m[2]} is ${vu} ${m[1].toLowerCase()}.`;
    if ((m = /^what is (.+?) worth\?$/i.exec(Q))) return `So ${m[1]} is worth ${vu}.`;
    if ((m = /^what ([a-z]+) (?:is|are) (it|they)\?$/i.exec(Q))) return `So it is ${vu}.`;
    if ((m = /^what ([a-z]+) (?:is|are) ([a-z]+)\?$/i.exec(Q))) return `So the ${m[1]} ${m[2]} is ${vu}.`;
    if ((m = /^what is (.+?)\?$/i.exec(Q)) && m[1].split(' ').length <= 5) return `So ${m[1]} is ${vu}.`;
    if ((m = /^count the ([a-z ]+?)(?:[:.]|$)/i.exec(Q))) return unit && !m[1].toLowerCase().startsWith(unit.toLowerCase()) ? `So the ${m[1]} ${/s$/.test(m[1]) && !/ss$/.test(m[1]) ? 'are' : 'is'} ${vu}.` : /[^s]s$/.test(m[1]) ? `So there are ${v} ${m[1]}.` : '';
    // "Which is greater?" gives "So 1/3 is greater." and "What time does the clock show?" gives "So the clock shows 4:25." (S16)
    if ((m = /^which (?:number |fraction |one |amount )?is (greater|less|smaller|larger|bigger|more|heavier|lighter|longer|shorter|taller|the greatest|the least|the smallest|the largest)\?$/i.exec(Q))) return `So ${vu} is ${m[1].toLowerCase()}.`;
    if ((m = /^what time does (the clock|the watch|it) show\?$/i.exec(Q))) return `So ${m[1].toLowerCase()} shows ${vu}.`;
    // "What fraction drink juice?" gives "So 7/28 drink juice." (S16: never "So: what fraction drink juice? 7/28.")
    if ((m = /^what (?:fraction|part|decimal|percent(?:age)?)\s+(of [^?]+?\s+)?((?:is|are|was|were|drinks?|likes?|chose|choose|has|have|ate|eat|eats|walks?|plays?|got|gets?|did|do|does|took|takes?|reads?|uses?|went|go|goes)\b[^?]*)\?$/i.exec(Q))) return `So ${vu} ${m[1] || ''}${m[2]}.`;
    // never "So: where do you end? 3." (round 3): a last step that already says the answer needs no echo of the question
    if (q && /^(what|which|who|when|where|how)\b/i.test(q) && nums(v).length && nums(v).every(x => nums(L.text || '').some(y => near(x, y)))) return '';   // the words shown, not the key's echo (which may not show)
    if (q && /^(what|which|who|when|where|how)\b/i.test(q) && q.split(' ').length <= 10) return `So: ${lowF(q)} ${vu}.`;
    return boxSo(box, vals, imp, lt);
  }
  // the problem's own sentence with the answers in its boxes ("The mass is □ g." gives "So the mass is 600 g.")
  function boxSo(box, vals, imp, lt) {
    if (!box || (box.match(/□/g) || []).length !== vals.length || !vals.every(Boolean)) return '';
    if (vals.some(x => /[A-Za-z]{2,}/.test(x)) || /\d□|□\d/.test(box)) return '';   // a word answer or a digit box inside a number
    let i = 0; const fill = x => x.replace(/□/g, () => vals[i++]).replace(/\s+([,.])/g, '$1').replace(/[.]$/, '').replace(/(=\s*[\d,.]+(?:\s*r\s+\d+|\s*(?!r\b)[a-zA-Z]+)?)\s+(?=\d)(?![\d]*\s*\u2044)/g, '$1, ').replace(/(\d)\s+(?=\d+(?!\d*\s*[\u2044\/])\s*[+−\-×÷=])/g, '$1, ').trim();
    const b = box.replace(/^(complete|fill in the (missing )?numbers?|write the (missing )?numbers?|write the time|find the missing numbers?)[.:]?\s*/i, '');
    if (b.split(' ').length > 14) return '';
    const col = /^[^:]*:\s*((?:[\d,.]+|□)(?:\s*,\s*(?:[\d,.]+|□))+)\s*$/.exec(b);
    if (col) return `So the numbers are ${fill(col[1])}.`;
    let f, m;
    if (/^□/.test(b)) { f = fill(b);
      if ((m = /^find (the .+)$/i.exec((imp || '').replace(/[.]$/, '')))) return `So ${m[1]} is ${f}.`;
      if (/\b(past|to)\b/.test(b)) return `So it is ${f}.`;
      return ''; }
    if (/[+−×÷=]/.test(b) && (b.match(/[A-Za-z]{2,}/g) || []).filter(w => !/^(mL|L|kg|g|cm|mm|m|km|min|h|s|p|AED|fils|cents?|dirhams?|of|is|groups?|tens?|ones?|hundreds?|thousands?)$/i.test(w)).length) return '';   // a sum with words around it: a choice, not a sentence
    f = fill(b); if (lt.replace(/[\s,]/g, '').includes(f.replace(/[\s,]/g, ''))) return '';
    if (/[+−\-×÷]\s*=|=\s*$/.test(f) || /\s[A-Z][a-z]+\s/.test(' ' + b.slice(1) + ' ') && !/\b[A-Z][a-z]+['’]s\b/.test(b)) return '';   // a sentence run together with another, or a blank that is not a box
    return `So ${lowF(f)}.`;
  }

  /* ---------------------------------------------------------------- the button: Steps in the problem's corner button
     (probmenu.js: one small square button per problem; touching it opens Steps, Easier, Same, Harder, Practice page,
     Feedback; probmenu.js places it and keeps the problem clear of it) */
  function placeButton(it) {
    const el = PM.get(it.el, it.q, it.kind); it.cl = el;
    it.btn = PM.add(el, 'steps', () => open(it.q), { cls: 'ps-btn' });
  }
  // a problem none of whose sources fits the card (S.hidden) loses its Steps button: each problem is worked out in the
  // background, one at a time, after the lesson is ready (Tim, 11 Dec: never another problem's numbers on the screen)
  function hideSteps(it) { it.hidden = true; try { PM.remove(it.cl, 'steps'); } catch (e) { } }
  function pruneLater() {
    let i = 0; const go = () => { const it = S.list[i++]; if (!it) { window.AwsajSteps.pruned = true; return; }
      if (it.data || it.hidden) return setTimeout(go, 0);
      resolve(it).then(d => { if (!d && S.hidden[it.q]) hideSteps(it); }, () => { }).then(() => setTimeout(go, 30)); };
    const start = () => setTimeout(go, 1200);   // after the page has loaded, so the problem types (1.7 MB) do not slow it
    if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
  }
  // while the steps play in place, the layer follows the slide's size
  function sizeOwn() {
    if (S.open && S.open.mode === 'inplace') sizeLayer(S.open);
  }

  /* ---------------------------------------------------------------- playing the steps */
  function stageScale(el) { const r = el.getBoundingClientRect(); return el.offsetWidth ? r.width / el.offsetWidth : 1; }
  // in place needs room on screen for the picture, a note and the buttons; a smaller problem (fast facts, a list row) pops up
  const SMALL_W = 640, SMALL_H = 420;      // job 1c: a box smaller than this plays in the pop-up, where the picture is big and the buttons fit
  async function open(q, opts) {
    opts = opts || {};
    // the PDF (sheet) view: the problem's matching slide problem (the same key as the sheet's data-q), else one built
    // from the sheet problem's own data; always in the pop-up, over the sheet (which stays as it is under it)
    const sheet = P.nav.mode() === 'sheet';
    const it = S.byQ[q] || (sheet ? sheetItem(q) : null); if (!it) return false;
    if (S.open) close(true);
    // show the problem's slide first (the API may open a problem on another slide)
    if (!sheet && it.el.closest('section') && P.nav.mode() === 'slides') { const si = P.slides.indexOf(it.el.closest('section')); if (si >= 0 && si !== P.nav.cur()) { P.nav.go(si); await new Promise(r => setTimeout(r, 300)); } }
    const wb = sheet ? opts.btn || null : it.cl ? PM.corner(it.cl) : null;
    if (wb) wb.classList.add('ps-wait');
    const data = await resolve(it).catch(e => { console.warn('probsteps', e); return null; });
    if (wb) wb.classList.remove('ps-wait');
    if (!data) { if (S.hidden[q]) hideSteps(it); try { P.nav.toast('No steps for this problem yet.'); } catch (e) { } return false; }
    if (S.open) close(true);
    const r = it.el.getBoundingClientRect();
    const small = r.width < SMALL_W || r.height < SMALL_H || it.kind === 'row';
    // rounding plays full screen, as in mockup D (M14): the number, the rhyme, the mountain, the chart and the line need the room
    const brief = !opts.long && isShort(it, data);   // the shorter Steps (shortLook): always in its own window over the slide
    const mode = sheet || brief ? 'popup' : opts.mode || (data.src.example || small || data.model.kind === 'round' ? 'popup' : 'inplace');
    const sb = document.getElementById('sheet');
    const st = S.open = { it, data, k: 0, mode, from: sheet ? 'sheet' : 'slides', sheetBtn: sheet ? opts.btn || null : null,
      sheetPos: sheet && sb ? [sb.scrollTop, sb.scrollLeft] : null };
    build(st);
    // Make it, See it, Write it (L6, cpa.js): the Make it and See it steps run before these steps; opts.stage opens there
    const CPA = window.AwsajCPA; try { it.el.awsajQ = it.q; } catch (e) { } st.pre = CPA && CPA.pre && !data.src.example ? CPA.pre(it.el) : null; st.pi = -1;   // a worked example of another problem: Write it only
    if (brief) shortStart(st);
    if (st.pre && opts.step == null && opts.stage !== 'write') { const f = opts.stage ? st.pre.lines.findIndex(x => x.stage === opts.stage) : 0; if (f >= 0 && st.pre.lines.length) st.pi = f; }
    st.first = true; if (st.pi >= 0) showPre(st); else if (st.short) shGroup(st, opts.step == null ? 0 : shOf(st, opts.step), opts.step == null); else show(st, opts.step != null ? opts.step : 0, opts.step == null);
    if (brief) { st.box.tabIndex = -1; try { st.box.focus({ preventScroll: true }); } catch (e) { } }   // Tab goes on to the window's own buttons
    document.body.classList.add('ps-open');
    document.body.classList.toggle('ps-inplace', mode === 'inplace');
    return true;
  }
  function build(st) {
    const { it, data } = st, multi = data.plan.parts.length > 1 || data.model.check;
    const box = document.createElement('div');
    box.className = 'ps-layer ps-' + st.mode + (multi ? ' ps-multi' : '') + (data.model.kind === 'round' ? ' ps-rd' : '');
    box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Steps for this problem');
    const title = (GP[it.q] || {}).label ? String(GP[it.q].label).replace(/\s*★+$/, '') : 'This problem';
    const tabs = multi ? `<div class="ps-tabs" role="tablist">${data.plan.parts.map((p, i) => `<span class="ps-tab" data-p="${i}" style="--pc:${C.part[i % 3]}"><span class="ps-tick" aria-hidden="true">✓</span>Part ${i + 1}: ${esc(partWord(p))}</span>`).join('')}${data.model.check ? `<span class="ps-tab ps-tab-check" data-p="${data.plan.parts.length}">Check</span>` : ''}</div>` : '';
    box.innerHTML = `<div class="ps-head"><span class="ps-t">${esc(data.src.label)} <small>${esc(title)}</small></span>${st.mode === 'popup' ? `<button type="button" class="ps-x" title="Close (Esc)">${icon('x')}<span>Close</span></button>` : ''}</div>` +
      tabs + `<div class="ps-scroll"><div class="ps-q"></div><div class="ps-parts"></div><ol class="ps-notes"></ol></div>` +
      `<div class="ps-ctl"><button type="button" class="ps-back" title="Back a step (←)">${icon('chevron-left')}<span>Back</span></button><span class="ps-of" aria-live="polite"></span>` +
      `<button type="button" class="ps-next" title="Next step (→)"><span>Next</span>${icon('chevron-right')}</button><button type="button" class="ps-over" title="Start over">${icon('rotate-ccw')}<span>Start over</span></button>` +
      (st.mode === 'inplace' ? `<button type="button" class="ps-x" title="Close (Esc)">${icon('x')}<span>Close</span></button>` : '') + `</div>`;
    // the new look (Tim, 11 Dec): one big step at a time under the picture, big round arrows at its sides, dots; after the
    // answer, Next shows all the steps beside the picture; a tapped step opens big again ("All steps" goes back). The Why
    // prompt and the goal line stay in the Guide panel. .ps-say: the class echo on the last step (filled by the wording job)
    box.classList.add('ps-new');
    box.querySelectorAll('.ps-ctl .ps-back, .ps-ctl .ps-next').forEach(b => b.remove());
    box.querySelector('.ps-parts').insertAdjacentHTML('afterend', `<div class="ps-stepnav"><button type="button" class="ps-arr ps-back" title="Back a step (←)" aria-label="Back a step">${icon('chevron-left')}</button>` +
      `<div class="ps-prog"></div><ol class="ps-prev" aria-hidden="true"></ol><div class="ps-big" aria-live="polite"></div><button type="button" class="ps-arr ps-next" title="Next step (→)" aria-label="Next step"><span class="ps-nt">Next step</span>${icon('chevron-right')}</button></div><div class="ps-dots" aria-hidden="true"></div>`);
    // the goal line at the top (Tim, 11 Dec: every step has a purpose): "We find how many now." gives "Goal: find how many now"
    let goal = String(data.src.goal || '').replace(/^\s*we\s+/i, '').replace(/[.\s]+$/, '').replace(/^find:\s*/i, 'find ');
    const circ = /\s*then we circle it$/i.test(goal); goal = goal.replace(/\s*then we circle it$/i, '').replace(/[.\s]+$/, '');   // "find 15 − 6, then circle it"
    const ask = !data.src.example && data.src.write && data.src.write.ask;   // the problem line written out for this problem (askLine)
    if (!ask && (goal.match(/=/g) || []).length > 1) goal = 'find the missing numbers';   // "find: 8 − 1 = ? 18 − 1 = ?"
    const gEnd = /^find\s+(.+?)\s*=\s*[?□]$/i.exec(goal);
    if (ask) { /* as written */ } else if (gEnd) goal = 'find ' + gEnd[1];   // "find: 4 + 8 = ?" gives "find 4 + 8"
    else if (/^find\b.*[?□].*=|^find\b.*=.*[?□]/i.test(goal)) goal = 'find the missing number';   // "find: 7 + ? = 10"
    goal = goal.replace(/\?$/, '').trim(); if (circ && goal) goal += ', then circle it';
    if (goal && !/^(find the answer|work( it)? out|solve( it)?|answer)$/i.test(goal)) box.querySelector('.ps-head').insertAdjacentHTML('afterbegin', `<span class="ps-goalbar"><span class="ps-gi" aria-hidden="true">◎</span><b>Goal:</b> ${stackFr(esc(goal))}</span>`);
    box.querySelector('.ps-ctl').insertAdjacentHTML('afterbegin', `<button type="button" class="ps-allbtn" title="All steps">${icon('list')}<span>All steps</span></button>`);
    box.insertAdjacentHTML('beforeend', `<div class="ps-say" hidden>${stepSay(st.it.q)}</div>`);
    st.view = 'step'; st.fromAll = false;
    box.querySelector('.ps-allbtn').onclick = () => allSteps();
    box.querySelector('.ps-notes').addEventListener('click', e => { const n = e.target.closest('.ps-note'); if (n && st.view === 'all') { st.view = 'step'; st.fromAll = true; show(st, +n.dataset.step); } });
    ['pointerdown', 'mousedown', 'touchstart', 'click', 'dblclick'].forEach(t => box.addEventListener(t, e => e.stopPropagation(), { passive: t !== 'click' }));
    box.querySelector('.ps-back').onclick = () => back();
    box.querySelector('.ps-next').onclick = () => next();
    box.querySelector('.ps-over').onclick = () => startOver();
    box.querySelectorAll('.ps-x').forEach(b => { b.onclick = () => close(); });
    // the problem line: its words with the given numbers marked; its picture small beside them
    const given = nums(data.src.prompt);
    const qline = box.querySelector('.ps-q');
    let bi = 0; const boxes = data.src.example ? [] : (it.boxes || []);
    const cs = data.src.example ? null : chSplit(data.src); st.cs = cs;
    let qtext = cs ? (cs.stem + ' \u0001 ' + cs.after).trim() : data.src.prompt;   // \u0001: where the choices go
    // a number sentence with nothing after its = ("10 + 10 + 10 ="; round 6): an answer box there, filled on the last step
    if (!/□/.test(qtext) && !data.src.example && nums(ansCore(data.src.answer || '')).length === 1 && !/[⁄\/%]/.test(qtext + ' ' + (data.src.answer || '')) && /\d\s*[+−\-×÷*]\s*\d[\d\s+−\-×÷*]*=\s*$/.test(qtext.trim())) qtext = qtext.trim() + ' □';
    // number sentences on their own lines on the slide ("8 + □ = 15", "7 + □ = 15") come here as one line: each keeps together, with a gap before it
    qtext = qtext.replace(/(=\s*(?:\d[\d,]*(?:\.\d+)?|□))\s+(?=(?:\d[\d,]*(?:\.\d+)?|□)\s*[+−×÷]\s*(?:\d|□))/g, '$1 \u0002 ');
    if (!data.src.example) qtext = headWords(it, qtext);
    const own = !data.src.example && !ask ? headLines(it, qtext) : null; if (own) qtext = own;   // the slide's own lines
    const qh = stackFr(noteHTML(qtext.replace(/\s*\.\s*\./g, '.').replace(/^[\s.]+|[\s.]+$/g, ''), given, [], false)).replace(/[□\u0003]/g, c => c === '□' ? ansBox(boxes[bi], bi++, data) : `<span hidden>${ansBox(boxes[bi], bi++, data)}</span>`);
    if (own) { const h = headChips(qh, data.src.answer).replace(/\u0002([^\u0005]*)\u0005/g, '<span class="ps-eqs">$1</span>'), many = (h.match(/class="ps-eqs"/g) || []).length > 1;
      qline.innerHTML = `<span class="ps-qt${many ? ' ps-many' : ''}">${many ? h.replace('<span class="ps-eqs">', '<br><span class="ps-eqs">') : h}</span>`; }
    else qline.innerHTML = `<span class="ps-qt">${qh.split(/\s*\u0002\s*/).map((t, j) => j ? `<span class="ps-eqs">${t}</span>` : t).join(' ')}</span>`;
    if (cs) { const qt = qline.querySelector('.ps-qt'); qt.innerHTML = qt.innerHTML.replace('\u0001', `<span class="ps-chs">${cs.ch.map((t, j) => `<span class="ps-ch" data-i="${j}">${esc(t)}</span>`).join('')}</span>`); }
    // a box after a whole sentence ("Multiply 24 × 15."): room before it, and wide enough to look like a place for the answer
    qline.querySelectorAll('.ps-abox').forEach(b => { const t = b.previousSibling; if (t && t.nodeType === 3 && /[.!?]\s*$/.test(t.data) && b.querySelectorAll(':scope>.jd').length === 1) b.classList.add('ps-after'); });
    if (ask) { st.cs = null; qline.innerHTML = askLine(ask, given); }
    st.head = data.src.example ? [] : headPics(it, qline.textContent);
    if (st.head.length) { const w = document.createElement('span'); w.className = 'ps-qpics'; st.head.forEach(p => { p.node = document.createElement('span'); p.node.className = 'ps-qh ps-qh-' + p.kind; p.node.hidden = p.kind === 'pic'; p.shapes = p.kind === 'pic' ? shapesOf(p.el) : []; p.node.appendChild(headCopy(p)); w.appendChild(p.node); });
      qline.appendChild(w); qline.classList.add('ps-qhas'); }
    st.boxes = [...qline.querySelectorAll('.ps-abox')].map(b => ({ el: b, empty: b.innerHTML }));
    // the problem's own picture beside the steps only when the steps draw another model of it (never a thumbnail: a number line,
    // a clock, the plane, a sequence or the picture itself are drawn big in the steps)
    const vis0 = data.model.kind === 'parts' ? (data.model.parts[0] || {}).vis : data.model.vis || data.model.kind, ownPic = !/^(chips|eq|count|groups|b10|pv|column|shift)$/.test(vis0 || '');
    if (!data.src.example && !ownPic && !data.model.noCard && !(data.model.kind === 'pv' && data.model.steps)) { const pic = it.el.querySelector(it.kind === 'sheet' ? '.vis svg, .vis img' : '.pvis svg, .cvis svg, .evis svg, .ymini svg, .pvis img, .cvis img, :scope > svg, :scope > img');
      // a column problem drawn in its own place value grid (H T O): the steps draw that same column big, so not twice
      // (quality check, 11 Dec: the grid took the room and the column shrank)
      if (pic && vis0 === 'column' && /^(Th\s*)?H\s*T\s*O|^T\s*O|^O\s*(Tth|t\s*h(?![a-z]))/.test(pic.textContent.replace(/\s+/g, ' ').trim())) { /* skip */ }
      else if (pic) { const c = pic.cloneNode(true), w = document.createElement('div'), pr = pic.getBoundingClientRect(); c.removeAttribute('id'); c.classList.add('ps-qpic'); w.className = 'ps-cardpic'; w.appendChild(c); qline.after(w);
        // never smaller than on the card (a thumbnail): at least its size there, as far as the room allows
        if (pr.width) { const kk = st.mode === 'popup' ? 1 : stageScale(it.el) || 1; c.style.minWidth = `min(${Math.round(pr.width / kk)}px, 100%)`; c.style.minHeight = `min(${Math.round(pr.height / kk)}px, calc(var(--psf) * 9))`; } } }
    st.box = box; st.given = given;
    st.sideCheck = () => layoutSide(st);
    // Back / Step N of M / Next / Start over (/ Close) in the title bar: the pen menus that float above the toolbar (the
    // A+ pen menu, Magic color's colors) never cover them
    const head = box.querySelector('.ps-head'); head.insertBefore(box.querySelector('.ps-ctl'), head.querySelector('.ps-x'));
    if (st.mode === 'popup') {
      const pop = document.createElement('div'); pop.id = 'pspop'; pop.appendChild(box);
      if (st.from === 'sheet') pop.classList.add('ps-from-sheet');
      document.body.appendChild(pop); st.pop = pop; placePop(st);
    } else {
      it.el.appendChild(box); it.el.classList.add('ps-playing');
      sizeLayer(st);
    }
    layoutSide(st);
    bindStepInk(st);
  }
  // the answer box of the problem line: the slide's own joined digit box (its digits empty until the step that fills it),
  // never a "□" glyph; a problem with no box of its own gets one like it (one cell per digit of the answer)
  // the picture for a Write it that reads the card: the card's own, else the type's See it picture (never one that shows the answer);
  // all: no other drawing at all, for a table or a chart
  const OWN_ALL = /^(tables-data|bar-chart|line-graph|pie-chart)$/, OWN_PIC = /^(symmetry|measure-angles|roman-numerals|times-as-many|mult-div-decimals|divide-fractions)$/;
  const modelVis = m => !m ? '' : m.kind === 'parts' ? (m.parts[0] || {}).vis || '' : m.vis || m.kind;
  function ownPicOf(it, src) {
    let cp = null; try { cp = window.AwsajCPA && AwsajCPA.pre ? AwsajCPA.pre(it.el) : null; } catch (e) { }
    if (!cp || !(OWN_ALL.test(cp.type || '') || OWN_PIC.test(cp.type || ''))) return null;
    return { all: OWN_ALL.test(cp.type), html: cardPicHTML(it) || seePicHTML(src, cp) };
  }
  // no card picture at all: the type's See it picture stays beside the written words, so the half is never empty
  function seeOf(it, src) { if (src.from !== 'write' || src.example) return ''; try { const cp = window.AwsajCPA && AwsajCPA.pre ? AwsajCPA.pre(it.el) : null; return cp ? seePicHTML(src, cp) : ''; } catch (e) { return ''; } }
  function seePicHTML(src, cp) {
    const key = nums(ansCore(src.answer || '')), plain = h => { const d = document.createElement('div'); d.innerHTML = h; return [...d.querySelectorAll('text')].map(t => t.textContent.trim()); };
    const S = (cp.lines || []).concat(cp.fold || []).filter(x => x.stage === 'see'), P = S.filter(x => x.pic), L = P.length ? P : S.filter(x => x.fall).map(x => ({ pic: x.fall }));
    if (cp.type === 'bar-chart' && /\bmean\b/i.test(src.prompt || '')) for (const x of L) { let h = ''; try { h = x.pic(); } catch (e) { } if (/<svg/.test(h) && !plain(h).some(t => /\?/.test(t))) return h; }
    for (let i = L.length - 1; i >= 0; i--) { let h = ''; try { h = L[i].pic(); } catch (e) { } if (h && /<svg/.test(h) && !plain(h).some(t => key.some(x => nums(t).some(y => near(x, y))))) return h; }
    try { return L.length ? L[0].pic() || '' : ''; } catch (e) { return ''; }   // every one has the answer's number in it (4 + 4): the first, it shows the problem only
  }
  function saidEq(before, last) {
    const T = '[A-Za-z\\d][\\w,.\\u2044]*', pre = new RegExp('((?:' + T + '\\s*[×÷+−-]\\s*)*' + T + ')\\s*=\\s*$').exec(before); if (!pre) return '';
    const sq = t => t.replace(/\s+/g, ''), want = sq(pre[1]);
    for (const c of last.replace(/^So\s+/, '').split(/[.,;:](?=\s|$)|\s+and\s+/)) { const p = c.split('='); if (p.length < 2) continue;
      const m = new RegExp('((?:' + T + '\\s*[×÷+−-]\\s*)*' + T + ')\\s*$').exec(p[0]), v = p[p.length - 1].trim();
      if (m && sq(m[1]) === want && /^(?:[A-Za-z]+|\d[\d,.]*(?:\u2044\d+)?|\d+ r \d+)$/.test(v)) return v; }
    return '';
  }
  // a sum with several boxes ("□ × □ = □", "35 ÷ □ = 7"): the same sum said in the steps, the last one first; two sums of the same
  // shape take the first and the second one said. Only a true whole number sum is used
  function saidSum(P, i, steps) {
    const E = /(?:\d[\d,]*|□)(?:\s*[×÷+−]\s*(?:\d[\d,]*|□))+\s*=\s*(?:\d[\d,]*|□)(?![\d.]*\s*[\u2044×÷+−])/g; let k = 0; const seen = {};
    for (const m of P.matchAll(E)) { if (/[\d.\u2044×÷+−=]\s*$/.test(P.slice(0, m.index)) && !/=\s*□\s*$|\d\s$/.test(P.slice(0, m.index))) continue;
      const first = (P.slice(0, m.index).match(/□/g) || []).length, n = (m[0].match(/□/g) || []).length, sh = m[0].replace(/\s+/g, ''); const nth = seen[sh] = (seen[sh] || 0) + 1;
      if (i < first || i >= first + n || n < 1) continue;
      const re = new RegExp('(?<![\\d.\\u2044]|[×÷+−]\\s?)' + sh.split(/([×÷+−=])/).map(t => t === '+' ? '\\+' : t === '□' ? '(\\d[\\d,]*)' : t).join('\\s*') + '(?![\\d.]*\\s*[\\u2044×÷+−]|\\d|\\.\\d|\\s+r\\s)', 'g');
      const est = /\bestimated?(?: \w+)?\s*:?\s*$/i.test(P.slice(0, m.index));   // "Estimate: □ + □ = □": only the sum a step calls the estimate, never the exact sum or its ones
      for (let j = steps.length - 1; j >= 0; j--) { if (est && !/\bestimat|\babout\b|\bround/i.test(steps[j].text || '')) continue; const h = [...String(steps[j].text || '').matchAll(re)].filter(x => { const t = x[0].replace(/[\s,]/g, '').split('='), o = t[0].match(/[×÷+−]/g), a = t[0].split(/[×÷+−]/).map(Number);
          return o.length === 1 && near({ '×': a[0] * a[1], '÷': a[0] / a[1], '+': a[0] + a[1], '−': a[0] - a[1] }[o[0]], Number(t[1])); });
        if (h.length >= nth) return h[nth - 1][1 + i - first].replace(/,$/, ''); }
      return ''; }
    return '';
  }
  // a sum in words of the page: 9 + 1 + 5, 4 × 3, 24 ÷ 6 (× and ÷ first); a number that is part of a longer sum or a fraction never starts one
  const SUM_N = '\\d[\\d,]*(?:\\.\\d+)?', SUM_X = SUM_N + '(?:\\s*[+−×÷-]\\s*' + SUM_N + ')*', SUM_AT = '(?<![\\d,.:□]|[⁄/+−×÷=-]\\s*)(?<!(?<!=\\s*)□\\s*)', SUM_END = '(?![\\d,.:]*\\d|\\s*[⁄/+−×÷=□%-])';
  function sumVal(e) {
    const q = e.replace(/,(?=\d{3})/g, '').split(/\s*([+−×÷-])\s*/); let sum = 0, cur = +q[0], neg = 1;
    for (let k = 1; k < q.length; k += 2) { const o = q[k], v = +q[k + 1]; if (o === '×') cur *= v; else if (o === '÷') cur /= v; else { sum += neg * cur; neg = o === '+' ? 1 : -1; cur = v; } }
    return sum + neg * cur;
  }
  // "Write <, > or =": the sign that is true between the two sides of box i ('' when a side can't be worked out)
  function signAt(prompt, i) {
    const P = String(prompt || ''); if (!/<\s*,\s*>\s*,?\s*or\s*=/.test(P)) return '';
    const at = [...P.matchAll(/□/g)][i]; if (!at) return '';
    const L = new RegExp(SUM_AT + '(' + SUM_X + ')\\s*$').exec(P.slice(0, at.index)), R = new RegExp('^\\s*(' + SUM_X + ')' + SUM_END + '(?!\\s*[a-zA-Z])').exec(P.slice(at.index + 1));
    if (!L || !R) return ''; const a = sumVal(L[1]), c = sumVal(R[1]);
    return !isFinite(a) || !isFinite(c) ? '' : Math.abs(a - c) < 1e-9 ? '=' : a < c ? '<' : '>';
  }
  // box i in a plain number sentence: 8 × 7 = □, □ × 7 = 56, 8 × □ = 56 (whole numbers only; '' for anything else)
  function sumAt(prompt, i) {
    const P = String(prompt || ''), at = [...P.matchAll(/□/g)][i]; if (!at || /[<>]|true|false|estimat|round|nearest|remainder|\br\b|\b[a-d]\)/i.test(P)) return '';
    const n = z => +z.replace(/,/g, ''), ok = v => Number.isInteger(v) && v >= 0 ? String(v) : '', OP = '\\s*([+−×÷-])\\s*', N = '(\\d[\\d,]*)';
    const L = P.slice(0, at.index), R = P.slice(at.index + 1); let m, q;
    if ((m = new RegExp(SUM_AT + '(' + SUM_X + ')\\s*=\\s*$').exec(L)) && /[+−×÷-]/.test(m[1])) return /^(?:\d|\s*[⁄/.+−×÷=□%-]|\s*\d[\d,]*(?!\s*[+−×÷-]|[\d,]))/.test(R) ? '' : ok(sumVal(m[1]));
    if (!/[\d⁄/.+−×÷=-]\s*$/.test(L) && (m = new RegExp('^\\s*=\\s*(' + SUM_X + ')' + SUM_END).exec(R)) && /[+−×÷-]/.test(m[1])) return ok(sumVal(m[1]));                                    // □ = 4 − 1
    if ((m = new RegExp(SUM_AT + N + '\\s*=\\s*' + N + OP + '$').exec(L)) && !/^(?:\d|\s*[⁄/.+−×÷=%-]|\s*□(?!\s*=))/.test(R)) { const z = n(m[1]), x = n(m[2]), o = m[3]; return ok(o === '+' ? z - x : o === '×' ? z / x : o === '÷' ? x / z : x - z); }   // 4 = 1 + □
    if ((m = new RegExp(SUM_AT + N + '\\s*=\\s*$').exec(L)) && (q = new RegExp('^' + OP + N + SUM_END).exec(R))) { const z = n(m[1]), y = n(q[2]), o = q[1]; return ok(o === '+' ? z - y : o === '×' ? z / y : o === '÷' ? z * y : z + y); }   // 4 = □ + 1
    if ((q = new RegExp('^\\s*=\\s*' + N + SUM_END).exec(R)) && (m = new RegExp(SUM_AT + N + OP + '$').exec(L))) { const x = n(m[1]), z = n(q[1]), o = m[2]; return ok(o === '+' ? z - x : o === '×' ? z / x : o === '÷' ? x / z : x - z); }
    if ((q = new RegExp('^' + OP + N + '\\s*=\\s*' + N + SUM_END).exec(R)) && !/(?:\d|[⁄/.+−×÷=□-])\s*$/.test(L)) { const y = n(q[2]), z = n(q[3]), o = q[1]; return ok(o === '+' ? z - y : o === '×' ? z / y : o === '÷' ? z * y : z + y); }
    return '';
  }
  function ansVal(data, i) {
    // steps-write "boxes": what goes in each □ of the problem line, in order, written by hand ("" = leave it to the rules below)
    const own = data.src.write && data.src.write.boxes; if (own && own[i] && own.length === (String(data.src.prompt || '').match(/□/g) || []).length) return own[i];
    const P = data.src.prompt, sg = signAt(P, i); if (sg) return sg;   // 4 × 3 □ 3 × 4: always the true sign, whatever the slide keyed
    let v = inBox(keyVal(data, i), P, i);
    // "Find all": the answer is a list, then a sentence ("5, 6 and 7. With 8, the number is 5"). One box holds the list only; as many boxes as
    // numbers hold one each (Audit 3.0: a whole sentence stood in the box, or the boxes stayed empty)
    const list = x => { const m = /^\s*((?:QR\s*)?\d[\d,.]*(?:(?:\s*,\s*(?:and\s+|or\s+)?|\s+(?:and|or)\s+)(?:QR\s*)?\d[\d,.]*)*)(?=\s*$|\.\s+\S|\s+[A-Za-z(]|\.$)/.exec(String(x || '')); return m ? m[1].replace(/[.,]+$/, '') : ''; };
    const nB = (String(P || '').match(/□/g) || []).length, l0 = nB > 1 ? list(data.src.answer) : '', l1 = l0 ? l0.replace(/(\d),(?=\d{3}(?!\d))/g, '$1\u0001').split(/\s*,\s*(?:and\s+|or\s+)?|\s+(?:and|or)\s+/).map(x => x.replace(/\u0001/g, ',').trim()).filter(Boolean) : [];
    if (l1.length === nB && nB > 2 && (!v || /[a-z✓]/i.test(v))) v = l1[i];
    else if (/^\s*\d[\d,.]*(?:\s*,|\s+(?:and|or)\s|\.\s+[A-Z])/.test(String(v)) && /\.\s+[A-Z\d]/.test(String(v))) v = list(v) || v;
    const eq = data.model.kind === 'round' || data.model.kind === 'cmp' ? '' : sumAt(P, i), ns = nums(String(v));
    return eq && !(ns.length === 1 && ns[0] === +eq) ? fmt(+eq) : v;   // 8 × 7 = □ 7 × 8 = □: never the next answer, a tick or nothing
  }
  // boxes whose written answer is a sentence, a letter or a unit too many, read one by one (23 Dec). The key is a hash of the
  // question, the box and its written answer (boxKey), so a changed or regenerated problem never gets another problem's answer.
  const boxKey = (P, i, v) => { let h = 5381; for (const c of String(P || '').replace(/\s+/g, ' ').trim() + '|' + i + '|' + v) h = (h * 33 ^ c.codePointAt(0)) >>> 0; return h.toString(36); };
  const BOX_SAYS = {
    "xwkpab": "=",   // g1-minutes-in-an-hour:mastery-15 box 1
    "jrtji3": "=",   // g1-minutes-in-an-hour:mastery-18 box 1
    "1n563xo": "=",   // g2-compare-units-inches-feet-yards-and-centimetres:mastery-13 box 1
    "1yd8pgy": "=",   // g2-compare-units-inches-feet-yards-and-centimetres:mastery-18 box 1
    "14f01je": "=",   // g2-metres-centimetres-and-millimetres:mastery-12 box 1
    "q1y0dz": "=",   // g2-metres-centimetres-and-millimetres:mastery-8 box 1
    "1avu0w5": "=",   // g2-minutes-and-seconds:mastery-15 box 1
    "jvchnc": "=",   // g2-minutes-and-seconds:mastery-17 box 1
    "4df4sd": "=",   // g2-minutes-and-seconds:mastery-18 box 1
    "13etrhi": "=",   // g2-pounds-and-pence-us-dollars-cents:mastery-14 box 1
    "1a2kgo1": "=",   // g2-pounds-and-pence-us-dollars-cents:mastery-17 box 1
    "k3ag8x": "=",   // g2-pounds-and-pence-us-dollars-cents:mastery-20 box 1
    "w4rr3u": "=",   // g4-customary-capacity-cups-pints-quarts-and-gallons:mastery-8 box 1
    "1jmrwn6": "=",   // g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds:mastery-9 box 1
    "e11f7": "2x + 3",                                    // g5-form-equations:ido-0 box 1
    "1m8atgj": "3a",                                      // g5-form-equations:ido-1 box 1
    "bzj2z8": "2n + 5",                                   // g5-form-equations:ido-2 box 1
    "1g49d3n": "3x",                                      // g5-form-equations:wedo-0 box 1
    "1lmdcoz": "2y + 4",                                  // g5-form-equations:wedo-1 box 1
    "wysew8": "4c",                                       // g5-form-equations:youdo-0 box 1
    "g1lcs3": "x + 5",                                    // g5-form-equations:youdo-1 box 1
    "ahtuhv": "4p",                                       // g5-form-equations:youdo-2 box 1
    "5r99ux": "3n − 4",                                   // g5-form-equations:youdo-4 box 1
    "11jxzb6": "5p + 3",                                  // g5-form-equations:youdo-5 box 1
    "41a27n": "3x + 2",                                   // g5-form-equations:youdo-8 box 1
    "6j5bae": "m − 8",                                    // g5-form-equations:youdo-9 box 1
    "19252hr": "3v + 10",                                 // g5-formulae:youdo-12 box 1
    "azz3x5": "34",                                       // g5-formulae:youdo-12 box 2
    "u0q35j": "Yes",                                      // g5-rules-of-divisibility:ido-1 box 1
    "1jydb5p": "Yes",                                     // g5-rules-of-divisibility:ido-1 box 2
    "1ndr85g": "Yes",                                     // g5-rules-of-divisibility:wedo-0 box 1
    "1ndr8bp": "No",                                      // g5-rules-of-divisibility:wedo-0 box 2
    "js8ds8": "69",                                       // k-count-from-50-to-100:ido-2 box 1
    "12oofo1": "7⁄3",                                     // g3-convert-mixed-numbers-to-improper-fractions:wedo-2 box 1
    "u6bf1j": "30",                                       // g3-convert-mixed-numbers-to-improper-fractions:youdo-7 box 1
    "1jflrpg": "4",                                       // pk-conceptual-subitising-to-5:wedo-0 box 1
    "1tjhmw5": "same",                                    // g1-lines-of-symmetry-on-shapes:ido-0 box 1
    "1pjxsmd": "match",                                   // g1-lines-of-symmetry-on-shapes:wedo-3 box 1
    "k6pqyn": "match",                                    // g1-lines-of-symmetry-on-shapes:exit-1 box 1
    "18vdol4": "3",                                       // pk-bonds-to-10-2-parts:wedo-0 box 1
    "l05yce": "5",                                        // pk-bonds-to-10-2-parts:wedo-1 box 1
    "hl96n0": "7",                                        // pk-bonds-to-10-2-parts:wedo-2 box 1
    "1nniuqj": "pentagon",                                // g2-recognise-and-describe-2d-shapes:ido-0 box 1
    "1vyhvld": "left",                                    // g3-understand-angles-as-turns:youdo-7 box 1
    "1xbyspn": "548",                                     // g4-multi-step-addition-and-subtraction-problems:wedo-1 box 1
    "3y3f1h": "452",                                      // g4-multi-step-addition-and-subtraction-problems:wedo-1 box 2
    "1jcg8ww": "580",                                     // g4-multi-step-addition-and-subtraction-problems:wedo-3 box 1
    "7f8mue": "620",                                      // g4-multi-step-addition-and-subtraction-problems:wedo-3 box 2
    "13s3ntk": "odd",                                     // g3-patterns-on-the-multiplication-table:youdo-5 box 2
    "ybd5su": "m",                                        // g2-metres-centimetres-and-millimetres:youdo-7 box 1
    "1ud9tls": "3 wholes is more than 2 wholes",          // g3-compare-and-order-mixed-numbers:wedo-3 box 1
    "1ixas4l": "45",                                      // g1-estimate-numbers-on-a-number-line:youdo-8 box 1
    "nkn2ya": "52",                                       // g1-estimate-numbers-on-a-number-line:youdo-8 box 2
    "vpeuqs": "4",                                        // pk-composition-of-6-7-and-8:wedo-0 box 1
    "1wn8ixs": "3",                                       // pk-composition-of-4-and-5:wedo-0 box 1
    "1b31rlo": "3",                                       // pk-composition-of-1-5:wedo-0 box 1
    "1h3euvw": "to",                                      // g1-tell-the-time-to-5-minutes:youdo-7 box 1
    "o92793": "2,600",                                    // g3-round-to-the-nearest-10-100-or-1000:youdo-7 box 1
    "b4ljo8": "43",                                       // g1-10-more-10-less:wedo-1 box 1
    "11uvdjb": "23",                                      // g1-10-more-10-less:wedo-1 box 2
    "7k6fwk": "8",                                        // pk-conceptual-subitising:wedo-0 box 1
    "yd4i4q": "10",                                       // g4-calculate-a-fraction-of-a-quantity:wedo-2 box 1
    "6j4r92": "35 + 65 = 100",                            // g1-find-change-us-dollars-cents:wedo-3 box 2
    "yt43oq": "36 + 64 = 100",                            // g1-find-change-us-dollars-cents:youdo-6 box 2
    "zlswoy": "2 coins can be worth more",                // g1-make-the-same-amount-us-dollars-cents:wedo-3 box 1
    "18cr5lq": "400,000",                                 // g5-round-any-integer:youdo-4 box 1
    "uzju8v": "same",                                     // g2-make-3d-shapes:youdo-7 box 1
    "11qdvys": "2",                                       // pk-composition-to-10:wedo-0 box 1
    "cv80n9": "many",                                     // g3-lines-of-symmetry:wedo-3 box 1
    "tsb701": "ten thousands",                            // g5-numbers-to-10000000:pre-2 box 1
    "1msku04": "0.405",                                   // g4-order-and-compare-any-decimals-with-up-to-3-decimal-places:youdo-6 box 1
    "18a39ha": "equal",                                   // k-recognise-a-quarter-of-a-quantity:youdo-6 box 1
    "pg564f": "8",                                        // pk-conceptual-subitising-to-10:wedo-0 box 1
    "4ife36": "riyals and dirhams are not the same",      // g1-count-money-pounds-and-pence:wedo-3 box 1
    "2rdkvp": "Huda has more riyals",                     // g1-count-money-pounds-and-pence:youdo-6 box 1
    "17d3r9p": "50",                                      // k-compare-any-two-numbers:youdo-7 box 1
    "1mutdsm": "QR 5 is 500 dh",                          // g2-convert-pounds-and-pence-us-dollars-cents:wedo-3 box 2
    "7nll7v": "horizontal",                               // g2-horizontal-and-vertical:youdo-7 box 1
    "ch845i": "vertical",                                 // g2-horizontal-and-vertical:youdo-7 box 2
    "1giofzm": "H",                                       // g2-horizontal-and-vertical:wedo-0 box 4
    "jjwtfw": "C",                                        // g2-horizontal-and-vertical:ido-0 box 1
    "1ijmvs3": "C",                                       // g2-horizontal-and-vertical:ido-1 box 1
    "1hxv3bc": "D",                                       // g2-horizontal-and-vertical:youdo-0 box 1
    "vtim00": "C",                                        // g2-horizontal-and-vertical:youdo-1 box 1
    "108jgtm": "smaller",                                 // g2-compare-and-order-unit-fractions:youdo-7 box 1
    "1fcrhfe": "5",                                       // g1-add-two-2-digit-numbers-not-across-a-10:youdo-5 box 1
    "r23xjd": "same",                                     // g1-count-vertices-on-2d-shapes:wedo-1 box 1
    "tt2xhe": "4",                                        // g1-count-vertices-on-2d-shapes:youdo-6 box 1
    "tz2r91": "square",                                   // g1-count-vertices-on-2d-shapes:youdo-6 box 2
    "1ypda4k": "8",                                       // g1-count-vertices-on-2d-shapes:youdo-3 box 1
    "103vkuu": "multiplied by 7",                         // g4-multiples-of-10-100-and-1000:wedo-3 box 1
    "tqayht": "longer",                                   // k-compare-lengths-and-heights:ido-0 box 1
    "o68ivu": "longer",                                   // k-compare-lengths-and-heights:wedo-3 box 1
    "i9dyg2": "shorter",                                  // k-compare-lengths-and-heights:youdo-4 box 1
    "j3fwfq": "not equal",                                // g1-recognise-a-half:exit-1 box 1
    "1d9ffmt": "both sides have 5 wholes and 1⁄3 + 1⁄4",  // g5-multi-step-problems:youdo-3 box 1
    "wni5eg": "2",                                        // g1-introduce-the-multiplication-symbol:youdo-7 box 1
    "czphx8": "4",                                        // g1-add-two-2-digit-numbers-across-a-10:youdo-6 box 1
    "18411ff": "4",                                       // g1-sort-2d-shapes:youdo-3 box 1
    "620ejd": "circles",                                  // g1-sort-2d-shapes:youdo-2 box 1
    "1o4y1f5": "4",                                       // g1-sort-2d-shapes:ido-1 box 1
    "7uwqie": "there are 3 parts, so it is 1⁄3",          // g5-ratio-and-fractions:exit-1 box 1
    "15aegpp": "straight",                                // g1-draw-2d-shapes:wedo-1 box 1
    "bcipi0": "32",                                       // g5-fraction-of-an-amount-find-the-whole:wedo-2 box 1
    "95w4i2": "3.1",                                      // g3-compare-decimals:youdo-7 box 1
    "q8wzeo": "acute",                                    // g3-identify-angles:youdo-7 box 1
    "1s1qtso": "100",                                     // k-count-from-50-to-100:ido-1 box 1
    "1qtel7t": "3",                                       // g1-recognise-equal-groups:wedo-1 box 1
    "1c1pne1": "2",                                       // g1-recognise-equal-groups:youdo-2 box 1
    "dsm1eq": "3⁄8 is more than 1⁄8",                     // g4-subtract-from-a-mixed-number-breaking-the-whole:youdo-7 box 1
    "p0ntin": "cuboid",                                   // g1-sort-3d-shapes:ido-1 box 1
    "11crd7p": "square-based pyramid",                    // g1-sort-3d-shapes:wedo-1 box 1
    "1o8nkra": "cube",                                    // g1-sort-3d-shapes:youdo-4 box 1
    "xnjf22": "more",                                     // g1-count-vertices-on-3d-shapes:youdo-4 box 1
    "xufma4": "fewer",                                    // g1-count-vertices-on-3d-shapes:youdo-5 box 1
    "1i857xo": "fewer",                                   // g1-count-vertices-on-3d-shapes:exit-1 box 1
    "8b0e60": "12",                                       // k-order-numbers-to-20:youdo-7 box 1
    "1u3art8": "4",                                       // pk-doubles-to-10-find-a-double:wedo-0 box 1
    "atouj2": "2",                                        // g3-convert-improper-fractions-to-mixed-numbers:wedo-0 box 1
    "lnk4r2": "2",                                        // g3-convert-improper-fractions-to-mixed-numbers:wedo-0 box 2
    "107qwpv": "different",                               // g3-equivalent-fraction-families:wedo-3 box 1
    "1uc725o": "2",                                       // g2-tell-the-time-to-5-minutes:youdo-3 box 1
    "tew3kg": "10",                                       // g2-tell-the-time-to-5-minutes:youdo-7 box 1
    "uvhv5d": "same",                                     // g3-equivalent-fractions-on-a-number-line:wedo-3 box 1
    "1lwl500": "they are at different points",            // g3-equivalent-fractions-on-a-number-line:exit-1 box 1
    "2xmrfh": "5",                                        // g1-multiplication-sentences:youdo-7 box 1
    "pswre6": "a riyal is worth more than a dirham",      // g1-compare-amounts-of-money:wedo-2 box 1
    "1ap3lme": "A is 20 dh, B is 35 dh",                  // g1-compare-amounts-of-money:youdo-7 box 1
    "tm0sbi": "both are QR 20",                           // g1-count-money-pounds-notes-and-coins-us-dollars-cents:wedo-3 box 1
    "jeqqlr": "3x",                                       // g5-form-equations:wedo-2 box 1
    "1x1sn90": "3",                                       // g5-form-equations:youdo-7 box 1
    "1pzi09c": "13",                                      // k-estimate-on-a-number-line-to-20:wedo-2 box 1
    "1snasxj": "18",                                      // k-estimate-on-a-number-line-to-20:youdo-3 box 1
    "1o9nnj7": "I",                                       // g3-roman-numerals:youdo-7 box 1
    "1tngj2s": "4 coins of 25 dh make QR 1",              // g1-count-money-notes-and-coins-us-dollars-cents:wedo-3 box 2
    "7jeiny": "2,700",                                    // g4-estimate-area:ido-2 box 1
    "1i1z8jq": "GH",                                      // g4-points-lines-line-segments-and-rays:youdo-3 box 1
    "12ifvdb": "PQ",                                      // g4-points-lines-line-segments-and-rays:ido-1 box 1
    "16r6j6u": "thousands",                               // g5-read-and-write-numbers-to-10000000:youdo-9 box 1
    "1ph2ity": "isosceles",                               // g3-triangles:wedo-1 box 1
    "1s2fz8b": "equilateral",                             // g3-triangles:wedo-0 box 1
    "18144p9": "C",                                       // g3-triangles:youdo-4 box 1
    "1ugoc9k": "2 squares are missing",                   // g3-count-squares:wedo-3 box 1
    "1rgaspt": "the squares in B are bigger",             // g3-count-squares:youdo-6 box 1
    "oic81p": "600,000",                                  // g4-number-line-to-1000000:wedo-3 box 1
    "5ro55t": "sandwich",                                 // pk-identify-a-set:pre-0 box 1
    "y7sk1s": "6",                                        // g1-count-faces-on-3d-shapes:youdo-0 box 1
    "c2asfa": "6",                                        // g1-count-faces-on-3d-shapes:youdo-1 box 1
    "18zg99g": "4",                                       // g1-count-faces-on-3d-shapes:youdo-2 box 1
    "is2tx": "rectangular prism",                         // g1-count-faces-on-3d-shapes:youdo-3 box 1
    "1wmv3o2": "A has 30 dh and B has 35 dh",             // g1-count-money-pence-us-dollars-cents:wedo-3 box 1
    "8bzne9": "its value is more",                        // g1-count-money-pence-us-dollars-cents:exit-1 box 1
    "k6c37l": "fourth",                                   // g1-recognise-a-quarter:ido-0 box 1
    "1p3yomd": "rhombus",                                 // g3-quadrilaterals:youdo-5 box 1
    "1gro2ta": "3",                                       // g2-add-fractions:exit-1 box 1
    "1y8ptji": "5",                                       // g2-add-fractions:exit-1 box 2
    "1j0vj8v": "C",                                       // g4-regular-and-irregular-polygons:youdo-3 box 1
    "rvkzgb": "octagon",                                  // g3-polygons:wedo-0 box 1
    "d4bxgo": "4,632",                                    // g4-add-whole-numbers-with-more-than-four-digits:wedo-2 box 1
    "1i9lvs1": "<",                                       // g3-build-a-line-plot-from-inch-measurements:warm-1 box 1
    "17sft7v": "2",                                       // g2-reasoning-about-multiplication:wedo-3 box 1
    "14t1ejn": "Thursday",                                // k-months-of-the-year:pre-1 box 1
    "z973xr": "rhombus",                                  // g5-angles-in-quadrilaterals:youdo-7 box 1
    "1b3tcae": "6 r 1",                                   // g4-multi-step-word-problems-divide-and-interpret-the-remainder:youdo-2 box 1
    "1ordhmd": "<",                                       // g1-compare-volume-and-capacity:wedo-1 box 1
    "2lxetm": "<",                                        // g2-compare-angles:exit-1 box 1
    "2fzdqw": "4",                                        // g4-multi-step-addition-and-subtraction-problems:warm-1 box 1
    "1wdphnj": "4 × 3 = 12",                              // g4-area-of-rectangles:wedo-3 box 1
    "1ql1ge": "2,000",                                    // g4-estimate-capacity:warm-2 box 1
    "k51tdn": "1,000",                                    // g4-estimate-capacity:pre-0 box 1
    "1d4czpi": "fourth",                                  // g2-understand-the-denominators-of-unit-fractions:youdo-7 box 1
    "hpbl56": "2",                                        // g4-efficient-division:youdo-7 box 1
    "1dlukes": "3",                                       // g4-compare-and-order-numbers-to-100000:youdo-6 box 1
    "18vxr36": "50 + 25 + 25 = 100 dh",                   // g1-make-a-pound:wedo-3 box 1
    "tv0mhy": "<",                                        // g3-order-decimals:youdo-1 box 2
    "1rvfma1": "0, 1, 2, 3 or 4",                         // g5-round-any-integer:youdo-6 box 1
    "1s6ng9e": "42",                                      // g5-solve-problems-with-division:youdo-5 box 1
    "a7816t": "32",                                       // g5-solve-problems-with-division:exit-1 box 1
    "2y9koy": "small",                                    // g1-measure-in-litres:wedo-2 box 1
    "1sh054w": "3",                                       // g1-mixed-addition-and-subtraction:warm-1 box 1
    "1ymdcpn": "+",                                       // g1-mixed-addition-and-subtraction:youdo-6 box 1
    "xagil5": "40 and 90",                                // g2-multiples-of-5-and-10:youdo-3 box 1
    "ujiphw": "4",                                        // g1-doubling-and-halving:warm-3 box 1
    "rllxda": "−3",                                       // g4-count-through-zero-in-multiples:youdo-4 box 1
    "16ocmz": "8",                                        // g5-area-of-a-triangle-counting-squares:ido-0 box 1
    "1hln5ei": "9",                                       // g5-area-of-a-triangle-counting-squares:ido-1 box 1
    "17n8i2y": "18",                                      // g5-area-of-a-triangle-counting-squares:wedo-0 box 1
    "uvr60h": "2",                                        // g5-area-of-a-triangle-counting-squares:wedo-1 box 1
    "12b6dcm": "1",                                       // g2-compare-numbers-to-1000:youdo-8 box 1
    "1ayyeym": "0.9",                                     // g3-tenths-on-a-number-line:pre-0 box 1
    "11i933y": "5,386",                                   // g3-efficient-subtraction:wedo-2 box 2
    "4wpc40": "28",                                       // g3-efficient-subtraction:youdo-2 box 2
    "1oqdaq0": "6",                                       // g1-draw-2d-shapes:warm-1 box 1
    "22l0jv": "11",                                       // g2-use-arrays:warm-3 box 1
    "17jc3nt": "30",                                      // g3-interpret-line-graphs:youdo-7 box 1
    "apaw0k": "1",                                        // g5-find-the-area-of-a-rectangle-with-fractional-side-lengths:ido-2 box 1
    "keklns": "100",                                      // g3-measure-in-kilometres-and-metres:pre-0 box 1
    "2kipr5": "1 inch ≈ 2.5 cm",                          // g5-imperial-measures:wedo-3 box 1
    "1gqnj2i": "3",                                       // g1-draw-pictograms-2-5-and-10:warm-2 box 1
    "g5svnk": "the 4 cm and 3 cm sides meet at the right angle",// g5-area-of-a-right-angled-triangle:ido-2 box 1
    "192qz6f": "10 + 10 = 20 minutes",                    // g2-hours-and-minutes-use-start-and-end-times:youdo-7 box 1
    "1n5m382": "23",                                      // g5-introduction-to-long-division:youdo-7 box 1
    "78u1rm": "3",                                        // g5-factors:pre-1 box 1
    "tu9v48": "4",                                        // g5-factors:pre-1 box 2
    "1mlkqi0": "multiply",                                // g5-ratio-problems:youdo-7 box 1
    "z8dm8z": "same",                                     // g5-similar-shapes:youdo-7 box 1
    "16n1as3": "square-based pyramid",                    // g4-3d-shapes:ido-2 box 3
    "1lh25qi": "A",                                       // g4-multiply-a-4-digit-number-by-a-2-digit-number:youdo-6 box 1
    "1193gz9": "65",                                      // g4-solve-problems-with-multiplication-and-division:wedo-3 box 1
    "1ga1f02": "8 r 1",                                   // g4-solve-problems-with-multiplication-and-division:wedo-3 box 2
    "zxymvz": "the dot is at 160°, not 20°",              // g4-draw-lines-and-angles-accurately:youdo-5 box 1
    "atp5pb": "the path ends at the house",               // g1-describe-movement-and-turns:youdo-7 box 1
    "1agorg2": "the distance around",                     // g3-calculate-the-perimeter-of-rectilinear-shapes:pre-1 box 1
    "dxw4n6": "both half turns face the opposite way",    // g1-describe-turns:wedo-3 box 1
  };
  // the box holds only its own answer, never the sentence said after it: "3. “There are 4 here...”" is 3, "<: the tens are the same"
  // is <, and "No: the winner has the fewest seconds" after "I know because" is the reason
  function inBox(v, P, i) {
    const t = String(v == null ? '' : v).trim(), own = BOX_SAYS[boxKey(P, i, t)]; if (own) return own;
    const at = [...String(P || '').matchAll(/□/g)][i], pre = at ? P.slice(0, at.index) : '';
    const say = /^(\d[\d,]*(?:\.\d+)?)\.\s+[“"]/.exec(t) || /^([<>=])\s*[:.]\s+\S/.exec(t); if (say && at) return say[1];
    if (/\bbecause\s*$/i.test(pre)) return t.replace(/^(?:Yes|No)\s*[:.,]\s+(?=\S)/i, '');
    return v;
  }
  function keyVal(data, i) {
    const b = (data.src.example ? [] : data.it.boxes || [])[i], m = data.model;
    if (m.kind === 'cmp' && i === 0) return m.ans;      // the sign (a slide may key the box with a number)
    if (m.kind === 'round' && !(b && b.an)) {           // rounding: each number's answer; "between □ and □" are its two ends
      if (m.items.length > 1) return m.items[i] ? m.items[i].ansS : '';
      const x = m.items[0], P = String(data.src.prompt || ''), at = [...P.matchAll(/□/g)][i], pre = at ? P.slice(0, at.index) : '';
      if (/between\s*$/i.test(pre)) return x.loS;
      if (/between\s*□\s*and\s*$/i.test(pre)) return x.hiS;
      return x.ansS;
    }
    // one box whose key on the page is another number than the written answer and is not said in its last step ("The mean is 8", keyed 3)
    if (b && b.an && data.src.from === 'write' && data.it.boxes.length === 1) { const wa = nums(ansCore(data.src.answer)), k = nums(b.an), l = nums(String((data.src.steps[data.src.steps.length - 1] || {}).text || ''));
      const say = /\bis (\d[\d,]*(?:\.\d+)?)\.?$/.exec(String((data.src.steps[data.src.steps.length - 1] || {}).text || '').trim());
      if (say && wa.length === 1 && k.length === 1 && /^\s*\d[\d,.]*\s*$/.test(b.an) && near(wa[0], nums(say[1])[0]) && !near(k[0], wa[0]) && !nums(data.src.answer).some(x => near(x, k[0])) && /\bis\s*□\s*\.?\s*$/.test(data.src.prompt || '')) return say[1]; }
    if (b && b.an) return b.an;
    if (m.kind === 'seq' && m.blanks[i] != null) return fmt(m.vals[m.blanks[i]]);
    const key = data.src.barAns || data.src.answer, one = /^((?:\d+\s+)?\d+\s*\u2044\s*\d+)[.;,]\s+[A-Z]/.exec(clean(key || '').trim());
    const a = one ? one[1] : ansCore(key).replace(/^(\d[\d,]*(?:\.\d+)?)\.\s+[A-Z\d][\s\S]*\u2044[\s\S]*[a-z]{3}[\s\S]*$/, '$1');   // "3\u204410. There are 10 flowers.": the fraction; "9. 3\u20445 is more than half": the 9
    if (data.src.barAns && (data.it.boxes || []).length === 1) {
      const P = String(data.src.prompt || ''), sg = /^\s*(?:\d+ )?\d+\u2044\d+\s*([<>=])\s*(?:\d+ )?\d+\u2044\d+\s*$/.exec(clean(key).replace(/^=\s*/, ''));
      if (sg && /\u2044\s*\d+\s*□\s*\d+\s*\u2044/.test(P)) return sg[1];                // 1\u20443 □ 1\u20445, keyed 1\u20443 > 1\u20445: the sign
      const fs = clean(key).match(/\d+\u2044\d+/g) || [];                              // a fraction with a line or its numerator over the box: the denominator
      if (fs.length === 1 && /fraction[^□]*(?:_{2,}|\d)\s+□\s*$/i.test(P)) return fs[0].split('\u2044')[1];
    }
    // a box in a fraction (1/3 = □/6): its part of the answer 2/6 (the numerator 2), never all of it
    const fa = /^\s*(\d+)\s*\u2044\s*(\d+)\s*$/.exec(a), bm = [...String(data.src.prompt || '').matchAll(/□/g)][i];
    if (fa && bm && ((data.src.prompt || '').match(/□\s*\u2044|(?<!□\s*)\u2044\s*□/g) || []).length < 2) { const P = data.src.prompt, bf = P.slice(0, bm.index), af = P.slice(bm.index + 1);
      if (/^\s*\u2044/.test(af) && !/\u2044\s*$/.test(bf)) return fa[1];
      if (/\u2044\s*$/.test(bf) && !/^\s*\u2044/.test(af)) return fa[2];
      const pt = /^\s*(halves|thirds|fourths|quarters|fifths|sixths|eighths|tenths|hundredths|thousandths)\b/i.exec(af);      // 2\u20445 = □ tenths, keyed 4\u204410: the 4
      if (pt && { halves: 2, thirds: 3, fourths: 4, quarters: 4, fifths: 5, sixths: 6, eighths: 8, tenths: 10, hundredths: 100, thousandths: 1000 }[pt[1].toLowerCase()] === +fa[2]) return fa[1]; }
    // two or more fractions, two boxes each (□⁄□ and □⁄□ keyed "1⁄10. 1⁄27.")
    const fs = [...String(a).matchAll(/(\d+)\s*\u2044\s*(\d+)/g)].flatMap(m => [m[1], m[2]]); if (fs.length > 2 && fs.length === (data.it.boxes || []).length && (String(data.src.prompt || '').match(/□\s*\u2044\s*□/g) || []).length * 2 === fs.length) return fs[i];
    // one answer per box ("□ × □ = □" keyed "4, 3, 12"): box i gets its own part, never the whole list
    const nb = (String(data.src.prompt || '').match(/□/g) || []).length, parts = String(a).split(/\s*[,;]\s+/);
    if (nb > 1 && parts.length === nb && !(/\u2044/.test(a) && /:/.test(a))) return parts[i];
    // one answer per box, listed with · ("50 · 26 · 38 + 12 > 38 − 12"): box i gets part i (a sign box: its sign)
    const nbx = (data.it.boxes || []).length, seg = clean(key || '').replace(/^answer:\s*/i, '').split(/\s+·\s+/);
    // (only when every part is a number or a comparison, so a word answer never fills a box)
    const sgn = (s, k) => { const b2 = [...String(data.src.prompt || '').matchAll(/□/g)][k], af = b2 ? String(data.src.prompt).slice(b2.index + 1) : '';
      return /[<>]/.test(s) && !/^\s*=/.test(af) ? /[<>]/.exec(s)[0] : ''; };
    if (nbx > 1 && seg.length === nbx && seg.every((s, k) => sgn(s, k) || /^[\d,.]+$/.test(ansCore(s)))) return sgn(seg[i], i) || ansCore(seg[i]);
    // several boxes, each after its own sum ("12 ÷ 3 = □", "300 = □"): what the written last step says that same sum equals
    // ("So 525 ÷ 5 = 100 + 5 = 105" gives 105); the whole left side must match, never only the number before the =
    if (nbx > 1 && data.src.from === 'write' && bm) { const v = saidEq(String(data.src.prompt).slice(0, bm.index), String((data.src.steps[data.src.steps.length - 1] || {}).text || '')); if (v) return v; }
    if (Math.max(nbx, nb) > 1 && !data.src.example) { const v = saidSum(String(data.src.prompt || ''), i, data.src.steps || []); if (v) return v; }
    // several boxes and nothing on the page that says which part goes where: only an answer with one part per box fills them
    // ("VII · XII · XXIII", "XL = 40 · VI = 6 · XLVI = 46"), else they stay empty. Never the whole key in box 1, never the
    // next number of the key in a box it does not belong to ("36. 1.2 × 0.3 = 0.36" put 0.3 in box 3)
    if (nbx > 1 && !data.src.example) return oneEach(key, nbx, i, data.src.prompt);
    if (i === 0 && !(/\u2044/.test(a) && (data.it.boxes || []).length > 1)) return a;   // a mixed number over its boxes (□ □⁄□): 3, 3, 4
    const ns = nums(a); return ns[i] != null ? fmt(ns[i]) : '';
  }
  function oneEach(answer, n, i, prompt) {
    if (/_{2,}/.test(prompt || '')) {                                                   // a writing line takes one part of the key too: "8 × 8 = ___  × 8 = □", key "64; 512"
      const at = String(prompt).match(/_{2,}|□/g), seg = clean(answer || '').replace(/^answer:\s*/i, '').trim().replace(/\.$/, '').split(/;\s+/), k = at.map((x, j) => x === '□' ? j : -1).filter(j => j >= 0)[i];
      return !seg.every(x => /^\d[\d,.]*$/.test(x)) ? '' : seg.length === n ? seg[i] || '' : seg.length === at.length ? seg[k] || '' : ''; }
    const t = clean(answer || '').replace(/^answer:\s*/i, '').trim().replace(/\.$/, ''), ok = v => /^[\u2212-]?[\d,.]*\d$|^(?:\d+ )?\d+\u2044\d+$|^[IVXLCDM]+$|^[<>=]$/.test(v);
    const F = '(?:\\d+ )?\\d+\\s*\\u2044\\s*\\d+', P = String(prompt || ''), inFr = /□\s*\u2044|\u2044\s*□/.test(P);
    if (/\u2044/.test(t)) {                                                              // fractions in the key: over the boxes of □\u2044□, or one for each box
      const kind = z => (z.match(new RegExp('□\\s+□\\s*\\u2044\\s*□|□\\s*\\u2044\\s*□|□|' + F + '|\\d[\\d,]*(?:\\.\\d+)?', 'g')) || []), low = z => z.replace(/\([^)]*\)/g, ' ');
      const want = kind(P).filter(z => /□/.test(z)), first = low(t).split(/\.\s+(?=[A-Z])/)[0];
      for (const w of [low(t), first]) {
        const got = kind(w); if (got.length !== want.length || /[<>:]/.test(w)) continue;
        if (inFr ? got.every((g, k) => /\u2044/.test(g) === /\u2044/.test(want[k]) && /\d \d/.test(g) === /□\s+□/.test(want[k])) : !/=/.test(w)) {
          const out = got.flatMap((g, k) => inFr && /\u2044/.test(want[k]) ? g.split(/\s*\u2044\s*|\s+/) : [g.replace(/\s*\u2044\s*/, '\u2044').replace(/,$/, '')]);
          return out.length === n ? out[i] : '';
        }
      }
    }
    const val = x => { x = x.trim(); if (/=\s*\S/.test(x) && !/[a-z]{4}[^=]*=/i.test(x)) x = x.slice(x.lastIndexOf('=') + 1).trim(); return x.replace(/^QR\s+/, ''); };
    // "18 cm" for a box that has its unit after it ("The perimeter is □ cm"): the 18
    const after = P.split('□').slice(1), unit = (x, k) => { const u = /^([\u2212-]?[\d,.]*\d) ([A-Za-z]+)$/.exec(x); return u && new RegExp('^\\s*' + u[2] + '\\b').test(after[k] || '') ? u[1] : x; };
    for (const sep of [/\s+·\s+/, /[.;]\s+/, /[,;]\s+/]) { const seg = t.split(sep).map(val).map(unit); if (seg.length === n && seg.every(ok)) return seg[i]; }
    if (/\u2044/.test(t)) return '';
    // a sentence with one number per box: "2 ÷ 3. 4 ÷ 7. 3\u20445", "Between 50 and 60. About 58 (57, 58 or 59)". Not a fraction
    // whose bar was lost ("610" for 6 tenths), a place value in words ("4 hundredths") or an expression ("2x and x + 2")
    const w = t.replace(/\([^)]*\)/g, ' '), ns = w.match(/\d[\d,]*(?:\.\d+)?/g) || [];
    if (ns.length !== n || /[=<>:]|\d[nxyab]\b|\b[nxy]\b|\d (?:ones?|tens?|hundreds?|thousands?|tenths?|hundredths?|thousandths?)\b/.test(w) || /\u2044/.test(prompt || '') && !/\u2044/.test(w)) return '';
    return ns[i].replace(/,$/, '');
  }
  // steps-write "ask": the problem line of the Steps written out by hand, when the card's own words, choices and boxes do not
  // read well as one line. {Yes|*No} the choices (* the right one, ringed on the last step), [12] an answer box and what goes
  // in it on the last step, // a new line, 3/4 a fraction. "Is it 1 fourth? {Yes|*No} // The parts are not [equal]."
  function askLine(t, given) {
    let bi = 0; const word = x => stackFr(noteHTML(x.replace(/(\d)\/(?=\d)/g, '$1\u2044'), given, [], false));
    return `<span class="ps-qt ps-ask">${t.split(/\s*\/\/\s*/).map(l => `<span class="ps-askl">${l.split(/(\{[^}]*\}|\[[^\]]*\])/).map(x =>
      x[0] === '{' ? `<span class="ps-chs">${x.slice(1, -1).split('|').map(c => `<span class="ps-ch"${c[0] === '*' ? ' data-on="1"' : ''}>${stackFr(esc(c.replace(/^\*/, '').replace(/(\d)\/(?=\d)/g, '$1\u2044')))}</span>`).join('')}</span>`
        : x[0] === '[' ? `<span class="jbox ps-abox" data-i="${bi++}" data-v="${esc(x.slice(1, -1).replace(/(\d)\/(?=\d)/g, '$1\u2044'))}"><span class="jd"><span class="kd"></span></span></span>`
          : word(x)).join('')}</span>`).join('')}</span>`;
  }
  function ansBox(b, i, data) {
    const v = ansVal(data, i);
    if (b && b.html) {
      const t = document.createElement('span'); t.innerHTML = b.html; const j = t.firstElementChild;
      j.classList.add('ps-abox'); j.dataset.i = i; j.removeAttribute('data-an'); j.removeAttribute('style');
      j.querySelectorAll('.kd').forEach(k => { k.textContent = ''; k.className = 'kd'; });
      j.querySelectorAll('.js.ans, .jp.ans').forEach(k => { k.classList.remove('ans'); k.classList.add('ps-sep'); });   // the answer's comma / point: shown when filled
      j.dataset.v = v; return j.outerHTML;
    }
    const n = Math.max(1, Math.min(6, String(v).replace(/[^0-9]/g, '').length || 1));
    return `<span class="jbox ps-abox" data-i="${i}" data-v="${esc(v)}">${'<span class="jd"><span class="kd"></span></span>'.repeat(n)}</span>`;
  }
  // which step fills box i (a scripted step names it; else the last step)
  function fillBoxes(st, k) {
    const steps = st.data.src.steps, M = steps.length;
    (st.boxes || []).forEach((b, i) => {
      let at = M - 1; steps.forEach((s, q) => { if (s.fill && s.fill.includes(i) && q < at) at = q; });
      const want = k >= at, has = b.el.classList.contains('ps-filled');
      if (want && !has) {
        const v = String(b.el.dataset.v || ''), d = v.replace(/[^0-9]/g, ''), cells = [...b.el.querySelectorAll(':scope > .jd')];
        cells.forEach(c => { if (!c.querySelector('.kd')) c.insertAdjacentHTML('beforeend', '<span class="kd"></span>'); });   // a digit cell written with no digit inside
        if (d && d.length === cells.length && !/[^0-9,.\s]/.test(v) && !/\d,?\s+\d/.test(v) && !(/[.]/.test(v) && !b.el.querySelector('.ps-sep'))) cells.forEach((c, q) => { c.querySelector('.kd').textContent = d[q]; });      // never a list: 25, 25 read 2525 in its 4 cells (Audit 3.0)
        else if (!v && st.boxes.length > 1) { b.el.classList.add('ps-filled'); return; }      // which part goes here is not known: it stays empty
        else b.el.innerHTML = `<span class="jd ps-wide"><span class="kd">${stackFr(esc(v || '✓'))}</span></span>`;
        b.el.querySelectorAll('.ps-sep').forEach(x => x.classList.add('on'));
        b.el.classList.add('ps-filled');
      } else if (!want && has) { b.el.innerHTML = b.empty; b.el.classList.remove('ps-filled'); }
      b.el.classList.toggle('ps-fill-now', want && at === k);
    });
    if (st.cs && st.cs.rights.length) { (st.box || document).querySelectorAll('.ps-q .ps-ch').forEach(c => c.classList.toggle('ps-ch-on', st.cs.rights.includes(+c.dataset.i) && k >= M - 1)); }
    st.box.querySelectorAll('.ps-qt .ps-ch[data-on]').forEach(c => { const at = steps.findIndex(x => x.text === `Circle ${c.textContent}.`); c.classList.toggle('ps-ch-on', k >= (at < 0 ? M - 1 : at)); });   // "Circle 4." as a step of its own: ringed right there
    // the given numbers the step uses light up in the problem line too
    const s = steps[k] || {}, lit = s.lit ? s.lit : nums(s.text + ' ' + (s.change || ''));
    st.box.querySelectorAll('.ps-q .ps-r-given').forEach(e => { const v = +e.textContent.replace(/,/g, ''); e.classList.toggle('ps-lit', lit.some(x => near(x, v))); });
  }
  // the pop-up leaves the toolbar at the bottom free (the pens, Magic color, Clear work over the steps), and the classic
  // top bar (it sits above the pop-up)
  function placePop(st) {
    if (!st || !st.pop) return;
    if (st.short && shortPlace(st)) return;
    let bot = 0, top = 0;
    // a bar in the lower half counts even when it does not touch the screen's bottom (the sequence timeline, seqbar.js, sits under it)
    ['#apbar', '#sbar', '#bar', '#lyBot', '#seqbar', '#navbar'].forEach(sel => { const e = document.querySelector(sel); if (!e) return; const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return;
      const r = e.getBoundingClientRect(); if (r.width < 200 || r.height < 20) return;
      if (sel === '#navbar') { if (r.top <= 2 && r.bottom < innerHeight / 3) top = Math.max(top, r.bottom); }
      else if (r.top > innerHeight / 2 && r.top < innerHeight) bot = Math.max(bot, innerHeight - r.top); });
    const b = Math.round(bot) + 'px', t = Math.round(top) + 'px';
    if (st.pop.style.bottom !== b) st.pop.style.bottom = b;
    if (st.pop.style.top !== t) st.pop.style.top = t;
  }

  /* ---------------------------------------------------------------- pen ink on the steps (PROBSTEPS_SPEC "Pen on the steps")
     A canvas over the steps' picture and notes (inside the scrolling part, so the marks scroll with them), above the
     animation. Each step keeps its own ink: Next / Back show that step's marks; the toolbar's Clear and Undo act on the
     step shown now (player.js inkApi.override). The marks stay for the problem for this session (sessionStorage).
     Magic color (magic.js) colors the step's picture; those colors are kept per step too (in memory). */
  const INK_K = 'awsajSteps:ink:' + (L.id || location.pathname);
  const INK = (() => { try { return JSON.parse(sessionStorage.getItem(INK_K) || '{}') || {}; } catch (e) { return {}; } })();
  const saveInk = () => { try { sessionStorage.setItem(INK_K, JSON.stringify(INK)); } catch (e) { } };
  const MGC = {};                                   // Magic color: the step's picture with its colors, per problem and step
  const inkOf = st => (INK[st.it.q] = INK[st.it.q] || {});
  const inkAt = st => st.kn ? 'know' : st.pi >= 0 ? 'p' + st.pi : st.k;   // a Make it / See it step (cpa.js) keeps its own ink too
  // a Make it / See it step (L6, cpa.js): drawn by cpa.js, then this step's ink
  function showPre(st) { window.AwsajCPA.paintPre(st, show); headSync(st); if (st.short) shortLook(st); requestAnimationFrame(() => sizeInk(st)); }
  function showKnow(st) { st.pi = -1; st.ask = null; st.view = 'step'; st.kn = true; window.AwsajCPA.paintKnow(st, show); headSync(st); if (st.short) shortLook(st); requestAnimationFrame(() => sizeInk(st)); }   // Know it, after Write it
  const LW = 1000;                                  // the ink's own width (its height follows the steps' height)
  function bindStepInk(st) {
    const api = P.inkApi; if (!api || !api.bind) return;
    const sc = st.box.querySelector('.ps-scroll'), cv = document.createElement('canvas');
    cv.className = 'ps-ink'; cv.setAttribute('aria-hidden', 'true'); cv._lw = LW; cv._lh = LW;
    sc.appendChild(cv); st.cv = cv;
    const get = () => inkOf(st)[inkAt(st)] || [], set = l => { inkOf(st)[inkAt(st)] = l; }, redraw = () => paintInk(st);
    try { api.bind(cv, get, set, redraw, 0.7, saveInk); } catch (e) { }
    if (api.override) api.override({ get, set, redraw, save: saveInk });
  }
  // Back and Next step always in view (22 Dec: on a laptop screen a long step pushed them past the bottom edge): first the
  // earlier steps give way, then the step's words get smaller, a little at a time, and only on the steps that need it
  function fitNav(st) {
    const box = st && st.box; if (!box || !box.isConnected || !box.classList.contains('ps-new') || box.classList.contains('ps-all')) return;
    const sc = box.querySelector('.ps-scroll'), nx = box.querySelector('.ps-stepnav .ps-next'), note = box.querySelector('.ps-big .ps-note'); if (!sc || !nx || !note) return;
    box.classList.remove('ps-navtight', 'ps-navscroll'); note.style.fontSize = '';
    const over = () => { const n = nx.getBoundingClientRect(); return n.height > 0 && n.bottom > Math.min(sc.getBoundingClientRect().bottom, box.getBoundingClientRect().bottom) + 1; };
    if (!over()) return;
    box.classList.add('ps-navtight');
    const fs = parseFloat(getComputedStyle(note).fontSize) || 0;
    for (let f = 0.94; fs && f > 0.57 && over(); f -= 0.06) note.style.fontSize = (fs * f).toFixed(1) + 'px';
    if (over()) box.classList.add('ps-navscroll');   // the longest steps on the smallest screens: the step scrolls, never cut
  }
  function sizeInk(st) {
    const cv = st && st.cv; if (!cv || !cv.isConnected) return;
    fitNav(st); clearTimeout(st.fnT); st.fnT = setTimeout(() => fitNav(st), 160);   // again once a just-opened window has its size and its Make it line
    const sc = cv.parentElement;
    cv.style.height = '0px';
    const w = sc.clientWidth, h = Math.max(sc.scrollHeight, sc.clientHeight);
    cv.style.width = w + 'px'; cv.style.height = h + 'px';
    cv._lw = LW; cv._lh = Math.max(1, Math.round(LW * h / Math.max(1, w)));
    try { P.inkApi.size(cv); } catch (e) { }
    paintInk(st);
  }
  function paintInk(st) { if (st && st.cv) { try { P.inkApi.paint(st.cv, inkOf(st)[inkAt(st)] || []); } catch (e) { } } }
  // the step being left: its Magic colors are kept (the picture is drawn again for each step)
  function keepColors(st) {
    if (st.shown == null || !st.box) return;
    const wrap = st.box.querySelector('.ps-parts'), mg = (MGC[st.it.q] = MGC[st.it.q] || {});
    if (wrap.querySelector('[data-mg-c], [data-mg="cell"]')) mg[st.shown] = wrap.innerHTML; else delete mg[st.shown];
  }
  // in place: the layer covers the problem (a one-problem slide: below its title bar); buttons 46 px on screen
  function sizeLayer(st) {
    const { it, box } = st, k = stageScale(it.el) || 1;
    box.style.setProperty('--psu', (1 / k).toFixed(4));
    if (it.kind === 'slide') { const bar = it.el.querySelector(':scope > .bar'); box.style.top = (bar ? bar.offsetTop + bar.offsetHeight : 0) + 'px'; }
    // the words' size follows the problem's size (a box is smaller than a slide)
    const w = it.el.offsetWidth; box.style.setProperty('--psf', Math.max(18, Math.min(34, w / 44)).toFixed(1) + 'px');
  }
  // the parts' pictures at step k: [{i, cur, head, svg, tail}]
  // every drawing as big as its area allows (Tim, 5 Dec): its viewBox is cut to what the part draws by its last step (and
  // what this step draws), so the empty room around a small drawing goes and the picture scales up to the area
  function fitPics(st, wrap, now) {
    const pl = st.data.plan, M = pl.M;
    if (!st.fitVB) {
      st.fitVB = {};
      try {
        const fin = picsAt(pl, M - 1, M), tmp = document.createElement('div');
        tmp.style.cssText = 'position:fixed;left:-30000px;top:0;width:1000px;visibility:hidden;pointer-events:none';
        tmp.innerHTML = fin.map(x => `<div data-p="${x.i}">${x.svg}</div>`).join(''); document.body.appendChild(tmp);
        tmp.querySelectorAll('[data-p] > svg').forEach(sv => { const b = sv.getBBox(); if (b.width > 1 && b.height > 1) st.fitVB[sv.parentElement.dataset.p] = [b.x, b.y, b.width, b.height]; });
        tmp.remove();
      } catch (e) { }
    }
    wrap.querySelectorAll('.ps-part').forEach(pt => {
      const sv = pt.querySelector('.ps-vis > svg'), f = st.fitVB[pt.dataset.p]; if (!sv || !f || sv.classList.contains('ps-b10v')) return;
      const vb = sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width) return;
      let b; try { b = sv.getBBox(); } catch (e) { return; }
      const x0 = Math.min(f[0], b.width > 1 ? b.x : f[0]), y0 = Math.min(f[1], b.height > 1 ? b.y : f[1]);
      const x1 = Math.max(f[0] + f[2], b.width > 1 ? b.x + b.width : 0), y1 = Math.max(f[1] + f[3], b.height > 1 ? b.y + b.height : 0);
      const pad = Math.max(x1 - x0, y1 - y0) * 0.025;
      // never wider than the drawing's own box (a short number line keeps its length), never cut into it
      let nx = Math.max(vb.x, x0 - pad), ny = Math.max(vb.y, y0 - pad), nw = Math.min(vb.x + vb.width, x1 + pad) - nx, nh = Math.min(vb.y + vb.height, y1 + pad) - ny;
      // at most 2.2 times bigger than drawn (a word chip does not grow to fill the screen): the box grows round its middle
      const Z = 2.2, k = Math.max(vb.width / Z / nw, vb.height / Z / nh, 1);
      if (k > 1) { const cx = nx + nw / 2, cy = ny + nh / 2; nw = Math.min(vb.width, nw * k); nh = Math.min(vb.height, nh * k);
        nx = Math.max(vb.x, Math.min(vb.x + vb.width - nw, cx - nw / 2)); ny = Math.max(vb.y, Math.min(vb.y + vb.height - nh, cy - nh / 2)); }
      if (nw > 10 && nh > 10 && (nw < vb.width * 0.97 || nh < vb.height * 0.97)) sv.setAttribute('viewBox', `${nx.toFixed(1)} ${ny.toFixed(1)} ${nw.toFixed(1)} ${nh.toFixed(1)}`);
    });
  }
  function picsAt(pl, k, M) {
    const part = partOfStep(pl, k), out = [];
    pl.parts.forEach((p, i) => {
      const first = pl.evs.filter(e => e.part === i && !e.final).reduce((m, e) => Math.min(m, e.step), Infinity);
      if (i > 0 && first > k && i > part) return;
      const stt = Object.assign(partState(pl, i, k), { asking: ASKING }), cur = i === Math.min(part, pl.parts.length - 1) && part < pl.parts.length;
      const col = pl.parts.length > 1 ? C.part[i % 3] : C.given;
      out.push({ i, cur, head: `<div class="ps-part${cur ? ' ps-cur' : ' ps-was'}" data-p="${i}" style="--pc:${col}">` +
        (pl.parts.length > 1 ? `<div class="ps-pt">Part ${i + 1}: ${esc(partTitle(p))}</div>` : '') + `<div class="ps-vis" data-vis="${esc(p.vis || p.kind)}">`,
        svg: drawPart(p, stt, col),
        tail: '</div>' + (pl.parts.length > 1 && i < pl.parts.length - 1 && stt.reached('result') && pl.evs.some(e => e.part === i && e.what === 'result' && e.step <= k) ? `<div class="ps-carry">carry ${fmt(p.ans != null ? (p.end != null ? p.end : p.ans) : p.r)} down</div>` : '') + '</div>' });
    });
    return out;
  }
  // what a step does, short, for its label in the picture: its change ("= 12", "4 tens") or the last number phrase of its words
  const HALF = /\s(?:a|all|an|and|are|as|at|back|between|by|can|do|does|each|equal|fit|fits|for|from|go|goes|has|have|if|in|into|is|it|long|make|makes|means|more|less|must|not|of|on|or|other|over|so|stays?|than|that|the|then|times|to|under|up|was|were|will|with)$/i;
  function calloutOf(s0) {
    const c = clean(s0.change || ''); if (c && c.length <= 28) return c;
    if (/^(?:Read (?:it|the)|Circle \d|Draw an? [^.]*\bbar\b)/.test(s0.text || '')) return '';   // no answer yet: a lone number under the picture says nothing
    const t0 = clean(s0.text || ''), ft = /\bfrom\s+(\d+)\s+to\s+(\d+)\b/i.exec(t0);
    // "Count on in 1s from 6 to 11": the count itself, "6, 7, 8, 9, 10, 11" (Tim 11 Dec: a label that says what the step does)
    if (ft) { const a = +ft[1], b = +ft[2], d = b >= a ? 1 : -1;
      if (/\b(?:in 1s|ones|1 at a time|count (?:on|back))\b/i.test(t0) && Math.abs(b - a) <= 10) { const L = []; for (let v = a; v !== b + d; v += d) L.push(v); return L.join(', '); }
      return `${a} → ${b}`; }
    const t = clean(s0.text || '').replace(/[.!?]+$/, '').replace(/\s*\((?:the )?nearest [^)]*\)/g, ''), eq = /(?:[^.?!:]|(?<=\d)\.(?=\d))*=\s*(?:[^.?!]|(?<=\d)\.(?=\d))+$/.exec(t);
    // a comparison ("So 401 < 426", "So 56 < 65, 71 > 70 and 40 = 40"): the signed sentences, never the last number alone (L5 compare pass, 18 Dec)
    const cmp = t.match(new RegExp(`(?:${NUM})(?:\\s*[<>=]\\s*(?:${NUM}))+`, 'g'));
    if (cmp && cmp.some(x => /[<>]/.test(x))) { const all = cmp.join(' · '); return all.length <= 28 ? all : cmp[cmp.length - 1]; }
    if (eq && eq[0].trim().length <= 28) return eq[0].trim().replace(/^So\s+/, '');
    // its last number with its unit ("5 students"), never half a phrase ("1 for", "2 and", "3 are"); a long step in words only: no label
    const ns = (t.match(new RegExp(`(?:\\d+ )?\\d+\\s*[\\u2044/]\\s*\\d+|(?:${NUM})(?:\\s+[a-z]+)?`, 'gi')) || []).filter(x => !HALF.test(x)); if (ns.length) return ns[ns.length - 1].replace(/\s*\u2044\s*/, '/');   // a fraction whole: 8/10, never 10
    return t.length <= 28 ? t : '';
  }
  // a label in a band added under the drawing (the viewBox grows, nothing moves)
  // the last step beside the card's own picture: the answer, when it is one short thing with no fraction (a label cannot stack one)
  // and the picture does not show it already
  function ownLabel(data, c) {
    const t = ansCore(data.src.answer).split(/\.\s/)[0].replace(/\.$/, '').trim(), last = String((data.src.steps[data.src.steps.length - 1] || {}).text || '');
    if (!t || t.length > 28 || /[\u2044\/]/.test(t + last)) return '';
    const ends = [...last.matchAll(/=\s*(QR\s*)?([^\s=,;]+?)[.,;]?(?=\s|$)(\s*[×÷+−])?/g)];
    if (ends.some(m => m[3]) || new Set(ends.map(m => m[2])).size > 1) return '';   // 2 answers, or an equation as the answer: the words say it
    const d = document.createElement('div'); d.innerHTML = c ? c.svg : '';
    const n = nums(t), tx = [...d.querySelectorAll('text')].map(e => e.textContent.trim());
    return tx.includes('?') && n.length === 1 || tx.some(x => x === t) ? '' : t;
  }
  function callout(svg, lab, role) {
    const m = /viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"/.exec(svg); if (!m) return svg;
    const [x, y, w, h] = m.slice(1).map(Number), sz = Math.max(w, h * 1.6) * 0.034, band = sz * 2.2;
    return svg.replace(m[0], `viewBox="${x} ${y} ${w} ${(h + band).toFixed(1)}"`).replace(/<\/svg>\s*$/, `<g class="ps-callout">${tag(x + w / 2, y + h + band * 0.62, lab, role === 'res' ? 'res' : 'call', sz)}</g></svg>`);
  }
  let GIVEN = [], AREA_R = 0;
  // Ask first, answer on the next tap (Tim, 23 Dec: "it gives the answer one click too early ... highlight the ones, then after
  // show the answer as 13 - change for all problems"). A step that works something out comes up with a ? in place of the result, in
  // the words and in the picture; the next tap shows the result and the rest of its words. "||" in a step's text marks the same
  // pause where there is no sum ("Count the birds. || There are 8."); it is never printed. {text, res, more} or null
  // A step with two sums asks them one after the other ("Ones: 10 - 5 = ?", then "Tens: 9 - 4 = ?"): o.from = where the ask before ended
  const ASKN = '(?:QR |\\$)?(?:\\d+ \\d+[\\u2044/]\\d+|\\d+[\\u2044/]\\d+|(?:\\d{1,3}(?:,\\d{3})+|\\d+)(?:\\.\\d+)?)(?:%|\\u00b0)?', ASKU = '(?: (?!(?:is|are|and|so|make|makes)\\b)[a-zA-Z]+[\\u00b2\\u00b3]?){0,2}', ASKO = '(?:\\s?[+\\u2212\\u00d7\\u00f7]\\s?| - )';
  const ASKB = '(?<![\\d:.,\\u2044/])', ASKE = '(?!\\d|[:.,\\u2044/]\\d)', ASKEQ = new RegExp(`${ASKB}(${ASKN}${ASKU}(?:${ASKO}(?:the (?:exchanged|new|small) )?\\(?${ASKN}\\)?${ASKU})+)\\s*=\\s*(${ASKN}(?: r \\d+)?)${ASKE}(?!${ASKU}${ASKO})`, 'g');
  const ASKPH = new RegExp(`${ASKB}((?:half of|double) ${ASKN}${ASKU}|${ASKN} of ${ASKN}${ASKU}|${ASKN}${ASKU} (?:and|take away) ${ASKN}(?: more)?${ASKU}|${ASKN}${ASKU} (?:more|less) than ${ASKN}|${ASKN} groups of ${ASKN}(?: and ${ASKN} more)?)\\s+(?:is|are|make|makes|=)\\s+(${ASKN})${ASKE}(?!${ASKU}${ASKO}| (?:and|or)\\b)`, 'gi');
  const ASKFR = new RegExp(`${ASKB}(\\d+[\\u2044/]\\d+)\\s*=\\s*(${ASKN})${ASKE}(?!${ASKU}${ASKO})`, 'g'), ASKIS = new RegExp(`(\\b(?:is|are|has|have|gets?|costs?|equals|lands? on)|=)\\s+(${ASKN})${ASKE}(?!${ASKU}${ASKO}| r \\d)`, 'g');
  function askOf(text, o) {
    if (window.AWSAJ_ASK_OFF) return null;   // checks that go one step a click
    o = o || {}; const t0 = String(text || ''), t = t0.replace(/\u00a0/g, ' '), from = o.from || 0;
    if (o.own) return from ? null : { text: o.own, res: null, more: [], at: t.length, own: true };   // a question written for this step (steps-write "asks")
    { const z = from ? null : /^(Multiply the top: \d+ × \d+ = )(\d+)( [a-z]+)\.?$/.exec(t.trim()); if (z) return { text: z[1] + '?' + z[3], res: z[2], more: [], at: z[1].length + z[2].length }; }   // "1 × 6 = 6 fifths": the product is asked, not the 1
    if (o.split) return from ? null : { text: o.split, res: null, more: nums(t.slice(o.split.length)).map(fmt), at: t.length };
    if (/^\s*check\b/i.test(t) || /\b(true|false|wrong|right|correct|mistake|we know)\b/i.test(t)) return null;
    const val = x => String(x).replace(/^(?:QR |\$)/, '').replace(/\u2044/g, '/').replace(/[%\u00b0]$/, ''), said = String(o.said || '').replace(/\u00a0/g, ' ').replace(/\u2044/g, '/'), NV = /\d+ \d+\/\d+|\d+\/\d+|(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?/g, vals = x => String(x || '').replace(/\u2044/g, '/').match(NV) || [], P = vals(o.prompt), A = vals(o.ans).concat(nums(o.ans || '').map(fmt));
    const was = (r, x, any) => new RegExp(`${any ? '' : '(?:=|is|make|makes) (?:QR |\\$)?'}(?<![\\d.,/])${r.replace(/[.\/]/g, '\\$&')}(?!\\d|[.,/]\\d)`).test(x);
    let best = null; const put = a => { if (a && (!best || a.at < best.at)) best = a; };
    for (const re of [ASKEQ, ASKPH, ASKFR, ASKIS]) { re.lastIndex = 0; let m;
      while ((m = re.exec(t))) { const r = val(m[2]), end = m.index + m[0].length, at = end - m[2].length, head = t.slice(0, at);
        if (end <= from) continue;
        if ((head.match(/\(/g) || []).length > (head.match(/\)/g) || []).length) continue;     // working in brackets
        const pre = t.slice(0, m.index), told = o.last && re !== ASKIS && was(r, pre.replace(new RegExp(`${ASKN}${ASKU}(?:${ASKO}\\(?${ASKN}\\)?${ASKU})+\\s*=`, 'g'), '='), true);   // "So Ali plants 32 seeds. 8 x 4 = 32.": asked where it is first said
        if (told && !was(r, said, true) && !P.includes(r) && end > from) { const f = new RegExp(`(?<![\\d.,/])${r.replace(/[.\/]/g, '\\$&')}(?!\\d|[.,/]\\d)`).exec(pre.replace(/\u2044/g, '/')), un = f && /^ (?!(?:r|more|times|of|in|for|with|on|and|or|out|is|are|as|to|by|than)\b)[a-z]+\b/i.exec(t.slice(f.index + r.length));
          if (f && f.index >= from) { put({ text: t.slice(0, f.index) + '?' + (un ? un[0] : ''), res: r, more: vals(t.slice(f.index + r.length, m.index)).filter(x => x !== r), at: end }); break; } }
        if (re === ASKIS ? !o.last || /[<>]/.test(t) || !A.includes(r) || P.includes(r) || was(r, said + ' ' + head, true) : re === ASKPH && P.includes(r) && !A.includes(r) || told ? true : o.last || re === ASKFR ? was(r, said) : (said + ' ' + head.slice(0, m.index)).includes(m[0].replace(/\u2044/g, '/'))) continue;   // worked out before; "So the total is 76": only an answer nobody has said yet
        if (re === ASKFR && (P.includes(r) || was(r, said + ' ' + head.slice(0, m.index), true))) continue;
        const ops = vals(m[1]), place = /\b(?:ones|tens|hundreds|thousands|tenths|hundredths|thousandths):\s*$/i.test(t.slice(0, m.index));   // "Tens: 2 + 3 = 5": digits, not the problem's own numbers
        if (re === ASKEQ && !place && (P.includes(r) || (o.last && !A.includes(r) && ops.some(x => /\//.test(x) && A.includes(x)))) && !ops.every(x => P.includes(x))) {   // "8 + 7 = 15" for "8 + ? = 15": the part is what is found
          const z = ops.findIndex(x => A.includes(x) && !P.includes(x)); if (z >= 0 && was(ops[z], (said + ' ' + t.slice(0, m.index)).replace(/\u2044/g, '/').replace(/(\d) (\d+\/\d+)/g, (y, w, f) => f === ops[z] ? w : y), true)) continue;
          if (z >= 0) {
          let q = 0; for (const y of t.slice(m.index, at).replace(/\u2044/g, '/').matchAll(NV)) if (q++ === z) { const i = m.index + y.index; put({ text: t.slice(0, i) + '?' + t.slice(i + y[0].length, end) + '.', res: ops[z], more: [], at: end }); break; }
          break; } }
        else if (re === ASKEQ && !place && o.known && P.includes(r)) continue;
        const rest = t.slice(end), u = new RegExp('^' + ASKU + '(?=[.,;:]|$)').exec(rest) || (re === ASKIS && /^ (?!(?:r|more|times|of|in|for|with|on|and|or|out|is|are|as|to|by|than)\b)[a-z]+\b/i.exec(rest)), sg = /[%\u00b0]$/.exec(m[2]);
        put({ text: head + '?' + (sg ? sg[0] : '') + (u ? u[0] : ''), res: r.replace(/ r \d+$/, ''), more: vals((/ r (\d+)$/.exec(m[2]) || ['', ''])[1]).concat(vals(rest).filter(x => x !== r && !vals(head).includes(x))).concat((/^\W*Write (\d)\b/.exec(rest) || []).slice(1)), at: end });
        break;
      } }
    // Make it, See it: "Add the ones: 3 + 4. Write the ones in the answer." says the sum and the picture writes its result: the sum
    // is asked first ("Add the ones: 3 + 4 = ?"); only: true = it asks only where the picture does write it (askMask counts)
    if (!best && o.pre && !from && !/=/.test(t)) { const m = new RegExp(`${ASKB}(\\d[\\d,]*)\\s?([+\\u2212\\u00d7\\u00f7])\\s?(\\d[\\d,]*)((?: \\+ (?:the (?:exchanged|new|small) )?1)?)(?=[.:;]|$)`).exec(t);
      if (m) { const a = +m[1].replace(/,/g, ''), b = +m[3].replace(/,/g, ''), v = (m[2] === '+' ? a + b : m[2] === '\u2212' ? a - b : m[2] === '\u00d7' ? a * b : a / b) + (m[4] ? 1 : 0), at = m.index + m[0].length;
        if (Number.isInteger(v) && v >= 0 && !was(fmt(v), t.slice(0, at), true)) best = { text: t.slice(0, at) + ' = ?', res: fmt(v), more: v > 9 && v < 100 ? [String(v % 10), String(Math.floor(v / 10))] : [], at: t.length, only: true }; } }
    return best;
  }
  // The question comes where the answer is found, not after it (audit 3, 27 Dec): "Count in 4s, 6 times: 4, 8, 12, 16, 20, ?" and then
  // "So 6 × 4 = 24." with no question, because 24 was said already. S: the steps, k: this step. The last step's own ask says what is found
  function askEarly(S, src) {
    const M = S.length, last = S[M - 1] || {}; if (M < 2 || S.some(x => x.own || x.split || x.decide)) return null;
    const flat = x => String(x || '').replace(/ /g, ' ').replace(/⁄/g, '/'), L = askOf(last.text, { said: S.slice(0, M - 1).map(x => x.text).join(' '), prompt: src.prompt, ans: ansCore(src.answer), known: false, last: true });
    if (!L || L.res == null) return null;
    const r = String(L.res), e = r.replace(/[.\/]/g, '\\$&'), re = new RegExp(`(?<![\\d.,/])${e}(?!\\d|[.,/]\\d)`); if (re.test(flat(src.prompt))) return null;
    const past = t => /\bcount\b/i.test(t) ? t.replace(/(?:\d[\d,]*, ){2,}(?=\d)/g, '') : t;   // "Count in 3s to 27: 3, 6, 9, 12 ... 27." goes past the 9: "Count the jumps: ?" still asks for it
    const k = S.findIndex(x => re.test(past(flat(x.text)))); if (k < 0 || k >= M - 1) return null;
    const t = flat(S[k].text), m = new RegExp(`(?:: (?:(?:\\d[\\d,]*(?:[./]\\d+)?, )+(?:and )?)?|(?:^|[ (])(?:\\d[\\d,]*(?:[./]\\d+)?, ){2,}(?:and )?|(?:^|\\. )(?=${e} in each\\b))${e}(?=[.;]|$| (?!left over)[a-z])`).exec(t); if (!m || re.test(t.slice(0, m.index + m[0].length - r.length))) return null;
    if (/\b(?:pick|choose|try|check|look for|start at|first pair)\b[^.]*$/i.test(t.slice(0, m.index + m[0].length - r.length))) return null;   // a number the class chooses, or was given, is not found
    const at = m.index + m[0].length, u = /^ [a-z]+(?: [a-z]+){0,3}(?=[.;,]|$)/.exec(t.slice(at));
    return { k, ask: { text: t.slice(0, at - r.length) + '?' + (u ? u[0] : ''), res: r, more: [], at, early: true } };
  }
  function askAt(S, k, src, from) {
    const E = askEarly(S, src), sk = S[k] || {}; if (E && k === S.length - 1) return null; if (E && k === E.k && !from) return E.ask;
    return askOf(sk.text, { own: sk.own, split: sk.split, said: S.slice(0, k).map(x => x.text).join(' '), prompt: src.prompt, ans: ansCore(src.answer), known: k < S.length - 1, last: k === S.length - 1, from: from || 0 });
  }
  // where a number stands in its drawing (0 to 1 across and down), so that a 1 that was there is told from a new 1 of the same picture
  const textAt = (host, t) => { const v = t.closest('svg'), o = v.ownerSVGElement || v, r = o.getBoundingClientRect(), b = t.getBoundingClientRect(); return [[...host.querySelectorAll('svg')].indexOf(o), (b.x + b.width / 2 - r.x) / (r.width || 1), (b.y + b.height / 2 - r.y) / (r.height || 1)]; };
  const picTexts = host => { const T = [...host.querySelectorAll('svg text')].filter(t => !t.querySelector('text')), L = T.map(t => t.textContent.trim()); L.at_ = T.map(t => textAt(host, t)); return L; };
  // the result in the picture: a number that is new in this step's drawing shows as ?, what is written after it waits
  function askMask(host, ask, before) {
    const was = {}; (before || []).forEach(x => { was[x] = (was[x] || 0) + 1; });
    const has = (s, n) => new RegExp(`(?<![\\d,.\\/])${n.replace(/[.\/]/g, '\\$&')}(?![\\d\\/]|[,.]\\d)`).test(s), put = (t, n, w, eq) => { if (eq && !t.children.length) { const c = t.textContent, i = c.lastIndexOf('=') + 1; if (has(c.slice(i), n)) { t.textContent = c.slice(0, i) + c.slice(i).replace(new RegExp(`(?<![\\d,.\\/])${n.replace(/[.\/]/g, '\\$&')}(?![\\d\\/]|[,.]\\d)`), w); return; } } const f = x => { [...x.childNodes].forEach(c => { if (c.nodeType === 3) c.nodeValue = c.nodeValue.replace(new RegExp(`(?<![\\d,.\\/])${n.replace(/[.\/]/g, '\\$&')}(?![\\d\\/]|[,.]\\d)`), w); else f(c); }); }; f(t); };
    { const ts = [...host.querySelectorAll('svg text')].map(t => t.textContent.trim()).filter(x => /\d/.test(x)), kept = ts.filter(x => was[x]).length; if (ask.res != null && was[ask.res] && kept * 3 <= ts.length) delete was[ask.res]; }   // another picture: 24 there and here are not the same 24
    const stay = new Set(), P0 = (before || []).at_ || [], used = {};   // the same number in the same place was there before
    if (P0.length) [...host.querySelectorAll('svg text')].forEach(t => { const x = t.textContent.trim(); if (!(was[x] > 0)) return; const p = textAt(host, t), j = P0.findIndex((q, i) => !used[i] && before[i] === x && q[0] === p[0] && Math.abs(q[1] - p[1]) < .015 && Math.abs(q[2] - p[2]) < .015); if (j >= 0) { used[j] = 1; was[x]--; stay.add(t); } });
    const fresh = [...host.querySelectorAll('svg text')].filter(t => { if (stay.has(t)) return false; const s = t.textContent.trim(); if (was[s] > 0) { was[s]--; return false; } return /\d/.test(s); }); let n0 = 0;
    if (ask.res != null) { const mine = fresh.filter(t => has(t.textContent, ask.res)), twice = has(ask.text.replace(/\?.*$/, ''), ask.res); (twice ? mine.slice(-1) : ask.res === '1' && mine.length > 2 ? [] : mine).forEach(t => { n0++; put(t, ask.res, '?', /=/.test(t.textContent)); if (/^\W*\?\s*r\s*\d+$/.test(t.textContent.trim())) t.textContent = '?'; }); }
    // a number written one digit in each column (120 in a multiplication grid): its digits show as ? too
    // (or the number a later sum of the same step finds: 25, then 25 + 1 = 26)
    [String(ask.res || '')].concat(ask.res != null ? (ask.more || []).map(String) : []).map(x => x.replace(/,/g, '')).forEach(dg => { if (n0 || !/^\d{2,7}$/.test(dg)) return; const D = [...host.querySelectorAll('svg text')].filter(t => !stay.has(t) && /^\d$/.test(t.textContent.trim())).map(t => { const b = t.getBoundingClientRect(); return { t, v: t.closest('svg'), c: t.textContent.trim(), x: b.x + b.width / 2, y: b.y + b.height / 2, h: b.height }; });
      const runs = D.map(d => { const r = [d]; let gap = 0; if (d.c !== dg[0]) return null; for (let i = 1; i < dg.length; i++) { const a = r[i - 1], z = D.filter(q => q.v === a.v && q.x > a.x + a.h * .3 && Math.abs(q.y - a.y) < a.h * .25).sort((p, q) => p.x - q.x)[0]; if (!z || z.c !== dg[i] || (gap && Math.abs(z.x - a.x - gap) > gap * .25)) return null; gap = z.x - a.x; r.push(z); }
        return D.some(q => q.v === d.v && Math.abs(q.y - d.y) < d.h * .25 && ((q.x < d.x && d.x - q.x < gap * 1.3) || (q.x > r[r.length - 1].x && q.x - r[r.length - 1].x < gap * 1.3))) ? null : r; }).filter(Boolean);
      const run = runs.sort((a, b) => b[0].y - a[0].y)[0]; if (run) { run.forEach(d => { d.t.textContent = '?'; }); n0 += run.length; } });
    const fr = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(ask.res || '');   // a stacked fraction: 3 over 5 shows as ? over 5 (a whole number before it waits)
    if (fr && !n0) { const all = [...host.querySelectorAll('svg text')], c = t => { const b = t.getBoundingClientRect(); return { x: b.x + b.width / 2, y: b.y + b.height / 2, h: b.height, l: b.x, r: b.right }; }, is = (t, s) => t.textContent.trim() === s;
      const top = fresh.filter(t => is(t, fr[2]) && all.some(z => { if (z === t || !is(z, fr[3])) return false; const a = c(t), b = c(z); return Math.abs(a.x - b.x) < a.h * .4 && b.y - a.y > a.h * .6 && b.y - a.y < a.h * 2.2; })).pop();
      if (top) { const a = c(top), w = fr[1] && fresh.find(t => is(t, fr[1]) && Math.abs(c(t).y - a.y) < a.h * 1.6 && a.l - c(t).r > -4 && a.l - c(t).r < a.h); top.textContent = '?'; if (w) w.textContent = ''; n0++; } }
    // the digits of the problem's own numbers stay (509 + 416: its 5 and 1 are not the 1 and 5 of 9 + 6 = 15): only the digits written on top of them wait
    const src = S.open && S.open.data ? String(S.open.data.src.prompt || '') : '', own = {}; if ((ask.more || []).length) { const N0 = [...new Set(nums(src).map(String))].join(' '), kept = [...host.querySelectorAll('svg text')].filter(t => !fresh.includes(t)).map(t => t.textContent.trim()); ask.more.forEach(d => { own[d] = N0.split(d).length - 1 - kept.filter(x => x === String(d)).length; }); fresh.sort((a, b) => a.getBoundingClientRect().y - b.getBoundingClientRect().y); }
    fresh.forEach(t => { const n = (ask.more || []).find(x => t.textContent.trim() === x); if (n != null && own[n]-- > 0) return; if (n != null) { n0++; t.textContent = ask.res == null || ask.only ? '?' : ''; } }); return n0;
  }
  // an answer that takes the place of a ? stays inside its box: the letters get smaller (360 ran over a box drawn for one digit)
  function fitQ(t) { try { const v = t.closest('svg'), b = t.getBBox(), mx = b.x + b.width / 2, my = b.y + b.height / 2; if (t.getAttribute('transform') || !b.width) return;
    const r = [...v.querySelectorAll('rect')].filter(z => z.parentNode === t.parentNode && !z.getAttribute('transform')).map(z => z.getBBox()).filter(z => z.width < 200 && mx > z.x && mx < z.x + z.width && my > z.y && my < z.y + z.height).sort((x, y) => x.width - y.width)[0];
    if (r && b.width > r.width - 8) t.style.fontSize = (parseFloat(getComputedStyle(t).fontSize) * (r.width - 8) / b.width).toFixed(1) + 'px'; } catch (e) { } }
  let ASKEND = false;   // the last step asks: the columns not worked out yet light up, each with a ? (drawColumn)
  let ASKING = false;   // while a column step asks: its digit and its carry are not written yet (drawColumn)
  function show(st, k, first) {
    const { data, box } = st, pl = data.plan, M = pl.M;
    cuStop(st);
    k = Math.max(0, Math.min(M - 1, k)); st.k = k;
    const wasAsk = !!st.ask, S0 = data.src.steps, sk = S0[k] || {};
    const ask = st.ask = first && st.view !== 'all' && !sk.decide && !(MGC[st.it.q] || {})[k] ? askAt(S0, k, data.src, +first === first ? first : 0) : null;
    const kp = ask && (k === M - 1 || ask.own) && k ? k - 1 : k, atEnd = k === M - 1 && !ask;   // the last step, and a question written by hand, ask over the work done so far
    const part = partOfStep(pl, k), ansNums = nums(ansCore(data.src.answer));   // the answer itself, not its working in brackets
    // the pictures: one per part, up to the current part (a later part shows from its first step)
    const wrap = box.querySelector('.ps-parts');
    GIVEN = st.given || [];
    { const pa = box.querySelector('.ps-part.ps-cur .ps-vis') || box.querySelector('.ps-parts'), r = pa ? pa.getBoundingClientRect() : null; if (r && r.width > 50 && r.height > 50) AREA_R = r.width / r.height; }
    ASKING = !!ask && kp === k; ASKEND = !!ask && kp !== k; COLAT = ASKING ? ask.at : ASKEND || (wasAsk && st.shown === k) ? 'end' : null; COLQ = { end: ASKEND, at: COLAT }; let now, prev; try { now = picsAt(pl, kp, M); ASKING = ASKEND = false; COLAT = null; prev = kp > 0 ? picsAt(pl, kp - 1, M) : null; } finally { ASKING = ASKEND = false; COLAT = null; }
    // every step changes the picture (Tim, 5 Dec, night): a step whose drawing is the same as the step before shows what it
    // does in the picture itself (its number or words in a gold label under the drawing)
    if (prev && prev.map(x => x.svg).join('') === now.map(x => x.svg).join('')) {
      const c = now.find(x => x.cur) || now[now.length - 1], s0 = data.src.steps[kp] || {}, lab = ask && kp === k ? (/[=]/.test(ask.text) ? ask.text.replace(/^.*[:.]\s+(?=\S*\d)/, '').replace(/^So\s+/, '') : '') : data.model.own ? (kp === M - 1 ? ownLabel(data, c) : /[=<>]/.test(s0.text || '') ? calloutOf(s0) : '') : calloutOf(s0);
      if (c && lab) c.svg = callout(c.svg, lab, kp === M - 1 && !ask ? 'res' : 'now');
    }
    let h = now.map(x => x.head + x.svg + x.tail).join('');
    if (pl.model.check && part >= pl.parts.length) {
      const c = pl.model.check; h += `<div class="ps-part ps-cur ps-check" data-p="${pl.parts.length}"><div class="ps-pt">Check</div><div class="ps-vis" data-vis="compare">${drawChips({ list: [c.a, c.b], ans: `${fmt(c.a)} ${c.sign} ${fmt(c.b)}` }, { now: [0, 1], done: [], lit: [], final: atEnd })}</div></div>`;
    }
    keepColors(st);
    fillBoxes(st, ask ? k - 1 : k);
    const mg = MGC[st.it.q] || {};
    const prevK = st.shown, Mo = !mg[k] && st.view !== 'all' ? window.AwsajMotion : null, fwd = prevK == null || k > prevK || (wasAsk && k === prevK) || st.moWas !== 'write', moShot = Mo && fwd ? Mo.shot(wrap) : null, moNew = st.moWas !== 'write';   // the motion kit (tk/motion.js)
    if (wrap._mo) wrap._mo.stop();
    st.moWas = 'write'; { const ag = box.querySelector('.mo-again'); if (ag) ag.hidden = true; }
    wrap.innerHTML = mg[k] || h; st.shown = k;
    // the last step: a "?" in the picture (the bar's missing part) shows the answer, bold blue (Tim 11 Dec)
    // (more than one "?" beside written steps: 2 answers or a fraction's 2 parts, so they stay "?", the answer is in the words)
    const manyQ = data.src.from === 'write' && data.model.kind === 'words' && [...box.querySelectorAll('.ps-parts svg text')].filter(t => t.dataset.psQ != null || t.textContent.trim() === '?').length > 1;
    // a table with two or more "?" for different answers (10 × 6 = ?, 10 × 9 = ?): one answer never fills them all
    try { const bar = /^\s*((?:\d+ )?\d+)\u2044(\d+)\s*$/.exec(ansCore(data.src.barAns || '')), qa = manyQ ? null : bar ? bar[1] + '/' + bar[2] : ansNums.length === 1 && !/\u2044/.test(ansCore(data.src.answer)) ? fmt(ansNums[0]) : null, many = new Set((st.boxes || []).map(b => b.el.dataset.v).filter(Boolean)).size > 1;
      box.querySelectorAll('.ps-parts svg text, .ps-cardpic svg text').forEach(t => {
        if (many) { const Q = [...t.closest('svg').querySelectorAll('text')].filter(z => z.dataset.psQ != null || z.textContent.trim() === '?'), z = Q.indexOf(t);
          if (Q.length > 1) {   // as many "?" as boxes: each shows its own answer on the last step; else they stay "?"
            if (z < 0 || Q.length !== st.boxes.length) return;
            if (t.dataset.psQ == null) t.dataset.psQ = t.getAttribute('fill') || '';
            if (atEnd) { t.textContent = st.boxes[z].el.dataset.v; t.setAttribute('fill', C.res); t.setAttribute('font-weight', '800'); fitQ(t); }
            else { t.textContent = '?'; t.style.fontSize = ''; if (t.dataset.psQ) t.setAttribute('fill', t.dataset.psQ); else t.removeAttribute('fill'); }
            return; } }
        if (t.dataset.psQ == null && t.textContent.trim() === '?') t.dataset.psQ = t.getAttribute('fill') || '';
        if (t.dataset.psQ == null) return;
        if (qa && atEnd) { t.textContent = qa; t.setAttribute('fill', C.res); t.setAttribute('font-weight', '800'); fitQ(t); }
        else { t.textContent = '?'; t.style.fontSize = ''; if (t.dataset.psQ) t.setAttribute('fill', t.dataset.psQ); else t.removeAttribute('fill'); } }); } catch (e) { }
    if (!mg[k]) try { partLight(st, wrap, k, M); } catch (e) { }
    if (!mg[k]) fitPics(st, wrap, now);
    // the jumps of this step play: a ball hops along each arc and bounces on landing (Tim, 11 Dec: "on all number line
    // problems and tools"; the shared motion in lessons/player/tk/hop.js), only going forward, one jump after another
    try { if (st.anim) { st.anim.stop(); st.anim = null; }
      if (!Mo && window.AwsajHop && !mg[k] && st.view !== 'all' && (prevK == null || k > prevK)) wrap.querySelectorAll('svg.ps-hops').forEach(sv => {
        const hops = [...sv.querySelectorAll('path.ps-hop.ps-now')].map(p => ({ path: p, head: p.nextElementSibling && p.nextElementSibling.classList.contains('ps-ah') ? p.nextElementSibling : null }));
        if (hops.length) st.anim = window.AwsajHop.play(sv, hops, {}); }); } catch (e) { }
    // what changed since the step before moves into place, jumps hop (tk/motion.js); the count-by list keeps its own motion (cuStart)
    if (Mo && fwd && !wrap.querySelector('svg.ps-arraychk')) requestAnimationFrame(() => { if (st.k === k && !(st.pi >= 0) && !st.kn && wrap.isConnected && st.view !== 'all') Mo.play(wrap, moShot, { text: ask ? (kp === k ? ask.text.replace(/\?.*$/, '') : '') : (data.src.steps[k] || {}).text, still: !!ask && kp !== k, fresh: moNew, again: box.querySelector('.ps-stepnav') }); });
    // the notes: earlier ones muted, this one marked (its numbers in their colors)
    const lines = (t, last) => String(t || '').split(/(?<=[.!?])\s+(?=(?:So\b|[A-Z][a-z]))/).map(x => `<span class="ps-l${last && /^So\b/.test(x) ? ' ps-so' : ''}">${stackFr(noteHTML(x, st.given, ansNums, last, true))}</span>`).join(' ');
    // the Why prompt: a pill on the last step (Tim, 6 Dec: "[Why?] Point to the 2 sixths in 1 third.")
    const whyH = data.src.why ? `<span class="ps-why"><b class="ps-pill">Why?</b> ${stackFr(esc(data.src.why.replace(/^Why\?\s*/, '')))}</span>` : '';
    const all = st.view === 'all';
    box.querySelector('.ps-notes').innerHTML = (data.src.goal ? `<li class="ps-goal">${stackFr(esc(data.src.goal))}</li>` : '') + data.src.steps.slice(0, all ? M : k + 1).map((s, i) => {
      const last = i === M - 1 && !(ask && i === k); let tx = ask && i === k ? ask.text : s.text;
      const so = last ? soLine(data, s.text) : ''; if (so && /[\w%]$/.test(tx || '')) tx += '.';      // "7 × 5% = 35%. So the percent walked is 35%."
      return `<li class="ps-note${i === k ? ' ps-now' : ' ps-was'}${last ? ' ps-last' : ''}" data-step="${i}"><span class="ps-n">${i + 1}</span><span class="ps-w">${lines(tx, last)}${so ? ` <span class="ps-l ps-so">${stackFr(noteHTML(so, st.given, ansNums, true, true))}</span>` : ''}${s.decide && i === k ? decideHTML(st, k, s.decide) : ''}${last && i === k ? whyH : ''}</span>${!(ask && i === k) && s.change && ((last && nums(s.change).some(x => !nums(s.text).some(y => near(x, y)))) || /[=+−×÷<>→]/.test(s.change) || /^[A-Z]/.test(s.change.trim())) ? `<span class="ps-c">${stackFr(noteHTML(s.change, st.given, ansNums, last, true))}</span>` : ''}</li>`;
    }).join('');
    box.querySelectorAll('.ps-decide button').forEach(b => { b.onclick = e => { e.stopPropagation(); (st.choice = st.choice || {})[k] = b.dataset.v; show(st, k); }; });
    box.querySelectorAll('.ps-tab').forEach(t => { const p = +t.dataset.p; t.classList.toggle('ps-on', p === part); t.classList.toggle('ps-done', p < part); t.setAttribute('aria-selected', String(p === part)); });
    box.querySelector('.ps-of').textContent = `${pl.parts.length > 1 ? `Part ${Math.min(part + 1, pl.parts.length)} of ${pl.parts.length} · ` : ''}Step ${k + 1} of ${M}`;
    box.querySelector('.ps-back').disabled = k === 0;
    box.querySelector('.ps-next').disabled = k === M - 1 && st.fromAll;
    box.dataset.step = String(k + 1);
    newLook(st, k, M);
    layoutSide(st);
    sizeInk(st);
    requestAnimationFrame(() => { layoutSide(st); sizeInk(st); into(st); });
    if (!mg[k] && st.view !== 'all' && !st.short && (prevK == null || k > prevK) && wrap.querySelector('svg.ps-arraychk')) requestAnimationFrame(() => { if (st.k === k && !st.cu) cuStart(st); });
    if (st.pre && window.AwsajCPA) window.AwsajCPA.paintWrite(st, show);
    if (ask && kp === k && !wrap.querySelector('.ps-colw')) try { askMask(wrap, ask, st.picTx); } catch (e) { }
    if (!ask) st.picTx = picTexts(wrap);
    headSync(st); if (st.short) shortLook(st);
    const gl = stepGuide(data)[k] || {}, P1 = st.pre && window.AwsajCPA ? st.pre.lines.length : 0;   // the Guide (guide3.js) follows the whole walk: Make it, See it, Write it, Know it
    window.dispatchEvent(new CustomEvent('probsteps:step', { detail: { problem: st.it.q, part: gl.part || part + 1, step: k + 1, total: M, guide: gl,
      stage: 'write', at: P1 + k + 1, of: P1 ? P1 + M + 1 : M, stAt: k + 1, stOf: M, text: sk.text, ask: ask ? ask.text : '', own: !!(ask && ask.own) } }));
  }
  // rounding's "You decide" (M14, mockup D from A step 3): Rest or Up, tapped before the next step shows what happens; the
  // choice is answered (Yes, or Look again) and kept while the steps are open
  function decideHTML(st, k, dc) {
    const ch = (st.choice || {})[k], right = dc.up ? 'up' : 'rest';
    const fb = !ch ? '' : ch === right ? `<span class="ps-dfb ps-dok" role="status">Yes! ${dc.d} is ${dc.up ? '5 or more' : '4 or less'}.</span>` : `<span class="ps-dfb ps-dno" role="status">Look again: ${dc.d} is ${dc.up ? '5 or more' : '4 or less'}. Compare it with 5.</span>`;
    return `<span class="ps-decide" role="group" aria-label="Let it rest or up the score"><button type="button" class="ps-dec ps-rest${ch === 'rest' ? ' ps-on' : ''}" data-v="rest" aria-pressed="${ch === 'rest'}">Let it rest</button><button type="button" class="ps-dec ps-up${ch === 'up' ? ' ps-on' : ''}" data-v="up" aria-pressed="${ch === 'up'}">Up the score</button></span>${fb}`;
  }
  // a wide steps view (Tim, 5 Dec, night: pictures fill the Steps area): the picture left, as big as the room, the notes in
  // a column on the right (they scroll there); a short or narrow view keeps one column that scrolls
  function newLook(st, k, M) {
    const box = st.box, all = st.view === 'all', last = k === M - 1 && !st.ask;
    box.classList.toggle('ps-all', all); box.classList.toggle('ps-atend', last);
    box.querySelector('.ps-allbtn').hidden = !(st.fromAll && !all);
    const now = box.querySelector('.ps-notes .ps-note.ps-now'), big = box.querySelector('.ps-big');
    if (now && !all) { const c = now.cloneNode(true); c.querySelectorAll('.ps-why').forEach(x => x.remove()); c.classList.remove('ps-was'); big.innerHTML = ''; big.appendChild(c); stepTitle(c); bigMath(c);
      // M14's Rest / Up buttons live on the big step only (a clone keeps no click handlers)
      now.querySelectorAll('.ps-decide').forEach(x => x.remove()); c.querySelectorAll('.ps-decide button').forEach(b => { b.onclick = e => { e.stopPropagation(); (st.choice = st.choice || {})[k] = b.dataset.v; show(st, k); }; }); }
    // Step 2 of 3 and a bar beside the step; the earlier steps small and gray above it (a short memory of the work)
    const prog = box.querySelector('.ps-prog'); if (prog) prog.innerHTML = M > 1 ? `<span>Step ${k + 1} of ${M}</span><span class="ps-bar">${Array.from({ length: M }, (_, i) => `<i class="${i <= k ? 'ps-on' : ''}"></i>`).join('')}</span>` : '';
    const prevL = box.querySelector('.ps-prev');
    if (prevL) { const src = st.data.src.steps, from = Math.max(0, k - 3); prevL.innerHTML = all ? '' : src.slice(from, k).map((x, j) => `<li><span class="ps-pn">${from + j + 1}</span> ${stackFr(esc(clean([x.text, /[=+−×÷<>]/.test(x.change || '') ? x.change : ''].filter(Boolean).join(' '))))}</li>`).join(''); }
    const nt = box.querySelector('.ps-stepnav .ps-nt'); if (nt) nt.textContent = last && !st.fromAll ? 'See all steps' : 'Next step';
    if (all) box.querySelectorAll('.ps-note').forEach(n => { n.classList.remove('ps-was', 'ps-now'); n.setAttribute('role', 'button'); n.tabIndex = 0; n.title = 'See this step big'; });
    box.querySelector('.ps-dots').innerHTML = M > 1 ? Array.from({ length: M }, (_, i) => `<i class="${i === k ? 'ps-on' : ''}"></i>`).join('') : '';
    const say = box.querySelector('.ps-say'); if (say) say.hidden = !say.innerHTML.trim() || !(last || all);
    // the echo takes room under the steps: keep the big step in view in the (now shorter) scroll area
    if (say && !say.hidden && !all) { const sc = box.querySelector('.ps-scroll'), bg = box.querySelector('.ps-big');
      if (sc && bg && bg.offsetParent) { const sr = sc.getBoundingClientRect(), br = bg.getBoundingClientRect(), k = stageScale(sc) || 1;
        if (br.bottom > sr.bottom) sc.scrollTop += (br.bottom - sr.bottom) / k + 4; else if (br.top < sr.top) sc.scrollTop -= (sr.top - br.top) / k + 4; } }
  }
  // a step's short name before its colon becomes its title ("Ones: 4." gives ONES over "4."; "A: 2 cm by 8 cm = 16." gives
  // A over the math); a long one stays in the sentence
  function stepTitle(note) {
    const w = note.querySelector('.ps-w'); if (!w) return;
    const tw = document.createTreeWalker(w, NodeFilter.SHOW_TEXT); let n, pre = '';
    while ((n = tw.nextNode())) { const i = n.nodeValue.indexOf(':');
      if (i < 0) { pre += n.nodeValue; if (pre.length > 26) return; continue; }
      const t = (pre + n.nodeValue.slice(0, i)).trim();
      if (!t || t.length > 26 || t.split(/\s+/).length > 4 || /\d.*\d/.test(t) || !/[A-Za-z]/.test(t) || pre) return;
      // a title only when it helps: a word or more ("Ones", "Check"), over a real step (3 or more words, or some math);
      // never one letter, never over a fragment ("COUNT / 7.", "SAME / circle Yes"; quality check, 11 Dec)
      const rest = (n.nodeValue.slice(i + 1) + [...(function* () { let m; while ((m = tw.nextNode())) yield m.nodeValue; })()].join('')).trim();
      if (t.length < 3 || /(?:,|\bthen)$/.test(t) || !(rest.split(/\s+/).filter(x => /[A-Za-z0-9]/.test(x)).length >= 3 || /[=+−×÷<>]/.test(rest))) return;
      if (/^[\d,.\s⁄\/]+\.?$/.test(rest.split(/(?<=[.!?])\s+/)[0]) || /^[a-z]/.test(rest)) return;   // never over a bare number ("23.") or a lowercase fragment (round 3)
      n.nodeValue = n.nodeValue.slice(i + 1).replace(/^\s+/, '');
      w.insertAdjacentHTML('afterbegin', `<span class="ps-st">${esc(t)}</span>`); return; }
  }
  // a slide's own picture split into lettered parts (A and B by a dashed line, compound shapes): the part this step is about
  // lights up in its color while the rest fades; a finished part keeps its color with its answer written inside, so the
  // picture builds the answer (Tim 13 Dec, clarity ideas 2 and 7)
  const PART_FILL = ['#F3E5F5', '#D7F0F1', '#FBE3D2'];
  function partLight(st, wrap, k, M) {
    const sv = wrap.querySelector('svg.ps-ownpic'); if (!sv || sv.dataset.psParts === 'no') return;
    const NS = 'http://www.w3.org/2000/svg';
    if (!st.pl || st.pl.sv !== sv) {
      const labs = [...sv.querySelectorAll('text')].filter(t => /^[A-D]$/.test(t.textContent.trim()));
      // the shape: the one filled polygon / rect / path that holds every letter (a caption box below it does not count)
      const inB = (e, t) => { try { const r = e.getBBox(), x = +t.getAttribute('x'), y = +t.getAttribute('y'); return x > r.x && x < r.x + r.width && y > r.y && y < r.y + r.height + 20; } catch (er) { return false; } };
      const shapes = [...sv.querySelectorAll('polygon, rect, path')].filter(e => !e.classList.contains('ps-plpart') && !e.getAttribute('stroke-dasharray') && e.getAttribute('fill') && e.getAttribute('fill') !== 'none' && labs.every(t => inB(e, t)));
      const dash = [...sv.querySelectorAll('line')].filter(l => l.getAttribute('stroke-dasharray'));
      const fail = () => { sv.dataset.psParts = 'no'; st.pl = null; };
      if (labs.length < 2 || labs.length > 3 || shapes.length !== 1 || dash.length !== labs.length - 1) return fail();
      const L = dash.map(l => ({ x1: +l.getAttribute('x1'), y1: +l.getAttribute('y1'), x2: +l.getAttribute('x2'), y2: +l.getAttribute('y2') }));
      const vert = L.every(l => Math.abs(l.x1 - l.x2) < 1), hor = L.every(l => Math.abs(l.y1 - l.y2) < 1); if (!vert && !hor) return fail();
      const cuts = L.map(l => vert ? l.x1 : l.y1).sort((a, b) => a - b), at = t => vert ? +t.getAttribute('x') : +t.getAttribute('y');
      const band = v => cuts.filter(c => v > c).length;
      const parts = labs.map(t => ({ t, L: t.textContent.trim(), b: band(at(t)) }));
      if (new Set(parts.map(x => x.b)).size !== parts.length) return fail();
      // each part's step ("A: 2 cm by 8 cm = 16.") and its answer (the number after its last =)
      const steps = st.data.src.steps;
      parts.forEach(pt => { pt.i = steps.findIndex(x => new RegExp(`^\\s*${pt.L}\\s*:|\\b(?:part|shape|rectangle|area of)\\s+${pt.L}\\b`).test(String(x.text || '')));
        const m = pt.i >= 0 ? /=\s*([\d,]+(?:\.\d+)?)[^=]*$/.exec(String(steps[pt.i].text || '') + ' ' + String(steps[pt.i].change || '')) : null; pt.v = m ? m[1] : ''; });
      if (parts.some(pt => pt.i < 0)) return fail();
      parts.sort((a, b) => a.b - b.b);
      const vb = (sv.getAttribute('viewBox') || '0 0 1000 1000').split(/[\s,]+/).map(Number), big = 1e5;
      const shape = shapes[0], defs = document.createElementNS(NS, 'defs'), id = 'pl' + Math.random().toString(36).slice(2, 8);
      parts.forEach((pt, j) => { const lo = j ? cuts[j - 1] : -big, hi = j < cuts.length ? cuts[j] : big, cp = document.createElementNS(NS, 'clipPath'); cp.id = `${id}-${j}`;
        const r = document.createElementNS(NS, 'rect'); if (vert) { r.setAttribute('x', lo); r.setAttribute('width', hi - lo); r.setAttribute('y', vb[1] - big); r.setAttribute('height', 2 * big); } else { r.setAttribute('y', lo); r.setAttribute('height', hi - lo); r.setAttribute('x', vb[0] - big); r.setAttribute('width', 2 * big); }
        cp.appendChild(r); defs.appendChild(cp);
        const c = shape.cloneNode(); c.removeAttribute('data-cell'); c.setAttribute('clip-path', `url(#${id}-${j})`); c.classList.add('ps-plpart'); c.dataset.j = j; shape.after(c); pt.el = c; pt.lab0 = pt.t.textContent; pt.fill0 = pt.t.getAttribute('fill'); pt.fs0 = pt.t.getAttribute('font-size'); });
      sv.insertBefore(defs, sv.firstChild);
      st.pl = { parts, sv };
    }
    const P = st.pl; if (!P || P.sv !== sv) return;
    const nowP = P.parts.find(pt => pt.i === k), anyLit = nowP || P.parts.some(pt => pt.i < k);
    P.parts.forEach((pt, j) => { const col = C.part[j % 3], done = pt.i < k, now = pt === nowP;
      if (!anyLit) { pt.el.setAttribute('fill', 'none'); pt.el.setAttribute('stroke', 'none'); pt.t.textContent = pt.lab0; return; }
      pt.el.setAttribute('fill', now || done ? PART_FILL[j % 3] : '#fff'); pt.el.setAttribute('fill-opacity', now || done ? '1' : '.75');
      pt.el.setAttribute('stroke', now || done ? col : 'none'); pt.el.setAttribute('stroke-width', now ? 7 : 5);
      pt.t.setAttribute('fill', now || done ? col : '#9AA4B1');
      if (done && pt.v) { pt.t.textContent = pt.v; pt.t.setAttribute('font-weight', '800'); } else { pt.t.textContent = pt.lab0; }
    });
    // a part's answer keeps its color in the step's math ("16 + 30 = 46": 16 in A's color, 30 in B's)
    requestAnimationFrame(() => { const big = st.box && st.box.querySelector('.ps-big'); if (!big) return;
      P.parts.forEach((pt, j) => { if (!pt.v || pt.i >= k) return; big.querySelectorAll('b').forEach(b => { if (b.textContent.trim() === pt.v) b.style.color = C.part[j % 3]; }); }); });
  }
  // the big step reads as a title, the math big, then one plain sentence (Tim 13 Dec, clarity idea 4): "FIND THE AREA OF A /
  // 2 × 8 = 16 cm² / A is 2 cm wide and 8 cm tall." The title is the step's short name, else a short word line of its own,
  // else the operation of its math (Add, Subtract, Multiply, Divide, Compare)
  function bigMath(note) {
    const w = note.querySelector('.ps-w'); if (!w) return;
    const isM = el => { const t = el.textContent; return /\d/.test(t) && (/[=+×÷<>−]/.test(t) || /\d\s*-\s*\d/.test(t)); };
    const ls = [...w.querySelectorAll(':scope > .ps-l')], chg = note.querySelector(':scope > .ps-c');
    let m = ls.find(l => isM(l) && !l.classList.contains('ps-so'));
    if (!m && chg && isM(chg)) m = chg;
    if (!m) m = ls.find(l => isM(l));                 // only the So sentence holds the math: it is the big line
    if (!m) return;
    note.classList.add('ps-hasbm'); m.classList.add('ps-bm');
    if (ls.some(l => l.classList.contains('ps-so') && l !== m)) note.classList.add('ps-hasso');
    // "A: 2 cm by 8 cm = 16." : the part's letter becomes the title (PART A), the math stays big
    let part = '';
    if (!note.querySelector('.ps-st')) { const tw = document.createTreeWalker(m, NodeFilter.SHOW_TEXT), f = tw.nextNode(), pm = f && /^\s*([A-Z]):\s*/.exec(f.nodeValue);
      if (pm) { part = pm[1]; f.nodeValue = f.nodeValue.slice(pm[0].length); } }
    ls.forEach(l => { if (l !== m && !l.classList.contains('ps-so')) l.classList.add('ps-sub'); });
    if (m === chg) {   // the math is the step's change line: the step's own words become its title above it
      if (!note.querySelector('.ps-st')) { const tx = w.textContent.trim().replace(/[.:!]+$/, '');
        if (tx && !/\d/.test(tx) && tx.split(/\s+/).length <= 6) { w.innerHTML = `<span class="ps-st">${esc(tx)}</span>`; return; } }
      w.classList.add('ps-sub'); }
    if (note.querySelector('.ps-st')) return;
    const words = ls.find(l => l !== m && !/\d/.test(l.textContent) && l.textContent.trim().split(/\s+/).length <= 6 && /^[A-Z]/.test(l.textContent.trim()));
    let t = '';
    if (words) { t = words.textContent.trim().replace(/[.:!]+$/, ''); words.remove(); }
    else if (part) t = `Part ${part}`;
    else { const x = m.textContent.replace(/(^|[\s(,=<>])[−-](?=\d)/g, '$1');   // the minus of −3 is a sign, not "Subtract"
      t = /\b(true|false)\b/i.test(x) && /^\s*so\b/i.test(x) ? 'Answer' : /\b(true|false)\b/i.test(x) || /^\s*check\b/i.test(x) ? 'Check' : /^\s*so\b/i.test(x) && m.classList.contains('ps-so') ? 'Answer' : /[<>]/.test(x) ? 'Compare' : /×|\d\s*(?:[a-z²]+\s+)?by\s+\d/.test(x) ? 'Multiply' : /÷/.test(x) ? 'Divide' : /\+/.test(x) ? 'Add' : /−|\d\s*-\s*\d/.test(x) ? 'Subtract' : ''; }
    if (t) w.insertAdjacentHTML('afterbegin', `<span class="ps-st">${esc(t)}</span>`);
  }
  // the last step ends in a "So" sentence (clarity idea 9): built from the goal ("We find the area." gives "So the area is
  // 46 cm²."; "We find: 6 × 8 = ?" gives "So 6 × 8 = 48."), only when the step has none and the answer is one number
  function soLine(data, lastText) {
    const t = String(lastText || ''); if (/(^|[.!?]\s+)So\b/.test(t)) return '';
    const g = String(data.src.goal || '').trim(), an = nums(ansCore(data.src.answer));
    let a = an.length === 1 ? fmt(an[0]) : '';
    if (!a) { const e = /=\s*([\d,]+(?:\.\d+)?)\s*[^=\d]*$/.exec(t); if (e && an.length > 1 && near(+e[1].replace(/,/g, ''), an[an.length - 1])) a = e[1]; }
    if (!a) return '';
    const u = (new RegExp(a.replace(/[.,]/g, '\\$&') + '\\s*(cm²|m²|mm²|km²|cm|mm|km|m|kg|g|ml|l|QR|riyals?|dirhams?|minutes|hours|seconds|°)(?![a-z])')).exec(t);
    const A = a + (u ? (u[1] === '°' ? '°' : ' ' + u[1]) : '');
    let mm = /^We find:?\s+(the [a-z][a-z ]{2,40}?)\.?$/i.exec(g);
    if (mm && !/\b(numbers|answers|pairs|values|facts)\b/.test(mm[1]) && !/\b(is|are|of the shape)\b.*\?/.test(mm[1])) return `So ${mm[1]} is ${A}.`;
    mm = /^We find:\s+(.+?)\s*=\s*\?\s*\.?$/.exec(g);
    if (mm && /\d/.test(mm[1]) && !/[a-z]{3,}/i.test(mm[1].replace(/\b(cm|mm|km|kg|ml|QR)\b/g, ''))) return `So ${mm[1]} = ${A}.`;
    return '';
  }
  /* ---------------------------------------------------------------- the shorter Steps (Tim, 25 Dec, look B)
     One card for each step, and the earlier cards stay on screen beside one large picture. The written steps (Write it) are
     the walk, with the type's own picture; the See it steps say the same words, so they wait behind "More steps" (the long
     version). Steps that belong together share one card. Make it is one card on the first We Do, else it is behind "More
     steps" too. The engine draws each step as before (show, paintPre, paintKnow); shortLook puts the cards on top. */
  // every type since 25 Dec (Tim: "Yes, and do the rest without asking"); a type put here keeps the long version
  const LONG_TYPES = new Set([]);
  // a step that goes on the card of the next one / of the one before
  const SH_NEXT = [/^Read (it|the (story|problem)) (two|2) times/, /“to” side\.$/, /^10+ times the size means/, /^Each (X|dot|gate|tally|block|square|circle|star|picture) (is|=|means) /, /^Write the hour, then :/, /^\d+ \S+ show \d+ \S+\.$/, /^(Add|Take away|Subtract|Find the difference|Find what is left)[^=]*: \d[\d,]* [+−] \d[\d,]*( [+−] \d[\d,]*)*\.$/, /^Line up the digits/, /^Build \d[\d,]*\.?$/, /^Draw a number line\. Start at/, /^\d+ is \d+ and \d+\.$/, /^Split \d+ into \d+ and \d+\.$/, /^Start at \d+\.$/, /= \?$/];
  const SH_MAX = 6, SH_BARE = /^\d[\d,]*\.?( \d+ (tens?|ones?|hundreds?)\.)?$/, SH_COUNT = /\d[\d,]*\.?$/;
  const SH_PREV = [/^Exchange \d/, /^Write (?:the new|a small) /, /^Write 0 in /, /^Then count on /];
  function shortType(it) {
    try { const c = window.AwsajCPA && AwsajCPA.pre ? AwsajCPA.pre(it.el) : null; if (c && c.type) return c.type; const T = window.AwsajCPATypes, t = T && T.forProblem ? T.forProblem(it.el, {}) : null; return (t && t.type) || ''; } catch (e) { return ''; }
  }
  function isShort(it, data) {
    if (window.AWSAJ_STEPS_LONG || window.AWSAJ_CPA_OFF || data.src.example || data.plan.M < 2 && !(((window.LESSON || {}).guideProblems || {})[it.q] || {}).why || ((window.LESSON || {}).paper || {}).help || (data.src.steps || []).some(x => x.decide)) return false;   // not on an assessment
    try { it.el.awsajQ = it.q; } catch (e) { }
    return shortOn(shortType(it));
  }
  const shortOn = t => window.AWSAJ_STEPS_SHORT ? new RegExp(window.AWSAJ_STEPS_SHORT).test(t) : !LONG_TYPES.has(t);   // AWSAJ_STEPS_SHORT: look at some types only
  // the written steps in cards: [[0, 1], [2], [3]] (never more than 3 steps or about 30 words on a card)
  function shortGroups(steps, max) {
    const T = steps.map(x => clean(String(x.text || '')).replace(/[\u00a0\u202f]/g, ' ').trim()), G = [], words = L => L.reduce((n, i) => n + T[i].split(/\s+/).length, 0);
    T.forEach((t, i) => {
      const g = G[G.length - 1], last = i === T.length - 1, prev = i ? T[i - 1] : '';
      const join = g && !last && g.length < (/^Write (?:the new|a small) /.test(t) ? 4 : 3) && words(g.concat(i)) <= (/^Write (?:the new|a small) /.test(t) ? 36 : 30) && (SH_NEXT.some(r => r.test(prev)) || SH_PREV.some(r => r.test(t)));
      if (join) g.push(i); else G.push([i]);
    });
    // a run of bare counts ("20", "30", "40") is one card
    for (let i = G.length - 2; i > 0; i--) if (G[i].every(k => SH_BARE.test(T[k])) && SH_COUNT.test(T[G[i - 1][G[i - 1].length - 1]])) G.splice(i - 1, 2, G[i - 1].concat(G[i]));
    // more than 6 cards: the shortest neighbors share a card; the answer keeps its own
    while (G.length > (max || SH_MAX)) {
      let b = -1, bw = 29; for (let i = 0; i < G.length - 2; i++) { const J = G[i].concat(G[i + 1]), w = words(J) + (J.length > 3 ? 8 : 0); if (w < bw) { bw = w; b = i; } }
      if (b < 0) break; G.splice(b, 2, G[b].concat(G[b + 1]));
    }
    return G;
  }
  function shortStart(st) {
    st.short = true;
    const p = st.pre;
    if (p) { const make = p.fold.concat(p.lines).filter(x => x.stage === 'make'); p.keep = p.lines.concat(p.fold).filter(x => x.stage === 'see');
      p.lines = p.mode === 'full' && make.length ? [make[0]] : []; p.fold = p.lines.length ? [] : make; }
    st.grp = shortGroups(st.data.src.steps, p && p.lines.length ? SH_MAX - 1 : SH_MAX);
    st.know = !!(p && !p.hold && window.AwsajCPA && AwsajCPA.paintKnow);
    const box = st.box, head = box.querySelector('.ps-head'), sc = box.querySelector('.ps-scroll'), nav = box.querySelector('.ps-stepnav');
    box.classList.add('ps-short'); st.pop.classList.add('ps-short-pop');
    const n = shortNum(st.it);
    head.insertAdjacentHTML('afterbegin', (n ? `<b class="ps-shn">${n}</b>` : '') + '<span class="ps-shof"></span>'); head.insertBefore(box.querySelector('.ps-q'), head.querySelector('.ps-shof'));
    sc.insertAdjacentHTML('beforeend', '<ol class="ps-cards"></ol><div class="ps-know" hidden></div>');
    nav.insertAdjacentHTML('beforeend', `<button type="button" class="ps-more"${p && (p.keep.length || p.fold.length || p.lines.length) ? '' : ' hidden'}>More steps</button>`);   // nothing more to see: no link
    nav.appendChild(box.querySelector('.ps-ctl'));   // its Feedback button
    nav.querySelector('.ps-back').insertAdjacentHTML('beforeend', '<span class="ps-bt">Back</span>');
    nav.querySelector('.ps-more').onclick = () => open(st.it.q, { long: true, btn: st.sheetBtn });
    sc.querySelector('.ps-cards').addEventListener('click', e => { const c = e.target.closest('.ps-card'); if (c && !c.classList.contains('ps-cnow')) shTo(st, +c.dataset.at); });
    placePop(st);
  }
  function lineHTML(src) {
    const f = t => stackFr(esc(String(t || '').replace(/\s+/g, ' ').trim())).replace(/□/g, '<span class="tw-b"></span>'), cs = chSplit(src);
    return cs ? [f(cs.stem), `<span class="ps-chs">${cs.ch.map(t => `<span class="ps-ch">${esc(t)}</span>`).join('')}</span>`, f(cs.after)].filter(Boolean).join(' ') : f(src.prompt);
  }
  // the problem's number as the slide shows it
  // the number the class sees on the slide: Extra Practice 6 is key youdo-8, and showed a blue 9 (27 Dec); the same for every part
  // with its number in its label (Mastery Practice 9 showed 10, Homework 1 showed 2, Check 5 showed 1)
  function shortNum(it) { const lb = /^[^\d]*(\d+)(?=\s|$)/.exec(((((window.LESSON || {}).guideProblems || {})[it.q]) || {}).label || ''); if (lb) return lb[1]; const e = it.el.querySelector((window.LESSON || {}).review ? '.badge.pb' : '.num, .qn, .pnum'), m = e && /\d+/.exec(e.textContent) || /^[a-z]+-(\d+)$/.exec(it.q); return !m ? '' : e && m[1] === undefined ? m[0] : String(+m[1] + 1); }
  // the part of the slide's room in sight: a slide that is zoomed in (Focus) runs on under the pens, the Guide and the bars, and the
  // window with it, so its buttons were cut off (26 Dec)
  function shortRoom(w) {
    const V = { l: w.left + 4, t: w.top + 6, r: w.right - 4, b: w.bottom - 6 }, mid = (w.left + w.right) / 2;
    ['apPen', 'apdeck'].forEach(id => { const e = document.getElementById(id), g = e && e.getBoundingClientRect(); if (!g || !g.width || g.height < w.height / 2 || g.width > w.width * .7 || getComputedStyle(e).visibility === 'hidden') return;
      if ((g.left + g.right) / 2 < mid) V.l = Math.max(V.l, g.right + 4); else V.r = Math.min(V.r, g.left - 4); });
    return V;
  }
  // over the slide, so the Guide beside it stays in view; the sheet view and a very small slide keep the whole screen
  function shortPlace(st) {
    const sg = document.getElementById('stage'), r = sg && sg.getBoundingClientRect(), on = st.from !== 'sheet' && r && r.width > 560 && r.height > 320, s = st.pop.style;
    st.pop.classList.toggle('ps-short-full', !on);
    if (on) { const wr = document.getElementById('wrap'), w = wr && wr.contains(sg) ? wr.getBoundingClientRect() : r, V = shortRoom(w),
        x = r.width > V.r - V.l ? V.l : Math.max(V.l, r.left - 10), y = Math.max(V.t, Math.min(r.top - 10, w.top + 6)), R = r.width > V.r - V.l ? V.r : Math.min(V.r, r.right + 10), B = Math.min(V.b, Math.max(r.bottom + 10, w.bottom - 6)); [['left', x], ['top', y], ['right', Math.max(4, innerWidth - R)], ['bottom', Math.max(4, innerHeight - B)]].forEach(([k, v]) => { const p = Math.round(v) + 'px'; if (s[k] !== p) s.setProperty(k, p, 'important'); }); }
    else { s.removeProperty('left'); s.removeProperty('right'); }
    const b = st.pop.getBoundingClientRect(), f = Math.max(15, Math.min(36, b.height / 25, b.width / 38)).toFixed(1) + 'px';
    if (st.box.style.getPropertyValue('--psf') !== f) { st.box.style.setProperty('--psf', f); shortFit(st); }
    return on;
  }
  const shOf = (st, k) => Math.max(0, st.grp.findIndex(g => g.indexOf(k) >= 0));
  const shAsk = (st, k) => { return askAt(st.data.src.steps, k, st.data.src, 0); };
  // a card: its question first (when one of its steps asks), else the whole card
  function shGroup(st, g, first) { const G = st.grp[Math.max(0, Math.min(st.grp.length - 1, g))], j = first ? G.find(k => shAsk(st, k)) : null; st.kn = false; st.pi = -1; if (j != null) show(st, j, true); else show(st, G[G.length - 1], false); }
  function shNext(st) {
    if (st.pi >= 0) { if (st.ask) { st.first = st.ask.at; showPre(st); } else shGroup(st, 0, true); return state(); }
    if (st.kn) { close(); return state(); }
    const g = shOf(st, st.k), G = st.grp[g], end = G[G.length - 1];
    if (st.ask) { show(st, st.k, st.ask.at); if (!st.ask && st.k < end) show(st, end, false); return state(); }
    if (g < st.grp.length - 1) shGroup(st, g + 1, true); else if (st.know) showKnow(st); else close();
    return state();
  }
  function shBack(st) {
    if (st.kn) shGroup(st, st.grp.length - 1); else if (st.pi < 0) { const g = shOf(st, st.k); if (g > 0) shGroup(st, g - 1); else shTo(st, 0); }
    return state();
  }
  function shTo(st, at) { const P0 = st.pre ? st.pre.lines.length : 0; if (at < P0) { st.kn = false; st.pi = at; st.first = false; showPre(st); } else shGroup(st, at - P0); }
  // a run of counts on one card reads as one line: 10, 20, 30, 40, 50.
  function shortRun(T) {
    const out = []; T.forEach(t => { let p = out[out.length - 1]; const q = p != null && /(^|\s)([^\s=?.!]+(?: [+−×÷] [^\s=?.!]+)+ =) \?$/.exec(p.trim()); if (q && t.trim().startsWith(q[2])) out[out.length - 1] = p = p.trim().slice(0, q.index).trim();   // asked and answered on one card: the question mark goes
      if (p != null && /^\d[\d,]*\b/.test(t) && SH_BARE.test(t.trim()) && /\d\.?$/.test(p.trim())) out[out.length - 1] = p.trim().replace(/\.$/, '') + ', ' + t.trim(); else out.push(t); }); return out.filter(Boolean);
  }
  // the words of a step as the card shows them: short words, then the number sentence large
  const SH_NB = '\u00a0', shTie = t => t.replace(/(\d) ([+−×÷]) (?=[\d?□])/g, '$1' + SH_NB + '$2' + SH_NB).replace(/\b(QR|[a-f]\)) (?=\d)/g, '$1' + SH_NB).replace(/(\d) (?=(dh|mm|cm|m|km|g|kg|ml|L|°C)\b)/g, '$1' + SH_NB).replace(/ (\d[\d,]*\.?)$/, SH_NB + '$1');   // 40 − 3 never breaks over two lines
  const shDone = t => t.replace(/(^|\s)(\d[\d,]*) ([+−×]) (\d[\d,]*) = \?$/, (m, w, a, o, b) => { const x = +a.replace(/,/g, ''), y = +b.replace(/,/g, ''), z = o === '+' ? x + y : o === '×' ? x * y : x - y; return w + a + ' ' + o + ' ' + b + ' = ' + z.toLocaleString('en-US') + '.'; });
  function shortWords(st, texts, last, past) {
    texts = shortRun(texts.map(t => String(t || ''))); if (past) texts = texts.map(shDone);   // an earlier card keeps no open question
    const an = nums(ansCore(st.data.src.answer)), H = (x, l) => { x = shTie(x); const e = x.lastIndexOf('='), f = (y, a) => stackFr(noteHTML(y, st.given, a, l, true)); return e > 0 ? f(x.slice(0, e + 1), []) + f(x.slice(e + 1), an) : f(x, an); }, out = [];   // blue: only what comes after the =
    const isM = x => /\d/.test(x) && (/\d[\d,.\u2044\/]*\s*[+−×÷]\s*[\d?□]/.test(x) || /=/.test(x) || /^[\d,.\s?☐□]+$/.test(x));
    texts.forEach((t, ti) => String(t || '').replace(/^Read (it|the story|the problem) two times\. Teacher reads, class says it back\./, 'Read $1 two times.').split(/(?<=(?:^|[^.])[.!?])\s+(?=(?:So\b|[A-Z\d][^.]*))/).forEach(x => {
      x = x.trim(); if (!x) return; const l = last && ti === texts.length - 1;
      const c = /^([^:]{3,}?):\s+(.+)$/.exec(x), math = c && isM(c[2]) ? c[2] : null;
      if (math && !isM(c[1]) && /^[\d,]+\.?$/.test(math)) { out.push(`<span class="ps-cw">${H(c[1], l)}: <span class="ps-cbn">${H(math.replace(/(^|[^.])\.$/, '$1'), l)}</span></span>`); return; }   // one number stays beside its words
      if (math && !isM(c[1])) { out.push(`<span class="ps-cw">${H(c[1], l)}:</span> <span class="ps-cm">${H(math.replace(/(^|[^.])\.$/, '$1'), l)}</span>`); return; }
      const two = /^So ([^a-z]*=[^a-z]*) and ([^a-z]*=[^a-z]*)$/.exec(x);   // two number sentences: a line each
      if (two) { two.slice(1).forEach(y => out.push(`<span class="ps-cm">${H(y.replace(/(^|[^.])\.$/, '$1'), l)}</span>`)); return; }
      if (/^(So )?[^a-z]*$/.test(x) && isM(x)) { out.push(`<span class="ps-cm">${H(x.replace(/^So /, '').replace(/(^|[^.])\.$/, '$1'), l)}</span>`); return; }
      out.push(`<span class="${l && /^So\b/.test(x) ? 'ps-cm ps-cso' : 'ps-cw'}">${H(x, l)}</span>`); }));
    return out.join(' ');
  }
  function shortLook(st) {
    const box = st.box, src = st.data.src.steps, M = src.length, L = box.querySelector('.ps-cards'), pre = st.pre ? st.pre.lines : [], P0 = pre.length, N = P0 + st.grp.length + (st.know ? 1 : 0);
    const g = st.kn ? st.grp.length : st.pi >= 0 ? -1 : shOf(st, st.k), at = st.kn ? N - 1 : st.pi >= 0 ? st.pi : P0 + g, C = [], K0 = box.querySelector('.ps-know');
    const card = (i, html, x) => `<li class="ps-card${i === at ? ' ps-cnow' : ''}${x || ''}" data-at="${i}"${i === at ? '' : ' role="button" tabindex="0" title="Go back to this step"'}><b class="ps-cn">${i + 1}</b><span class="ps-cb">${html}</span></li>`;
    // a homework step keeps its number work in "change" ("Take 2 more." 10 − 2 = 8): the card says it too, unless the words hold it already
    const hw = !!(((window.LESSON || {}).guideProblems || {})[st.it.q] || {}).why, flat = t => String(t || '').replace(/[\s.,\u2044\/]/g, '').toLowerCase();
    const work = x => { const t = String(x.text || ''), c = String(x.change || '').trim(); return !hw || !/\d/.test(c) || /…/.test(c) || flat(t).includes(flat(c)) ? t : (t.trim() + ' ' + c).trim(); };
    pre.forEach((x, i) => { if (i <= at) C.push(card(i, `<b class="ps-cmk">Make it</b> <span class="ps-cw">${stackFr(esc(st.pi === i && st.ask ? st.ask.text : x.text))}</span>`)); });
    st.grp.forEach((G, i) => { if (i > g) return; const now = i === g, K = now ? G.filter(k => k <= st.k) : G;
      C.push(card(P0 + i, shortWords(st, K.map(k => now && st.ask && k === st.k ? st.ask.text : work(src[k])), K[K.length - 1] === M - 1 && !(now && st.ask), !now), K[K.length - 1] === M - 1 && !(now && st.ask) ? ' ps-clast' : '')); });
    if (st.kn) { const w = box.querySelector('.ps-big .ps-w'), c = w ? w.cloneNode(true) : null; if (c) c.querySelectorAll('.cpa-tag').forEach(e => e.remove()); K0.innerHTML = c ? `<b class="ps-cn">${N}</b><span class="ps-cb">${c.innerHTML}</span>` : ''; }
    // no Know it card after the answer (exit tickets and others): its reason comes with the last step
    const why = !st.kn && !st.know && !st.ask && g === st.grp.length - 1 && st.k === M - 1 && window.AwsajCPA && AwsajCPA.whyH ? AwsajCPA.whyH(st) : ''; if (why) K0.innerHTML = `<span class="ps-cb">${why}</span>`;
    K0.classList.toggle('ps-whyonly', !!why); K0.hidden = !st.kn && !why; box.classList.toggle('ps-shknow', !!st.kn || !!why);   // Know it: a strip under the picture and the cards, so every step stays on screen
    if (at < P0 + st.grp.length - 1) C.push('<li class="ps-cnext" aria-hidden="true"></li>');
    L.innerHTML = C.join('');
    { const pa = box.querySelector('.ps-parts'); box.classList.toggle('ps-shnop', !pa.querySelector('svg, img, table') && !pa.textContent.trim() && !box.querySelector('.ps-cardpic')); }   // no picture: the cards in the middle
    box.querySelector('.ps-shof').textContent = `Step ${at + 1} of ${N}`; st.shAt = at + 1; st.shN = N;
    const nav = box.querySelector('.ps-stepnav'), nt = nav.querySelector('.ps-nt'), end = at === N - 1 && !st.ask;
    if (nt) nt.textContent = end ? 'Done' : st.ask ? 'See the answer' : 'Next step'; nav.querySelector('.ps-next').disabled = false; nav.querySelector('.ps-back').disabled = at === 0;
    shortTies(box.querySelector('.ps-q')); shortTies(K0); shortCrop(box);
    shortFit(st);
  }
  function shortTies(q) { if (!q) return; const w = document.createTreeWalker(q, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode, t = shTie(n.data); if (t !== n.data) n.data = t; } }
  // a small column sum in a wide drawing: the empty sides are cut, so its digits are large
  function shortCrop(box) {
    box.querySelectorAll('.ps-parts .cpa-pic > svg.ps-col').forEach(v => {
      if (v.dataset.shcrop) return; let b; try { b = v.getBBox(); } catch (e) { return; } const vb = v.viewBox.baseVal; if (!vb || !vb.width || !b.width || !b.height) return;
      v.dataset.shcrop = 1; const m = Math.max(b.width, b.height) * .06, w = b.width + 2 * m, h = b.height + 2 * m; if (w < vb.width * .85 || h < vb.height * .85) v.setAttribute('viewBox', [b.x - m, b.y - m, w, h].map(n => Math.round(n * 10) / 10).join(' '));
    });
  }
  // every card stays in view: the words get smaller only as far as they can still be read from the back, then the cards scroll
  function shortFit(st) {
    const L = st.box && st.box.querySelector('.ps-cards'); if (!L || !L.firstChild) return;
    L.classList.remove('ps-ctight'); st.box.classList.remove('ps-shlow', 'ps-qlow'); L.style.fontSize = L.style.paddingBottom = ''; const over = () => L.scrollHeight > L.clientHeight + 1; if (!over()) return;
    if ((st.head || []).some(p => p.kind === 'pic' && !p.node.hidden)) { st.box.classList.add('ps-qlow'); if (!over()) return; }   // the picture at the top gives way before the words of the steps
    L.classList.add('ps-ctight'); for (let f = .95; f > .76 && over(); f -= .05) L.style.fontSize = f.toFixed(2) + 'em';
    if (over()) st.box.classList.add('ps-shlow');   // many steps: the empty place and the Why line give way (the Why is in the Guide too)
    if (over()) { const n = L.querySelector('.ps-cnow'); L.scrollTop = n ? n.offsetTop + n.offsetHeight - L.clientHeight + 6 : L.scrollHeight; shortSnap(L); }
  }
  // no card is cut in half at the top: the list moves on to the next whole card (the first steps are one scroll up)
  function shortSnap(L) {
    L.style.paddingBottom = ''; const top = L.getBoundingClientRect().top, cut = [...L.querySelectorAll('.ps-card')].find(c => { const r = c.getBoundingClientRect(); return r.top < top - 2 && r.bottom > top + 2; }), nx = cut && cut.nextElementSibling;
    if (!nx) return; const k = stageScale(L) || 1, d = (nx.getBoundingClientRect().top - top) / k;
    L.style.paddingBottom = Math.ceil(d) + 'px'; L.scrollTop += d;
  }
  function allSteps() { const st = S.open; if (!st) return state(); st.view = 'all'; st.fromAll = false; show(st, st.data.plan.M - 1); return state(); }
  function layoutSide(st) {
    if (!st || !st.box || !st.box.isConnected) return;
    if (st.box.classList.contains('ps-new')) { st.box.classList.remove('ps-side'); const r = st.box.getBoundingClientRect(); st.box.classList.toggle('ps-narrow', r.width < r.height * 1.15); return; }   // the new look: side by side unless narrow
    const r = st.box.getBoundingClientRect(), k = stageScale(st.box) || 1, side = r.width > r.height * 1.2 && r.height / k > 420 && r.height > 330;
    if (st.box.classList.contains('ps-side') !== side) st.box.classList.toggle('ps-side', side);
  }
  // the current step's picture and note in view (smoothly)
  function into(st) {
    const sc = st.box.querySelector('.ps-scroll'); if (!sc) return;
    if (st.box.classList.contains('ps-new')) return;   // one step at a time: nothing to scroll to
    if (st.box.classList.contains('ps-side')) {
      const nl = sc.querySelector('.ps-notes'), note = nl && nl.querySelector('.ps-note.ps-now'); if (!note) return;
      // no room for every step: the earlier steps become one-liners (the goal line and this step stay whole)
      st.box.classList.remove('ps-cardsm', 'ps-cardoff');
      nl.classList.remove('ps-tight', 'ps-small'); nl.querySelectorAll('.ps-fold').forEach(x => x.classList.remove('ps-fold')); const fl = nl.querySelector('.ps-foldnote'); if (fl) fl.remove();
      if (nl.scrollHeight > nl.clientHeight + 1) {
        nl.classList.add('ps-tight');
        // still no room: the first steps fold into one line ("Steps 1 to 3 done"), so nothing is cut under the goal line
        const was = [...nl.querySelectorAll('.ps-note.ps-was')]; let n = 0;
        if (nl.scrollHeight > nl.clientHeight + 1 && was.length > 1) {
          const li = document.createElement('li'); li.className = 'ps-foldnote'; const g = nl.querySelector('.ps-goal'); g ? g.after(li) : nl.prepend(li);
          while (n < was.length && nl.scrollHeight > nl.clientHeight + 1) { was[n].classList.add('ps-fold'); n++; li.textContent = n === 1 ? 'Step 1 done.' : `Steps 1 to ${n} done.`; }
        }
        // still no room: the card's picture beside the steps gets smaller, then gives way (the drawing shows the problem)
        const over = () => nl.scrollHeight > nl.clientHeight + 1;
        if (over()) st.box.classList.add('ps-cardsm');
        if (over()) st.box.classList.add('ps-cardoff');
        // still no room: the fold line, then the Why line give way (the Why is also the last step's ASK in the Guide)
        const fl1 = nl.querySelector('.ps-foldnote'); if (fl1 && over()) fl1.remove();
        const wy0 = nl.querySelector('.ps-why'); if (wy0) wy0.classList.toggle('ps-whyoff', over());
        // a very long step: its words a size smaller
        if (over() || (wy0 && wy0.classList.contains('ps-whyoff'))) { nl.classList.add('ps-small'); if (wy0) { wy0.classList.remove('ps-whyoff'); wy0.classList.toggle('ps-whyoff', over()); } }
      }
      const kk = stageScale(nl) || 1, a = nl.getBoundingClientRect(), b = note.getBoundingClientRect(), wy = nl.querySelector('.ps-why'), e = wy ? wy.getBoundingClientRect() : b;
      const gl = nl.querySelector('.ps-goal'), top = a.top + (gl ? gl.getBoundingClientRect().height : 0);   // under the goal line (it stays at the top)
      if (b.top < top) nl.scrollTop -= (top - b.top) / kk + 4;
      else if (e.bottom > a.bottom) nl.scrollTop += Math.min(Math.max(b.bottom - a.bottom, e.bottom - a.bottom), Math.max(0, b.top - top - 2)) / kk + 4;
      // never half a step under the goal line: scroll on to the next whole step (this step stays whole)
      const cut = [...nl.querySelectorAll('.ps-note')].find(x => { const q = x.getBoundingClientRect(); return q.top < top - 1 && q.bottom > top + 1; });
      if (cut && cut !== note) nl.scrollTop += Math.min(cut.getBoundingClientRect().bottom - top + 2, Math.max(0, note.getBoundingClientRect().top - top)) / kk;
      return;
    }
    const note = sc.querySelector('.ps-note.ps-now'), vis = sc.querySelector('.ps-part.ps-cur') || sc.querySelector('.ps-part:last-child');
    if (!note) return;
    const k = stageScale(sc) || 1, sr = sc.getBoundingClientRect();
    // a last step too tall for the room with its Why line: the Why line gives way (it is also the step's ASK in the Guide)
    const wyN = note.querySelector('.ps-why'); if (wyN) { wyN.classList.remove('ps-whyoff'); if (note.getBoundingClientRect().height / k > sc.clientHeight - 8) wyN.classList.add('ps-whyoff'); }
    const top = (vis ? Math.min(vis.getBoundingClientRect().top, note.getBoundingClientRect().top) : note.getBoundingClientRect().top), botN = note.getBoundingClientRect().bottom, botW = Math.max(botN, (sc.querySelector('.ps-why') || note).getBoundingClientRect().bottom), bot = (botW - top) / k <= sc.clientHeight - 8 ? botW : botN;
    const relTop = (top - sr.top) / k + sc.scrollTop, relBot = (bot - sr.top) / k + sc.scrollTop, h = sc.clientHeight;
    let want = sc.scrollTop;
    if (relBot - relTop <= h - 8) { if (relTop < sc.scrollTop) want = relTop - 4; else if (relBot > sc.scrollTop + h) want = relBot - h + 4; }
    else want = relBot - h + 4;                     // taller than the room: the note (and as much of the picture as fits)
    if (Math.abs(want - sc.scrollTop) > 1) sc.scrollTo({ top: Math.max(0, want), behavior: 'smooth' });
  }
  function next() { const st = S.open; if (!st) return state(); if (st.short) return shNext(st); const M = st.data.plan.M;
    if (st.pi >= 0) { if (st.ask) { st.first = st.ask.at; showPre(st); } else if (st.pi < st.pre.lines.length - 1) { st.pi++; st.first = true; showPre(st); } else { st.pi = -1; show(st, 0, true); } return state(); }   // Make it, See it (cpa.js)
    if (st.ask && !st.kn) { show(st, st.k, st.ask.at); return state(); }   // the step asked: now its answer
    if (st.cu) { cuTap(st); return state(); }               // the big count-up: Next shows the next fact
    if (st.view === 'all') return state();
    if (st.kn) st.kn = false;                                // Know it (cpa.js) done: all the steps
    else if (st.k >= M - 1 && st.pre && !st.pre.hold && !st.fromAll && window.AwsajCPA && window.AwsajCPA.paintKnow) { showKnow(st); return state(); }   // after Write it: Know it
    if (st.k < M - 1) show(st, st.k + 1, true); else if (!st.fromAll && st.box.classList.contains('ps-new')) { st.view = 'all'; show(st, M - 1); }   // after the answer: all the steps
    return state(); }
  function back() { const st = S.open; if (!st) return state(); if (st.short) return shBack(st);
    if (st.view === 'all') { st.view = 'step'; if (st.pre && !st.pre.hold && window.AwsajCPA && window.AwsajCPA.paintKnow) { showKnow(st); return state(); } show(st, st.data.plan.M - 1); return state(); }
    if (st.kn) { st.kn = false; show(st, st.data.plan.M - 1); return state(); }
    if (st.pi >= 0) { if (st.pi > 0) { st.pi--; showPre(st); } return state(); }   // Make it, See it (cpa.js)
    if (st.k === 0 && st.pre && st.pre.lines.length) { st.pi = st.pre.lines.length - 1; showPre(st); return state(); }
    if (st.k > 0) show(st, st.k - 1); return state(); }
  function startOver() { const st = S.open; if (st) { st.choice = {}; st.view = 'step'; st.fromAll = false; st.kn = false; if (st.pre && st.pre.lines.length) { st.pi = 0; st.first = true; showPre(st); return state(); } if (st.short) shGroup(st, 0, true); else show(st, 0, true); } return state(); }
  function close(quiet) {
    const st = S.open; if (!st) return false;
    S.open = null; cuStop(st);
    keepColors(st); saveInk();
    try { if (P.inkApi && P.inkApi.override) P.inkApi.override(null); } catch (e) { }
    st.box.remove(); if (st.pop) st.pop.remove();
    st.it.el.classList.remove('ps-playing');
    document.body.classList.remove('ps-open', 'ps-inplace');
    if (st.from === 'sheet') {
      // back to the sheet at the same page and scroll (its pen marks were never touched)
      const sb = document.getElementById('sheet');
      if (sb && st.sheetPos && (sb.scrollTop !== st.sheetPos[0] || sb.scrollLeft !== st.sheetPos[1])) { sb.scrollTop = st.sheetPos[0]; sb.scrollLeft = st.sheetPos[1]; }
      if (!quiet && st.sheetBtn && st.sheetBtn.offsetParent) { try { st.sheetBtn.focus({ preventScroll: true }); } catch (e) { } }
    } else if (!quiet && st.it.cl && PM.corner(st.it.cl).offsetParent) { try { PM.corner(st.it.cl).focus({ preventScroll: true }); } catch (e) { } }
    window.dispatchEvent(new CustomEvent('probsteps:close', { detail: { problem: st.it.q } }));
    return true;
  }
  function state() {
    const st = S.open; if (!st) return { open: false };
    const pl = st.data.plan, part = partOfStep(pl, st.k);
    const pre = st.pre ? st.pre.lines.length : 0, stage = st.kn ? 'know' : st.pi >= 0 ? st.pre.lines[st.pi].stage : 'write';
    return { open: true, ask: st.ask || null, problem: st.it.q, part: part + 1, parts: pl.parts.length, step: st.k + 1, total: pl.M, stage, pre: st.pi >= 0 ? st.pi + 1 : 0, preTotal: pre, mode: st.mode, short: st.short ? { at: st.pi >= 0 ? st.pi + 1 : (st.pre ? st.pre.lines.length : 0) + (st.kn ? st.grp.length : shOf(st, st.k)) + 1, of: (st.pre ? st.pre.lines.length : 0) + st.grp.length + (st.know ? 1 : 0), cards: st.grp } : null, view: st.view || 'step', count: st.cu ? { fact: st.cu.i + 1, of: st.cu.gs.length, answer: st.cu.ph === 1 } : null, source: st.data.src.from, why: st.data.src.why || '',
      visual: (pl.parts[Math.min(part, pl.parts.length - 1)] || {}).vis || pl.model.kind, pic: pl.model.kind === 'pic' ? { objs: pl.model.pic.objs.length, parts: pl.model.pic.parts.map(x => x.color).join(','), deal: pl.model.deal ? { kind: pl.model.deal.kind, groups: (pl.model.deal.P || pl.model.deal.sets).length, each: pl.model.deal.each || pl.model.deal.sets[0].length, at: pl.model.deal.at } : null, acts: pl.model.acts.map(x => x.type + (x.objs.length ? ' ' + x.objs.join('+') : '')) } : null, steps: st.data.src.steps.map(s => s.text), goal: st.data.src.goal || '', lmodel: lessonModel() };
  }
  document.addEventListener('keydown', e => {
    if (!S.open) return;
    if (e.key === 'Escape') { close(); e.stopPropagation(); e.preventDefault(); }
    else if ((e.key === 'Enter' || e.key === ' ') && S.open.short && e.target.closest && e.target.closest('.ps-card[role="button"]')) { shTo(S.open, +e.target.closest('.ps-card').dataset.at); S.open.box.focus({ preventScroll: true }); e.stopPropagation(); e.preventDefault(); }
    else if (e.key === 'ArrowRight' || e.key === 'PageDown') { next(); e.stopPropagation(); e.preventDefault(); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { back(); e.stopPropagation(); e.preventDefault(); }
  }, true);
  // the toolbar's Back / Next step the steps while they are open (the pop-up leaves the toolbar free; the sheet under it
  // does not move)
  window.addEventListener('click', e => {
    if (!S.open || !e.target || !e.target.closest) return;
    const n = e.target.closest('#next, #apNext, #sbar [data-sb="next"]'), b = !n && e.target.closest('#prev, #apPrev, #sbar [data-sb="prev"], #sbar [data-sb="back"]');
    if (!n && !b) return;
    e.stopPropagation(); e.preventDefault();
    if (e.target.closest('#sbar') && window.AwsajBar && window.AwsajBar.tapped && window.AwsajBar.tapped()) return;      // one press of the bar's button is one step (30 Dec: it was two)
    if (n) next(); else back();
  }, true);
  // a new slide or the sheet view: the steps close
  function watch() {
    if (!S.open) return;
    if (S.open.from === 'sheet') { if (P.nav.mode() !== 'sheet') close(true); return; }
    const sec = S.open.it.el.closest('section');
    if (P.nav.mode() !== 'slides' || (sec && !sec.classList.contains('on'))) close(true);
  }

  /* ---------------------------------------------------------------- the PDF (sheet) view (PROBSTEPS_SPEC "Where it plays")
     Steps in the corner button of each sheet problem with steps (probmenu.js places it). It never draws on the sheet:
     it opens the matching slide problem (the sheet's data-q is the slide problem's key, as regenbtns.js maps them) in
     the pop-up; a sheet problem with no slide problem is built from its own data (the lesson's paper item, its guide
     steps, its Regenerate match). */
  const SQ = /^(warm|pre|ido|wedo|youdo|exit|q|hw|mastery)-\d+$/;
  const SH = { items: {}, own: {} };
  const frames = () => (P && P.sheetPages ? P.sheetPages() : []).map(pg => pg && pg.el && pg.el.querySelector('iframe.hframe')).filter(Boolean);
  function sheetHost(q) {
    if (SH.doc) return SH.doc.querySelector(`[data-q="${q}"]`);       // a count from sheet.html itself (_sheetCount)
    for (const f of frames()) { const d = f.contentDocument; if (!d || !d.body) continue; const h = [...d.querySelectorAll('[data-q]')].find(x => x.dataset.q === q); if (h) return h; }
    return null;
  }
  // the sheet problem's own words and picture, in this page (no number badge, no tag, no answers)
  function sheetClone(host) {
    const c = document.importNode(host, true);
    c.querySelectorAll('.num, .dtag, .stars, .cgrid, .gapfill, .wline, .sqfb, .pp-n, .knote, .pp-kd').forEach(x => x.remove());
    const ans = [...c.querySelectorAll('[data-an]')].map(b => b.getAttribute('data-an')).filter(Boolean);
    c.querySelectorAll('[data-an]').forEach(b => b.removeAttribute('data-an'));
    c.querySelectorAll('.box, .pp-box').forEach(b => b.replaceWith(document.createTextNode(' □ ')));
    c.querySelectorAll('svg, img').forEach(x => x.removeAttribute('style'));
    c.removeAttribute('style');
    return { el: c, ans: ans.join(' ') };
  }
  // the steps item for a sheet problem: the slide problem's, else one from the sheet problem's data; null: none;
  // undefined: the sheet's pages are not there yet
  function sheetItem(q) {
    if (S.byQ[q]) return S.byQ[q];
    if (q in SH.items) return SH.items[q];
    if (!SQ.test(q) || !P) return null;
    let el, ans = '';
    const host = sheetHost(q);
    if (host) ({ el, ans } = sheetClone(host));
    else if (frames().length || !(P.sheetPages && P.sheetPages().length)) return undefined;
    else { el = document.createElement('div'); el.innerHTML = String((GP[q] || {}).intro || ''); }      // a PDF page: the guide's words
    const R2 = window.AwsajRegen || { list: [] }, m = (R2.list || []).find(x => x.q === q) || null;
    const paper = ownPaper(q) || (S.paperMap ? S.paperMap.get(normP(textOf(el, true))) || null : null), guide = guideSteps(q, false, { el, ans });
    return (SH.items[q] = m || paper || guide ? { q, el, kind: 'sheet', ans, tpl: null, m, guide, paper, sheet: true } : null);
  }
  function sheetList(qs0) {
    const qs = [...new Set((qs0 || ((P && P.sheetMap) || []).map(e => e.q)).filter(q => SQ.test(q)))], out = { with: [], without: [], waiting: [] };
    qs.forEach(q => { const it = sheetItem(q); (it === undefined ? out.waiting : it ? out.with : out.without).push(q); });
    out.slide = out.with.filter(q => !!S.byQ[q]); out.own = out.with.filter(q => !S.byQ[q]);
    out.buttons = document.querySelectorAll('#sheet .ps-sbtn').length;
    return out;
  }
  // Steps in the sheet problem's corner button (probmenu.js makes and places the menu)
  function placeSheet() {
    if (!P || !P.nav || P.nav.mode() !== 'sheet' || !P.sheetPages || !PM) return;
    const pages = P.sheetPages(), map = P.sheetMap || [], seen = new Set();
    map.forEach(e => {
      if (!SQ.test(e.q) || seen.has(e.q) || !pages[e.p] || !pages[e.p].el) return;
      seen.add(e.q);
      const el = PM.sheet(e.q); if (PM.has(el, 'steps')) return;
      const it = sheetItem(e.q); if (!it) return;
      const lb = String((GP[e.q] || {}).label || '').replace(/\s*★+$/, '');
      PM.add(el, 'steps', () => open(e.q, { btn: PM.corner(el) }), { cls: 'ps-btn ps-sbtn', data: { q: e.q }, tip: lb ? `Show me: how to solve ${lb}, one step at a time` : '' });
    });
  }

  /* ---------------------------------------------------------------- the Guide panel follows the steps (part 3)
     Each step has its own SAY / ASK / LOOK FOR lines for the Guide panel (guide3.js). A step's own say / ask / look
     (PAPER_ITEM_FORMAT steps, engine steps) come first. Else: SAY on every step (the step's note as a teacher sentence),
     ASK at the start of each part (asked before the step is shown), LOOK FOR once per part, on its first step (the part's
     result; a later part: stopping at the last part's result is the mistake). */
  const unSay = s => clean(s).replace(/^say:\s*/i, '').replace(/^[“"]+|[”"]+$/g, '').trim();
  const sentence = t => { t = String(t || '').trim(); return t && !/[.!?:]$/.test(t) ? t + '.' : t; };
  function teacherSay(s) {
    const t = clean(s.text).replace(/^step\s*\d+\s*[:.]\s*/i, ''), c = clean(s.change);
    if (!c || t.replace(/\s/g, '').includes(c.replace(/\s/g, ''))) return sentence(t);
    if (!t) return sentence(c);
    return /[.!?]$/.test(t) ? t + ' ' + sentence(c) : t.replace(/:$/, '') + ': ' + sentence(c);
  }
  const partRes = p => !p ? null : (p.vis || p.kind) === 'hops' ? (p.end != null ? p.end : p.hops && p.hops.length && !p.seq ? p.hops[p.hops.length - 1].to : p.ans) : p.r != null ? p.r : p.ans;
  const partCount = pl => pl.parts.length + (pl.model.check ? 1 : 0);
  /* Guide lines are checked (Tim, 11 Dec: "What is 8 + 8?" and "8 + 8 = 64" on an 8 × 8 card). The picture's part
     ("8 + 8" for 8 jumps of 8, "72 + 8" for a count up to 72 ÷ 8, "6 × " with no second number) is used only when its sign
     is one the problem or its steps use and its number sentence is true; else the problem's own number sentence (the
     "We find" line) and its answer. A part result is never shown with the answer in brackets. */
  const OPSY = { '+': '+', '-': '−', '*': '×', '/': '÷' };
  function opsOf(t) {
    t = String(t || ''); const o = new Set();
    if (/[×*]|\d\s*x\s*\d|\b(times|multipl|groups? of|lots of|rows? of|array|double)/i.test(t)) o.add('*');
    if (/[÷]|\b(divid|share|halve|half|groups? of|how many (?:groups|bags|boxes|packs|teams))/i.test(t)) o.add('/');
    if (/\+|\b(add|more than|more|altogether|total|sum|plus|in all|both|count on|double)\b/i.test(t)) o.add('+');
    if (/[−–]|\d\s+-\s+\d|\b(less|fewer|difference|left|take|subtract|minus|complement|change|rest|count back|how many more|remain)/i.test(t)) o.add('-');
    return o;
  }
  // "8 × 8" (or "") from the problem: the We find line, else the prompt; only one number sentence with one sign
  function probExpr(data) {
    const src = data.src; let g = ''; try { g = src.goal || goalOf(src); } catch (e) { }
    for (const t of [g, src.prompt]) {
      const m = new RegExp('(?:^|[^\\d.,/])(' + NUM + ')\\s*([+−×÷])\\s*(' + NUM + ')\\s*(?:=\\s*[?□]|\\?|[.]?\\s*$)').exec(clean(t).replace(/-(?=\s*\d)/g, '−'));
      if (m) { const op = { '+': '+', '−': '-', '×': '*', '÷': '/' }[m[2]], a = +m[1].replace(/,/g, ''), b = +m[3].replace(/,/g, '');
        return { t: `${fmt(a)} ${OPSY[op]} ${fmt(b)}`, op, v: calc(a, op, b) }; }
    }
    return null;
  }
  function partOK(data, p) {
    const t = partTitle(p), r = partRes(p); if (!t || !(typeof r === 'number' && isFinite(r))) return false;
    const m = new RegExp('^(' + NUM + ') ([+−×÷]) (' + NUM + ')$').exec(t.replace(/−(?=\d)/, '')); if (!m) return false;   // "6 × " has no second number
    const op = { '+': '+', '−': '-', '×': '*', '÷': '/' }[m[2]];
    if (!near(calc(+m[1].replace(/,/g, ''), op, +m[3].replace(/,/g, '')), r)) return false;   // "72 + 8 = 72" is not true
    const src = data.src, said = [src.prompt, src.goal, ...src.steps.map(x => (x.text || '') + ' ' + (x.change || '') + ' ' + (x.say || ''))].join(' ');
    return opsOf(said).has(op);                                                    // a + the problem and its steps never use: no
  }
  function stepGuide(data) {
    if (data.guide) return data.guide;
    const pl = data.plan, steps = data.src.steps, M = pl.M, NP = partCount(pl), ans = ansCore(data.src.answer), chk = pl.model.check;
    const at = []; for (let k = 0; k < M; k++) at.push(Math.max(k ? at[k - 1] : 0, Math.min(NP - 1, partOfStep(pl, k))));
    const num = x => x != null && typeof x === 'number' && !isNaN(x);
    const one = pl.parts.length === 1 && !chk, pe = probExpr(data), an = nums(ans), bare = /^\s*[\d,.]+\s*$/.test(ans);
    const peOK = pe && (!an.length || an.length === 1 && near(an[0], pe.v));          // the problem's sentence, true with its answer
    const right = i => {
      if (i >= pl.parts.length) return `${fmt(chk.a)} ${chk.sign} ${fmt(chk.b)}`;
      const p = pl.parts[i], t = partTitle(p), r = partRes(p), last = i === pl.parts.length - 1 && !chk;
      if (last && peOK && bare) return `${pe.t} = ${ans.trim()}`;
      if (partOK(data, p) && num(r) && (!last || !an.length || an.some(x => near(x, r)))) return `${t} = ${fmt(r)}`;
      return last ? ans : '';
    };
    const ask = i => {
      if (i >= pl.parts.length) return `Which is greater, ${fmt(chk.a)} or ${fmt(chk.b)}? Which sign goes between them?`;
      const p = pl.parts[i], t = partTitle(p), r = i > 0 ? partRes(pl.parts[i - 1]) : null, ok = partOK(data, p);
      if (i > 0 && chk) return t && ok ? `Now the other side. What is ${t}?` : 'Now the other side. What do we do first?';
      if (i > 0 && num(r)) return `We have ${fmt(r)}. What do we do next?` + (p.op === '+' || p.op === '-' ? ' Will we have more or less?' : '');
      if (one && peOK) return `What is ${pe.t}? What do we do first?`;
      return t && ok && (!one || !an.length || an.some(x => near(x, partRes(p)))) ? `What is ${t}? What do we do first?` : 'What do we do first?';
    };
    const mis = i => { if (i > 0 && i < pl.parts.length && !chk) { const r = partRes(pl.parts[i - 1]); if (num(r)) return `Stopping at ${fmt(r)}, the Part ${i} answer.`; } return ''; };
    return (data.guide = steps.map((s, k) => {
      const i = at[k], first = !k || at[k - 1] !== i;
      const own = { say: unSay(s.say || ''), ask: unSay(s.ask || ''), look: s.look && (s.look.right || s.look.mistake) ? { right: clean(s.look.right), mistake: clean(s.look.mistake) } : null };
      let look = own.look || (first ? { right: right(i), mistake: mis(i) } : null);
      if (look && !look.right && !look.mistake) look = null;
      const fs = t => typeof t === 'string' ? t.replace(/\s*\u2044\s*/g, '/') : t;
      if (look) look = { right: fs(look.right), mistake: fs(look.mistake) };
      return { step: k + 1, part: i + 1, first, say: fs(own.say || teacherSay(s)), ask: fs(own.ask || (first ? ask(i) : '')), look, own: !!(own.say || own.ask || own.look) };
    }));
  }
  function guideInfo(it, data) {
    const pl = data.plan, NP = partCount(pl);
    return { problem: it.q, label: String((GP[it.q] || {}).label || '').replace(/\s*★+$/, ''), total: pl.M, parts: NP, source: data.src.from,
      names: Array.from({ length: NP }, (_, i) => i >= pl.parts.length ? 'Check' : 'Part ' + (i + 1)),
      colors: Array.from({ length: NP }, (_, i) => i >= pl.parts.length ? C.done : NP > 1 ? C.part[i % 3] : C.given),
      steps: stepGuide(data) };
  }
  function guideOf(q) {
    const it = S.byQ[q] || (P && P.nav && P.nav.mode() === 'sheet' ? sheetItem(q) : null);
    if (!it) return Promise.resolve(null);
    return resolve(it).then(d => d ? guideInfo(it, d) : null, () => null);
  }
  // the problem on screen with steps (the open one, else the slide's one problem or the picked one; the sheet's problem)
  function current() {
    if (S.open) return S.open.it.q;
    if (!P || !P.nav) return null;
    let cp = null; try { cp = P.currentProblem && P.currentProblem(); } catch (e) { }
    const key = cp && cp.key ? String(cp.key).replace(/^prereq-/, 'pre-') : '';
    if (P.nav.mode() === 'sheet') return key && sheetItem(key) ? key : null;
    if (P.nav.mode() !== 'slides') return null;
    if (key) return S.byQ[key] ? key : null;
    const sec = P.slides[P.nav.cur()]; if (!sec) return null;
    const here = S.list.filter(it => sec.contains(it.el));
    return (here.find(it => it.el === sec) || here.find(it => it.el.classList.contains('picked')) || (here.length === 1 ? here[0] : null) || {}).q || null;
  }
  // step n (1, 2, 3 ...) of the whole walk: Make it, See it, Write it, Know it
  function goAt(n) {
    const st = S.open; if (!st) return state();
    const P1 = st.pre && window.AwsajCPA ? st.pre.lines.length : 0, M = st.data.plan.M;
    if (n <= P1) { st.kn = false; st.pi = Math.max(0, n - 1); st.first = false; showPre(st); return state(); }
    if (P1 && n > P1 + M || st.short && n > P1 + M && st.know) { showKnow(st); return state(); }
    return go(n - P1);
  }
  function go(k) { if (S.open) { S.open.pi = -1; S.open.kn = false; if (S.open.short) shGroup(S.open, shOf(S.open, (+k || 1) - 1), false); else show(S.open, (+k || 1) - 1); } return state(); }

  window.AwsajSteps = {
    forget: q => { ['words', 'inv', 'skipped', 'rebuilt', 'picBad', 'bars', 'facts', 'unfitWhy'].forEach(k => { if (S[k] && typeof S[k] === 'object') delete S[k][q]; }); },   // the problem has new numbers (newnums.js)
    open: (q, o) => open(q, o), next, back, startOver, close: () => close(), state, go, goAt,
    card: () => { const st = S.open; return st && st.short && st.shN ? { at: st.shAt, of: st.shN } : null; },   // the step count the shorter window shows: some of its cards hold two steps (guide3.js says the same count)
    _ask: askOf, _askMask: askMask, _col: colPic, _picTexts: picTexts, _fitQ: fitQ, _showPre: () => { if (S.open && S.open.pi >= 0) showPre(S.open); },
    _know: () => { const st = S.open; if (st && st.pre && window.AwsajCPA) showKnow(st); },   // cpa.js: the Know it chip   // cpa.js: a stage chip inside the Steps
    guide: q => guideOf(q), current,
    // the problem's words on one line, for the large tool window (aplus.js): { n: its number, html }
    line: q => { const it = S.byQ[q] || (P && P.nav && P.nav.mode() === 'sheet' ? sheetItem(q) : null); return it ? resolve(it).then(d => d && !d.src.example ? { n: shortNum(it), html: lineHTML(d.src) } : null, () => null) : Promise.resolve(null); },
    has: q => !!(S.byQ[q] || SH.items[q]), sheet: () => sheetList(),
    // counts from a sheet.html document (no sheet view needed): {with, without, slide, own}
    _sheetCount: doc => { const keep = SH.items; SH.items = {}; SH.doc = doc; try { return sheetList([...doc.querySelectorAll('[data-q]')].map(x => x.dataset.q)); } finally { SH.doc = null; SH.items = keep; } },
    hidden: () => Object.assign({}, S.hidden), skipped: () => Object.assign({}, S.skipped), words: () => Object.assign({}, S.words), rebuilt: () => Object.assign({}, S.rebuilt || {}),
    _resolve: q => S.byQ[q] ? resolve(S.byQ[q]).then(d => d ? { inv: (S.inv || {})[q] || '', invSkip: d.src.invSkip || '', key: d.src.example ? '' : String((d.src.keys || [])[0] || ansCore(d.src.pageAns || '')), from: d.src.from, vis: d.model.kind === 'parts' ? d.model.parts.map(x => x && x.vis).join('+') : d.model.kind } : null, () => null) : Promise.resolve(null),
    _boxes: q => S.byQ[q] ? resolve(S.byQ[q]).then(d => d ? { a: d.src.answer, p: d.src.prompt, an: (d.it.boxes || []).map(b => b.an || ''), v: (d.it.boxes || []).map((b, i) => String(ansVal(d, i) || '')) } : null, () => null) : Promise.resolve(null),
    // what every step asks before it answers (checks): {prompt, answer, steps: [{t, ask}]}
    _why: q => S.byQ[q] ? resolve(S.byQ[q]).then(d => d ? String(d.src.why || '') : '', () => '') : Promise.resolve(''),
    _node: q => S.byQ[q] ? nodeOf(S.byQ[q]) : null, _headTok: headTok, _picTok: picTok, _isLine: isLine, _adds: adds, _head: async q => { const it = S.byQ[q], w = await writeOf(q), t = w && w.ask ? askLine(w.ask, []).replace(/<[^>]*>/g, ' ') : headWords(it, textOf(nodeOf(it))); return { text: t, pics: headPics(it, t) }; },   // the check of the problem line (lessons/_kit/steps_head_check.js)
    _asks: q => S.byQ[q] ? resolve(S.byQ[q]).then(d => d ? { prompt: d.src.prompt, answer: d.src.answer, steps: d.src.steps.map((x, k, A) => ({ t: x.text, ask: x.decide ? null : askAt(A, k, d.src, 0) })) } : null, () => null) : Promise.resolve(null),
    picBad: () => Object.assign({}, S.picBad || {}), bars: () => Object.assign({}, S.bars || {}), facts: () => Object.assign({}, S.facts || {}),
    unfit: () => S.unfit.slice(), unfitWhy: () => Object.assign({}, S.unfitWhy), guideNew: () => S.guideNew.slice(), dropped: () => S.dropped.slice(),
    list: () => S.list.map(it => ({ q: it.q, kind: it.kind, sources: [it.m ? 'engine' : '', it.paper ? 'paper' : '', it.guide ? 'guide' : ''].filter(Boolean) })),
    _type: q => S.byQ[q] ? shortType((S.byQ[q].el.awsajQ = q, S.byQ[q])) : '', _short: q => !!S.byQ[q] && shortOn(AwsajSteps._type(q)), _model: src => buildModel(src), _plan: (m, s) => plan(m, s), _round: { tasks: rpTasks, item: rpItem, model: roundModel }, _pic: el => picOf(el), _item: q => S.byQ[q], _boxes: async q => { const it = S.byQ[q], d = await resolve(it), P = String(d.src.prompt || ''); return { P, keyed: (it.boxes || []).map(b => b && b.an || ''), v: [...P.matchAll(/□/g)].map((_, i) => ansVal(d, i)) }; }, colors: C, ready: false
  };

  /* ---------------------------------------------------------------- start */
  // the shared clock drawing (lessons/paper/clock.js: lessons/_kit is not on the live site), for the clock steps
  if (!window.AwsajClock && DIR) { try { const sc = document.createElement('script'); sc.src = DIR + '../paper/clock.js'; sc.async = true; document.head.appendChild(sc); } catch (e) { } }
  // the shape library (shapes3d.js): the shape counting Steps
  if (!window.AwsajShapes && DIR) { try { const sc = document.createElement('script'); sc.src = DIR + 'shapes3d.js'; sc.async = true; document.head.appendChild(sc); } catch (e) { } }
  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer; PM = window.AwsajProbMenu;
    const R = window.AwsajRegen;
    if (!(P && P.nav && P.slides && PM && PM.ready && ((R && R.ready) || !L.id) && (window.AwsajShapes || tries > 60)) && tries++ < 300) return setTimeout(wait, 50);
    if (!P || !P.nav || !P.slides || !PM) return;
    GP = L.guideProblems || {};
    const at = places(), R2 = window.AwsajRegen || { list: [] };
    Object.keys(at).forEach(key => {
      const pl = at[key]; if (!pl || !pl.el) return;
      const q = key.replace(/^prereq-/, 'pre-');
      const m = (R2.list || []).find(x => x.q === q && x.cl);
      const it = { q, el: pl.el, kind: pl.kind, ans: pl.ans || '', ansEl: pl.ansEl || null, tpl: pl.tpl || null, m: m || null, guide: guideSteps(q, false, pl), paper: ownPaper(q) };
      it.ask = window.AwsajAsk(q);
      S.byQ[q] = it; S.list.push(it);
    });
    const finish = async () => {
      // no steps in the lesson itself, but checked ones with pictures (or "show": true) in steps-write: they are its source (resolve reads them first)
      for (const it of S.list) if (!(it.m || it.guide || it.paper)) { const w = await writeOf(it.q); it.write = !!(w && (w.pic || w.show || L.paper) && (w.steps || []).length); }
      S.list = S.list.filter(it => { if (it.m || it.guide || it.paper || it.write || ownSrc(it)) return true; delete S.byQ[it.q]; return false; });
      S.list.forEach(placeButton);
      window.AwsajSteps.ready = true;
      pruneLater();
      try { window.dispatchEvent(new Event('probsteps:ready')); } catch (e) { }
      sizeOwn();
      const mo = new MutationObserver(() => setTimeout(() => { watch(); sizeOwn(); }, 30));
      P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
      mo.observe(document.body, { attributes: true, attributeFilter: ['class'] });
      window.addEventListener('resize', () => setTimeout(() => { sizeOwn(); placeSheet(); if (S.open) { placePop(S.open); layoutSide(S.open); sizeInk(S.open); into(S.open); } }, 120));
      setInterval(() => { sizeOwn(); placeSheet(); if (S.open) placePop(S.open); }, 700);
      new MutationObserver(() => setTimeout(placeSheet, 60)).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    };
    // the papers: an item whose words are this problem's words
    loadPapers().then(map => {
      S.paperMap = map;
      if (map.size) S.list.forEach(it => { const k = normP(textOf(it.tpl ? (() => { const d = document.createElement('div'); d.appendChild(it.tpl.content.cloneNode(true)); return d; })() : it.el, true)); const hit = map.get(k); if (hit) it.paper = hit; });
      finish();
    }, finish);
  })();
})();
