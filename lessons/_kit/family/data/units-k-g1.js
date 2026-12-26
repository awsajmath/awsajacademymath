// Family pages: the units of Kindergarten and Grade 1.
const { V, T, eq, L, box, dot, poly, sec, bar, things, cup, glass, spoon, plate, ball, can, cuboid, pencil, clock, note, card, b10, nl, ten, arrow, at, rng } = require('../draw.js');
const K = '#1d2a3a';
const cups = (on, y = 66) => rng(6).map(i => (i < on ? spoon(25 + 42 * i, y - 24, .85) : '') + cup(25 + 42 * i, y, i % 2 ? 'gold' : 'blue', .75)).join('');
const cup10 = (x, y, n = 10) => cup(x, y, 'blue', 1.05) + T(x, y - 2, n, 19);
const page = (x, y, n, c = K) => box(x - 33, y - 42, 66, 84, 'white') + [-28, -18, -8].map(k => L(x - 21, y + k, x + 21, y + k, 'grey', 4)).join('') + T(x, y + 21, n, 24, c);
const cap = (x, y, n) => `<g transform="translate(${x} ${y}) scale(1.6 -1.6)"><path d="M-22 -24h44l-6 48h-32z" fill="#a9d2f5" stroke="${K}" stroke-width="2.8" stroke-linejoin="round"/></g>` + T(x, y + 4, n, 30, 'red');
const shoe = (x, y) => `<path d="M${x - 24} ${y - 14}h16q4 11 20 12q14 2 13 13h-49z" fill="#e0a458" stroke="${K}" stroke-width="3.5" stroke-linejoin="round"/>`;
const table = (x, y, w, h) => L(x + 8, y, x + 8, y + h, K, 6) + L(x + w - 8, y, x + w - 8, y + h, K, 6) + box(x, y - 5, w, 10, 'light', 2);
const lie = (x, y, n) => rng(n).map(i => `<ellipse cx="${x + i * 36 + 8}" cy="${y}" rx="7.5" ry="6" fill="#dfe5ea" stroke="${K}" stroke-width="2.5"/>` + L(x + i * 36 + 16.5, y, x + i * 36 + 33.5, y, K, 3.5)).join('');   // n spoons end to end, 36 each
const X = (x, y, r = 11) => L(x - r, y - r, x + r, y + r, 'red', 4) + L(x - r, y + r, x + r, y - r, 'red', 4);
const wire = (edge, vert) => { const p = [[70, 38], [160, 38], [160, 106], [70, 106]], q = p.map(([a, b]) => [a + 30, b - 25]), l = (a, b, d) => L(...a, ...b, edge ? 'red' : K, edge ? 4.5 : 3, d);
  return poly([p[0], q[0], q[1], q[2], p[2], p[3]], 'gold') + [0, 1, 2, 3].map(i => l(p[i], p[(i + 1) % 4])).join('') + l(q[0], q[1]) + l(q[1], q[2]) + l(p[0], q[0]) + l(p[1], q[1]) + l(p[2], q[2]) + l(q[2], q[3], '5 8') + l(q[3], q[0], '5 8') + l(p[3], q[3], '5 8') + (vert ? [...p, ...q].map(([a, b]) => dot(a, b, 6.5, 'red')).join('') : ''); };
const tally = (x, y, n, c = K) => rng(Math.min(n, 4)).map(i => L(x + i * 11, y - 12, x + i * 11, y + 12, c, 4)).join('') + (n === 5 ? L(x - 8, y + 9, x + 41, y - 9, c, 4) : '');
const stack = (x, n, c, extra = 0) => rng(n).map(i => `<rect x="${x - 11}" y="${76 - i * 17}" width="22" height="17" fill="${i >= n - extra ? '#d62839' : c}" stroke="${K}" stroke-width="2.5"/>`).join('');
const S = '#dfe5ea', B = '#a9d2f5', G = '#bfe3b4';

module.exports = [
  { id: 'K.CC.1', title: ['Place Value within 10', 'القيمة المنزلية حتى 10'],
    learn: [['Count objects to 10', 'عدّ الأشياء حتى 10'], ['Find 1 more and 1 less', 'إيجاد العدد الأكثر بواحد والأقل بواحد'], ['Compare groups: more, fewer, the same', 'المقارنة بين المجموعات: أكثر، أقل، نفس العدد']],
    words: ['count', 'more', 'fewer', 'one-more'],
    act: ['Cups and spoons', 'أكواب وملاعق'], need: ['6 cups, 5 spoons', '6 أكواب، 5 ملاعق'], min: 5,
    steps: [
      ['Put 6 cups in a line. Ask: **“How many cups are there?”** There are 6 cups.', 'ضعوا 6 أكواب في صف. اسألوا: **«كم كوبًا لدينا؟»** لدينا 6 أكواب.', V(cups(0, 46), T(130, 96, 6, 30, 'red'))],
      ['Put 1 spoon in each of 4 cups. Ask: **“Are there more cups or more spoons?”** There are more cups.', 'ضعوا ملعقة واحدة في كل كوب من 4 أكواب. اسألوا: **«أيهما أكثر: الأكواب أم الملاعق؟»** الأكواب أكثر.', V(cups(4), eq(106, '6 &gt; 4'))],
      ['Put 1 more spoon in a cup. Ask: **“How many spoons are there now?”** There are 5 spoons.', 'ضعوا ملعقة أخرى في كوب فارغ. اسألوا: **«كم ملعقة لدينا الآن؟»** لدينا 5 ملاعق.', V(cups(5), T(130, 106, 5, 26, 'red'))]],
    ask: [['There are 6 cups and 5 spoons. Which are fewer? How do you know?', 'There are fewer spoons. One cup has no spoon.'], ['لدينا 6 أكواب و5 ملاعق. أيهما أقل؟ كيف نعرف؟', 'الملاعق أقل. بقي كوب واحد بلا ملعقة.']] },

  { id: 'K.CC.2', title: ['Place Value within 20', 'القيمة المنزلية حتى 20'],
    learn: [['Count to 20', 'العدّ حتى 20'], ['See 10 and some ones, like {14 = 10 + 4}', 'فهم العدد كعشرة وآحاد، مثل {14 = 10 + 4}'], ['Compare and order numbers to 20', 'مقارنة الأعداد وترتيبها حتى 20']],
    words: ['ten', 'ones', 'one-more', 'greater-than'],
    act: ['Ten dates and some more', '10 تمرات وأكثر'], need: ['15 dates', '15 تمرة'], min: 5,
    steps: [
      ['Count 14 dates. Put 10 of them in one group. Ask: **“How many dates are left?”** 4 dates. These are 4 ones.', 'عدّوا 14 تمرة. ضعوا 10 منها في مجموعة. اسألوا: **«كم تمرة بقيت؟»** بقيت 4 تمرات. هذه 4 آحاد.', V(things('date', 10, 22, 30), things('date', 4, 166, 30, 5, 'light'), T(70, 98, 10, 26), T(202, 98, 4, 26, 'red'))],
      ['Ask: **“What number is 1 ten and 4 ones?”** {10 + 4 = 14}, so it is 14.', 'اسألوا: **«ما العدد المكوّن من عشرة واحدة و4 آحاد؟»** {10 + 4 = 14}، إذن العدد هو 14.', V(things('date', 10, 22, 30), things('date', 4, 166, 30, 5, 'light'), eq(98, '10 + 4 = 14'))],
      ['Put 1 more date. Ask: **“How many dates now?”** 15 dates. 15 is 1 more than 14.', 'ضعوا تمرة أخرى. اسألوا: **«كم تمرة لدينا الآن؟»** لدينا 15 تمرة. 15 أكثر من 14 بواحد.', V(things('date', 10, 22, 30), things('date', 5, 166, 30, 4, 'light'), T(130, 98, 15, 28, 'red'))]],
    ask: [['Which is greater, 12 or 17? How do you know?', '17 is greater. Both numbers have 1 ten, but 17 has more ones.'], ['أيهما أكبر: 12 أم 17؟ كيف نعرف؟', '17 أكبر. في كل عدد منهما عشرة واحدة، لكن الآحاد في العدد 17 أكثر.']] },

  { id: 'K.NBT.1', title: ['Place Value within 50', 'القيمة المنزلية حتى 50'],
    learn: [['Count from 20 to 50', 'العدّ من 20 إلى 50'], ['Make groups of ten and count the ones', 'تكوين مجموعات من عشرة وعدّ الآحاد'], ['Break apart a number, like {34 = 30 + 4}', 'تجزئة العدد، مثل {34 = 30 + 4}']],
    words: ['tens', 'ones', 'in-all', 'break-apart'],
    act: ['Cups of ten', 'أكواب العشرات'], need: ['4 cups, 40 dry beans', '4 أكواب، 40 حبة فاصوليا جافة'], min: 10,
    steps: [
      ['Take 3 cups. Put 10 beans in each cup. Ask: **“How many beans in all?”** 3 tens make 30.', 'خذوا 3 أكواب. ضعوا 10 حبات في كل كوب. اسألوا: **«ما المجموع؟»** 3 عشرات تساوي 30.', V([60, 130, 200].map(x => cup10(x, 42)), eq(96, '30', 'red', 28))],
      ['Put 4 beans next to the cups. Ask: **“How many beans now?”** 3 tens and 4 ones make 34.', 'ضعوا 4 حبات بجانب الأكواب. اسألوا: **«كم حبة لدينا الآن؟»** 3 عشرات و4 آحاد تساوي 34.', V([32, 88, 144].map(x => cup10(x, 42)), things('bean', 4, 196, 30, 2, undefined, 30, 26), eq(96, '30 + 4 = 34'))],
      ['Put these beans in a new cup. Add 6 more beans. Ask: **“How many tens now?”** 4 tens make 40.', 'ضعوا هذه الحبات في كوب جديد. أضيفوا 6 حبات أخرى. اسألوا: **«كم عشرة لدينا الآن؟»** 4 عشرات تساوي 40.', V([40, 100, 160, 220].map(x => cup10(x, 42)), eq(96, '40', 'red', 28))]],
    ask: [['What number comes before 30? How do you know?', 'It is 29. We count back 1 from 30.'], ['ما العدد الذي يأتي قبل 30؟ كيف نعرف؟', 'العدد 29. نبدأ من 30 ونعود إلى الخلف عددًا واحدًا.']] },

  { id: 'K.OA.3', title: ['Multiplication and Division', 'الضرب والقسمة'],
    learn: [['Count in 10s: {10, 20, 30, 40}', 'العدّ بالعشرات: {10, 20, 30, 40}'], ['Make a double: two groups with the same number', 'تكوين الضعف: مجموعتان فيهما نفس العدد'], ['Say doubles, like {3 + 3 = 6}', 'معرفة ضعف العدد، مثل {3 + 3 = 6}']],
    words: ['groups-of-10', 'double', 'same-number', 'in-all'],
    act: ['Double the money', 'نضاعف النقود'], need: ['4 notes of 10 riyals, or 4 papers with 10 on them', '4 أوراق نقدية من فئة 10 ريالات، أو 4 أوراق مكتوب عليها 10'], min: 5,
    steps: [
      ['Put down 2 notes of 10 riyals. Count in 10s. Ask: **“How many riyals?”** 10, 20. There are 20 riyals.', 'ضعوا ورقتين من فئة 10 ريالات. عدّوا بالعشرات. اسألوا: **«كم ريالًا لدينا؟»** 10، 20. لدينا 20 ريالًا.', V(note(48, 22, 10), note(138, 22, 10), T(85, 92, 10, 24), T(175, 92, 20, 26, 'red'))],
      ['Your child puts down the same number of notes. Ask: **“What is double 2?”** Double 2 is 4.', 'يضع طفلكم نفس العدد من الأوراق. اسألوا: **«ما ضعف العدد 2؟»** ضعف العدد 2 هو 4.', V(note(18, 8, 10), note(18, 54, 10), note(168, 8, 10), note(168, 54, 10), T(130, 50, '+', 30), eq(106, '2 + 2 = 4'))],
      ['Count all the notes in 10s. Ask: **“How many riyals in all?”** 10, 20, 30, 40. There are 40 riyals.', 'عدّوا كل الأوراق بالعشرات. اسألوا: **«ما المجموع؟»** 10، 20، 30، 40. لدينا 40 ريالًا.', V([10, 20, 30, 40].map((n, i) => note(5 + 64 * i, 28, 10, 58) + T(34 + 64 * i, 90, n, 22, n === 40 ? 'red' : K)))]],
    ask: [['What is double 5? How do you know?', 'Double 5 is 10, because {5 + 5 = 10}.'], ['ما ضعف العدد 5؟ كيف نعرف؟', 'ضعف العدد 5 هو 10، لأن {5 + 5 = 10}.']] },

  { id: 'K.NBT.2', title: ['Place Value within 100', 'القيمة المنزلية حتى 100'],
    learn: [['Count from 50 to 100', 'العدّ من 50 إلى 100'], ['Know the tens to 100: {60, 70, 80, 90, 100}', 'معرفة العشرات حتى 100: {60, 70, 80, 90, 100}'], ['Find numbers on a number line to 100', 'إيجاد الأعداد على خط الأعداد حتى 100']],
    words: ['ten', 'after', 'before', 'number-line'],
    act: ['Page numbers', 'أرقام الصفحات'], need: ['a book with more than 80 pages', 'كتاب فيه أكثر من 80 صفحة'], min: 5,
    steps: [
      ['Open the book at page 60. Ask: **“How many tens are in 60?”** There are 6 tens.', 'افتحوا الكتاب على الصفحة 60. اسألوا: **«كم عشرة في العدد 60؟»** فيه 6 عشرات.', V(page(62, 60, 60), at(134, 18, 1.1, b10(0, 0, 0, 6, 0, 7)), T(173, 108, 6, 22, 'red'))],
      ['Turn the pages and count from 60 to 69. Ask: **“What number comes after 69?”** The number is 70.', 'اقلبوا الصفحات وعدّوا من 60 إلى 69. اسألوا: **«ما العدد الذي يأتي بعد 69؟»** العدد 70.', V(page(65, 60, 69), arrow(112, 60, 148, 60, 'ink'), page(195, 60, 70, 'red'))],
      ['Go to page 80. Ask: **“What number comes before 80?”** The number is 79.', 'اذهبوا إلى الصفحة 80. اسألوا: **«ما العدد الذي يأتي قبل 80؟»** العدد 79.', V(page(65, 60, 79, 'red'), arrow(148, 60, 112, 60, 'ink'), page(195, 60, 80))]],
    ask: [['Count in 10s. What comes after 90? How do you know?', 'It is 100, because 9 tens and 1 more ten make 10 tens.'], ['نعدّ بالعشرات. ما العدد الذي يأتي بعد 90؟ كيف نعرف؟', 'العدد 100، لأن 9 عشرات وعشرة أخرى تساوي 10 عشرات.']] },

  { id: 'K.MD.1', title: ['Length and Height', 'الطول والارتفاع'],
    learn: [['Sort things into groups', 'تصنيف الأشياء في مجموعات'], ['Count each group and find the total', 'عدّ كل مجموعة وإيجاد المجموع'], ['Compare lengths and heights', 'المقارنة بين الأطوال والارتفاعات']],
    words: ['sort', 'total', 'longer', 'shorter'],
    act: ['Sort the pencils', 'نصنّف الأقلام'], need: ['3 long pencils, 2 short pencils', '3 أقلام طويلة، وقلمان قصيران'], min: 5,
    steps: [
      ['Your child sorts the pencils into long and short. Ask: **“How many are in each group?”** 3 long pencils and 2 short pencils.', 'يصنّف طفلكم الأقلام إلى طويلة وقصيرة. اسألوا: **«كم قلمًا في كل مجموعة؟»** 3 أقلام طويلة وقلمان قصيران.', V([20, 46, 72].map(y => pencil(14, y, 120)), [33, 59].map(y => pencil(176, y, 64, 'blue')), T(74, 104, 3, 24, 'red'), T(208, 104, 2, 24, 'red'))],
      ['Count all the pencils. Ask: **“What is the total?”** The total is 5 pencils. {3 + 2 = 5}', 'عدّوا كل الأقلام. اسألوا: **«ما المجموع؟»** المجموع 5 أقلام. {3 + 2 = 5}', V([18, 43, 68].map(y => pencil(14, y, 120)), [30, 56].map(y => pencil(176, y, 64, 'blue')), eq(102, '3 + 2 = 5'))],
      ['Put a long pencil and a short pencil side by side. Start them at the same line. Ask: **“Which is longer?”** The long pencil.', 'ضعوا قلمًا طويلًا وقلمًا قصيرًا جنبًا إلى جنب، بحيث يبدآن من الخط نفسه. اسألوا: **«أيهما أطول؟»** القلم الطويل.', V(L(42, 12, 42, 108, 'ink', 3, '4 7'), pencil(42, 36, 150), pencil(42, 82, 80, 'blue'), L(208, 36, 216, 46, 'red', 5), L(216, 46, 234, 22, 'red', 5))]],
    ask: [['Which is taller, you or the door? How do you know?', 'The door is taller. We both stand on the floor, and the top of the door is higher.'], ['أيهما أطول: أنت أم الباب؟ كيف نعرف؟', 'الباب أطول. نقف على الأرض نفسها، لكن أعلى الباب أكثر ارتفاعًا.']] },

  { id: 'K.MD.2', title: ['Mass and Volume', 'الكتلة والحجم'],
    learn: [['Say which is heavier and which is lighter', 'تحديد الشيء الأثقل والشيء الأخف'], ['Say if a cup is full, half full or empty', 'وصف الكوب: ممتلئ أو نصف ممتلئ أو فارغ'], ['Find which one holds more', 'معرفة أي وعاء يتسع لكمية أكبر']],
    words: ['full', 'empty', 'heavier', 'half-full'],
    act: ['Water in two cups', 'الماء في كوبين'], need: ['2 plastic cups of the same size, water', 'كوبان من البلاستيك بنفس الحجم، ماء'], min: 5,
    steps: [
      ['Fill one cup with water. Leave the other cup empty. Ask: **“Which cup is full?”** The cup with water.', 'املؤوا كوبًا بالماء، واتركوا الكوب الآخر فارغًا. اسألوا: **«أي كوب ممتلئ؟»** الكوب الذي فيه الماء.', V(glass(75, 60, 1, 1.5), glass(185, 60, 0, 1.5), L(118, 58, 125, 67, 'red', 5), L(125, 67, 140, 44, 'red', 5))],
      ['Your child holds one cup in each hand. Ask: **“Which cup is heavier?”** The full cup is heavier.', 'يحمل طفلكم كوبًا في كل يد. اسألوا: **«أي كوب أثقل؟»** الكوب الممتلئ أثقل.', V(glass(75, 68, 1, 1.4), glass(185, 42, 0, 1.4), arrow(120, 46, 120, 92))],
      ['Pour water from the full cup into the empty cup until both cups have the same amount. Ask: **“Are the cups full?”** No, they are half full.', 'اسكبوا الماء من الكوب الممتلئ في الكوب الفارغ حتى تتساوى الكمية في الكوبين. اسألوا: **«هل الكوبان ممتلئان؟»** لا، كل كوب نصف ممتلئ.', V(glass(75, 60, .5, 1.5), glass(185, 60, .5, 1.5), T(130, 60, '=', 34, 'red'))]],
    ask: [['Which holds more water, a cup or a big pot? How can you check?', 'The pot holds more. We need many cups of water to fill it.'], ['أيهما يتسع لماء أكثر: الكوب أم القدر الكبير؟ كيف نتأكد؟', 'القدر يتسع لماء أكثر. نحتاج إلى أكواب كثيرة من الماء لملئه.']] },

  { id: 'K.G.3', title: ['Position and Direction', 'الموقع والاتجاه'],
    learn: [['Say where things are: left, right, above, below', 'وصف موقع الأشياء: يسار، يمين، فوق، تحت'], ['Move forward and backward, and turn', 'التحرّك إلى الأمام وإلى الخلف، والدوران'], ['Say the place in a line: first, second, last', 'تحديد الترتيب في الصف: الأول، الثاني، الأخير']],
    words: ['left', 'right', 'below', 'forward'],
    act: ['Where is it?', 'أين هو؟'], need: ['plate, spoon, cup, shoe, table', 'طبق وملعقة وكوب وحذاء وطاولة'], min: 5,
    steps: [
      ['Sit next to your child. Put a spoon left of the plate and a cup right of it. Ask: **“What is on the left?”** The spoon.', 'اجلسوا بجانب طفلكم. ضعوا ملعقة على يسار الطبق، وكوبًا على يمينه. اسألوا: **«ماذا يوجد على اليسار؟»** الملعقة.', V(spoon(45, 52, 1.2), plate(130, 56, 'green', 1.2), cup(215, 54, 'blue', 1.1), arrow(75, 104, 25, 104))],
      ['Put the cup on the table and a shoe below the table. Ask: **“What is below the table?”** The shoe.', 'ضعوا الكوب فوق الطاولة، وحذاءً تحت الطاولة. اسألوا: **«ماذا يوجد تحت الطاولة؟»** الحذاء.', V(cup(130, 25, 'blue', .85), table(45, 52, 170, 58), shoe(130, 97), arrow(178, 64, 178, 100))],
      ['Your child takes 3 steps forward, then 3 steps backward. Ask: **“Where are you now?”** Back at the start.', 'يمشي طفلكم 3 خطوات إلى الأمام، ثم 3 خطوات إلى الخلف. اسألوا: **«أين أنت الآن؟»** في مكان البداية.', V([0, 1, 2].map(i => arrow(45 + 60 * i, 38, 90 + 60 * i, 38, 'ink') + T(67 + 60 * i, 18, i + 1, 18) + arrow(95 + 60 * i, 84, 50 + 60 * i, 84) + T(72 + 60 * i, 105, 3 - i, 18, 'red')), dot(24, 61, 12, 'red'))]],
    ask: [['We make a half turn. Do we see the same wall? Why?', 'No. After a half turn, we look the opposite way.'], ['ندور نصف دورة. هل نرى الحائط نفسه؟ لماذا؟', 'لا. بعد نصف دورة ننظر إلى الجهة المقابلة.']] },

  { id: 'K.G.1', title: ['Shape', 'الأشكال'],
    learn: [['Name and sort solid shapes, like boxes, balls and cans', 'تسمية المجسمات وتصنيفها، مثل الصندوق والكرة والعلبة'], ['Count the sides and vertices of 2D shapes', 'عدّ أضلاع الأشكال ثنائية الأبعاد ورؤوسها'], ['Make patterns and larger shapes', 'تكوين أنماط وأشكال مركبة']],
    words: ['3d-shape', 'curved-surface', 'side', 'vertices'],
    act: ['Shapes in our home', 'أشكال في بيتنا'], need: ['a box, a can, 3 pencils, a door', 'صندوق وعلبة أسطوانية و3 أقلام وباب'], min: 10,
    steps: [
      ['Put a box on the floor and a can on its side. Push them. Ask: **“Which one rolls?”** The can. It has a curved surface.', 'ضعوا صندوقًا على الأرض، وعلبة على جانبها. ادفعوهما. اسألوا: **«أيهما يتدحرج؟»** العلبة، لأن لها سطحًا منحنيًا.', V(cuboid(22, 44, 62, 46, 20), `<g transform="rotate(90 168 68)">${can(168, 68, 'green', 46, 58)}</g>`, arrow(212, 68, 248, 68))],
      ['Look at a door. It is a rectangle. Ask: **“How many sides does it have?”** It has 4 sides.', 'انظروا إلى الباب. شكله مستطيل. اسألوا: **«كم ضلعًا له؟»** له 4 أضلاع.', V(box(106, 22, 48, 76, 'light', 0), dot(144, 62, 3.5, 'ink'), T(130, 10, 1, 18, 'red'), T(172, 60, 2, 18, 'red'), T(130, 110, 3, 18, 'red'), T(88, 60, 4, 18, 'red'))],
      ['Make a triangle with 3 pencils. Ask: **“How many vertices does it have?”** It has 3 vertices.', 'كوّنوا مثلثًا من 3 أقلام. اسألوا: **«كم رأسًا له؟»** له 3 رؤوس.', V([0, 120, 240].map(a => `<g transform="rotate(${a} 130 76)">${at(90, 98, .62, pencil(0, 0, 124))}</g>`), T(130, 13, 1, 18, 'red'), T(192, 100, 2, 18, 'red'), T(68, 100, 3, 18, 'red'))]],
    ask: [['Is a door a triangle? Why?', 'No. A triangle has 3 sides, and a door has 4 sides.'], ['هل شكل الباب مثلث؟ لماذا؟', 'لا. للمثلث 3 أضلاع، وللباب 4 أضلاع.']] },

  { id: 'K.OA.1', title: ['Addition and Subtraction within 10', 'الجمع والطرح حتى 10'],
    learn: [['Break a number into parts, like {7 = 4 + 3}', 'تجزئة العدد إلى أجزاء، مثل {7 = 4 + 3}'], ['Find pairs of numbers that make 10', 'إيجاد عددين مجموعهما 10'], ['Add and subtract within 10', 'الجمع والطرح حتى 10']],
    words: ['whole', 'part', 'take-away', 'left-remaining'],
    act: ['Dates under the cup', 'التمر تحت الكوب'], need: ['7 dates, a cup you cannot see through', '7 تمرات، كوب غير شفاف'], min: 5,
    steps: [
      ['Put 7 dates on the table. Ask: **“How many dates are there?”** 7 dates. This is the whole.', 'ضعوا 7 تمرات على الطاولة. اسألوا: **«كم تمرة لدينا؟»** لدينا 7 تمرات. هذا هو الكل.', V(things('date', 7, 46, 42, 7, undefined, 28), T(130, 92, 7, 28, 'red'))],
      ['Your child closes both eyes. Cover 3 dates with the cup. Ask: **“You see 4 dates. How many are hidden?”** 3 dates.', 'يغمض طفلكم عينيه. غطّوا 3 تمرات بالكوب. اسألوا: **«نرى 4 تمرات. كم تمرة تحت الكوب؟»** 3 تمرات.', V(things('date', 4, 30, 42, 7, undefined, 28), T(72, 92, 4, 28), cap(195, 60, 3))],
      ['Lift the cup. Take away 2 dates from the 7 dates. Ask: **“How many are left?”** 5 dates. {7 − 2 = 5}', 'ارفعوا الكوب. خذوا تمرتين من 7 تمرات. اسألوا: **«كم الباقي؟»** الباقي 5 تمرات. {7 − 2 = 5}', V(things('date', 7, 46, 42, 7, undefined, 28), X(186, 42), X(214, 42), eq(92, '7 − 2 = 5'))]],
    ask: [['We have 6 spoons. We need 10. How many more do we need? Why?', 'We need 4 more, because {6 + 4 = 10}.'], ['لدينا 6 ملاعق، ونحتاج إلى 10. كم ملعقة تنقصنا؟ لماذا؟', 'نحتاج إلى 4 ملاعق أخرى، لأن {6 + 4 = 10}.']] },

  { id: 'K.OA.2', title: ['Addition and Subtraction within 20', 'الجمع والطرح حتى 20'],
    learn: [['Add by counting on, like {7 + 3}', 'الجمع بالعدّ التصاعدي، مثل {7 + 3}'], ['Subtract by counting back, like {12 − 4}', 'الطرح بالعدّ التنازلي، مثل {12 − 4}'], ['Find the difference and the missing number', 'إيجاد الفرق والعدد المفقود']],
    words: ['number-line', 'count-on', 'count-back', 'difference'],
    act: ['Jump on a number line', 'نقفز على خط الأعداد'], need: ['paper, pencil, 2 beans', 'ورقة وقلم رصاص وحبتا فاصوليا'], min: 10,
    steps: [
      ['Draw a number line from 0 to 12. Put a bean on 7. Count on 3 jumps. Ask: **“Where is it now?”** On 10.', 'ارسموا خط أعداد من 0 إلى 12. ضعوا حبة على 7، ثم اقفزوا بها 3 قفزات إلى الأمام. اسألوا: **«أين هي الآن؟»** على 10.', V(nl(0, 12, 1, [[7, 8], [8, 9], [9, 10]], [10], 66), things('bean', 1, 149, 64), eq(107, '7 + 3 = 10', 'red', 20))],
      ['Put the bean on 12. Count back 4 jumps. Ask: **“Where is it now?”** On 8, because {12 − 4 = 8}.', 'ضعوا الحبة على 12، ثم اقفزوا بها 4 قفزات إلى الخلف. اسألوا: **«أين هي الآن؟»** على 8، لأن {12 − 4 = 8}.', V(nl(0, 12, 1, [[12, 11], [11, 10], [10, 9], [9, 8]], [8], 66), things('bean', 1, 244, 64), eq(107, '12 − 4 = 8', 'red', 20))],
      ['Put one bean on 9 and one bean on 12. Ask: **“What is the difference?”** 3 jumps, so the difference is 3.', 'ضعوا حبة على 9 وحبة على 12. اسألوا: **«ما الفرق بين العددين؟»** بينهما 3 قفزات، إذن الفرق 3.', V(nl(0, 12, 1, [[9, 10], [10, 11], [11, 12]], [], 66), things('bean', 1, 187, 64), things('bean', 1, 244, 64), eq(107, '12 − 9 = 3', 'red', 20))]],
    ask: [['What is the missing number? {5 + ? = 9} How do you know?', 'The missing number is 4. Count on 4 from 5: {6, 7, 8, 9}.'], ['ما العدد المفقود؟ {5 + ? = 9} كيف نعرف؟', 'العدد المفقود هو 4. نبدأ من 5 ونعدّ 4 أعداد: {6, 7, 8, 9}.']] },

  { id: 'G1.NBT.1', title: ['Place Value', 'القيمة المنزلية'],
    learn: [['Find the tens and ones, like {47 = 40 + 7}', 'معرفة العشرات والآحاد، مثل {47 = 40 + 7}'], ['Compare and order numbers to 100', 'مقارنة الأعداد وترتيبها حتى 100'], ['Count in 2s, 5s and 10s', 'العدّ القفزي بالأعداد 2 و5 و10']],
    words: ['digit', 'tens', 'ones', 'greater-than'],
    act: ['Make two numbers', 'نكوّن عددين'], need: ['2 small papers, pencil', 'ورقتان صغيرتان، قلم رصاص'], min: 5,
    steps: [
      ['Write 4 on one paper and 7 on the other. Make 47. Ask: **“How many tens and ones?”** 4 tens and 7 ones.', 'اكتبوا 4 على ورقة و7 على الورقة الأخرى. كوّنوا العدد 47. اسألوا: **«كم عشرة؟ وكم واحدًا؟»** 4 عشرات و7 آحاد.', V(card(45, 58, 4, 44, 62), card(93, 58, 7, 44, 62), at(142, 14, 1.1, b10(0, 0, 0, 4, 7, 7)), T(163, 108, 4, 20, 'red'), T(204, 108, 7, 20, 'red'))],
      ['Your child changes the order of the digits. Ask: **“What number is it now?”** It is 74, with 7 tens and 4 ones.', 'يغيّر طفلكم ترتيب الرقمين. اسألوا: **«ما العدد الآن؟»** العدد 74، وفيه 7 عشرات و4 آحاد.', V(card(45, 58, 7, 44, 62), card(93, 58, 4, 44, 62), at(136, 14, 1.1, b10(0, 0, 0, 7, 4, 7)), T(179, 108, 7, 20, 'red'), T(238, 108, 4, 20, 'red'))],
      ['Write both numbers. Ask: **“Which is greater, 47 or 74?”** 74 is greater, because it has more tens.', 'اكتبوا العددين. اسألوا: **«أيهما أكبر: 47 أم 74؟»** 74 أكبر، لأن فيه عشرات أكثر.', V(eq(60, '74 &gt; 47', 'red', 44))]],
    ask: [['We count 5, 10, 15 and so on. What number comes after 35? How do you know?', '40, because {35 + 5 = 40}.'], ['نعدّ 5، 10، 15، وهكذا. ما العدد الذي يأتي بعد 35؟ كيف نعرف؟', '40، لأن {35 + 5 = 40}.']] },

  { id: 'G1.OA.1', title: ['Addition and Subtraction', 'الجمع والطرح'],
    learn: [['Add past 10, like {9 + 4}', 'الجمع مع تجاوز العشرة، مثل {9 + 4}'], ['Subtract, like {13 − 4}', 'الطرح، مثل {13 − 4}'], ['Add and subtract tens, like {30 + 40 = 70}', 'جمع العشرات وطرحها، مثل {30 + 40 = 70}'], ['Solve word problems', 'حلّ المسائل الكلامية']],
    words: ['make-10', 'total', 'take-away', 'left-remaining'],
    act: ['Fill the ten frame', 'نملأ إطار العشرة'], need: ['paper, pencil, 13 beans', 'ورقة وقلم رصاص و13 حبة فاصوليا'], min: 10,
    steps: [
      ['Draw 10 boxes, 2 rows of 5. Put 9 beans in. Ask: **“How many boxes are empty?”** 1 box is empty.', 'ارسموا 10 مربعات في صفين، في كل صف 5. ضعوا فيها 9 حبات. اسألوا: **«كم مربعًا بقي فارغًا؟»** مربع واحد.', V(ten(70, 18, 9), `<rect x="166" y="42" width="24" height="24" fill="none" stroke="#d62839" stroke-width="4.5"/>`, T(130, 94, '9', 24), arrow(214, 88, 194, 71))],
      ['Put 4 more beans. First fill the empty box. Ask: **“What is the total?”** {10 + 3 = 13}, so {9 + 4 = 13}.', 'أضيفوا 4 حبات. املؤوا المربع الفارغ أولًا. اسألوا: **«ما المجموع؟»** {10 + 3 = 13}، إذن {9 + 4 = 13}.', V(ten(24, 12, 9, 'gold', 1), rng(3).map(i => dot(176 + 26 * i, 36, 8, 'light')), eq(76, '10 + 3 = 13', 'ink', 20), eq(103, '9 + 4 = 13'))],
      ['Take away 4 beans. Ask: **“How many are left?”** 9 beans are left. {13 − 4 = 9}', 'أبعدوا 4 حبات. اسألوا: **«كم الباقي؟»** الباقي 9 حبات. {13 − 4 = 9}', V(ten(24, 12, 9, 'gold', 1), rng(3).map(i => dot(176 + 26 * i, 36, 8, 'light') + X(176 + 26 * i, 36, 10)), X(132, 48, 10), eq(92, '13 − 4 = 9'))]],
    ask: [['You have 12 dates. I have 9 dates. How many more do you have? How do you know?', '3 more dates, because {12 − 9 = 3}.'], ['لديك 12 تمرة، ولديّ 9 تمرات. بكم تمرة تزيد تمراتك على تمراتي؟ كيف نعرف؟', '3 تمرات، لأن {12 − 9 = 3}.']] },

  { id: 'G1.G.1', title: ['Shape', 'الأشكال'],
    learn: [['Count the sides and vertices of 2D shapes', 'عدّ أضلاع الأشكال ثنائية الأبعاد ورؤوسها'], ['Count the faces, edges and vertices of solid shapes', 'عدّ أوجه المجسمات وأحرفها ورؤوسها'], ['Put shapes together and make patterns', 'تركيب الأشكال وتكوين الأنماط']],
    words: ['3d-shape', 'face', 'edge', 'vertices'],
    act: ['Look at a box', 'نكتشف الصندوق'], need: ['a closed box, pencil', 'صندوق مغلق، قلم رصاص'], min: 5,
    steps: [
      ['Your child writes a number on each face of the box: 1, 2, 3 and so on. Ask: **“How many faces?”** 6 faces.', 'يكتب طفلكم رقمًا على كل وجه من الصندوق: 1، 2، 3 وهكذا. اسألوا: **«كم وجهًا للصندوق؟»** 6 أوجه.', V(cuboid(18, 46, 62, 56, 28), T(49, 75, 1, 24, 'red'), T(63, 32, 2, 20, 'red'), T(94, 60, 3, 20, 'red'), cuboid(148, 46, 62, 56, 28), T(179, 75, 4, 24, 'red'), T(193, 32, 5, 20, 'red'), T(224, 60, 6, 20, 'red'))],
      ['Two faces meet at an edge. Your child touches each edge. Ask: **“How many edges?”** 12 edges.', 'الحرف هو مكان التقاء وجهين. يلمس طفلكم كل حرف بإصبعه. اسألوا: **«كم حرفًا للصندوق؟»** 12 حرفًا.', V(wire(1, 0), T(228, 62, 12, 30, 'red'))],
      ['Edges meet at a vertex. Your child touches each vertex. Ask: **“How many vertices?”** 8 vertices.', 'تلتقي الأحرف عند الرأس. يلمس طفلكم كل رأس بإصبعه. اسألوا: **«كم رأسًا للصندوق؟»** 8 رؤوس.', V(wire(0, 1), T(228, 62, 8, 32, 'red'))]],
    ask: [['Does a ball have edges? Why?', 'No. A ball has no flat faces. It has only a curved surface.'], ['هل للكرة أحرف؟ لماذا؟', 'لا. ليس للكرة أوجه مسطحة. لها سطح منحنٍ فقط.']] },

  { id: 'G1.G.2', title: ['Fractions', 'الكسور'],
    learn: [['Know equal parts and unequal parts', 'التمييز بين الأجزاء المتساوية وغير المتساوية'], ['Find one half and one fourth', 'إيجاد النصف والربع'], ['Know three fourths', 'معرفة ثلاثة أرباع']],
    words: ['equal-parts', 'half', 'fourth', 'three-fourths'],
    act: ['Fold and color a paper', 'نطوي ورقة ونلوّنها'], need: ['a sheet of paper, a colored pencil', 'ورقة، قلم تلوين'], min: 5,
    steps: [
      ['Fold the paper into 2 equal parts. Open it. Ask: **“What is each part called?”** Each part is one half.', 'اطووا الورقة إلى جزأين متساويين ثم افتحوها. اسألوا: **«ماذا نسمّي كل جزء؟»** كل جزء هو نصف.', V(box(60, 12, 140, 96, 'white', 0), L(130, 12, 130, 108, 'ink', 3, '6 8'), T(95, 60, 'half', 20, 'red'), T(165, 60, 'half', 20, 'red'))],
      ['Fold it on the line, then fold again the other way. Open it. Ask: **“How many equal parts?”** 4. Each part is one fourth.', 'اطووها على الخط، ثم اطووها مرة أخرى بالعرض وافتحوها. اسألوا: **«كم جزءًا متساويًا لدينا؟»** 4 أجزاء. كل جزء هو ربع.', V(box(60, 12, 140, 96, 'white', 0), L(130, 12, 130, 108, 'ink', 3, '6 8'), L(60, 60, 200, 60, 'ink', 3, '6 8'), [[95, 36], [165, 36], [95, 84], [165, 84]].map(([x, y], i) => T(x, y, i + 1, 24, 'red')))],
      ['Your child colors 3 parts. Ask: **“How much of the paper is colored?”** Three fourths.', 'يلوّن طفلكم 3 أجزاء. اسألوا: **«ما الجزء الملوّن من الورقة؟»** ثلاثة أرباع.', V(box(20, 12, 140, 96, 'white', 0), [[20, 12], [90, 12], [20, 60]].map(([x, y]) => box(x, y, 70, 48, 'gold', 0)), box(90, 60, 70, 48, 'white', 0), T(212, 38, 3, 32, 'red'), L(196, 60, 228, 60, 'red', 4), T(212, 84, 4, 32, 'red'))]],
    ask: [['We have 8 dates. What is half of 8? How do you know?', 'Half of 8 is 4, because {4 + 4 = 8}. The 2 groups are equal.'], ['لدينا 8 تمرات. ما نصف العدد 8؟ كيف نعرف؟', 'نصف العدد 8 هو 4، لأن {4 + 4 = 8}. المجموعتان متساويتان.']] },

  { id: 'G1.MD.2', title: ['Length and Height', 'الطول والارتفاع'],
    learn: [['Measure length with equal small things', 'قياس الطول بأشياء صغيرة متساوية'], ['Measure with no gaps', 'القياس بدون فراغات'], ['Compare and order lengths and heights', 'مقارنة الأطوال والارتفاعات وترتيبها']],
    words: ['length', 'unit', 'no-gaps', 'longer'],
    act: ['Measure with spoons', 'نقيس بالملاعق'], need: ['equal spoons, a table, a box', 'ملاعق متساوية في الطول، طاولة، صندوق'], min: 10,
    steps: [
      ['Put spoons in a line along the table, with no gaps. Ask: **“How many spoons long is the table?”** In the picture, 6 spoons.', 'ضعوا الملاعق في خط على طول الطاولة، بدون فراغات. اسألوا: **«كم ملعقة طول الطاولة؟»** في الصورة: 6 ملاعق.', V(T(130, 18, 6, 28, 'red'), lie(22, 45, 6), table(22, 60, 216, 50))],
      ['Measure the box in the same way. Ask: **“How many spoons long is the box?”** In the picture, 3 spoons.', 'قيسوا الصندوق بنفس الطريقة. اسألوا: **«كم ملعقة طول الصندوق؟»** في الصورة: 3 ملاعق.', V(T(130, 16, 3, 28, 'red'), lie(76, 42, 3), box(76, 54, 108, 54, 'gold', 2), L(130, 56, 130, 72, 'ink', 3))],
      ['Ask: **“How many spoons longer is the table?”** In the picture, 3 spoons longer. {6 − 3 = 3}', 'اسألوا: **«بكم ملعقة الطاولة أطول من الصندوق؟»** في الصورة: 3 ملاعق. {6 − 3 = 3}', V(lie(22, 20, 6), lie(22, 56, 3), L(130, 8, 130, 68, 'red', 3, '4 7'), `<path d="M134 40v7h102v-7" fill="none" stroke="#d62839" stroke-width="3"/>`, eq(98, '6 − 3 = 3'))]],
    ask: [['Why must there be no gaps between the spoons?', 'If there are gaps, we do not measure all of the length.'], ['لماذا نضع الملاعق بدون فراغات؟', 'إذا تركنا فراغات، فلن نقيس الطول كله.']] },

  { id: 'G1.MD.4', title: ['Time', 'الوقت'],
    learn: [['Read o’clock and half past', 'قراءة الساعة الكاملة ونصف الساعة'], ['There are 60 minutes in 1 hour', 'في الساعة الواحدة 60 دقيقة'], ['There are 24 hours in 1 day', 'في اليوم الواحد 24 ساعة']],
    words: ['hour-hand', 'minute-hand', 'o-clock', 'half-past'],
    act: ['Make a clock', 'نصنع ساعة'], need: ['paper, a short pencil, a long pencil', 'ورقة، قلم قصير، قلم طويل'], min: 10,
    steps: [
      ['Draw a clock face with the numbers 1 to 12. Point the short pencil to 3 and the long pencil to 12. Ask: **“What time is it?”** 3 o’clock.', 'ارسموا ساعة عليها الأعداد من 1 إلى 12. وجّهوا القلم القصير إلى 3 والقلم الطويل إلى 12. اسألوا: **«كم الساعة؟»** الساعة 3 تمامًا.', V(clock(75, 60, 55, 3, 0), T(192, 60, '3:00', 34, 'red'))],
      ['Move the long pencil to 6. Move the short pencil halfway between 3 and 4. Ask: **“What time is it now?”** Half past 3.', 'حرّكوا القلم الطويل إلى 6، والقلم القصير إلى المنتصف بين 3 و4. اسألوا: **«كم الساعة الآن؟»** الساعة 3 والنصف.', V(clock(75, 60, 55, 3, 30), T(192, 60, '3:30', 34, 'red'))],
      ['Ask: **“How many minutes are there from 3 o’clock to half past 3?”** 30 minutes. This is half an hour.', 'اسألوا: **«كم دقيقة من الساعة 3 تمامًا إلى الساعة 3 والنصف؟»** 30 دقيقة، أي نصف ساعة.', V(clock(48, 52, 42, 3, 0), arrow(102, 52, 156, 52), clock(212, 52, 42, 3, 30), T(130, 104, 30, 26, 'red'))]],
    ask: [['It is half past 7. Where is the minute hand? Why?', 'It points to 6. It has moved halfway around the clock.'], ['الساعة 7 والنصف. أين عقرب الدقائق؟ لماذا؟', 'يشير عقرب الدقائق إلى 6، لأنه دار نصف دورة.']] },

  { id: 'G1.MD.5', title: ['Statistics', 'الإحصاء'],
    learn: [['Make a tally chart', 'عمل جدول الإشارات'], ['Read tables and block diagrams', 'قراءة الجداول ومخطط المكعبات'], ['Draw and read picture graphs', 'رسم التمثيل بالصور وقراءته']],
    words: ['tally-chart', 'block-diagram', 'more-fewer', 'total'],
    act: ['Count things in the kitchen', 'نعدّ أشياء في المطبخ'], need: ['5 spoons, 3 cups, 4 plates, paper, pencil', '5 ملاعق، 3 أكواب، 4 أطباق، ورقة، قلم رصاص'], min: 10,
    steps: [
      ['Draw 1 tally mark for each spoon, cup and plate. Ask: **“How many tally marks are there for spoons?”** 5.', 'ارسموا إشارة واحدة لكل ملعقة وكل كوب وكل طبق. اسألوا: **«كم إشارة للملاعق؟»** 5 إشارات.', V(spoon(62, 21, .55), cup(62, 60, 'blue', .6), plate(62, 99, 'green', .6), L(30, 40, 230, 40, 'grey', 3), L(30, 80, 230, 80, 'grey', 3), L(95, 6, 95, 114, 'grey', 3), tally(120, 21, 5, 'red'), tally(120, 60, 3), tally(120, 99, 4), T(205, 21, 5, 24, 'red'))],
      ['Color 1 block for each thing. Ask: **“Which column is the tallest?”** The spoons, with 5 blocks.', 'لوّنوا مربعًا واحدًا لكل شيء. اسألوا: **«أي عمود هو الأطول؟»** عمود الملاعق، وفيه 5 مربعات.', V(L(45, 93, 215, 93, 'ink', 3), stack(75, 5, '#d62839'), stack(130, 3, B), stack(185, 4, G), at(75, 107, .32, spoon(0, 0)), at(130, 107, .4, cup(0, 0)), at(185, 107, .42, plate(0, 0)))],
      ['Look at the spoons and cups. Ask: **“How many more spoons than cups?”** {5 − 3 = 2}, so there are 2 more spoons.', 'انظروا إلى الملاعق والأكواب. اسألوا: **«كم يزيد عدد الملاعق على عدد الأكواب؟»** {5 − 3 = 2}، إذن الفرق ملعقتان.', V(L(20, 93, 130, 93, 'ink', 3), stack(48, 5, S, 2), stack(102, 3, B), at(48, 107, .32, spoon(0, 0)), at(102, 107, .4, cup(0, 0)), T(194, 54, '5 − 3 = 2', 24, 'red'))]],
    ask: [['How many things do we have in total? How do you know?', '12 things, because {5 + 3 + 4 = 12}.'], ['ما مجموع الأشياء كلها؟ كيف نعرف؟', '12 شيئًا، لأن {5 + 3 + 4 = 12}.']] }
];
