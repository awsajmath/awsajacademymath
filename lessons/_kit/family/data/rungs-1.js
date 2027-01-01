// Pathway rungs: counting-place-value PK to G5, addition-subtraction PK, K, G2, G3, G4 (G1 is in _sample.js)
const { V, T, eq, L, box, dot, things, cup, spoon, note, card, cards, nl, bm, colsum, book, arrow, at, rng } = require('../draw.js');
const RED = '#d62839';
const ring = (x, y, w, h) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="none" stroke="${RED}" stroke-width="3" stroke-dasharray="7 5"/>`;
// a group of 10 beans, 2 wide and 5 high, 50 x 98
const ten10 = (x, y, r = true) => things('bean', 10, x + 14, y + 13, 2, undefined, 22, 18) + (r ? ring(x, y, 50, 98) : '');
const ones = (n, x, y) => things('bean', n, x, y, 2, 'gold', 22, 18);
const loose = rng(24).map(i => things('bean', 1, 92 + i % 6 * 30 + [0, 4, -3][(i + Math.floor(i / 6)) % 3], 18 + Math.floor(i / 6) * 28 + [0, 4, -4, 2][(i * 3 + Math.floor(i / 6)) % 4])).join('');
const notes = (n, v, y, z = .62) => rng(n).map(i => at(8 + i * 49, y, z, note(0, 0, v))).join('');
// a place value chart with 7 columns: b = beans in each column, red = the column with a new bean, num = show the digits
const chart = (b, num, red = -1) => b.map((n, i) => { const x = 4 + i * 36; return `<rect x="${x}" y="4" width="36" height="20" fill="#dbe6f3" stroke="#1d2a3a" stroke-width="2"/><rect x="${x}" y="24" width="36" height="${num ? 66 : 88}" fill="#fff" stroke="#1d2a3a" stroke-width="2"/>` + T(x + 18, 15, ['M', 'HTh', 'TTh', 'Th', 'H', 'T', 'O'][i], 11) + rng(n).map(k => dot(x + 18, (num ? 33 : 36) + k * (num ? 16 : 20), num ? 6 : 7.5, i === red ? 'red' : 'light')).join(''); }).join('');
// tens as lines and ones as dots
const tens = (n, x, y, h = 66, c) => rng(n).map(i => L(x + i * 13, y, x + i * 13, y + h, c, 5)).join('');
const dots = (n, x, y, per = 2, c = 'gold') => rng(n).map(i => dot(x + i % per * 17, y + Math.floor(i / per) * 17, 6, c)).join('');
// a red hop from the cup to the next number, u = how far the curve goes to the side
const hop = (x1, y1, x2, y2, u) => `<path d="M${x1} ${y1}Q${u} ${y1 - 6} ${x2} ${y2}M${x2 - 7} ${y2 - 9}L${x2} ${y2}L${x2 + 7} ${y2 - 9}" fill="none" stroke="${RED}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>`;
const at163 = (x, y = 78) => dot(x, y, 5, 'red');

module.exports = [
  { id: 'counting-place-value/PK', title: ['Count and compare to 10', 'العدّ والمقارنة حتى 10'],
    learn: [['Count and show up to 10 things', 'عدّ الأشياء وتمثيلها حتى 10'], ['See how many in a small group, like 4, without counting', 'معرفة عدد الأشياء في مجموعة صغيرة، مثل 4، دون عدّ'], ['Compare groups: more, fewer, the same', 'المقارنة بين مجموعتين: أكثر، أقل، نفس العدد']],
    words: ['how-many', 'match', 'same-number', 'more'],
    act: ['Set the table', 'نجهّز الطاولة'], need: ['6 cups and 5 spoons', '6 أكواب و5 ملاعق'], min: 5,
    steps: [
      ['Put 5 cups in a row. Ask: **“How many cups?”** 5 cups.', 'ضعوا 5 أكواب في صف. اسألوا: **«كم كوبًا لدينا؟»** 5 أكواب.', V(rng(5).map(i => cup(30 + i * 50, 42, 'blue', .85)), T(130, 96, 5, 28, 'red'))],
      ['Put 1 spoon with each cup. Ask: **“Is it the same number?”** Yes. 5 cups and 5 spoons.', 'ضعوا ملعقة واحدة مع كل كوب. اسألوا: **«هل لدينا نفس العدد؟»** نعم. 5 أكواب و5 ملاعق.', V(rng(5).map(i => [cup(24 + i * 42, 32, 'blue', .72), spoon(24 + i * 42, 86, .75)]), T(238, 32, 5, 28, 'red'), T(238, 86, 5, 28, 'red'))],
      ['Add 1 cup. Ask: **“Are there more cups or more spoons?”** More cups. 6 is 1 more than 5.', 'أضيفوا كوبًا واحدًا. اسألوا: **«أيهما أكثر: الأكواب أم الملاعق؟»** الأكواب أكثر. العدد 6 أكثر من 5 بواحد.', V(rng(6).map(i => cup(22 + i * 38, 32, i === 5 ? 'gold' : 'blue', .68)), rng(5).map(i => spoon(22 + i * 38, 86, .75)), T(243, 32, 6, 28, 'red'), T(243, 86, 5, 28, 'red'))]],
    ask: [['There are 4 plates and 3 spoons. Which is fewer? How can we check?', 'The spoons are fewer. Put 1 spoon on each plate. 1 plate has no spoon.'], ['لدينا 4 أطباق و3 ملاعق. أيهما أقل؟ كيف نتأكد؟', 'الملاعق أقل. نضع ملعقة واحدة على كل طبق، فيبقى طبق واحد بلا ملعقة.']] },

  { id: 'counting-place-value/K', title: ['Count and order numbers', 'عدّ الأعداد وترتيبها'],
    learn: [['Count to 100', 'العدّ حتى 100'], ['Numbers 11 to 19 are 10 and some ones, like {14 = 10 + 4}', 'الأعداد من 11 إلى 19 هي عشرة وآحاد، مثل {14 = 10 + 4}'], ['Find 1 more and 1 less', 'إيجاد العدد الأكثر بواحد والأقل بواحد'], ['Compare numbers and put them in order', 'المقارنة بين الأعداد وترتيبها']],
    words: ['order', 'number-line', 'one-more', 'one-less'],
    act: ['A number line on the floor', 'خط أعداد على الأرض'], need: ['11 small papers, a pencil, a cup', '11 ورقة صغيرة وقلم رصاص وكوب'], min: 10,
    steps: [
      ['Write the numbers 10 to 20 on 11 papers. Mix them. Your child puts them in order.', 'اكتبوا الأعداد من 10 إلى 20 على 11 ورقة. اخلطوا الأوراق. يرتّب طفلكم الأعداد.', V(rng(11).map(i => at(i < 6 ? 25 + i * 42 : 46 + (i - 6) * 42, i < 6 ? 32 : 88, .85, card(0, 0, 10 + i, 44, 54))))],
      ['Put the cup on 14. Ask: **“What is 1 more than 14?”** 15.', 'ضعوا الكوب على العدد 14. اسألوا: **«أي عدد أكثر من 14 بواحد؟»** 15.', V(nl(10, 20, 1, [], [15], 90), cup(107, 64, 'blue', .75), hop(118, 40, 130, 80, 142), T(158, 38, '+1', 22, 'red'))],
      ['Put the cup on 20. Ask: **“What is 1 less than 20?”** 19.', 'ضعوا الكوب على العدد 20. اسألوا: **«أي عدد أقل من 20 بواحد؟»** 19.', V(nl(10, 20, 1, [], [19], 90), cup(241, 64, 'blue', .72), hop(230, 40, 221, 80, 206), T(190, 38, '−1', 22, 'red'))]],
    ask: [['Which is greater, 13 or 17? How do you know?', '17 is greater. It comes after 13 when we count.'], ['أيهما أكبر: 13 أم 17؟ كيف نعرف؟', 'العدد 17 أكبر، لأنه يأتي بعد 13 عندما نعدّ.']] },

  { id: 'counting-place-value/G1', title: ['Tens and ones', 'العشرات والآحاد'],
    learn: [['Count to 120', 'العدّ حتى 120'], ['Make groups of 10 to count many things', 'تكوين مجموعات من عشرة لعدّ أشياء كثيرة'], ['Break apart a number, like {34 = 30 + 4}', 'تجزئة العدد، مثل {34 = 30 + 4}'], ['Compare numbers, like {43 > 34}', 'المقارنة بين الأعداد، مثل {43 > 34}']],
    words: ['groups-of-10', 'tens', 'ones', 'break-apart'],
    act: ['Count beans in tens', 'نعدّ الفاصوليا بالعشرات'], need: ['44 dry beans', '44 حبة فاصوليا جافة'], min: 10,
    steps: [
      ['Put 34 beans on the table. Your child counts 10 beans and makes one group.', 'ضعوا 34 حبة على الطاولة. يعدّ طفلكم 10 حبات ويكوّن منها مجموعة.', V(ten10(14, 11), loose)],
      ['Make more groups of 10. Ask: **“How many tens and ones?”** 3 tens and 4 ones. {30 + 4 = 34}', 'كوّنوا مجموعات أخرى من 10. اسألوا: **«كم عشرة وكم واحدًا لدينا؟»** 3 عشرات و4 آحاد. {30 + 4 = 34}', V(rng(3).map(i => at(10 + i * 50, 4, .85, ten10(0, 0))), at(170, 4, .85, ones(4, 14, 49)), T(76, 104, 30, 24, 'red'), T(152, 104, '+', 24, 'red'), T(190, 104, 4, 24, 'red'))],
      ['Add 1 more group of 10. Ask: **“How many now?”** 44 beans. Now there are 4 tens.', 'أضيفوا مجموعة أخرى من 10. اسألوا: **«كم حبة لدينا الآن؟»** 44 حبة. لدينا الآن 4 عشرات.', V(rng(4).map(i => at(8 + i * 50, 4, .85, ten10(0, 0))), at(214, 4, .85, ones(4, 14, 49)), eq(106, '34 + 10 = 44', 'red', 22))]],
    ask: [['Which is greater, 34 or 43? How do you know?', '43 is greater. It has 4 tens, and 34 has only 3 tens.'], ['أيهما أكبر: 34 أم 43؟ كيف نعرف؟', 'العدد 43 أكبر. فيه 4 عشرات، أما العدد 34 ففيه 3 عشرات فقط.']] },

  { id: 'counting-place-value/G2', title: ['Numbers to 1,000', 'الأعداد حتى 1,000'],
    learn: [['Make numbers with hundreds, tens and ones', 'تكوين الأعداد من المئات والعشرات والآحاد'], ['Write a number in expanded form: {345 = 300 + 40 + 5}', 'كتابة العدد بالصيغة الموسعة: {345 = 300 + 40 + 5}'], ['Find 1, 10 or 100 more or less', 'إيجاد العدد الأكثر أو الأقل بمقدار 1 أو 10 أو 100'], ['Compare numbers to 1,000', 'المقارنة بين الأعداد حتى 1,000']],
    words: ['hundreds', 'tens', 'ones', 'expanded-form'],
    act: ['Make paper money', 'نصنع نقودًا من الورق'], need: ['13 small papers, a pencil', '13 ورقة صغيرة وقلم رصاص'], min: 10,
    steps: [
      ['Write 100 on 3 papers. Write 10 on 4 papers. Write 1 on 5 papers.', 'اكتبوا 100 على 3 أوراق، و10 على 4 أوراق، و1 على 5 أوراق.', V(notes(3, 100, 10), notes(4, 10, 48), notes(5, 1, 86))],
      ['Ask: **“How many riyals do we have?”** 345 riyals. {300 + 40 + 5 = 345}', 'اسألوا: **«كم ريالًا لدينا؟»** 345 ريالًا. {300 + 40 + 5 = 345}', V(T(48, 36, 300), T(94, 36, '+'), T(132, 36, 40), T(170, 36, '+'), T(200, 36, 5), eq(84, '= 345', 'red', 32))],
      ['Write 100 on 1 more paper and add it. Ask: **“How many riyals now?”** 445 riyals.', 'اكتبوا 100 على ورقة أخرى وأضيفوها. اسألوا: **«كم ريالًا لدينا الآن؟»** 445 ريالًا.', V(T(52, 40, 345, 30), T(103, 40, '+', 30), at(128, 14, 1.35, note(0, 0, 100)), eq(94, '345 + 100 = 445'))]],
    ask: [['Which is greater, 345 or 354? How do you know?', '354 is greater. Both have 3 hundreds, but 354 has more tens.'], ['أيهما أكبر: 345 أم 354؟ كيف نعرف؟', 'العدد 354 أكبر. في كل عدد 3 مئات، لكن العشرات في 354 أكثر.']] },

  { id: 'counting-place-value/G3', title: ['Round numbers', 'تقريب الأعداد'],
    learn: [['Show and break apart numbers to 1,000', 'تمثيل الأعداد حتى 1,000 وتجزئتها'], ['Round to the nearest 10: {163 → 160}', 'التقريب إلى أقرب 10: {163 → 160}'], ['Round to the nearest 100: {163 → 200}', 'التقريب إلى أقرب 100: {163 → 200}'], ['Round to the nearest 1,000: {2,800 → 3,000}', 'التقريب إلى أقرب 1,000: {2,800 → 3,000}']],
    words: ['round-number', 'nearest', 'between', 'multiple-of-10'],
    act: ['Round a page number', 'نقرّب رقم الصفحة'], need: ['a book with more than 163 pages, paper, pencil', 'كتاب فيه أكثر من 163 صفحة، وورق وقلم رصاص'], min: 5,
    steps: [
      ['Open a book at page 163. Ask: **“Which two tens is 163 between?”** 160 and 170.', 'افتحوا كتابًا على الصفحة 163. اسألوا: **«بين أي عشرتين يقع العدد 163؟»** بين 160 و170.', V(T(38, 62, 160, 26, 'red'), box(86, 8, 88, 104), rng(4).map(i => L(98, 26 + i * 14, 162, 26 + i * 14, 'grey', 4)), T(130, 94, 163, 24), T(222, 62, 170, 26, 'red'))],
      ['Draw a number line. Ask: **“Which ten is nearest?”** 160. It is 3 away. 170 is 7 away.', 'ارسموا خط أعداد. اسألوا: **«ما العشرة الأقرب؟»** 160. الفرق بينهما 3، والفرق مع 170 هو 7.', V(nl(160, 170, 1, [[163, 160, '3'], [163, 170, '7']], [160], 88, v => [160, 163, 170].includes(v) ? v : ''), at163(84.4, 88))],
      ['Ask: **“Which hundred is nearest to 163?”** 200. It is 37 away. 100 is 63 away.', 'اسألوا: **«ما المئة الأقرب إلى 163؟»** 200. الفرق بينهما 37، والفرق مع 100 هو 63.', V(nl(100, 200, 10, [[163, 100, '63'], [163, 200, '37']], [200], 88, v => [100, 200].includes(v) ? v : ''), at163(159.6, 88), T(159.6, 107, 163, 14))]],
    ask: [['Round 165 to the nearest 10. Why?', '170. The number 165 is halfway between 160 and 170, and we round halfway numbers up.'], ['ما تقريب 165 إلى أقرب 10؟ لماذا؟', '170. يقع العدد 165 في المنتصف بين 160 و170، وفي هذه الحالة نقرّب إلى العدد الأكبر.']] },

  { id: 'counting-place-value/G4', title: ['Numbers to 1,000,000', 'الأعداد حتى 1,000,000'],
    learn: [['Read, write and compare large numbers', 'قراءة الأعداد الكبيرة وكتابتها والمقارنة بينها'], ['Make a number 10 times the size: {5,000 × 10 = 50,000}', 'إيجاد عشرة أمثال العدد: {5,000 × 10 = 50,000}'], ['Round large numbers', 'تقريب الأعداد الكبيرة'], ['Multiply and divide tens: {90 × 50 = 4,500}', 'ضرب العشرات وقسمتها: {90 × 50 = 4,500}']],
    pics: { value: V([['H', 3], ['T', 5], ['O', 2]].map(([h, n], i) => [box(55 + i * 50, 8, 50, 26, '#dbe6f3', 0), T(80 + i * 50, 22, h, 15), box(55 + i * 50, 34, 50, 40, 'white', 0), T(80 + i * 50, 55, n, 26, i === 1 ? 'red' : undefined)]), eq(98, '50', 'red', 26)) },
    words: ['digit', 'value', 'ten-times', 'round-number'],
    act: ['Make the greatest number', 'نكوّن أكبر عدد'], need: ['6 small papers, a pencil', '6 أوراق صغيرة وقلم رصاص'], min: 10,
    steps: [
      ['Write 0, 1, 2, 3, 5 and 8 on 6 papers. Ask: **“What is the greatest number you can make?”** 853,210.', 'اكتبوا 0 و1 و2 و3 و5 و8 على 6 أوراق. اسألوا: **«ما أكبر عدد يمكن تكوينه؟»** 853,210.', V(rng(6).map(i => card(22 + i * 40 + (i > 2 ? 14 : 0), 60, '853210'[i], 35, 50)), T(129, 78, ',', 30))],
      ['Point to the 5. Ask: **“What is the value of this digit?”** 50,000.', 'أشيروا إلى الرقم 5. اسألوا: **«ما قيمة هذا الرقم؟»** 50,000.', V(rng(6).map(i => card(22 + i * 40 + (i > 2 ? 14 : 0), 36, '853210'[i], 35, 50, i === 1 ? 'gold' : undefined)), T(129, 54, ',', 30), T(62, 94, '50,000', 24, 'red'))],
      ['Ask: **“What is 853,210 to the nearest 100,000?”** 900,000. It is more than 850,000.', 'اسألوا: **«ما تقريب 853,210 إلى أقرب 100,000؟»** 900,000، لأنه أكبر من 850,000.', V(L(30, 70, 230, 70), [30, 130, 230].map(x => L(x, 62, x, 78, undefined, 3)), T(38, 94, '800,000', 15), T(130, 94, '850,000', 15), T(222, 94, '900,000', 15, 'red'), dot(136.4, 70, 5, 'red'), T(136, 28, '853,210', 18), L(136.4, 45, 136.4, 60, undefined, 2), arrow(148, 54, 226, 54, 'red', 3))]],
    ask: [['Which is greater, 853,210 or 835,210? How do you know?', '853,210 is greater. The first digit is the same, but 5 is greater than 3.'], ['أيهما أكبر: 853,210 أم 835,210؟ كيف نعرف؟', 'العدد 853,210 أكبر. الرقم الأول هو نفسه، لكن 5 أكبر من 3.']] },

  { id: 'counting-place-value/G5', title: ['Numbers to 10,000,000', 'الأعداد حتى 10,000,000'],
    learn: [['Read and write numbers to 10,000,000', 'قراءة الأعداد حتى 10,000,000 وكتابتها'], ['Use powers of 10, like {10³ = 1,000}', 'استخدام قوى العشرة، مثل {10³ = 1,000}'], ['Compare, order and round large numbers', 'المقارنة بين الأعداد الكبيرة وترتيبها وتقريبها']],
    words: ['place-value', 'million', 'placeholder', 'power-of-10'],
    act: ['Build a number in the millions', 'نكوّن عددًا بالملايين'], need: ['paper, pencil, 10 dry beans', 'ورق وقلم رصاص و10 حبات فاصوليا جافة'], min: 10,
    steps: [
      ['Draw 7 columns. Start from the left. Put this many beans: {3, 2, 0, 4, 0, 0, 0}.', 'ارسموا 7 أعمدة. ابدؤوا من اليسار وضعوا هذا العدد من الحبات: {3, 2, 0, 4, 0, 0, 0}.', V(chart([3, 2, 0, 4, 0, 0, 0]))],
      ['Ask: **“What is the number?”** 3,204,000. Write 0 in each empty place.', 'اسألوا: **«ما العدد؟»** 3,204,000. اكتبوا 0 في كل منزلة فارغة.', V(chart([3, 2, 0, 4, 0, 0, 0], true), rng(7).map(i => T(22 + i * 36, 106, '3204000'[i], 22, 'red')))],
      ['Put 1 bean in the empty ten thousands column. Ask: **“What is the number now?”** 3,214,000.', 'ضعوا حبة واحدة في عمود عشرات الآلاف الفارغ. اسألوا: **«ما العدد الآن؟»** 3,214,000.', V(chart([3, 2, 1, 4, 0, 0, 0], true, 2), rng(7).map(i => T(22 + i * 36, 106, '3214000'[i], 22, i === 2 ? 'red' : undefined)))]],
    ask: [['Round 3,214,000 to the nearest million. How do you know?', '3,000,000, because the number is less than 3,500,000.'], ['ما تقريب 3,214,000 إلى أقرب مليون؟ كيف نعرف؟', '3,000,000، لأن العدد أصغر من 3,500,000.']] },

  { id: 'addition-subtraction/PK', title: ['Parts of numbers to 10', 'أجزاء الأعداد حتى 10'],
    learn: [['Break a number into two parts, like 5 is 3 and 2', 'تقسيم العدد إلى جزأين، مثل: 5 هو 3 و2'], ['Know the parts that make 10, like 7 and 3', 'معرفة الجزأين اللذين يكوّنان 10، مثل 7 و3'], ['Add more, or take away, and say how many', 'إضافة أشياء أو أخذ أشياء، ثم معرفة العدد']],
    words: ['whole', 'part', 'number-bond-10', 'missing'],
    act: ['What is under the cup?', 'ماذا تحت الكوب؟'], need: ['10 dry beans and a cup', '10 حبات فاصوليا جافة وكوب'], min: 5,
    steps: [
      ['Put 10 beans on the table. Your child counts them. The whole is 10.', 'ضعوا 10 حبات على الطاولة. يعدّ طفلكم الحبات. الكل هو 10.', V(at(130, 36, 1.4, things('bean', 10, -48, 0)), T(130, 104, 10, 26, 'red'))],
      ['Your child closes both eyes. Hide 3 beans under the cup. 7 beans are left on the table.', 'يغمض طفلكم عينيه. أخفوا 3 حبات تحت الكوب. تبقى 7 حبات على الطاولة.', V(things('bean', 7, 22, 40, 4, undefined, 30, 36), `<g transform="rotate(180 196 58)">${cup(196, 58, 'blue', 1.5)}</g>`)],
      ['Ask: **“How many are under the cup?”** 3. Lift the cup and check. 7 and 3 make 10.', 'اسألوا: **«كم حبة تحت الكوب؟»** 3. ارفعوا الكوب وتأكدوا معًا. العددان 7 و3 يكوّنان 10.', V(things('bean', 7, 22, 26, 4, undefined, 30, 32), things('bean', 3, 166, 42, 3, 'red', 30), eq(100, '7 + 3 = 10'))]],
    ask: [['There are 10 beans. We see 6. How many are under the cup? How do you know?', '4 beans, because 6 and 4 make 10.'], ['لدينا 10 حبات. نرى منها 6 حبات. كم حبة تحت الكوب؟ كيف نعرف؟', '4 حبات، لأن 6 و4 يكوّنان 10.']] },

  { id: 'addition-subtraction/K', title: ['Add and subtract to 10', 'الجمع والطرح حتى 10'],
    learn: [['Add by counting on, like {5 + 3 = 8}', 'الجمع بالعدّ التصاعدي، مثل {5 + 3 = 8}'], ['Subtract to find how many are left, like {8 − 3 = 5}', 'الطرح لمعرفة الباقي، مثل {8 − 3 = 5}'], ['Use one fact to find another', 'استخدام حقيقة لإيجاد حقيقة أخرى']],
    words: ['count-on', 'add', 'subtract', 'left-remaining'],
    act: ['Count the books', 'نعدّ الكتب'], need: ['8 books', '8 كتب'], min: 5,
    steps: [
      ['Put 5 books on the table. Put 3 more books beside them.', 'ضعوا 5 كتب على الطاولة. ضعوا بجانبها 3 كتب أخرى.', V(rng(8).map(i => book(20 + i * 29 + (i > 4 ? 16 : 0), 44, i > 4 ? 'gold' : 'blue', .55)), T(78, 94, 5, 26, 'red'), T(210, 94, 3, 26, 'red'))],
      ['Start at 5 and count on: 6, 7, 8. Ask: **“How many books?”** 8 books. {5 + 3 = 8}', 'ابدؤوا من 5 وأكملوا العدّ: 6، 7، 8. اسألوا: **«كم كتابًا لدينا؟»** 8 كتب. {5 + 3 = 8}', V(nl(0, 10, 1, [[5, 6, ''], [6, 7, ''], [7, 8, '']], [8], 46), eq(98, '5 + 3 = 8'))],
      ['Take away 3 books. Ask: **“How many books are left?”** 5 books. {8 − 3 = 5}', 'أبعدوا 3 كتب. اسألوا: **«كم كتابًا بقي؟»** 5 كتب. {8 − 3 = 5}', V(rng(8).map(i => [book(20 + i * 29 + (i > 4 ? 16 : 0), 40, i > 4 ? 'white' : 'blue', .55), i > 4 ? L(26 + i * 29, 28, 46 + i * 29, 52, 'red', 4) + L(46 + i * 29, 28, 26 + i * 29, 52, 'red', 4) : '']), eq(96, '8 − 3 = 5'))]],
    ask: [['What is {8 − 5}? How do you know?', '3, because {5 + 3 = 8}.'], ['ما ناتج {8 − 5}؟ كيف نعرف؟', '3، لأن {5 + 3 = 8}.']] },

  { id: 'addition-subtraction/G2', title: ['Add and subtract tens and ones', 'جمع العشرات والآحاد وطرحها'],
    learn: [['Add past a ten, like {27 + 5 = 32}', 'الجمع مع تجاوز العشرة، مثل {27 + 5 = 32}'], ['Add two numbers, like {27 + 15 = 42}', 'جمع عددين، مثل {27 + 15 = 42}'], ['Subtract two numbers, like {42 − 15 = 27}', 'طرح عددين، مثل {42 − 15 = 27}'], ['Exchange 10 ones for 1 ten', 'إعادة التجميع: 10 آحاد تصبح عشرة واحدة']],
    words: ['tens', 'ones', 'exchange', 'total'],
    act: ['Draw lines and dots', 'نرسم خطوطًا ونقاطًا'], need: ['paper and pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['A line is 10. A dot is 1. Draw 27 and 15 with lines and dots.', 'الخط يساوي 10، والنقطة تساوي 1. ارسموا 27 و15 بالخطوط والنقاط.', V(tens(2, 26, 12), dots(7, 60, 18), T(56, 102, 27, 26, 'red'), T(126, 46, '+', 28), tens(1, 172, 12), dots(5, 192, 18), T(188, 102, 15, 26, 'red'))],
      ['Count the dots: {7 + 5 = 12}. Circle 10 dots. Ask: **“What can 10 dots become?”** 1 new line.', 'عدّوا النقاط: {7 + 5 = 12}. ارسموا دائرة حول 10 نقاط. اسألوا: **«ماذا تصبح 10 نقاط؟»** خطًا جديدًا واحدًا.', V(ring(12, 32, 100, 52), dots(10, 28, 48, 5), dots(2, 28, 102, 5), arrow(126, 58, 178, 58), tens(1, 206, 25, 66, 'red'))],
      ['Ask: **“What is the total?”** 4 lines and 2 dots. {27 + 15 = 42}', 'اسألوا: **«ما المجموع؟»** 4 خطوط ونقطتان. {27 + 15 = 42}', V(tens(3, 92, 10, 60), tens(1, 131, 10, 60, 'red'), dots(2, 154, 40), eq(98, '27 + 15 = 42'))]],
    ask: [['What is {42 − 15}? How do you know?', '27, because {27 + 15 = 42}.'], ['ما ناتج {42 − 15}؟ كيف نعرف؟', '27، لأن {27 + 15 = 42}.']] },

  { id: 'addition-subtraction/G3', title: ['Add and subtract to 1,000', 'الجمع والطرح حتى 1,000'],
    learn: [['Add 3-digit numbers in columns', 'جمع أعداد من 3 أرقام بالطريقة العمودية'], ['Subtract 3-digit numbers in columns', 'طرح أعداد من 3 أرقام بالطريقة العمودية'], ['Draw a bar to solve a word problem', 'رسم شريط لحل مسألة كلامية']],
    words: ['whole', 'part', 'column-method', 'difference'],
    act: ['Save for a bike', 'نوفّر لشراء دراجة'], need: ['paper and pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Say: **“A bike costs 325 riyals. We have 148 riyals.”** Your child draws a bar with two parts.', 'قولوا: **«ثمن الدراجة 325 ريالًا. لدينا 148 ريالًا».** يرسم طفلكم شريطًا من جزأين.', V(bm([['148', 148], ['?', 177]], '325', 56))],
      ['Ask: **“How many more riyals do we need?”** Subtract in columns. We need 177 riyals.', 'اسألوا: **«كم ريالًا نحتاج بعد؟»** اطرحوا بالطريقة العمودية. نحتاج إلى 177 ريالًا.', V(colsum(['325', '− 148', '177']))],
      ['Add to check. Ask: **“Do the two parts make the whole?”** Yes. {148 + 177 = 325}', 'اجمعوا للتأكد. اسألوا: **«هل مجموع الجزأين يساوي الكل؟»** نعم. {148 + 177 = 325}', V(bm([['148', 148], ['177', 177]], '325', 42), eq(104, '148 + 177 = 325', 'red', 21))]],
    ask: [['We add {268 + 157}. There are 15 ones. What do we do?', 'Exchange 10 ones for 1 ten. 5 ones stay in the ones column.'], ['نجمع {268 + 157}. لدينا 15 في الآحاد. ماذا نفعل؟', 'نحوّل 10 آحاد إلى عشرة واحدة، ويبقى 5 في عمود الآحاد.']] },

  { id: 'addition-subtraction/G4', title: ['Add and subtract large numbers', 'جمع الأعداد الكبيرة وطرحها'],
    learn: [['Add and subtract numbers with 4 or more digits', 'جمع أعداد من 4 أرقام أو أكثر وطرحها'], ['Round to estimate the answer', 'تقريب الأعداد لتقدير الناتج'], ['Solve problems with more than one step', 'حل مسائل من أكثر من خطوة']],
    words: ['round-number', 'estimate', 'sum', 'reasonable'],
    act: ['Add our steps', 'نجمع خطواتنا'], need: ['paper and pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['We walk 12,480 steps on Sunday and 7,650 steps on Monday. Round each number to the nearest 1,000.', 'مشينا 12,480 خطوة يوم الأحد، و7,650 خطوة يوم الاثنين. قرّبوا كل عدد إلى أقرب 1,000.', V(T(62, 38, '12,480', 25), arrow(118, 38, 148, 38, 'ink'), T(204, 38, '12,000', 25, 'red'), T(62, 84, '7,650', 25), arrow(118, 84, 148, 84, 'ink'), T(204, 84, '8,000', 25, 'red'))],
      ['Ask: **“About how many steps is that?”** About 20,000 steps. {12,000 + 8,000 = 20,000}', 'اسألوا: **«كم خطوة مشينا تقريبًا؟»** حوالي 20,000 خطوة. {12,000 + 8,000 = 20,000}', V(eq(38, '12,000 + 8,000', 'ink', 26), eq(84, '= 20,000', 'red', 30))],
      ['Now find the exact sum: 20,130. Ask: **“Is the answer reasonable?”** Yes. It is close to 20,000.', 'أوجدوا الآن المجموع الدقيق: 20,130. اسألوا: **«هل الناتج معقول؟»** نعم، لأنه قريب من 20,000.', V(colsum(['12,480', '+ 7,650', '20,130'], 190))]],
    ask: [['How many more steps did we walk on Sunday than on Monday? How can we check?', '{12,480 − 7,650 = 4,830}. Add to check: {4,830 + 7,650 = 12,480}.'], ['كم تزيد خطوات يوم الأحد على خطوات يوم الاثنين؟ كيف نتأكد؟', '{12,480 − 7,650 = 4,830}. نجمع لنتأكد: {4,830 + 7,650 = 12,480}.']] }
];
