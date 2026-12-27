/* The answer slide check's rules (lessons/_kit/slide_rules.js), and one real lesson with faults put in on purpose.
   Usage: node slide_check_test.js   (needs Playwright; "rules" as the first word runs only the rules, in a second) */
const path = require('path'), KIT = path.resolve(__dirname, '..', '..', '..');
const { untrue, judgeLesson } = require(path.join(KIT, 'slide_rules.js'));
let good = 0, bad = 0; const ok = (c, m) => { c ? good++ : (bad++, console.log('  FAIL ' + m)); };
for (const t of ['3 + 4 = ⟦7⟧', '17 ÷ 5 = 3 r 2', '2 m = 200 cm', '3 tens + 4 ones = 34', '5 × 1 2/3 = 8 1/3', '(10 + 6) × 2 = 32', '4 thousands, 6 tens, 2 ones = ⟦4,062⟧', '1/2 of 8 = 4', '40% = 2/5',
  '6 bags = 5', '“3 = 4”', '13 tenths = 1 and 3 tenths', '3 wholes = 12 fourths, + 1 = 13 fourths', '3² = 9', '4 + □ = 9', '1 kg 200 g = 1,200 g', '0.7 > 0.65', '8 = 5 and 3 · 45 − 5 = 40', '4 km = 4,000 m 900 cm = 9 m', '10g = 48', '⟦3⟧ : ⟦6⟧ = ⟦4⟧ : ⟦8⟧', '09:50 + 20 minutes = 10:10', '7.4 = 7 × 1 ¶ + 4 × 1/10', '1 tenth ÷ 2 = 0 tenths with 1 left', '5,000 + 7,000 = 1,200, 12,000 or 120,000?', '5?2 − 60 = 462']) ok(!untrue(t).length, `"${t}" is true, the check says ${JSON.stringify(untrue(t))}`);
for (const t of ['⟦15/24⟧ = 5/6', '17 ÷ 5 = 3 r 1', '1 kg 200 g = 1,300 g', '10 + 6 × 2 = 32', '4 < 3', '5 cm + 3 cm = 9', '0.7 < 0.65', '2 h = 100 min', 'so 4 + 3 = 8']) ok(untrue(t).length === 1, `"${t}" is not true and was not found`);
const slide = (p, s = {}) => judgeLesson([{ n: 1, sec: 'You Do', bar: 'You Do', ...s, probs: [{ q: 'youdo-0', no: '1', before: '', after: '', boxes: [], ...p }] }]).map(f => f.is).join();
const case1 = (want, p, s) => { const g = slide(p, s); ok(g === want, `wanted "${want}", got "${g}" for ${JSON.stringify(p)}`); };
case1('', { before: '3 + 4 = □', after: '3 + 4 = ⟦7⟧ ¶ Answer: 7', boxes: [{ got: '7', an: '7' }], line: 'Answer: 7', inbox: 1 });
case1('empty', { before: '3 + 4 = □', after: '3 + 4 = □ ¶ Answer: 7', boxes: [{ got: '', an: '7' }], line: 'Answer: 7' });
case1('point', { before: 'Round 9.31. □', after: 'Round 9.31. ⟦9 3⟧', boxes: [{ got: '9 3', an: '9.3', point: 1 }] });
case1('box', { before: 'How many? □', after: 'How many? ⟦5⟧', boxes: [{ got: '5', an: '6' }] });
case1('ring', { before: 'Circle the longer one. ○(A) ○(B)', after: 'Circle the longer one. ○(A) ○(B) ¶ Answer: B', line: 'Answer: B', ch: [['A', 0], ['B', 0]] });
case1('wrongring', { before: 'Circle the longer one. ○(A) ○(B)', after: 'Circle the longer one. ◉(A) ○(B) ¶ Answer: B', line: 'Answer: B', ch: [['A', 1], ['B', 0]] });
case1('code', { before: 'Is 3 &lt; 4?', after: 'Is 3 &lt; 4?' });
case1('', { before: 'Sara says 3 + 4 = 8. Is she right?', after: 'Sara says 3 + 4 = 8. Is she right? ¶ Answer: No', line: 'Answer: No' });      // the problem asks to judge it
case1('covered', {}, { covered: [{ why: 'covered', t: 'Faces', by: 'the answer picture' }] });
case1('wrongring', { before: 'Circle the greater area.', after: '', line: 'Answer: B (9 squares; A has 8)', rings: ['A'], ch: [['A', 1], ['B', 0]] });
case1('', { before: 'Circle 2. Draw 2 jumps. 2 + 2 = □', after: '2 + 2 = ⟦4⟧', line: 'Answer: 2 + 2 = 4', rings: ['2'], pic: ['2', '4'] });      // the ring is part of the task
case1('wrongring', { before: 'Read the scale. □ g', after: 'Read the scale. ⟦44⟧ g', line: 'Answer: 44 g', rings: ['40'] });
case1('', { before: 'Work out 26 × 3.', after: 'Work out 26 × 3. ⟦78⟧', line: 'Answer: 60 + 18 = 78', rings: ['10'] });      // the counter that was exchanged
case1('spare', { before: 'Measure your eraser. □ cm', after: 'Measure your eraser. □ cm', boxes: [{ got: '' }], line: 'Answer: Answers vary.' });
case1('', { line: 'Answer: 10', rings: ['10'] }, { covered: [{ why: 'covered', t: '10', by: 'the answer picture' }] });      // a ring round a number that is still there
const check = got => judgeLesson([{ n: 5, sec: 'Check', bar: 'Check', probs: [{ no: '6', before: '3/4 = □ eighths', after: `3/4 = ⟦${got}⟧ eighths`, boxes: [{ got }] }] }, { n: 6, sec: 'Check', bar: 'Check answers', probs: [{ no: '6', before: '', after: '', boxes: [], line: '6/8' }] }]).map(f => f.is).join();
ok(check('6') === '', 'the box 6 eighths against the answers slide 6/8: ' + check('6')); ok(check('8').includes('box'), 'the box 8 eighths against 6/8 was not found');
(async () => {
  if (process.argv[2] !== 'rules') {
    // a real lesson as it is, and the same lesson with a wrong answer and an empty box
    const { readSlides } = require(path.join(KIT, 'slide_read.js')), L = 'g1-add-by-making-10';
    const clean = judgeLesson((await readSlides(L)).slides).map(f => f.n + f.is), hurt = judgeLesson((await readSlides(L, () => {
const S = AwsajPlayer.slides.filter(s => /^(I Do|You Do)$/.test((s.querySelector('.bar span') || {}).textContent) && s.querySelector('.frame .jbox[data-an]')), box = s => [...s.querySelectorAll('.frame .jbox[data-an]')].pop();
      box(S[0]).querySelector('.kd').textContent = '9'; box(S[1]).querySelectorAll('.kd').forEach(x => { x.textContent = ''; });
    })).slides).filter(f => !clean.includes(f.n + f.is));
    ok(hurt.some(f => f.is === 'box' || f.is === 'sum'), 'a wrong digit put in an I Do box was not found'); ok(hurt.some(f => f.is === 'empty'), 'an emptied I Do box was not found');
  }
  console.log(`slide_check_test: ${good} passed, ${bad} failed`); process.exit(bad ? 1 : 0);
})();
