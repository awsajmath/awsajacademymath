// Family pages: Grade 4 units.
const { V, T, eq, L, box, dot, poly, FR, sec, bar, grid, things, dish, coin, note, tag, card, cards, bm, arrow, right, at, rng } = require('../draw.js');
const K = '#1d2a3a', RED = '#d62839';
const car = (x, y, c, s = 1) => at(x, y, s, `<path d="M-46 14v-14q0-6 8-7l12-2 12-15h26l14 15 14 3q6 1 6 8v12z" fill="${c}" stroke="${K}" stroke-width="4" stroke-linejoin="round"/>`, `<path d="M-15 -8l8-9h8v9zM7 -17h6l8 9h-14z" fill="#fff" stroke="${K}" stroke-width="2.5"/>`, dot(-25, 15, 8, 'grey'), dot(26, 15, 8, 'grey'));
const plateOf = (x, y, n) => dish(x, y, 29) + at(x, y, .62, things('date', Math.ceil(n / 2), -12 * (Math.ceil(n / 2) - 1), -14, 5), things('date', Math.floor(n / 2), -12 * (Math.floor(n / 2) - 1), 14, 5));
const bottle = (x, y, s = 1) => at(x, y, s, `<path d="M-6 -30h12v9q9 4 9 13v34q0 4-4 4h-22q-4 0-4-4v-34q0-9 9-13z" fill="#a9d2f5" stroke="${K}" stroke-width="3.5" stroke-linejoin="round"/>`, box(-7, -36, 14, 7, 'blue', 2));
const sock = (x, y, c) => at(x, y, .8, `<path d="M-8 -20h17v23l-3 6-14 11q-9 5-14-2-3-6 4-11l10-9z" fill="${c}" stroke="${K}" stroke-width="3.5" stroke-linejoin="round"/>`, `<path d="M-8 -12h17" stroke="${c === K ? '#fff' : K}" stroke-width="3"/>`);
const shoe = (x, y, c) => at(x, y, .8, `<path d="M-21 -12q7 5 13 0l9 9 16 4q6 2 6 11h-44z" fill="${c}" stroke="${K}" stroke-width="3.5" stroke-linejoin="round"/>`, `<path d="M-19 7h40" stroke="${c === K ? '#fff' : K}" stroke-width="2.5"/>`);
const W = '#fff';
// the two-way table of socks and shoes; hot = [row, column] cells in red
const socks = (x, y, cw, ch, hot = [], shade) => rng(3).map(r => rng(3).map(c => `<rect x="${x + c * cw}" y="${y + r * ch}" width="${cw}" height="${ch}" fill="${shade === c && r ? '#ffd66b' : r && c ? '#fff' : '#dbe6f3'}" stroke="${K}" stroke-width="2.5"/>`).join('')).join('')
  + [K, W].map((c, i) => `<circle cx="${x + (i + 1.5) * cw}" cy="${y + ch / 2}" r="${ch * .3}" fill="${c}" stroke="${K}" stroke-width="2.5"/>`).join('') + at(x + cw / 2 + 4, y + ch * 1.5 - 1, ch / 46, sock(0, 0, '#a9d2f5')) + at(x + cw / 2, y + ch * 2.5, ch / 40, shoe(0, 0, '#a9d2f5'))
  + [[4, 6], [5, 2]].map((r, i) => r.map((v, j) => T(x + (j + 1.5) * cw, y + (i + 1.5) * ch + 1, v, 20, hot.some(h => h[0] === i && h[1] === j) ? 'red' : 'ink')).join('')).join('');
const sp = (x1, y1, x2, y2, c = 'ink') => { const a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI, m = Math.hypot(x2 - x1, y2 - y1); return `<g transform="translate(${x1} ${y1}) rotate(${a.toFixed(1)})"><path d="M5 0h${m - 14}" stroke="${c === 'red' ? RED : K}" stroke-width="3.5" stroke-linecap="round"/><ellipse cx="${m - 10}" cy="0" rx="7" ry="4.5" fill="#dfe5ea" stroke="${c === 'red' ? RED : K}" stroke-width="2.5"/></g>`; };
// n squares in a row, made of spoons, side u; the last `hot` squares' new spoons in red
const spoons = (n, x, y, u, hot = 0) => sp(x, y + u, x, y) + rng(n).map(i => { const c = i >= n - hot ? 'red' : 'ink', X = x + i * u; return sp(X, y, X + u, y, c) + sp(X, y + u, X + u, y + u, c) + sp(X + u, y + u, X + u, y, c); }).join('');
const tree = (x, half) => half ? poly([[x, 14], [x + 28, 50], [x + 15, 50], [x + 40, 86], [x + 9, 86], [x + 9, 106], [x, 106]], 'green') : poly([[x, 14], [x + 28, 50], [x + 15, 50], [x + 40, 86], [x + 9, 86], [x + 9, 106], [x - 9, 106], [x - 9, 86], [x - 40, 86], [x - 15, 50], [x - 28, 50]], 'green');

module.exports = [
  { id: 'G4.NBT.1', title: ['Place Value', 'القيمة المنزلية'],
    learn: [['Read and write numbers to {1,000,000}', 'قراءة الأعداد وكتابتها حتى {1,000,000}'], ['Compare and order large numbers', 'مقارنة الأعداد الكبيرة وترتيبها'], ['Round to the nearest 10, 100 or {1,000}', 'التقريب إلى أقرب 10 أو 100 أو {1,000}']],
    pics: { value: V([['H', 3], ['T', 5], ['O', 2]].map(([h, n], i) => [box(55 + i * 50, 8, 50, 26, '#dbe6f3', 0), T(80 + i * 50, 22, h, 15), box(55 + i * 50, 34, 50, 40, 'white', 0), T(80 + i * 50, 55, n, 26, i === 1 ? 'red' : undefined)]), eq(98, '50', 'red', 26)) },
    words: ['digit', 'value', 'compare', 'nearest'],
    act: ['Build big numbers', 'نكوّن أعدادًا كبيرة'], need: ['6 small pieces of paper, pencil', '6 أوراق صغيرة وقلم رصاص'], min: 5,
    steps: [
      ['Write one digit on each paper. Make {352,684}. Ask: **“Can you read this number?”** Three hundred fifty-two thousand, six hundred eighty-four.', 'اكتبوا رقمًا واحدًا على كل ورقة. كوّنوا العدد {352,684}. اسألوا: **«كيف نقرأ هذا العدد؟»** ثلاثمئة واثنان وخمسون ألفًا وستمئة وأربعة وثمانون.', V(big('352684'))],
      ['Point to the digit 5. Ask: **“What is the value of the 5?”** Its value is {50,000}.', 'أشيروا إلى الرقم 5. اسألوا: **«ما قيمة الرقم 5؟»** قيمته {50,000}.', V(big('352684', 1, 40), arrow(68, 88, 68, 70), T(68, 103, '50,000', 24, 'red'))],
      ['Move the papers. Ask: **“What is the greatest number we can make?”** Put the greatest digit first: {865,432}.', 'غيّروا ترتيب الأوراق. اسألوا: **«ما أكبر عدد يمكن تكوينه؟»** نبدأ بأكبر رقم: {865,432}.', V(big('865432', -1, 38), eq(94, '865,432', 'red', 28))]],
    ask: [['Round {352,684} to the nearest {1,000}. How do you know?', '{353,000}. The number is closer to {353,000} than to {352,000}.'], ['قرّبوا العدد {352,684} إلى أقرب {1,000}. كيف نعرف؟', '{353,000}. العدد أقرب إلى {353,000} منه إلى {352,000}.']] },

  { id: 'G4.NBT.2', title: ['Addition and Subtraction', 'الجمع والطرح'],
    learn: [['Add and subtract large numbers', 'جمع الأعداد الكبيرة وطرحها'], ['Round the numbers to estimate the answer', 'تقريب الأعداد لتقدير الناتج'], ['Use addition to check subtraction', 'استخدام الجمع للتحقق من الطرح']],
    words: ['difference', 'inverse', 'sum', 'estimate'],
    act: ['Compare two cars', 'نقارن بين سيارتين'], need: ['paper, pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Draw two cars. Write the prices: {48,700} riyals and {36,200} riyals.', 'ارسموا سيارتين. اكتبوا السعرين: {48,700} ريال و{36,200} ريال.', V(car(68, 42, '#ffd66b', 1.1), car(192, 42, '#a9d2f5', 1.1), tag(68, 94, 'QR 48,700', 108), tag(192, 94, 'QR 36,200', 108))],
      ['Ask: **“What is the difference between the prices?”** Subtract on paper. The difference is {12,500} riyals.', 'اسألوا: **«ما الفرق بين السعرين؟»** اطرحوا على الورق. الفرق {12,500} ريال.', V(sums(['48,700', '− 36,200', '12,500']))],
      ['Ask: **“How can we check?”** Use the inverse operation: add. The sum is {48,700}, so the answer is right.', 'اسألوا: **«كيف نتحقق من الناتج؟»** نستخدم العملية العكسية، وهي الجمع. المجموع {48,700}، إذن الناتج صحيح.', V(sums(['36,200', '+ 12,500', '48,700']))]],
    ask: [['About how much do the two cars cost together? How can you estimate?', 'About {85,000} riyals. Round to the nearest {1,000}, then add: {49,000 + 36,000 = 85,000}.'], ['كم ثمن السيارتين معًا تقريبًا؟ كيف نقدّر المجموع؟', 'نحو {85,000} ريال. نقرّب إلى أقرب {1,000} ثم نجمع: {49,000 + 36,000 = 85,000}.']] },

  { id: 'G4.OA.1', title: ['Factors and Multiples', 'العوامل والمضاعفات'],
    learn: [['Find factors and prime numbers', 'إيجاد العوامل والأعداد الأولية'], ['Multiply and divide by 10, 100 and {1,000}', 'الضرب في 10 و100 و{1,000} والقسمة عليها'], ['Compare: 3 times as many', 'المقارنة: 3 أمثال العدد']],
    words: ['factor', 'factor-pair', 'prime', 'times-as-many'],
    act: ['Beans in equal rows', 'صفوف متساوية'], need: ['12 beans, or small things', '12 حبة فاصوليا أو أشياء صغيرة'], min: 5,
    steps: [
      ['Put 12 beans in 2 equal rows. There are 6 in each row. Say: **“2 and 6 are factors of 12.”**', 'ضعوا 12 حبة في صفين متساويين. في كل صف 6 حبات. قولوا: **«2 و6 من عوامل 12».**', V(things('bean', 12, 70, 28, 6), eq(96, '2 × 6 = 12'))],
      ['Ask: **“Can we make other equal rows?”** Yes. For example, 3 rows of 4, or 1 row of 12.', 'اسألوا: **«هل يمكن تكوين صفوف متساوية أخرى؟»** نعم. مثلًا: 3 صفوف من 4 حبات، أو صف واحد من 12 حبة.', V(things('bean', 12, 24, 13, 4, undefined, 24, 20), T(192, 38, '3 × 4 = 12', 22, 'red'), L(8, 68, 252, 68, 'grey', 3), things('bean', 12, 20, 84, 12, undefined, 20), T(130, 106, '1 × 12 = 12', 22, 'red'))],
      ['Take 7 beans. Ask: **“Which equal rows can we make?”** 1 row of 7, or 7 rows of 1. So 7 is prime.', 'خذوا 7 حبات. اسألوا: **«ما الصفوف المتساوية الممكنة؟»** صف واحد من 7 حبات، أو 7 صفوف من حبة واحدة. إذن 7 عدد أولي.', V(things('bean', 7, 58, 40, 7), eq(88, '1 × 7 = 7'))]],
    ask: [['Plate A has 4 dates. Plate B has 20. How many times as many are on plate B?', '5 times as many, because {5 × 4 = 20}.'], ['في الطبق الأول 4 تمرات، وفي الطبق الثاني 20 تمرة. كم مرة يساوي عدد تمرات الطبق الثاني عدد تمرات الطبق الأول؟', '5 مرات، لأن {5 × 4 = 20}.']] },

  { id: 'G4.NBT.3', title: ['Multiply and Divide Large Numbers', 'ضرب الأعداد الكبيرة وقسمتها'],
    learn: [['Multiply large numbers, like {135 × 4}', 'ضرب الأعداد الكبيرة، مثل {135 × 4}'], ['Multiply two 2-digit numbers, like {23 × 14}', 'ضرب عددين من رقمين، مثل {23 × 14}'], ['Divide, and find the remainder', 'القسمة وإيجاد باقي القسمة']],
    words: ['break-apart', 'partial-product', 'divide', 'remainder'],
    act: ['Plan a family trip', 'نخطط لرحلة عائلية'], need: ['paper, pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['Draw 4 tickets. Each ticket costs 135 riyals. Ask: **“How can we find the total?”** Multiply 135 by 4.', 'ارسموا 4 تذاكر. ثمن كل تذكرة 135 ريالًا. اسألوا: **«كيف نجد المجموع؟»** نضرب 135 في 4.', V(rng(4).map(i => tag(76 + i % 2 * 108, 26 + Math.floor(i / 2) * 36, 'QR 135', 92)), eq(101, '135 × 4 = ?', 'ink'))],
      ['Break 135 apart: 100, 30 and 5. Multiply each part by 4. Then add. The total is 540 riyals.', 'جزّئوا العدد 135 إلى 100 و30 و5. اضربوا كل جزء في 4، ثم اجمعوا. المجموع 540 ريالًا.', V(T(24, 58, '×4', 20), [[42, 90, '100', '400', 'gold'], [132, 66, '30', '120', 'blue'], [198, 54, '5', '20', 'green']].map(([x, w, a, b, c]) => T(x + w / 2, 18, a, 19) + box(x, 34, w, 46, c, 0) + T(x + w / 2, 58, b, 20)), eq(103, '400 + 120 + 20 = 540', 'red', 21))],
      ['We save the 540 riyals in 3 months, the same each month. Ask: **“How much each month?”** 180 riyals.', 'نوفّر 540 ريالًا في 3 أشهر. نوفّر المبلغ نفسه كل شهر. اسألوا: **«كم نوفّر في كل شهر؟»** 180 ريالًا.', V(T(130, 14, '540', 20), `<path d="M20 36v-8h220v8" fill="none" stroke="${K}" stroke-width="3"/>`, rng(3).map(i => box(20 + i * 220 / 3, 42, 220 / 3, 34, ['gold', 'blue', 'green'][i], 0) + T(20 + (i + .5) * 220 / 3, 60, '180', 19)), eq(101, '540 ÷ 3 = 180'))]],
    ask: [['Share 75 dates equally on 4 plates. How many on each plate? How many are left over?', '18 on each plate and 3 left over, because {4 × 18 = 72} and {75 − 72 = 3}.'], ['نوزّع 75 تمرة بالتساوي على 4 أطباق. كم تمرة في كل طبق؟ وكم تمرة تبقى؟', 'في كل طبق 18 تمرة، وتبقى 3 تمرات، لأن {4 × 18 = 72} و{75 − 72 = 3}.']] },

  { id: 'G4.NF.1', title: ['Fractions: Add and Subtract', 'الكسور: الجمع والطرح'],
    learn: [['Find equivalent fractions, like {1/2 = 4/8}', 'إيجاد كسور متكافئة، مثل {1/2 = 4/8}'], ['Compare and order fractions', 'مقارنة الكسور وترتيبها'], ['Add and subtract fractions', 'جمع الكسور وطرحها']],
    words: ['equivalent', 'sum', 'improper-fraction', 'mixed-number'],
    act: ['Fold and color', 'نطوي الورق ونلوّن'], need: ['2 strips of paper, a crayon', 'شريطان من الورق وقلم تلوين'], min: 10,
    steps: [
      ['Fold a strip in half 3 times. Open it: 8 equal parts. Color 4. Ask: **“Is {4/8} equal to {1/2}?”** Yes.', 'اطووا الشريط من المنتصف 3 مرات. افتحوه: 8 أجزاء متساوية. لوّنوا 4 أجزاء. اسألوا: **«هل {4/8} و{1/2} متساويان؟»** نعم.', V(bar(18, 14, 224, 36, 8, 4), FR(98, 86, 4, 8), T(130, 86, '=', 26, 'red'), FR(162, 86, 1, 2))],
      ['Color 1 more part. Ask: **“How much is colored now?”** {4/8 + 1/8 = 5/8}', 'لوّنوا جزءًا آخر. اسألوا: **«ما الكسر الملوّن الآن؟»** {4/8 + 1/8 = 5/8}', V(bar(18, 14, 224, 36, 8, 5), FR(62, 86, 4, 8, 'ink'), T(96, 86, '+', 26), FR(130, 86, 1, 8, 'ink'), T(164, 86, '=', 26), FR(198, 86, 5, 8))],
      ['Fold the other strip too. Color 6 parts. Ask: **“What is the sum?”** {5/8 + 6/8 = 11/8}, or {1 3/8}.', 'اطووا الشريط الآخر أيضًا. لوّنوا 6 أجزاء. اسألوا: **«ما المجموع؟»** {5/8 + 6/8 = 11/8}، أي {1 3/8}.', V(bar(18, 6, 224, 22, 8, 5), bar(18, 34, 224, 22, 8, 6, 'blue'), FR(35, 90, 5, 8, 'ink', 22), T(62, 90, '+', 22), FR(89, 90, 6, 8, 'ink', 22), T(116, 90, '=', 22), FR(152, 90, 11, 8, 'red', 22), T(188, 90, '=', 22), T(210, 90, 1, 28, 'red'), FR(233, 90, 3, 8, 'red', 22))]],
    ask: [['Which is greater, {3/4} or {5/8}? Why?', '{3/4}, because {3/4 = 6/8} and {6/8} is more than {5/8}.'], ['أيهما أكبر: {3/4} أم {5/8}؟ لماذا؟', '{3/4}، لأن {3/4 = 6/8} و{6/8} أكبر من {5/8}.']] },

  { id: 'G4.NF.2', title: ['Multiply Fractions', 'ضرب الكسور'],
    learn: [['Multiply a fraction by a whole number, like {3 × 1/4 = 3/4}', 'ضرب كسر في عدد صحيح، مثل {3 × 1/4 = 3/4}'], ['Find a fraction of an amount', 'إيجاد كسر من كمية'], ['Find the whole when we know one part', 'إيجاد الكل عندما نعرف جزءًا منه']],
    words: ['unit-fraction', 'equal-parts', 'numerator', 'whole'],
    act: ['Share the dates', 'نوزّع التمر'], need: ['20 dates, 4 plates', '20 تمرة و4 أطباق'], min: 5,
    steps: [
      ['Share 20 dates equally on 4 plates. Ask: **“What is {1/4} of 20?”** One plate: 5 dates.', 'وزّعوا 20 تمرة بالتساوي على 4 أطباق. اسألوا: **«كم {1/4} العدد 20؟»** طبق واحد: 5 تمرات.', V(rng(4).map(i => plateOf(33 + i * 64.6, 38, 5)), eq(92, '20 ÷ 4 = 5'))],
      ['Put 3 plates together. Ask: **“What is {3/4} of 20?”** 3 plates: {3 × 5 = 15}.', 'ضعوا 3 أطباق معًا. اسألوا: **«كم {3/4} العدد 20؟»** 3 أطباق: {3 × 5 = 15}.', V(rng(3).map(i => plateOf(33 + i * 62, 34, 5)), plateOf(228, 34, 5), `<path d="M6 62v8h180v-8" fill="none" stroke="${RED}" stroke-width="3.5"/>`, T(96, 95, '3 × 5 = 15', 24, 'red'))],
      ['Put 6 dates on one plate. Say: **“This is {1/3} of my dates. How many dates do I have?”** {3 × 6 = 18}', 'ضعوا 6 تمرات في طبق واحد. قولوا: **«هذا {1/3} التمر الذي لديّ. كم تمرة لديّ؟»** {3 × 6 = 18}', V(plateOf(50, 38, 6), dish(130, 38, 29), T(130, 39, '?', 26), dish(210, 38, 29), T(210, 39, '?', 26), eq(94, '3 × 6 = 18'))]],
    ask: [['We eat {1/4} of a loaf of bread each day. How much do we eat in 3 days? Why?', '{3/4} of a loaf, because {1/4 + 1/4 + 1/4 = 3/4}.'], ['نأكل {1/4} رغيف خبز كل يوم. كم نأكل في 3 أيام؟ لماذا؟', '{3/4} رغيف، لأن {1/4 + 1/4 + 1/4 = 3/4}.']] },

  { id: 'G4.NF.3', title: ['Decimals', 'الأعداد العشرية'],
    learn: [['Write fractions as decimals, like {3/10 = 0.3}', 'كتابة الكسور أعدادًا عشرية، مثل {3/10 = 0.3}'], ['Compare and order decimals', 'مقارنة الأعداد العشرية وترتيبها'], ['Write money with a decimal point', 'كتابة المبالغ باستخدام الفاصلة العشرية']],
    words: ['decimal-point', 'tenths', 'hundredths', 'dirham'],
    act: ['Write the money', 'نكتب المبلغ'], need: ['3 one-riyal notes, a 50 dirham coin, a 25 dirham coin (or draw them)', '3 أوراق من فئة ريال واحد، وقطعة 50 درهمًا، وقطعة 25 درهمًا (أو ارسموها)'], min: 5,
    steps: [
      ['Put 3 riyals and the 50 dirham coin together. Ask: **“How do we write this?”** {3.50} riyals.', 'ضعوا 3 ريالات مع قطعة 50 درهمًا. اسألوا: **«كيف نكتب هذا المبلغ؟»** {3.50} ريال.', V(money(50), eq(90, 'QR 3.50', 'red', 28))],
      ['Take away the 50 dirham coin. Put 25 dirhams in its place. Ask: **“How do we write this?”** {3.25} riyals.', 'أبعدوا قطعة 50 درهمًا، وضعوا مكانها قطعة 25 درهمًا. اسألوا: **«كيف نكتب هذا المبلغ؟»** {3.25} ريال.', V(money(25), eq(90, 'QR 3.25', 'red', 28))],
      ['Ask: **“Which is more, {3.50} or {3.25}?”** The riyals are the same. 5 tenths is more than 2 tenths, so {3.50} is more.', 'اسألوا: **«أيهما أكبر: {3.50} أم {3.25}؟»** عدد الريالات متساوٍ. 5 أجزاء من عشرة أكبر من جزأين من عشرة، إذن {3.50} أكبر.', V(dec('3.50', 48), T(130, 60, '>', 34, 'red'), dec('3.25', 188))]],
    ask: [['Which is more, {0.6} or {0.45}? How do you know?', '{0.6} is more. {0.6 = 0.60}, and 60 hundredths is more than 45 hundredths.'], ['أيهما أكبر: {0.6} أم {0.45}؟ كيف نعرف؟', '{0.6} أكبر، لأن {0.6 = 0.60}، و60 جزءًا من مئة أكبر من 45 جزءًا من مئة.']] },

  { id: 'G4.G.1', title: ['Shape: Lines and Angles', 'الأشكال: المستقيمات والزوايا'],
    learn: [['Name angles: acute, right and obtuse', 'تسمية الزوايا: الحادة والقائمة والمنفرجة'], ['Measure and draw angles in degrees', 'قياس الزوايا ورسمها بالدرجات'], ['Find parallel and perpendicular lines', 'التعرّف على المستقيمات المتوازية والمتعامدة'], ['Find a missing angle on a straight line', 'إيجاد زاوية مجهولة على خط مستقيم']],
    pics: { degree: V(L(20, 82, 240, 82), L(20, 82, 240, 76), T(130, 40, '1°', 36, 'red')) },
    words: ['degree', 'right-angle', 'acute-angle', 'obtuse-angle'],
    act: ['Paper angles', 'زوايا من الورق'], need: ['2 sheets of paper', 'ورقتان'], min: 5,
    steps: [
      ['Look at one corner of the paper. Ask: **“How many degrees is this angle?”** 90 degrees. It is a right angle.', 'انظروا إلى إحدى زوايا الورقة. اسألوا: **«كم درجة قياس هذه الزاوية؟»** 90 درجة. إنها زاوية قائمة.', V(box(65, 12, 130, 94, 'white', 0), right(65, 106, 20), T(114, 78, '90°', 26, 'red'))],
      ['Fold the corner so its two sides meet. Ask: **“What is each angle now?”** {90 ÷ 2 = 45} degrees. It is acute.', 'اطووا الزاوية حتى يلتقي ضلعاها. اسألوا: **«كم قياس كل زاوية الآن؟»** {90 ÷ 2 = 45} درجة. إنها زاوية حادة.', V(poly([[82, 110], [82, 12], [180, 12], [180, 110]], 'white'), L(84, 108, 178, 14, 'red', 3.5, '7 7'), T(146, 90, '45°', 21, 'red'), T(108, 42, '45°', 21, 'red'))],
      ['Put it next to a corner of the other sheet. Ask: **“What is the angle now?”** {90 + 45 = 135} degrees. It is obtuse.', 'ضعوها بجانب زاوية الورقة الأخرى. اسألوا: **«كم قياس الزاوية الآن؟»** {90 + 45 = 135} درجة. إنها زاوية منفرجة.', V(poly([[125, 108], [225, 108], [225, 16], [125, 16]], 'white'), poly([[125, 108], [125, 16], [33, 16]], 'gold'), `<path d="M157 108A32 32 0 0 0 102.4 85.4" fill="none" stroke="${RED}" stroke-width="4"/>`, T(182, 60, '90°', 21), T(100, 42, '45°', 19), T(46, 88, '135°', 26, 'red'))]],
    ask: [['Two angles make a straight line. One is 130 degrees. What is the other? Why?', '50 degrees, because a straight line is 180 degrees and {180 − 130 = 50}.'], ['زاويتان متجاورتان على خط مستقيم. قياس الأولى 130 درجة. كم قياس الأخرى؟ لماذا؟', '50 درجة، لأن مجموع الزاويتين على خط مستقيم 180 درجة، و{180 − 130 = 50}.']] },

  { id: 'G4.G.2', title: ['Position and Direction', 'الموقع والاتجاه'],
    learn: [['Line of symmetry: two matching halves', 'محور التماثل يقسم الشكل إلى نصفين متطابقين'], ['Find all the lines of symmetry in a shape', 'إيجاد كل محاور التماثل في الشكل'], ['Complete a shape when we see one half', 'إكمال شكل عندما نرى نصفه فقط']],
    words: ['line-of-symmetry', 'vertical', 'horizontal', 'diagonal'],
    act: ['Fold and cut a tree', 'نطوي الورق ونقصّ شجرة'], need: ['paper, a paper square, pencil, scissors (for a parent)', 'ورقة، وورقة مربعة، وقلم رصاص، ومقص يستخدمه أحد الوالدين'], min: 10,
    steps: [
      ['Fold a sheet of paper in half. Your child draws half a tree on the fold. A parent cuts it out.', 'اطووا ورقة إلى نصفين. يرسم طفلكم نصف شجرة عند خط الطي. ثم يقصّها أحد الوالدين.', V(box(98, 6, 70, 108, 'white', 0), tree(98, 1), L(98, 8, 98, 112, 'red', 4, '8 7'))],
      ['Open the tree. Ask: **“Where is the line of symmetry?”** It is the fold. The two halves match.', 'افتحوا الشجرة. اسألوا: **«أين محور التماثل؟»** هو خط الطي. النصفان متطابقان.', V(tree(130), L(130, 5, 130, 115, 'red', 4, '8 7'))],
      ['Fold the paper square. Ask: **“How many lines of symmetry does it have?”** 4: one vertical, one horizontal and two diagonals.', 'اطووا الورقة المربعة. اسألوا: **«كم محور تماثل للمربع؟»** 4 محاور: محور رأسي ومحور أفقي وقطران.', V(poly([[56, 12], [152, 12], [152, 108], [56, 108]], 'blue'), L(104, 5, 104, 115, 'red', 3.5, '7 6'), L(49, 60, 159, 60, 'red', 3.5, '7 6'), L(50, 6, 158, 114, 'red', 3.5, '7 6'), L(158, 6, 50, 114, 'red', 3.5, '7 6'), T(206, 60, 4, 44, 'red'))]],
    ask: [['Is the diagonal of a long rectangle a line of symmetry? How can you check?', 'No. When we fold on the diagonal, the two halves do not match.'], ['هل القطر محور تماثل لمستطيل طويل؟ كيف نتأكد؟', 'لا. عندما نطوي الورقة على القطر، لا ينطبق النصفان أحدهما على الآخر.']] },

  { id: 'G4.MD.1', title: ['Perimeter and Area', 'المحيط والمساحة'],
    learn: [['**Perimeter:** the distance around a shape', '**المحيط:** المسافة حول الشكل'], ['**Area:** the squares inside a shape', '**المساحة:** عدد المربعات داخل الشكل'], ['Find the area of a compound shape', 'إيجاد مساحة شكل مركّب']],
    words: ['length', 'area', 'perimeter', 'compound-shape'],
    act: ['Measure with floor tiles', 'نقيس ببلاط الأرض'], need: ['floor tiles, or squares on paper', 'بلاط الأرض أو مربعات على ورقة'], min: 5,
    steps: [
      ['Choose a rectangle 5 tiles long and 3 tiles wide. Ask: **“What is the area?”** {5 × 3 = 15} tiles.', 'اختاروا مستطيلًا طوله 5 بلاطات وعرضه 3 بلاطات. اسألوا: **«ما المساحة؟»** {5 × 3 = 15} بلاطة.', V(grid(70, 7, 3, 5, 25, 15), eq(103, '5 × 3 = 15'))],
      ['Walk around it. Count the tile sides. Ask: **“What is the perimeter?”** {5 + 3 + 5 + 3 = 16} tile sides.', 'امشوا حوله وعدّوا أضلاع البلاط. اسألوا: **«ما المحيط؟»** {5 + 3 + 5 + 3 = 16} ضلعًا.', V(grid(85, 19, 3, 5, 18, 0), `<rect x="85" y="19" width="90" height="54" fill="none" stroke="${RED}" stroke-width="5"/>`, T(130, 8, 5, 16), T(190, 47, 3, 16), T(70, 47, 3, 16), T(130, 84, 5, 16), eq(107, '5 + 3 + 5 + 3 = 16', 'red', 21))],
      ['Add a square 2 tiles long and 2 tiles wide. Ask: **“What is the total area?”** {15 + 4 = 19} tiles.', 'أضيفوا مربعًا طوله بلاطتان وعرضه بلاطتان. اسألوا: **«ما المساحة الكلية؟»** {15 + 4 = 19} بلاطة.', V(grid(42, 7, 3, 5, 25, 15), grid(167, 32, 2, 2, 25, 4, 'blue'), eq(103, '15 + 4 = 19'))]],
    ask: [['A rectangle is 6 tiles long and 2 tiles wide. A square has sides of 4 tiles. Which has more area?', 'The square, because {4 × 4 = 16} and {6 × 2 = 12}.'], ['مستطيل طوله 6 بلاطات وعرضه بلاطتان، ومربع طول ضلعه 4 بلاطات. أيهما أكبر مساحة؟', 'المربع، لأن {4 × 4 = 16} و{6 × 2 = 12}.']] },

  { id: 'G4.MD.2', title: ['Statistics', 'الإحصاء'],
    learn: [['Read tables and two-way tables', 'قراءة الجداول والجداول ذات الاتجاهين'], ['Read a schedule: when we leave and arrive', 'قراءة جدول المواعيد: وقت المغادرة ووقت الوصول'], ['Find an unknown part of an angle', 'إيجاد جزء مجهول من زاوية']],
    words: ['two-way-table', 'row', 'column', 'angle'],
    act: ['A table of socks and shoes', 'جدول الجوارب والأحذية'], need: ['black and white socks and shoes, paper, pencil', 'جوارب وأحذية سوداء وبيضاء، وورق وقلم رصاص'], min: 10,
    steps: [
      ['Count the pairs of black and white socks and shoes at home. The picture shows an example.', 'عدّوا أزواج الجوارب والأحذية السوداء والبيضاء في البيت. في الصورة مثال.', V([[60, 32, sock, K, 4], [178, 32, sock, W, 6], [60, 90, shoe, K, 5], [178, 90, shoe, W, 2]].map(([x, y, f, c, n]) => f(x - 28, y, c) + f(x + 6, y, c) + T(x + 42, y, n, 26, 'red')))],
      ['Put the numbers in a two-way table. Ask about the example: **“How many pairs of white socks are there?”** 6 pairs.', 'اكتبوا الأعداد في جدول ذي اتجاهين. اسألوا عن المثال: **«كم زوجًا من الجوارب البيضاء؟»** 6 أزواج.', V(socks(40, 6, 60, 36, [[0, 1]]))],
      ['Look at the black column. Ask: **“How many black pairs altogether?”** {4 + 5 = 9} pairs.', 'انظروا إلى عمود اللون الأسود. اسألوا: **«كم عدد الأزواج السوداء كلها؟»** {4 + 5 = 9} أزواج.', V(socks(48, 3, 55, 29, [], 1), eq(106, '4 + 5 = 9', 'red', 22))]],
    ask: [['A right angle is 90 degrees. We split it into two angles. One is 35 degrees. What is the other? Why?', '55 degrees, because {90 − 35 = 55}.'], ['قياس الزاوية القائمة 90 درجة. قسمناها إلى زاويتين. قياس الأولى 35 درجة. كم قياس الأخرى؟ لماذا؟', '55 درجة، لأن {90 − 35 = 55}.']] },

  { id: 'G4.MD.3', title: ['Converting Units', 'تحويل الوحدات'],
    learn: [['Convert length, mass and capacity', 'تحويل وحدات الطول والكتلة والسعة'], ['Convert time: hours to minutes', 'تحويل وحدات الوقت: من ساعات إلى دقائق'], ['Solve distance and time problems', 'حل مسائل عن المسافة والوقت']],
    words: ['convert', 'liter', 'milliliter', 'hour'],
    act: ['Water we drink', 'الماء الذي نشربه'], need: ['2 small water bottles (500 milliliters), paper, pencil', 'زجاجتا ماء صغيرتان (500 مليلتر)، وورق وقلم رصاص'], min: 5,
    steps: [
      ['Put 2 bottles together. Each has 500 milliliters. Ask: **“How many liters is this?”** {1,000} milliliters, or 1 liter.', 'ضعوا الزجاجتين معًا. في كل زجاجة 500 مليلتر. اسألوا: **«كم لترًا في الزجاجتين؟»** {1,000} مليلتر، أي لتر واحد.', V(bottle(98, 42), T(130, 46, '+', 28), bottle(162, 42), T(44, 46, '500 mL', 16), T(216, 46, '500 mL', 16), eq(98, '1,000 mL = 1 L'))],
      ['One person drinks 4 bottles in a day. Ask: **“How many liters is this?”** {4 × 500 = 2,000} milliliters, or 2 liters.', 'يشرب شخص 4 زجاجات في اليوم. اسألوا: **«كم لترًا يشرب؟»** {4 × 500 = 2,000} مليلتر، أي لتران.', V(rng(4).map(i => bottle(58 + i * 48, 42)), eq(98, '2,000 mL = 2 L'))],
      ['Ask: **“How many liters do 5 people drink in a day?”** Each person drinks 2 liters: {5 × 2 = 10} liters.', 'اسألوا: **«كم لترًا يشرب 5 أشخاص في اليوم؟»** يشرب كل شخص لترين: {5 × 2 = 10} لترات.', V(rng(5).map(i => box(12 + i * 48.5, 22, 42, 40, 'blue', 6) + T(33 + i * 48.5, 43, '2 L', 18)), eq(94, '5 × 2 L = 10 L'))]],
    ask: [['A soccer game is 90 minutes. How many hours and minutes is this? Why?', '1 hour and 30 minutes, because 1 hour is 60 minutes and {90 − 60 = 30}.'], ['مدة مباراة كرة القدم 90 دقيقة. كم تساوي بالساعات والدقائق؟ لماذا؟', 'ساعة واحدة و30 دقيقة، لأن الساعة 60 دقيقة، و{90 − 60 = 30}.']] },

  { id: 'G4.OA.3', title: ['Operations and Algebra', 'العمليات والجبر'],
    learn: [['Continue a growing pattern of shapes', 'إكمال نمط متزايد من الأشكال'], ['Use a rule to find the next term', 'استخدام قاعدة لإيجاد الحد التالي'], ['Decide what the remainder means', 'تفسير باقي القسمة في المسألة']],
    words: ['growing-pattern', 'term', 'added', 'remainder'],
    act: ['Squares with spoons', 'مربعات من الملاعق'], need: ['10 spoons, or 10 pencils', '10 ملاعق أو 10 أقلام'], min: 5,
    steps: [
      ['Make 1 square with 4 spoons. Ask: **“How many spoons for 2 squares in a row?”** 7 spoons.', 'كوّنوا مربعًا واحدًا من 4 ملاعق. اسألوا: **«إلى كم ملعقة نحتاج لتكوين مربعين متجاورين؟»** 7 ملاعق.', V(spoons(1, 28, 16, 56), T(56, 98, 4, 28, 'red'), spoons(2, 124, 16, 56), T(180, 98, 7, 28, 'red'))],
      ['Make 3 squares in a row. Ask: **“What is the rule?”** Add 3 spoons each time: 4, 7, 10.', 'كوّنوا 3 مربعات متجاورة. اسألوا: **«ما القاعدة؟»** نضيف 3 ملاعق كل مرة: 4، 7، 10.', V(spoons(3, 46, 14, 56, 1), eq(98, '7 + 3 = 10'))],
      ['Ask: **“How many spoons do we need for 5 squares?”** Use the rule: 4, 7, 10, 13, 16. We need 16 spoons.', 'اسألوا: **«إلى كم ملعقة نحتاج لتكوين 5 مربعات؟»** نستخدم القاعدة: 4، 7، 10، 13، 16. نحتاج إلى 16 ملعقة.', V(cards([4, 7, 10, 13, 16], 76, 50, 42), rng(4).map(i => { const a = 30 + i * 50; return `<path d="M${a + 6} 46q19 -22 38 -2" fill="none" stroke="${RED}" stroke-width="3"/><path d="M${a + 46} 47l-9 -2 6 -7z" fill="${RED}"/>` + T(a + 25, 20, '+3', 16, 'red'); }))]],
    ask: [['There are 14 people. Each car takes 4 people. How many cars do we need? Why?', '4 cars. {3 × 4 = 12}, so 3 cars take 12 people. The remainder is 2 people, and they need one more car.'], ['لدينا 14 شخصًا. تحمل كل سيارة 4 أشخاص. إلى كم سيارة نحتاج؟ لماذا؟', '4 سيارات. {3 × 4 = 12}، إذن 3 سيارات تكفي 12 شخصًا. باقي القسمة شخصان، ويحتاجان إلى سيارة أخرى.']] }
];
function big(s, hot = -1, y = 60) { return [...s].map((d, i) => card(24 + i * 40 + (i > 2 ? 12 : 0), y, '', 35, 48, i === hot ? '#ffd66b' : undefined) + T(24 + i * 40 + (i > 2 ? 12 : 0), y + 1, d, 25, i === hot ? 'red' : 'ink')).join('') + T(130, y + 16, ',', 30); }
function sums(rows) { return rows.map((r, i) => `<text x="205" y="${22 + i * 37}" font-family="Lexend" font-weight="700" font-size="29" letter-spacing="3" fill="${i === 2 ? RED : K}" text-anchor="end" dominant-baseline="central">${r}</text>`).join('') + L(48, 78, 208, 78, 'ink', 3); }
function money(c) { return [note(8, 20, 1, 62), note(74, 20, 1, 62), note(140, 20, 1, 62), at(232, 39, 1.1, coin(0, 0, c))]; }
function dec(s, x) { const [a, b] = s.split('.'); return T(x - 24, 60, a, 34) + T(x - 5, 60, '.', 34) + `<rect x="${x + 4}" y="38" width="26" height="44" rx="5" fill="#ffd66b" stroke="${K}" stroke-width="2.5"/>` + T(x + 17, 60, b[0], 34) + T(x + 44, 60, b[1], 34); }
