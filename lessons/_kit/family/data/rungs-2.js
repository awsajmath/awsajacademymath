// Pathway rungs: multiplication and division, fractions decimals and percentages (PK to G5 levels)
const { V, T, eq, L, box, poly, FR, sec, pie, bar, grid, things, cup, dish, nl, card, cards, arrow, at, rng } = require('../draw.js');
const INK = '#1d2a3a';
const sock = (x, y, c = '#a9d2f5', s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-9 -20h15v20l10 8q5 11 -7 11h-6q-12 -2 -12 -14z" fill="${c}" stroke="${INK}" stroke-width="3.5" stroke-linejoin="round"/><path d="M-9 -12h15" stroke="${INK}" stroke-width="3"/></g>`;
const SC = ['#a9d2f5', '#ffd66b', '#bfe3b4', '#d9ccf3', '#f3cf8a', '#ffffff'];
const socks = (n, x, y, dx, z = .7) => rng(n).map(i => { const X = x + i * dx; return sock(X - 16 * z, y, SC[i], z) + sock(X + 14 * z, y, SC[i], z); }).join('');
const ring = (x, y, w, h) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="none" stroke="#d62839" stroke-width="3"/>`;
const tri2 = (x, y, z, g = 0) => poly([[x, y], [x + z, y], [x, y + z]], 'blue') + poly([[x + z + g, y + g], [x + z + g, y + z + g], [x + g, y + z + g]], 'gold');
const rect = (x, y, w, h, c = 'gold') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${{ gold: '#ffd66b', white: '#fff', light: '#e0a458', blue: '#a9d2f5' }[c]}" stroke="${INK}" stroke-width="3"/>`;
const strip = (y, n, on, c = 'gold') => bar(12, y, 190, 28, n, on, c);
module.exports = [
  { id: 'multiplication-division-operations/PK', title: ['Share and make groups', 'التوزيع وتكوين المجموعات'],
    learn: [['Share things equally', 'توزيع الأشياء بالتساوي'], ['Make groups of 2', 'تكوين مجموعات من شيئين'], ['See when 1 is left over', 'معرفة متى يبقى شيء واحد']],
    words: ['share-equally', 'each', 'groups-of-2', 'left-over'],
    act: ['Share the dates', 'نوزّع التمر'], need: ['8 dates and 2 plates', '8 تمرات وطبقان'], min: 5,
    steps: [
      ['Put 8 dates and 2 plates on the table. Ask: **“How many dates are there?”** 8 dates.', 'ضعوا 8 تمرات وطبقين على الطاولة. اسألوا: **«كم تمرة لدينا؟»** 8 تمرات.', V(things('date', 8, 46, 22, 8), dish(75, 82, 44), dish(185, 82, 44))],
      ['Put one date on each plate. Do it again until no dates are left. Ask: **“How many on each plate?”** 4 dates.', 'ضعوا تمرة واحدة في كل طبق. كرّروا ذلك حتى ينتهي التمر. اسألوا: **«كم تمرة في كل طبق؟»** 4 تمرات.', V(dish(68, 46, 56), dish(192, 46, 56), things('date', 4, 32, 46), things('date', 4, 156, 46), T(68, 104, 4, 26, 'red'), T(192, 104, 4, 26, 'red'))],
      ['Take the 8 dates off the plates. Make groups of 2. Ask: **“How many groups are there?”** 4 groups.', 'أخرجوا التمرات الـ 8 من الطبقين. كوّنوا مجموعات من تمرتين. اسألوا: **«كم مجموعة لدينا؟»** 4 مجموعات.', V(rng(4).map(i => ring(8 + i * 63, 18, 54, 46) + things('date', 2, 23 + i * 63, 41) + T(35 + i * 63, 92, i + 1, 24, 'red')))]],
    ask: [['We share 7 dates on 2 plates. Can the plates be equal? Why?', 'No. Each plate has 3 dates, and 1 date is left over.'], ['نوزّع 7 تمرات على طبقين. هل يمكن أن يتساوى الطبقان؟ لماذا؟', 'لا. في كل طبق 3 تمرات، والباقي تمرة واحدة.']] },

  { id: 'multiplication-division-operations/K', title: ['Count in 10s and share equally', 'العدّ بالعشرات والتوزيع بالتساوي'],
    learn: [['Count in 10s: 10, 20, 30', 'العدّ بالعشرات: 10، 20، 30'], ['Share into equal groups', 'التوزيع في مجموعات متساوية'], ['Make doubles, like {4 + 4}', 'إيجاد ضعف العدد، مثل {4 + 4}']],
    words: ['groups-of-10', 'in-all', 'same-number', 'double'],
    act: ['Beans in cups', 'الفاصوليا في الأكواب'], need: ['30 dry beans and 3 cups', '30 حبة فاصوليا جافة و3 أكواب'], min: 10,
    steps: [
      ['Take 3 cups. Put 10 beans in each cup. Ask: **“How many groups of 10 are there?”** 3 groups.', 'خذوا 3 أكواب. ضعوا 10 حبات في كل كوب. اسألوا: **«كم مجموعة من عشرة لدينا؟»** 3 مجموعات.', V([48, 130, 212].map(x => at(x, 14, .68, things('bean', 10, -46, 0, 5, undefined, 23, 24)) + cup(x, 80, 'blue', 1.2) + T(x, 80, 10, 22, 'red')))],
      ['Point to each cup and count in 10s: 10, 20, 30. Ask: **“How many beans are there in all?”** 30 beans.', 'أشيروا إلى كل كوب وعدّوا بالعشرات: 10، 20، 30. اسألوا: **«كم حبة لدينا؟»** المجموع 30 حبة.', V([48, 130, 212].map((x, i) => cup(x, 40, 'blue', 1.3) + T(x, 40, 10, 22) + T(x, 96, (i + 1) * 10, 26, 'red')))],
      ['Empty the cups. Share 12 beans. Put the same number in each cup. Ask: **“How many are in each cup?”** 4 beans.', 'أفرغوا الأكواب. وزّعوا 12 حبة، وضعوا نفس العدد في كل كوب. اسألوا: **«كم حبة في كل كوب؟»** 4 حبات.', V([48, 130, 212].map(x => things('bean', 4, x - 11, 12, 2, undefined, 22, 18) + cup(x, 80, 'blue', 1.2) + T(x, 80, 4, 24, 'red')))]],
    ask: [['What is double 4? How do we know?', 'Double 4 is 8, because {4 + 4 = 8}.'], ['ما ضعف العدد 4؟ كيف نعرف؟', 'ضعف العدد 4 هو 8، لأن {4 + 4 = 8}.']] },

  { id: 'multiplication-division-operations/G1', title: ['Count in 2s and make equal groups', 'العدّ اثنين اثنين وتكوين مجموعات متساوية'],
    learn: [['Count in 2s: 2, 4, 6, 8, 10', 'العدّ اثنين اثنين: 2، 4، 6، 8، 10'], ['Make equal groups', 'تكوين مجموعات متساوية'], ['Find double and half of a number', 'إيجاد ضعف العدد ونصفه']],
    words: ['pair', 'equal-groups', 'count-in-2s', 'in-all'],
    act: ['Match the socks', 'نجمع أزواج الجوارب'], need: ['6 pairs of socks', '6 أزواج من الجوارب'], min: 5,
    steps: [
      ['Mix 10 socks. Your child puts them in pairs. Ask: **“How many pairs are there?”** 5 pairs.', 'اخلطوا 10 جوارب. يرتّبها طفلكم في أزواج. اسألوا: **«كم زوجًا لدينا؟»** 5 أزواج.', V(socks(5, 26, 40, 51), rng(5).map(i => ring(4 + i * 51, 14, 47, 52) + T(28 + i * 51, 94, i + 1, 24, 'red')))],
      ['Point to each pair and count in 2s: 2, 4, 6, 8, 10. Ask: **“How many socks are there in all?”** 10 socks.', 'أشيروا إلى كل زوج وعدّوا: 2، 4، 6، 8، 10. اسألوا: **«كم جوربًا لدينا؟»** المجموع 10 جوارب.', V(socks(5, 26, 40, 51), rng(5).map(i => T(28 + i * 51, 92, (i + 1) * 2, 26, 'red')))],
      ['Add 1 more pair. Now there are 6 equal groups of 2. Ask: **“How many socks are there now?”** 12 socks.', 'أضيفوا زوجًا آخر. لدينا الآن 6 مجموعات متساوية، في كل منها جوربان. اسألوا: **«كم جوربًا لدينا الآن؟»** 12 جوربًا.', V(socks(6, 23, 40, 43, .6), rng(6).map(i => T(23 + i * 43, 92, (i + 1) * 2, i === 5 ? 28 : 22, i === 5 ? 'red' : 'ink')))]],
    ask: [['What is half of 10? How do we know?', 'Half of 10 is 5, because {5 + 5 = 10}.'], ['ما نصف العدد 10؟ كيف نعرف؟', 'نصف العدد 10 هو 5، لأن {5 + 5 = 10}.']] },

  { id: 'multiplication-division-operations/G2', title: ['Equal groups and arrays', 'المجموعات المتساوية والمصفوفات'],
    learn: [['Count in 2s, 5s and 10s', 'العدّ القفزي: 2 و5 و10'], ['Add equal groups, like {5 + 5 + 5}', 'جمع المجموعات المتساوية، مثل {5 + 5 + 5}'], ['Write a multiplication, like {3 × 5}', 'كتابة عملية ضرب، مثل {3 × 5}'], ['Find odd and even numbers', 'معرفة الأعداد الفردية والزوجية']],
    words: ['row', 'array', 'count-in-5s', 'repeated-addition'],
    act: ['Rows of coins', 'صفوف من القطع النقدية'], need: ['15 coins, or any small things', '15 قطعة نقدية، أو أي أشياء صغيرة'], min: 5,
    steps: [
      ['Make an array: 3 rows, with 5 coins in each row. Ask: **“How many coins are in each row?”** 5 coins.', 'كوّنوا مصفوفة من 3 صفوف، في كل صف 5 قطع. اسألوا: **«كم قطعة في كل صف؟»** 5 قطع.', V(things('dot', 15, 60, 26, 5, 'gold', 30, 34), [0, 1, 2].map(i => T(222, 26 + i * 34, 5, 26, 'red')))],
      ['Point to each row and count: 5, 10, 15. Ask: **“How many coins are there?”** {5 + 5 + 5 = 15}, so {3 × 5 = 15}.', 'أشيروا إلى كل صف وعدّوا: 5، 10، 15. اسألوا: **«كم قطعة لدينا؟»** {5 + 5 + 5 = 15}، إذن {3 × 5 = 15}.', V(things('dot', 15, 60, 16, 5, 'gold', 30, 25), [5, 10, 15].map((v, i) => T(222, 16 + i * 25, v, 22, 'red')), eq(102, '3 × 5 = 15'))],
      ['Now make 5 rows, with 3 coins in each row. Ask: **“Are there still 15 coins?”** Yes. {5 × 3 = 15}', 'كوّنوا الآن 5 صفوف، في كل صف 3 قطع. اسألوا: **«هل ما زال لدينا 15 قطعة؟»** نعم. {5 × 3 = 15}', V(things('dot', 15, 32, 12, 3, 'gold', 30, 24), eq(60, '5 × 3 = 15', 'red', 24, 180))]],
    ask: [['Is 15 odd or even? How do we know?', '15 is odd. We make pairs, and 1 is left over.'], ['هل العدد 15 فردي أم زوجي؟ كيف نعرف؟', 'العدد 15 فردي. نكوّن أزواجًا فيبقى واحد.']] },

  { id: 'multiplication-division-operations/G3', title: ['Times tables and division', 'جداول الضرب والقسمة'],
    learn: [['Know the times tables, like {4 × 6}', 'معرفة جداول الضرب، مثل {4 × 6}'], ['Divide by sharing or grouping', 'القسمة بالتوزيع أو بتكوين مجموعات'], ['Use multiplication to help us divide', 'استخدام الضرب في حل مسائل القسمة'], ['Find factor pairs, like 3 and 8 for 24', 'إيجاد أزواج العوامل، مثل 3 و8 للعدد 24']],
    words: ['times-table', 'factor', 'product', 'divide'],
    act: ['Find the hidden number', 'ما العدد المخفي؟'], need: ['paper and pencil', 'ورق وقلم رصاص'], min: 5,
    steps: [
      ['Write 4, 6 and 24 on 3 small papers. Ask: **“What is {4 × 6}?”** {4 × 6 = 24}. The product is 24.', 'اكتبوا 4 و6 و24 على 3 أوراق صغيرة. اسألوا: **«كم يساوي {4 × 6}؟»** {4 × 6 = 24}. ناتج الضرب هو 24.', V(card(42, 60, 4, 50, 58), T(86, 60, '×', 28), card(130, 60, 6, 50, 58), T(174, 60, '=', 28), box(192, 31, 56, 58, '#FFF8E1', 7), T(220, 61, 24, 26, 'red'))],
      ['Use the same 3 papers to divide. Ask: **“What is {24 ÷ 4}?”** {24 ÷ 4 = 6}. Then find {24 ÷ 6 = 4}.', 'استخدموا الأوراق الـ 3 نفسها للقسمة. اسألوا: **«كم يساوي {24 ÷ 4}؟»** {24 ÷ 4 = 6}. ثم أوجدوا {24 ÷ 6 = 4}.', V(card(42, 60, 24, 56, 58), T(88, 60, '÷', 28), card(132, 60, 4, 50, 58), T(176, 60, '=', 28), box(193, 31, 50, 58, '#FFF8E1', 7), T(218, 61, 6, 26, 'red'))],
      ['Turn over the 6. Ask: **“{4 × ? = 24}. What is the hidden number?”** It is 6. Play again with 7, 8 and 56.', 'اقلبوا الورقة التي عليها 6. اسألوا: **«{4 × ? = 24}. ما العدد المخفي؟»** هو 6. العبوا مرة أخرى بالأعداد 7 و8 و56.', V(card(42, 60, 4, 50, 58), T(86, 60, '×', 28), box(105, 31, 50, 58, 'blue', 7), T(130, 61, '?', 28, 'red'), T(174, 60, '=', 28), card(220, 60, 24, 56, 58))]],
    ask: [['We share 35 dates equally on 5 plates. How many are on each plate? How do we know?', '7 dates, because {5 × 7 = 35}.'], ['نوزّع 35 تمرة بالتساوي على 5 أطباق. كم تمرة في كل طبق؟ كيف نعرف؟', '7 تمرات، لأن {5 × 7 = 35}.']] },

  { id: 'multiplication-division-operations/G4', title: ['Multiply and divide bigger numbers', 'ضرب الأعداد الأكبر وقسمتها'],
    learn: [['Multiply in parts, like {4 × 23}', 'الضرب بالتجزئة، مثل {4 × 23}'], ['Divide with a remainder, like {50 ÷ 8}', 'القسمة مع باقٍ، مثل {50 ÷ 8}'], ['Compare: 12 is 3 times 4', 'المقارنة: 12 هو 3 أمثال 4'], ['Find factors and prime numbers', 'إيجاد العوامل والأعداد الأولية']],
    words: ['break-apart', 'area-model', 'partial-product', 'remainder'],
    act: ['How many pages?', 'كم صفحة؟'], need: ['paper and pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['4 small books have 23 pages each. Draw a rectangle in 2 parts. Ask: **“How do we break apart 23?”** 20 and 3.', 'لدينا 4 كتب صغيرة، في كل كتاب 23 صفحة. ارسموا مستطيلًا من جزأين. اسألوا: **«كيف نجزّئ العدد 23؟»** 20 و3.', V(rect(50, 40, 140, 60, 'blue'), rect(190, 40, 50, 60), T(120, 20, 20, 24, 'red'), T(215, 20, 3, 24, 'red'))],
      ['Write 4 on the side. Ask: **“What is {4 × 20}? What is {4 × 3}?”** 80 and 12. Write them inside.', 'اكتبوا 4 على الجانب. اسألوا: **«كم يساوي {4 × 20}؟ كم يساوي {4 × 3}؟»** 80 و12. اكتبوا الناتجين في الداخل.', V(rect(50, 40, 140, 60, 'blue'), rect(190, 40, 50, 60), T(120, 20, 20), T(215, 20, 3), T(28, 70, 4), T(120, 71, 80, 28, 'red'), T(215, 71, 12, 26, 'red'))],
      ['Add the 2 parts. Ask: **“How many pages are there altogether?”** {80 + 12 = 92}. There are 92 pages.', 'اجمعوا الناتجين. اسألوا: **«كم صفحة في الكتب كلها؟»** {80 + 12 = 92}. المجموع 92 صفحة.', V(eq(36, '80 + 12 = 92', 'ink', 28), eq(86, '4 × 23 = 92', 'red', 28))]],
    ask: [['We put 50 dates in boxes of 8. How many full boxes are there? How many are left?', '6 boxes, because {6 × 8 = 48}. Remainder: 2.'], ['لدينا 50 تمرة. نضع 8 تمرات في كل علبة. كم علبة نملأ؟ كم تمرة تبقى؟', '6 علب، لأن {6 × 8 = 48}. باقي القسمة 2.']] },

  { id: 'multiplication-division-operations/G5', title: ['Long multiplication, division and ratio', 'الضرب المطوّل والقسمة والنسبة'],
    learn: [['Multiply by a 2-digit number, like {14 × 24}', 'الضرب في عدد من رقمين، مثل {14 × 24}'], ['Use long division, like {336 ÷ 24}', 'استخدام القسمة المطولة، مثل {336 ÷ 24}'], ['Multiply and divide by 10, 100 and 1,000', 'الضرب في 10 و100 و1,000 والقسمة عليها'], ['Use ratios, like {1 : 2}', 'استخدام النسبة، مثل {1 : 2}']],
    words: ['partial-product', 'product', 'long-division', 'remainder'],
    act: ['Hours and days', 'الساعات والأيام'], need: ['paper and pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['One day has 24 hours. Ask: **“How many hours are in 10 days?”** {10 × 24 = 240}', 'في اليوم 24 ساعة. اسألوا: **«كم ساعة في 10 أيام؟»** {10 × 24 = 240}', V(rect(60, 40, 140, 62, 'blue'), T(130, 20, 10), T(32, 72, 24), T(130, 72, 240, 30, 'red'))],
      ['Add 4 days: {4 × 24 = 96}. Ask: **“How many hours are in 14 days?”** {240 + 96 = 336}', 'أضيفوا 4 أيام: {4 × 24 = 96}. اسألوا: **«كم ساعة في 14 يومًا؟»** {240 + 96 = 336}', V(rect(50, 26, 134, 48, 'blue'), rect(184, 26, 62, 48), T(117, 12, 10, 20), T(215, 12, 4, 20), T(26, 50, 24, 22), T(117, 51, 240, 24), T(215, 51, 96, 24), eq(101, '240 + 96 = 336'))],
      ['Now go back. Ask: **“How many days are in 336 hours?”** {336 ÷ 24 = 14}, so 14 days.', 'اعكسوا السؤال الآن: **«كم يومًا في 336 ساعة؟»** {336 ÷ 24 = 14}، إذن 14 يومًا.', V(card(36, 60, 14, 56, 50), card(224, 60, 336, 66, 50), arrow(72, 44, 182, 44, 'ink'), arrow(182, 76, 72, 76), T(127, 24, '× 24', 22), T(127, 98, '÷ 24', 22, 'red'))]],
    ask: [['How many full days are in 100 hours? What is the remainder?', '4 days, because {4 × 24 = 96}. The remainder is 4 hours.'], ['كم يومًا كاملًا في 100 ساعة؟ ما باقي القسمة؟', '4 أيام، لأن {4 × 24 = 96}. الباقي 4 ساعات.']] },

  { id: 'fractions-decimals-percentages/PK', title: ['Fair shares and shape parts', 'التوزيع العادل وأجزاء الأشكال'],
    learn: [['Share things equally', 'توزيع الأشياء بالتساوي'], ['Know if a share is fair', 'معرفة إن كان التوزيع عادلًا'], ['Take a shape apart and make it again', 'تجزئة الشكل ثم تكوينه من جديد']],
    words: ['fold', 'piece', 'fair', 'share-equally'],
    act: ['Fold, cut and share', 'نطوي ونقص ونوزّع'], need: ['1 square piece of paper; a parent cuts', 'ورقة مربعة؛ أحد الوالدين يقص'], min: 5,
    steps: [
      ['Fold a square paper from corner to corner. A parent cuts on the fold. Ask: **“What shapes are there?”** 2 triangles.', 'اطووا ورقة مربعة من ركن إلى الركن المقابل. يقصها أحد الوالدين على خط الطي. اسألوا: **«ما الأشكال التي لدينا؟»** مثلثان.', V(poly([[12, 20], [92, 20], [92, 100], [12, 100]], 'blue'), L(90, 22, 14, 98, 'red', 3.5, '7 8'), arrow(106, 60, 138, 60), tri2(154, 14, 78, 14))],
      ['Put the 2 pieces together again. Ask: **“What shape did we make?”** A square.', 'ضعوا القطعتين معًا من جديد. اسألوا: **«ما الشكل الذي كوّنّاه؟»** مربع.', V(tri2(12, 14, 78, 14), arrow(120, 60, 152, 60), tri2(168, 20, 80))],
      ['Give one piece to your child and keep one piece. Ask: **“Is it fair?”** Yes. The 2 pieces are the same size.', 'أعطوا طفلكم قطعة، وخذوا أنتم قطعة. اسألوا: **«هل التوزيع عادل؟»** نعم. القطعتان متساويتان.', V(poly([[20, 20], [100, 20], [20, 100]], 'blue'), T(130, 60, '=', 40, 'red'), poly([[160, 20], [240, 20], [160, 100]], 'gold'))]],
    ask: [['We share 6 dates equally between 2 people. How many does each one get?', '3 dates. Each one gets the same number.'], ['نوزّع 6 تمرات بالتساوي على شخصين. كم تمرة يأخذ كل واحد؟', '3 تمرات. يأخذ كل واحد نفس العدد.']] },

  { id: 'fractions-decimals-percentages/K', title: ['Equal parts and shapes', 'الأجزاء المتساوية والأشكال'],
    learn: [['Make equal parts', 'تكوين أجزاء متساوية'], ['Check that the parts are the same size', 'التأكد من أن الأجزاء متساوية'], ['Make a larger shape from pieces', 'تكوين شكل مركب من قطع صغيرة']],
    words: ['equal-parts', 'piece', 'larger-shape', 'side'],
    act: ['Build with paper', 'نبني بالورق'], need: ['1 sheet of paper; a parent cuts', 'ورقة واحدة؛ أحد الوالدين يقص'], min: 5,
    steps: [
      ['Fold a paper in half, then in half the other way. Open it. Ask: **“How many equal parts are there?”** 4 equal parts.', 'اطووا ورقة من النصف، ثم من النصف في الاتجاه الآخر. افتحوها. اسألوا: **«كم جزءًا لدينا؟»** 4 أجزاء متساوية.', V(rect(62, 13, 136, 94), L(130, 15, 130, 105, 'red', 3.5, '7 8'), L(64, 60, 196, 60, 'red', 3.5, '7 8'), [[96, 37, 1], [164, 37, 2], [96, 84, 3], [164, 84, 4]].map(a => T(...a, 26, 'red')))],
      ['A parent cuts on the folds. Put the pieces on top of each other. Ask: **“Are they the same size?”** Yes. They are equal.', 'يقص أحد الوالدين الورقة على خطوط الطي. ضعوا القطع بعضها فوق بعض. اسألوا: **«هل القطع متساوية؟»** نعم، هي متساوية.', V([[6, 16], [70, 16], [6, 64], [70, 64]].map(([x, y]) => rect(x, y, 56, 38)), arrow(138, 60, 164, 60), [3, 2, 1, 0].map(i => rect(178 + i * 7, 32 + i * 7, 56, 38)))],
      ['Put the 4 pieces in one row. Ask: **“What larger shape did we make?”** A long rectangle. It has 4 sides.', 'ضعوا القطع الـ 4 في صف واحد. اسألوا: **«ما الشكل المركب الذي كوّنّاه؟»** مستطيل طويل. له 4 أضلاع.', V(rng(4).map(i => rect(10 + i * 60, 40, 60, 41)), `<rect x="10" y="40" width="240" height="41" fill="none" stroke="#d62839" stroke-width="5"/>`)]],
    ask: [['We cut bread into a big part and a small part. Are they equal parts? Why?', 'No. They are not the same size.'], ['قسّمنا رغيفًا إلى جزء كبير وجزء صغير. هل الجزآن متساويان؟ لماذا؟', 'لا. الأجزاء المتساوية لها نفس الحجم.']] },

  { id: 'fractions-decimals-percentages/G1', title: ['Halves and fourths', 'الأنصاف والأرباع'],
    learn: [['Tell equal parts from unequal parts', 'التمييز بين الأجزاء المتساوية وغير المتساوية'], ['Find one half and one fourth', 'إيجاد النصف والربع'], ['Find three fourths', 'إيجاد ثلاثة أرباع'], ['Find the whole from one part', 'إيجاد الكل من جزء واحد']],
    words: ['whole', 'half', 'fourth', 'three-fourths'],
    act: ['Halves and fourths of dates', 'نصف التمر وربعه'], need: ['12 dates and 4 plates', '12 تمرة و4 أطباق'], min: 5,
    steps: [
      ['Share 12 dates equally on 2 plates. Ask: **“What is one half of 12?”** One half is 6 dates.', 'وزّعوا 12 تمرة بالتساوي على طبقين. اسألوا: **«ما نصف 12 تمرة؟»** النصف 6 تمرات.', V(dish(68, 46, 58), dish(192, 46, 58), things('date', 6, 44, 32, 3), things('date', 6, 168, 32, 3), T(68, 106, 6, 26, 'red'), T(192, 106, 6, 26, 'red'))],
      ['Now share the 12 dates equally on 4 plates. Ask: **“What is one fourth of 12?”** One fourth is 3 dates.', 'وزّعوا الآن 12 تمرة بالتساوي على 4 أطباق. اسألوا: **«ما ربع 12 تمرة؟»** الربع 3 تمرات.', V([34, 98, 162, 226].map(x => dish(x, 46, 29) + at(x, 46, .72, things('date', 3, -21, 0, 3, undefined, 21)) + T(x, 98, 3, 26, 'red')))],
      ['Put the dates from 3 plates together. Ask: **“What is three fourths of 12?”** Three fourths is 9 dates.', 'اجمعوا التمر من 3 أطباق. اسألوا: **«ما ثلاثة أرباع 12 تمرة؟»** ثلاثة أرباعها 9 تمرات.', V(ring(2, 16, 188, 60), [34, 96, 158, 227].map((x, i) => dish(x, 46, 28) + at(x, 46, .72, things('date', 3, -21, 0, 3, undefined, 21))), T(96, 100, 9, 28, 'red'))]],
    ask: [['One half of a group is 5 dates. How many dates are in the whole group? Why?', '10 dates, because {5 + 5 = 10}.'], ['نصف المجموعة 5 تمرات. كم تمرة في المجموعة كلها؟ لماذا؟', '10 تمرات، لأن {5 + 5 = 10}.']] },

  { id: 'fractions-decimals-percentages/G2', title: ['Thirds and the whole', 'الأثلاث والكل'],
    learn: [['Split a rectangle into rows and columns', 'تقسيم المستطيل إلى صفوف وأعمدة'], ['Find one third, {1/3}', 'إيجاد الثلث {1/3}'], ['Know that 3 thirds make one whole', 'معرفة أن 3 أثلاث تساوي الكل']],
    words: ['row', 'column', 'halves-thirds-fourths', 'whole'],
    act: ['Color the thirds', 'نلوّن الأثلاث'], need: ['paper, pencil, ruler, a color pencil', 'ورق وقلم رصاص ومسطرة وقلم تلوين'], min: 10,
    steps: [
      ['Draw a rectangle, {6 cm} by {4 cm}. Make 2 rows and 3 columns. Ask: **“How many squares are there?”** 6 squares.', 'ارسموا مستطيلًا طوله {6 cm} وعرضه {4 cm}. قسّموه إلى صفين و3 أعمدة. اسألوا: **«كم مربعًا لدينا؟»** 6 مربعات.', V(grid(70, 10, 2, 3, 40), rng(6).map(i => T(90 + i % 3 * 40, 31 + Math.floor(i / 3) * 40, i + 1, 20, 'red')), T(130, 107, '6 cm', 18), T(218, 50, '4 cm', 18))],
      ['Color one column. The 3 columns are equal. Ask: **“What fraction is colored?”** One third, {1/3}.', 'لوّنوا عمودًا واحدًا. الأعمدة الـ 3 متساوية. اسألوا: **«ما الكسر الذي لوّنّاه؟»** ثلث واحد، {1/3}.', V(grid(30, 15, 2, 3, 45), rect(30, 15, 45, 45), rect(30, 60, 45, 45), FR(212, 60, 1, 3, 'red', 32))],
      ['Color the other 2 columns. Ask: **“How many thirds make the whole?”** 3 thirds. {3/3 = 1}', 'لوّنوا العمودين الآخرين. اسألوا: **«كم ثلثًا في الكل؟»** 3 أثلاث. {3/3 = 1}', V(grid(20, 15, 2, 3, 45, 6), FR(182, 60, 3, 3, 'red', 30), T(216, 60, '=', 26, 'red'), T(243, 60, 1, 32, 'red'))]],
    ask: [['Look at one row of the rectangle. What fraction is it? Why?', 'One half, because the 2 rows are equal.'], ['انظروا إلى صف واحد من المستطيل. ما الكسر الذي يمثّله؟ لماذا؟', 'النصف، لأن الصفين متساويان.']] },

  { id: 'fractions-decimals-percentages/G3', title: ['Compare fractions', 'المقارنة بين الكسور'],
    learn: [['Compare unit fractions, like {1/4} and {1/8}', 'مقارنة كسور الوحدة، مثل {1/4} و{1/8}'], ['Find equivalent fractions, like {1/2} and {2/4}', 'إيجاد كسور متكافئة، مثل {1/2} و{2/4}'], ['Count past one whole, like {5/4}', 'العدّ بالكسور بعد الواحد، مثل {5/4}']],
    words: ['equal-parts', 'unit-fraction', 'denominator', 'equivalent'],
    act: ['Fold paper strips', 'نطوي أشرطة الورق'], need: ['3 paper strips of the same length', '3 أشرطة من الورق لها الطول نفسه'], min: 10,
    steps: [
      ['Fold the strips into 2, 4 and 8 equal parts. Ask: **“Which is the largest part?”** {1/2} is larger than {1/4} and {1/8}.', 'اطووا الشريط الأول إلى جزأين متساويين، والثاني إلى 4، والثالث إلى 8. اسألوا: **«ما أكبر جزء؟»** {1/2} أكبر من {1/4} و{1/8}.', V([2, 4, 8].map((n, i) => strip(6 + i * 39, n, 1) + FR(232, 20 + i * 39, 1, n, i ? 'ink' : 'red', 15)))],
      ['Put the fourths under the half. Ask: **“How many fourths are equal to one half?”** 2 fourths. {2/4 = 1/2}', 'ضعوا الأرباع تحت النصف. اسألوا: **«كم ربعًا يساوي النصف؟»** ربعان. {2/4 = 1/2}', V(strip(20, 2, 1), strip(64, 4, 2), L(107, 10, 107, 102, 'red', 3.5, '7 8'), FR(232, 34, 1, 2, 'ink', 18), FR(232, 84, 2, 4, 'red', 18))],
      ['Put the eighths under the half. Ask: **“How many eighths are equal to one half?”** 4 eighths. {4/8 = 1/2}', 'ضعوا الأثمان تحت النصف. اسألوا: **«كم ثمنًا يساوي النصف؟»** 4 أثمان. {4/8 = 1/2}', V(strip(20, 2, 1), strip(64, 8, 4), L(107, 10, 107, 102, 'red', 3.5, '7 8'), FR(232, 34, 1, 2, 'ink', 18), FR(232, 84, 4, 8, 'red', 18))]],
    ask: [['Which is more, {5/4} or 1 whole? Why?', '{5/4} is more, because {4/4 = 1}.'], ['أيهما أكبر: {5/4} أم 1؟ لماذا؟', '{5/4} أكبر، لأن {4/4 = 1}.']] },

  { id: 'fractions-decimals-percentages/G4', title: ['Fractions past one whole', 'كسور أكبر من الواحد'],
    learn: [['Add and subtract fractions, like {3/4 + 2/4}', 'جمع الكسور وطرحها، مثل {3/4 + 2/4}'], ['Write mixed numbers, like {1 1/4}', 'كتابة الأعداد الكسرية، مثل {1 1/4}'], ['Find a part, like {3/4} of 12', 'إيجاد جزء من عدد، مثل {3/4} من 12'], ['Write fractions as decimals, like {3/10 = 0.3}', 'تحويل الكسور إلى أعداد عشرية، مثل {3/10 = 0.3}']],
    words: ['numerator', 'denominator', 'improper-fraction', 'mixed-number'],
    act: ['Add the fourths', 'نجمع الأرباع'], need: ['2 round breads; a parent cuts', 'رغيفان مستديران؛ أحد الوالدين يقطع'], min: 5,
    steps: [
      ['Cut each bread into 4 equal parts. Ask: **“How many fourths are there?”** 8 fourths.', 'قسّموا كل رغيف إلى 4 أجزاء متساوية. اسألوا: **«كم ربعًا لدينا؟»** 8 أرباع.', V(pie(68, 60, 50, 4), pie(192, 60, 50, 4))],
      ['Take 3 fourths from one bread and 2 fourths from the other. Ask: **“How many fourths did we take?”** {3/4 + 2/4 = 5/4}', 'خذوا 3 أرباع من رغيف، وربعين من الرغيف الآخر. اسألوا: **«كم ربعًا أخذنا؟»** {3/4 + 2/4 = 5/4}', V(pie(50, 38, 33, 4, 3), T(98, 38, '+', 28), pie(146, 38, 33, 4, 2), T(194, 38, '=', 28), FR(228, 38, 5, 4, 'red', 26), FR(50, 96, 3, 4, 'ink', 18), FR(146, 96, 2, 4, 'ink', 18))],
      ['Make one whole bread from 4 fourths. Ask: **“How much is left?”** One fourth. So {5/4 = 1 1/4}.', 'كوّنوا رغيفًا كاملًا من 4 أرباع. اسألوا: **«كم بقي؟»** ربع واحد. إذن {5/4 = 1 1/4}.', V(pie(50, 60, 45, 4), sec(108, 80, 45, 0, 90), T(176, 60, '=', 28), T(208, 60, 1, 36, 'red'), FR(240, 60, 1, 4, 'red', 24))]],
    ask: [['What is {3/4} of 12 dates? How do we know?', '9 dates. One fourth of 12 is 3, and {3 × 3 = 9}.'], ['كم يساوي {3/4} من 12 تمرة؟ كيف نعرف؟', '9 تمرات. ربع 12 هو 3، و{3 × 3 = 9}.']] },

  { id: 'fractions-decimals-percentages/G5', title: ['Work with fractions, decimals and percents', 'العمليات على الكسور والأعداد العشرية والنسب المئوية'],
    learn: [['Add and subtract fractions, like {1/2 + 1/3}', 'جمع الكسور وطرحها، مثل {1/2 + 1/3}'], ['Multiply and divide fractions, like {1/2 × 3/4}', 'ضرب الكسور وقسمتها، مثل {1/2 × 3/4}'], ['Calculate with decimals, like {2.5 × 10}', 'الحساب بالأعداد العشرية، مثل {2.5 × 10}'], ['Find a percent, like {25%} of 40', 'إيجاد نسبة مئوية، مثل {25%} من 40']],
    words: ['numerator', 'denominator', 'equal-parts', 'product'],
    act: ['Fold and color', 'نطوي ونلوّن'], need: ['1 sheet of paper, a color pencil', 'ورقة واحدة وقلم تلوين'], min: 5,
    steps: [
      ['Fold a paper into 4 equal columns. Open it. Color 3 columns. Ask: **“What fraction is colored?”** {3/4}', 'اطووا ورقة إلى 4 أعمدة متساوية. افتحوها ولوّنوا 3 أعمدة. اسألوا: **«ما الكسر الذي لوّنّاه؟»** {3/4}', V(bar(16, 12, 168, 96, 4, 3), FR(224, 60, 3, 4, 'red', 32))],
      ['Fold the paper in half the other way. Open it. Ask: **“How many equal parts are there now?”** 8 equal parts.', 'اطووا الورقة من النصف في الاتجاه الآخر. افتحوها. اسألوا: **«كم جزءًا متساويًا لدينا الآن؟»** 8 أجزاء.', V(bar(16, 12, 168, 48, 4, 3), bar(16, 60, 168, 48, 4, 3), L(12, 60, 190, 60, 'red', 3.5, '7 8'), T(224, 60, 8, 36, 'red'))],
      ['Color the 3 parts at the top again. Ask: **“What is half of three fourths?”** {1/2 × 3/4 = 3/8}', 'لوّنوا مرة ثانية الأجزاء الـ 3 في أعلى الورقة. اسألوا: **«ما نصف ثلاثة أرباع؟»** {1/2 × 3/4 = 3/8}', V(bar(16, 12, 168, 48, 4, 3, 'light'), bar(16, 60, 168, 48, 4, 3), FR(224, 60, 3, 8, 'red', 32))]],
    ask: [['What is {25%} of 40 riyals? How do we know?', '10 riyals. {25%} is one fourth.'], ['كم تساوي {25%} من 40 ريالًا؟ كيف نعرف؟', '10 ريالات. {25%} تعني الربع.']] }
];
