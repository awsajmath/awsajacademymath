// Pathway rungs: Statistics and Data, Operations and Algebra.
const { V, T, eq, L, box, dot, sec, things, cup, spoon, plate, dish, nl, bm, table, arrow, at, rng } = require('../draw.js');
const K = '#1d2a3a', RED = '#d62839';
const dash = (x1, y1, x2, y2) => L(x1, y1, x2, y2, 'red', 2.5, '5 6');
const ring = (x, y, w, h, r = 14) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="none" stroke="${RED}" stroke-width="3" stroke-dasharray="7 6"/>`;
const strip = (x, h, c = 'gold') => box(x, 88 - h, 14, h, c, 1);            // a strip of paper standing on y = 88
const tally = (n, x, y) => rng(n).map(i => { const g = Math.floor(i / 5), k = i % 5, X = x + g * 56; return k < 4 ? L(X + k * 10, y - 11, X + k * 10, y + 11) : L(X - 6, y + 9, X + 36, y - 9); }).join('');
const icon = [y => spoon(24, y + 1, .5), y => cup(24, y, 'blue', .55), y => plate(24, y, 'green', .55)];
const sc = 's c'.split(' '), row = (n, x, dx, y = 48) => rng(n).map(i => sc[i % 2] === 's' ? spoon(x + i * dx, y, .8) : cup(x + i * dx, y, 'blue', .55)).join('');
const D3 = [['Sun', 4], ['Mon', 8], ['Tue', 5]];
const bars = (list, x, w, step, U = 10.5) => { const y = 98, W = list.length * step + 12; return rng(5).map(i => L(x, y - i * 2 * U, x + W, y - i * 2 * U, i ? '#c3ccd6' : K, i ? 1.5 : 3.5) + T(x - 13, y - i * 2 * U, i * 2, 13)).join('') + L(x, y, x, y - 8.4 * U, K, 3.5) + list.map(([n, v, c], i) => `<rect x="${x + 12 + i * step}" y="${y - v * U}" width="${w}" height="${v * U}" fill="${c}" stroke="${K}" stroke-width="3"/>` + T(x + 12 + i * step + w / 2, y + 13, n, 13)).join(''); };
const cir = (n, half, x, y, r = 16, dx = 40) => rng(n).map(i => dot(x + i * dx, y, r, 'gold')).join('') + (half ? sec(x + n * dx, y, r, 180, 360, 'gold') : '');
const four = (x, y, c = 'light', r = 1) => at(x, y, r, ring(-23, -21, 46, 42, 12), things('bean', 4, -11, -9, 2, c, 22, 18));

module.exports = [
  { id: 'statistics-data/PK', title: ['Sort into groups', 'التصنيف في مجموعات'],
    learn: [['Put things that are the same together', 'وضع الأشياء المتشابهة معًا'], ['Find the thing that is different', 'إيجاد الشيء المختلف'], ['Sort things into groups', 'تصنيف الأشياء في مجموعات']],
    words: ['sort', 'same', 'different', 'belong'],
    act: ['Sort spoons and cups', 'نصنّف الملاعق والأكواب'], need: ['4 spoons, 3 cups, 1 plate', '4 ملاعق و3 أكواب وطبق واحد'], min: 5,
    steps: [
      ['Mix 4 spoons and 3 cups on the table. Point to 2 spoons. Ask: **“Are they the same?”** Yes.', 'اخلطوا 4 ملاعق و3 أكواب على الطاولة. أشيروا إلى ملعقتين. اسألوا: **«هل هما متشابهتان؟»** نعم.', V(spoon(26, 38), cup(76, 34, 'blue', .85), spoon(126, 36), spoon(168, 36), cup(222, 38, 'blue', .85), cup(130, 98, 'blue', .7), spoon(54, 88), ring(106, 2, 82, 72))],
      ['Your child sorts the things into 2 groups. Hold up a cup. Ask: **“Where does it belong?”** With the cups.', 'يصنّف طفلكم الأشياء في مجموعتين. ارفعوا كوبًا واسألوا: **«إلى أي مجموعة ينتمي؟»** إلى مجموعة الأكواب.', V(ring(4, 14, 118, 92), rng(4).map(i => spoon(24 + i * 26, 60)), ring(134, 14, 122, 92), rng(3).map(i => cup(157 + i * 38, 60, 'blue', .72)))],
      ['Put the plate with the spoons. Ask: **“Does the plate belong here?”** No. The plate is different.', 'ضعوا الطبق مع الملاعق. اسألوا: **«هل ينتمي الطبق إلى هذه المجموعة؟»** لا. الطبق مختلف.', V(ring(4, 14, 252, 92), rng(4).map(i => spoon(30 + i * 32, 60)), plate(200, 60, 'green', 1), L(180, 40, 220, 80, 'red', 6), L(220, 40, 180, 80, 'red', 6))]],
    ask: [['We have 2 shoes and 1 book. Which one is different? Why?', 'The book is different. We wear shoes. We read a book.'], ['لدينا حذاءان وكتاب واحد. ما الشيء المختلف؟ لماذا؟', 'الكتاب مختلف. نحن نلبس الحذاء، ونقرأ الكتاب.']] },

  { id: 'statistics-data/K', title: ['Sort and count', 'التصنيف والعدّ'],
    learn: [['Sort things into groups', 'تصنيف الأشياء في مجموعات'], ['Count how many are in each group', 'عدّ الأشياء في كل مجموعة'], ['Find the total', 'إيجاد المجموع']],
    words: ['sort', 'group', 'longer', 'total'],
    act: ['Longer or shorter than a spoon?', 'أطول أم أقصر من الملعقة؟'], need: ['paper, a spoon; a parent cuts', 'ورق وملعقة؛ أحد الوالدين يقص'], min: 10,
    steps: [
      ['A parent cuts 7 strips of paper: 4 longer than a spoon and 3 shorter. Mix them.', 'يقص أحد الوالدين 7 أشرطة من الورق: 4 أطول من الملعقة و3 أقصر منها. اخلطوا الأشرطة.', V(spoon(28, 57), dash(46, 26, 252, 26), [84, 36, 80, 40, 34, 82, 78].map((h, i) => strip(62 + i * 27, h)))],
      ['Your child sorts the strips into 2 groups: longer and shorter. Ask: **“How many are in each group?”** 4 and 3.', 'يصنّف طفلكم الأشرطة في مجموعتين: أطول وأقصر. اسألوا: **«كم شريطًا في كل مجموعة؟»** 4 و3.', V([84, 80, 82, 78].map((h, i) => strip(12 + i * 24, h)), spoon(133, 57), dash(8, 26, 252, 26), [36, 40, 34].map((h, i) => strip(170 + i * 26, h, 'blue')), T(55, 106, 4, 24, 'red'), T(203, 106, 3, 24, 'red'))],
      ['Ask: **“What is the total?”** {4 + 3 = 7}. The total is 7 strips.', 'اسألوا: **«ما المجموع؟»** {4 + 3 = 7}. المجموع 7 أشرطة.', V(at(6, 0, .8, [84, 80, 82, 78].map((h, i) => strip(26 + i * 24, h)), T(150, 50, '+', 30), [36, 40, 34].map((h, i) => strip(186 + i * 26, h, 'blue'))), eq(98, '4 + 3 = 7'))]],
    ask: [['We sort 5 spoons and 2 cups. What is the total? How do you know?', 'The total is 7, because {5 + 2 = 7}.'], ['صنّفنا 5 ملاعق وكوبين. ما المجموع؟ كيف نعرف؟', 'المجموع 7، لأن {5 + 2 = 7}.']] },

  { id: 'statistics-data/G1', title: ['Tally charts and picture graphs', 'جدول الإشارات والتمثيل بالصور'],
    learn: [['Count with tally marks', 'العدّ بالإشارات'], ['Draw a picture graph: one symbol for each thing', 'رسم تمثيل بالصور: رمز واحد لكل شيء'], ['Use the graph to answer questions', 'استخدام التمثيل للإجابة عن الأسئلة']],
    words: ['tally-chart', 'picture-graph', 'symbol', 'total'],
    act: ['Count the kitchen things', 'نعدّ أدوات المطبخ'], need: ['7 spoons, 4 cups, 3 plates, paper, pencil', '7 ملاعق و4 أكواب و3 أطباق وورق وقلم رصاص'], min: 10,
    steps: [
      ['Draw a tally mark for each thing. The fifth mark goes across. Ask: **“How many spoons?”** 7.', 'ارسموا إشارة لكل شيء. الإشارة الخامسة مائلة فوق الإشارات الأربع. اسألوا: **«كم ملعقة لدينا؟»** 7 ملاعق.', V([7, 4, 3].map((n, i) => [icon[i](21 + i * 39), tally(n, 70, 21 + i * 39), T(220, 21 + i * 39, n, 24, 'red')]), L(8, 40, 252, 40, '#c3ccd6', 2), L(8, 79, 252, 79, '#c3ccd6', 2), L(50, 5, 50, 115, '#c3ccd6', 2))],
      ['Now draw a circle for each thing. Ask: **“Which row is the longest?”** The spoons.', 'ارسموا الآن دائرة لكل شيء. اسألوا: **«أي صف هو الأطول؟»** صف الملاعق.', V([7, 4, 3].map((n, i) => [icon[i](21 + i * 39), things('dot', n, 70, 21 + i * 39, 7, 'gold', 27)]), L(8, 40, 252, 40, '#c3ccd6', 2), L(8, 79, 252, 79, '#c3ccd6', 2), L(50, 5, 50, 115, '#c3ccd6', 2))],
      ['Ask: **“How many more spoons than cups?”** 3 more, because {7 − 4 = 3}.', 'اسألوا: **«كم يزيد عدد الملاعق على عدد الأكواب؟»** يزيد 3، لأن {7 − 4 = 3}.', V([7, 4].map((n, i) => [icon[i](21 + i * 39), things('dot', n, 70, 21 + i * 39, 7, 'gold', 27)]), ring(164, 5, 82, 32), L(50, 5, 50, 76, '#c3ccd6', 2), eq(100, '7 − 4 = 3'))]],
    ask: [['There are 7 spoons, 4 cups and 3 plates. What is the total?', '14 things, because {7 + 4 + 3 = 14}.'], ['لدينا 7 ملاعق و4 أكواب و3 أطباق. ما المجموع؟', 'المجموع 14، لأن {7 + 4 + 3 = 14}.']] },

  { id: 'statistics-data/G2', title: ['Bar graphs', 'التمثيل بالأعمدة'],
    learn: [['Draw a bar graph', 'رسم تمثيل بالأعمدة'], ['Read the scale on the axis', 'قراءة التدريج على المحور'], ['Compare two bars and find how many more', 'المقارنة بين عمودين لمعرفة كم يزيد أحدهما على الآخر']],
    words: ['bar-graph', 'axis', 'scale-graph', 'how-many-more'],
    act: ['Graph the cups of water', 'نمثّل أكواب الماء بالأعمدة'], need: ['paper, pencil, ruler', 'ورق وقلم رصاص ومسطرة'], min: 10,
    steps: [
      ['Write how many cups of water we drink: Sunday 4, Monday 8, Tuesday 5.', 'اكتبوا كم كوبًا من الماء نشرب: الأحد 4، الاثنين 8، الثلاثاء 5.', V(cup(130, 24, 'blue', .75), table([D3.map(d => d[0]), D3.map(d => d[1])], 25, 52, 70, 31))],
      ['Draw a bar for each day. Write {2, 4, 6, 8} on the axis. Ask: **“Where does the bar for 5 stop?”** Halfway between 4 and 6.', 'ارسموا عمودًا لكل يوم. اكتبوا على المحور {2, 4, 6, 8}. اسألوا: **«أين ينتهي عمود العدد 5؟»** في المنتصف بين 4 و6.', V(bars([['Sun', 4, '#a9d2f5'], ['Mon', 8, '#ffd66b'], ['Tue', 5, '#bfe3b4']], 40, 42, 62), T(197, 33, 5, 19, 'red'))],
      ['Ask: **“How many more cups on Monday than on Tuesday?”** 3 more cups. {8 − 5 = 3}', 'اسألوا: **«كم يزيد عدد أكواب يوم الاثنين على عدد أكواب يوم الثلاثاء؟»** يزيد 3 أكواب. {8 − 5 = 3}', V(bars([['Mon', 8, '#ffd66b'], ['Tue', 5, '#bfe3b4']], 28, 36, 46), `<rect x="86" y="14" width="36" height="31.5" fill="none" stroke="${RED}" stroke-width="3" stroke-dasharray="6 5"/>`, T(104, 30, 3, 20, 'red'), eq(58, '8 − 5 = 3', 'red', 20, 198))]],
    ask: [['How many cups of water in all three days? How do you know?', '17 cups, because {4 + 8 + 5 = 17}.'], ['كم كوبًا شربنا في الأيام الثلاثة؟ كيف نعرف؟', '17 كوبًا، لأن {4 + 8 + 5 = 17}.']] },

  { id: 'statistics-data/G3', title: ['Graphs with a key', 'التمثيل بالصور والمفتاح'],
    learn: [['Use a key: one symbol can show 2, 5 or 10 things', 'استخدام المفتاح: قد يدل الرمز الواحد على شيئين أو 5 أو 10 أشياء'], ['Read half of a symbol', 'قراءة نصف الرمز'], ['Draw picture graphs and bar graphs', 'رسم التمثيل بالصور والتمثيل بالأعمدة'], ['Find the sum and the difference', 'إيجاد المجموع والفرق']],
    words: ['picture-graph', 'key', 'half-symbol', 'difference'],
    act: ['Make a reading graph', 'نمثّل عدد الصفحات التي قرأناها'], need: ['paper and a pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Draw a circle. Write the key: 1 circle = 10 pages. Ask: **“What does half a circle show?”** 5 pages.', 'ارسموا دائرة. اكتبوا المفتاح: الدائرة الواحدة = 10 صفحات. اسألوا: **«على كم صفحة يدل نصف الدائرة؟»** 5 صفحات.', V(dot(80, 32, 23, 'gold'), T(125, 32, '=', 28), T(170, 32, 10, 30), sec(90, 88, 23, 180, 360, 'gold'), T(125, 88, '=', 28), T(170, 88, 5, 30, 'red'))],
      ['We read 35 pages on Monday. Ask: **“How many circles do we draw?”** 3 circles and a half.', 'قرأنا 35 صفحة يوم الاثنين. اسألوا: **«كم دائرة نرسم؟»** 3 دوائر ونصف دائرة.', V(cir(3, 1, 40, 38, 23, 58), rng(3).map(i => T(40 + i * 58, 39, 10, 18)), T(205, 39, 5, 18), eq(94, '10 + 10 + 10 + 5 = 35', 'red', 20))],
      ['We draw 2 circles for Tuesday. That is 20 pages. Ask: **“What is the difference?”** 15 pages. {35 − 20 = 15}', 'نرسم دائرتين ليوم الثلاثاء، أي 20 صفحة. اسألوا: **«ما الفرق بين اليومين؟»** 15 صفحة. {35 − 20 = 15}', V(T(30, 22, 'Mon', 17), cir(3, 1, 80, 22), T(30, 62, 'Tue', 17), cir(2, 0, 80, 62), T(236, 22, 35, 18), T(236, 62, 20, 18), eq(101, '35 − 20 = 15'))]],
    ask: [['The key says 1 star = 4 books. How many books do 5 stars show? Why?', '20 books, because {5 × 4 = 20}.'], ['في المفتاح: النجمة الواحدة = 4 كتب. على كم كتاب تدل 5 نجوم؟ لماذا؟', 'على 20 كتابًا، لأن {5 × 4 = 20}.']] },

  { id: 'statistics-data/G4', title: ['Schedules and tables', 'جدول المواعيد والجداول'],
    learn: [['Read a schedule: when we leave and when we arrive', 'قراءة جدول المواعيد: متى نغادر ومتى نصل'], ['Find how long a trip takes', 'إيجاد مدة الرحلة'], ['Read tables and two-way tables', 'قراءة الجداول والجداول ذات الاتجاهين']],
    words: ['schedule', 'leave', 'arrive', 'two-way-table'],
    act: ['Plan a bus trip', 'نخطّط لرحلة بالحافلة'], need: ['paper and a pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Copy this bus schedule. Ask: **“When does Bus 1 arrive?”** It arrives at {8:50}.', 'انسخوا جدول مواعيد الحافلات. اسألوا: **«متى تصل الحافلة رقم 1؟»** تصل الساعة {8:50}.', V(table([['Bus', 'leave', 'arrive'], [1, '8:10', ''], [2, '9:00', '9:35']], 10, 12, 80, 32), T(210, 61, '8:50', 16, 'red'))],
      ['Bus 1 leaves at {8:10}. Ask: **“How long is the trip?”** Count by 10s from {8:10} to {8:50}. The trip is 40 minutes.', 'تغادر الحافلة رقم 1 الساعة {8:10}. اسألوا: **«كم مدة الرحلة؟»** عدّوا بالعشرات من {8:10} إلى {8:50}. مدة الرحلة 40 دقيقة.', V(nl(10, 50, 10, [10, 20, 30, 40].map(a => [a, a + 10]), [], 68, v => '8:' + v), [44.5, 101.5, 158.5, 215.5].map(x => T(x, 13, '+10', 15, 'red')), eq(108, '40 min', 'red', 18))],
      ['Ask: **“We must arrive before {9:30}. Which bus do we take?”** Bus 1. Bus 2 arrives at {9:35}, and that is too late.', 'اسألوا: **«يجب أن نصل قبل {9:30}. أي حافلة نأخذ؟»** الحافلة رقم 1. الحافلة رقم 2 تصل الساعة {9:35}، أي بعد الموعد المطلوب.', V(L(14, 62, 246, 62, K, 4), [[60, '8:50', 1], [170, '9:30', 0], [218, '9:35', 2]].map(([x, t, b]) => [b ? dot(x, 62, 7, b === 1 ? 'green' : 'blue') : L(x, 40, x, 84, 'red', 4), T(x, b ? 90 : 26, t, 17, b ? K : 'red'), b ? T(x, 40, 'Bus ' + b, 15) : '']))]],
    ask: [['A bus leaves at {3:30}. The trip is 25 minutes. When does it arrive?', 'At {3:55}, because {30 + 25 = 55}.'], ['تغادر حافلة الساعة {3:30}. مدة الرحلة 25 دقيقة. متى تصل؟', 'تصل الساعة {3:55}، لأن {30 + 25 = 55}.']] },

  { id: 'statistics-data/G5', title: ['The mean and line graphs', 'المتوسط الحسابي والتمثيل بالخطوط'],
    learn: [['Find the mean of a set of numbers', 'إيجاد المتوسط الحسابي لمجموعة من الأعداد'], ['Read a line graph', 'قراءة التمثيل بالخطوط'], ['Draw a line graph', 'رسم التمثيل بالخطوط']],
    words: ['mean', 'total', 'share-equally', 'line-graph'],
    act: ['Find the mean with dates', 'نجد المتوسط الحسابي بالتمر'], need: ['12 dates (or beans), 3 plates', '12 تمرة (أو حبة فاصوليا) و3 أطباق'], min: 5,
    steps: [
      ['Put 2, 7 and 3 dates on three plates. Ask: **“What is the total?”** 12 dates.', 'ضعوا تمرتين في الطبق الأول، و7 تمرات في الثاني، و3 تمرات في الثالث. اسألوا: **«ما المجموع؟»** 12 تمرة.', V([[44, 2], [130, 7], [216, 3]].map(([x, n]) => [dish(x, 42, 41), at(x, 42, .72, n > 4 ? [things('date', 4, -33, -15, 4, 'brown', 22), things('date', n - 4, -22, 15, 4, 'brown', 22)] : things('date', n, -(n - 1) * 12, 0, 4))]), eq(98, '2 + 7 + 3 = 12'))],
      ['Put the dates together. Share them equally on the three plates. Ask: **“How many are on each plate?”** 4 dates.', 'اجمعوا التمر معًا، ثم وزّعوه بالتساوي على الأطباق الثلاثة. اسألوا: **«كم تمرة في كل طبق؟»** 4 تمرات.', V([44, 130, 216].map(x => [dish(x, 42, 41), at(x, 42, .72, things('date', 4, -33, 0, 4, 'brown', 22))]), eq(98, '12 ÷ 3 = 4'))],
      ['Ask: **“What is the mean of 2, 7 and 3?”** It is 4. There are 3 numbers, and {12 ÷ 3 = 4}.', 'اسألوا: **«ما المتوسط الحسابي للأعداد 2 و7 و3؟»** هو 4. لدينا 3 أعداد، و{12 ÷ 3 = 4}.', V(rng(3).map(i => { const v = [2, 7, 3][i]; return box(30 + i * 46, 96 - v * 11, 34, v * 11, 'gold', 0) + T(47 + i * 46, 109, v, 16); }), dash(20, 52, 176, 52), T(216, 38, 'mean', 18, 'red'), T(216, 64, 4, 28, 'red'))]],
    ask: [['A line graph shows 25 degrees at {8:00} and 31 degrees at {12:00}. What is the change?', 'It is 6 degrees hotter, because {31 − 25 = 6}.'], ['يبيّن تمثيل بالخطوط درجة الحرارة: 25 درجة الساعة {8:00}، و31 درجة الساعة {12:00}. كم تغيّرت؟', 'زادت 6 درجات، لأن {31 − 25 = 6}.']] },

  { id: 'operations-algebra/PK', title: ['Patterns and adding more', 'الأنماط وإضافة المزيد'],
    learn: [['Copy and continue a pattern', 'نسخ النمط وإكماله'], ['Add more and count how many now', 'إضافة المزيد ثم العدّ من جديد'], ['Find how many were added', 'معرفة كم شيئًا أُضيف']],
    words: ['pattern', 'continue', 'how-many', 'added'],
    act: ['Make a pattern on the table', 'نكوّن نمطًا على الطاولة'], need: ['4 spoons and 4 cups', '4 ملاعق و4 أكواب'], min: 5,
    steps: [
      ['Make a pattern: spoon, cup, spoon, cup, spoon. Ask: **“What comes next?”** A cup.', 'كوّنوا نمطًا: ملعقة، كوب، ملعقة، كوب، ملعقة. اسألوا: **«ماذا يأتي بعد ذلك؟»** كوب.', V(row(5, 24, 41, 60), T(232, 60, '?', 40, 'red'))],
      ['Your child continues the pattern with a cup. Ask: **“How many things now?”** 6 things.', 'يكمل طفلكم النمط بكوب. اسألوا: **«كم شيئًا لدينا الآن؟»** 6 أشياء.', V(row(6, 24, 41, 44), T(130, 98, 6, 30, 'red'))],
      ['Your child closes both eyes. Add a spoon and a cup. Now there are 8. Ask: **“How many did I add?”** 2.', 'يغمض طفلكم عينيه. أضيفوا ملعقة وكوبًا. لدينا الآن 8 أشياء. اسألوا: **«كم شيئًا أُضيف؟»** شيئان.', V(row(8, 20, 31.5, 44), ring(195, 10, 63, 66), T(110, 98, 8, 28), T(225, 98, '+ 2', 26, 'red'))]],
    ask: [['Shoe, sock, shoe, sock, shoe. What comes next? Why?', 'A sock. The pattern is shoe, sock, again and again.'], ['حذاء، جورب، حذاء، جورب، حذاء. ماذا يأتي بعد ذلك؟ لماذا؟', 'جورب، لأن النمط يتكرر: حذاء ثم جورب.']] },

  { id: 'operations-algebra/K', title: ['Write number sentences', 'كتابة الجمل العددية'],
    learn: [['Put two parts together, like {4 + 3 = 7}', 'ضمّ جزأين معًا، مثل {4 + 3 = 7}'], ['Take away and find how many are left', 'الطرح ومعرفة العدد الباقي'], ['Write a number sentence with +, − and =', 'كتابة جملة عددية بالرموز + و− و=']],
    words: ['in-all', 'equal-to', 'take-away', 'left-remaining'],
    act: ['Bean number sentences', 'جمل عددية بحبات الفاصوليا'], need: ['7 beans, paper, pencil', '7 حبات فاصوليا وورق وقلم رصاص'], min: 5,
    steps: [
      ['Put down 4 beans and 3 beans. Ask: **“How many in all?”** 7. Write {4 + 3 = 7}.', 'ضعوا 4 حبات ثم 3 حبات. اسألوا: **«ما المجموع؟»** 7 حبات. اكتبوا {4 + 3 = 7}.', V(things('bean', 4, 22, 38, 4, 'light', 27), T(130, 38, '+', 28), things('bean', 3, 164, 38, 4, 'green', 27), eq(92, '4 + 3 = 7'))],
      ['Now take away 2 beans. Ask: **“What do we write?”** We write {7 − 2}.', 'خذوا الآن حبتين. اسألوا: **«ماذا نكتب؟»** نكتب {7 − 2}.', V(things('bean', 7, 28, 38, 7, 'light', 34), [5, 6].map(i => L(20 + i * 34, 50, 36 + i * 34, 26, 'red', 5)), eq(92, '7 − 2'))],
      ['Ask: **“How many are left?”** 5 beans. Write {7 − 2 = 5}.', 'اسألوا: **«كم الباقي؟»** 5 حبات. اكتبوا {7 − 2 = 5}.', V(things('bean', 5, 62, 38, 7, 'light', 34), eq(92, '7 − 2 = 5'))]],
    ask: [['There are 6 cups. We take away 2. How many are left? How do you know?', '4 cups are left, because {6 − 2 = 4}.'], ['لدينا 6 أكواب. أخذنا كوبين. كم كوبًا بقي؟ كيف نعرف؟', 'بقيت 4 أكواب، لأن {6 − 2 = 4}.']] },

  { id: 'operations-algebra/G1', title: ['Solve word problems with a bar model', 'حل المسائل بنموذج الأشرطة'],
    learn: [['Find the whole and the parts in a story', 'إيجاد الكل والأجزاء في المسألة'], ['Draw a bar model', 'رسم نموذج الأشرطة'], ['Add or subtract to find the missing number', 'الجمع أو الطرح لإيجاد العدد المفقود']],
    words: ['bar-model', 'whole', 'part', 'missing'],
    act: ['Where are the spoons?', 'أين الملاعق؟'], need: ['14 spoons, a box, paper, pencil', '14 ملعقة وصندوق وورق وقلم رصاص'], min: 10,
    steps: [
      ['Put 8 spoons on the table. Hide 6 in a box. Say: **“There are 14 spoons. Some are in the box.”**', 'ضعوا 8 ملاعق على الطاولة، وأخفوا 6 ملاعق في صندوق. قولوا: **«لدينا 14 ملعقة. بعضها في الصندوق».**', V(things('spoon', 8, 20, 32, 4, 'grey', 28, 52), box(150, 26, 94, 68, 'gold'), L(150, 46, 244, 46, K, 3), T(197, 71, '?', 34, 'red'))],
      ['Draw a bar model. Ask: **“Which number is the whole?”** 14. One part is 8. The other part is missing.', 'ارسموا نموذج الأشرطة. اسألوا: **«أي عدد هو الكل؟»** 14. أحد الجزأين هو 8، والجزء الآخر مفقود.', V(bm([[8, 8], ['?', 6]], 14, 60))],
      ['Ask: **“How many spoons are in the box?”** 6 spoons, because {14 − 8 = 6}. Open the box and check.', 'اسألوا: **«كم ملعقة في الصندوق؟»** 6 ملاعق، لأن {14 − 8 = 6}. افتحوا الصندوق وتأكدوا.', V(things('spoon', 6, 60, 36, 6, 'grey', 28), eq(94, '14 − 8 = 6'))]],
    ask: [['There are 12 books and 7 pencils. How many more books than pencils? How do you know?', '5 more books, because {12 − 7 = 5}.'], ['لدينا 12 كتابًا و7 أقلام. كم يزيد عدد الكتب على عدد الأقلام؟ كيف نعرف؟', 'يزيد 5، لأن {12 − 7 = 5}.']] },

  { id: 'operations-algebra/G2', title: ['Word problems with two steps', 'مسائل من خطوتين'],
    learn: [['Find 1, 10 or 100 more or less', 'إيجاد عدد يزيد أو يقل بمقدار 1 أو 10 أو 100'], ['Find a missing number', 'إيجاد العدد المفقود'], ['Solve problems with one step and two steps', 'حل مسائل من خطوة واحدة ومن خطوتين']],
    words: ['two-step', 'operation', 'bar-model', 'ten-more'],
    act: ['A riyal story', 'قصة عن الريالات'], need: ['paper and a pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Say: **“We have 60 riyals. We spend 25. Then we get 10 more. What are the two steps?”** Subtract, then add.', 'قولوا: **«لدينا 60 ريالًا. أنفقنا 25 ريالًا، ثم حصلنا على 10 ريالات. ما الخطوتان؟»** نطرح ثم نجمع.', V([[36, 60], [130, '?'], [224, '?']].map(([x, n]) => box(x - 29, 46, 58, 46, 'gold', 6) + T(x, 70, n, 24, n === '?' ? 'red' : K)), arrow(69, 69, 95, 69), arrow(163, 69, 189, 69), T(82, 28, '− 25', 19, 'red'), T(176, 28, '+ 10', 19, 'red'))],
      ['Draw a bar model for step 1. Ask: **“How many riyals are left?”** 35 riyals. {60 − 25 = 35}', 'ارسموا نموذج الأشرطة للخطوة الأولى. اسألوا: **«كم ريالًا بقي؟»** 35 ريالًا. {60 − 25 = 35}', V(bm([[25, 25], ['?', 35]], 60, 38), eq(101, '60 − 25 = 35'))],
      ['Do step 2. Ask: **“What is 10 more than 35?”** 45. Now we have 45 riyals.', 'ننتقل إلى الخطوة الثانية. اسألوا: **«ما العدد الذي يزيد على 35 بمقدار 10؟»** 45. لدينا الآن 45 ريالًا.', V(nl(5, 65, 10, [[35, 45]], [45], 58), T(149, 10, '+10', 15, 'red'), eq(103, '35 + 10 = 45'))]],
    ask: [['We have 80 riyals. We spend 30, then 20. How many riyals are left?', '30 riyals. {80 − 30 = 50}, then {50 − 20 = 30}.'], ['لدينا 80 ريالًا. أنفقنا 30 ريالًا ثم 20 ريالًا. كم ريالًا بقي؟', '30 ريالًا. {80 − 30 = 50}، ثم {50 − 20 = 30}.']] },

  { id: 'operations-algebra/G3', title: ['Rules and patterns in multiplication', 'القواعد والأنماط في الضرب'],
    learn: [['Find the rule in an input and output table', 'إيجاد القاعدة في جدول المدخلات والمخرجات'], ['Change the order: {3 × 4 = 4 × 3}', 'تبديل ترتيب العددين: {3 × 4 = 4 × 3}'], ['Break apart to multiply: {7 × 6 = 5 × 6 + 2 × 6}', 'التجزئة لتسهيل الضرب: {7 × 6 = 5 × 6 + 2 × 6}'], ['Solve two-step word problems', 'حل مسائل من خطوتين']],
    words: ['input', 'output', 'commutative', 'two-step'],
    act: ['Guess the secret rule', 'نكتشف القاعدة السرية'], need: ['paper and a pencil', 'ورق وقلم رصاص'], min: 5,
    steps: [
      ['Your secret rule is “multiply by 4.” Write this table: input 2, 3, 5 and output 8, 12, 20.', 'قاعدتكم السرية هي «الضرب في 4». اكتبوا هذا الجدول: المدخلات 2 و3 و5، والمخرجات 8 و12 و20.', V(table([['input', 'output'], [2, 8], [3, 12], [5, 20]], 40, 4, 90, 28))],
      ['Ask: **“What is the rule?”** Multiply by 4. Check every row: {2 × 4 = 8}, {3 × 4 = 12}, {5 × 4 = 20}.', 'اسألوا: **«ما القاعدة؟»** الضرب في 4. تأكدوا من كل صف: {2 × 4 = 8}، {3 × 4 = 12}، {5 × 4 = 20}.', V([[2, 8], [3, 12], [5, 20]].map(([a, b], i) => [T(50, 22 + i * 38, a, 24), arrow(76, 22 + i * 38, 180, 22 + i * 38, K, 3), box(104, 8 + i * 38, 46, 28, '#FFF8E1', 6), T(127, 23 + i * 38, '× 4', 18, 'red'), T(212, 22 + i * 38, b, 24)]))],
      ['Ask: **“The input is 6. What is the output?”** The output is 24, because {6 × 4 = 24}.', 'اسألوا: **«المدخلة 6. ما المخرجة؟»** المخرجة 24، لأن {6 × 4 = 24}.', V(T(36, 60, 6, 34), arrow(62, 60, 90, 60, K), box(96, 34, 68, 52, 'gold', 8), T(130, 61, '× 4', 25), arrow(170, 60, 196, 60, K), T(228, 60, 24, 34, 'red'))]],
    ask: [['{4 × 7 = 28}. What is {7 × 4}? How do you know?', '28. When we change the order, the product stays the same.'], ['{4 × 7 = 28}. ما ناتج {7 × 4}؟ كيف نعرف؟', '28. عندما نبدّل ترتيب العددين، يبقى الناتج كما هو.']] },

  { id: 'operations-algebra/G4', title: ['Patterns and remainders', 'الأنماط وباقي القسمة'],
    learn: [['Follow a rule to continue a number pattern', 'اتباع قاعدة لإكمال نمط عددي'], ['Continue a growing shape pattern', 'إكمال نمط متزايد من الأشكال'], ['Divide and decide what the remainder means', 'القسمة وتفسير معنى الباقي']],
    words: ['remainder', 'needed', 'pattern', 'growing-pattern'],
    act: ['How many boxes are needed?', 'كم صندوقًا نحتاج؟'], need: ['23 dates, or any small things', '23 تمرة، أو أي أشياء صغيرة'], min: 5,
    steps: [
      ['Put 23 dates in groups of 5. Ask: **“How many full groups?”** 4 full groups.', 'قسّموا 23 تمرة إلى مجموعات، في كل مجموعة 5 تمرات. اسألوا: **«كم مجموعة كاملة لدينا؟»** 4 مجموعات كاملة.', V(rng(4).map(i => { const x = 6 + i % 2 * 97, y = 8 + Math.floor(i / 2) * 54; return ring(x, y, 91, 46) + at(x + 14, y + 23, .7, things('date', 5, 0, 0, 5, 'brown', 23)); }), at(214, 60, .7, things('date', 3, 0, 0, 5, 'light', 23)))],
      ['Ask: **“What is the remainder?”** 3 dates are left, because {23 − 20 = 3}.', 'اسألوا: **«ما باقي القسمة؟»** بقيت 3 تمرات، لأن {23 − 20 = 3}.', V(things('date', 3, 106, 30, 5, 'light'), ring(88, 8, 84, 44), eq(88, '23 − 20 = 3'))],
      ['One box holds 5 dates. Ask: **“How many boxes are needed for all the dates?”** 5 boxes. The last box holds 3.', 'يتسع الصندوق الواحد لـ 5 تمرات. اسألوا: **«كم صندوقًا نحتاج لوضع كل التمر؟»** 5 صناديق. في الصندوق الأخير 3 تمرات.', V(rng(5).map(i => box(8 + i * 50, 22, 44, 44, i < 4 ? 'gold' : 'white') + T(30 + i * 50, 45, i < 4 ? 5 : 3, 24, i < 4 ? K : 'red')), eq(96, '4 + 1 = 5'))]],
    ask: [['The pattern is 3, 7, 11. The rule is “add 4.” What comes next? Why?', '15, because {11 + 4 = 15}.'], ['النمط هو 3، 7، 11. القاعدة هي «إضافة 4». ما العدد التالي؟ لماذا؟', '15، لأن {11 + 4 = 15}.']] },

  { id: 'operations-algebra/G5', title: ['Number expressions', 'العبارات العددية'],
    learn: [['Know which operation to do first', 'معرفة العملية التي لها الأولوية'], ['Write expressions with parentheses', 'كتابة عبارات عددية فيها أقواس'], ['Solve equations', 'حل المعادلات'], ['Make two number patterns', 'تكوين نمطين عدديين']],
    words: ['expression', 'parentheses', 'priority', 'inverse'],
    act: ['Two different answers', 'ناتجان مختلفان'], need: ['20 beans, paper, pencil', '20 حبة فاصوليا وورق وقلم رصاص'], min: 10,
    steps: [
      ['Put down 2 beans and 3 groups of 4. Write {2 + 3 × 4}. Ask: **“How many beans?”** 14. Multiply first: {2 + 12 = 14}.', 'ضعوا حبتين، ثم 3 مجموعات من 4 حبات. اكتبوا {2 + 3 × 4}. اسألوا: **«كم حبة لدينا؟»** 14 حبة. نضرب أولًا: {2 + 12 = 14}.', V(things('bean', 2, 20, 40, 2, 'green', 23), T(69, 40, '+', 24), [110, 166, 222].map(x => four(x, 40)), eq(94, '2 + 3 × 4 = 14'))],
      ['Now make {2 + 3 = 5} groups of 4. Write {(2 + 3) × 4}. Ask: **“How many beans?”** 20. Parentheses first: {5 × 4 = 20}.', 'كوّنوا الآن {2 + 3 = 5} مجموعات من 4 حبات. اكتبوا {(2 + 3) × 4}. اسألوا: **«كم حبة لدينا؟»** 20 حبة. الأقواس أولًا: {5 × 4 = 20}.', V(rng(5).map(i => four(28 + i * 51, 40, i < 2 ? 'green' : 'light', .98)), eq(94, '(2 + 3) × 4 = 20'))],
      ['Look at both expressions. Ask: **“Why are the answers different?”** The parentheses change what we do first.', 'انظروا إلى العبارتين. اسألوا: **«لماذا اختلف الناتج؟»** لأن الأقواس تغيّر العملية التي نبدأ بها.', V(T(130, 34, '2 + <tspan fill="' + RED + '">3 × 4</tspan> = 14', 26), T(130, 86, '<tspan fill="' + RED + '">(2 + 3)</tspan> × 4 = 20', 26))]],
    ask: [['I think of a number. I add 7. The answer is 15. What is the number?', '8. Use the inverse: {15 − 7 = 8}.'], ['أفكّر في عدد. أضيف إليه 7، فيكون الناتج 15. ما العدد؟', '8. نستخدم العملية العكسية: {15 − 7 = 8}.']] }
];
