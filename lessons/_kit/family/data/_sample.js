// The three approved samples (Tim, 26 Dec). Copy this shape.
const { V, T, eq, FR, sec, pie, things, cup, spoon, plate, tag, note, word } = require('../draw.js');
module.exports = [
  { id: 'G3.NF.1', title: ['Fractions', 'الكسور'],
    learn: [['Read and write fractions, like {3/4}', 'قراءة الكسور وكتابتها، مثل {3/4}'], ['Compare two fractions', 'المقارنة بين كسرين'], ['Find equal fractions, like {1/2} and {2/4}', 'إيجاد الكسور المتكافئة، مثل {1/2} و{2/4}']],
    words: ['equal-parts', 'numerator', 'denominator', 'equivalent'],
    act: ['Share the bread', 'نتقاسم الخبز'], need: ['1 round bread, or a paper circle; a parent cuts', 'رغيف خبز مستدير أو دائرة من الورق؛ أحد الوالدين يقطع'], min: 5,
    steps: [
      ['Cut the bread into 2 equal parts. Say: **“Each part is one half.”**', 'قسّموا الخبز إلى جزأين متساويين. قولوا: **«كل جزء هو نصف».**', V(sec(75, 60, 52, 180, 360), sec(83, 60, 52, 0, 180), FR(195, 60, 1, 2, 'red', 30))],
      ['Cut each part into 2 equal parts. Now there are 4 equal parts. Say: **“Each part is one fourth.”**', 'قسّموا كل جزء إلى جزأين متساويين. لدينا الآن 4 أجزاء متساوية. قولوا: **«كل جزء هو رُبع».**', V(sec(75, 56, 50, 270, 360), sec(83, 56, 50, 0, 90), sec(83, 64, 50, 90, 180), sec(75, 64, 50, 180, 270), FR(195, 60, 1, 4, 'red', 30))],
      ['Put 2 fourths together. Ask: **“Is this the same as one half?”** Yes. {2/4 = 1/2}', 'ضعوا ربعين معًا. اسألوا: **«هل يساوي الربعان نصفًا؟»** نعم. {2/4 = 1/2}', V(sec(62, 60, 50, 270, 360), sec(62, 60, 50, 180, 270), FR(92, 60, 2, 4), T(130, 60, '=', 30), sec(195, 60, 50, 180, 360), FR(222, 60, 1, 2))]],
    ask: [['Which is more, {1/2} or {1/4}? Why?', '{1/2} is more. 2 equal parts are bigger than 4 equal parts of the same bread.'], ['أيهما أكبر: {1/2} أم {1/4}؟ لماذا؟', '{1/2} أكبر. إذا قسّمنا الرغيف إلى جزأين متساويين، يكون كل جزء أكبر مما إذا قسّمناه إلى 4 أجزاء متساوية.']] },
  { id: 'G2.MD', title: ['Measurement and Data', 'القياس والبيانات'],
    learn: [['**Length:** measure in centimeters and meters', '**الطول:** قياس الأشياء بالسنتيمتر والمتر', 'ruler'], ['**Money:** count riyals and dirhams', '**النقود:** عدّ الريالات والدراهم', 'riyal'], ['**Time:** read a clock to 5 minutes', '**الوقت:** قراءة الساعة إلى أقرب 5 دقائق', 'minutehand'], ['**Graphs:** read bar and picture graphs', '**البيانات:** قراءة التمثيل بالأعمدة وبالصور', 'bar-graph']],
    words: ['length', 'minute-hand', 'total', 'change'],
    act: ['Play shop', 'نلعب لعبة المتجر'], need: ['cup, spoon, plate, paper, pencil', 'كوب وملعقة وطبق وورق وقلم رصاص'], min: 10,
    steps: [
      ['Put a cup, a spoon and a plate on the table. Write the prices: 5, 10 and 15 riyals.', 'ضعوا كوبًا وملعقة وطبقًا على الطاولة. اكتبوا الأسعار: 5 و10 و15 ريالًا.', V(cup(45, 42), spoon(130, 40), plate(215, 46), tag(45, 96, 'QR 5'), tag(130, 96, 'QR 10'), tag(215, 96, 'QR 15'))],
      ['Your child buys the cup and spoon. Ask: **“What is the total?”** The total is 15 riyals.', 'يشتري طفلكم الكوب والملعقة. اسألوا: **«ما المجموع؟»** المجموع 15 ريالًا.', V(cup(80, 38), spoon(180, 36), T(130, 40, '+', 30), eq(98, '5 + 10 = 15'))],
      ['Your child pays 20 riyals. Ask: **“What is the change?”** The change is 5 riyals.', 'يدفع طفلكم 20 ريالًا. اسألوا: **«كم الباقي؟»** الباقي 5 ريالات.', V(note(48, 18, 10), note(138, 18, 10), eq(98, '20 − 15 = 5'))]],
    ask: [['Which is longer, your hand or a spoon? How can you check?', 'Measure both in centimeters. The one with more centimeters is longer.'], ['أيهما أطول: يدك أم الملعقة؟ كيف نتأكد؟', 'نقيس الاثنتين بالسنتيمتر. التي عددها أكبر هي الأطول.']] },
  { id: 'addition-subtraction/G1', title: ['Add and subtract to 20', 'الجمع والطرح حتى 20'],
    learn: [['Make 10, like {8 + 2}', 'تكوين العشرة، مثل {8 + 2}'], ['Add past 10, like {8 + 5}', 'الجمع مع تجاوز العشرة، مثل {8 + 5}'], ['Subtract, like {13 − 5}', 'الطرح، مثل {13 − 5}']],
    words: ['make-10', 'total', 'fact-family', 'difference'],
    act: ['Make 10 with dates', 'نكوّن 10 بالتمر'], need: ['13 dates, or any small things', '13 تمرة، أو أي أشياء صغيرة'], min: 5,
    steps: [
      ['Make a group of 8. Make a group of 5.', 'كوّنوا مجموعة من 8 تمرات، ومجموعة من 5 تمرات.', V(things('date', 8, 18, 30), things('date', 5, 152, 30, 5, 'light'), T(65, 100, 8, 26, 'red'), T(200, 100, 5, 26, 'red'))],
      ['Take 2 from the group of 5. Put them with the 8. Now there are 10 and 3.', 'خذوا تمرتين من مجموعة الـ5، وضعوهما مع مجموعة الـ8. لدينا الآن 10 و3.', V(things('date', 8, 18, 30), things('date', 2, 90, 58, 5, 'light'), things('date', 3, 176, 40, 5, 'light'), T(65, 100, 10, 26, 'red'), T(200, 100, 3, 26, 'red'))],
      ['Ask: **“How many altogether?”** {10 + 3 = 13}, so {8 + 5 = 13}.', 'اسألوا: **«كم تمرة لدينا؟»** {10 + 3 = 13}، إذن {8 + 5 = 13}.', V(eq(38, '10 + 3 = 13', 'ink'), eq(84, '8 + 5 = 13'))]],
    ask: [['There are 13 dates. We eat 5. How many are left? How do you know?', '8 dates are left, because {8 + 5 = 13}.'], ['لدينا 13 تمرة. أكلنا 5 تمرات. كم تمرة بقيت؟ كيف عرفت؟', 'بقيت 8 تمرات، لأن {8 + 5 = 13}.']] }
];
