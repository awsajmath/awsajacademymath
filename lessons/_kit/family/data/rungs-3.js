// Pathway rungs: measurement (7) and geometry (7).
const { V, T, eq, L, box, dot, poly, grid, cup, glass, spoon, plate, book, cuboid, pencil, ruler, clock, table, arrow, right, at, things, rng } = require('../draw.js');
const K = '#1d2a3a', R = '#d62839';
const tick = (x, y) => `<path d="M${x - 9} ${y}l7 8l13 -17" fill="none" stroke="${R}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
// a spoon lying down, w long from end to end, its left end at x
const lie = (x, y, w, h = 7) => `<ellipse cx="${x + w * .17}" cy="${y}" rx="${w * .17 - 1.5}" ry="${h}" fill="#dfe5ea" stroke="${K}" stroke-width="3"/>` + L(x + w * .34 + 1, y, x + w - 3, y, K, 5);
const bottle = (x, y, on, s = 1) => at(x, y, s, `<path d="M-20 ${on ? -16 : 42}h40V42h-40z" fill="${on ? '#a9d2f5' : '#fff'}"/><path d="M-8 -42h16v12q12 5 12 16v56h-40v-56q0 -11 12 -16z" fill="none" stroke="${K}" stroke-width="4" stroke-linejoin="round"/>`, box(-10, -50, 20, 9, 'gold', 2));
const bowl = (x, y) => `<path d="M${x - 41} ${y + 14}Q${x - 30} ${y + 36} ${x - 20} ${y + 36}H${x + 20}Q${x + 30} ${y + 36} ${x + 41} ${y + 14}z" fill="#a9d2f5"/><path d="M${x - 50} ${y - 30}Q${x - 46} ${y + 36} ${x - 20} ${y + 36}H${x + 20}Q${x + 46} ${y + 36} ${x + 50} ${y - 30}z" fill="none" stroke="${K}" stroke-width="4" stroke-linejoin="round"/>`;
// a table or bench with n spoons of size u along its top
const bench = (x, y, n, u, h, lab) => rng(n).map(i => lie(x + i * u, y - 10, u) + (lab ? T(x + i * u + u / 2, y - 30, i + 1, 17, 'red') : '')).join('') + L(x + 12, y + 10, x + 12, y + h, K, 6) + L(x + n * u - 12, y + 10, x + n * u - 12, y + h, K, 6) + box(x, y, n * u, 12, 'light', 2);
// a pencil from one point to another
const pen = (x1, y1, x2, y2, c = 'gold') => { const w = Math.hypot(x2 - x1, y2 - y1), a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI; return `<g transform="translate(${x1} ${y1}) rotate(${a})"><g transform="scale(.62)">${pencil(0, 0, w / .62, c)}</g></g>`; };
const ngon = (x, y, r, n) => { const p = rng(n).map(i => { const a = (360 / n * i - 90 + (n % 2 ? 0 : 180 / n)) * Math.PI / 180; return [+(x + r * Math.cos(a)).toFixed(1), +(y + r * Math.sin(a)).toFixed(1)]; }); return p.map((q, i) => pen(...q, ...p[(i + 1) % n])).join('') + p.map(q => dot(q[0], q[1], 5, 'red')).join(''); };
// a triangle from its real side lengths (base, left, right), u px for 1 cm, middle of the base at x
const tri = (x, y, b, l, r, c, u = 11) => { const p = (b * b + l * l - r * r) / (2 * b), h = Math.sqrt(l * l - p * p), x0 = x - b * u / 2, ax = x0 + p * u, ay = y - h * u; return poly([[x0, y], [x0 + b * u, y], [+ax.toFixed(1), +ay.toFixed(1)]], c) + T(x, y + 15, b, 18, 'red') + T((x0 + ax) / 2 - 15, (y + ay) / 2 - 4, l, 18, 'red') + T((x0 + b * u + ax) / 2 + 15, (y + ay) / 2 - 4, r, 18, 'red'); };
// a time line: points = [[x, label]], jumps = [[x1, x2, text]]
const tl = (pts, jumps, y = 72) => L(12, y, 248, y, K, 3.5) + pts.map(([x, s]) => L(x, y - 7, x, y + 7, K, 3) + T(x, y + 20, s, 16)).join('') + jumps.map(([a, b, s]) => `<path d="M${a} ${y - 9}Q${(a + b) / 2} ${y - 55} ${b} ${y - 9}" fill="none" stroke="${R}" stroke-width="3"/>` + T((a + b) / 2, y - 46, s, 17, 'red')).join('');
const angle = (x, y, r, to) => { const a = to * Math.PI / 180; return `<path d="M${x} ${y}V${y - r}A${r} ${r} 0 0 1 ${(x + r * Math.sin(a)).toFixed(1)} ${(y - r * Math.cos(a)).toFixed(1)}Z" fill="#ffd66b" fill-opacity=".75"/>`; };
// first quadrant, 0 to 5
const O = [60, 100], u = 19, P = (a, b) => [O[0] + a * u, O[1] - b * u];
const quad = () => rng(6).map(i => L(...P(i, 0), ...P(i, 5), '#b9c4ce', 1.5) + L(...P(0, i), ...P(5, i), '#b9c4ce', 1.5)).join('') + L(...P(0, 0), ...P(5, 0), K, 3.5) + L(...P(0, 0), ...P(0, 5), K, 3.5) + rng(6).map(i => T(P(i, 0)[0], O[1] + 13, i, 11) + (i ? T(O[0] - 12, P(0, i)[1], i, 11) : '')).join('');
const dash = (x, y, w, h) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="none" stroke="${R}" stroke-width="3" stroke-dasharray="7 5"/>`;
const row = n => rng(n).map(i => i % 2 ? spoon(32 + i * 39, 62, .8) : cup(32 + i * 39, 62, 'blue', .7)).join('');
const tiles = on => grid(20, 22, 3, 4, 25, on);

module.exports = [
  { id: 'measurement/PK', title: ['Compare objects', 'المقارنة بين الأشياء'],
    learn: [['Say which is longer, shorter or taller', 'معرفة الشيء الأطول والشيء الأقصر'], ['Say which is heavier or lighter', 'معرفة الشيء الأثقل والشيء الأخف'], ['Say which holds more', 'معرفة أي وعاء يتسع أكثر'], ['Talk about day and night', 'التحدّث عن النهار والليل']],
    words: ['longer', 'heavier', 'holds-more', 'night'],
    act: ['Compare 2 things', 'نقارن بين شيئين'], need: ['2 spoons, 2 plastic bottles, cup, bowl, water', 'ملعقتان وزجاجتان من البلاستيك وكوب ووعاء وماء'], min: 10,
    steps: [
      ['Put a big spoon and a small spoon side by side. Ask: **“Which is longer?”** The big spoon.', 'ضعوا ملعقة كبيرة بجانب ملعقة صغيرة. اسألوا: **«أيهما أطول؟»** الملعقة الكبيرة أطول.', V(L(26, 10, 26, 110, K, 3, '6 6'), lie(28, 38, 180, 15), lie(28, 86, 110, 11), tick(232, 38))],
      ['Hold a full bottle and an empty bottle. Ask: **“Which is heavier?”** The full bottle.', 'احملوا زجاجة ممتلئة وزجاجة فارغة. اسألوا: **«أيهما أثقل؟»** الزجاجة الممتلئة أثقل.', V(bottle(75, 64, 1), bottle(180, 64, 0), tick(116, 64))],
      ['Fill a cup with water. Pour it into a big bowl. Ask: **“Which holds more?”** The bowl. It is not full.', 'املؤوا كوبًا بالماء، ثم صبّوه في وعاء كبير. اسألوا: **«أيهما يتسع أكثر؟»** الوعاء، لأنه لم يمتلئ.', V(glass(38, 62, .9, 1.1), arrow(70, 62, 98, 62, 'ink'), bowl(160, 60), tick(234, 62))]],
    ask: [['Which is heavier, a big balloon or a small stone? Why?', 'The stone. A bigger thing is not always heavier.'], ['أيهما أثقل: بالون كبير أم حجر صغير؟ لماذا؟', 'الحجر أثقل. الشيء الأكبر ليس دائمًا أثقل.']] },

  { id: 'measurement/K', title: ['Sort, count and compare', 'التصنيف والعدّ والمقارنة'],
    learn: [['Sort things into groups and find the total', 'تصنيف الأشياء في مجموعات وإيجاد المجموع'], ['Compare length and mass', 'المقارنة بين الأطوال والكتل'], ['Find which container holds more', 'معرفة أي وعاء يتسع أكثر'], ['Say the days of the week in order', 'ذكر أيام الأسبوع بالترتيب']],
    words: ['sort', 'group', 'total', 'more'],
    act: ['Sort the kitchen things', 'نصنّف أدوات المطبخ'], need: ['4 spoons, 3 cups, 2 plates', '4 ملاعق و3 أكواب وطبقان'], min: 5,
    steps: [
      ['Mix 4 spoons, 3 cups and 2 plates on the table. Say: **“Sort them into groups.”**', 'ضعوا 4 ملاعق و3 أكواب وطبقين على الطاولة دون ترتيب. قولوا: **«لنصنّف هذه الأشياء في مجموعات».**', V(spoon(24, 38, .75), cup(66, 32, 'blue', .72), plate(122, 34, 'green', .75), spoon(172, 34, .75), cup(218, 38, 'blue', .72), plate(40, 90, 'green', .75), spoon(92, 86, .75), cup(142, 88, 'blue', .72), spoon(194, 90, .75))],
      ['Ask: **“How many are in each group?”** There are 4 spoons, 3 cups and 2 plates.', 'اسألوا: **«كم شيئًا في كل مجموعة؟»** لدينا 4 ملاعق و3 أكواب وطبقان.', V(rng(4).map(i => spoon(16 + i * 21, 46, .75)), rng(3).map(i => cup(112 + i * 32, 46, 'blue', .6)), plate(228, 32, 'green', .72), plate(228, 66, 'green', .72), T(48, 100, 4, 26, 'red'), T(144, 100, 3, 26, 'red'), T(228, 100, 2, 26, 'red'))],
      ['Ask: **“What is the total?”** Count all the things. {4 + 3 + 2 = 9}. The total is 9.', 'اسألوا: **«ما المجموع؟»** عدّوا كل الأشياء. {4 + 3 + 2 = 9}. المجموع 9.', V(rng(4).map(i => spoon(16 + i * 21, 40, .75)), rng(3).map(i => cup(112 + i * 32, 40, 'blue', .6)), plate(228, 24, 'green', .72), plate(228, 58, 'green', .72), eq(98, '4 + 3 + 2 = 9'))]],
    ask: [['Today is Sunday. What day is tomorrow? How do you know?', 'Monday. Monday comes after Sunday.'], ['اليوم هو الأحد. ما اليوم الذي يأتي غدًا؟ كيف نعرف؟', 'الاثنين، لأن يوم الاثنين يأتي بعد يوم الأحد.']] },

  { id: 'measurement/G1', title: ['Length and time', 'الطول والوقت'],
    learn: [['Measure length with equal objects', 'قياس الطول بأشياء متساوية الطول'], ['Put lengths and heights in order', 'ترتيب الأطوال والارتفاعات'], ['Compare mass and capacity', 'المقارنة بين الكتل وبين السعات'], ['Tell the time: o’clock and half past', 'قراءة الساعة: تمامًا والنصف']],
    words: ['measure', 'length', 'unit', 'no-gaps'],
    act: ['Measure with spoons', 'نقيس بالملاعق'], need: ['spoons of the same length, a small table, a chair', 'ملاعق متساوية الطول وطاولة صغيرة وكرسي'], min: 10,
    steps: [
      ['Put the spoons along the edge of a table. Each spoon touches the next one. Leave no gaps.', 'ضعوا الملاعق على حافة الطاولة. كل ملعقة تلمس الملعقة التالية، بدون فراغات.', V(bench(20, 52, 5, 44, 56))],
      ['Ask: **“How many spoons long is the table?”** In the picture, the length is 5 spoons.', 'اسألوا: **«كم ملعقة طول الطاولة؟»** في الصورة، الطول 5 ملاعق.', V(bench(20, 58, 5, 44, 52, 1))],
      ['Measure a chair in the same way. In the picture, it is 3 spoons. Ask: **“Which is longer?”** The table: {5 > 3}.', 'قيسوا الكرسي بالطريقة نفسها. في الصورة، طوله 3 ملاعق. اسألوا: **«أيهما أطول؟»** الطاولة أطول: {5 > 3}.', V(bench(8, 50, 5, 29, 38), L(252, 50, 252, 8, K, 6), bench(166, 50, 3, 29, 38), T(80, 105, 5, 24, 'red'), T(145, 105, '>', 24, 'red'), T(210, 105, 3, 24, 'red'))]],
    ask: [['The hour hand is on 3. The minute hand is on 12. What time is it?', 'It is 3 o’clock. When the minute hand is on 12, we say o’clock.'], ['عقرب الساعات على 3، وعقرب الدقائق على 12. كم الساعة؟', 'الساعة 3 تمامًا. عندما يكون عقرب الدقائق على 12، نقول: تمامًا.']] },

  { id: 'measurement/G2', title: ['Length, money and time', 'الطول والنقود والوقت'],
    learn: [['Measure in centimeters and meters', 'القياس بالسنتيمتر والمتر'], ['Find how much longer or shorter', 'إيجاد الفرق بين طولين'], ['Count riyals and dirhams and find change', 'عدّ الريالات والدراهم وحساب الباقي'], ['Tell the time to 5 minutes', 'قراءة الساعة إلى أقرب 5 دقائق']],
    words: ['ruler', 'centimeter', 'longer', 'difference'],
    act: ['Draw and measure lines', 'نرسم خطوطًا ونقيسها'], need: ['paper, a pencil, a ruler', 'ورق وقلم رصاص ومسطرة'], min: 5,
    steps: [
      ['Ask your child to draw a line. Start at 0 on the ruler and stop at 8. The line is {8 cm} long.', 'اطلبوا من طفلكم رسم خط يبدأ عند 0 على المسطرة وينتهي عند 8. طول الخط {8 cm}.', V(L(30, 42, 190, 42, 'red', 7), ruler(30, 58, 10, 20))],
      ['Draw another line. Start at 0 and stop at 5. Ask: **“Which line is longer?”** The {8 cm} line.', 'ارسموا خطًا آخر يبدأ عند 0 وينتهي عند 5. اسألوا: **«أي خط أطول؟»** الخط الذي طوله {8 cm}.', V(L(30, 22, 190, 22, 'red', 7), L(30, 48, 130, 48, 'ink', 7), ruler(30, 64, 10, 20))],
      ['Ask: **“How much longer is it?”** Find the difference. {8 cm − 5 cm = 3 cm}', 'اسألوا: **«كم يزيد طوله على الخط الآخر؟»** نحسب الفرق: {8 cm − 5 cm = 3 cm}', V(L(50, 22, 210, 22, 'red', 7), L(50, 52, 150, 52, 'ink', 7), L(150, 14, 150, 60, 'ink', 2, '4 5'), L(210, 14, 210, 60, 'ink', 2, '4 5'), T(180, 48, 3, 22, 'red'), eq(94, '8 − 5 = 3'))]],
    ask: [['A drink costs 3 riyals. We pay 5 riyals. What is the change? Why?', 'The change is 2 riyals, because {5 − 3 = 2}.'], ['ثمن العصير 3 ريالات. دفعنا 5 ريالات. كم الباقي؟ لماذا؟', 'الباقي ريالان، لأن {5 − 3 = 2}.']] },

  { id: 'measurement/G3', title: ['Area and perimeter', 'المساحة والمحيط'],
    learn: [['Find area by multiplying', 'إيجاد المساحة بالضرب'], ['Find the perimeter of a shape', 'إيجاد محيط الشكل'], ['Measure mass and liquid volume', 'قياس الكتلة وحجم السائل'], ['Tell the time to the minute', 'قراءة الساعة بالدقائق']],
    words: ['area', 'row', 'perimeter', 'duration'],
    act: ['Measure with tiles', 'نقيس بالبلاط'], need: ['square floor tiles, 4 coins', 'أرض عليها بلاط مربع، و4 قطع نقدية'], min: 10,
    steps: [
      ['Choose a rectangle with 3 rows. Each row has 4 tiles. Put a coin on each corner.', 'اختاروا مستطيلًا من 3 صفوف، في كل صف 4 بلاطات. ضعوا قطعة نقدية عند كل زاوية.', V(at(60, 0, 1, tiles(0), [[20, 22], [120, 22], [20, 97], [120, 97]].map(q => dot(...q, 9, 'grey'))))],
      ['Ask: **“What is the area?”** Multiply the rows by the tiles in each row. {3 × 4 = 12}. The area is 12 tiles.', 'اسألوا: **«ما المساحة؟»** اضربوا عدد الصفوف في عدد البلاطات في كل صف. {3 × 4 = 12}. المساحة 12 بلاطة.', V(tiles(12), T(192, 60, '3 × 4 = 12', 20, 'red'))],
      ['Walk around the edge, one step for each tile. Ask: **“What is the perimeter?”** {4 + 3 + 4 + 3 = 14}. It is 14 steps.', 'امشوا حول المستطيل، خطوة واحدة لكل بلاطة. اسألوا: **«ما المحيط؟»** {4 + 3 + 4 + 3 = 14}. المحيط 14 خطوة.', V(grid(26, 27, 3, 4, 22), `<rect x="26" y="27" width="88" height="66" fill="none" stroke="${R}" stroke-width="6"/>`, T(70, 12, 4, 18), T(70, 108, 4, 18), T(12, 60, 3, 18), T(128, 60, 3, 18), T(196, 46, '4 + 3 + 4 + 3', 17, 'red'), T(196, 74, '= 14', 22, 'red'))]],
    ask: [['We start to read at {4:10} and finish at {4:35}. What is the duration?', '25 minutes, because {35 − 10 = 25}.'], ['بدأنا القراءة الساعة {4:10} وانتهينا الساعة {4:35}. كم مدة القراءة؟', '25 دقيقة، لأن {35 − 10 = 25}.']] },

  { id: 'measurement/G4', title: ['Units, time and area', 'الوحدات والوقت والمساحة'],
    learn: [['Convert units of length, mass and time', 'تحويل وحدات الطول والكتلة والوقت'], ['Find how long something takes', 'حساب مدة النشاط'], ['Find the area of compound shapes', 'إيجاد مساحة الأشكال المركّبة'], ['Read and make line plots with fractions', 'قراءة التمثيل بالنقاط ورسمه باستخدام الكسور']],
    words: ['schedule', 'start-time', 'end-time', 'duration'],
    act: ['Plan the evening', 'نخطّط للمساء'], need: ['paper, a pencil, a clock', 'ورق وقلم رصاص وساعة'], min: 10,
    steps: [
      ['Write a schedule. Read from {5:10} to {5:45}. Visit family from {5:45} to {7:00}.', 'اكتبوا جدول المواعيد: القراءة من {5:10} إلى {5:45}، وزيارة الأقارب من {5:45} إلى {7:00}.', V(book(42, 60, 'blue', .5), poly([[26, 95], [42, 82], [58, 95]], 'red'), box(30, 95, 24, 16, 'gold', 0), table([['start', 'end'], ['5:10', '5:45'], ['5:45', '7:00']], 76, 12, 84, 33))],
      ['Ask: **“How long do we read?”** Count on from the start time to the end time. The duration is 35 minutes.', 'اسألوا: **«كم مدة القراءة؟»** عدّوا من وقت البداية إلى وقت النهاية. المدة 35 دقيقة.', V(tl([[45, '5:10'], [215, '5:45']], [[45, 215, '35 min']], 80))],
      ['Ask: **“How many minutes is the visit?”** 1 hour is 60 minutes. Then add 15 minutes. {60 + 15 = 75}', 'اسألوا: **«كم دقيقة مدة الزيارة؟»** الساعة الواحدة 60 دقيقة، ثم نضيف 15 دقيقة. {60 + 15 = 75}', V(tl([[34, '5:45'], [170, '6:45'], [226, '7:00']], [[34, 170, '60'], [170, 226, '15']], 62), eq(106, '60 + 15 = 75', 'red', 22))]],
    ask: [['Which is longer, 2 kilometers or 1,500 meters? How do you know?', '2 kilometers, because 2 kilometers is 2,000 meters.'], ['أيهما أطول: كيلومتران أم 1,500 متر؟ كيف نعرف؟', 'كيلومتران، لأن الكيلومترين يساويان 2,000 متر.']] },

  { id: 'measurement/G5', title: ['Volume and units', 'الحجم والوحدات'],
    learn: [['Find the volume of a rectangular prism', 'إيجاد حجم متوازي المستطيلات'], ['Find the volume of composite solids', 'إيجاد حجم المجسمات المركبة'], ['Convert units, like liters to milliliters', 'تحويل الوحدات، مثل اللتر إلى المليلتر'], ['Read line plots with fractions', 'قراءة التمثيل بالنقاط مع الكسور']],
    words: ['rectangular-prism', 'layer', 'volume-solid', 'cubic-centimeter'],
    act: ['The volume of a box', 'حجم الصندوق'], need: ['a small box, a ruler', 'صندوق صغير ومسطرة'], min: 10,
    steps: [
      ['Measure a box to the nearest centimeter. In the picture: length {20 cm}, width {10 cm}, height {5 cm}.', 'قيسوا الصندوق إلى أقرب سنتيمتر. في الصورة: الطول {20 cm} والعرض {10 cm} والارتفاع {5 cm}.', V(cuboid(28, 54, 130, 33, 36, 'gold'), T(93, 104, '20 cm', 18, 'red'), T(212, 78, '10 cm', 18, 'red'), T(226, 34, '5 cm', 18, 'red'))],
      ['Think of cubes of 1 centimeter. Ask: **“How many cubes are in one layer?”** {20 × 10 = 200}', 'تخيّلوا مكعبات طول ضلعها 1 سنتيمتر. اسألوا: **«كم مكعبًا في الطبقة الواحدة؟»** {20 × 10 = 200}', V(grid(50, 6, 10, 20, 8, 200), eq(105, '20 × 10 = 200', 'red', 22))],
      ['The box has 5 layers. Ask: **“What is the volume?”** {200 × 5 = 1,000} cubic centimeters.', 'في الصندوق 5 طبقات. اسألوا: **«ما الحجم؟»** {200 × 5 = 1,000} سنتيمتر مكعب.', V(cuboid(48, 38, 130, 45, 32, 'gold'), rng(4).map(i => L(48, 47 + i * 9, 178, 47 + i * 9, K, 2) + L(178, 47 + i * 9, 210, 15 + i * 9, K, 2)), eq(105, '200 × 5 = 1,000', 'red', 22))]],
    ask: [['A bottle holds 1.5 liters. A cup holds 250 milliliters. How many cups can we fill? Why?', '6 cups. 1.5 liters is 1,500 milliliters, and {1,500 ÷ 250 = 6}.'], ['سعة الزجاجة 1.5 لتر، وسعة الكوب 250 مليلترًا. كم كوبًا يمكن أن نملأ؟ لماذا؟', '6 أكواب. 1.5 لتر يساوي 1,500 مليلتر، و{1,500 ÷ 250 = 6}.']] },

  { id: 'geometry/PK', title: ['Patterns and shapes', 'الأنماط والأشكال'],
    learn: [['Copy and continue patterns', 'نسخ الأنماط وإكمالها'], ['Name circles, triangles, squares and rectangles', 'تسمية الدائرة والمثلث والمربع والمستطيل'], ['Name solid shapes, like a cube', 'تسمية المجسمات، مثل المكعب'], ['Say where things are: in, under, behind', 'وصف مكان الأشياء: في، تحت، خلف']],
    words: ['pattern', 'continue', 'repeat', 'repeating-part'],
    act: ['Make a pattern', 'نكوّن نمطًا'], need: ['3 cups, 3 spoons', '3 أكواب و3 ملاعق'], min: 5,
    steps: [
      ['Make a pattern in a line: cup, spoon, cup, spoon.', 'كوّنوا نمطًا في صف واحد: كوب، ملعقة، كوب، ملعقة.', V(row(4))],
      ['Ask: **“What comes next?”** A cup. Your child puts the cup in its place.', 'اسألوا: **«ما التالي؟»** التالي كوب. يضع طفلكم الكوب في مكانه.', V(row(5), dash(166, 32, 44, 60))],
      ['Put the next spoon. Ask: **“Which part repeats?”** The repeating part is: cup, spoon.', 'ضعوا الملعقة التالية. اسألوا: **«ما الجزء المتكرر؟»** الجزء المتكرر هو: كوب، ملعقة.', V(row(6), rng(3).map(i => dash(11 + i * 78, 30, 72, 62)))]],
    ask: [['How are a triangle and a circle different?', 'A triangle has 3 straight sides and 3 corners. A circle is round and has no corners.'], ['ما الفرق بين المثلث والدائرة؟', 'للمثلث 3 أضلاع مستقيمة و3 أركان. أما الدائرة فليس لها أضلاع ولا أركان.']] },

  { id: 'geometry/K', title: ['Shapes and position', 'الأشكال والموقع'],
    learn: [['Name flat shapes and solid shapes', 'تسمية الأشكال المسطحة والمجسمات'], ['Join shapes to make a new shape', 'ضمّ الأشكال لتكوين شكل جديد'], ['Say where things are: above, below, left, right', 'وصف الموقع: فوق، تحت، يسار، يمين']],
    words: ['2d-shape', 'side', 'corner', 'larger-shape'],
    act: ['Make shapes from 2 triangles', 'نكوّن أشكالًا من مثلثين'], need: ['a square piece of paper, scissors for a parent', 'ورقة مربعة، ومقص يستخدمه أحد الوالدين'], min: 5,
    steps: [
      ['Fold a square paper from corner to corner. A parent cuts on the fold. Now there are 2 triangles.', 'اطووا ورقة مربعة من ركن إلى الركن المقابل. يقصّ أحد الوالدين الورقة عند خط الطي. لدينا الآن مثلثان.', V(box(14, 24, 72, 72, 'white', 0), L(14, 96, 86, 24, 'red', 3, '7 6'), arrow(98, 60, 122, 60, 'ink'), poly([[138, 24], [204, 24], [138, 90]], 'blue'), poly([[222, 34], [222, 100], [156, 100]], 'gold'))],
      ['Join the 2 triangles again. Ask: **“What shape is it?”** A square. It has 4 sides.', 'ضمّوا المثلثين مرة أخرى. اسألوا: **«ما هذا الشكل؟»** هذا مربع، وله 4 أضلاع.', V(poly([[60, 20], [140, 20], [60, 100]], 'blue'), poly([[140, 20], [140, 100], [60, 100]], 'gold'), T(195, 60, 4, 40, 'red'))],
      ['Now join them as in the picture. Ask: **“What shape is it?”** A bigger triangle. It has 3 sides.', 'الآن ضمّوا المثلثين كما في الصورة. اسألوا: **«ما هذا الشكل؟»** هذا مثلث أكبر، وله 3 أضلاع.', V(poly([[96, 20], [96, 100], [16, 100]], 'blue'), poly([[96, 20], [176, 100], [96, 100]], 'gold'), T(216, 60, 3, 40, 'red'))]],
    ask: [['How are a square and a rectangle the same?', 'Both have 4 straight sides and 4 corners.'], ['بماذا يتشابه المربع والمستطيل؟', 'لكل منهما 4 أضلاع مستقيمة و4 أركان.']] },

  { id: 'geometry/G1', title: ['Sides, vertices and turns', 'الأضلاع والرؤوس والدوران'],
    learn: [['Count the sides and vertices of a shape', 'عدّ أضلاع الشكل ورؤوسه'], ['Sort flat shapes and solids', 'تصنيف الأشكال المسطحة والمجسمات'], ['Join shapes to make new shapes', 'تركيب أشكال جديدة من أشكال أخرى'], ['Describe quarter turns and half turns', 'وصف الدوران: ربع دورة ونصف دورة']],
    words: ['2d-shape', 'side', 'vertex', 'vertices'],
    act: ['Pencil shapes', 'أشكال بالأقلام'], need: ['5 pencils of the same length', '5 أقلام متساوية الطول'], min: 5,
    steps: [
      ['Make a triangle with 3 pencils. Ask: **“How many sides and vertices?”** 3 sides and 3 vertices.', 'كوّنوا مثلثًا من 3 أقلام. اسألوا: **«كم ضلعًا؟ وكم رأسًا؟»** 3 أضلاع و3 رؤوس.', V(ngon(95, 74, 62, 3), T(205, 62, 3, 40, 'red'))],
      ['Make a square with 4 pencils. Ask: **“How many sides and vertices?”** 4 sides and 4 vertices.', 'كوّنوا مربعًا من 4 أقلام. اسألوا: **«كم ضلعًا؟ وكم رأسًا؟»** 4 أضلاع و4 رؤوس.', V(ngon(95, 60, 60, 4), T(205, 62, 4, 40, 'red'))],
      ['Make a closed shape with 5 pencils. Guess first: **“How many vertices?”** 5. The number of sides is also 5.', 'كوّنوا شكلًا مغلقًا من 5 أقلام. خمّنوا أولًا: **«كم رأسًا للشكل؟»** 5 رؤوس. عدد الأضلاع أيضًا 5.', V(ngon(95, 63, 54, 5), T(205, 62, 5, 40, 'red'))]],
    ask: [['Which can roll, a can or a box? Why?', 'A can. It has a curved surface. A box has only flat faces.'], ['أيهما يمكن أن يتدحرج: العلبة الأسطوانية أم الصندوق؟ لماذا؟', 'العلبة الأسطوانية، لأن لها سطحًا منحنيًا. أما الصندوق فكل أوجهه مسطحة.']] },

  { id: 'geometry/G2', title: ['Shapes and right angles', 'الأشكال والزوايا القائمة'],
    learn: [['Count the sides and vertices of shapes', 'عدّ أضلاع الأشكال ورؤوسها'], ['Count the faces and edges of solids', 'عدّ أوجه المجسمات وأحرفها'], ['Find right angles', 'إيجاد الزوايا القائمة']],
    words: ['angle', 'right-angle', 'right-angle-checker', 'face'],
    act: ['Find right angles', 'نبحث عن زوايا قائمة'], need: ['1 sheet of paper, a book, 2 pencils', 'ورقة واحدة وكتاب وقلمان'], min: 10,
    steps: [
      ['Fold a paper in half. Then fold it in half the other way. The folded corner is a right angle.', 'اطووا الورقة إلى نصفين، ثم اطووها إلى نصفين في الاتجاه الآخر. الزاوية عند الطيّتين زاوية قائمة.', V(box(8, 16, 64, 88, 'white', 0), L(8, 60, 72, 60, 'red', 3, '6 6'), arrow(80, 60, 100, 60, 'ink'), box(108, 38, 64, 44, 'white', 0), L(140, 38, 140, 82, 'red', 3, '6 6'), arrow(180, 60, 200, 60, 'ink'), box(210, 38, 34, 44, 'gold', 0), right(210, 38, 14, 90))],
      ['Put this corner on the corner of a book. Ask: **“Do they match?”** Yes. The book has a right angle.', 'ضعوا هذه الزاوية على زاوية كتاب. اسألوا: **«هل تتطابق الزاويتان؟»** نعم. زاوية الكتاب قائمة.', V(box(70, 12, 120, 96, 'blue', 0), box(70, 12, 44, 54, 'gold', 0), right(70, 12, 18, 90))],
      ['Make a small angle with 2 pencils. Check it with the paper. Ask: **“Is it a right angle?”** No. It is smaller.', 'كوّنوا زاوية صغيرة بقلمين، وقارنوها بزاوية الورقة. اسألوا: **«هل هي زاوية قائمة؟»** لا، هي أصغر.', V(box(80, 30, 56, 72, 'gold', 0), pen(80, 102, 200, 102, 'blue'), pen(80, 102, 172, 32, 'green'))]],
    ask: [['How many faces does a box have? How do you know?', '6 faces: the top, the bottom and 4 around it.'], ['كم وجهًا للصندوق؟ كيف نعرف؟', '6 أوجه: وجه في الأعلى، ووجه في الأسفل، و4 أوجه حوله.']] },

  { id: 'geometry/G3', title: ['Types of triangles', 'أنواع المثلثات'],
    learn: [['Name triangles by their equal sides', 'تسمية المثلثات حسب أضلاعها المتساوية'], ['Know regular and irregular polygons', 'التمييز بين المضلع المنتظم وغير المنتظم'], ['Describe quadrilaterals', 'وصف الأشكال الرباعية']],
    words: ['equilateral-triangle', 'isosceles-triangle', 'scalene', 'quadrilateral'],
    act: ['Build 3 triangles', 'نكوّن 3 مثلثات'], need: ['5 paper strips cut by a parent: {8 cm}, {8 cm}, {8 cm}, {6 cm}, {5 cm}', '5 أشرطة ورق يقصّها أحد الوالدين: {8 cm}، {8 cm}، {8 cm}، {6 cm}، {5 cm}'], min: 10,
    steps: [
      ['Make a triangle with 3 strips of {8 cm}. Ask: **“Are all sides equal?”** Yes. It is equilateral.', 'كوّنوا مثلثًا من 3 أشرطة، طول كل منها {8 cm}. اسألوا: **«هل الأضلاع متساوية؟»** نعم. هو متساوي الأضلاع.', V(tri(130, 90, 8, 8, 8, 'gold', 10.5))],
      ['Change one strip for the {5 cm} strip. Ask: **“Are 2 sides equal?”** Yes. It is isosceles.', 'ضعوا شريط {5 cm} مكان أحد الأشرطة. اسألوا: **«هل يوجد ضلعان متساويان؟»** نعم. هو متساوي الساقين.', V(tri(130, 90, 5, 8, 8, 'blue', 10.5))],
      ['Use {8 cm}, {6 cm} and {5 cm} strips. Ask: **“Are any sides equal?”** No. It is scalene.', 'استخدموا أشرطة {8 cm} و{6 cm} و{5 cm}. اسألوا: **«هل توجد أضلاع متساوية؟»** لا. هو مختلف الأضلاع.', V(tri(130, 88, 8, 6, 5, 'green', 17))]],
    ask: [['Is a square a quadrilateral? Why?', 'Yes. It has 4 straight sides.'], ['هل المربع شكل رباعي؟ لماذا؟', 'نعم، لأن له 4 أضلاع مستقيمة.']] },

  { id: 'geometry/G4', title: ['Angles and lines', 'الزوايا والمستقيمات'],
    learn: [['Measure and draw angles in degrees', 'قياس الزوايا ورسمها بالدرجات'], ['Name right, acute and obtuse angles', 'تسمية الزوايا القائمة والحادة والمنفرجة'], ['Know parallel and perpendicular lines', 'التمييز بين المستقيمات المتوازية والمتعامدة'], ['Find lines of symmetry', 'إيجاد محاور التماثل']],
    words: ['right-angle', 'acute-angle', 'obtuse-angle', 'degree'],
    act: ['Angles on a clock', 'الزوايا على الساعة'], need: ['a clock drawn on paper, 2 pencils', 'ساعة مرسومة على ورقة، وقلمان'], min: 10,
    steps: [
      ['Show 3 o’clock with 2 pencils. Ask: **“What kind of angle is it?”** A right angle, 90 degrees.', 'بيّنوا الساعة 3 تمامًا بقلمين. اسألوا: **«ما نوع الزاوية؟»** زاوية قائمة، وقياسها 90 درجة.', V(clock(80, 60, 54, 3, 0), angle(80, 60, 24, 90), T(195, 60, '90°', 32, 'red'))],
      ['Show 1 o’clock. One hour is {90 ÷ 3 = 30} degrees. Ask: **“Is it acute or obtuse?”** Acute.', 'بيّنوا الساعة الواحدة تمامًا. زاوية كل ساعة {90 ÷ 3 = 30} درجة. اسألوا: **«هل الزاوية حادة أم منفرجة؟»** حادة.', V(clock(80, 60, 54, 1, 0), angle(80, 60, 24, 30), T(195, 60, '30°', 32, 'red'))],
      ['Show 5 o’clock: {5 × 30 = 150} degrees. Ask: **“Is it acute or obtuse?”** Obtuse. It is more than 90 degrees.', 'بيّنوا الساعة 5 تمامًا: {5 × 30 = 150} درجة. اسألوا: **«هل الزاوية حادة أم منفرجة؟»** منفرجة، لأنها أكبر من 90 درجة.', V(clock(80, 60, 54, 5, 0), angle(80, 60, 24, 150), T(195, 60, '150°', 32, 'red'))]],
    ask: [['How many lines of symmetry does a square have? Where are they?', '4 lines: 2 through the middle of the sides and 2 through the corners.'], ['كم محور تماثل للمربع؟ أين هي؟', '4 محاور: محوران يمرّان بمنتصف الأضلاع، ومحوران يمرّان بالرؤوس.']] },

  { id: 'geometry/G5', title: ['Coordinates and shapes', 'الإحداثيات والأشكال'],
    learn: [['Read and plot points, like {(4, 3)}', 'قراءة النقاط وتمثيلها، مثل {(4, 3)}'], ['Sort shapes by their sides and angles', 'تصنيف الأشكال حسب أضلاعها وزواياها'], ['Measure and calculate angles', 'قياس الزوايا وحسابها']],
    words: ['origin', 'x-coordinate', 'y-coordinate', 'coordinates'],
    act: ['Dates on a grid', 'التمر على الشبكة'], need: ['paper, a pencil, a ruler, 2 dates (the fruit)', 'ورق وقلم رصاص ومسطرة وتمرتان'], min: 10,
    steps: [
      ['Draw a grid. Number the lines from 0 to 5, across and up. The point at 0 is the origin.', 'ارسموا شبكة، ورقّموا خطوطها من 0 إلى 5 أفقيًا ورأسيًا. النقطة عند 0 هي نقطة الأصل.', V(quad(), dot(...P(0, 0), 6, 'red'), T(212, 60, '(0, 0)', 24, 'red'))],
      ['Put a date on a point: from the origin, 4 right and 3 up. Ask: **“What are its coordinates?”** {(4, 3)}', 'ضعوا تمرة على نقطة: من نقطة الأصل، 4 خطوات إلى اليمين و3 خطوات إلى الأعلى. اسألوا: **«ما إحداثيات هذه النقطة؟»** {(4, 3)}', V(quad(), arrow(...P(0, 0), ...P(4, 0)), arrow(...P(4, 0), P(4, 3)[0], P(4, 3)[1] + 9), at(...P(4, 3), .62, things('date', 1, 0, 0)), T(212, 60, '(4, 3)', 24, 'red'))],
      ['Say: **“Put a date at {(3, 4)}. Is it the same place?”** No. Now we go 3 right and 4 up.', 'قولوا: **«ضعوا تمرة عند {(3, 4)}. هل هو المكان نفسه؟»** لا. الآن نتحرك 3 خطوات إلى اليمين و4 خطوات إلى الأعلى.', V(quad(), at(...P(4, 3), .62, things('date', 1, 0, 0)), at(...P(3, 4), .62, things('date', 1, 0, 0, 5, 'red')), T(212, 78, '(4, 3)', 24), T(212, 38, '(3, 4)', 24, 'red'))]],
    ask: [['Is every square a rectangle? Why?', 'Yes. A rectangle has 4 right angles, and every square has 4 right angles.'], ['هل كل مربع مستطيل؟ لماذا؟', 'نعم. للمستطيل 4 زوايا قائمة، ولكل مربع 4 زوايا قائمة.']] }
];
