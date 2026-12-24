/* The Google Form version of an assessment question (Tim, 24 Dec). The paper never changes: this reads the question from
   items.json and says how it is asked on a Form. One answer in each box, and the picture is on every box.
     AwsajForms.boxes(item, own, pics) -> [{ q, type: 'text' | 'choice' | 'many', options, keys, image }], or null = stays on paper
   own = lessons/tests/form-own.json, written by hand for the questions a computer cannot mark as they stand (Circle, Match ...).
   pics = lessons/tests/quiz-pictures/pictures.json: the weekly quizzes keep their pictures there, not in items.json.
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

  // the ways a student may type a right answer: with or without commas, spaces, the unit, a leading 0
  function ways(a) {
    a = tidy(a); const out = new Set([a]), add = f => [...out].forEach(x => { const y = tidy(f(x)); if (y) out.add(y); });
    if (/^\d{1,3}(,\d{3})*(\.\d+)?$|^\d+(\.\d+)?$/.test(a)) { add(x => x.replace(/,/g, '')); if (/^\d{4,}$/.test(a)) add(x => x.replace(/\B(?=(\d{3})+$)/g, ',')); if (/^0\.\d/.test(a)) add(x => x.slice(1)); }
    const u = /^((?:QR )?-?[\d,]+(?:\.\d+)?(?: \d+\/\d+)?) ?([a-zA-Z°%][a-zA-Z°²³%. ]*)$/.exec(a); if (u && !/^[ap]\.?m/.test(u[2])) { out.add(u[1]); out.add(u[1].replace(/,/g, '')); out.add(u[1].replace(/,/g, '') + ' ' + u[2]); out.add(u[1] + u[2]); }
    if (/^QR /.test(a)) { out.add(a.slice(3)); out.add(a.slice(3).replace(/,/g, '')); }
    if (/^\d{1,2}:\d\d/.test(a)) { add(x => x.replace(/^0(?=\d:)/, '')); if (/[ap]\.m\.$/.test(a)) { add(x => x.replace(/ ?([ap])\.m\.$/, ' $1m')); add(x => x.replace(/ ([ap]m)$/, '$1')); add(x => x.replace(/ ?[ap]\.?m\.?$/, '')); } }
    if (/^\(.*,.*\)$/.test(a)) { add(x => x.replace(/, /g, ',')); add(x => x.replace(/[()]/g, '')); }
    if (/[+×÷−=]/.test(a)) { if (!/\d \d+\//.test(a)) add(x => x.replace(/ /g, '')); add(x => x.replace(/−/g, '-').replace(/×/g, 'x')); }
    if (/^−/.test(a)) add(x => x.replace(/−/g, '-'));
    const w = /^(multiply|divide) by (\d+)$|^(add|subtract|take away) (\d+)$/i.exec(a); if (w) { const m = w[2] || w[4]; ({ multiply: ['×', 'x', '*', 'times'], divide: ['÷', '/'], add: ['+', 'plus'], subtract: ['−', '-', 'minus'], 'take away': ['−', '-', 'minus'] })[(w[1] || w[3]).toLowerCase()].forEach(g => { out.add(g + ' ' + m); out.add(g + m); }); }
    if (/[a-z]-[a-z]|[a-z],/.test(a)) { add(x => x.replace(/,/g, '')); add(x => x.replace(/-/g, ' ')); }
    return [...out];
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

  const picOf = (it, pics) => it.image || (pics && pics[it.id] ? `/lessons/tests/quiz-pictures/img/${pics[it.id]}.png` : '');
  function boxes(it, own, pics) {
    const hand = own && (own['#' + it.id] || own[it.prompt + ' | ' + (it.answer_full || it.paper_answer)]), withPic = a => a.map(b => Object.assign({ image: picOf(it, pics) }, pick(Object.assign({}, b), it.form_prompt))).map(b => (b.type === 'text' ? Object.assign(b, { keys: [...new Set(/\bcommas\b/.test(it.prompt) ? b.keys.slice(0, 1) : b.keys.flatMap(ways))] }) : b));
    if (hand) return withPic(hand);
    const a = tidy(it.answer), many = a.split(/\s*;\s*/).filter(Boolean), opts = (it.choices || []).map(tidy);
    if (!a || /\(Teacher: check/.test(it.form_prompt) || /^any\b/i.test(a)) return null;
    if (opts.length) {
      if (new Set(opts).size !== opts.length) return null;
      const ands = a.split(/\s+and\s+/), keys = opts.includes(a) ? [a] : ands.length > 1 && ands.every(k => opts.includes(k)) ? ands : many; if (!keys.every(k => opts.includes(k))) return null;
      return withPic([{ q: ask(choose(it.form_prompt || it.prompt)), type: keys.length > 1 || /\ball the\b/i.test(it.prompt) ? 'many' : 'choice', options: opts, keys }]);
    }
    if (many.length > 1 && /from (smallest|least|greatest|largest) to/i.test(it.form_prompt) && !/\([a-z]\)/.test(it.form_prompt)) return withPic([{ q: tidy(it.form_prompt).replace(/with a ; between them/, 'with a comma between them'), type: 'text', keys: [many.join(', '), many.join(','), many.join(' '), many.join('; '), many.join(';')] }]);
    if (many.length > 1) { const q = split(it, many); return q && withPic(many.map((k, i) => ({ q: q[i], type: 'text', keys: [k] }))); }
    return withPic([{ q: ask(tidy(it.form_prompt || it.prompt).replace(ORDER, '')).replace(/\bCircle(?= how many| the number\b)/, 'Type'), type: 'text', keys: [a].concat((it.accept || []).map(tidy).filter(Boolean)) }]);
  }

  // one assessment paper: every question with its number, and the ones that stay on paper
  function form(items, own, pics) {
    const on = [], paper = [];
    items.forEach(it => { const b = it.picture && !picOf(it, pics) ? null : boxes(it, own, pics); if (!b) { paper.push(it.n); return; } b.forEach((x, i) => on.push(Object.assign({ n: it.n + (b.length > 1 ? String.fromCharCode(97 + i) : '') }, x))); });
    return { on, paper };
  }
  // the papers of one items.json by the name of their file: { 'standard-pre': items } (a domain's are just pre and post), in the order and with the numbers they have on paper (Part 1 comes first)
  function papers(d) {
    const out = {}, add = (k, P) => { out[k] = (P.part1_items && d.part1 ? d.part1.items : []).concat(P.items || [], ...(P.sections || []).map(s => s.items || [])).map((it, i) => Object.assign({}, it, { n: i + 1 })); };
    if (d.versions) Object.entries(d.versions).forEach(([v, V]) => Object.entries(V.forms || {}).forEach(([f, P]) => add(d.kind === 'quiz' || v === 'domain' ? f : v + '-' + f, P))); else Object.entries(d.forms || {}).forEach(([f, P]) => add(f, P));
    return out;
  }
  const api = { boxes, form, papers, picOf, ways }; if (typeof module === 'object' && module.exports) module.exports = api; else root.AwsajForms = api;
})(typeof window === 'undefined' ? globalThis : window);
