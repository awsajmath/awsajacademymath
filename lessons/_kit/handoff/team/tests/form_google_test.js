// The Google Form choice in the Assign panel, with a stand-in for Google (real sign-in only works on the live sites):
//   python3 -m http.server PORT   (at the repo root)   then   node lessons/_kit/handoff/team/tests/form_google_test.js PORT [--shots DIR]
'use strict';
require('./teacher_view.js');
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), R = path.join(__dirname, '../../../../..');
const PORT = process.argv[2] || '8741', B = `http://127.0.0.1:${PORT}/`, si = process.argv.indexOf('--shots'), DIR = si > 0 ? process.argv[si + 1] : '';
let pass = 0, fail = 0; const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL ' + m); } };
const GSI = m => `window.google={accounts:{oauth2:{hasGrantedAllScopes:()=>true,initTokenClient:c=>({requestAccessToken(){window.__c=c;setTimeout(()=>${m === 'closed' ? "c.error_callback({type:'popup_closed'})" : m === 'denied' ? "c.callback({error:'access_denied'})" : "c.callback({access_token:'T',expires_in:3600})"},50)}})}}}`;
(async () => {
  const b = await chromium.launch();
  async function run(mode, vp, test = 'g5-fractions-b/standard-pre') {
    const ctx = await b.newContext({ viewport: vp || { width: 1280, height: 860 }, deviceScaleFactor: DIR ? 2 : 1 }), calls = []; let first = true;
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, async r => {
      const q = r.request(), u = q.url(), cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' };
      if (/gsi\/client/.test(u)) return r.fulfill({ contentType: 'text/javascript', body: GSI(mode) });
      if (!/googleapis\.com\/(v1|drive)/.test(u)) return r.fulfill({ status: 204, body: '' });
      if (q.method() === 'OPTIONS') return r.fulfill({ status: 204, headers: cors });
      calls.push([q.method(), u.replace(/https:\/\/[^/]+/, ''), q.postDataJSON(), q.headers().authorization]);
      const j = (s, o) => r.fulfill({ status: s, headers: cors, contentType: 'application/json', body: JSON.stringify(o) });
      if (/v1\/forms$/.test(u)) return mode === 'blocked' ? j(403, { error: { message: 'no' } }) : j(200, { formId: 'F1', responderUri: 'https://docs.google.com/forms/d/e/X/viewform' });
      if (/batchUpdate/.test(u) && q.postDataJSON().requests[0].createItem) { if (mode === 'half') return j(400, { error: { message: 'bad' } }); if (first) { first = false; return j(503, {}); } }
      if (/drive\/v3\/files\?/.test(u)) return j(200, { files: [{ id: 'F1', name: 'x', createdTime: '2027-01-02T08:00:00Z', appProperties: { awsaj: test } }] });
      const items = () => [...new Map(calls.filter(c => /batchUpdate/.test(c[1])).flatMap(c => c[2].requests).filter(q => q.createItem).map(q => [q.createItem.location.index, q.createItem.item])).values()].map((i, k) => ({ title: i.title, questionItem: { question: { ...i.questionItem.question, questionId: 'q' + k } } }));
      const says = (who, when, good) => ({ respondentEmail: who + '@school.qa', lastSubmittedTime: when, answers: Object.fromEntries(items().map((i, k) => ['q' + k, { textAnswers: { answers: good && i.questionItem.question.grading ? i.questionItem.question.grading.correctAnswers.answers.slice(0, (i.questionItem.question.choiceQuestion || {}).type === 'CHECKBOX' ? 9 : 1) : [{ value: 'zz' }] } }])) });
      if (/\/responses/.test(u)) return j(200, { responses: [says('one', '2027-01-03T08:00:00Z', 0), says('one', '2027-01-04T08:00:00Z', 1), says('two', '2027-01-04T08:00:00Z', 0)] });
      if (/v1\/forms\/F1$/.test(u)) return j(200, { formId: 'F1', info: { title: 'x' }, items: items() });
      if (/permissions/.test(u) && mode === 'school') return j(403, {});
      j(200, {});
    });
    const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); await p.route('**/__form.html', r => r.fulfill({ contentType: 'text/html; charset=utf-8', body: `<!doctype html><button data-assign-test="${test}">Assign</button><script src="lessons/student/assign.js"></script>` })); await p.goto(B + '__form.html'); await p.waitForFunction(() => window.AwsajAssign);
    await p.click('[data-assign-test]'); await p.waitForSelector('.asg-all', { timeout: 20000 }); await p.waitForTimeout(400); const f = await p.$('[data-go=form]');
    if (!f) { await ctx.close(); return { none: true }; }
    if (DIR && !mode && test === 'g5-fractions-b/standard-pre') await p.screenshot({ path: `${DIR}/panel.png` });
    await f.click(); await p.waitForSelector('.asg-two, .asg-m .bad', { timeout: 20000 }); await p.waitForTimeout(200); const m = await p.innerText('.asg-m'), wide = await p.evaluate(() => { const c = document.querySelector('.asg-c'); return c.scrollWidth <= c.clientWidth + 1; }), free = !(await p.$('.asg-c button:disabled'));
    if (DIR && test === 'g5-fractions-b/standard-pre') await p.screenshot({ path: `${DIR}/${mode || 'done'}${vp ? '-phone' : ''}.png` });
    const fast = await p.evaluate(() => { const a = document.querySelector('.asg-two .goo'); return a ? a.href : ''; });
    // Get scores: the Form that was just made, with the answers of 2 students (one sent two)
    let sc = ''; if (await p.$('.asg-two')) { await p.click('[data-go=scores]'); await p.waitForSelector('.sc, .asg-m .bad', { timeout: 20000 }); sc = await p.innerText('.asg-m'); if (DIR && test === 'g5-fractions-b/standard-pre') await p.screenshot({ path: `${DIR}/scores${vp ? '-phone' : ''}.png` }); await p.click('[data-view=question]'); if (DIR && !vp && test === 'g5-fractions-b/standard-pre') await p.screenshot({ path: `${DIR}/scores-question.png` }); ok(!/@|\b(one|two)\b/.test(await p.evaluate(() => JSON.stringify(localStorage))), test + ': nothing about a student is kept'); await p.click('[data-back]'); }
    await ctx.close(); return { calls, m, wide, free, errs, fast, sc };
  }
  const [a, phone, closed, denied, blocked, half, school, other] = await Promise.all([run(''), run('', { width: 390, height: 780 }), run('closed'), run('denied'), run('blocked'), run('half'), run('school'), run('', null, 'diagnostic/place-value')]);
  const kinds = await Promise.all(['quiz-g5-standard/w14', 'quiz-path-measurement-g4/w01', 'domain-g5-nf/post', 'rung-measurement-g4/rung-pre', 'strand-measurement/B', 'pk-numbers-1-2-3/standard-pre', 'minimal/g4-nf-a'].map(async k => [k, await run('', null, k)]));
  const its = a.calls.filter(c => /batchUpdate/.test(c[1])).flatMap(c => c[2].requests).filter(q => q.createItem).map(q => q.createItem), seen = new Map(its.map(i => [i.location.index, i.item])), F = [...seen.values()];
  ok(a.calls.every(c => c[3] === 'Bearer T') && a.calls.filter(c => c[1] === '/v1/forms').length === 1, 'one Form, signed in'); ok(/Fractions B/.test(a.calls[0][2].info.title) && /Version A/.test(a.calls[0][2].info.title), 'title: ' + JSON.stringify(a.calls[0][2]));
  ok(F.length >= 20 && [...seen.keys()].sort((x, y) => x - y).every((k, i) => k === i), 'every place once: ' + F.length); ok(/^1a?\. /.test(seen.get(0).title) && /^17[a-z]?\. /.test(seen.get(F.length - 1).title), 'numbers as on paper: ' + seen.get(F.length - 1).title);
  const key0 = i => { const g = i.questionItem.question.grading; return !g || (g.correctAnswers.answers.length && g.pointValue === 0); };   // no grading: a box that belongs with another one
  ok(F.every(key0) && F.filter(i => i.questionItem.question.grading).length > F.length / 2, 'a box has its key and no points');
  ok(F.every(i => { const c = i.questionItem.question.choiceQuestion, v = c && c.options.map(o => o.value); return !c || !i.questionItem.question.grading || i.questionItem.question.grading.correctAnswers.answers.every(k => v.includes(k.value)); }), 'the key is one of the choices');
  const pics = F.filter(i => i.questionItem.image).map(i => i.questionItem.image.sourceUri); ok(pics.length > 15 && pics.every(u => fs.existsSync(R + u.replace(/^https:\/\/raw\.githubusercontent\.com\/awsajmath\/awsajacademymath\/main/, ''))), 'pictures are in the repository: ' + pics.length);
  ok(a.calls.some(c => /setPublishSettings/.test(c[1]) && c[2].publishSettings.publishState.isAcceptingResponses) && a.calls.some(c => /F1\/permissions/.test(c[1]) && c[2].view === 'published'), 'published and open to students');
  ok(/Your Form is ready/.test(a.m) && a.free && a.wide && phone.wide, 'ready: ' + a.m); ok(/window was closed/.test(closed.m) && closed.free && !closed.calls.length, 'closed: ' + closed.m); ok(/choose Allow/.test(denied.m) && !denied.calls.length, 'denied: ' + denied.m);
  ok(/school account/.test(blocked.m) && blocked.calls.length === 1, 'blocked: ' + blocked.m); ok(/could not make/.test(half.m) && half.calls.some(c => c[0] === 'PATCH' && c[2].trashed), 'half a Form goes in the bin'); ok(/Your Form is ready/.test(school.m), 'a school that keeps Forms to itself');
  ok(/2 students/.test(a.sc) && /At Target/.test(a.sc) && /Emerging/.test(a.sc) && /newest of 2/.test(a.sc) && /5\.NF/.test(a.sc), 'scores: ' + a.sc.slice(0, 200));
  ok(other.none, 'no question list, no Form');
  for (const [k, r] of kinds) { const I = r.none ? [] : r.calls.filter(c => /batchUpdate/.test(c[1])).flatMap(c => c[2].requests).filter(q => q.createItem).map(q => q.createItem.item); ok(I.length > 1 && /Your Form is ready/.test(r.m) && !r.errs.length && I.every(i => key0(i) && !/\n/.test(i.title)) && I.some(i => i.questionItem.image), k + ': ' + I.length + ' boxes ' + (r.m || 'no choice')); }
  const share = new URL(a.fast).searchParams; ok(/docs\.google\.com\/forms\/.*viewform$/.test(share.get('url')) && /Fractions B/.test(share.get('title')) && /All students/.test(a.m) && /Get scores/.test(a.m) && !/Grade importing/.test(a.m), 'Classroom, then Get scores: ' + a.fast); ok(![a, phone, closed, denied, blocked, half, school].flatMap(x => x.errs).length, 'script errors');
  console.log(`form_google_test: ${pass} passed, ${fail} failed · ${F.length} boxes`); await b.close(); process.exit(fail ? 1 : 0);
})();
