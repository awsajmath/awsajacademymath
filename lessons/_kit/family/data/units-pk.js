// Family pages for the 18 PK4 units. Same shape as _sample.js.
const { V, T, eq, L, box, dot, poly, things, cup, glass, spoon, plate, dish, ball, book, can, arrow, at, rng } = require('../draw.js');
const K = '#1d2a3a', RED = '#d62839';
const P = (d, f = 'none', w = 4, s = K) => `<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
const ring = (x, y, rx, ry = rx) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="none" stroke="${RED}" stroke-width="4"/>`;
const sock = (x, y, c, s = 1) => at(x, y, s, P('M-12 -26h22v28l14 12q8 12 -8 14h-12q-16 -8 -16 -22z', c), L(-12, -16, 10, -16, K, 3));
const BL = '#a9d2f5', RD = '#f08a8a', GD = '#ffd66b', GN = '#bfe3b4', LI = '#d9ccf3';
const shoe = (x, y, c, s = 1) => at(x, y, s, P('M-24 -16h16l4 8l20 6q10 3 8 14h-48z', c), L(-24, 6, 24, 6, K, 4));
// a hand with n fingers up (5 = with the thumb); side -1 puts the thumb on the left
const hand = (x, y, n, s = 1, side = 1, c = '#f3cf8a') => at(x, y, s, `<g transform="scale(${side} 1)">`, n > 4 ? P('M16 12L31 -6q6 -4 9 3L22 28z', c, 3.5) : '', rng(4).map(i => { const up = i < Math.min(n, 4), h = up ? [26, 32, 34, 28][i] : 7; return `<rect x="${-20 + i * 10}" y="${-h}" width="10" height="${h + 6}" rx="5" fill="${c}" stroke="${K}" stroke-width="3.5"/>`; }), P('M-20 1h40v20q-2 14 -10 16h-20q-8 -2 -10 -16z', c, 3.5), '</g>');
const foot = (x, y, s, c = '#f3cf8a') => at(x, y, s, `<path d="M-13 -14q14 -9 27 0q3 18 -4 26q2 22 -10 24q-12 -1 -11 -20q-4 -12 -2 -30z" fill="${c}" stroke="${K}" stroke-width="${3.5 / s}"/>`, [[-12, -23, 5.5], [-2, -26, 4.5], [6, -26, 4], [12, -23, 3.6], [17, -18, 3.2]].map(([a, b, r]) => `<circle cx="${a}" cy="${b}" r="${r}" fill="${c}" stroke="${K}" stroke-width="${2.6 / s}"/>`));
const person = (x, base, h, c) => { const s = h / 100; return at(x, base - h, s, P('M-9 66v32M9 66v32', 'none', 8), P('M-16 34h32l6 36h-44z', c), P('M-16 38l-12 22M16 38l12 22', 'none', 7), dot(0, 17, 16, '#f3cf8a'), dot(-5, 16, 1), dot(5, 16, 1), P('M-5 23q5 4 10 0', 'none', 2.5)); };
const towel = (x, y, w, h, c = LI) => P(`M${x} ${y}q${w / 4} -7 ${w / 2} 0t${w / 2} 0v${h}q${-w / 4} 7 ${-w / 2} 0t${-w / 2} 0z`, c) + L(x + 6, y + h - 10, x + w - 6, y + h - 10, K, 2.5);
const table = (x, y, w, h) => box(x, y, w, 10, '#c98d5a', 2) + box(x + 6, y + 10, 9, h, '#c98d5a', 1) + box(x + w - 15, y + 10, 9, h, '#c98d5a', 1);
const breadBit = (x, y, s = 1) => at(x, y, s, P('M-13 9v-12q-6 -10 6 -11h14q12 1 6 11v12z', '#f3cf8a', 3.5));
const slice = (x, y, r = 11) => dot(x, y, r, GN) + `<circle cx="${x}" cy="${y}" r="${r * .55}" fill="#eaf7e4" stroke="#5c9a55" stroke-width="1.5"/>`;
const tray = (x, y, rx, ry) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="#eef2f6" stroke="${K}" stroke-width="3.5"/>`;
const flat = (x, y, c, w = 74) => `<rect x="${x}" y="${y}" width="${w}" height="16" rx="3" fill="${c}" stroke="${K}" stroke-width="3.5"/>`;
const pile = (x, base, cs) => cs.map((c, i) => flat(x, base - 16 * (i + 1), c)).join('');
const cube = (x, y, z, c = '#e9c08c') => at(x, y, z / 40, box(-20, -20, 40, 40, c, 2), P('M-20 -20l10 -9h40l-10 9zM20 -20l10 -9v40l-10 9z', c));
const basin = (...g) => `<rect x="14" y="42" width="232" height="70" fill="#c9e6fa"/>` + g.flat().join('') + P('M14 22v90h232v-90');
const key = (x, y, s = 1) => at(x, y, s, `<circle cx="-14" cy="0" r="9" fill="none" stroke="${K}" stroke-width="5"/>`, P('M-5 0h28M22 0v8M13 0v7', 'none', 5));
const penny = (x, y) => `<ellipse cx="${x}" cy="${y}" rx="15" ry="7" fill="#dfe5ea" stroke="${K}" stroke-width="3.5"/>`;
const lid = (x, y) => box(x - 17, y - 8, 34, 15, '#f08a8a', 3) + [-8, 0, 8].map(i => L(x + i, y - 4, x + i, y + 3, K, 2)).join('');
const pen = (x, y) => P(`M${x - 34} ${y - 6}h54l14 6l-14 6h-54z`, GD, 3.5);
const flatSpoon = (x, y, s = 1) => `<g transform="translate(${x} ${y}) rotate(90) scale(${s})">${spoon(0, 0)}</g>`;
// the balance made with a child's arms: the left hand is d lower
const arms = (d, l, r) => at(130, 0, 1, P('M-10 92v22M10 92v22', 'none', 7), P(`M-14 50L-62 ${56 + d}M14 50L62 ${56 - d}`, 'none', 8), P('M-16 46h32l5 48h-42z', GN), dot(0, 27, 17, '#f3cf8a'), dot(-6, 26, 1), dot(6, 26, 1), P('M-5 34q5 4 10 0', 'none', 2.5)) + l + r;

module.exports = [
  { id: 'PK.CC.1', title: ['Match, sort and compare', 'المطابقة والتصنيف والمقارنة'],
    learn: [['Match things that are the same', 'المطابقة بين الأشياء المتشابهة'], ['Sort things into groups', 'تصنيف الأشياء في مجموعات'], ['Compare two groups: which has more, which has fewer?', 'المقارنة بين مجموعتين: أيهما أكثر؟ وأيهما أقل؟']],
    words: ['same', 'sort', 'more', 'fewer'],
    act: ['Sort the socks', 'نصنّف الجوارب'], need: ['4 socks (2 blue, 2 red), 3 spoons', '4 جوارب (أزرقان وأحمران) و3 ملاعق'], min: 5,
    steps: [
      ['Mix the socks and spoons. Hold a blue sock. Ask: **“Which sock is the same?”** The other blue sock.', 'اخلطوا الجوارب والملاعق. أمسكوا جوربًا أزرق. اسألوا: **«أي جورب يشبهه؟»** الجورب الأزرق الآخر.', V(sock(36, 32, BL, .85), spoon(98, 32, .8), sock(160, 32, RD, .85), spoon(222, 32, .8), sock(66, 88, RD, .85), spoon(130, 88, .8), sock(190, 88, BL, .85), ring(37, 32, 28, 29), ring(191, 88, 28, 29))],
      ['Sort them. Socks go here. Spoons go there. Ask: **“Where does this spoon go?”** With the spoons.', 'صنّفوها: الجوارب هنا، والملاعق هناك. اسألوا: **«أين نضع هذه الملعقة؟»** مع الملاعق.', V(box(4, 6, 146, 108, 'white', 10), box(160, 6, 96, 108, 'white', 10), sock(40, 34, BL, .72), sock(110, 34, BL, .72), sock(40, 86, RD, .72), sock(110, 86, RD, .72), spoon(182, 62, .95), spoon(208, 62, .95), spoon(234, 62, .95))],
      ['Put one spoon next to each sock. Ask: **“Are there more socks or more spoons?”** More socks. One sock has no spoon.', 'ضعوا ملعقة بجانب كل جورب. اسألوا: **«أيهما أكثر: الجوارب أم الملاعق؟»** الجوارب أكثر. بقي جورب واحد بلا ملعقة.', V([BL, BL, RD, RD].map((c, i) => sock(34 + i * 62, 34, c, .85)), rng(3).map(i => spoon(34 + i * 62, 90, .8)), ring(222, 35, 28, 32))]],
    ask: [['We have 3 cups and 2 plates. Which are fewer? How do we know?', 'The plates. One cup has no plate.'], ['لدينا 3 أكواب وطبقان. أيهما أقل: الأكواب أم الأطباق؟ كيف نعرف؟', 'الأطباق أقل، لأن كوبًا واحدًا بقي بلا طبق.']] },

  { id: 'PK.G.1', title: ['Compare size and make patterns', 'مقارنة الأحجام وتكوين الأنماط'],
    learn: [['Compare size: big and small, tall and short', 'المقارنة بين الكبير والصغير، والطويل والقصير'], ['Copy and continue a pattern', 'نسخ نمط وإكماله'], ['Make our own pattern', 'تكوين نمط جديد']],
    words: ['big', 'small', 'pattern', 'continue'],
    act: ['Make a spoon pattern', 'نكوّن نمطًا بالملاعق'], need: ['3 big spoons, 2 small spoons', '3 ملاعق كبيرة وملعقتان صغيرتان'], min: 5,
    steps: [
      ['Show 1 big spoon and 1 small spoon. Ask: **“Which spoon is big?”** Your child points to it.', 'ضعوا ملعقة كبيرة وملعقة صغيرة. اسألوا: **«أي ملعقة هي الكبيرة؟»** يشير طفلكم إليها.', V(spoon(90, 62, 1.6), spoon(170, 78, .85), ring(90, 60, 40, 57))],
      ['Make a pattern: big, small, big, small. Point to each spoon and say the words together.', 'كوّنوا نمطًا: كبيرة، صغيرة، كبيرة، صغيرة. أشيروا إلى كل ملعقة وقولوا الكلمات معًا.', V([1.45, .8, 1.45, .8].map((s, i) => spoon(40 + i * 60, s > 1 ? 64 : 82, s)))],
      ['Ask: **“Which spoon comes next?”** A big spoon. Your child puts it down to continue the pattern.', 'اسألوا: **«أي ملعقة هي التالية؟»** ملعقة كبيرة. يضعها طفلكم لإكمال النمط.', V([1.35, .75, 1.35, .75, 1.35].map((s, i) => spoon(28 + i * 50, s > 1 ? 63 : 80, s)), ring(228, 61, 27, 54))]],
    ask: [['Cup, plate, cup, plate. What comes next? How do we know?', 'A cup. The pattern says “cup, plate” again and again.'], ['كوب، طبق، كوب، طبق. ما التالي؟ كيف نعرف؟', 'كوب، لأن النمط يتكرر: كوب، طبق.']] },

  { id: 'PK.MD.1', title: ['Heavy and light, full and empty', 'ثقيل وخفيف، ممتلئ وفارغ'],
    learn: [['Compare two things: which is heavier, which is lighter?', 'المقارنة بين شيئين: أيهما أثقل؟ وأيهما أخف؟'], ['Use a balance scale', 'استعمال الميزان'], ['Find out which cup or bowl holds more', 'معرفة أي وعاء يتسع لكمية أكبر']],
    words: ['heavier', 'lighter', 'full', 'holds-more'],
    act: ['Full cup, empty cup', 'كوب ممتلئ وكوب فارغ'], need: ['2 plastic cups of the same size, a big bowl, water', 'كوبان متشابهان من البلاستيك، ووعاء كبير، وماء'], min: 5,
    steps: [
      ['Fill one cup with water. Leave the other cup empty. Ask: **“Which cup is full?”** Your child points to it.', 'املؤوا كوبًا بالماء، واتركوا الكوب الآخر فارغًا. اسألوا: **«أي كوب ممتلئ؟»** يشير طفلكم إليه.', V(glass(85, 60, .92, 1.45), glass(180, 60, 0, 1.45), ring(85, 60, 46, 54))],
      ['Your child holds one cup in each hand. Ask: **“Which cup is heavier?”** The full cup.', 'يمسك طفلكم كوبًا في كل يد. اسألوا: **«أي كوب أثقل؟»** الكوب الممتلئ.', V(arms(20, glass(54, 78, .92, .8), glass(206, 38, 0, .8)), arrow(20, 58, 20, 96))],
      ['Pour the full cup into the bowl. Ask: **“Is the bowl full now?”** No. The bowl holds more than the cup.', 'اسكبوا ماء الكوب الممتلئ في الوعاء. اسألوا: **«هل امتلأ الوعاء؟»** لا. الوعاء يتسع لماء أكثر من الكوب.', V(glass(48, 74, 0, 1), arrow(80, 74, 108, 74), P('M133 88h94q-9 22 -22 22h-50q-13 0 -22 -22z', '#a9d2f5', 1), P('M122 46h116q-2 64 -34 64h-48q-32 0 -34 -64z'))]],
    ask: [['Which is lighter, a shoe or a sock? How can we check?', 'The sock is lighter. Hold one in each hand and feel which is lighter.'], ['أيهما أخف: الحذاء أم الجورب؟ كيف نتأكد؟', 'الجورب أخف. نمسك كل واحد منهما بيد، فنشعر أيهما أخف.']] },

  { id: 'PK.CC.2', title: ['Numbers 1, 2 and 3', 'الأعداد 1 و2 و3'],
    learn: [['Look and say how many, up to 3', 'ننظر ونقول كم العدد، حتى 3'], ['Show 1, 2 and 3 with fingers and things', 'إظهار الأعداد 1 و2 و3 بالأصابع والأشياء'], ['Find 1 more and 1 less', 'إيجاد العدد الأكثر بواحد والعدد الأقل بواحد']],
    words: ['how-many', 'show', 'one-more', 'now'],
    act: ['Look quickly', 'ننظر بسرعة'], need: ['3 cups, a small towel', '3 أكواب ومنشفة صغيرة'], min: 5,
    steps: [
      ['Show 2 cups. Then cover them with the towel. Ask: **“How many cups did you see?”** 2 cups.', 'ضعوا كوبين أمام طفلكم، ثم غطّوهما بالمنشفة. اسألوا: **«كم كوبًا رأينا؟»** كوبان.', V(cup(34, 60, 'blue', .95), cup(90, 60, 'blue', .95), arrow(124, 60, 150, 60), towel(162, 28, 90, 64))],
      ['Take off the towel. Put 1 more cup. Ask: **“How many cups now?”** 3 cups.', 'ارفعوا المنشفة. ضعوا كوبًا آخر. اسألوا: **«كم كوبًا لدينا الآن؟»** 3 أكواب.', V(cup(50, 42), cup(115, 42), cup(195, 42, 'gold'), T(155, 42, '+', 26), T(130, 98, 3, 32, 'red'))],
      ['Take 1 cup away. Ask: **“How many cups now?”** 2 cups. Your child shows 2 fingers.', 'أبعدوا كوبًا واحدًا. اسألوا: **«كم كوبًا لدينا الآن؟»** كوبان. يُظهر طفلكم إصبعين.', V(cup(40, 42), cup(100, 42), T(70, 98, 2, 32, 'red'), at(200, 66, 1.25, hand(0, 0, 2)))]],
    ask: [['You have 2 dates and I have 1 date. How many dates in all? How do we know?', '3 dates, because 2 and 1 more is 3.'], ['لديك تمرتان، ولديّ تمرة واحدة. كم تمرة لدينا معًا؟ كيف نعرف؟', '3 تمرات، لأن 2 و1 يكوّنان 3.']] },

  { id: 'PK.G.2', title: ['Circles, triangles and position', 'الدائرة والمثلث ومكان الأشياء'],
    learn: [['A circle is round. It has no corners.', 'الدائرة شكل مستدير، وليس لها أركان.'], ['A triangle has 3 straight sides and 3 corners.', 'المثلث له 3 أضلاع مستقيمة و3 أركان.'], ['Say where things are: in, under, behind', 'تحديد مكان الأشياء: في، تحت، خلف']],
    words: ['circle', 'triangle', 'under', 'in'],
    act: ['Hide the shapes', 'نخفي الأشكال'], need: ['a paper circle and a paper triangle (you cut them), a table, a box', 'دائرة ومثلث من الورق (أنتم تقصّونهما)، وطاولة وصندوق'], min: 10,
    steps: [
      ['Show the circle and the triangle. Ask: **“Which shape has 3 corners?”** The triangle.', 'ضعوا الدائرة والمثلث أمام طفلكم. اسألوا: **«أي شكل له 3 أركان؟»** المثلث.', V(dot(66, 60, 42, 'blue'), poly([[186, 16], [238, 102], [134, 102]], 'gold'), [[186, 16], [238, 102], [134, 102]].map(p => `<circle cx="${p[0]}" cy="${p[1]}" r="9" fill="none" stroke="${RED}" stroke-width="4"/>`))],
      ['Put the circle under the table. Ask: **“Where is the circle?”** It is under the table.', 'ضعوا الدائرة تحت الطاولة. اسألوا: **«أين الدائرة؟»** الدائرة تحت الطاولة.', V(L(20, 112, 240, 112), table(50, 22, 160, 78), dot(130, 86, 23, 'blue'))],
      ['Put the triangle in the box. Ask: **“Where is the triangle?”** It is in the box.', 'ضعوا المثلث في الصندوق. اسألوا: **«أين المثلث؟»** المثلث في الصندوق.', V(L(20, 112, 240, 112), P('M80 54l12 -16h96l-12 16', '#d9a86c'), poly([[130, 10], [164, 78], [96, 78]], 'gold'), box(80, 54, 100, 58, '#e9c08c', 2))]],
    ask: [['Look at a round plate. Is it a circle or a triangle? Why?', 'A circle, because it is round and has no corners.'], ['ما شكل الطبق المستدير: دائرة أم مثلث؟ لماذا؟', 'دائرة، لأن الطبق مستدير وليس له أركان.']] },

  { id: 'PK.CC.3', title: ['Numbers 4 and 5', 'العددان 4 و5'],
    learn: [['Count 4 and 5 things', 'عدّ 4 أشياء و5 أشياء'], ['See 4 or 5 dots and say how many', 'النظر إلى 4 نقاط أو 5 نقاط وقول العدد'], ['Make 5 from two parts, like 3 and 2', 'تكوين العدد 5 من جزأين، مثل 3 و2']],
    words: ['count', 'in-all', 'part', 'whole'],
    act: ['5 dates on 2 plates', '5 تمرات في طبقين'], need: ['5 dates, 2 plates', '5 تمرات وطبقان'], min: 5,
    steps: [
      ['Put 5 dates on the table. Ask: **“How many dates?”** Touch and count: 1, 2, 3, 4, 5.', 'ضعوا 5 تمرات على الطاولة. اسألوا: **«كم تمرة لدينا؟»** المسوا كل تمرة وعدّوا: 1، 2، 3، 4، 5.', V(at(130, 45, 1.5, things('date', 5, -60, 0, 5, 'brown', 30)), rng(5).map(i => T(40 + i * 45, 92, i + 1, 24, 'red')))],
      ['Put 4 dates on one plate and 1 on the other. Ask: **“How many in all?”** 5 in all.', 'ضعوا 4 تمرات في طبق، وتمرة واحدة في الطبق الآخر. اسألوا: **«كم المجموع؟»** المجموع 5.', V(tray(74, 44, 60, 36), tray(196, 44, 52, 36), things('date', 4, 38, 44, 4), things('date', 1, 196, 44), T(74, 102, 4, 24), T(196, 102, 1, 24), T(135, 102, 5, 28, 'red'))],
      ['Move 1 date to the other plate. Now there are 3 and 2. Ask: **“How many in all?”** Still 5.', 'انقلوا تمرة واحدة إلى الطبق الآخر. لدينا الآن 3 و2. اسألوا: **«كم المجموع؟»** المجموع 5 أيضًا.', V(tray(74, 44, 60, 36), tray(196, 44, 52, 36), things('date', 3, 50, 44), things('date', 2, 184, 44), T(74, 102, 3, 24), T(196, 102, 2, 24), T(135, 102, 5, 28, 'red'))]],
    ask: [['How can we show 5 fingers with two hands?', 'Show 3 and 2, or 4 and 1. The whole is always 5.'], ['كيف نُظهر 5 أصابع باليدين معًا؟', 'نُظهر 3 و2، أو 4 و1. الكل دائمًا 5.']] },

  { id: 'PK.G.3', title: ['Shapes with 4 sides, day and night', 'أشكال لها 4 أضلاع، والنهار والليل'],
    learn: [['Find squares and rectangles', 'التعرّف على المربع والمستطيل'], ['Count their sides: 4 sides', 'عدّ الأضلاع: 4 أضلاع'], ['Join shapes to make new shapes', 'ضمّ الأشكال لتكوين أشكال جديدة'], ['Talk about what we do in the day and at night', 'الحديث عمّا نفعله في النهار وفي الليل']],
    words: ['square', 'rectangle', 'side', 'fold'],
    act: ['Fold a square', 'نطوي مربعًا'], need: ['a square of paper (you cut it)', 'مربع من الورق (أنتم تقصّونه)'], min: 5,
    steps: [
      ['Show the square. Ask: **“How many sides does it have?”** Touch and count each side. 4 sides.', 'ضعوا المربع أمام طفلكم. اسألوا: **«كم ضلعًا للمربع؟»** المسوا كل ضلع وعدّوا: 4 أضلاع.', V(box(94, 24, 72, 72, 'gold', 1), T(130, 11, 1, 20, 'red'), T(183, 60, 2, 20, 'red'), T(130, 110, 3, 20, 'red'), T(77, 60, 4, 20, 'red'))],
      ['Fold the square in half, side to side. Ask: **“What shape is it now?”** A rectangle.', 'اطووا المربع من المنتصف، ضلعًا على ضلع. اسألوا: **«ما الشكل الآن؟»** مستطيل.', V(box(24, 18, 84, 84, 'gold', 1), L(66, 18, 66, 102, 'red', 3.5, '7 7'), arrow(124, 60, 154, 60), box(178, 18, 42, 84, 'gold', 1))],
      ['Open the paper. Ask: **“How many small rectangles do you see?”** 2 rectangles.', 'افتحوا الورقة. اسألوا: **«كم مستطيلًا صغيرًا نرى؟»** مستطيلان.', V(box(84, 14, 46, 92, 'gold', 1), box(130, 14, 46, 92, 'blue', 1), T(107, 60, 1, 28, 'red'), T(153, 60, 2, 28, 'red'))]],
    ask: [['Is a door a square? Why?', 'No, it is a rectangle. It has 2 long sides and 2 short sides.'], ['هل شكل الباب مربع؟ لماذا؟', 'لا، شكله مستطيل، لأن له ضلعين طويلين وضلعين قصيرين.']] },

  { id: 'PK.CC.4', title: ['Numbers 0 to 5', 'الأعداد من 0 إلى 5'],
    learn: [['Zero means none', 'الصفر يعني لا شيء'], ['Count from 0 to 5 and read the numbers', 'العدّ من 0 إلى 5 وقراءة الأعداد'], ['Make 5 from two parts, like 2 and 3', 'تكوين العدد 5 من جزأين، مثل 2 و3']],
    words: ['zero', 'none', 'how-many', 'count'],
    act: ['Eat down to zero', 'نأكل حتى الصفر'], need: ['5 small pieces of bread, 1 plate', '5 قطع خبز صغيرة وطبق واحد'], min: 5,
    steps: [
      ['Put 5 pieces of bread on the plate. Ask: **“How many pieces?”** Count together. 5 pieces.', 'ضعوا 5 قطع خبز في الطبق. اسألوا: **«كم قطعة في الطبق؟»** عدّوا معًا: 5 قطع.', V(tray(98, 60, 92, 50), [0, 1, 2].map(i => breadBit(56 + i * 42, 42, 1.1)), [0, 1].map(i => breadBit(77 + i * 42, 82, 1.1)), T(226, 60, 5, 46, 'red'))],
      ['Your child eats 2 pieces. Ask: **“How many pieces are left?”** 3 pieces.', 'يأكل طفلكم قطعتين. اسألوا: **«كم قطعة بقيت؟»** 3 قطع.', V(tray(98, 60, 92, 50), [0, 1, 2].map(i => breadBit(52 + i * 46, 62, 1.2)), T(226, 60, 3, 46, 'red'))],
      ['Eat all the pieces together. Ask: **“How many are left?”** Zero. There is none on the plate.', 'كلوا كل القطع الباقية معًا. اسألوا: **«كم قطعة بقيت؟»** صفر. لا شيء في الطبق.', V(tray(98, 60, 92, 50), tray(98, 60, 66, 33), T(226, 60, 0, 46, 'red'))]],
    ask: [['How many elephants are in our home? Why?', 'Zero, because there are none. Zero means none.'], ['كم فيلًا في بيتنا؟ لماذا؟', 'صفر، لأن بيتنا ليس فيه أي فيل. الصفر يعني لا شيء.']] },

  { id: 'PK.CC.5', title: ['Numbers 6, 7 and 8, and doubles', 'الأعداد 6 و7 و8، والضعف'],
    learn: [['Count and show 6, 7 and 8', 'العدّ إلى 6 و7 و8 وإظهار الأعداد'], ['Make pairs: even and odd numbers', 'تكوين أزواج: العدد الزوجي والعدد الفردي'], ['Find doubles, like {4 + 4 = 8}', 'إيجاد الضعف، مثل {4 + 4 = 8}']],
    words: ['pair', 'even', 'odd', 'double'],
    act: ['Make pairs of shoes', 'نكوّن أزواجًا من الأحذية'], need: ['4 pairs of shoes', '4 أزواج من الأحذية'], min: 5,
    steps: [
      ['Mix all the shoes. Ask: **“How many shoes?”** Touch and count each shoe. 8 shoes.', 'اخلطوا الأحذية. اسألوا: **«كم فردة حذاء لدينا؟»** المسوا كل فردة وعدّوا: 8 فردات.', V([BL, RD, GN, BL, GD, GN, RD, GD].map((c, i) => shoe(38 + i % 4 * 61, 28 + (i > 3) * 40, c, .95)), T(130, 102, 8, 30, 'red'))],
      ['Make pairs. Ask: **“How many pairs?”** 4 pairs. Every shoe has a partner, so 8 is even.', 'كوّنوا أزواجًا. اسألوا: **«كم زوجًا لدينا؟»** 4 أزواج. لم تبقَ أي فردة وحدها، إذن 8 عدد زوجي.', V([BL, RD, GN, GD].map((c, i) => box(6 + i * 63, 6, 58, 84, 'white', 10) + shoe(35 + i * 63, 32, c, .9) + shoe(35 + i * 63, 70, c, .9) + T(35 + i * 63, 105, i + 1, 20, 'red')))],
      ['Take 1 shoe away. Ask: **“Is one shoe left alone?”** Yes. One shoe is alone, so 7 is odd.', 'أبعدوا فردة واحدة. اسألوا: **«هل بقيت فردة وحدها؟»** نعم. بقيت فردة واحدة وحدها، إذن 7 عدد فردي.', V([BL, RD, GN].map((c, i) => box(6 + i * 63, 6, 58, 84, 'white', 10) + shoe(35 + i * 63, 32, c, .9) + shoe(35 + i * 63, 70, c, .9)), shoe(226, 50, GD, .9), ring(226, 47, 29, 27), T(130, 105, 7, 22, 'red'))]],
    ask: [['We show 3 fingers on each hand. How many fingers in all? Why?', '6 fingers. 6 is double 3, because {3 + 3 = 6}.'], ['نُظهر 3 أصابع في كل يد. كم إصبعًا في المجموع؟ لماذا؟', '6 أصابع. العدد 6 هو ضعف 3، لأن {3 + 3 = 6}.']] },

  { id: 'PK.MD.2', title: ['Length, height and time', 'الطول والارتفاع والوقت'],
    learn: [['Compare length: longer and shorter', 'مقارنة الطول: أطول وأقصر'], ['Compare height: who is taller?', 'مقارنة طول الأشخاص: من الأطول؟'], ['Put things in order: first, then, finally', 'ترتيب الأحداث: أولًا، ثم، أخيرًا']],
    words: ['longer', 'shorter', 'taller', 'first'],
    act: ['Who is taller?', 'من الأطول؟'], need: ['only you and your child', 'أنتم وطفلكم فقط'], min: 5,
    steps: [
      ['Put your hand next to your child\'s hand. Start at the wrist. Ask: **“Whose hand is longer?”** Your hand.', 'ضعوا يدكم بجانب يد طفلكم، وابدؤوا من المعصم. اسألوا: **«أي يد أطول؟»** يد الكبير.', V(L(30, 110, 230, 110, K, 3, '6 7'), hand(90, 58, 5, 1.4, -1, GN), hand(172, 76.5, 5, .9, 1), arrow(30, 108, 30, 12))],
      ['Stand next to your child. Ask: **“Who is taller?”** You are taller. Your child is shorter.', 'قفوا بجانب طفلكم. اسألوا: **«من الأطول؟»** الكبير أطول، والطفل أقصر.', V(L(40, 113, 220, 113), person(100, 113, 106, GN), person(168, 113, 66, BL), arrow(48, 110, 48, 9))],
      ['Put your feet side by side. Line up the heels. Ask: **“Whose foot is shorter?”** Your child\'s foot.', 'ضعوا قدمكم بجانب قدم طفلكم، والكعبان على خط واحد. اسألوا: **«أي قدم أقصر؟»** قدم الطفل.', V(L(40, 108, 220, 108, K, 3, '6 7'), foot(100, 108 - 36 * 1.5, 1.5, GN), foot(170, 108 - 36 * .95, .95, '#f3cf8a'), ring(171, 78, 28, 37))]],
    ask: [['What do we put on first, socks or shoes? Why?', 'First socks, then shoes, because the sock goes inside the shoe.'], ['ماذا نلبس أولًا: الجوارب أم الحذاء؟ لماذا؟', 'أولًا الجوارب، ثم الحذاء، لأن الجورب يكون داخل الحذاء.']] },

  { id: 'PK.CC.6', title: ['Numbers 9 and 10, and making 10', 'العددان 9 و10، وتكوين العشرة'],
    learn: [['Count and show 9 and 10', 'العدّ إلى 9 و10 وإظهار العددين'], ['Make 10 from two parts, like 7 and 3', 'تكوين العشرة من جزأين، مثل 7 و3'], ['Find doubles, like {5 + 5 = 10}', 'إيجاد الضعف، مثل {5 + 5 = 10}']],
    words: ['ten', 'part', 'whole', 'number-bond-10'],
    act: ['How many are hidden?', 'كم ملعقة مخفية؟'], need: ['10 spoons, a small towel', '10 ملاعق ومنشفة صغيرة'], min: 5,
    steps: [
      ['Put 10 spoons on the table. Ask: **“How many spoons?”** Touch and count each spoon. 10 spoons.', 'ضعوا 10 ملاعق على الطاولة. اسألوا: **«كم ملعقة لدينا؟»** المسوا كل ملعقة وعدّوا: 10 ملاعق.', V(rng(10).map(i => spoon(18 + i * 25, 48, .95)), T(130, 102, 10, 30, 'red'))],
      ['Your child closes both eyes. Hide 3 spoons under the towel. Ask: **“How many spoons can you see?”** 7 spoons.', 'يغمض طفلكم عينيه. أخفوا 3 ملاعق تحت المنشفة. اسألوا: **«كم ملعقة نرى الآن؟»** 7 ملاعق.', V(rng(7).map(i => spoon(16 + i * 22, 48, .95)), towel(172, 18, 80, 62), T(82, 102, 7, 30, 'red'))],
      ['Ask: **“How many spoons are hidden?”** 3 spoons, because 7 and 3 make 10. Lift the towel and check.', 'اسألوا: **«كم ملعقة تحت المنشفة؟»** 3 ملاعق، لأن 7 و3 يكوّنان 10. ارفعوا المنشفة وتأكدوا.', V(rng(7).map(i => spoon(16 + i * 22, 48, .95)), box(170, 10, 84, 72, LI, 6), rng(3).map(i => spoon(188 + i * 24, 48, .95)), T(82, 102, 7, 30), T(212, 102, 3, 30, 'red'))]],
    ask: [['There are 6 dates on a plate. We want 10 dates. How many more do we need? Why?', '4 more dates, because {6 + 4 = 10}.'], ['في الطبق 6 تمرات. نريد 10 تمرات. كم تمرة أخرى نحتاج؟ لماذا؟', 'نحتاج إلى 4 تمرات، لأن {6 + 4 = 10}.']] },

  { id: 'PK.G.4', title: ['Solid shapes and patterns', 'الأشكال ثلاثية الأبعاد والأنماط'],
    learn: [['Name solid shapes in our home: a ball, a box, a can', 'التعرّف على أشكال ثلاثية الأبعاد في البيت: كرة وصندوق وعلبة'], ['Find the flat faces of a shape', 'البحث عن الوجه المسطح في الشكل'], ['Continue patterns, like cup, cup, spoon', 'إكمال الأنماط، مثل: كوب، كوب، ملعقة']],
    words: ['3d-shape', 'flat-face', 'roll', 'stack'],
    act: ['Roll or stack?', 'ندحرج ونكدّس'], need: ['1 ball, 2 small boxes, 1 can of food', 'كرة وصندوقان صغيران وعلبة طعام'], min: 5,
    steps: [
      ['Push the ball and a box on the floor. Ask: **“Which one rolls?”** The ball rolls, because it is round.', 'ادفعوا الكرة والصندوق على الأرض. اسألوا: **«أيهما يتدحرج؟»** الكرة تتدحرج، لأنها مستديرة.', V(L(10, 102, 250, 102), cube(48, 79, 46), ball(142, 77, 24, '#f08a8a'), arrow(178, 77, 236, 77))],
      ['Put one box on top of the other box. Ask: **“Why does it stay?”** The boxes have flat faces.', 'ضعوا صندوقًا فوق الصندوق الآخر. اسألوا: **«لماذا لا يقع الصندوق؟»** لأن كل صندوق له وجه مسطح.', V(L(50, 114, 210, 114), cube(124, 92, 44), cube(124, 48, 44, GD), L(103, 70, 145, 70, 'red', 5))],
      ['Take the can. Ask: **“Can it roll? Can it stack?”** Yes to both. It has a curved side and flat faces.', 'خذوا العلبة. اسألوا: **«هل تتدحرج؟ وهل نكدّسها؟»** نعم، لأن لها سطحًا منحنيًا ووجهين مسطحين.', V(L(6, 108, 254, 108), `<g transform="translate(46 82) rotate(90)">${can(0, 0, 'green', 44, 46)}</g>`, arrow(86, 82, 122, 82), cube(192, 87, 40), can(196, 36, 'green', 36, 34))]],
    ask: [['Cup, cup, spoon, cup, cup, spoon. What comes next? How do we know?', 'A cup. The repeating part is “cup, cup, spoon”.'], ['كوب، كوب، ملعقة، كوب، كوب، ملعقة. ما التالي؟ كيف نعرف؟', 'كوب، لأن الجزء المتكرر هو: كوب، كوب، ملعقة.']] },

  { id: 'PK.CC.7', title: ['Numbers beyond 10', 'الأعداد بعد 10'],
    learn: [['Make numbers with 10 and some more: 13 is 10 and 3', 'تكوين الأعداد من 10 وعدد آخر: 13 هو 10 و3'], ['Count to 20 and beyond', 'العدّ إلى 20 وما بعده'], ['Say the number before and the number after', 'معرفة العدد الذي قبل والعدد الذي بعد']],
    words: ['ten', 'and', 'after', 'before'],
    act: ['Count our fingers', 'نعدّ أصابعنا'], need: ['your hands and your child\'s hands', 'أيديكم ويدا طفلكم'], min: 5,
    steps: [
      ['Show all your fingers. Ask: **“How many fingers?”** Count together. 10 fingers.', 'ارفعوا كل أصابعكم. اسألوا: **«كم إصبعًا لدينا؟»** عدّوا معًا: 10 أصابع.', V(hand(62, 56, 5, 1.35, -1, GN), hand(128, 56, 5, 1.35, 1, GN), T(222, 60, 10, 38, 'red'))],
      ['Your child shows 3 fingers. Count on: 11, 12, 13. Ask: **“How many in all?”** 10 and 3 is 13.', 'يرفع طفلكم 3 أصابع. تابعوا العدّ: 11، 12، 13. اسألوا: **«كم المجموع؟»** 10 و3 يكوّنان 13.', V(hand(42, 42, 5, .95, -1, GN), hand(88, 42, 5, .95, 1, GN), T(150, 40, '+', 26), hand(208, 42, 3, .95), eq(103, '10 + 3 = 13'))],
      ['Your child shows 1 more finger. Ask: **“What number comes after 13?”** 14. It is 10 and 4.', 'يرفع طفلكم إصبعًا آخر. اسألوا: **«ما العدد الذي يأتي بعد 13؟»** العدد 14، وهو 10 و4.', V(hand(42, 42, 5, .95, -1, GN), hand(88, 42, 5, .95, 1, GN), T(150, 40, '+', 26), hand(208, 42, 4, .95), eq(103, '10 + 4 = 14'))]],
    ask: [['What number comes before 12? How do we know?', '11, because we count 10, 11, 12.'], ['ما العدد الذي يأتي قبل 12؟ كيف نعرف؟', 'العدد 11، لأننا نعدّ: 10، 11، 12.']] },

  { id: 'PK.OA.1', title: ['Add and take away', 'الجمع والطرح'],
    learn: [['Add more and say how many now', 'نضيف أشياء ونقول كم العدد الآن'], ['Take away and say how many are left', 'نأخذ أشياء ونقول كم الباقي'], ['Find how many we added or took away', 'معرفة كم أضفنا أو كم أخذنا']],
    words: ['now', 'added', 'take-away', 'left-remaining'],
    act: ['Build with books', 'نبني بالكتب'], need: ['6 books', '6 كتب'], min: 5,
    steps: [
      ['Make a pile of 3 books. Add 2 books. Ask: **“How many books now?”** 5 books.', 'ضعوا 3 كتب بعضها فوق بعض. أضيفوا كتابين. اسألوا: **«كم كتابًا لدينا الآن؟»** 5 كتب.', V(L(8, 104, 120, 104), pile(27, 102, [BL, BL, BL, GD, GD]), T(190, 34, '3 + 2 =', 26), T(190, 80, 5, 44, 'red'))],
      ['Take 1 book away. Ask: **“How many books are left?”** 4 books.', 'خذوا كتابًا واحدًا. اسألوا: **«كم كتابًا بقي؟»** 4 كتب.', V(L(8, 104, 120, 104), pile(27, 102, [BL, BL, BL, GD]), T(190, 34, '5 − 1 =', 26), T(190, 80, 4, 44, 'red'))],
      ['Your child closes both eyes. Add 2 books. Now there are 6. Ask: **“How many did I add?”** 2 books.', 'يغمض طفلكم عينيه. أضيفوا كتابين. لدينا الآن 6 كتب. اسألوا: **«كم كتابًا أضفتُ؟»** كتابان.', V(L(8, 110, 120, 110), pile(27, 108, [BL, BL, BL, GD, GN, GN]), T(190, 34, '4 + ? = 6', 26), T(190, 80, 2, 44, 'red'))]],
    ask: [['There were 5 dates on a plate. Now there are 3. How many did we eat? Why?', 'We ate 2 dates, because 3 and 2 make 5.'], ['كان في الطبق 5 تمرات. الآن فيه 3 تمرات. كم تمرة أكلنا؟ لماذا؟', 'أكلنا تمرتين، لأن 3 و2 يكوّنان 5.']] },

  { id: 'PK.G.5', title: ['Put shapes together and take them apart', 'تركيب الأشكال وتفكيكها'],
    learn: [['Turn, slide and flip a shape to make it fit', 'تدوير الشكل أو تحريكه أو قلبه حتى يناسب مكانه'], ['Put shapes together to make a new shape', 'تركيب الأشكال لتكوين شكل جديد'], ['Cut or fold a shape into smaller shapes', 'قص الشكل أو طيّه إلى أشكال أصغر']],
    words: ['piece', 'turn', 'fit', 'make'],
    act: ['Bread shapes', 'أشكال من الخبز'], need: ['a square of bread or paper', 'مربع من الخبز أو الورق'], min: 5,
    steps: [
      ['You cut the square from corner to corner. Ask: **“What shapes are the 2 pieces?”** Triangles.', 'اقطعوا أنتم المربع من ركن إلى الركن المقابل. اسألوا: **«ما شكل القطعتين؟»** مثلثان.', V(poly([[24, 20], [104, 20], [24, 100]], 'bread'), poly([[104, 20], [104, 100], [24, 100]], 'bread'), L(104, 20, 24, 100, 'red', 4, '8 8'), arrow(116, 60, 142, 60), poly([[156, 14], [228, 14], [156, 86]], 'bread'), poly([[248, 34], [248, 106], [176, 106]], 'bread'))],
      ['Mix the 2 pieces. Ask: **“Can we make the square again?”** Yes. Turn them and put the long sides together.', 'اخلطوا القطعتين. اسألوا: **«هل يمكننا تكوين المربع مرة أخرى؟»** نعم. نديرهما ونضع الضلعين الطويلين معًا.', V(poly([[16, 44], [68, 96], [16, 96]], 'bread'), poly([[60, 18], [112, 18], [112, 70]], 'bread'), arrow(122, 60, 148, 60), poly([[162, 18], [246, 18], [162, 102]], 'bread'), poly([[246, 18], [246, 102], [162, 102]], 'bread'))],
      ['Now make one big triangle, like the picture. Ask: **“How many small triangles are in it?”** 2.', 'كوّنوا الآن مثلثًا كبيرًا كما في الصورة. اسألوا: **«كم مثلثًا صغيرًا فيه؟»** مثلثان.', V(poly([[130, 14], [130, 104], [40, 104]], 'bread'), poly([[130, 14], [220, 104], [130, 104]], 'bread'), T(104, 80, 1, 28, 'red'), T(156, 80, 2, 28, 'red'))]],
    ask: [['Can 2 squares of the same size make a rectangle? How can we check?', 'Yes. Put them side by side. We get a rectangle.'], ['هل يمكن أن يكوّن مربعان متساويان مستطيلًا؟ كيف نتأكد؟', 'نعم. نضع أحدهما بجانب الآخر، فيتكوّن مستطيل.']] },

  { id: 'PK.CC.8', title: ['Share and make groups', 'التوزيع وتكوين المجموعات'],
    learn: [['Share so that each one gets the same number', 'التوزيع بالتساوي: كل واحد يأخذ نفس العدد'], ['Make groups of 2 and count the groups', 'تكوين مجموعات من اثنين وعدّها'], ['See if any are left over', 'معرفة هل بقي شيء بعد التوزيع']],
    words: ['share', 'fair', 'each', 'left-over'],
    act: ['Share the cucumber', 'نوزّع الخيار'], need: ['7 slices of cucumber (you cut them), 2 plates', '7 شرائح خيار (أنتم تقطعونها) وطبقان'], min: 5,
    steps: [
      ['Your child shares 6 slices on 2 plates. Ask: **“How many on each plate?”** 3 slices. It is fair.', 'يوزّع طفلكم 6 شرائح على طبقين. اسألوا: **«كم شريحة في كل طبق؟»** 3 شرائح. التوزيع عادل.', V([68, 192].map(x => tray(x, 44, 54, 36) + rng(3).map(i => slice(x - 28 + i * 28, 44, 12)).join('') + T(x, 102, 3, 28, 'red')))],
      ['Now share 7 slices. Ask: **“Is one left over?”** Yes. Each plate has 3, and 1 is left over.', 'وزّعوا الآن 7 شرائح. اسألوا: **«هل بقي شيء؟»** نعم. في كل طبق 3 شرائح، والباقي شريحة واحدة.', V([50, 150].map(x => tray(x, 44, 47, 34) + rng(3).map(i => slice(x - 25 + i * 25, 44, 11)).join('') + T(x, 102, 3, 26)), slice(235, 44, 11), ring(235, 44, 20, 20), T(235, 102, 1, 28, 'red'))],
      ['Take 6 slices again. Make groups of 2. Ask: **“How many groups?”** 3 groups.', 'خذوا 6 شرائح مرة أخرى. ضعوا كل شريحتين في مجموعة. اسألوا: **«كم مجموعة لدينا؟»** 3 مجموعات.', V([47, 130, 213].map((x, i) => box(x - 37, 16, 74, 54, 'white', 14) + slice(x - 16, 43, 13) + slice(x + 16, 43, 13) + T(x, 98, i + 1, 26, 'red')))]],
    ask: [['2 children share 4 dates. How many dates does each child get? Is it fair?', '2 dates each. It is fair, because they get the same number.'], ['طفلان يتقاسمان 4 تمرات. كم تمرة يأخذ كل واحد؟ هل هذا عادل؟', 'يأخذ كل واحد تمرتين. هذا عادل، لأن لهما نفس العدد.']] },

  { id: 'PK.G.6', title: ['Patterns and maps', 'الأنماط والخرائط'],
    learn: [['Make a pattern and say its rule', 'تكوين نمط وقول قاعدته'], ['Say where: next to, between, above', 'تحديد المكان: بجانب، بين، فوق'], ['Read and draw a simple map', 'قراءة خريطة بسيطة ورسمها']],
    pics: { between: V(cube(42, 74, 48), cup(130, 72, 'blue', 1.05), book(218, 66, 'green', 1.1), ring(130, 70, 35, 43)) },
    words: ['map', 'next-to', 'between', 'pattern'],
    act: ['Find the toy', 'نبحث عن اللعبة'], need: ['box, cup, book, toy, paper, pencil', 'صندوق وكوب وكتاب ولعبة وورقة وقلم'], min: 10,
    steps: [
      ['Put a box, a cup and a book in a row. Ask: **“What is between the box and the book?”** The cup.', 'ضعوا صندوقًا وكوبًا وكتابًا في صف. اسألوا: **«ماذا يوجد بين الصندوق والكتاب؟»** الكوب.', V(L(10, 100, 250, 100), cube(42, 74, 48), cup(130, 72, 'blue', 1.05), book(218, 66, 'green', 1.1), ring(130, 70, 35, 43))],
      ['Draw a map: a square, a circle, a rectangle. Ask: **“Which shape is the cup?”** The circle in the middle.', 'ارسموا خريطة: مربع ودائرة ومستطيل. اسألوا: **«أي شكل هو الكوب؟»** الدائرة التي في الوسط.', V(box(8, 8, 244, 104, '#FFF8E1', 6), box(30, 40, 42, 42, '#e9c08c', 1), dot(124, 61, 21, 'blue'), box(182, 32, 38, 58, 'green', 1), ring(124, 61, 33, 33))],
      ['Hide the toy next to the box. Draw X there on the map. Ask: **“Where is the toy?”** Next to the box.', 'أخفوا اللعبة بجانب الصندوق. ارسموا علامة هناك على الخريطة. اسألوا: **«أين اللعبة؟»** بجانب الصندوق.', V(box(8, 8, 244, 104, '#FFF8E1', 6), box(54, 40, 42, 42, '#e9c08c', 1), dot(142, 61, 21, 'blue'), box(194, 32, 38, 58, 'green', 1), L(24, 52, 42, 70, 'red', 6), L(42, 52, 24, 70, 'red', 6))]],
    ask: [['Clap, jump, jump, clap, jump, jump. What comes next? How do we know?', 'A clap. The pattern says “clap, jump, jump” again and again.'], ['تصفيق، قفز، قفز، تصفيق، قفز، قفز. ما التالي؟ كيف نعرف؟', 'تصفيق، لأن النمط يتكرر: تصفيق، قفز، قفز.']] },

  { id: 'PK.G.7', title: ['Patterns and relationships', 'الأنماط والعلاقات'],
    learn: [['Guess first, then try and check', 'نخمّن أولًا، ثم نجرّب ونتحقق'], ['Sort things and count how many in all', 'تصنيف الأشياء وإيجاد المجموع'], ['Find things of the same length', 'إيجاد أشياء لها نفس الطول']],
    words: ['float', 'sink', 'how-many', 'in-all'],
    act: ['Float or sink?', 'يطفو أم يغرق؟'], need: ['a big bowl of water, a metal spoon, a coin, a metal door key, a wooden pencil, a plastic bottle lid. Stay with your child.', 'وعاء ماء كبير، وملعقة معدنية، وقطعة نقود، ومفتاح باب معدني، وقلم رصاص خشبي، وغطاء زجاجة بلاستيكي. ابقوا مع طفلكم.'], min: 10,
    steps: [
      ['Hold the spoon. Ask: **“Will it float or sink?”** Put it in the water and check. It sinks.', 'أمسكوا الملعقة. اسألوا: **«هل تطفو أم تغرق؟»** ضعوها في الماء وتحققوا. الملعقة تغرق.', V(basin(flatSpoon(130, 96, 1.05)), arrow(130, 8, 130, 72))],
      ['Try the coin, the key, the pencil and the lid. Ask: **“Which things float?”** The pencil and the lid.', 'جرّبوا قطعة النقود والمفتاح والقلم والغطاء. اسألوا: **«ما الأشياء التي تطفو؟»** القلم والغطاء.', V(basin(penny(76, 101), key(182, 98)), pen(84, 42), lid(184, 41), ring(84, 42, 48, 17), ring(184, 41, 29, 18))],
      ['Count: 3 things sink and 2 things float. Ask: **“How many things in all?”** 5 things.', 'عدّوا: 3 أشياء تغرق، وشيئان يطفوان. اسألوا: **«كم المجموع؟»** المجموع 5 أشياء.', V(box(6, 6, 138, 68, '#c9e6fa', 8), box(154, 6, 100, 68, 'white', 8), flatSpoon(72, 24, .95), penny(40, 54), key(98, 54, .95), pen(204, 26), lid(204, 55), eq(99, '3 + 2 = 5'))]],
    ask: [['Are 2 pencils the same length? How can we check?', 'Put them side by side and line up one end. Then look at the other end.'], ['هل للقلمين نفس الطول؟ كيف نتحقق؟', 'نضع القلمين جنبًا إلى جنب، ونبدأ من خط واحد. ثم ننظر إلى الطرف الآخر.']] }
];
