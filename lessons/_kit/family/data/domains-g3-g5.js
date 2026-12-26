// Domain pages, Grades 3 to 5. They go home at the end of the domain.
const { V, T, eq, L, box, dot, poly, FR, bar, grid, things, dish, book, cuboid, clock, digital, coin, note, tag, cards, colsum, arrow, right, at, rng } = require('../draw.js');
const NBT = ['Number and Operations in Base Ten', 'الأعداد والعمليات في النظام العشري'], OA = ['Operations and Algebraic Thinking', 'العمليات والتفكير الجبري'], NF = ['Number and Operations: Fractions', 'الأعداد والعمليات: الكسور'], MD = ['Measurement and Data', 'القياس والبيانات'], G = ['Geometry', 'الهندسة'];
const INK = '#1d2a3a';
// a dish with n small things in rows of per, k of them in another color
const full = (x, y, r, kind, n, per, s = .6, c, k = 0) => dish(x, y, r) + at(x, y, s, rng(n).map(i => things(kind, 1, (i % per - (per - 1) / 2) * 23, (Math.floor(i / per) - (Math.ceil(n / per) - 1) / 2) * 27, 1, i >= n - k ? 'red' : c)));
// a spoon as the side of a shape
const spoonSide = (x1, y1, x2, y2) => { const l = Math.hypot(x2 - x1, y2 - y1), s = l / 68, a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI + 90; return `<g transform="translate(${(x1 + x2) / 2} ${(y1 + y2) / 2}) rotate(${a.toFixed(1)}) scale(${s.toFixed(2)})"><ellipse cx="0" cy="-20" rx="8" ry="12" fill="#dfe5ea" stroke="${INK}" stroke-width="3.5"/><path d="M0 -8v38" stroke="${INK}" stroke-width="5" stroke-linecap="round"/></g>`; };
// a cup filled to a fraction, with n equal marks
const fill = (x, y, a, n, c = '#ffd66b') => { const h = 60; return `<rect x="${x - 19}" y="${y + 30 - h * a / n}" width="38" height="${h * a / n}" fill="${c}"/><path d="M${x - 19} ${y - 30}v60h38v-60" fill="none" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>` + rng(n - 1).map(i => L(x - 19, y + 30 - h * (i + 1) / n, x + 19, y + 30 - h * (i + 1) / n, INK, 1.8)).join(''); };
const machine = (y, a, r1, r2, b, ca = INK, cb = 'red') => T(20, y, a, 24, ca) + arrow(38, y, 56, y, INK, 3) + box(62, y - 19, 52, 38, 'blue') + T(88, y + 1, r1, 20) + arrow(120, y, 138, y, INK, 3) + box(144, y - 19, 52, 38, 'green') + T(170, y + 1, r2, 20) + arrow(202, y, 220, y, INK, 3) + T(239, y, b, 24, cb);
const bag = (x, y, s) => `<path d="M${x - 24} ${y - 22}q24 10 48 0l6 50h-60z" fill="#fbe3a4" stroke="${INK}" stroke-width="4" stroke-linejoin="round"/>` + T(x, y + 9, s, 15);
// a first quadrant, 0 to 6 and 0 to 5
const U = 17, OX = 26, OY = 100, P = (a, b) => [OX + a * U, OY - b * U];
const plane = (...g) => rng(6).map(i => L(OX + (i + 1) * U, OY, OX + (i + 1) * U, OY - 5 * U, '#c5ced8', 1.5) + T(OX + (i + 1) * U, OY + 11, i + 1, 10)).join('') + rng(5).map(i => L(OX, OY - (i + 1) * U, OX + 6 * U, OY - (i + 1) * U, '#c5ced8', 1.5) + T(OX - 10, OY - (i + 1) * U, i + 1, 10)).join('') + T(OX - 9, OY + 10, 0, 10) + L(OX, OY, OX + 6 * U + 6, OY, INK, 3) + L(OX, OY, OX, OY - 5 * U - 6, INK, 3) + g.flat(9).join('');
const pt = (a, b) => dot(...P(a, b), 4.5, 'red');

module.exports = [
  { id: 'G3.NBT', title: NBT,
    learn: [['**Rounding:** to the nearest 10 or 100', '**التقريب:** إلى أقرب 10 أو 100', 'round-number'], ['**Addition:** add up to {1,000}', '**الجمع:** جمع الأعداد حتى {1,000}', 'column-method'], ['**Subtraction:** find the difference', '**الطرح:** إيجاد الفرق بين عددين', 'difference']],
    words: ['round-number', 'exchange', 'total', 'difference'],
    act: ['Pages in two books', 'صفحات كتابين'], need: ['2 books, paper, pencil', 'كتابان وورق وقلم رصاص'], min: 10,
    steps: [
      ['Two books: 362 and 185 pages. Ask: **“What is each to the nearest 100?”** 400, 200.', 'في الكتاب الأول 362 صفحة، وفي الثاني 185 صفحة. اسألوا: **«ما تقريب كل عدد إلى أقرب 100؟»** 400 و200.', V(at(34, 32, .8, book(0, 0, 'blue')), T(100, 32, 362, 26), arrow(138, 32, 172, 32, INK), T(214, 32, 400, 26, 'red'), at(34, 88, .8, book(0, 0, 'green')), T(100, 88, 185, 26), arrow(138, 88, 172, 88, INK), T(214, 88, 200, 26, 'red'))],
      ['Ask: **“How many pages altogether?”** The total is 547. It is close to {400 + 200}.', 'اسألوا: **«كم صفحة في الكتابين؟»** المجموع 547، وهو قريب من {400 + 200}.', V(colsum(['362', '+ 185', '547'], 172, 30))],
      ['Ask: **“How many more pages are in the first book?”** The difference is 177.', 'اسألوا: **«بكم صفحة يزيد الكتاب الأول على الثاني؟»** الفرق 177 صفحة.', V(colsum(['362', '− 185', '177'], 172, 30))]],
    ask: [['Is 362 closer to 300 or 400? Why?', '400, because 362 is more than 350, the halfway number.'], ['هل 362 أقرب إلى 300 أم إلى 400؟ لماذا؟', 'إلى 400، لأن 362 أكبر من المنتصف 350.']] },

  { id: 'G3.MD', title: MD,
    learn: [['**Shapes:** find area and perimeter', '**الأشكال:** إيجاد المساحة والمحيط', 'perimeter'], ['**Mass:** use kilograms and grams', '**الكتلة:** الكيلوغرام والغرام', 'mass'], ['**Time:** find how long something takes', '**الوقت:** حساب المدة', 'duration'], ['**Graphs:** read and draw graphs', '**البيانات:** قراءة التمثيل البياني ورسمه', 'bar-graph']],
    words: ['area', 'perimeter', 'side', 'duration'],
    act: ['Measure the floor tiles', 'نقيس بلاط الأرض'], need: ['floor or wall tiles, a clock', 'بلاط الأرض أو الجدار، وساعة'], min: 10,
    steps: [
      ['Find 3 rows of 4 tiles. Ask: **“What is the area?”** The area is 12 tiles.', 'اختاروا 3 صفوف، في كل صف 4 بلاطات. اسألوا: **«ما المساحة؟»** المساحة 12 بلاطة.', V(grid(18, 15, 3, 4, 30, 12), T(196, 60, '3 × 4 = 12', 20, 'red'))],
      ['Move a finger around the edge. Ask: **“What is the perimeter?”** {4 + 3 + 4 + 3 = 14} tile sides.', 'مرّروا الإصبع حول الشكل. اسألوا: **«ما المحيط؟»** {4 + 3 + 4 + 3 = 14} ضلعًا.', V(grid(78, 24, 3, 4, 24), `<rect x="78" y="24" width="96" height="72" fill="none" stroke="#d62839" stroke-width="6"/>`, T(126, 10, 4, 18), T(126, 110, 4, 18), T(60, 60, 3, 18), T(192, 60, 3, 18), T(230, 60, 14, 28, 'red'))],
      ['Say: **“We started at 4:50 and finished at 5:05. How long did it take?”** 15 minutes.', 'قولوا: **«بدأنا في الساعة 4:50 وانتهينا في الساعة 5:05. كم المدة؟»** 15 دقيقة.', V(digital(55, 40, '4:50'), arrow(108, 40, 150, 40), digital(205, 40, '5:05'), eq(94, '15 min'))]],
    ask: [['2 rows of 6 tiles also make 12 tiles. Is the perimeter 14?', 'No. {6 + 2 + 6 + 2 = 16}. The area is the same, but the perimeter is not.'], ['لدينا صفان، في كل صف 6 بلاطات، أي 12 بلاطة أيضًا. هل المحيط 14؟', 'لا. {6 + 2 + 6 + 2 = 16}. المساحة متساوية، لكن المحيط مختلف.']] },

  { id: 'G3.OA', title: OA,
    learn: [['**Multiplication:** the times tables', '**الضرب:** جداول الضرب', 'equal-groups'], ['**Division:** make equal groups', '**القسمة:** تكوين مجموعات متساوية', 'divide'], ['**Problems:** solve them in two steps', '**المسائل:** حل مسائل من خطوتين', 'two-step']],
    words: ['multiply', 'divide', 'row', 'product'],
    act: ['Share the beans', 'نوزّع الفاصوليا'], need: ['30 dry beans, 3 plates', '30 حبة فاصوليا جافة، و3 أطباق'], min: 10,
    steps: [
      ['Make 4 rows of 6 beans. Ask: **“How many beans altogether?”** {4 × 6 = 24}', 'كوّنوا 4 صفوف، في كل صف 6 حبات. اسألوا: **«كم حبة لدينا؟»** {4 × 6 = 24}', V(things('bean', 24, 16, 18, 6, undefined, 23, 28), T(204, 60, '4 × 6 = 24', 18, 'red'))],
      ['Share the 24 beans equally on 3 plates. Ask: **“How many are on each plate?”** {24 ÷ 3 = 8}', 'وزّعوا 24 حبة بالتساوي على 3 أطباق. اسألوا: **«كم حبة في كل طبق؟»** {24 ÷ 3 = 8}', V([44, 130, 216].map(x => full(x, 40, 39, 'bean', 8, 4)), eq(98, '24 ÷ 3 = 8'))],
      ['Put 2 more beans on each plate. Ask: **“How many altogether now?”** {3 × 10 = 30}', 'ضعوا حبتين أخريين في كل طبق. اسألوا: **«كم حبة لدينا الآن؟»** {3 × 10 = 30}', V([44, 130, 216].map(x => full(x, 40, 39, 'bean', 10, 5, .56, undefined, 0)), eq(98, '3 × 10 = 30'))]],
    ask: [['We know that {4 × 6 = 24}. What is {6 × 4}? Why?', 'It is 24 too. When we change the order, the product stays the same.'], ['نعرف أن {4 × 6 = 24}. ما ناتج {6 × 4}؟ لماذا؟', 'الناتج 24 أيضًا. عندما نغيّر الترتيب، لا يتغيّر ناتج الضرب.']] },

  { id: 'G3.NF', title: NF,
    learn: [['**Fractions:** read and write them', '**الكسور:** قراءتها وكتابتها', 'numerator'], ['**Equivalent fractions:** {1/2 = 2/4}', '**الكسور المتكافئة:** {1/2 = 2/4}', 'equivalent'], ['**More than 1:** fractions like {5/4}', '**أكبر من 1:** كسور مثل {5/4}', 'improper-fraction']],
    words: ['equal-parts', 'numerator', 'denominator', 'equivalent'],
    act: ['Fold paper', 'نطوي الورق'], need: ['2 equal paper strips, a pencil', 'شريطان متساويان من الورق وقلم'], min: 10,
    steps: [
      ['Fold a strip into 4 equal parts. Color 3 parts. Ask: **“What fraction is it?”** Three fourths.', 'اطووا شريطًا إلى 4 أجزاء متساوية. لوّنوا 3 أجزاء. اسألوا: **«ما الكسر؟»** ثلاثة أرباع.', V(bar(12, 38, 184, 44, 4, 3), FR(228, 60, 3, 4, 'red', 32))],
      ['Fold the same strip into 8 equal parts. Ask: **“How many are colored?”** 6 parts.', 'اطووا الشريط نفسه إلى 8 أجزاء متساوية. اسألوا: **«كم جزءًا ملوّنًا فيه؟»** 6 أجزاء.', V(bar(8, 42, 164, 40, 8, 6), at(208, 62, .82, FR(-22, 0, 3, 4), T(6, 0, '=', 26), FR(34, 0, 6, 8)))],
      ['Fold the other strip into 8 parts. Color 5. Ask: **“Which is more, {3/4} or {5/8}?”** {3/4} is more.', 'اطووا الشريط الآخر إلى 8 أجزاء. لوّنوا 5. اسألوا: **«أيهما أكبر: {3/4} أم {5/8}؟»** {3/4} أكبر.', V(bar(12, 12, 184, 38, 8, 6), FR(228, 31, 6, 8, 'red', 21), bar(12, 70, 184, 38, 8, 5, 'blue'), FR(228, 89, 5, 8, 'ink', 21))]],
    ask: [['Which is more, {2/3} or {2/6}? Why?', '{2/3} is more. Thirds are bigger parts than sixths.'], ['أيهما أكبر: {2/3} أم {2/6}؟ لماذا؟', '{2/3} أكبر. الثلث جزء أكبر من السدس.']] },

  { id: 'G3.G', title: G,
    learn: [['**Polygons:** shapes with straight sides', '**المضلعات:** أشكال أضلاعها مستقيمة', 'polygon'], ['**Triangles:** name them by their sides', '**المثلثات:** تسميتها بحسب أضلاعها', 'isosceles-triangle'], ['**Quadrilaterals:** shapes with 4 sides', '**الأشكال الرباعية:** لها 4 أضلاع', 'quadrilateral']],
    words: ['polygon', 'equilateral-triangle', 'quadrilateral', 'right-angle'],
    act: ['Shapes with spoons', 'أشكال بالملاعق'], need: ['4 equal spoons, a book', '4 ملاعق متساوية وكتاب'], min: 5,
    steps: [
      ['Make a triangle with 3 spoons. Ask: **“Are the sides equal?”** Yes. It is an equilateral triangle.', 'كوّنوا مثلثًا من 3 ملاعق. اسألوا: **«هل الأضلاع متساوية؟»** نعم، هذا مثلث متساوي الأضلاع.', V(spoonSide(78, 106, 130, 16), spoonSide(130, 16, 182, 106), spoonSide(182, 106, 78, 106))],
      ['Make a square with 4 spoons. Check with a book. Ask: **“Are the corners right angles?”** Yes.', 'كوّنوا مربعًا من 4 ملاعق. تحققوا بركن الكتاب. اسألوا: **«هل الزوايا قائمة؟»** نعم.', V(spoonSide(84, 106, 84, 14), spoonSide(84, 14, 176, 14), spoonSide(176, 14, 176, 106), spoonSide(176, 106, 84, 106), right(93, 97), right(93, 23, 14, 90), right(167, 23, 14, 180), right(167, 97, 14, 270), T(130, 60, '90°', 22, 'red'))],
      ['Push the top to one side. Ask: **“Is it still a square?”** No. It is still a quadrilateral.', 'ادفعوا الضلع العلوي جانبًا. اسألوا: **«هل ما زال مربعًا؟»** لا، لكنه ما زال شكلًا رباعيًا.', V(spoonSide(64, 100, 110, 22), spoonSide(110, 22, 200, 22), spoonSide(200, 22, 154, 100), spoonSide(154, 100, 64, 100))]],
    ask: [['Is a circle a polygon? Why?', 'No. A polygon has straight sides. A circle has no straight sides.'], ['هل الدائرة مضلع؟ لماذا؟', 'لا. أضلاع المضلع مستقيمة، والدائرة ليس لها أضلاع مستقيمة.']] },

  { id: 'G4.NBT', title: NBT,
    learn: [['**Place value:** numbers to {1,000,000}', '**القيمة المنزلية:** الأعداد حتى {1,000,000}', 'million'], ['**Add and subtract** large numbers', '**الجمع والطرح:** جمع أعداد كبيرة وطرحها', 'column-method'], ['**Multiply and divide** large numbers', '**الضرب والقسمة:** ضرب أعداد كبيرة وقسمتها', 'area-model']],
    words: ['digit', 'estimate', 'sum', 'quotient'],
    act: ['Number cards', 'بطاقات الأرقام'], need: ['4 small papers, a pencil', '4 أوراق صغيرة وقلم رصاص'], min: 10,
    steps: [
      ['Write 3, 4, 6 and 8. Ask: **“What are the greatest and least numbers?”** {8,643} and {3,468}.', 'اكتبوا 3 و4 و6 و8 على الأوراق. اسألوا: **«ما أكبر عدد؟ وما أصغر عدد؟»** {8,643} و{3,468}.', V(cards([8, 6, 4, 3], 31), cards([3, 4, 6, 8], 89))],
      ['Ask: **“What is the sum?”** Estimate first: {9,000 + 3,000 = 12,000}. The sum is {12,111}.', 'اسألوا: **«ما المجموع؟»** قدّروا أولًا: {9,000 + 3,000 = 12,000}. المجموع {12,111}.', V(colsum(['8,643', '+ 3,468', '12,111'], 192, 29))],
      ['Ask: **“What is {8,643 ÷ 3}?”** The quotient is {2,881}. Multiply to check.', 'اسألوا: **«ما ناتج {8,643 ÷ 3}؟»** ناتج القسمة {2,881}. نتحقق بالضرب.', V(eq(38, '8,643 ÷ 3 = 2,881'), eq(84, '2,881 × 3 = 8,643', 'ink'))]],
    ask: [['What is {8,643} to the nearest {1,000}? How do you know?', 'It is {9,000}. The halfway number is {8,500}, and {8,643} is more than that.'], ['ما تقريب {8,643} إلى أقرب {1,000}؟ كيف نعرف؟', 'التقريب هو {9,000}. المنتصف هو {8,500}، والعدد {8,643} أكبر منه.']] },

  { id: 'G4.OA', title: OA,
    learn: [['**Factors:** find factors and primes', '**العوامل:** إيجادها ومعرفة الأعداد الأولية', 'factor-pair'], ['**Times as many:** use multiplication', '**الأمثال:** المقارنة بالضرب', 'times-as-many'], ['**Patterns:** follow a rule', '**الأنماط:** اتباع قاعدة', 'growing-pattern']],
    words: ['factor', 'prime', 'remainder', 'times-as-many'],
    act: ['Rows of dates', 'صفوف من التمر'], need: ['13 dates, 4 plates', '13 تمرة، و4 أطباق'], min: 10,
    steps: [
      ['Put 12 dates in 3 equal rows, then in 2. Ask: **“How many are in each row?”** 4, then 6. They are factors of 12.', 'ضعوا 12 تمرة في 3 صفوف متساوية، ثم في صفين. اسألوا: **«كم تمرة في كل صف؟»** 4، ثم 6. هذه من عوامل 12.', V(things('date', 12, 16, 16, 4, undefined, 23, 28), things('date', 12, 134, 30, 6, undefined, 22, 28), T(51, 104, '3 × 4', 21, 'red'), T(189, 104, '2 × 6', 21, 'red'))],
      ['Try 13 dates. Ask: **“Can we make 2, 3 or 4 equal rows?”** No. We can only make 1 row of 13. 13 is prime.', 'جرّبوا 13 تمرة. اسألوا: **«هل يمكن أن نكوّن صفين أو 3 أو 4 صفوف متساوية؟»** لا، بل صف واحد فقط من 13. العدد 13 أولي.', V(things('date', 13, 14, 40, 13, undefined, 19.3), eq(92, '1 × 13 = 13'))],
      ['Share 13 dates on 4 plates. Ask: **“How many on each? How many are left?”** 3 on each, and 1 is left.', 'وزّعوا 13 تمرة على 4 أطباق بالتساوي. اسألوا: **«كم في كل طبق؟ وكم بقي؟»** 3 تمرات، وبقيت واحدة.', V([30, 84, 138, 192].map(x => full(x, 38, 25, 'date', 3, 3, .62)), things('date', 1, 238, 38, 1, 'red'), eq(94, '4 × 3 + 1 = 13'))]],
    ask: [['I have 5 dates. You have 3 times as many. How many dates do you have?', '15 dates, because {3 × 5 = 15}.'], ['لديّ 5 تمرات، ولديك 3 أمثال هذا العدد. كم تمرة لديك؟', '15 تمرة، لأن {3 × 5 = 15}.']] },

  { id: 'G4.NF', title: NF,
    learn: [['**Fractions:** compare and find equal ones', '**الكسور:** المقارنة والكسور المتكافئة', 'equivalent-fractions'], ['**Add, subtract and multiply** fractions', '**العمليات:** جمع الكسور وطرحها وضربها', 'mixed-number'], ['**Decimals:** like 0.3 and 0.24', '**الأعداد العشرية:** مثل 0.3 و0.24', 'hundredths']],
    words: ['half', 'fourth', 'decimal', 'dirham'],
    act: ['Parts of a riyal', 'أجزاء الريال'], need: ['1 coin of 50 dirhams, 3 of 25 (or paper circles)', 'قطعة من فئة 50 درهمًا و3 من فئة 25 (أو دوائر من ورق)'], min: 5,
    steps: [
      ['1 riyal is 100 dirhams. Show 50 dirhams. Ask: **“What part of a riyal is this?”** One half.', 'الريال يساوي 100 درهم. ضعوا 50 درهمًا. اسألوا: **«ما هذا الجزء من الريال؟»** نصف.', V(at(52, 60, 1.9, coin(0, 0, 50)), T(112, 60, '=', 26), FR(146, 60, 1, 2, 'red', 30), T(176, 60, '=', 26), T(222, 60, '0.50', 26, 'red'))],
      ['Show 25 dirhams. Ask: **“What part of a riyal is this?”** One fourth.', 'ضعوا 25 درهمًا. اسألوا: **«ما هذا الجزء من الريال؟»** ربع.', V(at(52, 60, 1.9, coin(0, 0, 25)), T(112, 60, '=', 26), FR(146, 60, 1, 4, 'red', 30), T(176, 60, '=', 26), T(222, 60, '0.25', 26, 'red'))],
      ['Put 3 coins of 25 dirhams together. Ask: **“What part of a riyal is this?”** Three fourths.', 'ضعوا معًا 3 قطع من فئة 25 درهمًا. اسألوا: **«ما هذا الجزء من الريال؟»** ثلاثة أرباع.', V([26, 70, 114].map(x => coin(x, 60, 25)), T(148, 60, '=', 22), FR(174, 60, 3, 4, 'red', 26), T(199, 60, '=', 22), T(233, 60, '0.75', 20, 'red'))]],
    ask: [['Which is more, 0.5 or 0.25? Why?', '0.5 is more. It is 50 hundredths, and 0.25 is 25 hundredths.'], ['أيهما أكبر: 0.5 أم 0.25؟ لماذا؟', '0.5 أكبر، لأنه يساوي 50 جزءًا من مئة، أما 0.25 فيساوي 25 جزءًا من مئة.']] },

  { id: 'G4.G', title: G,
    learn: [['**Angles:** name, measure and draw', '**الزوايا:** تسميتها وقياسها ورسمها', 'protractor'], ['**Lines:** parallel and perpendicular', '**المستقيمات:** المتوازية والمتعامدة', 'perpendicular'], ['**Symmetry:** find lines of symmetry', '**التماثل:** إيجاد محاور التماثل', 'line-of-symmetry']],
    words: ['line-of-symmetry', 'right-angle', 'obtuse-angle', 'straight-line'],
    act: ['A paper corner', 'زاوية من ورق'], need: ['1 sheet of paper, a clock', 'ورقة واحدة وساعة بعقارب'], min: 5,
    steps: [
      ['Fold the paper in half. Open it. Ask: **“Is the fold a line of symmetry?”** Yes. The two sides match.', 'اطووا الورقة من النصف، ثم افتحوها. اسألوا: **«هل خط الطي محور تماثل؟»** نعم، الجانبان متطابقان.', V(box(70, 14, 120, 92, '#FFF8E1', 0), L(130, 14, 130, 106, 'red', 5, '9 9'))],
      ['Fold it in half both ways. Ask: **“What angle do the folds make?”** A right angle, {90°}.', 'اطووها من النصف طولًا ثم عرضًا. اسألوا: **«ما الزاوية بين خطي الطي؟»** زاوية قائمة، {90°}.', V(box(12, 18, 108, 84, '#FFF8E1', 0), L(66, 18, 66, 102, 'red', 4, '8 8'), L(12, 60, 120, 60, 'red', 4, '8 8'), arrow(132, 60, 160, 60, INK), box(178, 39, 58, 45, 'gold', 0), right(178, 39, 14, 90), T(210, 20, '90°', 22, 'red'))],
      ['Put the paper corner on a clock at 4:00. Ask: **“Is the angle acute or obtuse?”** Obtuse, {120°}.', 'ضعوا ركن الورقة على ساعة عند 4:00. اسألوا: **«هل الزاوية حادة أم منفرجة؟»** منفرجة، {120°}.', V(clock(80, 60, 55, 4, 0), `<path d="M80 43A17 17 0 0 1 94.7 68.5" fill="none" stroke="#d62839" stroke-width="4"/>`, T(200, 60, '120°', 34, 'red'))]],
    ask: [['Two angles make a straight line. One is {110°}. What is the other?', '{70°}, because {110 + 70 = 180}.'], ['زاويتان متجاورتان على خط مستقيم. الأولى {110°}. ما الثانية؟', '{70°}، لأن {110 + 70 = 180}.']] },

  { id: 'G4.MD', title: MD,
    learn: [['**Shapes:** find area and perimeter', '**الأشكال:** إيجاد المساحة والمحيط', 'compound-shape'], ['**Units:** change meters to centimeters', '**الوحدات:** تحويل المتر إلى سنتيمتر', 'convert'], ['**Time:** read tables and schedules', '**الوقت:** قراءة الجداول والمواعيد', 'schedule']],
    words: ['perimeter', 'area', 'square-centimeter', 'millimeter'],
    act: ['Measure and draw', 'نقيس ونرسم'], need: ['paper, a pencil, a ruler', 'ورق وقلم رصاص ومسطرة'], min: 10,
    steps: [
      ['Draw a rectangle, {20 cm} long and {10 cm} wide. Ask: **“What is the perimeter?”** {60 cm}.', 'ارسموا مستطيلًا طوله {20 cm} وعرضه {10 cm}. اسألوا: **«ما المحيط؟»** {60 cm}.', V(`<rect x="66" y="27" width="128" height="64" fill="#fff" stroke="#d62839" stroke-width="6"/>`, T(130, 11, '20 cm', 16), T(130, 108, '20 cm', 16), T(33, 60, '10 cm', 16), T(227, 60, '10 cm', 16), T(130, 60, '60 cm', 24, 'red'))],
      ['{1 cm} is 10 millimeters. Ask: **“How many millimeters is the perimeter?”** 600 millimeters.', '{1 cm} يساوي 10 مليمترات. اسألوا: **«كم المحيط بالمليمتر؟»** 600 مليمتر.', V(T(48, 66, '60 cm', 25), arrow(97, 66, 137, 66), T(117, 44, '× 10', 18), T(199, 66, '600 mm', 25, 'red'))],
      ['Ask: **“What is the area?”** {20 × 10 = 200}. The area is 200 square centimeters.', 'اسألوا: **«ما المساحة؟»** {20 × 10 = 200}. المساحة 200 سنتيمتر مربع.', V(box(66, 27, 128, 64, 'gold', 0), T(130, 11, '20 cm', 16), T(33, 60, '10 cm', 16), T(130, 60, '200 cm²', 24, 'red'))]],
    ask: [['A trip starts at 4:30 and takes 90 minutes. When does it end?', 'At 6:00. 90 minutes is 1 hour and 30 minutes.'], ['تبدأ رحلة في الساعة 4:30 ومدتها 90 دقيقة. متى تنتهي؟', 'في الساعة 6:00، لأن 90 دقيقة تساوي ساعة واحدة و30 دقيقة.']] },

  { id: 'G5.NBT', title: NBT,
    learn: [['**Place value:** large numbers', '**القيمة المنزلية:** الأعداد الكبيرة', 'million'], ['**Division:** use long division', '**القسمة:** القسمة المطولة', 'long-division'], ['**Decimals:** add and multiply them', '**الأعداد العشرية:** جمعها وضربها', 'thousandths']],
    words: ['decimal-point', 'ten-times', 'total', 'estimate'],
    act: ['The price of rice', 'ثمن الأرز'], need: ['paper, a pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['1 kilogram of rice costs {QR 4.75}. Ask: **“How much are 10 kilograms?”** Multiply by 10: {QR 47.50}.', 'ثمن كيلوغرام واحد من الأرز {QR 4.75}. اسألوا: **«ما ثمن 10 كيلوغرامات؟»** نضرب في 10: {QR 47.50}.', V(bag(72, 34, '1 kg'), tag(172, 38, 'QR 4.75', 92), eq(94, '4.75 × 10 = 47.50'))],
      ['Ask: **“How much are 12 kilograms?”** Add the price of 2 more. The total is {QR 57}.', 'اسألوا: **«ما ثمن 12 كيلوغرامًا؟»** نضيف ثمن كيلوغرامين. المجموع {QR 57}.', V(eq(36, '4.75 × 2 = 9.50', 'ink'), eq(84, '47.50 + 9.50 = 57'))],
      ['Ask: **“How can we check with an estimate?”** 4.75 is about 5. 60 is close to 57.', 'اسألوا: **«كيف نتأكد بالتقدير؟»** 4.75 قريب من 5. الناتج 60 قريب من 57.', V(T(130, 36, '4.75 ≈ 5', 24), eq(84, '5 × 12 = 60'))]],
    ask: [['In {4.75}, the 7 is worth 0.7. What is it worth in {47.50}? Why?', '7. We multiplied by 10, so it is worth 10 times as much.'], ['قيمة الرقم 7 في {4.75} هي 0.7. ما قيمته في {47.50}؟ لماذا؟', '7. ضربنا في 10، فأصبحت قيمته عشرة أمثال ما كانت.']] },

  { id: 'G5.NF', title: NF,
    learn: [['**Add and subtract** any fractions', '**الجمع والطرح:** جمع أي كسرين وطرحهما', 'equivalent-fractions'], ['**Multiply and divide** with fractions', '**الضرب والقسمة:** باستخدام الكسور', 'how-many-in'], ['**Decimals:** {1/2} is 0.5', '**الأعداد العشرية:** {1/2} يساوي 0.5', 'half']],
    words: ['denominator', 'equivalent-fractions', 'mixed-number', 'how-many-in'],
    act: ['Cups of rice', 'أكواب الأرز'], need: ['2 cups, dry rice, dry beans', 'كوبان وأرز جاف وفاصوليا جافة'], min: 10,
    steps: [
      ['Fill one half of a cup with rice. Add one fourth of a cup of beans. Ask: **“How full is it?”** Three fourths.', 'ضعوا نصف كوب من الأرز، ثم ربع كوب من الفاصوليا. اسألوا: **«ما الجزء الممتلئ من الكوب؟»** ثلاثة أرباع.', V(fill(32, 40, 2, 4), T(78, 42, '+', 26), fill(124, 40, 1, 4, '#e0a458'), T(170, 42, '=', 26), fill(222, 40, 3, 4), `<rect x="205" y="25" width="34" height="14" fill="#e0a458"/>`, at(130, 97, .62, FR(-158, 0, 1, 2, 'ink', 28), FR(-10, 0, 1, 4, 'ink', 28), FR(148, 0, 3, 4, 'red', 28)))],
      ['We do this 3 times. Ask: **“How many cups is that altogether?”** 2 and one fourth cups.', 'نكرر ذلك 3 مرات. اسألوا: **«كم كوبًا يصبح المجموع؟»** كوبان وربع.', V([28, 76, 124].map(x => fill(x, 38, 3, 4)), T(162, 38, '=', 26), T(196, 38, 2, 36, 'red'), FR(224, 38, 1, 4, 'red', 24), at(130, 97, .7, T(-62, 0, '3 ×', 28), FR(-18, 0, 3, 4, 'ink', 26), T(20, 0, '=', 28), FR(58, 0, 9, 4, 'red', 26)))],
      ['Fill 2 cups with rice. Each person needs one fourth of a cup. Ask: **“How many people is this enough for?”** 8.', 'املؤوا كوبين بالأرز. يحتاج كل شخص إلى ربع كوب. اسألوا: **«كم شخصًا يكفي الأرز؟»** 8 أشخاص.', V([34, 90].map((x, k) => [fill(x, 60, 4, 4), rng(4).map(i => T(x, 83 - i * 15, k * 4 + i + 1, 12))]), T(138, 60, 2, 28), T(162, 60, '÷', 26), FR(188, 60, 1, 4, 'ink', 24), T(213, 60, '=', 26), T(240, 60, 8, 32, 'red'))]],
    ask: [['What is {1/2 + 1/3}? Why?', '{5/6}, because {3/6 + 2/6 = 5/6}.'], ['ما ناتج {1/2 + 1/3}؟ لماذا؟', '{5/6}، لأن {3/6 + 2/6 = 5/6}.']] },

  { id: 'G5.OA', title: OA,
    learn: [['**Order:** know what to do first', '**ترتيب العمليات:** بأي عملية نبدأ', 'priority'], ['**Expressions:** use parentheses', '**العبارات العددية:** استخدام الأقواس', 'parentheses'], ['**Rules:** make ordered pairs', '**القواعد:** تكوين أزواج مرتبة', 'ordered-pair']],
    words: ['input', 'output', 'parentheses', 'inverse'],
    act: ['The number machine', 'آلة الأعداد'], need: ['paper, a pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Draw a machine: multiply by 2, then add 3. The input is 4. Ask: **“What is the output?”** 11.', 'ارسموا آلة: تضرب في 2، ثم تجمع 3. المدخلة 4. اسألوا: **«ما المخرجة؟»** 11.', V(machine(38, 4, '× 2', '+ 3', 11), eq(92, '4 × 2 + 3 = 11'))],
      ['Add 3 first, then multiply by 2. Ask: **“Is the output the same?”** No, it is 14.', 'اجمعوا 3 أولًا، ثم اضربوا في 2. اسألوا: **«هل تبقى المخرجة نفسها؟»** لا، المخرجة 14.', V(machine(38, 4, '+ 3', '× 2', 14), eq(92, '(4 + 3) × 2 = 14'))],
      ['In the first machine, the output is 17. Ask: **“What was the input?”** 7. Work backward.', 'في الآلة الأولى، المخرجة 17. اسألوا: **«ما المدخلة؟»** 7. نستخدم العمليات العكسية.', V(machine(38, 7, '× 2', '+ 3', 17, 'red', INK), eq(92, '(17 − 3) ÷ 2 = 7'))]],
    ask: [['What is {2 + 3 × 4}? What do we do first?', 'It is 14. We multiply first: {3 × 4 = 12}. Then {2 + 12 = 14}.'], ['ما ناتج {2 + 3 × 4}؟ بأي عملية نبدأ؟', 'الناتج 14. نبدأ بالضرب: {3 × 4 = 12}، ثم {2 + 12 = 14}.']] },

  { id: 'G5.MD', title: MD,
    learn: [['**Units:** change kilometers to meters', '**الوحدات:** تحويل الكيلومتر إلى متر', 'convert'], ['**Volume:** find the volume of a box', '**الحجم:** إيجاد حجم الصندوق', 'volume-solid'], ['**Data:** find the mean', '**البيانات:** إيجاد المتوسط الحسابي', 'mean']],
    words: ['rectangular-prism', 'volume-solid', 'convert', 'mean'],
    act: ['Measure a box', 'نقيس صندوقًا'], need: ['a box, a ruler, paper, a pencil', 'صندوق ومسطرة وورق وقلم رصاص'], min: 10,
    steps: [
      ['Measure a box, like {30 cm}, {20 cm} and {10 cm}. Ask: **“How many meters is {30 cm}?”** {0.3 m}.', 'قيسوا صندوقًا، مثل {30 cm} و{20 cm} و{10 cm}. اسألوا: **«كم مترًا تساوي {30 cm}؟»** {0.3 m}.', V(cuboid(54, 42, 114, 42, 28), T(27, 64, '10 cm', 15), T(111, 103, '30 cm', 15), T(218, 78, '20 cm', 15), T(111, 64, '0.3 m', 24, 'red'))],
      ['Ask: **“What is the volume?”** Multiply the three lengths. It is {6,000 cm³}.', 'اسألوا: **«ما الحجم؟»** نضرب الأطوال الثلاثة. الحجم {6,000 cm³}.', V(cuboid(74, 26, 92, 36, 20), T(120, 45, '6,000 cm³', 14, 'red'), eq(96, '30 × 20 × 10 = 6,000', 'red', 20))],
      ['Say: **“Put 2 of these boxes together. What is the volume now?”** It is {12,000 cm³}.', 'قولوا: **«نضع معًا صندوقين مثل هذا. ما الحجم الآن؟»** الحجم {12,000 cm³}.', V(cuboid(82, 50, 80, 30, 18, 'blue'), cuboid(82, 20, 80, 30, 18), T(122, 36, '6,000', 15), T(122, 66, '6,000', 15), T(130, 103, '12,000 cm³', 24, 'red'))]],
    ask: [['What is the mean of 4, 6 and 8? Why?', 'It is 6. The total is 18, and {18 ÷ 3 = 6}.'], ['ما المتوسط الحسابي للأعداد 4 و6 و8؟ لماذا؟', 'المتوسط 6. المجموع 18، و{18 ÷ 3 = 6}.']] },

  { id: 'G5.G', title: G,
    learn: [['**Coordinates:** plot points, like {(3, 4)}', '**الإحداثيات:** تعيين نقاط مثل {(3, 4)}', 'coordinates'], ['**Line graphs:** read and draw them', '**التمثيل بالخطوط:** قراءته ورسمه', 'line-graph'], ['**Shapes:** sort by sides and angles', '**الأشكال:** تصنيفها بأضلاعها وزواياها', 'hierarchy']],
    words: ['x-coordinate', 'y-coordinate', 'coordinates', 'parallelogram'],
    act: ['Hidden shape', 'الشكل المخفي'], need: ['paper, a pencil, a ruler', 'ورق وقلم رصاص ومسطرة'], min: 10,
    steps: [
      ['Draw this grid. Ask: **“How do we find the point {(5, 1)}?”** From 0, go 5 right, then 1 up.', 'ارسموا هذه الشبكة. اسألوا: **«كيف نجد النقطة {(5, 1)}؟»** من 0 نتحرك 5 إلى اليمين، ثم 1 إلى الأعلى.', V(plane(arrow(...P(0, 0), ...P(5, 0)), L(...P(5, 0), ...P(5, 1), '#0b4aa2'), pt(5, 1)), T(200, 60, '(5, 1)', 30, 'red'))],
      ['Plot {(1, 1)}, {(1, 4)} and {(5, 4)}. Join the four points. Ask: **“What shape is it?”** A rectangle.', 'عيّنوا {(1, 1)} و{(1, 4)} و{(5, 4)}. اربطوا النقاط الأربع بخطوط. اسألوا: **«ما الشكل؟»** مستطيل.', V(plane(poly([P(1, 1), P(5, 1), P(5, 4), P(1, 4)], 'gold'), pt(1, 1), pt(5, 1), pt(5, 4), pt(1, 4)), T(178, 40, '(1, 4)', 17), T(228, 40, '(5, 4)', 17), T(178, 80, '(1, 1)', 17), T(228, 80, '(5, 1)', 17))],
      ['Ask: **“Is this rectangle also a parallelogram?”** Yes. The opposite sides are parallel.', 'اسألوا: **«هل المستطيل متوازي أضلاع أيضًا؟»** نعم، كل ضلعين متقابلين متوازيان.', V(box(66, 22, 128, 76, 'gold', 0), L(66, 22, 194, 22, 'red', 7), L(66, 98, 194, 98, 'red', 7), L(66, 28, 66, 92, '#0b4aa2', 7), L(194, 28, 194, 92, '#0b4aa2', 7))]],
    ask: [['Is every square a rectangle? Why?', 'Yes. A rectangle has 4 right angles, and every square has 4 right angles.'], ['هل كل مربع مستطيل؟ لماذا؟', 'نعم. للمستطيل 4 زوايا قائمة، ولكل مربع 4 زوايا قائمة.']] }
];
