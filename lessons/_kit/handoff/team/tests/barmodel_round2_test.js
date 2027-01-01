// Bar model Show me, round 2 (REDESIGN_SPEC_12DEC section 3): compare 2 bars (the gap, which is longer, the two-step story,
// never NaN), equal groups with the total unknown, group (how many parts), part-whole and share set-ups with no stored
// answer (the answer worked out), and no plan for algebra pairs and set-ups that do not fit. Each case runs the player's
// own load path for the set-up (hideAnswer when the problem has an answer, then fromProb) and the tool's demo.
//   python3 -m http.server PORT (repo root), then: node lessons/_kit/handoff/team/tests/barmodel_round2_test.js PORT
'use strict';
require('./teacher_view.js');
require('./tools_ready.js');
const PW = ['/opt/node22/lib/node_modules/playwright', '/opt/node-tools/node_modules/playwright', 'playwright'].find(p => { try { require.resolve(p); return true; } catch (e) { return false; } });
const { chromium } = require(PW);
const PORT = +(process.argv.slice(2).find(a => /^\d+$/.test(a)) || 8991);
// [name, text, answers, cfg, expected step words (exact, tags stripped) or null (no plan), sum (P.ex)]
const CASES = [
  // fractions stay fractions (23 Dec): 3 × 3/7 is 9/7, never 3 × 0.429
  ['fractions, equal groups', '3/7 × 3 =', [], { mode: 'equal', groups: 3, each: '3/7', total: '?' }, ['One part is 3/7.', 'There are 3 equal parts. Each part is 3/7.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by 3/7: 3/7, 6/7, ? .', '3 × 3/7 = 9/7. The whole is 9/7. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 3 groups of 3/7 make 9/7.'], null],
  ['fractions, one size of part first', 'How much taller is the sunflower? A sunflower is 5 1/4 feet tall. A rose is 2 1/2 feet tall.', [], { mode: 'compare', bars: [{ label: 'sunflower', value: '5 1/4' }, { label: 'rose', value: '2 1/2' }], diff: '?' }, ['First: 2 1/2 = 2 2/4. Sunflower: 5 1/4.', 'Rose: 2 2/4. Start both bars on the same line.', 'We know both bars. The gap is ? . Take the short bar from the long bar: subtract.', '5 1/4 − 2 2/4 = 2 3/4. The gap is 2 3/4. Why? 2 2/4 + 2 3/4 = 5 1/4. Class echo 5 1/4 is 2 3/4 more than 2 2/4.'], null],
  ['compare, numbers as names', '40 − 15 =', [25], { mode: 'compare', bars: [{ label: '40', value: 40 }, { label: '15', value: 15 }], diff: '?', answer: 25 },
    ['The long bar: 40.', 'The short bar: 15. Start both bars on the same line.', 'We know both bars. The gap is ? . Take the short bar from the long bar: subtract.', 'Count up from 15 to 40 to find 40 − 15. +5 to 20, then +20 to 40.', '5 + 20 = 25. So 40 − 15 = 25. The gap is 25. Why? 15 + 25 = 40. Class echo 40 is 25 more than 15.']],
  ['compare, named bars (spec words)', 'Bar A is 6. Bar B is 10. How big is the gap?', [4], { mode: 'compare', bars: [{ label: 'Bar A', value: 6 }, { label: 'Bar B', value: 10 }], diff: '?' },
    ['Bar A: 6.', 'Bar B: 10. Start both bars on the same line.', 'We know both bars. The gap is ? . Take the short bar from the long bar: subtract.', '10 − 6 = 4. The gap is 4. Why? 6 + 4 = 10. Class echo 10 is 4 more than 6.']],
  ['compare, no stored answer', 'How many more is 13 than 8?', [], { mode: 'compare', bars: [{ label: '13', value: 13 }, { label: '8', value: 8 }], diff: '?' },
    ['The long bar: 13.', 'The short bar: 8. Start both bars on the same line.', 'We know both bars. The gap is ? . Take the short bar from the long bar: subtract.', 'Count up from 8 to 13 to find 13 − 8. +2 to 10, then +3 to 13.', '2 + 3 = 5. So 13 − 8 = 5. The gap is 5. Why? 8 + 5 = 13. Class echo 13 is 5 more than 8.']],
  ['compare, which is longer', 'Mo has 215 cm of ribbon. Amir has 345 cm. Which ribbon is longer?', [], { mode: 'compare', bars: [{ label: 'Mo', value: 215 }, { label: 'Amir', value: 345 }], diff: '?' },
    ['Mo: 215.', 'Amir: 345. Start both bars on the same line.', 'Look at the ends. One bar is longer. Amir is longer. Why? 345 is more than 215. Class echo Amir is longer than Mo.']],
  ['two-step story, fewer + altogether (no NaN)', 'Huda scores 1,353 points. Ali scores 230 points fewer than Huda. How many points do they score altogether?', [],
    { mode: 'compare', bars: [{ label: 'Huda', value: 1353 }, { label: 'Ali', value: 1123 }], diff: '?' },
    ['Huda: 1,353.', 'Ali has 230 fewer. So Ali\'s bar is shorter.', 'We know Huda\'s bar and the gap. The short bar is ? . It is less: subtract.', '1,353 − 230 = 1,123. Ali has 1,123.', 'How many in all? We know both parts. The whole is ? . Put them together: add.', '1,353 + 1,123 = 2,476. Why? The two bars together: Huda 1,353 and Ali 1,123. Class echo Huda and Ali have 2,476 in all.'], null,
    // the top line is the story in three chips (design review 12 Dec), not "1,353 + ( 1,353 − 230 ) ="
    ['Huda 1,353 · Ali 230 fewer · In all', 'Huda 1,353 · Ali 230 fewer · In all 2,476']],
  ['two-step story, more + in all (spec)', 'Ben has 24 stickers. Sam has 13 more stickers than Ben. How many stickers do they have in all?', [61],
    { mode: 'compare', bars: [{ label: 'Ben', value: 24 }, { label: 'Sam', value: '?' }], diff: '?' },
    ['Ben: 24.', 'Sam has 13 more. So Sam\'s bar is longer.', 'We know Ben\'s bar and the gap. The long bar is ? . It is more: add.', '24 + 13 = 37. Sam has 37.', 'How many in all? We know both parts. The whole is ? . Put them together: add.', '24 + 37 = 61. Why? The two bars together: Ben 24 and Sam 37. Class echo Ben and Sam have 61 in all.'], null,
    ['Ben 24 · Sam 13 more · In all', 'Ben 24 · Sam 13 more · In all 61']],
  ['compare, nothing to work out: no plan, no NaN', 'Compare the bars.', [], { mode: 'compare', bars: [{ label: 'A', value: '?' }, { label: 'B', value: '?' }], diff: '?' }, null],
  ['equal groups 3 × 12 (spec)', '3 × 12 =', [36], { mode: 'equal', groups: 3, each: 12, total: '?' },
    ['One part is 12.', 'There are 3 equal parts. Each part is 12.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by 12: 12, 24, ? .', '3 × 12 = 36. The whole is 36. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 3 groups of 12 make 36.']],
  ['equal groups, more than 6 parts', '8 × 9 =', [72], { mode: 'equal', groups: 8, each: 9, total: '?' },
    ['One part is 9.', 'There are 8 equal parts. Each part is 9.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by 9: 9, 18, ..., 63, ? .', '8 × 9 = 72. The whole is 72. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 8 groups of 9 make 72.']],
  ['equal groups, the problem order (30 × 4)', '30 × 4 =', [120], { mode: 'equal', groups: 4, each: 30, total: '?', answer: 120 },
    ['One part is 30.', 'There are 4 equal parts. Each part is 30.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by 30: 30, 60, 90, ? .', '30 × 4 = 120. The whole is 120. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 4 groups of 30 make 120.'], { a: 30, op: '*', b: 4 }],
  ['equal groups, 3 kg in g', '3 kg = g', [3000], { mode: 'equal', groups: 3, each: 1000, total: '?', answer: 3000, unit: 'g' },
    ['One part is 1,000 g.', 'There are 3 equal parts. Each part is 1,000.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by 1,000: 1,000, 2,000, ? .', '3 × 1,000 = 3,000. The whole is 3,000 g. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 3 groups of 1,000 g make 3,000 g.']],
  ['equal groups, share "1/3 of an amount is 20" (whole worked out)', '1/3 of an amount is 20. Find the whole. The whole is', [], { mode: 'share', total: 60, groups: 3, each: 20 },
    ['One part is 20.', 'There are 3 equal parts. Each part is 20.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by 20: 20, 40, ? .', '3 × 20 = 60. The whole is 60. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 3 groups of 20 make 60.']],
  ['group, no stored answer', 'How many groups of 3 can be made from 30? 30 ÷ 3 =', [], { mode: 'group', total: 30, each: 3, groups: 10 },
    ['We know the whole: 30.', 'One part is 3. Mark one part.', 'We know the whole and one part. How many parts is ? . How many 3s fit in 30? Divide.', 'Fit in 3s until we reach 30: 3, 6, ... 30.', 'Count the parts. 30 ÷ 3 = 10. 10 parts. Why? 10 × 3 = 30. Class echo There are 10 groups of 3 in 30.'], null, null, { grow: 9 }],
  ['group 27 ÷ 9 (spec)', '27 ÷ 9 =', [3], { mode: 'group', total: 27, each: 9, groups: '?' },
    ['We know the whole: 27.', 'One part is 9. Mark one part.', 'We know the whole and one part. How many parts is ? . How many 9s fit in 27? Divide.', 'Fit in 9s until we reach 27: 9, 18, 27.', 'Count the parts. 27 ÷ 9 = 3. 3 parts. Why? 3 × 9 = 27. Class echo There are 3 groups of 9 in 27.']],
  ['part-whole, whole worked out (spec)', 'The parts are 8, 6, 4 and 3. Find the whole.', [], { mode: 'partwhole', whole: 21, parts: [8, 6, 4, 3] },
    ['The parts are 8, 6, 4 and 3.', 'We know every part. The whole is ? . Put the parts together: add.', 'Add the first two parts. 8 + 6 = 14.', 'Add the next part. 14 + 4 = 18.', 'Add the last part. 18 + 3 = 21. The whole is 21. Why? The parts make the whole: 8 + 6 + 4 + 3 = 21. Class echo 8, 6, 4 and 3 make 21.']],
  ['part-whole, missing part worked out', '8 = 3 +', [], { mode: 'partwhole', whole: 8, parts: [3, 5] },
    ['We know the whole: 8.', 'One part is 3. The other part is ? .', 'We know the whole and one part. One part is ? . Take away what we know: subtract.', '8 − 3 = 5. The missing part is 5. Why? The parts make the whole: 3 + 5 = 8. Class echo 3 and 5 make 8.']],
  ['share, no stored answer', '96 ÷ 4 =', [], { mode: 'share', total: 96, groups: 4, each: 24 },
    ['We know the whole: 96.', 'Cut the bar into 4 equal parts.', 'We know the whole. The parts are equal. One part is ? . Share equally: divide.', 'Split 96 into 80 and 16. Share 80 first. 80 ÷ 4 = 20.', 'Share the other 16. 16 ÷ 4 = 4.', '20 + 4 = 24. One part is 24. Why? All the parts are the same size, so we divide the whole by the number of parts. Class echo 4 equal parts of 24 make 96.']],
  ['equal groups, each unknown (3x = 21)', 'Solve 3x = 21. x =', [], { mode: 'equal', groups: 3, each: '?', total: 21 },
    ['We know the whole: 21.', 'Cut the bar into 3 equal parts.', 'We know the whole. The parts are equal. One part is ? . Share equally: divide.', 'Share 21, one at a time, until none are left. How many in each part?', '21 ÷ 3 = 7. One part is 7. Why? All the parts are the same size, so we divide the whole by the number of parts. Class echo 3 equal parts of 7 make 21.']],
  ['cookies (the set-up answers a different question): no plan', 'Recipes 6 cookies use 60 g chocolate chips. Amir has 240 g. Find the greatest number of cookies. ___ cookies', [], { mode: 'group', total: 240, each: 60, groups: '?', answer: 4 }, null],
  ['algebra pairs: no plan', '3a + b = 12. Find every pair of whole numbers that works.', [], { mode: 'partwhole', whole: 12, parts: [2, 2, 2, 6] }, null],
  ['algebra pairs with a "?": no plan', 'a + b = 10. Find all the pairs.', [7], { mode: 'partwhole', whole: 10, parts: [3, '?'] }, null],
  ['a factor question (7 × 4 is not 30): how many 4s fit, and what is left', 'Is 4 a factor of 30?', [], { mode: 'equal', groups: 7, each: 4, total: 30 },
    ['We know the whole: 30.', 'One group is 4. Mark one group.', 'We know the whole and one group. How many groups is ? . How many 4s fit in 30? Divide.', 'Fit in 4s until no more fit. 7 × 4 = 28. 30 − 28 = 2 left.', '30 ÷ 4 = 7 r 2. 7 groups and 2 left. Why? 7 × 4 = 28, and 28 + 2 = 30. Class echo 30 is 7 groups of 4 and 2 left.']],
  ['remainder, one more is needed', '30 children. A car takes 4. How many cars are needed? 30 ÷ 4 = r Answer: cars', [30, 4, 7, 2, 8], { mode: 'group', total: 30, each: 4, groups: '?', answer: 8 },
    ['We know the whole: 30 children.', 'One group is 4. Mark one group.', 'We know the whole and one group. How many groups is ? . How many 4s fit in 30? Divide.', 'Fit in 4s until no more fit. 7 × 4 = 28. 30 − 28 = 2 left.', '30 ÷ 4 = 7 r 2. The 2 left need one more: 7 + 1 = 8 cars. Why? 7 × 4 = 28, and 28 + 2 = 30. Class echo 30 is 7 groups of 4 and 2 left.']],
  ['isosceles triangle: take away, then share by 2', 'The triangle is isosceles. Find angle a. a40° 180° − 40° = ÷ 2 =', [140, 140, 70], { mode: 'partwhole', whole: 180, parts: [40, '?', '?'], unit: '°' },
    ['We know the whole: 180°.', 'One part is 40°. The other part is ? .', 'We know the whole and one part. One part is ? . Take away what we know: subtract.', '180 − 40 = 140. The missing part is 140°.', 'Now use 140. We know the whole. The parts are equal. One part is ? . Share equally: divide.', 'Think: 2 times what number is 140? 2 × ? = 140.', '140 ÷ 2 = 70. One part is 70°. Why? All the parts are the same size, so we divide the whole by the number of parts. Class echo 2 equal parts of 70° make 140°.']],
  ['a letter in an equation', 'Solve x + 3 = 8. x =', [5], { mode: 'partwhole', whole: 8, parts: ['x', 3] },
    ['We know the whole: 8.', 'One part is 3. The other part is x.', 'We know the whole and one part. One part is x. Take away what we know: subtract.', '8 − 3 = 5. So x = 5. Why? The parts make the whole: 5 + 3 = 8. Class echo 5 and 3 make 8.']],
  ['riyals and dirhams, take away', 'Subtract the money. QR 6 and 20 dh − QR 2 and 50 dh = QR and dh', [3, 70], { mode: 'partwhole', whole: 'QR 6 and 20 dh', parts: ['QR 2 and 50 dh', '?'], unit: 'QR', answer: 'QR 3 and 70 dh' },
    ['We know the whole: QR 6 and 20 dh.', 'One part is QR 2 and 50 dh. The other part is ? .', 'We know the whole and one part. One part is ? . Take away what we know: subtract.', 'Take away QR 2 and 50 dh in 2 jumps: 50 dh, then QR 2. QR 6 and 20 dh − 50 dh = QR 5 and 70 dh.', 'QR 5 and 70 dh − QR 2 = QR 3 and 70 dh. That is the missing part. Why? The parts make the whole: QR 2 and 50 dh + QR 3 and 70 dh = QR 6 and 20 dh. Class echo QR 2 and 50 dh and QR 3 and 70 dh make QR 6 and 20 dh.']],
  ['riyals and dirhams, count up', 'Count on to find the difference. QR 5 − QR 3 and 65 dh', [1, 35], { mode: 'compare', bars: [{ label: 'QR 5', value: 5 }, { label: 'QR 3 and 65 dh', value: 3.65 }], diff: '?', unit: 'QR', answer: 'QR 1 and 35 dh' },
    ['The long bar: QR 5.', 'The short bar: QR 3 and 65 dh. Start both bars on the same line.', 'We know both bars. The gap is ? . Take the short bar from the long bar: subtract.', 'Count up from QR 3 and 65 dh to QR 5 to find QR 5 − QR 3 and 65 dh. +35 dh to QR 4, then +QR 1 to QR 5.', '35 dh + QR 1 = QR 1 and 35 dh. So QR 5 − QR 3 and 65 dh = QR 1 and 35 dh. That is the gap. Why? QR 3 and 65 dh + QR 1 and 35 dh = QR 5. Class echo QR 5 is QR 1 and 35 dh more than QR 3 and 65 dh.']],
  ['perimeter: the sides unfold', 'A rectangle is 9 cm long and 4 cm wide. Find the perimeter.', [26], { mode: 'partwhole', whole: '?', parts: [9, 4, 9, 4], answer: 26, unit: 'cm' },
    ['The perimeter is all the way around: 4 sides.', 'Unfold the sides into one bar: 9, 4, 9 and 4.', 'We know every part. The whole is ? . Put the parts together: add.', 'Add the first two parts. 9 + 4 = 13.', 'Add the next part. 13 + 9 = 22.', 'Add the last part. 22 + 4 = 26. The perimeter is 26 cm. Why? All 4 sides are in the bar: 9 + 4 + 9 + 4 = 26. Class echo The perimeter is 26 cm.']],
  ['a split with nothing to find (43 into 40 and 3, ÷ 10): no plan', 'Dexter finds 43 ÷ 10. He splits 43 into 40 and 3. Complete.', [], { mode: 'partwhole', whole: 43, parts: [40, 3] }, null],
  ['regression: part-whole 425 + 238', 'A school has 425 books. It buys 238 more. Find how many books it has now.', [663], { mode: 'partwhole', whole: '?', parts: [425, 238], answer: 663 },
    ['One part is 425.', 'The other part is 238.', 'We know both parts. The whole is ? . Put the parts together: add.', 'Add 238 in 2 jumps: 38, then 200. 425 + 38 = 463.', '463 + 200 = 663. The whole is 663 books. Why? The parts make the whole: 425 + 238 = 663. Class echo 425 and 238 make 663.']],
  ['regression: share 1,000 ÷ 10', '1,000 ÷ 10 =', [100], { mode: 'share', total: 1000, groups: 10, each: '?', answer: 100 },
    ['We know the whole: 1,000.', 'Cut the bar into 10 equal parts.', 'We know the whole. The parts are equal. One part is ? . Share equally: divide.', 'Think: 10 times what number is 1,000? 10 × ? = 1,000.', '1,000 ÷ 10 = 100. One part is 100. Why? All the parts are the same size, so we divide the whole by the number of parts. Class echo 10 equal parts of 100 make 1,000.']],
  ['two answers: a sum and a gap','a + b = 30. a is 4 more than b. Find a and b.',[17,13],{mode:'compare',bars:[{label:'a',value:17},{label:'b',value:13}],diff:'?'},
    ['a and b have the same part. a has 4 extra.', 'Together they make 30.', 'Take away the extra 4: subtract. 30 − 4 = 26. Now the 2 parts are equal.', '2 equal parts make 26. One part is ? . Share equally: divide.', '26 ÷ 2 = 13. So b = 13.', 'Put the extra 4 back: add. 13 + 4 = 17. So a = 17. Why? 17 + 13 = 30. Class echo 17 and 13 make 30.']],
  ['two answers: s is half of r','r + s = 18. s is half of r. Find r and s.',[],{mode:'equal',groups:3,each:6,total:18},
    ['r is 2 times s. s is 1 part, so r is 2 parts.', 'Together they make 18. That is 3 equal parts.', '3 equal parts make 18. One part is ? . Share equally: divide.', '18 ÷ 3 = 6. So s = 6.', 'r is 2 parts: multiply. 2 × 6 = 12. So r = 12. Why? 12 + 6 = 18. Class echo 12 and 6 make 18.']],
  ['two answers: 3x + 3 = 21','Solve 3x + 3 = 21. 3x = x =',[18,6],{mode:'partwhole',whole:21,parts:['x','x','x',3]},
    ['We know the whole: 21.', 'One part is 3. The other part is 3x.', 'We know the whole and one part. One part is 3x. Take away what we know: subtract.', 'Take away 3 in 2 jumps: 1, then 2. 21 − 1 = 20.', '20 − 2 = 18. So 3x = 18.', 'Now use 18. We know the whole. The parts are equal. One part is x. Share equally: divide.', 'Share 18, one at a time, until none are left. How many in each part?', '18 ÷ 3 = 6. So x = 6. Why? All the parts are the same size, so we divide the whole by the number of parts. Class echo 3 equal parts of 6 make 18.']],
  ['write the equation','1 cube is y. 1 counter is 1. Write the equation. y y = 20 ___ = 20',[],{mode:'partwhole',whole:20,parts:['y','y',4]},
    ['One part is y. We do not know its number yet. The whole is 20.', 'There are 2 equal parts of y. Equal parts: multiply. 2 × y is written 2y.', 'One more part is 4. Put it with 2y: add. 2y + 4.', 'The parts make the whole. So we write 2y + 4 = 20. Why? All the parts together make the whole, 20. Class echo 2 y plus 4 equals 20.']],
  ['long division with a remainder','6,253 ÷ 4 Th H T O 4 6 2 5 3 r',[1563,1],{mode:'share',total:6253,groups:4,each:'?',answer:'1563 r 1'},
    ['We know the whole: 6,253.', 'Cut the bar into 4 equal parts.', 'We know the whole. The parts are equal. One part is ? . Share equally: divide.', 'Share 4,000. 4,000 ÷ 4 = 1,000. 2,253 still to share.', 'Now share 2,000. 2,000 ÷ 4 = 500. 253 still to share.', 'Now share 240. 240 ÷ 4 = 60. 13 still to share.', 'Now share 12. 12 ÷ 4 = 3. 1 left. It is too few to share.', '1,000 + 500 + 60 + 3 = 1,563. 1 left over: 1,563 r 1. Why? 4 × 1,563 = 6,252, and 6,252 + 1 = 6,253. Class echo 6,253 is 4 parts of 1,563 and 1 left.']],
  ['compare calculations, add','Write <, > or =. 345 + 120 345 + 150',[],{mode:'partwhole',whole:'?',parts:[345,120]},
    ['Draw 345 + 120 as a bar.', 'Draw 345 + 150. Start on the same line.', 'Both have 345. Look at the other part: 120 and 150.', 'The second bar is longer. 345 + 120 < 345 + 150. Why? The same part and more makes more. 120 is less than 150. Class echo 345 + 120 is less than 345 + 150.']],
  ['compare calculations, take away from the same','Which answer is greater? Circle. ?410?510 983 − 410983 − 510',[983,510],{mode:'partwhole',whole:983,parts:[410,'?']},
    ['Draw 983 − 410 as a bar.', 'Draw 983 − 510. Start on the same line.', 'Both start with 983. Look at what is taken away: 410 and 510.', 'The white part is what is left. It is longer in the first bar. 983 − 410 > 983 − 510. Why? Take away less, and more is left. 410 is less than 510. Class echo 983 − 410 is greater than 983 − 510.']],
  ['compare calculations, take away the same','Write <, > or =. 789 − 593 889 − 593',[],{mode:'partwhole',whole:789,parts:[593,'?']},
    ['Draw 789 − 593 as a bar.', 'Draw 889 − 593. Start on the same line.', 'Both take away 593. Look at the start: 789 and 889.', 'The white part is what is left. It is longer in the second bar. 789 − 593 < 889 − 593. Why? Start with more, and more is left. 889 is more than 789. Class echo 789 − 593 is less than 889 − 593.']],
  ['money groups in riyals and dirhams','Caps cost QR 3 and 60 dh each. Find the cost of 3 caps.',[10,80],{mode:'equal',groups:3,each:360,total:'?',unit:'dh'},
    ['One part is QR 3 and 60 dh.', 'There are 3 equal parts. Each part is QR 3 and 60 dh.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by QR 3 and 60 dh: QR 3 and 60 dh, QR 7 and 20 dh, ? .', '3 × QR 3 and 60 dh = QR 10 and 80 dh. That is the whole. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 3 groups of QR 3 and 60 dh make QR 10 and 80 dh.']],
  ['a gap in a table','Find the missing number. Class A Class B Total Car 5 10',[5],{mode:'partwhole',whole:10,parts:[5,null]},
    ['We know the whole: 10.', 'One part is 5. The other part is ? .', 'We know the whole and one part. One part is ? . Take away what we know: subtract.', '10 − 5 = 5. The missing part is 5. Why? The parts make the whole: 5 + 5 = 10. Class echo 5 and 5 make 10.']],
  ['price times a number of things: 3 parts, not QR 3 parts','Ali buys 3 toys. Each toy costs QR 18. How much does he pay?',[54],{mode:'equal',groups:3,each:18,total:'?',unit:'QR'},
    ['One part is QR 18.', 'There are 3 equal parts. Each part is QR 18.', 'The parts are equal. The whole is ? . Equal parts: multiply.', 'Count by QR 18: QR 18, QR 36, ? .', '3 × QR 18 = QR 54. The whole is QR 54. Why? Every part is the same size, so we can multiply instead of adding again and again. Class echo 3 groups of QR 18 make QR 54.']],
  ['change: where the 61 dh comes from','Ali buys a pencil for 36 dh and a ruler for 25 dh. Ali pays with QR 1. How much change does Ali get?',[39],{mode:'partwhole',whole:100,parts:[61,'?'],unit:'dh',answer:39},
    ['First: 36 dh + 25 dh = 61 dh. We know the whole: 100 dh.', 'One part is 61 dh. The other part is ? .', 'We know the whole and one part. One part is ? . Take away what we know: subtract.', 'Take away 61 dh in 2 jumps: 1 dh, then 60 dh. 100 dh − 1 dh = 99 dh.', '99 dh − 60 dh = 39 dh. The missing part is 39 dh. Why? The parts make the whole: 61 dh + 39 dh = 100 dh. Class echo 61 dh and 39 dh make 100 dh.']],
  ['ratio, the order of the words','Introduction to the ratio symbol green : purple = ? Circle 1 answer.',[2,6],{mode:'partwhole',whole:'?',parts:[2,6]},
    ['Green: 2 parts. Draw 1 box for each part.', 'Purple: 6 parts. Every part is the same size.', 'Write the parts in the same order as the words: green : purple = 2 : 6. Why? green: 2 parts, purple: 6 parts. Class echo green to purple is 2 to 6.']],
  ['ratio, more parts','Ratio problems Boys : girls = 3 : 5. There are 8 more girls than boys. Find the girls.',[20],{mode:'partwhole',whole:'?',parts:[3,5]},
    ['Boys: 3 parts. Draw 1 box for each part.', 'Girls: 5 parts. Every part is the same size.', 'Girls have more parts. How many more? Subtract. 5 − 3 = 2 more parts. That is the 8 more.', '2 parts make 8. One part is ? . Share equally: divide. 8 ÷ 2 = 4.', 'Girls: 5 equal parts of 4. Equal parts: multiply. 5 × 4 = 20. Why? Girls 20, Boys 12: 20 − 12 = 8. Class echo 5 parts of 4 make 20.']],
  ['for every','12 squares and 6 circles. Divide both by 6. For every squares, there are circles.',[2,1],{mode:'compare',bars:[{label:'squares',value:12},{label:'circles',value:6}],diff:'?'},
    ['12 squares and 6 circles.', 'Make the same number of equal groups in both bars. 6 groups fit both: divide both by 6. 12 ÷ 6 = 2 and 6 ÷ 6 = 1.', 'Look at 1 group. For every 2 squares, there is 1 circle. Why? 6 groups of 2 make 12. 6 groups of 1 make 6. Class echo For every 2 squares, there is 1 circle.']],
  ['put the same letters together','Simplify. 3y + 4 + 2y =',[],{mode:'partwhole',whole:'?',parts:['3y',4,'2y']},
    ['One part is y. We do not know its number yet.', 'There are 5 equal parts of y. Equal parts: multiply. 5 × y is written 5y.', 'One more part is 4. Put it with 5y: add. 5y + 4. Why? 5y is 5 × y, and 4 more. Class echo 5 times y, add 4.']],
  // the answer worked in parts (40 + 2) is not a second question: stop at 672 ÷ 16 = 42
  ['long division with an area model','Find 672 ÷ 16. Use the area model. 40+=What is left?672−64032− 672 ÷ 16 =',[42,40,2],{mode:'group',total:672,each:16,groups:'?',answer:42},
    ["We know the whole: 672.", "One part is 16. Mark one part.", "We know the whole and one part. How many parts is ? . How many 16s fit in 672? Divide.", "Fit in 40 parts first. 40 × 16 = 640.", "32 is left. Fit in 2 more. 2 × 16 = 32.", "40 + 2 = 42. 672 ÷ 16 = 42. 42 parts. Why? 42 × 16 = 672. Class echo There are 42 groups of 16 in 672."]],
  ['a sentence of its own: fits, gets, then','300 people chose a color.',[60],{mode:'share',total:300,groups:10,each:'?',fits:'Find 20% of 300.',gets:60,then:'Circle 60.'},
    ['The whole is 300. That is 100%.', 'Cut the bar into 10 equal parts. Each part is 10%.', 'We know the whole. The parts are equal. One part is ? . Share equally: divide.', 'Think: 10 times what number is 300? 10 × ? = 300.', '300 ÷ 10 = 30. One part is 30.', 'We want 20%: 2 equal parts. Equal parts: multiply. 2 × 30 = 60. Circle 60. Why? One part is 30, so 2 parts are 60. Class echo 20% of 300 is 60.']],
];
(async () => {
  const b = await chromium.launch(), p = await b.newPage(); let pass = 0, fail = 0;
  const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL ' + m); } };
  await p.goto(`http://127.0.0.1:${PORT}/lessons/g3-6-times-table-and-division-facts/index.html`);
  await p.waitForFunction(() => window.AwsajTK && window.AwsajTK.defs && window.AwsajTK.defs.barmodel, null, { timeout: 25000 });
  for (const [name, text, ans, cfg, want, ex, eqWant, more] of CASES) {
    const r = await p.evaluate(([text, ans, cfg, ex]) => {
      const d = window.AwsajTK.defs.barmodel, P = { text, ans, ex: ex || null };
      // the player's load: the answer hidden (when the problem has one and does not give it), then fromProb
      let c = Object.assign({ k: 'barmodel' }, JSON.parse(JSON.stringify(cfg)));
      if (ans.length) { const gives = (text.match(/\d[\d,]*(?:\.\d+)?/g) || []).map(x => +x.replace(/,/g, '')); c = d.hideAnswer(c, { hit: v => ans.some(a => Math.abs(a - v) < 1e-9) && !gives.some(g => Math.abs(g - v) < 1e-9) }) || c; }
      const c3 = d.fromProb(Object.assign({}, c), P); if (c3) c = Object.assign({ k: 'barmodel' }, c3);
      const S0 = d.init(c, {}); S0.rev = S0.rev || {}; S0.col = {}; S0.ink = [];
      const plan = d.demo({ start: JSON.stringify(S0), loaded: c }, P);
      let oldSteps = []; try { oldSteps = (d.steps({ s: S0 }) || []).map(s => s.say); } catch (e) { oldSteps = ['ERR ' + e]; }
      const eqOf = done => { const x = document.createElement('div'); x.innerHTML = plan.eq(done); return x.textContent.replace(/\s+/g, ' ').trim(); };
      if (!plan) return { none: true, oldSteps };
      const says = plan.steps.map(s => { const x = document.createElement('div'); x.innerHTML = s.say.replace(/<br\s*\/?>/gi, ' ').replace(/<span class="dm-(whyl|echo)"/g, ' $&'); return x.textContent.replace(/\s+/g, ' ').replace(/\?(?=\S)/, '? ').trim(); });
      // each step's run applies from the loaded state without error (the picture of every step)
      let runErr = ''; const S = JSON.parse(JSON.stringify(S0)); plan.steps.forEach((s, i) => { try { if (s.run) s.run(S); } catch (e) { runErr = `step ${i + 1}: ${e}`; } });
      // the group count (design review 12 Dec): the parts are not all drawn before they are counted; they appear one by one
      let grow = null; const gi = plan.steps.findIndex(s => /until we reach/.test(s.say));
      if (gi > 0 && plan.steps[gi].anim) { const old = document.getElementById('bmgrow'); if (old) old.remove();
        const box = document.createElement('div'); box.id = 'bmgrow'; box.style.cssText = 'position:fixed;left:0;top:0;width:700px;z-index:99999'; box.innerHTML = `<svg viewBox="0 0 700 ${plan.H}" width="700" height="${plan.H}">${plan.pics[gi](700)}</svg>`; document.body.appendChild(box);
        const h = plan.steps[gi].anim({ v: { box } }), hid = () => [...box.querySelectorAll('g[data-m]')].filter(g => /^e\d+$/.test(g.dataset.m) && +getComputedStyle(g).opacity === 0).length;
        grow = { at0: hid(), h }; window.__bmGrow = { box, hid, h }; }
      // the pictures before the last step: no answer box drawn
      const early = plan.pics.slice(0, -1).filter(f => /data-m="ans"/.test(f(700))).length;
      return { says, eq0: eqOf(false), eq1: eqOf(true), runErr, oldSteps, dmA: S.dmA, early, grow: grow && grow.at0 };
    }, [text, ans, cfg, ex]);
    ok(!(r.oldSteps || []).some(s => /NaN/.test(s)), `${name}: Show steps never say NaN (${(r.oldSteps || []).join(' | ')})`);
    if (want === null) { ok(r.none, `${name}: no plan (got ${r.says && r.says.join(' | ')})`); continue; }
    ok(!r.none, `${name}: has a plan`); if (r.none) continue;
    const says = r.says.map(s => s.replace(/Why\? ?/, 'Why? ').replace(/Class echo ?/, 'Class echo '));
    ok(says.length === want.length && says.every((s, i) => s === want[i]), `${name}:\n   got  ${says.join(' | ')}\n   want ${want.join(' | ')}`);
    // (a second sum, and long division place by place, may take 9)
    const most = /3x \+ 3|long division/.test(name) ? 9 : 7;
    ok(says.length >= 2 && says.length <= most, `${name}: 2 to ${most} steps`);
    ok(!says.some(s => /NaN|undefined/.test(s)), `${name}: no NaN`);
    const last = says[says.length - 1];
    ok(/Why\?/.test(last) && /Class echo/.test(last), `${name}: the last step has Why and Class echo`);
    ok(!says.slice(0, -1).some(s => /Class echo|Why\?/.test(s)), `${name}: Why and echo only on the last step`);
    ok(!r.runErr, `${name}: every step runs on the picture (${r.runErr})`);
    ok(!r.early || /altogether|in all|two answers/.test(name), `${name}: no answer box in the picture before the last step (${r.early})`);
    ok(!!r.dmA, `${name}: the last step shows the answer blue on the picture`);
    // (chips: their text joined without the spaces the layout gives them)
    const sq = x => x.replace(/\s+/g, '');
    if (eqWant) { ok(sq(r.eq0) === sq(eqWant[0]), `${name}: the top line before the end is "${eqWant[0]}" (got "${r.eq0}")`); ok(sq(r.eq1) === sq(eqWant[1]), `${name}: the top line at the end is "${eqWant[1]}" (got "${r.eq1}")`); }
    if (more && more.grow) {
      ok(r.grow === more.grow, `${name}: the count step starts with only the first part drawn (${r.grow} of ${more.grow} hidden)`);
      await p.waitForTimeout(800); const mid = await p.evaluate(() => window.__bmGrow.hid());
      ok(mid > 0 && mid < more.grow, `${name}: the parts appear one by one (${mid} still hidden after 0.8 s)`);
      await p.waitForTimeout(2600); const end = await p.evaluate(() => window.__bmGrow.hid());
      ok(end === 0, `${name}: every part is drawn when the count ends (${end} hidden)`);
    }
    // the answer box is empty until the end
    ok(!/\d\s*$/.test(r.eq0.replace(/\)$/, '')) || r.eq0 === '', `${name}: the equation's answer box is empty before the end (${r.eq0})`);
  }
  console.log(`${pass} passed, ${fail} failed`); await b.close(); process.exit(fail ? 1 : 0);
})();
