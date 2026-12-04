// node tracker/test/student_guard_test.mjs   (Node 18+: Request/Response are global)
import { refuseStudentFields, findStudentField } from '../student_guard.js';
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('  FAIL', m); } };
const post = b => new Request('https://tracker.example/api/feedback', { method: 'POST', headers: { 'content-type': 'application/json' }, body: typeof b === 'string' ? b : JSON.stringify(b) });
const clean = { type: 'tool', lesson: 'G4_Multiples', grade: 'G4', tool: 'pvchart', toolCfg: '{"k":"pvchart"}', tags: ['Too hard'], text: 'a student said this was hard', note: 'x', teacher: 'Ms A', teacherId: 't1', cid: 'abc' };
for (const f of ['student', 'name', 'id', 'score', 'Student', 'NAME', 'Id', 'SCORE']) {
  const r = await refuseStudentFields(post({ ...clean, [f]: 'SAMPLE Student A' }));
  ok(r && r.status === 400, `top-level "${f}" -> 400 (${r && r.status})`);
}
for (const [b, where] of [[{ ...clean, toolState: { pieces: 3, Score: 2 } }, 'nested object'], [{ ...clean, rows: [{ ok: 1 }, { ID: 'SAMPLE-0001' }] }, 'inside an array'],
  [{ week: 'W03', parts: [{ deep: { student: { x: 1 } } }] }, 'deep']]) {
  const r = await refuseStudentFields(post(b));
  ok(r && r.status === 400, `${where} -> 400`);
  ok(r && /no student data/.test(await r.text()), `${where}: says why`);
}
ok((await refuseStudentFields(post(clean))) === null, 'clean feedback passes (values may say "student"; teacherId is not "id")');
ok((await refuseStudentFields(post({ week: 'W03', lessonKey: 'G5|1|3', lessonGrade: 'G5', block: '1', step: '3', title: 'x', state: 'done', parts: ['slides'], planned: true }))) === null, 'a "taught" mark passes');
ok((await refuseStudentFields(post({ teacherId: 't1', pin: '1234' }))) === null, 'sign-in passes');
ok((await refuseStudentFields(new Request('https://tracker.example/api/feedback?status=all'))) === null, 'GET is not inspected');
const bad = await refuseStudentFields(post('{"name": '));
ok(bad && bad.status === 400, 'broken JSON -> 400');
ok(findStudentField({ a: [{ b: { Name: 1 } }] }) === 'a[0].b.Name', 'path of the field');
// the feedback route with the guard wired in (feedback.js), on a fake D1
const { handleFeedback } = await import('../feedback.js');
const rows = []; const env = { DB: { prepare: () => ({ bind: (...a) => ({ run: async () => { rows.push(a); return {}; } }) }) } };
const r1 = await handleFeedback(post({ ...clean, student: 'SAMPLE Student A' }), env);
ok(r1.status === 400 && rows.length === 0, 'feedback route: student field -> 400, nothing stored');
const r2 = await handleFeedback(post(clean), env);
ok(r2.status === 200 && rows.length === 1, 'feedback route: clean note stored');
console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
