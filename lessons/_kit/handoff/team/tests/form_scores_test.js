// Google Form scores, marked like the paper (lessons/student/form-scores.js): node lessons/_kit/handoff/team/tests/form_scores_test.js
'use strict';
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '../../../../..'), T = path.join(R, 'lessons/tests'), J = f => JSON.parse(fs.readFileSync(path.join(T, f)));
const F = require(path.join(R, 'lessons/student/form-questions.js')), S = require(path.join(R, 'lessons/student/form-scores.js')), own = J('form-own.json'), pics = J('form-pictures/pictures.json');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; if (fail < 40) console.log('  FAIL ' + m); } };
// a Form as Google gives it back; old = made before the scores came (each box had its key, also the ones that belong together)
const form = (items, old) => ({ items: F.form(items, own, pics).on.map((b, i) => ({ title: `${b.n}. ${b.q}`, questionItem: { question: { questionId: 'q' + i, grading: b.rows || b.set ? (old ? { correctAnswers: { answers: b.keys.map(value => ({ value })) } } : undefined) : { correctAnswers: { answers: b.keys.map(value => ({ value })) } } } } })) });
const sheet = (items, say, who = 'sara@school.qa', when = '2027-01-10T08:00:00Z') => { const a = {}; F.form(items, own, pics).on.forEach((b, i) => { const v = say(b); if (v !== null) a['q' + i] = { questionId: 'q' + i, textAnswers: { answers: [].concat(v).map(value => ({ value })) } }; }); return { responseId: who + when, lastSubmittedTime: when, respondentEmail: who, answers: a }; };
const right = b => (b.type === 'many' ? b.keys : b.rows ? (b.rows.find(r => r[0] === b.keys[0]) || b.rows[0])[0] : b.keys[0]);

// every paper: its own key is all right, on a new Form and on an old one; nothing answered is all wrong
const papers = []; fs.readdirSync(T).filter(d => fs.existsSync(path.join(T, d, 'items.json'))).forEach(d => Object.entries(F.papers(J(d + '/items.json'))).forEach(([k, v]) => papers.push([d + '/' + k, v])));
Object.entries(F.papers(J('minimal/forms.json'))).forEach(([k, v]) => papers.push(['minimal/' + k, v]));
let qs = 0, loose = 0; for (const [k, items] of papers) {
  const n = F.form(items, own, pics), of = items.length - n.paper.length; qs += of; loose += new Set(n.on.filter(b => b.rows).map(b => b.of)).size;
  for (const old of [false, true]) {
    const r = S.mark(items, own, pics, form(items, old), [sheet(items, right), sheet(items, () => null, 'none@school.qa')]), a = r.students.find(s => s.name === 'sara'), z = r.students.find(s => s.name === 'none');
    ok(r.total === of && a.right === of && a.level === (of ? 'At Target' : ''), `${k}${old ? ' (old Form)' : ''}: the key gets ${a.right} of ${of}: ${r.qs.filter(q => q.state === 'on' && !a.q[q.n]).map(q => q.n)} ${r.qs.filter(q => q.state === 'other').map(q => 'left out ' + q.n)}`);
    ok(z.right === 0 && r.standards.every(c => a.std[c].right === a.std[c].of && z.std[c].level === 'Emerging'), k + ': standards'); ok(r.qs.filter(q => q.state === 'paper').length === n.paper.length, k + ': on paper');
  }
  // one wrong box and the question is wrong
  const m = n.on.find(b => b.n !== String(b.of) && !b.rows); if (m) { const r = S.mark(items, own, pics, form(items), [sheet(items, b => (b.n === m.n ? (b.type === 'text' ? 'zz' : b.options.find(o => !b.keys.includes(o))) : right(b)))]).students[0]; ok(r.right === of - 1 && r.q[m.of] === false, `${k}: box ${m.n} wrong, ${r.right} of ${of}`); }
}
ok(papers.length > 300 && loose > 10, papers.length + ' papers, ' + loose + ' questions with boxes that belong together');

// ? × ? = 12
const it = J('domain-g3-oa/items.json'), P = F.papers(it), pre = P.pre || Object.values(P)[0], pair = pre.find(i => /factor pair/.test(i.prompt)), say = (a, b) => S.mark([pair], own, pics, form([pair]), [sheet([pair], x => (/a$/.test(x.n) ? a : b))]).students[0].right;
ok(say('3', '4') === 1 && say('4', '3') === 1 && say('3', '3') === 0 && say('4', '4') === 0 && say('3', '') === 0, '3 and 4 or 4 and 3, not 3 and 3'); ok(F.boxes(pair, own, pics).every(b => b.rows), 'its boxes get no mark on the Form');
// ways to type it; words in capitals; a list of choices; a list in any order; another way
const one = (box, a, more = {}) => S.mark([Object.assign({ id: 'x', n: 1, ccss: ['3.X'], prompt: 'p', boxes: [box] }, more)], {}, {}, { items: [{ title: '1. p', questionItem: { question: { questionId: 'a' } } }] }, [{ createTime: '1', answers: { a: { textAnswers: { answers: [].concat(a).map(value => ({ value })) } } } }]).students[0].right;
const t = k => ({ q: 'p', type: 'text', keys: [k] }); ok(one(t('48,000'), '48000') && one(t('8 cubes'), '8') && one(t('7 r 4'), '7r4') && one(t('Yes'), ' yes ') && one(t('−3'), '-3') && !one(t('48,000'), '4800'), 'ways to type an answer');
const many = { q: 'p', type: 'many', options: ['A', 'B', 'C'], keys: ['A', 'C'] }; ok(one(many, ['C', 'A']) && !one(many, ['A']) && !one(many, ['A', 'B', 'C']), 'all the right choices and no other'); ok(one(Object.assign(t('1, 2, 3, 6'), { set: true }), '6 3 2 1') && !one(Object.assign(t('1, 2, 3, 6'), { set: true }), '1, 2, 3'), 'factors in any order');
const k = F.papers(J('minimal/forms.json'))['k-oa-a'], K5 = (p, q) => { const r = S.mark(k, own, pics, form(k), [sheet(k, b => (b.of === 5 ? p['ab'.indexOf(b.n[1])] : b.of === 6 ? q['ab'.indexOf(b.n[1])] : right(b)))]).students[0]; return [r.q[5], r.q[6]].join(); };
ok(K5(['3', '4'], ['5', '2']) === 'true,true' && K5(['3', '4'], ['3', '4']) === 'true,false' && K5(['3', '3'], ['7', '0']) === 'false,true', 'make 7 in 2 ways');

// levels
ok(S.level(80, 100) === 'At Target' && S.level(79, 100) === 'Approaching' && S.level(60, 100) === 'Approaching' && S.level(59, 100) === 'Emerging' && S.level(4, 5) === 'At Target' && S.level(3, 5) === 'Approaching' && S.level(0, 3) === 'Emerging', 'levels at 80, 79, 60, 59');
// two answers from one student: the newest; the same name at two schools: the whole email; no email: Student 1
const all = [sheet(k, () => null, 'Sara@a.qa', '2027-01-10T09:00:00Z'), sheet(k, right, 'sara@a.qa', '2027-01-11T09:00:00Z'), sheet(k, right, 'sara@b.qa'), sheet(k, right, '')], r = S.mark(k, own, pics, form(k), all), two = r.students.find(s => s.name === 'sara@a.qa');
ok(r.students.length === 3 && two && two.times === 2 && two.right === r.total && r.students.some(s => s.name === 'Student 1') && S.notes(r).some(x => /newest/.test(x)), 'newest answer: ' + r.students.map(s => s.name + ' ' + s.times));
// a question that is not the same now is left out, and said; one the Form does not have too
const chg = form(k); chg.items[0].title = '1. What is 9 + 9?'; chg.items[0].questionItem.question.grading = { correctAnswers: { answers: [{ value: '18' }] } }; chg.items.splice(2, 1); const c = S.mark(k, own, pics, chg, [sheet(k, right)]);
ok(c.qs.filter(q => q.state === 'other').length === 2 && c.students[0].right === c.total && S.notes(c).some(x => /Left out: questions/.test(x)), 'changed questions are left out: ' + c.qs.filter(q => q.state === 'other').map(q => q.n));
const h = S.table(r, 'standard') + S.table(r, 'question'); ok(/At Target/.test(h) && /K\.OA\.A\.1/.test(h) && !/undefined|NaN/.test(h) && !/<script/.test(S.table(S.mark(k, own, pics, form(k), [sheet(k, right, '<script>@x')]), 'standard')), 'the tables');
console.log(`form_scores_test: ${pass} passed, ${fail} failed · ${papers.length} papers, ${qs} questions, ${loose} with boxes that belong together`); process.exit(fail ? 1 : 0);
