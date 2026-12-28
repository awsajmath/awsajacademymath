/* The scores of a Google Form, marked like the paper: 1 point for each question, and every box of the question must be right.
     AwsajScores.mark(items, own, pics, FORM, ANSWERS) -> { qs, students, standards, total }     (no page, no network: works in node too)
       items, own, pics = the site's own questions, key and pictures (form-questions.js); FORM, ANSWERS = what Google's forms.get and forms.responses.list give
       qs: [{ n, ccss, state: 'on' | 'paper' | 'other', boxes }]    'other' = not on this Form, or not the same question as on the paper now: left out
       students: [{ name, when, times, q: { n: true | false }, a: { n: [what the student typed] }, std: { code: { right, of, level } }, right, of, level }]
     AwsajScores.table(result, 'standard' | 'question') -> html
   At Target 80% or more, Approaching 60 to 79%, Emerging 59% or less. Nothing about a student is kept: the table is on the page and goes away with it.
   Tests: lessons/_kit/handoff/team/tests/form_scores_test.js */
(function (root) {
  'use strict';
  const F = root.AwsajForms || (typeof require === 'function' ? require('./form-questions.js') : null);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const same = s => String(s == null ? '' : s).replace(/\s+/g, ' ').trim().toLowerCase().replace(/[−–]/g, '-');
  const level = (right, of) => (!of ? '' : right / of >= 0.8 ? 'At Target' : right / of >= 0.6 ? 'Approaching' : 'Emerging');
  const list = s => same(s).split(/[\s,;]+/).filter(Boolean).sort().join();
  const hit = (keys, a) => keys.some(k => same(k) === same(a));

  // one box: does the student's answer fit? (a box that belongs with another one is looked at in question())
  function box(b, a) {
    if (b.type === 'many') return a.length === b.keys.length && b.keys.every(k => a.some(x => same(x) === same(k)));
    if (a.length !== 1 || !same(a[0])) return false;
    return b.set ? list(b.keys[0]) === list(a[0]) : hit(b.keys, a[0]);
  }
  function question(B, A) {
    const T = B.map((b, i) => [b, A[i]]).filter(x => x[0].rows); if (!B.every((b, i) => b.rows || box(b, A[i]))) return false;
    return !T.length || T[0][0].rows.some((_, r) => T.every(([b, a]) => a.length === 1 && hit(b.rows[r], a[0])));
  }

  function mark(items, own, pics, FORM, ANSWERS) {
    const f = F.form(items, own, pics), on = {}, at = {};
    f.on.forEach(b => (on[b.of] = on[b.of] || []).push(b));
    // the Form's own boxes by their number ("4a. ...")
    (FORM.items || []).forEach(x => { const q = x.questionItem && x.questionItem.question, m = /^\s*(\d+[a-z]?)\.\s+([^]*)$/.exec(x.title || ''); if (q && m && !at[m[1]]) at[m[1]] = { id: q.questionId, t: m[2], keys: (((q.grading || {}).correctAnswers || {}).answers || []).map(k => k.value) }; });
    // the same question as on the paper now? Its words are the same, or the Form holds the same answers. An answer that is not one of ours means the paper changed
    const fits = b => { const g = at[b.n]; if (!g) return false; const t = same(g.t) === same(b.q), k = g.keys; return k.length ? k.some(x => hit(b.keys, x)) && (t || k.every(x => hit(b.keys, x))) : t; };
    const qs = items.map(it => ({ n: it.n, ccss: [...new Set(it.ccss || [])], not: it.not_like, boxes: on[it.n] || [], state: !on[it.n] ? 'paper' : on[it.n].every(fits) ? 'on' : 'other' })), ask = qs.filter(q => q.state === 'on');
    const standards = [...new Set(ask.flatMap(q => q.ccss))].sort((a, b) => a.localeCompare(b, 'en', { numeric: true }));

    // the newest answer of each student (no email on the Form: each answer is one student)
    const time = r => r.lastSubmittedTime || r.createTime || '', by = new Map(); (ANSWERS || []).slice().sort((a, b) => (time(a) < time(b) ? -1 : 1)).forEach((r, i) => { const k = r.respondentEmail ? r.respondentEmail.toLowerCase() : '#' + i, o = by.get(k); by.set(k, { r, mail: r.respondentEmail || '', times: (o ? o.times : 0) + 1 }); });
    const short = m => m.split('@')[0], all = [...by.values()], seen = {}; all.forEach(s => { const k = short(s.mail).toLowerCase(); seen[k] = (seen[k] || 0) + 1; });
    let no = 0; const students = all.map(s => {
      const out = { name: s.mail ? (seen[short(s.mail).toLowerCase()] > 1 ? s.mail : short(s.mail)) : 'Student ' + ++no, when: time(s.r), times: s.times, q: {}, a: {}, std: {}, right: 0, of: ask.length };
      const got = b => { const x = ((s.r.answers || {})[at[b.n].id] || {}).textAnswers; return ((x && x.answers) || []).map(y => y.value); };
      ask.forEach(q => { const A = q.boxes.map(got); out.a[q.n] = A.map(x => x.join(', ')); out.q[q.n] = question(q.boxes, A) && !(q.not && out.a[q.not] && out.a[q.not].map(same).join('|') === out.a[q.n].map(same).join('|')); });
      standards.forEach(c => { const L = ask.filter(q => q.ccss.includes(c)), right = L.filter(q => out.q[q.n]).length; out.std[c] = { right, of: L.length, level: level(right, L.length) }; });
      out.right = ask.filter(q => out.q[q.n]).length; out.level = level(out.right, out.of); return out;
    }).sort((a, b) => a.name.localeCompare(b.name, 'en', { numeric: true }));
    return { qs, students, standards, total: ask.length };
  }

  /* ---- the page */
  const and = a => (a.length > 1 ? a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1] : String(a[0])), CLS = { 'At Target': 'at', Approaching: 'ap', Emerging: 'em' };
  const lev = x => `<b class="lv ${CLS[x.level] || ''}">${x.level}</b><small>${x.right}/${x.of}</small>`;
  function table(R, view) {
    const ask = R.qs.filter(q => q.state === 'on'), total = s => `<td class="tot">${lev(s)}</td>`, name = s => `<th scope="row">${esc(s.name)}${s.times > 1 ? '<small>newest of ' + s.times + '</small>' : ''}</th>`;
    if (view === 'question') return `<table class="sc q"><thead><tr><th>Student</th><th>All</th>${ask.map(q => `<th title="${esc(q.ccss.join(', '))}">${q.n}</th>`).join('')}</tr></thead><tbody>` +
      R.students.map(s => `<tr>${name(s)}${total(s)}${ask.map(q => `<td class="${s.q[q.n] ? 'y' : 'x'}" title="${esc('Question ' + q.n + ': ' + (s.a[q.n].map(a => a || 'no answer').join(' and ')))}">${s.q[q.n] ? '✓<i>right</i>' : '✗<i>wrong</i>'}</td>`).join('')}</tr>`).join('') + '</tbody></table>';
    return `<table class="sc"><thead><tr><th>Student</th><th>All</th>${R.standards.map(c => `<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>` + R.students.map(s => `<tr>${name(s)}${total(s)}${R.standards.map(c => `<td>${lev(s.std[c])}</td>`).join('')}</tr>`).join('') + '</tbody></table>';
  }
  function notes(R) {
    const p = R.qs.filter(q => q.state === 'paper').map(q => q.n), o = R.qs.filter(q => q.state === 'other').map(q => q.n), L = [];
    if (p.length) L.push(`<b>On paper: ${p.length} ${p.length > 1 ? 'questions' : 'question'}</b> (${and(p)}). ${p.length > 1 ? 'They are' : 'It is'} not in these scores.`);
    if (o.length) L.push(`<b>Left out: ${o.length > 1 ? 'questions' : 'question'} ${and(o)}.</b> This Form does not have ${o.length > 1 ? 'them' : 'it'} the way the paper has now.`);
    if (R.students.some(s => s.times > 1)) L.push('Some students sent more than one answer. The newest one counts.');
    return L;
  }
  const RULE = '1 point for each question. Every box must be right. At Target: 80% or more. Approaching: 60 to 79%. Emerging: 59% or less.';
  const api = { mark, level, table, notes, RULE }; if (typeof module === 'object' && module.exports) module.exports = api; else root.AwsajScores = api;
})(typeof window === 'undefined' ? globalThis : window);
