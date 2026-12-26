// Family pages: Grade 2 and Grade 3 units (G3.NF.1 is in _sample.js / its own file).
const { V, T, eq, L, box, dot, FR, grid, things, cup, spoon, plate, dish, book, pencil, ruler, clock, digital, note, coin, tag, card, cards, nl, bm, colsum, table, arrow, right, at, rng } = require('../draw.js');
const K = '#1d2a3a';
const ink = s => `<tspan fill="${K}">${s}</tspan>`;
const sock = (x, y, c = '#a9d2f5') => `<path d="M${x - 8} ${y - 14}h13v15l9 7q3 8 -6 8l-16 -9z" fill="${c}" stroke="${K}" stroke-width="3" stroke-linejoin="round"/>`;
const socks = (n, x, y, per, c) => rng(n).map(i => sock(x + i % per * 29, y + Math.floor(i / per) * 35, c));
const tally = (x, y, n) => rng(n).map(i => i % 5 === 4 ? L(x + Math.floor(i / 5) * 56 - 6, y + 11, x + Math.floor(i / 5) * 56 + 36, y - 11, K, 3.5) : L(x + Math.floor(i / 5) * 56 + i % 5 * 10, y - 13, x + Math.floor(i / 5) * 56 + i % 5 * 10, y + 13, K, 3.5));
const cells = (list, x, y, z, c = '#ffd66b') => list.map(([r, k]) => `<rect x="${x + k * z}" y="${y + r * z}" width="${z}" height="${z}" fill="${c}" stroke="${K}" stroke-width="2.5"/>`);
const col = (x, n, c, z = 13, over = 99) => rng(n).map(i => `<rect x="${x}" y="${88 - (i + 1) * z}" width="28" height="${z}" fill="${i < over ? c : '#fff'}" stroke="${i < over ? K : '#d62839'}" stroke-width="2.5"/>`);
const face = (x, y, r) => [dot(x, y, r, 'white'), rng(12).map(i => { const a = (i + 1) * Math.PI / 6; return T(+(x + r * .78 * Math.sin(a)).toFixed(1), +(y - r * .78 * Math.cos(a)).toFixed(1), i + 1, r * .23); }), dot(x, y, 2, K)];
const DR = 'M0 -17C5 -7 12 -1 12 6A12 12 0 0 1 -12 6C-12 -1 -5 -7 0 -17Z', HD = 'M0 -17C-5 -7 -12 -1 -12 6A12 12 0 0 0 0 18Z';
const drop = (x, y, half) => `<path transform="translate(${x} ${y})" d="${half ? HD : DR}" fill="#a9d2f5" stroke="${K}" stroke-width="3" stroke-linejoin="round"/>`;
const rod = (x1, y1, x2, y2, s = 1) => { const n = Math.hypot(x2 - x1, y2 - y1), a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI; return `<g transform="translate(${x1} ${y1}) rotate(${a.toFixed(1)})"><path d="M${20 * s} 0H${(n - 4).toFixed(1)}" stroke="${K}" stroke-width="5" stroke-linecap="round"/><ellipse cx="${13 * s}" cy="0" rx="${10 * s}" ry="${7 * s}" fill="#dfe5ea" stroke="${K}" stroke-width="3"/></g>`; };
const tick = (x, y) => `<path d="M${x - 16} ${y}l12 14l22 -30" fill="none" stroke="#d62839" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`;
const sheet = (x, y, n, per, w = 56, h = 46) => [box(x, y, w, h), at(x + w / 2, y + h / 2, .72, things('bean', n, -(per - 1) * 11.5, -13, per, undefined, 23, 26))];
const TL = (...jumps) => { const X = [22, 142, 238], N = ['4:35', '5:00', '5:20']; return [L(10, 74, 250, 74, 'ink', 3.5), X.map((x, i) => L(x, 67, x, 81, 'ink', 3) + T(x, 97, N[i], 16)), jumps.map(([i, t]) => { const u = X[i], v = X[i + 1]; return `<path d="M${u} 66Q${(u + v) / 2} 14 ${v - 2} 63" fill="none" stroke="#d62839" stroke-width="3.5"/>` + T((u + v) / 2, 22, t, 19, 'red'); })]; };
module.exports = [
  { id: 'G2.NBT.1', title: ['Place Value', 'القيمة المنزلية'],
    learn: [['Read and write numbers to 1,000', 'قراءة الأعداد حتى 1,000 وكتابتها'], ['Break numbers into hundreds, tens and ones, like {352 = 300 + 50 + 2}', 'تجزئة الأعداد إلى مئات وعشرات وآحاد، مثل {352 = 300 + 50 + 2}'], ['Compare numbers and put them in order', 'المقارنة بين الأعداد وترتيبها']],
    words: ['digit', 'hundreds', 'tens', 'ones'],
    act: ['Make a number', 'نكوّن عددًا'], need: ['3 small pieces of paper, a pencil', '3 أوراق صغيرة وقلم رصاص'], min: 5,
    steps: [
      ['Write the digits 3, 5 and 2 on the papers. Make 352. Ask: **“What is the value of the 5?”** 5 tens, or 50.', 'اكتبوا الأرقام 3 و5 و2 على الأوراق. كوّنوا العدد 352. اسألوا: **«ما قيمة الرقم 5؟»** قيمته 5 عشرات، أي 50.', V(cards([3, 5, 2], 38), T(130, 96, ink('300 + ') + '50' + ink(' + 2'), 24, 'red'))],
      ['Move the papers. Ask: **“What is the greatest number we can make?”** It is 532, with 5 hundreds.', 'غيّروا ترتيب الأوراق. اسألوا: **«ما أكبر عدد يمكن أن نكوّنه؟»** العدد 532، وفيه 5 مئات.', V(cards([5, 3, 2], 38), eq(96, '532'))],
      ['Move the papers again. Ask: **“What is the smallest number we can make?”** It is 235, with only 2 hundreds.', 'غيّروا ترتيب الأوراق مرة أخرى. اسألوا: **«ما أصغر عدد يمكن أن نكوّنه؟»** العدد 235، وفيه مئتان فقط.', V(cards([2, 3, 5], 38), eq(96, '235'))]],
    ask: [['Which is greater, 352 or 325? Why?', '352 is greater. The hundreds are the same, but 5 tens are more than 2 tens.'], ['أيهما أكبر: 352 أم 325؟ لماذا؟', '352 أكبر. المئات متساوية، لكن 5 عشرات أكثر من عشرتين.']] },

  { id: 'G2.NBT.2', title: ['Addition and Subtraction', 'الجمع والطرح'],
    learn: [['Add and subtract ones, tens and hundreds', 'جمع الآحاد والعشرات والمئات وطرحها'], ['Add 2-digit numbers, like {28 + 15}', 'جمع أعداد من رقمين، مثل {28 + 15}'], ['Subtract 2-digit numbers, like {43 − 15}', 'طرح أعداد من رقمين، مثل {43 − 15}']],
    words: ['tens', 'ones', 'exchange', 'total'],
    act: ['Add with cups of 10', 'نجمع بأكواب العشرات'], need: ['43 beans, or any small things, and 4 cups', '43 حبة فاصوليا، أو أي أشياء صغيرة، و4 أكواب'], min: 10,
    steps: [
      ['Make 28: 2 cups with 10 beans in each, and 8 beans. Make 15: 1 cup with 10 beans, and 5 beans.', 'كوّنوا العدد 28: كوبان في كل منهما 10 حبات، و8 حبات. كوّنوا العدد 15: كوب فيه 10 حبات، و5 حبات.', V([24, 62].map(x => cup(x, 36, 'blue', .75) + T(x, 36, 10, 15)), things('bean', 8, 92, 24, 4, undefined, 19, 22), cup(186, 36, 'gold', .75), T(186, 36, 10, 15), things('bean', 5, 213, 24, 2, undefined, 20, 19), T(78, 98, 28, 26), T(210, 98, 15, 26))],
      ['Put the 8 beans and the 5 beans together. There are 13. Exchange: put 10 of them in the empty cup. 3 are left.', 'ضعوا 8 حبات و5 حبات معًا. لدينا 13 حبة. إعادة التجميع: ضعوا 10 حبات في الكوب الفارغ. تبقى 3 حبات.', V(things('bean', 13, 18, 22, 5, undefined, 21, 20), arrow(122, 42, 150, 42), cup(182, 42, 'green'), T(182, 42, 10, 18), things('bean', 3, 226, 22, 1, undefined, 20, 20), eq(100, '13 = 10 + 3'))],
      ['Ask: **“How many beans are there in total?”** 4 tens and 3 ones make 43.', 'اسألوا: **«ما مجموع الحبات؟»** 4 عشرات و3 آحاد تساوي 43.', V([36, 80, 124, 168].map((x, i) => cup(x, 36, ['blue', 'blue', 'gold', 'green'][i], .85) + T(x, 36, 10, 16)), things('bean', 3, 212, 36, 3, undefined, 18), eq(96, '28 + 15 = 43'))]],
    ask: [['What is {43 − 15}? How can we check?', '28, because {28 + 15 = 43}.'], ['ما ناتج {43 − 15}؟ كيف نتأكد؟', 'الناتج 28، لأن {28 + 15 = 43}.']] },

  { id: 'G2.MD.1', title: ['Length', 'الطول'],
    learn: [['Measure in meters, centimeters and millimeters', 'القياس بالمتر والسنتيمتر والمليمتر'], ['Compare, add and subtract lengths', 'المقارنة بين الأطوال وجمعها وطرحها'], ['Show measurements on a line plot', 'عرض القياسات في التمثيل بالنقاط']],
    words: ['length', 'centimeter', 'difference', 'total'],
    act: ['Measure paper strips', 'نقيس شرائط الورق'], need: ['paper, pencil, ruler; a parent cuts the paper', 'ورق وقلم رصاص ومسطرة؛ أحد الوالدين يقص الورق'], min: 10,
    steps: [
      ['Make two paper strips: 12 cm and 8 cm long. Start at 0 on the ruler.', 'اصنعوا شريطين من الورق: طول الأول 12 سنتيمترًا، وطول الثاني 8 سنتيمترات. ابدؤوا القياس من 0.', V(box(16, 8, 228, 24, 'gold', 0), T(130, 21, '12 cm', 15), box(16, 38, 152, 24, 'blue', 0), T(92, 51, '8 cm', 15), ruler(16, 74, 12, 19))],
      ['Put one strip under the other. Ask: **“How much longer is the first strip?”** The difference is 4 cm.', 'ضعوا الشريطين أحدهما تحت الآخر. اسألوا: **«بكم يزيد الأول على الثاني؟»** الفرق 4 سنتيمترات.', V(box(16, 14, 228, 26, 'gold', 0), T(130, 28, '12 cm', 16), box(16, 46, 152, 26, 'blue', 0), T(92, 60, '8 cm', 16), arrow(206, 59, 174, 59), arrow(206, 59, 242, 59), T(207, 76, '4 cm', 16, 'red'), eq(101, '12 − 8 = 4'))],
      ['Put the strips end to end. Ask: **“What is the total length?”** The total is 20 cm.', 'ضعوا الشريطين في خط واحد، أحدهما بعد الآخر. اسألوا: **«ما الطول الكلي؟»** المجموع 20 سنتيمترًا.', V(box(16, 36, 137, 28, 'gold', 0), T(84, 51, '12 cm', 16), box(153, 36, 91, 28, 'blue', 0), T(198, 51, '8 cm', 16), arrow(130, 20, 18, 20), arrow(130, 20, 242, 20), eq(94, '12 + 8 = 20'))]],
    ask: [['Do we measure a door in meters or millimeters? Why?', 'In meters. A door is long, and millimeters are very small.'], ['هل نقيس طول الباب بالمتر أم بالمليمتر؟ لماذا؟', 'بالمتر. الباب طويل، والمليمتر وحدة صغيرة جدًا.']] },

  { id: 'G2.MD.3', title: ['Money', 'النقود'],
    learn: [['Count riyals and dirhams', 'عدّ الريالات والدراهم'], ['Convert: 1 riyal is 100 dirhams', 'التحويل: الريال الواحد يساوي 100 درهم'], ['Add money and find change', 'جمع النقود وحساب الباقي']],
    words: ['dirham', 'riyal', 'total', 'change'],
    act: ['Make 1 riyal', 'نكوّن ريالًا واحدًا'], need: ['2 coins of 50 dirhams, 2 coins of 25 dirhams, a 5 riyal note (or draw them on paper)', 'قطعتان من فئة 50 درهمًا، وقطعتان من فئة 25 درهمًا، وورقة من فئة 5 ريالات (أو ارسموها على ورق)'], min: 5,
    steps: [
      ['Put down 2 coins of 50 dirhams. Ask: **“What is the total?”** 100 dirhams. This is the same as 1 riyal.', 'ضعوا قطعتين من فئة 50 درهمًا. اسألوا: **«ما المجموع؟»** المجموع 100 درهم، وهذا يساوي ريالًا واحدًا.', V(at(130, 38, 1.35, coin(-26, 0, 50), coin(26, 0, 50)), eq(98, '50 + 50 = 100'))],
      ['Put down one 50 and two 25s. Ask: **“Is this 1 riyal too?”** Yes. {50 + 25 + 25 = 100}', 'ضعوا قطعة من فئة 50 وقطعتين من فئة 25. اسألوا: **«هل هذا أيضًا ريال واحد؟»** نعم. {50 + 25 + 25 = 100}', V(at(130, 38, 1.35, coin(-50, 0, 50), coin(0, 0, 25), coin(50, 0, 25)), eq(98, '50 + 25 + 25 = 100', 'red', 22))],
      ['A pen costs 3 riyals and 50 dirhams. Your child pays 5 riyals. Ask: **“What is the change?”** 1 riyal and 50 dirhams.', 'سعر القلم 3 ريالات و50 درهمًا. يدفع طفلكم 5 ريالات. اسألوا: **«كم الباقي؟»** الباقي ريال واحد و50 درهمًا.', V(pencil(14, 24, 104), tag(66, 56, 'QR 3, 50 dh', 108), note(166, 20, 5), eq(98, 'QR 1, 50 dh'))]],
    ask: [['Which is more, 1 riyal or 75 dirhams? Why?', '1 riyal is more, because it is 100 dirhams.'], ['أيهما أكثر: ريال واحد أم 75 درهمًا؟ لماذا؟', 'ريال واحد أكثر، لأنه يساوي 100 درهم.']] },

  { id: 'G2.MD.4', title: ['Time', 'الوقت'],
    learn: [['Tell the time to 5 minutes', 'قراءة الساعة إلى أقرب 5 دقائق'], ['Use a.m. and p.m.', 'استخدام «صباحًا» و«مساءً»'], ['Know minutes, hours, days, months and years', 'معرفة الدقيقة والساعة واليوم والشهر والسنة']],
    words: ['minute-hand', 'to-hour', 'am', 'pm'],
    act: ['Make a paper clock', 'نصنع ساعة من الورق'], need: ['paper, pencil; a parent cuts the paper', 'ورق وقلم رصاص؛ أحد الوالدين يقص الورق'], min: 10,
    steps: [
      ['Draw a clock with the numbers 1 to 12. Cut a long hand and a short hand.', 'ارسموا ساعة عليها الأعداد من 1 إلى 12. قصّوا عقربًا طويلًا وعقربًا قصيرًا.', V(face(85, 60, 54), box(168, 38, 76, 12, 'red', 3), box(168, 70, 48, 12, 'ink', 3))],
      ['Put the long minute hand on 4 and the short hand just after 8. Ask: **“What time is it?”** It is {8:20}.', 'ضعوا عقرب الدقائق الطويل على 4، والعقرب القصير بعد 8 بقليل. اسألوا: **«كم الساعة؟»** الساعة {8:20}.', V(clock(80, 60, 54, 8, 20), T(200, 60, '8:20', 32, 'red'))],
      ['Put the long hand on 8 and the short hand before 5. Ask: **“What time is it?”** {4:40}, or 20 minutes to 5.', 'ضعوا العقرب الطويل على 8، والعقرب القصير قبل 5. اسألوا: **«كم الساعة؟»** {4:40}، أي الساعة 5 إلا 20 دقيقة.', V(clock(80, 60, 54, 4, 40), T(200, 60, '4:40', 32, 'red'))]],
    ask: [['We go to school at {7:00}. Is it a.m. or p.m.? Why?', 'a.m., because a.m. is from midnight to noon.'], ['نذهب إلى المدرسة الساعة {7:00}. هل هي صباحًا أم مساءً؟ لماذا؟', 'صباحًا، لأن الوقت قبل الظهر.']] },

  { id: 'G2.G.2', title: ['Shape', 'الأشكال'],
    learn: [['Count sides and vertices of flat shapes', 'عدّ أضلاع الأشكال المستوية ورؤوسها'], ['Count faces and edges of solid shapes', 'عدّ أوجه المجسمات وأحرفها'], ['Find right angles', 'إيجاد الزوايا القائمة']],
    words: ['right-angle', 'right-angle-checker', 'side', 'face'],
    act: ['Find right angles', 'نبحث عن الزوايا القائمة'], need: ['2 pieces of paper, a pencil, a ruler, a door', 'ورقتان وقلم رصاص ومسطرة وباب'], min: 10,
    steps: [
      ['Fold a paper in half, then in half again the other way. Say: **“This corner is a right angle.”**', 'اطووا ورقة من المنتصف بالطول، ثم من المنتصف بالعرض. قولوا: **«هذه الزاوية قائمة».**', V(box(16, 16, 116, 88), L(74, 16, 74, 104, 'ink', 2.5, '6 6'), L(16, 60, 132, 60, 'ink', 2.5, '6 6'), arrow(144, 60, 172, 60), box(186, 38, 58, 44, 'gold', 0), right(186, 82, 17))],
      ['Put it on a corner of the door. Ask: **“Is it a right angle?”** Yes. The corners match.', 'ضعوها على زاوية الباب. اسألوا: **«هل زاوية الباب قائمة؟»** نعم، هما متطابقتان.', V(box(72, 6, 70, 108, 'light', 0), dot(131, 56, 4, 'white'), box(72, 72, 38, 42, 'gold', 0), right(72, 114, 17), tick(200, 62))],
      ['Draw a rectangle with sides of 6 cm and 4 cm. Ask: **“How many right angles?”** 4.', 'ارسموا مستطيلًا طوله 6 سنتيمترات وعرضه 4 سنتيمترات. اسألوا: **«كم زاوية قائمة فيه؟»** 4 زوايا.', V(box(56, 28, 120, 80, 'blue', 0), T(116, 13, '6 cm', 17), T(28, 68, '4 cm', 17), right(56, 108, 15), right(56, 28, 15, 90), right(176, 28, 15, 180), right(176, 108, 15, 270), T(218, 68, 4, 38, 'red'))]],
    ask: [['How many faces does a box have? How can we check?', '6 faces. Touch and count: top, bottom and 4 around it.'], ['كم وجهًا للصندوق؟ كيف نتأكد؟', '6 أوجه. نلمسها ونعدّها: الوجه العلوي والوجه السفلي و4 أوجه حوله.']] },

  { id: 'G2.MD.5', title: ['Statistics', 'الإحصاء'],
    learn: [['Collect data in a tally chart', 'جمع البيانات في جدول الإشارات'], ['Draw and read picture graphs', 'رسم التمثيل بالصور وقراءته'], ['Draw and read bar graphs', 'رسم التمثيل بالأعمدة وقراءته']],
    words: ['tally-chart', 'bar-graph', 'how-many-more', 'total'],
    act: ['Make a kitchen graph', 'نمثّل أدوات المطبخ بالأعمدة'], need: ['6 spoons, 4 cups, 3 plates, paper, pencil', '6 ملاعق و4 أكواب و3 أطباق وورق وقلم رصاص'], min: 10,
    steps: [
      ['Put 6 spoons, 4 cups and 3 plates on the table. Make a tally chart: draw one line for each thing.', 'ضعوا 6 ملاعق و4 أكواب و3 أطباق على الطاولة. اعملوا جدول الإشارات: ارسموا خطًا واحدًا لكل شيء.', V(at(60, 22, .62, spoon(0, -6)), at(60, 62, .62, cup(0, 0)), at(60, 100, .62, plate(0, 0)), tally(110, 20, 6), tally(110, 62, 4), tally(110, 100, 3), L(30, 41, 230, 41, 'ink', 2), L(30, 82, 230, 82, 'ink', 2), L(90, 6, 90, 114, 'ink', 2))],
      ['Draw a bar graph: one square for each thing. Ask: **“Which bar is the tallest?”** The bar for the spoons.', 'ارسموا التمثيل بالأعمدة: مربع واحد لكل شيء. اسألوا: **«أي عمود هو الأطول؟»** عمود الملاعق.', V(L(56, 88, 204, 88), col(72, 6, '#ffd66b'), col(116, 4, '#a9d2f5'), col(160, 3, '#bfe3b4'), at(86, 105, .42, spoon(0, -6)), at(130, 104, .45, cup(0, 0)), at(174, 104, .45, plate(0, 0)), arrow(34, 30, 64, 30))],
      ['Ask: **“How many more spoons than cups are there?”** There are 2 more spoons.', 'اسألوا: **«كم يزيد عدد الملاعق على عدد الأكواب؟»** يزيد بملعقتين.', V(L(16, 88, 112, 88), col(28, 6, '#ffd66b', 13, 4), col(72, 4, '#a9d2f5'), at(42, 105, .42, spoon(0, -6)), at(86, 104, .45, cup(0, 0)), T(190, 52, '6 − 4 = 2', 25, 'red'))]],
    ask: [['What is the total number of things on the table? How do you know?', '13, because {6 + 4 + 3 = 13}.'], ['ما مجموع الأشياء على الطاولة؟ كيف نعرف؟', '13 شيئًا، لأن {6 + 4 + 3 = 13}.']] },

  { id: 'G2.G.1', title: ['Fractions', 'الكسور'],
    learn: [['Split a rectangle into rows and columns of squares', 'تقسيم المستطيل إلى صفوف وأعمدة من المربعات'], ['Split a whole into equal parts', 'تقسيم الكل إلى أجزاء متساوية'], ['Use the words halves, thirds and fourths', 'استخدام الكلمات: أنصاف وأثلاث وأرباع']],
    words: ['row', 'column', 'whole', 'equal-parts'],
    act: ['Split a rectangle', 'نقسّم مستطيلًا'], need: ['paper, pencil, ruler', 'ورق وقلم رصاص ومسطرة'], min: 10,
    steps: [
      ['Draw a rectangle 4 cm long and 3 cm wide. Draw lines 1 cm apart. Say: **“3 rows and 4 columns.”**', 'ارسموا مستطيلًا طوله 4 سنتيمترات وعرضه 3 سنتيمترات. ارسموا خطوطًا بينها سنتيمتر واحد. قولوا: **«3 صفوف و4 أعمدة».**', V(grid(74, 28, 3, 4, 28), T(130, 13, 4, 22, 'red'), T(54, 70, 3, 22, 'red'))],
      ['Ask: **“How many squares are there?”** There are 3 rows of 4, so there are 12 squares.', 'اسألوا: **«كم مربعًا لدينا؟»** لدينا 3 صفوف، في كل صف 4 مربعات. إذن لدينا 12 مربعًا.', V(grid(82, 8, 3, 4, 24, 12), eq(100, '4 + 4 + 4 = 12'))],
      ['Color 2 of the four columns. Ask: **“What part of the whole is colored?”** One half. There are 6 squares in each part.', 'لوّنوا عمودين من الأعمدة الأربعة. اسألوا: **«ما الجزء الملوّن من الكل؟»** النصف. في كل جزء 6 مربعات.', V(grid(40, 18, 3, 4, 28), cells([0, 1, 2].flatMap(r => [[r, 0], [r, 1]]), 40, 18, 28), FR(205, 60, 1, 2, 'red', 32))]],
    ask: [['We cut bread into a big part and a small part. Are the parts halves? Why?', 'No. Halves are 2 equal parts.'], ['قسّمنا الخبز إلى جزء كبير وجزء صغير. هل كل جزء نصف؟ لماذا؟', 'لا. النصفان جزآن متساويان.']] },

  { id: 'G2.OA.1', title: ['Multiplication and Division', 'الضرب والقسمة'],
    learn: [['Make equal groups and count them', 'تكوين مجموعات متساوية وعدّها'], ['Add equal groups, like {3 + 3 + 3 + 3}', 'جمع المجموعات المتساوية، مثل {3 + 3 + 3 + 3}'], ['Know even and odd numbers', 'معرفة الأعداد الزوجية والفردية']],
    words: ['equal-groups', 'altogether', 'array', 'even'],
    act: ['Dates on plates', 'تمر في الأطباق'], need: ['12 dates, 4 plates', '12 تمرة و4 أطباق'], min: 5,
    steps: [
      ['Put 3 dates on each of the four plates. Ask: **“Are the groups equal?”** Yes. Each plate has 3.', 'ضعوا 3 تمرات في كل طبق من الأطباق الأربعة. اسألوا: **«هل المجموعات متساوية؟»** نعم، في كل طبق 3 تمرات.', V([34, 98, 162, 226].map(x => dish(x, 48, 30) + at(x, 48, .82, things('date', 3, -20, 0, 3, undefined, 20)) + T(x, 96, 3, 24, 'red')))],
      ['Ask: **“How many dates are there altogether?”** Add the groups. There are 12 dates.', 'اسألوا: **«كم تمرة لدينا في المجموع؟»** اجمعوا المجموعات. لدينا 12 تمرة.', V([34, 98, 162, 226].map(x => dish(x, 38, 30) + at(x, 38, .82, things('date', 3, -20, 0, 3, undefined, 20))), eq(94, '3 + 3 + 3 + 3 = 12', 'red', 22))],
      ['Put the dates in 4 rows of 3. Say: **“This is an array.”** There are still 12 dates.', 'رتّبوا التمر في 4 صفوف، في كل صف 3 تمرات. قولوا: **«هذه مصفوفة».** ما زال لدينا 12 تمرة.', V(at(68, 17, .85, things('date', 12, 0, 0, 3, undefined, 32, 33)), T(195, 60, 12, 40, 'red'))]],
    ask: [['Is 12 even or odd? How can we check?', 'Even. We can make pairs with 12 dates, and no date is left.'], ['هل العدد 12 زوجي أم فردي؟ كيف نتأكد؟', 'زوجي. نرتّب 12 تمرة في أزواج، ولا تبقى أي تمرة.']] },

  { id: 'G2.OA.4', title: ['Operations and Algebra', 'العمليات والجبر'],
    learn: [['Solve word problems with one step', 'حل مسائل كلامية من خطوة واحدة'], ['Solve word problems with two steps', 'حل مسائل كلامية من خطوتين'], ['Draw a bar model to show the whole and the parts', 'رسم نموذج الأشرطة لتوضيح الكل والأجزاء']],
    words: ['two-step', 'operation', 'bar-model', 'whole'],
    act: ['A story about socks', 'قصة الجوارب'], need: ['19 socks, a box, paper, pencil', '19 جوربًا وصندوق وورق وقلم رصاص'], min: 10,
    steps: [
      ['Put 14 socks on the bed. Put 6 of them in the box. Ask: **“How many are left on the bed?”** 8 socks.', 'ضعوا 14 جوربًا على السرير. ضعوا 6 جوارب منها في الصندوق. اسألوا: **«كم جوربًا بقي على السرير؟»** 8 جوارب.', V(socks(8, 20, 20, 4), box(148, 2, 102, 76, 'light', 3), socks(6, 170, 21, 3, '#fff'), eq(101, '14 − 6 = 8'))],
      ['Bring 5 more socks to the bed. Ask: **“How many are on the bed now?”** 13 socks.', 'أحضروا 5 جوارب أخرى إلى السرير. اسألوا: **«كم جوربًا على السرير الآن؟»** 13 جوربًا.', V(socks(8, 20, 20, 4), T(138, 40, '+', 28), socks(5, 172, 20, 3, '#bfe3b4'), eq(101, '8 + 5 = 13'))],
      ['Draw a bar model for each step. Ask: **“Which operation is first?”** First we subtract. Then we add.', 'ارسموا نموذج الأشرطة لكل خطوة. اسألوا: **«ما العملية الأولى؟»** نطرح أولًا، ثم نجمع.', V(bm([[6, 6], [8, 8]], 14, 44, 10, 108), bm([[8, 8], [5, 5]], 13, 44, 142, 108), T(64, 101, '−', 32, 'red'), T(196, 101, '+', 32, 'red'))]],
    ask: [['We have 9 pencils. We find 4 more. Then we lose 3. How many pencils do we have now?', '10 pencils, because {9 + 4 = 13} and {13 − 3 = 10}.'], ['لدينا 9 أقلام. وجدنا 4 أقلام أخرى، ثم فقدنا 3 أقلام. كم قلمًا لدينا الآن؟', '10 أقلام، لأن {9 + 4 = 13} و{13 − 3 = 10}.']] },

  { id: 'G3.NBT.1', title: ['Place Value', 'القيمة المنزلية'],
    learn: [['Round to the nearest 10', 'التقريب إلى أقرب 10'], ['Round to the nearest 100', 'التقريب إلى أقرب 100'], ['Round to the nearest 1,000', 'التقريب إلى أقرب 1,000']],
    words: ['round-number', 'nearest', 'between', 'multiple-of-10'],
    act: ['Round with a bean', 'نقرّب العدد بحبة فاصوليا'], need: ['paper, pencil, 1 bean', 'ورق وقلم رصاص وحبة فاصوليا واحدة'], min: 5,
    steps: [
      ['Draw a number line from 40 to 50. Put the bean on 47. Say: **“47 is between 40 and 50.”**', 'ارسموا خط الأعداد من 40 إلى 50. ضعوا الحبة على 47. قولوا: **«العدد 47 يقع بين 40 و50».**', V(nl(40, 50, 1, [], [40, 50], 70), at(175.6, 54, 1.2, things('bean', 1, 0, 0)))],
      ['Ask: **“Is 47 nearer to 40 or 50?”** It is 7 from 40 but only 3 from 50. It rounds to 50.', 'اسألوا: **«هل العدد 47 أقرب إلى 40 أم إلى 50؟»** يبعد 7 عن 40، ويبعد 3 فقط عن 50. إذن نقرّبه إلى 50.', V(nl(40, 50, 1, [[47, 40, '7'], [47, 50, '3']], [50], 86))],
      ['Draw a line from 200 to 300. Put the bean on 263. Ask: **“What is the nearest hundred?”** 300, because 263 is past 250.', 'ارسموا خطًا من 200 إلى 300. ضعوا الحبة على 263. اسألوا: **«ما أقرب مئة؟»** 300، لأن 263 أكبر من 250.', V(nl(200, 300, 50, [], [300], 78).replace(/>200</, '><').replace(/>300</, '><'), T(24, 97, 200, 15), T(234, 97, 300, 17, 'red'), at(159.6, 61, 1.2, things('bean', 1, 0, 0)), T(159.6, 36, 263, 20))]],
    ask: [['What is 45 rounded to the nearest 10? Why?', '50. The number 45 is halfway, and we round up at halfway.'], ['ما ناتج تقريب 45 إلى أقرب 10؟ لماذا؟', '50. العدد 45 في المنتصف، وعند المنتصف نقرّب إلى العدد الأكبر.']] },

  { id: 'G3.NBT.2', title: ['Addition and Subtraction', 'الجمع والطرح'],
    learn: [['Add 3-digit numbers, like {268 + 175}', 'جمع أعداد من 3 أرقام، مثل {268 + 175}'], ['Subtract 3-digit numbers, like {268 − 175}', 'طرح أعداد من 3 أرقام، مثل {268 − 175}'], ['Solve word problems with bar models', 'حل المسائل الكلامية بنموذج الأشرطة']],
    words: ['column-method', 'exchange', 'place-value', 'difference'],
    act: ['Count the pages', 'نحسب عدد الصفحات'], need: ['2 books, paper, pencil', 'كتابان وورق وقلم رصاص'], min: 10,
    steps: [
      ['Find how many pages are in 2 books. Our books have 268 and 175. Ask: **“Which book has more pages?”** The one with 268.', 'ابحثوا عن عدد الصفحات في كتابين. في مثالنا: 268 و175. اسألوا: **«أي كتاب صفحاته أكثر؟»** الكتاب الذي فيه 268 صفحة.', V(at(65, 44, 1.25, book(0, 0, 'blue')), at(195, 44, 1.25, book(0, 0, 'green')), T(130, 101, '&gt;', 26, 'red'), T(65, 101, 268, 26), T(195, 101, 175, 26))],
      ['Add in columns. The ones make 13, so exchange 10 ones for 1 ten. Ask: **“How many pages altogether?”** 443.', 'اجمعوا بالطريقة العمودية. مجموع الآحاد 13. نعيد التجميع: 10 آحاد تصبح عشرة واحدة. اسألوا: **«كم صفحة في الكتابين معًا؟»** 443 صفحة.', V(colsum(['268', '+ 175', '443'], 165))],
      ['Now subtract. Ask: **“What is the difference?”** The first book has 93 more pages.', 'والآن اطرحوا. اسألوا: **«ما الفرق؟»** يزيد الكتاب الأول بمقدار 93 صفحة.', V(colsum(['268', '− 175', '93'], 165))]],
    ask: [['How can we check that {268 − 175 = 93}?', 'Add back: {93 + 175 = 268}. It is correct.'], ['كيف نتأكد من أن {268 − 175 = 93}؟', 'نجمع: {93 + 175 = 268}. إذن الناتج صحيح.']] },

  { id: 'G3.MD.3', title: ['Money', 'النقود'],
    learn: [['Round prices to estimate a total', 'تقريب الأسعار لتقدير المجموع'], ['Add prices in riyals and dirhams', 'جمع الأسعار بالريال والدرهم'], ['Find the change', 'حساب الباقي']],
    words: ['estimate', 'round-number', 'total', 'change'],
    act: ['Estimate the total', 'نقدّر المجموع'], need: ['a book, a cup, paper, pencil', 'كتاب وكوب وورق وقلم رصاص'], min: 5,
    steps: [
      ['Write a price for a book, 32 riyals, and a cup, 19 riyals. Put the prices next to them.', 'اكتبوا سعرًا للكتاب: 32 ريالًا، وسعرًا للكوب: 19 ريالًا. ضعوا السعر بجانب كل منهما.', V(at(70, 42, 1.15, book(0, 0)), at(190, 46, 1.25, cup(0, 0, 'gold')), tag(70, 99, 'QR 32', 76), tag(190, 99, 'QR 19', 76))],
      ['Round the prices to 30 and 20. Ask: **“About how much is the total?”** About 50 riyals.', 'قرّبوا السعرين إلى 30 و20. اسألوا: **«كم المجموع تقريبًا؟»** 50 ريالًا تقريبًا.', V(T(32, 38, 32), arrow(52, 38, 72, 38, 'ink', 3), T(95, 38, 30), T(164, 38, 19), arrow(184, 38, 204, 38, 'ink', 3), T(227, 38, 20), eq(88, '30 + 20 = 50'))],
      ['Now add the real prices. Ask: **“Is 51 close to our estimate?”** Yes. It is only 1 riyal more.', 'والآن اجمعوا السعرين الحقيقيين. اسألوا: **«هل 51 قريب من تقديرنا؟»** نعم، يزيد بريال واحد فقط.', V(colsum(['32', '+ 19', '51'], 150))]],
    ask: [['We pay 51 riyals with a 100 riyal note. What is the change? How do we know?', '49 riyals, because {51 + 49 = 100}.'], ['ثمن الأشياء 51 ريالًا، ودفعنا 100 ريال. كم الباقي؟ كيف نعرف؟', 'الباقي 49 ريالًا، لأن {51 + 49 = 100}.']] },

  { id: 'G3.OA.1', title: ['Multiplication and Division: Times Tables', 'الضرب والقسمة: جداول الضرب'],
    learn: [['Multiply and divide with equal groups', 'الضرب والقسمة باستخدام مجموعات متساوية'], ['Learn the times tables from 2 to 10', 'تعلّم جداول الضرب من 2 إلى 10'], ['Link facts: {4 × 6 = 24} and {24 ÷ 4 = 6}', 'ربط الضرب بالقسمة: {4 × 6 = 24} و{24 ÷ 4 = 6}']],
    words: ['equal-groups', 'divide', 'multiply', 'times-table'],
    act: ['Share 24 beans', 'نوزّع 24 حبة'], need: ['24 beans, 4 small papers, a pencil', '24 حبة فاصوليا و4 أوراق صغيرة وقلم رصاص'], min: 10,
    steps: [
      ['Share 24 beans equally on 4 papers. Ask: **“How many beans are on each paper?”** 6 beans.', 'وزّعوا 24 حبة بالتساوي على 4 أوراق. اسألوا: **«كم حبة على كل ورقة؟»** 6 حبات.', V([8, 71, 134, 197].map(x => sheet(x, 14, 6, 3)), eq(94, '24 ÷ 4 = 6'))],
      ['There are 4 equal groups of 6. Ask: **“How can we multiply to find the total?”** {4 × 6 = 24}', 'لدينا 4 مجموعات متساوية، في كل مجموعة 6 حبات. اسألوا: **«كيف نجد المجموع بالضرب؟»** {4 × 6 = 24}', V([8, 71, 134, 197].map(x => sheet(x, 14, 6, 3)), eq(94, '4 × 6 = 24'))],
      ['Write the fact family for 4, 6 and 24. Ask: **“What is {24 ÷ 6}?”** It is 4.', 'اكتبوا عائلة الحقائق للأعداد 4 و6 و24. اسألوا: **«ما ناتج {24 ÷ 6}؟»** الناتج 4.', V(T(68, 36, '4 × 6 = 24', 20), T(192, 36, '6 × 4 = 24', 20), T(68, 84, '24 ÷ 4 = 6', 20), T(192, 84, '24 ÷ 6 = 4', 20, 'red'))]],
    ask: [['How can {5 × 7 = 35} help us find {6 × 7}?', 'Add one more 7: {35 + 7 = 42}, so {6 × 7 = 42}.'], ['كيف تساعدنا {5 × 7 = 35} في إيجاد ناتج {6 × 7}؟', 'نضيف 7 أخرى: {35 + 7 = 42}، إذن {6 × 7 = 42}.']] },

  { id: 'G3.OA.2', title: ['Multiplication and Division: Factors', 'الضرب والقسمة: العوامل'],
    learn: [['Multiply by 1 and 0', 'الضرب في 1 وفي 0'], ['Find factor pairs, like 3 and 6 for 18', 'إيجاد أزواج العوامل، مثل 3 و6 للعدد 18'], ['Solve multiplication and division word problems', 'حل مسائل كلامية على الضرب والقسمة']],
    words: ['factor', 'product', 'factor-pair', 'divide'],
    act: ['Rows of 18', 'نرتّب 18 قطعة في صفوف'], need: ['18 coins, or any small things', '18 قطعة نقدية، أو أي أشياء صغيرة'], min: 10,
    steps: [
      ['Put 18 coins in 3 equal rows. Ask: **“How many are in each row?”** 6. A factor pair is 3 and 6.', 'رتّبوا 18 قطعة في 3 صفوف متساوية. اسألوا: **«كم قطعة في كل صف؟»** 6 قطع. العددان 3 و6 زوج من العوامل.', V(things('dot', 18, 65, 16, 6, 'grey', 26, 26), eq(100, '3 × 6 = 18'))],
      ['Put the coins in 2 equal rows. Ask: **“How many are in each row now?”** 9. Another factor pair is 2 and 9.', 'رتّبوا القطع في صفين متساويين. اسألوا: **«كم قطعة في كل صف الآن؟»** 9 قطع. العددان 2 و9 زوج آخر.', V(things('dot', 18, 26, 26, 9, 'grey', 26, 28), eq(94, '2 × 9 = 18'))],
      ['Ask: **“Can we make 4 equal rows?”** No, 2 coins are left. So 4 is not a factor of 18.', 'اسألوا: **«هل يمكن أن نكوّن 4 صفوف متساوية؟»** لا، تبقى قطعتان. إذن 4 ليس عاملًا للعدد 18.', V(things('dot', 16, 22, 18, 4, 'grey', 26, 27), things('dot', 2, 134, 99, 2, 'red', 26), T(192, 46, '4 × 4 = 16', 21), T(212, 98, '+ 2', 24, 'red'))]],
    ask: [['What is the product {18 × 0}? Why?', '0, because we have 18 groups with nothing in them.'], ['ما ناتج الضرب {18 × 0}؟ لماذا؟', '0، لأن لدينا 18 مجموعة ليس فيها أي شيء.']] },

  { id: 'G3.OA.4', title: ['Operations and Algebra', 'العمليات والجبر'],
    learn: [['Find patterns in the multiplication table', 'إيجاد الأنماط في جدول الضرب'], ['Find the rule in an input and output table', 'إيجاد القاعدة في جدول المدخلات والمخرجات'], ['Change the order when we multiply: {6 × 7 = 7 × 6}', 'تبديل ترتيب العاملين في الضرب: {6 × 7 = 7 × 6}'], ['Solve word problems with two steps', 'حل مسائل كلامية من خطوتين']],
    pics: { rule: V(T(130, 24, '× 4', 30, 'red'), T(130, 66, '2 → 8', 24), T(130, 98, '3 → 12', 24)) },
    words: ['input', 'output', 'rule', 'commutative'],
    act: ['Guess the secret rule', 'نكتشف القاعدة السرية'], need: ['paper, pencil', 'ورق وقلم رصاص'], min: 5,
    steps: [
      ['Choose a secret rule: multiply by 4. Your child says 2 and you say 8. Write both numbers in a table.', 'اختاروا قاعدة سرية: نضرب في 4. يقول طفلكم 2، وتقولون أنتم 8. اكتبوا العددين في جدول.', V(card(40, 60, 2, 52, 56), arrow(72, 60, 94, 60, 'ink'), box(102, 32, 56, 56, 'gold', 8), T(130, 61, '?', 32), arrow(166, 60, 188, 60, 'ink'), card(220, 60, 8, 52, 56))],
      ['Your child says 3 and you say 12. Ask: **“What is the rule?”** Each input is multiplied by 4.', 'يقول طفلكم 3، وتقولون أنتم 12. اسألوا: **«ما القاعدة؟»** نضرب كل مدخلة في 4.', V(table([['input', 'output'], [2, 8], [3, 12]], 14, 14, 78, 31), T(215, 62, '× 4', 32, 'red'))],
      ['Ask: **“The input is 5. What is the output?”** It is 20.', 'اسألوا: **«المدخلة 5، فما المخرجة؟»** المخرجة 20.', V(card(40, 42, 5, 52, 56), arrow(72, 42, 94, 42, 'ink'), box(102, 14, 56, 56, 'gold', 8), T(130, 43, '× 4', 22), arrow(166, 42, 188, 42, 'ink'), box(194, 14, 52, 56, '#FFF8E1', 7), T(220, 43, 20, 25, 'red'), eq(97, '5 × 4 = 20'))]],
    ask: [['Is {4 × 5} the same as {5 × 4}? Why?', 'Yes. Both are 20. The order does not change the product.'], ['هل {4 × 5} يساوي {5 × 4}؟ لماذا؟', 'نعم، الناتج 20 في الحالتين. تغيير الترتيب لا يغيّر ناتج الضرب.']] },

  { id: 'G3.MD.1', title: ['Area', 'المساحة'],
    learn: [['Area is the space inside a flat shape', 'المساحة هي مقدار السطح داخل الشكل'], ['Count unit squares to find the area', 'عدّ مربعات الوحدة لإيجاد المساحة'], ['Compare the areas of two shapes', 'المقارنة بين مساحتي شكلين']],
    words: ['area', 'unit-square', 'row', 'shape-flat'],
    act: ['Make shapes with squares', 'نكوّن أشكالًا من المربعات'], need: ['12 paper squares of the same size; a parent cuts them', '12 مربعًا متساويًا من الورق؛ أحد الوالدين يقص المربعات'], min: 10,
    steps: [
      ['Make 3 rows of 4 squares with no gaps. Ask: **“What is the area?”** 12 squares.', 'رتّبوا المربعات في 3 صفوف، في كل صف 4 مربعات، دون فراغ. اسألوا: **«ما المساحة؟»** 12 مربعًا.', V(grid(36, 15, 3, 4, 30, 12), T(208, 60, 12, 42, 'red'))],
      ['Move the squares to make a new shape. Ask: **“Did the area change?”** No. It is still 12 squares.', 'حرّكوا المربعات لتكوين شكل جديد. اسألوا: **«هل تغيّرت المساحة؟»** لا، ما زالت 12 مربعًا.', V(cells([[0, 0], [1, 0], [2, 0], [3, 0], [3, 1], [3, 2], [3, 3], [3, 4], [2, 1], [2, 2], [2, 3], [1, 1]], 26, 8, 26), T(212, 60, 12, 42, 'red'))],
      ['Make a shape with 7 squares and a shape with 5. Ask: **“Which has the greater area?”** The shape with 7.', 'كوّنوا شكلًا من 7 مربعات وشكلًا من 5 مربعات. اسألوا: **«أي شكل مساحته أكبر؟»** الشكل من 7 مربعات.', V(cells([[0, 0], [1, 0], [2, 0], [1, 1], [2, 1], [1, 2], [2, 2]], 32, 6, 25), cells([[0, 1], [1, 0], [1, 1], [1, 2], [2, 1]], 153, 6, 25, '#a9d2f5'), T(69, 101, 7, 24), T(130, 101, '&gt;', 26, 'red'), T(190, 101, 5, 24))]],
    ask: [['Why do we leave no gaps between the squares?', 'A gap is part of the area too. If we leave a gap, our count is too small.'], ['لماذا لا نترك فراغًا بين المربعات؟', 'لأن الفراغ جزء من المساحة. إذا تركنا فراغًا، يكون العدد أقل من المساحة الصحيحة.']] },

  { id: 'G3.MD.2', title: ['Length and Perimeter', 'الطول والمحيط'],
    learn: [['Multiply to find the area of a rectangle', 'إيجاد مساحة المستطيل بالضرب'], ['Add the sides to find the perimeter', 'جمع أطوال الأضلاع لإيجاد المحيط'], ['Measure mass and liquid volume', 'قياس الكتلة وحجم السائل'], ['Measure to the nearest fourth inch', 'القياس إلى أقرب ربع بوصة']],
    words: ['length', 'width', 'perimeter', 'area'],
    act: ['Around and inside', 'حول المستطيل وداخله'], need: ['paper, pencil, ruler', 'ورق وقلم رصاص ومسطرة'], min: 10,
    steps: [
      ['Draw a rectangle. The length is 8 cm and the width is 5 cm. Label all four sides.', 'ارسموا مستطيلًا طوله 8 سنتيمترات وعرضه 5 سنتيمترات. اكتبوا أطوال الأضلاع الأربعة.', V(box(74, 24, 112, 70, 'gold', 0), T(130, 11, '8 cm', 16), T(130, 108, '8 cm', 16), T(44, 60, '5 cm', 16), T(216, 60, '5 cm', 16))],
      ['Add all four sides. Ask: **“What is the perimeter?”** It is 26 cm.', 'اجمعوا أطوال الأضلاع الأربعة. اسألوا: **«ما المحيط؟»** المحيط 26 سنتيمترًا.', V(`<rect x="74" y="6" width="112" height="70" fill="#fff" stroke="#d62839" stroke-width="6"/>`, T(130, 21, 8, 18), T(130, 62, 8, 18), T(89, 42, 5, 18), T(171, 42, 5, 18), eq(99, '8 + 5 + 8 + 5 = 26', 'red', 22))],
      ['Draw lines 1 cm apart. Ask: **“What is the area?”** 5 rows of 8 make 40 square cm.', 'ارسموا خطوطًا بينها سنتيمتر واحد. اسألوا: **«ما المساحة؟»** 5 صفوف في كل صف 8 مربعات، أي 40 سنتيمترًا مربعًا.', V(grid(74, 6, 5, 8, 14, 40), eq(100, '8 × 5 = 40'))]],
    ask: [['A rug covers part of the floor. Is that space area or perimeter? Why?', 'Area, because it is the space inside. Perimeter goes around it.'], ['سجادة تغطي جزءًا من الأرض. هل هذا الجزء مساحة أم محيط؟ لماذا؟', 'مساحة، لأنه السطح داخل الشكل. المحيط هو الطول حول الشكل.']] },

  { id: 'G3.MD.4', title: ['Time', 'الوقت'],
    learn: [['Tell the time to the minute', 'قراءة الساعة بالدقيقة'], ['Find how long something takes', 'حساب المدة بين وقتين'], ['Read a 24-hour clock, like {17:20}', 'قراءة الوقت بنظام 24 ساعة، مثل {17:20}']],
    words: ['start-time', 'end-time', 'duration', 'clock-24'],
    act: ['How long did it take?', 'كم استغرقنا من الوقت؟'], need: ['a phone clock, paper, pencil', 'ساعة الهاتف وورق وقلم رصاص'], min: 5,
    steps: [
      ['Write a start time and an end time for homework. We start at {4:35} and end at {5:20}.', 'اكتبوا وقت بداية الواجب المدرسي ووقت نهايته. نبدأ الساعة {4:35} وننتهي الساعة {5:20}.', V(digital(60, 60, '4:35'), arrow(114, 60, 146, 60), digital(200, 60, '5:20'))],
      ['Draw a time line. Ask: **“How many minutes are there from {4:35} to {5:00}?”** 25 minutes.', 'ارسموا خط الزمن. اسألوا: **«كم دقيقة من {4:35} إلى {5:00}؟»** 25 دقيقة.', V(TL([0, '25']))],
      ['Go on from {5:00} to {5:20}. That is 20 minutes. Ask: **“What is the duration?”** 45 minutes.', 'أكملوا من {5:00} إلى {5:20}، وهذه 20 دقيقة. اسألوا: **«ما المدة كلها؟»** 45 دقيقة.', V(at(0, -8, 1, TL([0, '25'], [1, '20'])), eq(108, '25 + 20 = 45', 'red', 20))]],
    ask: [['A phone shows {17:20}. What time is it on a 12-hour clock? How do we know?', '{5:20} p.m., because {17 − 12 = 5}.'], ['يظهر على الهاتف الوقت {17:20}. كم الساعة بنظام 12 ساعة؟ كيف نعرف؟', 'الساعة {5:20} مساءً، لأن {17 − 12 = 5}.']] },

  { id: 'G3.MD.5', title: ['Statistics', 'الإحصاء'],
    learn: [['Draw bar graphs and picture graphs', 'رسم التمثيل بالأعمدة والتمثيل بالصور'], ['Use a key, like 1 picture for 2 things', 'استخدام المفتاح، مثل صورة واحدة لكل شيئين'], ['Use a graph to find a total or a difference', 'إيجاد المجموع أو الفرق من التمثيل البياني']],
    words: ['picture-graph', 'key', 'half-symbol', 'difference'],
    act: ['A graph of water', 'نمثّل أكواب الماء بالصور'], need: ['paper, pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Write how many cups of water the family drank: 8 on Sunday, 10 on Monday and 7 on Tuesday.', 'اكتبوا عدد أكواب الماء التي شربتها العائلة: 8 يوم الأحد، و10 يوم الاثنين، و7 يوم الثلاثاء.', V(table([['Sun', 'Mon', 'Tue'], [8, 10, 7]], 25, 26, 70, 34))],
      ['Use this key: 1 drop for every 2 cups. Ask: **“How many drops do we draw for 10 cups?”** 5 drops.', 'استخدموا هذا المفتاح: قطرة واحدة لكل كوبين. اسألوا: **«كم قطرة نرسم لتمثيل 10 أكواب؟»** 5 قطرات.', V(drop(98, 22), T(140, 22, '= 2', 22), T(34, 82, 'Mon', 18), rng(5).map(i => drop(78 + i * 32, 82)), T(238, 82, 5, 28, 'red'))],
      ['Ask: **“How many drops do we draw for 7 cups?”** 3 drops and a half drop. Half a drop is 1 cup.', 'اسألوا: **«كم قطرة نرسم لتمثيل 7 أكواب؟»** 3 قطرات ونصف قطرة. نصف القطرة يمثّل كوبًا واحدًا.', V(drop(62, 22), T(98, 22, '= 2', 22), drop(168, 22, 1), T(196, 22, '= 1', 22), T(34, 82, 'Tue', 18), rng(3).map(i => drop(78 + i * 32, 82)), drop(174, 82, 1), T(212, 82, 3, 28, 'red'), FR(236, 82, 1, 2, 'red', 18))]],
    ask: [['How many more cups did the family drink on Monday than on Tuesday? How do we know?', '3 more cups, because {10 − 7 = 3}.'], ['كم كوبًا شربت العائلة يوم الاثنين أكثر من يوم الثلاثاء؟ كيف نعرف؟', '3 أكواب، لأن {10 − 7 = 3}.']] },

  { id: 'G3.G.1', title: ['Shape', 'الأشكال'],
    learn: [['Know what makes a shape a polygon', 'معرفة متى يكون الشكل مضلعًا'], ['Name triangles by their sides', 'تسمية المثلثات بحسب أضلاعها'], ['Sort shapes with 4 sides', 'تصنيف الأشكال التي لها 4 أضلاع']],
    words: ['polygon', 'equilateral-triangle', 'isosceles-triangle', 'quadrilateral'],
    act: ['Spoon shapes', 'أشكال بالملاعق'], need: ['4 equal big spoons, 1 small spoon', '4 ملاعق كبيرة متساوية وملعقة صغيرة'], min: 5,
    steps: [
      ['Make a triangle with 3 big spoons. Ask: **“Are all the sides equal?”** Yes. It is an equilateral triangle.', 'كوّنوا مثلثًا من 3 ملاعق كبيرة. اسألوا: **«هل كل الأضلاع متساوية؟»** نعم. هذا مثلث متساوي الأضلاع.', V(rod(75, 106, 130, 11), rod(130, 11, 185, 106), rod(185, 106, 75, 106))],
      ['Change one big spoon to the small one. Ask: **“How many sides are equal?”** 2. It is an isosceles triangle.', 'ضعوا الملعقة الصغيرة مكان ملعقة كبيرة. اسألوا: **«كم ضلعًا متساويًا في المثلث؟»** ضلعان. هذا مثلث متساوي الساقين.', V(rod(98, 109, 130, 8), rod(130, 8, 162, 109), rod(162, 109, 98, 109, .7))],
      ['Make a square with 4 big spoons. Ask: **“Is it a quadrilateral?”** Yes. It has 4 sides.', 'كوّنوا مربعًا من 4 ملاعق كبيرة. اسألوا: **«هل المربع شكل رباعي؟»** نعم، له 4 أضلاع.', V(rod(80, 110, 80, 10), rod(80, 10, 180, 10), rod(180, 10, 180, 110), rod(180, 110, 80, 110))]],
    ask: [['Is a circle a polygon? Why?', 'No. A polygon has only straight sides, and a circle is curved.'], ['هل الدائرة مضلع؟ لماذا؟', 'لا. أضلاع المضلع كلها مستقيمة، والدائرة منحنية.']] }
];
