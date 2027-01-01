/* The Google Form version of an assessment question (Tim, 24 Dec). The paper never changes: this reads the question from
   items.json and says how it is asked on a Form. One answer in each box, and the picture is on every box.
     AwsajForms.boxes(item, own, pics) -> [{ q, type: 'text' | 'choice' | 'many', options, keys, rows, image }], or null = stays on paper
   rows = only on boxes that belong together (? × ? = 12): the right ways to type this box in each accepted row; set = a list in any order.
   lessons/student/form-scores.js marks the answers.
   own = lessons/tests/form-own.json, written by hand for the questions a computer cannot mark as they stand (Circle, Match ...).
   pics = lessons/tests/form-pictures/pictures.json { question id: picture }: cut from the paper (lessons/_kit/form_question_pictures.py).
   Fractions are always stacked (Tim, 24 Dec), and Google's text cannot do that. So a question with a fraction keeps its math in the picture,
   the line above has words only, and box.alt says it all for a screen reader. look(item, own) tells form_question_pictures.js what to put in the picture.
   Works in the browser and in node (lessons/_kit/handoff/team/tests/form_questions_test.js). */
(function (root) {
  'use strict';
  const tidy = s => String(s == null ? '' : s).replace(/\s+/g, ' ').trim(), BLANK = /\([a-z]\) ?_{3,}/g, LOOSE = /\([a-z]\)( ?_{3,})?/g, ORD = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th'];
  const ORDER = / ?Type (the answers|them|the \d+ [a-z]+) in order,? with a ; between them\.?/i;
  // an answer that is one of a few signs or words is chosen, not typed
  const SETS = [['Yes', 'No'], ['True', 'False'], ['<', '>', '='], ['+', '−', '×', '÷'], ['odd', 'even'], ['past', 'to']], PLACE = /Type ((top|left)(, middle)? or (bottom|right))( for each one)?\./, place = w => { const m = PLACE.exec(w || ''); return m ? [m[2]].concat(m[3] ? ['middle'] : [], m[4]) : []; };
  const pick = (b, words) => { const o = b.type === 'text' && b.keys.length && [place(words), /\bangle/.test(words) ? ['acute', 'right', 'obtuse'] : [], /point|move/.test(words) ? ['left', 'right', 'up', 'down'] : []].concat(SETS).find(s => s.includes(b.keys[0])); return o ? Object.assign(b, { type: 'choice', options: o, keys: [b.keys[0]], q: b.q.replace(/Type (Yes or No|True or False|<, > or =|odd or even|\+ or −)/g, 'Choose $1').replace(/\bWrite (?=<|odd)/g, 'Choose ').replace(/\bCircle(?= True|\.$)/, 'Choose').replace(PLACE, 'Choose $1.').replace(/Type (left, right, up or down)/, 'Choose $1').replace(/^Circle (?=.* Which one\?)/, 'Find ').replace(/Type past or to:/, 'Choose past or to:') }) : b; };
  const ask = s => tidy(s).replace(/ Circle it\.$/, '').replace(/([^.?]*_{3,})(?: \1)+/, '$1').replace(/\([a-z]\) ?_{3,}( ?\/$)?/g, '?').replace(/_{3,}( ?_{3,})*/g, '___').replace(/(\? )?___/g, (m, b) => (b ? m : '?'));
  const choose = s => tidy(s).replace(/\bCircle\b(?=\.| [a-z(<>=]| True)/g, 'Choose').replace(/\bWrite (?=<|odd)/g, 'Choose ');

  // 2 ninths is not "2": the name of a fraction's parts is not a unit that may be left out
  const PART = /^(?:half|halves|thirds?|fourths?|quarters?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|elevenths?|twelfths?|hundredths?|thousandths?)\b/i;
  // the ways a student may type a right answer: with or without commas, spaces, the unit, a leading 0
  function ways(a) {
    a = tidy(a); const out = new Set([a]), add = f => [...out].forEach(x => { const y = tidy(f(x)); if (y) out.add(y); });
    if (/^\d{1,3}(,\d{3})*(\.\d+)?$|^\d+(\.\d+)?$/.test(a)) { add(x => x.replace(/,/g, '')); if (/^\d{4,}$/.test(a)) add(x => x.replace(/\B(?=(\d{3})+$)/g, ',')); if (/^0\.\d/.test(a)) add(x => x.slice(1)); }
    const u = /^((?:QR )?-?[\d,]+(?:\.\d+)?(?: \d+\/\d+)?) ?([a-zA-Z°%][a-zA-Z°²³%. ]*)$/.exec(a); if (u && !/^[ap]\.?m/.test(u[2]) && !PART.test(u[2])) { out.add(u[1]); out.add(u[1].replace(/,/g, '')); out.add(u[1].replace(/,/g, '') + ' ' + u[2]); out.add(u[1] + u[2]); }
    if (/^QR /.test(a)) { out.add(a.slice(3)); out.add(a.slice(3).replace(/,/g, '')); }
    if (/^\d{1,2}:\d\d/.test(a)) { add(x => x.replace(/^0(?=\d:)/, '')); if (/[ap]\.m\.$/.test(a)) { add(x => x.replace(/ ?([ap])\.m\.$/, ' $1m')); add(x => x.replace(/ ([ap]m)$/, '$1')); add(x => x.replace(/ ?[ap]\.?m\.?$/, '')); } }
    if (/^\(.*,.*\)$/.test(a)) { add(x => x.replace(/, /g, ',')); add(x => x.replace(/[()]/g, '')); }
    if (/[+×÷−=]/.test(a)) { if (!/\d \d+\//.test(a)) add(x => x.replace(/ /g, '')); add(x => x.replace(/−/g, '-').replace(/×/g, 'x')); }
    if (/^−/.test(a)) add(x => x.replace(/−/g, '-'));
    const w = /^(multiply|divide) by (\d+)$|^(add|subtract|take away) (\d+)$/i.exec(a); if (w) { const m = w[2] || w[4]; ({ multiply: ['×', 'x', '*', 'times'], divide: ['÷', '/'], add: ['+', 'plus'], subtract: ['−', '-', 'minus'], 'take away': ['−', '-', 'minus'] })[(w[1] || w[3]).toLowerCase()].forEach(g => { out.add(g + ' ' + m); out.add(g + m); }); }
    if (/[a-z]-[a-z]|[a-z],/.test(a)) { add(x => x.replace(/,/g, '')); add(x => x.replace(/-/g, ' ')); }
    const r = /^(\d[\d,]*) ?r ?(\d+)$/i.exec(a); if (r) [' r ', ' r', 'r', 'r ', ' R ', ' R', 'R', ' remainder '].forEach(x => out.add(r[1] + x + r[2]));      // 7 r 4, 7 r4, 7r4
    if (/, /.test(a) && !/^\(/.test(a)) add(x => x.replace(/, /g, ','));      // a list typed with no spaces
    return [...out];
  }
  // the answers of the paper's key that fit the boxes one by one. 3 × 4 and 4 × 3 are both right, so each box takes what the key takes
  // in its place. A question that names the order ("smallest first") takes that order only, in any way of writing it; "?" is never an answer
  const INORDER = /smallest|least|greatest|largest|shortest|longest|lightest|heaviest|ascending|descending|in order of/i, bare = x => { const t = x.toLowerCase().replace(/[\s,]/g, '').replace(/−/g, '-').replace(/^(a|an|the)(?=[a-z]{4})/, ''), m = /^(\d*\.?\d+)(?:\/(\d+))?[a-z]*$/.exec(t); return m ? String(+(m[1] / (m[2] || 1)).toFixed(6)) : t; };
  function rowsOf(it, many) {
    const said = tidy(it.prompt + ' ' + (it.form_prompt || '')).replace(/Type the answers in order[^.]*\./g, ''), same = INORDER.test(said) && many.map(bare).join();
    return [many].concat((it.accept || []).map(x => tidy(x).split(/\s*;\s*/).filter(Boolean)).filter(r => r.length === many.length && !r.includes('?') && (!same || r.map(bare).join() === same)));
  }
  const perBox = rows => rows[0].map((k, i) => [...new Set(rows.map(r => r[i]))]);
  // which boxes belong together: 3 and 4 or 4 and 3 for ? × ? = 12, but not 3 and 3. The right answer of such a box depends on the other box
  const size = x => { const m = /^(\d+) (\d+)\/(\d+)$/.exec(tidy(x)); return m ? String(+(+m[1] + m[2] / m[3]).toFixed(6)) : bare(x); };
  // the same answer in other words is no other answer: 13 and "( ) = 13", 4 and four, True and T
  const SIGN = { add: '+', plus: '+', subtract: '-', minus: '-', times: '×', multiply: '×', x: '×', divide: '÷' }, NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'], parts = x => ' ' + (tidy(x).toLowerCase().replace(/(\d),(?=\d{3})/g, '$1').replace(/−/g, '-').match(/\d+(\.\d+)?|[a-z]+|[<>=+÷×-]/g) || []).filter(t => t !== 'by').map(t => (NUM.includes(t) ? NUM.indexOf(t) : SIGN[t] || t)).join(' ') + ' ';
  const alike = (x, first) => size(x) === size(first) || parts(x).includes(parts(first)) || /^[tfyn]$/i.test(x) && x[0].toLowerCase() === first[0].toLowerCase();
  function together(rows) {
    const V = rows.map(r => r.map((x, i) => (alike(x, rows[0][i]) ? size(rows[0][i]) : size(x)))), kinds = f => new Set(V.map(f)).size;
    return rows[0].map((k, i) => { const own = kinds(r => r[i]); return own > 1 && kinds(r => r.join('|')) < own * kinds(r => r.filter((x, j) => j !== i).join('|')); });
  }

  // a question with several blanks: the words before the blanks, then the line of the one blank that is asked for
  function split(it, ans) {
    let line = tidy(it.form_prompt).replace(ORDER, '').replace(/,? in order, with a ; between them/i, '').replace(/Type a ; between .*$/i, '').replace(/(For \([a-z]\), type|Type) \+ or −( for the signs? [^.]*)?\./g, '').trim(), head = tidy(it.prompt);
    if (line.startsWith(head)) line = line.slice(head.length).trim(); else head = '';
    let marks = [...line.matchAll(BLANK)], B = BLANK; if (marks.length !== ans.length) { B = LOOSE; marks = [...line.matchAll(B)]; }
    if (marks.length !== ans.length) return ans.length > 9 ? null : ans.map((_, i) => `${head || line} Type the ${ORD[i]} answer.`);
    // one blank each and a sum or a name of its own: ask that piece alone
    const cut = marks.map((m, i) => line.slice(i ? marks[i - 1].index + marks[i - 1][0].length : 0, m.index + m[0].length)), rest = line.slice(marks[marks.length - 1].index + marks[marks.length - 1][0].length);
    const alone = !/[a-zA-Z0-9<>=+×÷−/-]/.test(rest) && cut.every(c => /(=|:|→|\bis|than) ?\([a-z]\)/.test(c)) && cut.every(c => /^[\s,;.·]*(and )?[A-Z0-9[(−]/.test(c.replace(B, '')))
      && cut[0].length - Math.max(...cut.slice(1).map(c => c.length)) < 15;       // a longer first piece holds words that every part needs
    return marks.map((m, i) => {
      const own = alone ? cut[i].replace(/^[\s,;.·]+(and )?/, '').replace(B, '?') : marks.reduceRight((s, x, k) => s.slice(0, x.index) + (k === i ? '( ? )' : '___') + s.slice(x.index + x[0].length), line);
      return tidy(`${head} ${own}`);
    });
  }

  const picOf = (it, pics, part) => { const h = pics && (pics[it.id + '/' + part] || pics[it.id]); return h ? `/lessons/tests/form-pictures/img/${h}.png` : ''; };
  const FRAC = /\d ?\/ ?\d|_ ?\/|\/ ?_|\) ?\/|\/ ?\(|\? ?\/|\/ ?\?/, AB = 'abcdefghi';
  // what the picture of a question must show: { words: the question is in it, opts: the choices are, with letters, parts: [{ q, options }] a picture for each box, letters: how many boxes get a letter }
  function look(it, own) {
    const b = raw(it, own), hand = own && (own['#' + it.id] || own[it.prompt + ' | ' + (it.answer_full || it.paper_answer)]); if (!b) return null;
    const opts = b.some(x => (x.options || []).some(o => FRAC.test(o))); if (!opts && !b.some(x => FRAC.test(x.q) || FRAC.test(x.keys[0]))) return { frac: false };
    const said = b.some(x => FRAC.test(x.q)) || opts;
    return { frac: true, words: FRAC.test(it.prompt), opts, letters: b.length > 1 && !hand ? b.length : 0, parts: hand && said ? b.map(x => ({ q: x.q, options: opts ? x.options : null })) : null, all: b.map(x => ({ q: x.q, options: opts ? x.options : null })) };
  }
  // the words on the Form when the picture holds the fractions
  const plain = (it, own, pics, b) => {
    const L = look(it, own); if (!L || !L.frac) return b;
    return b.map((x, i) => {
      const own1 = !!(pics && pics[it.id + '/' + i]), inPic = own1 || L.words, y = Object.assign({}, x, { alt: x.q + (L.opts && x.options ? ' ' + x.options.map((o, k) => AB[k] + ') ' + o.replace(/^[a-z]\) ?/, '')).join(', ') : '') }), key = x.keys[0];
      const word = x.type === 'text' ? 'Type' : 'Choose', blue = own1 && /(^|[ (/])\?(?=[ ).,/]|$)/.test(x.q), head = ask(choose(it.prompt)).replace('Circle Yes', 'Choose Yes');
      if (own1) y.q = `Read the question in the picture. ${word} the answer${blue ? ' for the blue box' : ''}.`;
      else if (FRAC.test(x.q)) y.q = (inPic ? 'Read the question in the picture.' : head) + (L.letters ? ` ${word} the answer for box ${AB[i]}.` : x.type === 'text' || /Choose/.test(inPic ? '' : head) ? '' : ' Choose the answer.');
      if (L.opts && x.options) { const at = o => AB[x.options.indexOf(o)]; y.options = x.options.map(at); y.keys = x.keys.map(at); }
      if (x.type === 'text' && /\d\/\d/.test(key)) y.q = y.q.replace(/ ?Type (the|a) (fraction|mixed number)s? (like this:|with a \/)[^.]*\./g, '').replace(/ Type the answer\.$/, '') + (/,/.test(key) ? ' For each fraction, type the top number, then /, then the bottom number.' : /\d \d+\/\d/.test(key) ? ' Type the whole number, a space, the top number, then /, then the bottom number.' : ' Type the top number, then /, then the bottom number.');
      return y;
    });
  };
  const boxes = (it, own, pics) => { const b = raw(it, own); return b && ('boxes' in it ? b : plain(it, own, pics, b)).map((x, i) => Object.assign(x, { image: picOf(it, pics, i) })); };
  function raw(it, own) {
    if ('boxes' in it) return it.boxes && it.boxes.map(b => (b.type === 'text' ? Object.assign({}, b, { keys: [...new Set(b.keys.flatMap(ways))] }) : b));   // a list written for the Form: lessons/_kit/minimal_tests/forms.py
    if (/^answers vary/i.test(it.answer_full || it.answer || '')) return null;               // no key: the teacher marks it on paper
    const hand = own && (own['#' + it.id] || own[it.prompt + ' | ' + (it.answer_full || it.paper_answer)]), withPic = a => a.map(b => pick(Object.assign({}, b), it.form_prompt)).map(b => (b.type === 'text' ? Object.assign(b, { keys: [...new Set(/\bcommas\b/.test(it.prompt) ? b.keys.slice(0, 1) : b.keys.flatMap(ways))].filter((k, i) => !i || /\d/.test(b.keys[0]) || !/^[\d:.,]+$/.test(k)) }) : b));
    if (hand) return withPic(hand);
    const a = tidy(it.answer), many = a.split(/\s*;\s*/).filter(Boolean), opts = (it.choices || []).map(tidy);
    if (!a || /\(Teacher: check/.test(it.form_prompt) || /^any\b/i.test(a)) return null;
    if (opts.length) {
      if (new Set(opts).size !== opts.length) return null;
      const ands = a.split(/\s+and\s+/), keys = opts.includes(a) ? [a] : ands.length > 1 && ands.every(k => opts.includes(k)) ? ands : many; if (!keys.every(k => opts.includes(k))) return null;
      return withPic([{ q: ask(choose(it.form_prompt || it.prompt)), type: keys.length > 1 || /\ball the\b/i.test(it.prompt) ? 'many' : 'choice', options: opts, keys }]);
    }
    if (many.length > 1 && /from (smallest|least|greatest|largest) to/i.test(it.form_prompt) && !/\([a-z]\)/.test(it.form_prompt)) return withPic([{ q: tidy(it.form_prompt).replace(/with a ; between them/, 'with a comma between them'), type: 'text', keys: [many.join(', '), many.join(','), many.join(' '), many.join('; '), many.join(';')] }]);
    if (many.length > 1) { const q = split(it, many); const rows = rowsOf(it, many), K = perBox(rows), T = together(rows); return q && withPic(many.map((k, i) => ({ rows: T[i] ? rows.map(r => ways(r[i])) : undefined, q: q[i].replace(/Type r for the remainder\./, m => (/ r /.test(k) ? 'Type r for the remainder, like ' + (k === '5 r 1' ? '4 r 1' : '5 r 1') + '.' : '')).trim(), type: 'text', keys: K[i] }))); }
    return withPic([{ q: ask(tidy(it.form_prompt || it.prompt).replace(ORDER, '')).replace(/\bCircle(?= how many| the number\b)/, 'Type'), type: 'text', keys: [a].concat((it.accept || []).map(tidy).filter(Boolean)) }]);
  }

  // one assessment paper: every question with its number, and the ones that stay on paper
  function form(items, own, pics) {
    const on = [], paper = [];
    items.forEach(it => { const b = it.picture && !(it.choices || []).length && !picOf(it, pics, 0) ? null : boxes(it, own, pics); if (!b) { paper.push(it.n); return; } b.forEach((x, i) => on.push(Object.assign({ of: it.n, n: it.n + (b.length > 1 ? String.fromCharCode(97 + i) : '') }, x))); });
    return { on, paper };
  }
  // the papers of one items.json by the name of their file: { 'standard-pre': items } (a domain's are just pre and post), in the order and with the numbers they have on paper (Part 1 comes first)
  function papers(d) {
    const out = {}, add = (k, P) => { out[k] = (P.part1_items && d.part1 ? d.part1.items : []).concat(P.items || [], ...(P.sections || []).map(s => s.items || [])).map((it, i) => Object.assign({}, it, { n: i + 1 })); };
    if (d.versions) Object.entries(d.versions).forEach(([v, V]) => Object.entries(V.forms || {}).forEach(([f, P]) => add(d.kind === 'quiz' || v === 'domain' ? f : v + '-' + f, P))); else Object.entries(d.forms || {}).forEach(([f, P]) => add(f, P));
    return out;
  }
  const api = { boxes, look, FRAC, form, papers, picOf, ways }; if (typeof module === 'object' && module.exports) module.exports = api; else root.AwsajForms = api;
})(typeof window === 'undefined' ? globalThis : window);
