// Family pages: the 12 Grade 5 units.
const { V, T, eq, L, box, dot, poly, FR, pie, sec, glass, card, colsum, arrow, right, rng } = require('../draw.js');
// a number on cards, commas kept, hot = which digit is red
const digits = (s, y = 60, hot = -1) => { let x = 16, n = 0; return [...s].map(c => { if (c === ',') { x += 10; return T(x - 6, y + 16, ',', 26); } const i = n++, o = box(x, y - 21, 29, 42, '#FFF8E1', 6) + T(x + 14.5, y + 1, c, 24, i === hot ? 'red' : 'ink'); x += 30.5; return o; }).join(''); };
const bottle = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-7 -30v9q-10 5 -10 15v36h34v-36q0 -10 -10 -15v-9z" fill="#a9d2f5" stroke="#1d2a3a" stroke-width="4" stroke-linejoin="round"/><rect x="-9" y="-38" width="18" height="9" fill="#d62839" stroke="#1d2a3a" stroke-width="3"/></g>`;
const loaf = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><ellipse rx="34" ry="20" fill="#f3cf8a" stroke="#1d2a3a" stroke-width="4"/><path d="M-16 -7l8 12M-2 -9l8 12M12 -9l8 12" stroke="#9a5b2e" stroke-width="3" stroke-linecap="round"/></g>`;
// rows x cols of cells; f(r, c) gives the color
const cells = (x, y, rows, cols, w, h, f) => rng(rows * cols).map(i => { const r = Math.floor(i / cols), c = i % cols; return box(x + c * w, y + r * h, w, h, f(r, c) || 'white', 0); }).join('');
// a prism of small cubes: w long, d deep, h high
const prism = (x, y, w, d, h, u = 13, sx = 7, sy = 6, lines = true) => { const W = w * u, H = h * u, X = d * sx, Y = d * sy;
  return poly([[x, y], [x + W, y], [x + W, y + H], [x, y + H]], 'gold') + poly([[x, y], [x + X, y - Y], [x + W + X, y - Y], [x + W, y]], '#ffe9a8') + poly([[x + W, y], [x + W + X, y - Y], [x + W + X, y + H - Y], [x + W, y + H]], 'light')
    + (lines ? rng(w - 1).map(i => L(x + (i + 1) * u, y, x + (i + 1) * u, y + H, 'ink', 1.3) + L(x + (i + 1) * u, y, x + (i + 1) * u + X, y - Y, 'ink', 1.3)).join('') + rng(d - 1).map(i => L(x + (i + 1) * sx, y - (i + 1) * sy, x + W + (i + 1) * sx, y - (i + 1) * sy, 'ink', 1.3) + L(x + W + (i + 1) * sx, y - (i + 1) * sy, x + W + (i + 1) * sx, y + H - (i + 1) * sy, 'ink', 1.3)).join('') + rng(h - 1).map(i => L(x, y + (i + 1) * u, x + W, y + (i + 1) * u, 'ink', 2.6) + L(x + W, y + (i + 1) * u, x + W + X, y + (i + 1) * u - Y, 'ink', 2.6)).join('') : ''); };
// the first quadrant, 0 to 8 across and 0 to 4 up
const PX = v => 44 + v * 24, PY = v => 98 - v * 21;
const quad = () => rng(9).map(i => L(PX(i), PY(0), PX(i), PY(4), i ? '#b8c4d0' : 'ink', i ? 2 : 4) + T(PX(i), 111, i, 12)).join('') + rng(5).map(i => L(PX(0), PY(i), PX(8), PY(i), i ? '#b8c4d0' : 'ink', i ? 2 : 4) + (i ? T(30, PY(i), i, 12) : '')).join('');
const lab = (x, y, s) => `<rect x="${x - 27}" y="${y - 11}" width="54" height="22" fill="#fff"/>` + T(x, y, s, 17, 'red');
// a number machine: in, two rules, out
const machine = (a, r1, r2, b, y = 42, back = false) => { const p = (x1, x2) => back ? arrow(x2, y, x1, y, 'ink', 3.5) : arrow(x1, y, x2, y, 'ink', 3.5); return T(18, y + 1, a, 24, a === '?' || back ? 'red' : 'ink') + p(38, 56) + box(64, y - 22, 50, 44, 'blue', 7) + T(89, y + 1, r1, 21) + p(121, 139) + box(146, y - 22, 50, 44, 'gold', 7) + T(171, y + 1, r2, 21) + p(203, 221) + T(241, y + 1, b, 24, back ? 'ink' : 'red'); };
const pot = (x, y, c, k = .72) => `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-22 -24h44l-6 48h-32z" fill="${c}" stroke="#1d2a3a" stroke-width="5" stroke-linejoin="round"/></g>`;
const rice = (n, x, y) => rng(n).map(i => pot(x + i * 36, y, '#fff3d6')).join(''), water = (n, x, y, dx = 36) => rng(n).map(i => pot(x + i * dx, y, '#a9d2f5')).join('');
const tick = (x, y, v) => v ? L(x - 6, y, x + 6, y, 'red', 4) : L(x, y - 6, x, y + 6, 'red', 4);
const square = (x, y, s) => box(x, y, s, s, 'blue', 0) + right(x, y + s, 13) + right(x + s, y + s, 13, -90) + right(x + s, y, 13, 180) + right(x, y, 13, 90);

module.exports = [
  { id: 'G5.NBT.1', title: ['Place Value', 'القيمة المنزلية'],
    learn: [['Read and write numbers to {10,000,000}', 'قراءة الأعداد وكتابتها حتى {10,000,000}'], ['Each place is 10 times the place to its right', 'كل منزلة تساوي 10 أمثال المنزلة التي على يمينها'], ['Compare, order and round large numbers', 'مقارنة الأعداد الكبيرة وترتيبها وتقريبها']],
    words: ['million', 'place-value', 'ten-times', 'halfway'],
    act: ['Make a big number', 'نكوّن عددًا كبيرًا'], need: ['7 small pieces of paper, pencil', '7 أوراق صغيرة وقلم رصاص'], min: 10,
    steps: [
      ['Write one digit on each paper. Make {3,507,241}. Ask: **“What is this number?”** Three million, five hundred seven thousand, two hundred forty-one.', 'اكتبوا رقمًا واحدًا على كل ورقة، وكوّنوا العدد {3,507,241}. اسألوا: **«ما هذا العدد؟»** ثلاثة ملايين وخمسمئة وسبعة آلاف ومئتان وواحد وأربعون.', V(digits('3,507,241'))],
      ['Point to the 5. Ask: **“What is the value of this digit?”** It is five hundred thousand, {500,000}.', 'أشيروا إلى الرقم 5. اسألوا: **«ما قيمة هذا الرقم؟»** قيمته خمسمئة ألف، أي {500,000}.', V(digits('3,507,241', 38, 1), eq(94, '500,000'))],
      ['Ask: **“Which million is nearest?”** Halfway is {3,500,000}. Our number is greater, so it rounds to {4,000,000}.', 'اسألوا: **«ما أقرب مليون؟»** المنتصف هو {3,500,000}. عددنا أكبر منه، لذلك نقرّبه إلى {4,000,000}.', V(L(12, 72, 248, 72), L(40, 63, 40, 81), L(130, 63, 130, 81), L(220, 63, 220, 81), T(41, 98, '3,000,000', 14), T(130, 98, '3,500,000', 14), T(219, 98, '4,000,000', 14, 'red'), dot(134, 72, 6, 'red'), T(130, 24, '3,507,241', 17), arrow(142, 50, 212, 50))]],
    ask: [['What do we multiply {5,000} by to get {50,000}? Why?', 'By 10. The 5 moves one place to the left, so its value is 10 times as large.'], ['في كم نضرب {5,000} لنحصل على {50,000}؟ لماذا؟', 'في 10. ينتقل الرقم 5 منزلة واحدة إلى اليسار، فتصبح قيمته 10 أمثال ما كانت.']] },

  { id: 'G5.NBT.2', title: ['Four Operations', 'العمليات الأربع'],
    learn: [['Multiply large numbers, like {365 × 24}', 'ضرب الأعداد الكبيرة، مثل {365 × 24}'], ['Divide large numbers and find the remainder', 'قسمة الأعداد الكبيرة وإيجاد باقي القسمة'], ['Estimate to check an answer', 'استخدام التقدير للتحقق من الناتج']],
    words: ['estimate', 'partial-product', 'quotient', 'remainder'],
    act: ['A year in numbers', 'السنة بالأعداد'], need: ['paper, pencil', 'ورق وقلم رصاص'], min: 10,
    steps: [
      ['A day has 24 hours. A year has 365 days. Ask: **“About how many hours are in a year?”** Estimate: {400 × 20 = 8,000}.', 'في اليوم 24 ساعة، وفي السنة 365 يومًا. اسألوا: **«كم ساعة في السنة تقريبًا؟»** التقدير: {400 × 20 = 8,000}.', V(eq(32, '365 × 24', 'ink', 28), arrow(130, 50, 130, 70, 'ink', 3.5), eq(94, '400 × 20 = 8,000'))],
      ['Multiply 365 by 20, then by 4. Add the two partial products. The exact answer is 8,760 hours.', 'اضربوا 365 في 20، ثم في 4. اجمعوا الناتجين الجزئيين. الناتج الدقيق 8,760 ساعة.', V(T(105, 13, '20', 18), T(205, 13, '4', 18), T(27, 48, '365', 18), box(52, 26, 106, 44, 'gold', 0), box(158, 26, 94, 44, 'blue', 0), T(105, 49, '7,300', 21), T(205, 49, '1,460', 21), eq(98, '7,300 + 1,460 = 8,760', 'red', 19))],
      ['Ask: **“How many weeks are in 365 days?”** Divide by 7. The answer is 52 weeks, remainder 1 day.', 'اسألوا: **«كم أسبوعًا في 365 يومًا؟»** اقسموا على 7. الناتج 52 أسبوعًا، والباقي يوم واحد.', V(eq(36, '7 × 52 = 364', 'red', 26), eq(84, '365 − 364 = 1', 'red', 26))]],
    ask: [['We have 100 bottles of water. A box holds 12 bottles. How many boxes do we need? Why?', '9 boxes. 8 boxes hold 96 bottles, and 4 bottles are left.'], ['لدينا 100 زجاجة ماء. في كل صندوق 12 زجاجة. إلى كم صندوق نحتاج؟ لماذا؟', 'نحتاج إلى 9 صناديق. في 8 صناديق 96 زجاجة، وتبقى 4 زجاجات.']] },

  { id: 'G5.NBT.3', title: ['Decimals', 'الأعداد العشرية'],
    learn: [['Read, compare and round decimals, like {3.475}', 'قراءة الأعداد العشرية ومقارنتها وتقريبها، مثل {3.475}'], ['Add and subtract decimals', 'جمع الأعداد العشرية وطرحها'], ['Multiply and divide decimals', 'ضرب الأعداد العشرية وقسمتها']],
    words: ['decimal-point', 'tenth', 'hundredth', 'total'],
    act: ['Shop with decimals', 'نتسوّق بالأعداد العشرية'], need: ['bottle of water, bread, paper, pencil', 'زجاجة ماء وخبز وورق وقلم رصاص'], min: 10,
    steps: [
      ['Write two prices: water {1.25} riyals and bread {3.50} riyals. Ask: **“Which costs more?”** The bread, because 3 is more than 1.', 'اكتبوا السعرين: الماء {1.25} ريال والخبز {3.50} ريال. اسألوا: **«أيهما أغلى؟»** الخبز، لأن 3 أكبر من 1.', V(bottle(70, 47, .9), loaf(190, 48, 1.1), box(24, 84, 92, 30, 'white', 6), T(70, 100, 'QR 1.25', 17, 'red'), box(144, 84, 92, 30, 'white', 6), T(190, 100, 'QR 3.50', 17, 'red'))],
      ['Buy both. Write one decimal point under the other. Ask: **“What is the total?”** The total is {4.75} riyals.', 'اشتروا الاثنين. اكتبوا الفاصلتين العشريتين واحدة تحت الأخرى. اسألوا: **«ما المجموع؟»** المجموع {4.75} ريال.', V(colsum(['1.25', '+ 3.50', '4.75'], 172))],
      ['Now buy 3 bottles of water. Ask: **“How much do we pay?”** {3 × 1.25 = 3.75}. We pay {3.75} riyals.', 'والآن اشتروا 3 زجاجات ماء. اسألوا: **«كم ندفع؟»** {3 × 1.25 = 3.75}. ندفع {3.75} ريال.', V(bottle(70, 44, .9), bottle(130, 44, .9), bottle(190, 44, .9), eq(98, '3 × 1.25 = 3.75'))]],
    ask: [['Which is greater, {0.5} or {0.45}? Why?', '{0.5} is greater. It equals {0.50}. That is 50 hundredths, and {0.45} is only 45 hundredths.'], ['أيهما أكبر: {0.5} أم {0.45}؟ لماذا؟', '{0.5} أكبر، لأنه يساوي {0.50}، أي 50 جزءًا من مئة. أما {0.45} فهو 45 جزءًا من مئة فقط.']] },

  { id: 'G5.NF.1', title: ['Add and subtract fractions', 'جمع الكسور وطرحها'],
    learn: [['Add and subtract fractions, like {1/2 + 1/3}', 'جمع الكسور وطرحها، مثل {1/2 + 1/3}'], ['Make the denominators the same first', 'توحيد المقامات أولًا'], ['Add and subtract mixed numbers', 'جمع الأعداد الكسرية وطرحها']],
    words: ['denominator', 'equivalent-fractions', 'common-multiple', 'mixed-number'],
    act: ['Color and add', 'نلوّن ونجمع'], need: ['paper, a yellow pencil, a blue pencil', 'ورق وقلم تلوين أصفر وآخر أزرق'], min: 5,
    steps: [
      ['Draw a rectangle with 6 equal parts. Color one half. Ask: **“How many sixths?”** 3 sixths: {1/2 = 3/6}', 'ارسموا مستطيلًا من 6 أجزاء متساوية. لوّنوا النصف. اسألوا: **«كم سدسًا لوّنّا؟»** 3 أسداس: {1/2 = 3/6}', V(cells(14, 22, 2, 3, 42, 38, r => !r && 'gold'), FR(170, 60, 1, 2), T(199, 60, '=', 26), FR(230, 60, 3, 6))],
      ['Color one third of the whole rectangle blue. Ask: **“How many sixths is one third?”** 2 sixths: {1/3 = 2/6}', 'لوّنوا بالأزرق ثلث المستطيل كله، من الأجزاء غير الملوّنة. اسألوا: **«كم سدسًا في الثلث؟»** سدسان: {1/3 = 2/6}', V(cells(14, 22, 2, 3, 42, 38, (r, c) => !r ? 'gold' : c < 2 && 'blue'), FR(170, 60, 1, 3), T(199, 60, '=', 26), FR(230, 60, 2, 6))],
      ['Ask: **“What is one half plus one third?”** Count the colored parts. {3/6 + 2/6 = 5/6}', 'اسألوا: **«ما مجموع النصف والثلث؟»** عدّوا الأجزاء الملوّنة. {3/6 + 2/6 = 5/6}', V(cells(6, 28, 2, 3, 30, 32, (r, c) => !r ? 'gold' : c < 2 && 'blue'), FR(130, 60, 3, 6, 'ink'), T(156, 60, '+', 24), FR(182, 60, 2, 6, 'ink'), T(208, 60, '=', 24), FR(235, 60, 5, 6))]],
    ask: [['We have {2 1/2} cups of water. We drink {1 1/4} cups. How much is left? Why?', '{1 1/4} cups. {1/2 = 2/4}, so {2 2/4 − 1 1/4 = 1 1/4}.'], ['لدينا {2 1/2} كوب من الماء. شربنا {1 1/4} كوب. كم بقي؟ لماذا؟', 'بقي {1 1/4} كوب. {1/2 = 2/4}، إذن {2 2/4 − 1 1/4 = 1 1/4}.']] },

  { id: 'G5.NF.2', title: ['Multiply and divide fractions', 'ضرب الكسور وقسمتها'],
    learn: [['Multiply fractions, like {1/2 × 3/4}', 'ضرب الكسور، مثل {1/2 × 3/4}'], ['Divide with fractions, like {3 ÷ 1/4}', 'القسمة مع الكسور، مثل {3 ÷ 1/4}'], ['Find a fraction of an amount, like {2/3} of 12', 'إيجاد كسر من كمية، مثل {2/3} من 12']],
    words: ['equal-parts', 'product', 'unit-fraction', 'how-many-in'],
    act: ['Fold a paper', 'نطوي ورقة'], need: ['paper, pencil, colored pencil', 'ورقة وقلم رصاص وقلم تلوين'], min: 5,
    steps: [
      ['Fold the paper into 4 equal parts. Open it. Color 3 parts. Say: **“This is three fourths.”**', 'اطووا الورقة إلى 4 أجزاء متساوية، ثم افتحوها. لوّنوا 3 أجزاء. قولوا: **«هذه ثلاثة أرباع».**', V(cells(20, 20, 1, 4, 36, 80, (r, c) => c < 3 && 'gold'), FR(212, 60, 3, 4, 'red', 30))],
      ['Fold it in half the other way. Open it. Ask: **“How many equal parts are there now?”** 8 parts.', 'اطووا الورقة إلى نصفين في الاتجاه الآخر، ثم افتحوها. اسألوا: **«كم جزءًا متساويًا لدينا الآن؟»** 8 أجزاء.', V(cells(20, 20, 2, 4, 36, 40, (r, c) => c < 3 && 'gold'), T(212, 60, '8', 40, 'red'))],
      ['Put dots on half of the colored parts. Ask: **“What is one half of three fourths?”** {1/2 × 3/4 = 3/8}', 'ضعوا نقاطًا على نصف الأجزاء الملوّنة. اسألوا: **«ما نصف ثلاثة أرباع؟»** {1/2 × 3/4 = 3/8}', V(cells(4, 29, 2, 4, 24, 31, (r, c) => c < 3 && 'gold'), rng(3).map(i => dot(16 + i * 24, 44.5, 6, 'red')), FR(132, 60, 1, 2, 'ink'), T(157, 60, '×', 24), FR(182, 60, 3, 4, 'ink'), T(208, 60, '=', 24), FR(236, 60, 3, 8))]],
    ask: [['We have 3 loaves of flat bread. We cut each one into fourths. How many pieces are there? Why?', '12 pieces. Each loaf has 4 fourths, so {3 ÷ 1/4 = 12}.'], ['لدينا 3 أرغفة. قطعنا كل رغيف إلى أرباع. كم قطعة لدينا؟ لماذا؟', '12 قطعة. في كل رغيف 4 أرباع، إذن {3 ÷ 1/4 = 12}.']] },

  { id: 'G5.NF.3', title: ['Fractions and Decimals', 'الكسور والأعداد العشرية'],
    learn: [['A fraction is a division: {3/4} means {3 ÷ 4}', 'الكسر هو قسمة: {3/4} يعني {3 ÷ 4}'], ['Write a fraction as a decimal, like {3/4 = 0.75}', 'كتابة الكسر عددًا عشريًا، مثل {3/4 = 0.75}'], ['Write a decimal as a fraction, like {0.2 = 1/5}', 'كتابة العدد العشري كسرًا، مثل {0.2 = 1/5}']],
    words: ['divide', 'numerator', 'equivalent', 'hundredth'],
    act: ['Share 3 loaves', 'نتقاسم 3 أرغفة'], need: ['3 round loaves of flat bread, or 3 paper circles; phone', '3 أرغفة مستديرة أو 3 دوائر من الورق، وهاتف'], min: 10,
    steps: [
      ['A parent cuts each loaf into 4 equal parts. Ask: **“How do 4 people share?”** Each person takes 1 part of each loaf.', 'يقطع أحد الوالدين كل رغيف إلى 4 أجزاء متساوية. اسألوا: **«كيف يتقاسمها 4 أشخاص؟»** يأخذ كل شخص جزءًا من كل رغيف.', V(pie(46, 60, 36, 4), pie(130, 60, 36, 4), pie(214, 60, 36, 4))],
      ['Put one person’s parts together. Ask: **“How much bread does each person get?”** {3 ÷ 4 = 3/4}', 'ضعوا أجزاء شخص واحد معًا. اسألوا: **«كم رغيفًا يأخذ كل شخص؟»** {3 ÷ 4 = 3/4}', V(pie(56, 60, 46, 4, 3), T(163, 60, '3 ÷ 4 =', 24), FR(230, 60, 3, 4))],
      ['Find {3 ÷ 4} on a phone. It shows {0.75}. Ask: **“Is it the same as three fourths?”** Yes. {0.75 = 75/100}', 'احسبوا {3 ÷ 4} بالهاتف. يظهر العدد {0.75}. اسألوا: **«هل يساوي هذا ثلاثة أرباع؟»** نعم. {0.75 = 75/100}', V(box(14, 8, 66, 104, 'ink', 10), box(20, 18, 54, 30, '#e8f3ea', 3), T(47, 34, '0.75', 17), rng(9).map(i => `<rect x="${22 + i % 3 * 18}" y="${55 + Math.floor(i / 3) * 16}" width="14" height="12" rx="3" fill="#dfe5ea"/>`), FR(125, 60, 3, 4, 'ink'), T(157, 60, '=', 26), T(208, 60, '0.75', 28, 'red'))]],
    ask: [['Which is greater, {2/5} or {0.5}? Why?', '{0.5} is greater, because {2/5 = 0.4}.'], ['أيهما أكبر: {2/5} أم {0.5}؟ لماذا؟', '{0.5} أكبر، لأن {2/5 = 0.4}.']] },

  { id: 'G5.OA.1', title: ['Ratio', 'النسبة'],
    learn: [['Compare two numbers: add or multiply?', 'المقارنة بين عددين: هل نجمع أم نضرب؟'], ['Say how many times the size, like {6 = 3 × 2}', 'إيجاد عدد الأمثال، مثل {6 = 3 × 2}'], ['Use the inverse, like {6 ÷ 2 = 3}', 'استخدام العملية العكسية، مثل {6 ÷ 2 = 3}']],
    words: ['multiply', 'times-the-size', 'inverse', 'ratio'],
    act: ['Rice and water', 'الأرز والماء'], need: ['paper, pencil', 'ورق وقلم رصاص'], min: 5,
    steps: [
      ['To cook 1 cup of rice, we use 2 cups of water. Draw 1 cup of rice and 2 cups of water.', 'لطبخ كوب واحد من الأرز نستخدم كوبين من الماء. ارسموا كوبًا من الأرز وكوبين من الماء.', V(rice(1, 60, 42), water(2, 160, 42, 44), T(60, 92, 1, 26, 'red'), T(182, 92, 2, 26, 'red'))],
      ['Now draw 3 cups of rice. Ask: **“How many cups of water do we need?”** 6 cups, because {3 × 2 = 6}.', 'ارسموا الآن 3 أكواب من الأرز. اسألوا: **«إلى كم كوب من الماء نحتاج؟»** 6 أكواب، لأن {3 × 2 = 6}.', V(rice(3, 30, 42), rng(6).map(i => pot(164 + i % 3 * 36, 23 + Math.floor(i / 3) * 40, '#a9d2f5')), eq(100, '3 × 2 = 6'))],
      ['Ask: **“Do we add 1 or multiply by 2?”** We multiply. For 5 cups of rice, we need 10 cups of water.', 'اسألوا: **«هل نضيف 1 أم نضرب في 2؟»** نضرب. إذا كان لدينا 5 أكواب من الأرز، نحتاج إلى 10 أكواب من الماء.', V(rng(5).map(i => pot(20 + i % 3 * 31, 23 + Math.floor(i / 3) * 40, '#fff3d6', .6)), rng(10).map(i => pot(126 + i % 5 * 29, 23 + Math.floor(i / 5) * 40, '#a9d2f5', .6)), eq(100, '5 × 2 = 10'))]],
    ask: [['Ali is 10 and Sara is 5. Ali is 2 times as old as Sara. Is this still true after 5 years? Why?', 'No. Ali is 15 and Sara is 10. We add 5 to each age. We do not multiply.'], ['عمر علي 10 سنوات وعمر سارة 5 سنوات. عمر علي ضعف عمر سارة. هل يبقى هذا صحيحًا بعد 5 سنوات؟ لماذا؟', 'لا. يصبح عمر علي 15 سنة وعمر سارة 10 سنوات. نضيف 5 إلى كل عمر، ولا نضرب.']] },

  { id: 'G5.MD.1', title: ['Converting Units', 'تحويل الوحدات'],
    learn: [['Convert metric units, like {3 m = 300 cm}', 'تحويل الوحدات المترية، مثل {3 m = 300 cm}'], ['Solve problems with length, mass and capacity', 'حل مسائل عن الطول والكتلة والسعة'], ['Change between miles and kilometers', 'التحويل بين الميل والكيلومتر']],
    words: ['capacity', 'liter', 'convert', 'kilometer'],
    act: ['How much water do we drink?', 'كم نشرب من الماء؟'], need: ['cups, water, paper, pencil', 'أكواب وماء وورق وقلم رصاص'], min: 5,
    steps: [
      ['One cup holds about 250 milliliters. Ask: **“How many cups make 1 liter?”** 4 cups, because {4 × 250 = 1,000}.', 'سعة الكوب 250 مليلترًا تقريبًا. اسألوا: **«كم كوبًا يساوي لترًا واحدًا؟»** 4 أكواب، لأن {4 × 250 = 1,000}.', V(rng(4).map(i => glass(22 + i * 38, 42, .85, .8)), T(176, 42, '=', 26), bottle(222, 47, 1), eq(98, '4 × 250 = 1,000'))],
      ['Your child drinks 6 cups in a day. Ask: **“How many milliliters is that?”** 1,500 milliliters.', 'يشرب طفلكم 6 أكواب في اليوم. اسألوا: **«كم مليلترًا يساوي ذلك؟»** 1,500 مليلتر.', V(rng(6).map(i => glass(30 + i * 40, 42, .85, .8)), eq(98, '6 × 250 = 1,500'))],
      ['Convert to liters. Ask: **“What do we divide by?”** Divide by {1,000}. The answer is {1.5} liters.', 'حوّلوا الناتج إلى لترات. اسألوا: **«على كم نقسم؟»** نقسم على {1,000}. الناتج {1.5} لتر.', V(eq(32, '1,500 mL', 'ink', 26), arrow(130, 50, 130, 72, 'ink', 3.5), T(186, 61, '÷ 1,000', 18), eq(94, '1.5 L', 'red', 28))]],
    ask: [['Which is longer, 1 mile or 1 kilometer? How do we know?', '1 mile is longer. It is about {1.6} kilometers.'], ['أيهما أطول: ميل واحد أم كيلومتر واحد؟ كيف نعرف؟', 'الميل أطول، لأنه يساوي {1.6} كيلومتر تقريبًا.']] },

  { id: 'G5.MD.2', title: ['Volume and Measurement', 'الحجم والقياس'],
    learn: [['Find the volume of a rectangular prism', 'إيجاد حجم متوازي المستطيلات'], ['Convert units, like 1 yard to 3 feet', 'تحويل الوحدات، مثل الياردة إلى 3 أقدام'], ['Find the mean, and read line plots', 'إيجاد المتوسط الحسابي وقراءة التمثيل بالنقاط']],
    words: ['volume-solid', 'rectangular-prism', 'layer', 'mean'],
    act: ['Measure a box', 'نقيس علبة'], need: ['small box, ruler, paper, pencil', 'علبة صغيرة ومسطرة وورق وقلم رصاص'], min: 10,
    steps: [
      ['Measure your box in whole centimeters. Our box: length {10 cm}, width {5 cm}, height {4 cm}.', 'قيسوا علبتكم بالسنتيمترات الكاملة. في علبتنا: الطول {10 cm} والعرض {5 cm} والارتفاع {4 cm}.', V(prism(48, 42, 10, 5, 4, 12, 7, 6, false), T(108, 105, '10 cm', 17, 'red'), T(222, 86, '5 cm', 17, 'red'), T(22, 66, '4 cm', 15, 'red'))],
      ['Think of small cubes, {1 cm} on each side. Ask: **“How many cubes cover the bottom?”** 50 cubes. {10 × 5 = 50}', 'تخيّلوا مكعبات صغيرة طول ضلع كل مكعب {1 cm}. اسألوا: **«كم مكعبًا يغطي قاع العلبة؟»** 50 مكعبًا. {10 × 5 = 50}', V(prism(40, 56, 10, 5, 1, 14, 8, 7), eq(98, '10 × 5 = 50'))],
      ['The box is {4 cm} high, so it has 4 layers. Ask: **“What is the volume?”** {4 × 50 = 200}. The volume is {200 cm³}.', 'ارتفاع العلبة {4 cm}، ففيها 4 طبقات. اسألوا: **«ما الحجم؟»** {4 × 50 = 200}. الحجم {200 cm³}.', V(prism(52, 36, 10, 5, 4, 12, 7, 6), eq(104, '4 × 50 = 200'))]],
    ask: [['Three children have 4, 6 and 8 dates. What is the mean? How do we find it?', 'The mean is 6. There are 18 dates in total, so {18 ÷ 3 = 6}.'], ['مع ثلاثة أطفال 4 و6 و8 تمرات. ما المتوسط الحسابي؟ كيف نجده؟', 'المتوسط الحسابي 6. المجموع 18 تمرة، إذن {18 ÷ 3 = 6}.']] },

  { id: 'G5.G.2', title: ['Position and Direction', 'الموقع والاتجاه'],
    learn: [['Read coordinates, like {(4, 3)}', 'قراءة الإحداثيات، مثل {(4, 3)}'], ['Plot points on a grid', 'تعيين النقاط على الشبكة'], ['Solve problems with points and shapes', 'حل مسائل عن النقاط والأشكال']],
    words: ['origin', 'coordinates', 'x-coordinate', 'y-coordinate'],
    act: ['A map on the floor', 'خريطة على الأرض'], need: ['floor tiles, a cup, a shoe', 'بلاط الأرض وكوب وحذاء'], min: 10,
    steps: [
      ['Choose a corner of one tile. Put the cup there. Say: **“This is the origin, {(0, 0)}.”**', 'اختاروا زاوية بلاطة واحدة، وضعوا الكوب عليها. قولوا: **«هذه نقطة الأصل {(0, 0)}».**', V(quad(), dot(PX(0), PY(0), 8, 'red'), lab(PX(1.4), PY(.62), '(0, 0)'))],
      ['From the cup, walk 4 tiles right and 3 tiles forward. Put the shoe there. Ask: **“What are the coordinates?”** {(4, 3)}', 'ابدؤوا من الكوب. امشوا 4 بلاطات إلى اليمين و3 بلاطات إلى الأمام، وضعوا الحذاء هناك. اسألوا: **«ما الإحداثيات؟»** {(4, 3)}', V(quad(), arrow(PX(0), PY(0), PX(4), PY(0)), arrow(PX(4), PY(0), PX(4), PY(2.6)), dot(PX(4), PY(3), 7, 'red'), lab(PX(5.5), PY(3), '(4, 3)'))],
      ['Move the shoe 2 tiles right. Ask: **“Which number changes?”** The x-coordinate changes from 4 to 6. Now it is {(6, 3)}.', 'حرّكوا الحذاء بلاطتين إلى اليمين. اسألوا: **«أي عدد يتغير؟»** يتغير الإحداثي السيني من 4 إلى 6. الموقع الآن {(6, 3)}.', V(quad(), dot(PX(4), PY(3), 7, 'white'), arrow(PX(4.35), PY(3), PX(5.65), PY(3)), dot(PX(6), PY(3), 7, 'red'), lab(PX(6), PY(1.9), '(6, 3)'))]],
    ask: [['Are {(2, 5)} and {(5, 2)} the same point? Why?', 'No. The first number tells how far to go right. The second tells how far to go up.'], ['هل {(2, 5)} و{(5, 2)} نقطة واحدة؟ لماذا؟', 'لا. العدد الأول يبيّن كم نتحرك إلى اليمين، والعدد الثاني يبيّن كم نتحرك إلى الأعلى.']] },

  { id: 'G5.G.1', title: ['Shape', 'الأشكال'],
    learn: [['Sort shapes by sides and angles', 'تصنيف الأشكال حسب الأضلاع والزوايا'], ['Every square is a rectangle, and every rectangle is a parallelogram', 'كل مربع مستطيل، وكل مستطيل متوازي أضلاع'], ['Read and draw line graphs', 'قراءة التمثيل بالخطوط ورسمه']],
    words: ['quadrilateral', 'parallelogram', 'hierarchy', 'line-graph'],
    act: ['Shapes at home', 'الأشكال في البيت'], need: ['a square floor tile, a door, a ruler', 'بلاطة مربعة وباب ومسطرة'], min: 5,
    steps: [
      ['Find a square tile. Measure it. Ask: **“What do we know about it?”** It has 4 equal sides and 4 right angles.', 'ابحثوا عن بلاطة مربعة وقيسوها. اسألوا: **«ماذا نعرف عنها؟»** لها 4 أضلاع متساوية و4 زوايا قائمة.', V(square(85, 15, 90), tick(130, 15), tick(130, 105), tick(85, 60, 1), tick(175, 60, 1))],
      ['Ask: **“Is the square also a rectangle?”** Yes. Every shape with 4 sides and 4 right angles is a rectangle.', 'اسألوا: **«هل المربع مستطيل أيضًا؟»** نعم. كل شكل له 4 أضلاع و4 زوايا قائمة هو مستطيل.', V(box(14, 8, 232, 104, '#FFF8E1', 0), T(130, 25, 'rectangle', 18), box(95, 40, 66, 66, 'blue', 0), T(128, 74, 'square', 15, 'red'))],
      ['Look at the door. Ask: **“Is it a square?”** No. It has 4 right angles, but its sides are not all equal.', 'انظروا إلى الباب. اسألوا: **«هل هو مربع؟»** لا. له 4 زوايا قائمة، لكن أضلاعه ليست كلها متساوية.', V(box(70, 6, 54, 108, 'light', 0), right(70, 114, 12), right(124, 114, 12, -90), right(124, 6, 12, 180), right(70, 6, 12, 90), dot(112, 62, 4, 'gold'), box(160, 60, 54, 54, 'blue', 0), T(142, 86, '≠', 34, 'red'))]],
    ask: [['It is 20 degrees at 8 a.m. and 26 degrees at noon. Does the line graph go up or down? Why?', 'It goes up, because 26 is more than 20.'], ['درجة الحرارة 20 في الساعة 8 صباحًا، و26 وقت الظهر. هل يصعد الخط في التمثيل بالخطوط أم ينزل؟ لماذا؟', 'يصعد، لأن 26 أكبر من 20.']] },

  { id: 'G5.OA.2', title: ['Operations and Algebra', 'العمليات والجبر'],
    learn: [['Do operations in the right order, like {2 + 3 × 4}', 'إجراء العمليات بالترتيب الصحيح، مثل {2 + 3 × 4}'], ['Use parentheses, like {(2 + 3) × 4}', 'استخدام الأقواس، مثل {(2 + 3) × 4}'], ['Use a rule to make number patterns', 'استخدام قاعدة لتكوين أنماط عددية']],
    words: ['input', 'output', 'inverse', 'priority'],
    act: ['Be a number machine', 'نلعب لعبة آلة الأعداد'], need: ['paper, pencil', 'ورق وقلم رصاص'], min: 5,
    steps: [
      ['Write the rule: multiply by 2, then add 3. You are the machine. Your child says 4. You say 11, because {4 × 2 + 3 = 11}.', 'اكتبوا القاعدة: نضرب في 2، ثم نجمع 3. أنتم الآلة. يقول طفلكم 4، فتقولون 11، لأن {4 × 2 + 3 = 11}.', V(machine(4, '× 2', '+ 3', 11), eq(96, '4 × 2 + 3 = 11'))],
      ['Now your child is the machine. The input is 7. Ask: **“What is the output?”** It is 17, because {7 × 2 + 3 = 17}.', 'الآن طفلكم هو الآلة. المدخلة 7. اسألوا: **«ما المخرجة؟»** المخرجة 17، لأن {7 × 2 + 3 = 17}.', V(machine(7, '× 2', '+ 3', 17), eq(96, '7 × 2 + 3 = 17'))],
      ['The output is 23. Ask: **“What was the input?”** Use the inverse: {23 − 3 = 20}, then {20 ÷ 2 = 10}. The input was 10.', 'المخرجة 23. اسألوا: **«ما المدخلة؟»** نستخدم العملية العكسية: {23 − 3 = 20}، ثم {20 ÷ 2 = 10}. المدخلة 10.', V(machine(10, '÷ 2', '− 3', 23, 42, true), T(65, 96, '20 ÷ 2 = 10', 18, 'red'), T(195, 96, '23 − 3 = 20', 18, 'red'))]],
    ask: [['What is {2 + 3 × 4}? Why is it not 20?', 'It is 14. We multiply first: {3 × 4 = 12}. Then we add: {2 + 12 = 14}.'], ['كم يساوي {2 + 3 × 4}؟ لماذا لا يساوي 20؟', 'يساوي 14. نضرب أولًا: {3 × 4 = 12}. ثم نجمع: {2 + 12 = 14}.']] }
];
