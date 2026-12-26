# Math word bank

One English term per idea, the same kid definition in every grade, sentence frames, and the Arabic school word with an English-letter form so students who cannot read Arabic script can say it (key words only, never sentences).

Made from `lessons/_kit/wordbank.py` (`python3 wordbank.py --md > WORDBANK.md`). Grade is the grade the term is first taught as a vocab chip in our lessons, or the CCSS grade where no lesson teaches it yet.

In code: `from wordbank import ar, translit, entry, frames, standard, unknown_terms`.

**478 terms**, 70 other forms with their own Arabic. By grade first used: PK 115, K 79, G1 62, G2 71, G3 44, G4 46, G5 61. **297 Arabic words to confirm** (marked check).

## Rules for teacher notes and slides
1. Use the bank's term every time, in every grade. If a problem uses another word (sum, altogether, in all), read it, then say the bank's term.
2. Steps are short imperative sentences, one action each, about 12 words or fewer: "Count the groups." Not "Now we are going to count the groups."
3. Teach a term with its kid definition, word for word, the same in every grade. Show it with a picture or gesture.
4. Students speak in the sentence frames. Rehearse: choral, partner, on your own.
5. PK4 and K say the simpler word in the Early column (count forward, take away, corner); the bank term starts in Grade 1.
6. Grade 3 may say "the top number" and "the bottom number" beside numerator and denominator; from Grade 4 use numerator and denominator.
7. Arabic: show the Arabic word and its English-letter form for key terms only (the vocab chips), never for sentences or frames.
8. Never use a word in a term's "Do not use" column. No em dashes. US spelling. Qatari money only: dirhams and riyals (dh coins, QR notes); no $, ¢, cents, dollars or coin names.
9. Math rules: DMSB long division; the multiplication chart is read down the columns; never "add a zero" or "move the decimal point" (the digits move, the point stays).

## Early words (PK4 and K)

| Term (Grade 1 on) | Say in PK4 and K |
|---|---|
| count on | count forward |
| count back | count backward |
| subtract | take away |
| vertex | corner |
| equal to | the same as |
| greater than | more than |

## Counting

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **1 less** | PK | The number just before. | 1 less than ___ is ___. | <span dir="rtl" lang="ar">أقل بواحد</span> | aqall bi-wahid (check) |  |  |
| **1 more** | PK | The next number when we count. | 1 more than ___ is ___. | <span dir="rtl" lang="ar">أكثر بواحد</span> | akthar bi-wahid (check) |  | plus one, add one more |
| **after** | PK | The number just after: 1 more. | ___ comes after ___. | <span dir="rtl" lang="ar">بعد</span> | ba'd |  | in front of |
| **and** | PK | Put with it. | ___ and ___. | <span dir="rtl" lang="ar">و</span> | wa (check) |  |  |
| **arrangement** | PK | The way we lay them out. | My arrangement shows ___. | <span dir="rtl" lang="ar">تنظيم</span> | tanzim (check) |  |  |
| **before** | PK | The number just before: 1 less. | ___ comes before ___. | <span dir="rtl" lang="ar">قبل</span> | qabl |  | behind |
| **count** | PK | Touch each one and say one number. | I count: 1, 2, 3, ___. | <span dir="rtl" lang="ar">عدّ</span> | 'add |  |  |
| **different** | PK | Not the same. | ___ and ___ are different. | <span dir="rtl" lang="ar">مختلف</span> | mukhtalif (check) |  |  |
| **dot plate** | PK | A plate with dots on it. | The dot plate shows ___. | <span dir="rtl" lang="ar">صحن النقاط</span> | sahn an-niqat (check) |  |  |
| **each** | PK | Every one, one at a time. | Each ___ has ___. | <span dir="rtl" lang="ar">كل واحد</span> | kull wahid (check) |  |  |
| **fewer** | PK | A smaller number of things you count. | ___ has fewer than ___. | <span dir="rtl" lang="ar">أقل</span> | aqall | less |  |
| **five frame** | PK | A frame with 5 boxes in a row. | ___ in the five frame. ___ more make 5. | <span dir="rtl" lang="ar">إطار الخمسة</span> | itar al-khamsa (check) |  |  |
| **group** | PK | Things put together. | There are ___ in the group. | <span dir="rtl" lang="ar">مجموعة</span> | majmu'a |  |  |
| **how many** | PK | The last number we say when we count. | There are ___. | <span dir="rtl" lang="ar">كم</span> | kam |  | the amount |
| **match** | PK | Goes with the one that is the same. | ___ matches ___. | <span dir="rtl" lang="ar">مطابقة</span> | mutabaqa (check) |  |  |
| **missing** | PK | Not there: the gap. | ___ is missing. | <span dir="rtl" lang="ar">مفقود</span> | mafqud (check) |  |  |
| **next** | PK | The number just after: 1 more. | The next number is ___. | <span dir="rtl" lang="ar">التالي</span> | at-tali | comes next |  |
| **nine** | PK | 9: one less than ten. | I see nine ___. | <span dir="rtl" lang="ar">تسعة</span> | tis'a (check) |  |  |
| **none** | PK | Not any: 0. | There are none. | <span dir="rtl" lang="ar">لا شيء</span> | la shay' (check) |  |  |
| **not** | PK | It is a different one. | It is not ___. | <span dir="rtl" lang="ar">ليس</span> | laysa (check) |  |  |
| **now** | PK | How many there are after the change. | Now there are ___. | <span dir="rtl" lang="ar">الآن</span> | al-an |  |  |
| **number** | PK | It tells how many. | The number is ___. | <span dir="rtl" lang="ar">عدد</span> | 'adad |  |  |
| **pair** | PK | 2 together. | This is a pair. | <span dir="rtl" lang="ar">زوج</span> | zawj (check) |  |  |
| **partner** | PK | One of a pair of 2. | My partner is ___. | <span dir="rtl" lang="ar">شريك</span> | sharik (check) |  |  |
| **same** | PK | Not more, not fewer. | ___ and ___ are the same. | <span dir="rtl" lang="ar">نفس العدد</span> | nafs al-'adad (check) | the same, same amount, same number |  |
| **same (alike)** | PK | Looks just like it. | ___ and ___ are the same. | <span dir="rtl" lang="ar">متشابه</span> | mutashabih (check) |  |  |
| **see** | PK | Look and know how many. | I see ___. | <span dir="rtl" lang="ar">رؤية</span> | ru'ya (check) |  |  |
| **set** | PK | Things that go together. | The set has ___. | <span dir="rtl" lang="ar">مجموعة</span> | majmu'a (check) |  |  |
| **show** | PK | Make a number with things. | I show ___ with ___. | <span dir="rtl" lang="ar">إظهار</span> | izhar (check) |  |  |
| **subitize** | PK | See how many without counting. | I see ___ without counting. | <span dir="rtl" lang="ar">إدراك العدد</span> | idrak al-'adad (check) | subitise, without counting |  |
| **zero** | PK | None, nothing there: 0. | There are zero ___. | <span dir="rtl" lang="ar">صفر</span> | sifr (check) | 0 |  |
| **10 less** | K | The number with 1 less ten. | 10 less than ___ is ___. | <span dir="rtl" lang="ar">أقل بعشرة</span> | aqall bi-'ashara (check) | ten fewer, 10 fewer |  |
| **10 more** | K | The number with 1 more ten. | 10 more than ___ is ___. | <span dir="rtl" lang="ar">أكثر بعشرة</span> | akthar bi-'ashara (check) |  |  |
| **all** | K | None missing. | All of them are ___. | <span dir="rtl" lang="ar">كل</span> | kull (check) |  |  |
| **between** | K | In the middle of two numbers. | ___ is between ___ and ___. | <span dir="rtl" lang="ar">بين</span> | bayn | in between |  |
| **closer to** | K | Nearer to. | ___ is closer to ___. | <span dir="rtl" lang="ar">أقرب إلى</span> | aqrab ila (check) | closer |  |
| **eighth (position)** | K | Number 8 in the line. | ___ is eighth. | <span dir="rtl" lang="ar">الثامن</span> | ath-thamin | 8th |  |
| **estimate** | K | A close answer, not exact. | I estimate about ___. | <span dir="rtl" lang="ar">تقدير</span> | taqdir | about | guess |
| **fifth (position)** | K | Number 5 in the line. | ___ is fifth. | <span dir="rtl" lang="ar">الخامس</span> | al-khamis | 5th |  |
| **first** | K | Number 1 in the line: at the front. | ___ is first. | <span dir="rtl" lang="ar">الأول</span> | al-awwal | 1st |  |
| **first number** | K | Where the line starts. | The first number is ___. | <span dir="rtl" lang="ar">العدد الأول</span> | al-'adad al-awwal (check) |  |  |
| **fourth (position)** | K | Number 4 in the line. | ___ is fourth. | <span dir="rtl" lang="ar">الرابع</span> | ar-rabi' | 4th |  |
| **greatest** | K | The one that is the most. | ___ is the greatest. | <span dir="rtl" lang="ar">الأكبر</span> | al-akbar | biggest, largest |  |
| **halfway** | K | The middle of two numbers. | Halfway between ___ and ___ is ___. | <span dir="rtl" lang="ar">المنتصف</span> | al-muntasaf | midpoint, the middle |  |
| **hundred square** | K | A grid of the numbers 1 to 100. | ___ is under ___ on the hundred square. | <span dir="rtl" lang="ar">لوحة المئة</span> | lawhat al-mi'a (check) |  | hundred chart, number grid, 100 chart |
| **last** | K | At the end of the line. | ___ is last. | <span dir="rtl" lang="ar">الأخير</span> | al-akhir |  |  |
| **last number** | K | Where the line ends. | The last number is ___. | <span dir="rtl" lang="ar">العدد الأخير</span> | al-'adad al-akhir (check) |  |  |
| **mark** | K | A small line for one number. | The mark shows ___. | <span dir="rtl" lang="ar">علامة</span> | 'alama | tick, tick mark |  |
| **more** | K | A greater number of things. | ___ has more than ___. | <span dir="rtl" lang="ar">أكثر</span> | akthar |  |  |
| **ninth (position)** | K | Number 9 in the line. | ___ is ninth. | <span dir="rtl" lang="ar">التاسع</span> | at-tasi' | 9th |  |
| **number line** | K | Numbers at points on a line, in order. | ___ is on the number line between ___ and ___. | <span dir="rtl" lang="ar">خط الأعداد</span> | khatt al-a'dad |  |  |
| **number track** | K | Boxes with one number in each. | The missing number is ___. | <span dir="rtl" lang="ar">شريط الأعداد</span> | sharit al-a'dad (check) |  |  |
| **order** | K | Put numbers from smallest to greatest. | In order: ___, ___, ___. | <span dir="rtl" lang="ar">ترتيب</span> | tartib | in order |  |
| **second (position)** | K | Number 2 in the line. | ___ is second. | <span dir="rtl" lang="ar">الثاني</span> | ath-thani | 2nd |  |
| **seventh (position)** | K | Number 7 in the line. | ___ is seventh. | <span dir="rtl" lang="ar">السابع</span> | as-sabi' | 7th |  |
| **sixth (position)** | K | Number 6 in the line. | ___ is sixth. | <span dir="rtl" lang="ar">السادس</span> | as-sadis | 6th |  |
| **smallest** | K | The one that is the least. | ___ is the smallest. | <span dir="rtl" lang="ar">الأصغر</span> | al-asghar | least |  |
| **ten frame** | K | A frame with 10 boxes, 2 rows of 5. | ___ in the ten frame. ___ more make 10. | <span dir="rtl" lang="ar">إطار العشرة</span> | itar al-'ashara (check) |  |  |
| **tenth (position)** | K | Number 10 in the line. | ___ is tenth. | <span dir="rtl" lang="ar">العاشر</span> | al-'ashir | 10th |  |
| **third (position)** | K | Number 3 in the line. | ___ is third. | <span dir="rtl" lang="ar">الثالث</span> | ath-thalith | 3rd |  |
| **120 chart** | G1 | The numbers 1 to 120 in rows of 10. | ___ is 10 more than ___. | <span dir="rtl" lang="ar">لوحة 120</span> | lawhat 120 (check) |  |  |
| **count back** | G1 | Start at a number and say 1 less each time. | I start at ___. I count back: ___, ___, ___. | <span dir="rtl" lang="ar">العدّ التنازلي</span> | al-'add at-tanazuli (check) | count backward | count down |
| **count on** | G1 | Start at a number and say 1 more each time. | I start at ___. I count on: ___, ___, ___. | <span dir="rtl" lang="ar">العدّ التصاعدي</span> | al-'add at-tasa'udi (check) | count forward | count up |
| **interval** | G1 | The gap between two marks. | Each interval is worth ___. | <span dir="rtl" lang="ar">فترة</span> | fatra (check) | equal intervals, equal divisions, gap |  |
| **skip count** | G1 | Count on by the same number each time. | I skip count in ___s: ___, ___, ___. | <span dir="rtl" lang="ar">العدّ القفزي</span> | al-'add al-qafzi (check) | count in 2s, count in 3s, count in 5s, count in 10s | jump count |
| **start and end** | G1 | The first and last numbers. | It starts at ___ and ends at ___. | <span dir="rtl" lang="ar">البداية والنهاية</span> | al-bidaya wan-nihaya (check) | start, end |  |
| **even** | G2 | Makes pairs with none left over. | ___ is even because ___. | <span dir="rtl" lang="ar">زوجي</span> | zawji |  |  |
| **jump** | G2 | A move along the number line. | I jump ___. | <span dir="rtl" lang="ar">قفزة</span> | qafza (check) |  |  |
| **odd** | G2 | Makes pairs with 1 left over. | ___ is odd because ___. | <span dir="rtl" lang="ar">فردي</span> | fardi |  |  |
| **ascending** | G4 | Smallest to greatest. | In ascending order: ___, ___, ___. | <span dir="rtl" lang="ar">تصاعدي</span> | tasa'udi (check) |  |  |
| **descending** | G4 | Greatest to smallest. | In descending order: ___, ___, ___. | <span dir="rtl" lang="ar">تنازلي</span> | tanazuli (check) |  |  |
| **negative number** | G5 | A number less than 0, like −3. | ___ is a negative number because it is less than 0. | <span dir="rtl" lang="ar">عدد سالب</span> | 'adad salib (check) | negative numbers, negative |  |

## Place value

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **equal to** | K | The same value (=). | ___ = ___. ___ is equal to ___. | <span dir="rtl" lang="ar">يساوي</span> | yusawi | is equal to, equals, =, equal |  |
| **greater than** | K | More than (>). | ___ > ___. ___ is greater than ___. | <span dir="rtl" lang="ar">أكبر من</span> | akbar min | more than, > | bigger than |
| **less than** | K | Not as much as (<). | ___ < ___. ___ is less than ___. | <span dir="rtl" lang="ar">أصغر من</span> | asghar min | < | smaller than |
| **multiple of 10** | K | A number in the 10 times table: 10, 20, 30. | ___ is a multiple of 10. | <span dir="rtl" lang="ar">مضاعف العشرة</span> | muda'af al-'ashara | multiple of 100, multiple of 1,000, next ten, next 10 |  |
| **numeral** | K | A number written with digits: 114. | The numeral is ___. | <span dir="rtl" lang="ar">العدد بالأرقام</span> | al-'adad bil-arqam (check) |  |  |
| **ones** | K | Single things, not in a group of 10. | There are ___ ones. | <span dir="rtl" lang="ar">الآحاد</span> | al-ahad |  | units, unit |
| **ten** | K | 10 ones together. | ___ tens is ___. | <span dir="rtl" lang="ar">عشرة</span> | 'ashara | tens, group of 10, groups of 10 | a stick |
| **compare** | G1 | Find which is greater or less. | ___ is greater than ___. | <span dir="rtl" lang="ar">مقارنة</span> | muqarana |  |  |
| **digit** | G1 | One of the symbols 0 to 9. | The digit ___ is in the ___ place. | <span dir="rtl" lang="ar">رقم</span> | raqm |  | figure |
| **exchange** | G1 | Swap 10 of one place for 1 of the next. | I exchange 10 ___ for 1 ___. | <span dir="rtl" lang="ar">إعادة التجميع</span> | i'adat at-tajmi' (check) | regroup | carry, borrow |
| **hundred** | G1 | 10 tens together. | ___ hundreds is ___. | <span dir="rtl" lang="ar">مئة</span> | mi'a | hundreds |  |
| **one hundred** | G1 | 100: ten tens. 101 is one hundred one. | one hundred ___ is 1___. | <span dir="rtl" lang="ar">مئة</span> | mi'a | one hundred ___ |  |
| **partition** | G1 | Split a number into parts. | ___ = ___ + ___. | <span dir="rtl" lang="ar">تجزئة</span> | tajzi'a (check) | split, break apart, decompose |  |
| **place** | G1 | Where a digit is in a number. | The ___ is in the ___ place. | <span dir="rtl" lang="ar">منزلة</span> | manzila |  | column |
| **represent** | G1 | Stands for, is worth. | The ___ represents ___. | <span dir="rtl" lang="ar">يمثل</span> | yumaththil | represents, stands for |  |
| **stays the same** | G1 | Does not change. | The ___ digit stays the same. | <span dir="rtl" lang="ar">يبقى كما هو</span> | yabqa kama huwa (check) |  |  |
| **expanded form** | G2 | 300 + 40 + 5. | In expanded form, ___ is ___ + ___ + ___. | <span dir="rtl" lang="ar">الصيغة الموسعة</span> | as-sigha al-muwassa'a (check) |  |  |
| **no tens** | G2 | A 0 in the tens place. | There are no tens. | <span dir="rtl" lang="ar">لا توجد عشرات</span> | la tujad 'asharat (check) |  |  |
| **number word** | G2 | The number written in words: three hundred forty-five. | ___ in words is ___. | <span dir="rtl" lang="ar">العدد بالحروف</span> | al-'adad bil-huruf (check) |  |  |
| **ones digit** | G2 | The last digit. | The ones digit is ___. | <span dir="rtl" lang="ar">رقم الآحاد</span> | raqm al-ahad (check) | units digit |  |
| **place value chart** | G2 | A chart with a column for each place. | ___ goes in the ___ column. | <span dir="rtl" lang="ar">جدول المنازل</span> | jadwal al-manazil (check) |  |  |
| **value** | G2 | What a digit is worth. | The value of the ___ is ___. | <span dir="rtl" lang="ar">قيمة</span> | qima |  |  |
| **comma** | G3 | Sits after the thousands: 1,000. | The comma is after the thousands. | <span dir="rtl" lang="ar">الفاصلة</span> | al-fasila (check) |  |  |
| **place value** | G3 | A digit's place tells its value. | In ___, the ___ has a value of ___. | <span dir="rtl" lang="ar">القيمة المنزلية</span> | al-qima al-manziliyya |  |  |
| **placeholder** | G3 | A 0 that keeps a place when it is empty. | The 0 is a placeholder in the ___ place. | <span dir="rtl" lang="ar">صفر</span> | sifr (check) | place holder, placeholder zero |  |
| **Roman numerals** | G3 | Letters that stand for numbers: I, V, X. | ___ in Roman numerals is ___. | <span dir="rtl" lang="ar">الأرقام الرومانية</span> | al-arqam ar-rumaniyya | roman numeral |  |
| **round** | G3 | Change to the nearest ten, hundred, or other. | ___ rounded to the nearest ___ is ___. | <span dir="rtl" lang="ar">تقريب</span> | taqrib | nearest, round to the nearest | round off |
| **symbol** | G3 | A sign or letter that stands for something. | The symbol ___ stands for ___. | <span dir="rtl" lang="ar">رمز</span> | ramz |  |  |
| **thousand** | G3 | 10 hundreds together. | ___ thousands is ___. | <span dir="rtl" lang="ar">ألف</span> | alf | thousands |  |
| **greatest place** | G4 | The place on the left: start there. | I start in the ___ place. | <span dir="rtl" lang="ar">المنزلة الكبرى</span> | al-manzila al-kubra (check) |  |  |
| **one tenth** | G4 | ÷ 10: one place to the right. | ___ is one tenth of ___. | <span dir="rtl" lang="ar">عُشر</span> | 'ushr (check) | one-tenth the size |  |
| **word form** | G5 | The number written in words. | In word form, ___ is ___. | <span dir="rtl" lang="ar">الصيغة اللفظية</span> | as-sigha al-lafziyya (check) |  |  |

## Add and subtract

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **added** | PK | Put in, so there are more. | ___ were added. | <span dir="rtl" lang="ar">أُضيف</span> | udifa (check) |  |  |
| **not a double** | PK | The two sides are different. | It is not a double. | <span dir="rtl" lang="ar">ليس ضعفا</span> | laysa di'f (check) |  |  |
| **taken away** | PK | Moved out: gone. | ___ were taken away. | <span dir="rtl" lang="ar">أُخذ</span> | ukhidha (check) |  |  |
| **total** | PK | The answer when we add. | The total is ___. | <span dir="rtl" lang="ar">المجموع</span> | al-majmu' | altogether, all together, sum, in total, in all |  |
| **add** | K | Put together to find the total. | ___ + ___ = ___. / I add ___ and ___. | <span dir="rtl" lang="ar">جمع</span> | jam' | put together, plus, +, join |  |
| **fact family** | K | 3 numbers, 2 add facts, 2 subtract facts. | ___ + ___ = ___, so ___ − ___ = ___. | <span dir="rtl" lang="ar">عائلة الحقائق</span> | 'a'ilat al-haqa'iq (check) |  | turnaround facts |
| **number bond** | K | A whole and its two parts. | ___ and ___ make ___. | <span dir="rtl" lang="ar">رابطة عددية</span> | rabita 'adadiyya (check) | bond, bond to 10, bond to 100, number bond to 10, make 10, make a ten, complement | number pair |
| **part** | K | Some of the whole. | ___ and ___ are the parts. | <span dir="rtl" lang="ar">جزء</span> | juz' | the other part | piece, bit |
| **part-whole model** | K | A picture of the whole and its parts. | The whole is ___. The parts are ___ and ___. | <span dir="rtl" lang="ar">نموذج الجزء والكل</span> | namudhaj al-juz' wal-kull (check) |  |  |
| **subtract** | K | Take a part away. | ___ − ___ = ___. / I subtract ___ from ___. | <span dir="rtl" lang="ar">طرح</span> | tarh | minus, −, take away | less |
| **whole** | K | All of it, every part together. | The whole is ___. | <span dir="rtl" lang="ar">الكل</span> | al-kull |  |  |
| **cross a ten** | G1 | Go past a multiple of 10. | I make 10, then add ___. | <span dir="rtl" lang="ar">تجاوز العشرة</span> | tajawuz al-'ashara (check) | across a 10, across a ten, bridge 10 |  |
| **not enough** | G1 | Too few to take away. | There are not enough ___. | <span dir="rtl" lang="ar">غير كافي</span> | ghayr kafi (check) | not enough tens |  |
| **bar model** | G2 | Bars that show the whole and its parts. | The whole bar is ___. One part is ___. | <span dir="rtl" lang="ar">نموذج الأشرطة</span> | namudhaj al-ashrita (check) |  |  |
| **column** | G2 | A line of places going down. | ___ is in the ___ column. | <span dir="rtl" lang="ar">عمود</span> | 'amud |  |  |
| **column method** | G2 | Line up the places; start with the ones. | Ones first: ___ + ___ = ___. | <span dir="rtl" lang="ar">الطريقة العمودية</span> | at-tariqa al-'amudiyya (check) | line up, ones first, check each column | stack it |
| **double** | G2 | Add the same number again: 2 times. | Double ___ is ___. | <span dir="rtl" lang="ar">ضعف</span> | di'f |  |  |
| **inverse** | G2 | The operation that undoes it. | ___ is the inverse of ___. | <span dir="rtl" lang="ar">العملية العكسية</span> | al-'amaliyya al-'aksiyya |  | opposite |
| **left (remaining)** | G2 | What is still there after we take away. | There are ___ left. | <span dir="rtl" lang="ar">الباقي</span> | al-baqi | remaining, left over, spare |  |
| **difference** | G3 | How many more or fewer one is. | The difference between ___ and ___ is ___. | <span dir="rtl" lang="ar">الفرق</span> | al-farq | how many more, how many fewer |  |
| **equation** | G4 | A number sentence with =. | ___ = ___. | <span dir="rtl" lang="ar">معادلة</span> | mu'adala | number sentence |  |
| **operation** | G4 | +, −, × or ÷. | The operation is ___ because ___. | <span dir="rtl" lang="ar">عملية</span> | 'amaliyya |  |  |
| **mental** | G5 | Done in your head. | I can do ___ in my head. | <span dir="rtl" lang="ar">الحساب الذهني</span> | al-hisab adh-dhihni | mental math, in your head |  |

## Multiply and divide

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **fair** | PK | Each one has the same. | It is fair. | <span dir="rtl" lang="ar">عادل</span> | 'adil (check) |  |  |
| **not fair** | PK | One has more. | It is not fair. | <span dir="rtl" lang="ar">غير عادل</span> | ghayr 'adil (check) |  |  |
| **share** | PK | Give one to you, one to me. | I share ___ between ___. | <span dir="rtl" lang="ar">توزيع</span> | tawzi' (check) |  |  |
| **of** | G1 | Times: 1/2 of 6 is 1/2 × 6. | ___ of ___ is ___. | <span dir="rtl" lang="ar">من</span> | min (check) |  |  |
| **array** | G2 | Equal rows and equal columns. | ___ rows of ___ is ___. | <span dir="rtl" lang="ar">مصفوفة</span> | masfufa |  |  |
| **both** | G2 | In the two groups. | ___ is in both. | <span dir="rtl" lang="ar">كلاهما</span> | kilahuma (check) |  |  |
| **commutative** | G2 | Swap the order, same answer. | ___ × ___ = ___ × ___. | <span dir="rtl" lang="ar">خاصية الإبدال</span> | khassiyyat al-ibdal | turnaround |  |
| **divide** | G2 | Share into equal groups. | ___ ÷ ___ = ___. / ___ shared into ___ equal groups is ___ each. | <span dir="rtl" lang="ar">قسمة</span> | qisma | share equally, split equally, ÷, how many groups | goes into, bus stop |
| **equal groups** | G2 | Groups with the same number in each. | There are ___ equal groups of ___. | <span dir="rtl" lang="ar">مجموعات متساوية</span> | majmu'at mutasawiya | groups of, groups of 3 | lots of, sets of |
| **factor** | G2 | A number that multiplies to make another. | ___ is a factor of ___ because ___ × ___ = ___. | <span dir="rtl" lang="ar">عامل</span> | 'amil |  |  |
| **multiple** | G2 | A number in a times table, like 3, 6, 9. | ___ is a multiple of ___ because ___ × ___ = ___. | <span dir="rtl" lang="ar">مضاعف</span> | muda'af | multiple of 2, multiple of 3 |  |
| **multiplication chart** | G2 | All the times tables in a grid. Read down. | Column ___, down to row ___: ___. | <span dir="rtl" lang="ar">لوحة الضرب</span> | lawhat ad-darb (check) | multiplication table, times table square | times grid |
| **multiply** | G2 | Find the total of equal groups. | ___ × ___ = ___. / ___ groups of ___ is ___. | <span dir="rtl" lang="ar">ضرب</span> | darb | times, ×, multiply by 3 | times-ing |
| **not equal** | G2 | The groups are not the same. | The groups are not equal. | <span dir="rtl" lang="ar">غير متساوي</span> | ghayr mutasawi (check) |  |  |
| **repeated addition** | G2 | Add the same number again and again. | ___ + ___ + ___ = ___ × ___. | <span dir="rtl" lang="ar">الجمع المتكرر</span> | al-jam' al-mutakarrir |  |  |
| **row** | G2 | A line going across. | There are ___ in each row. | <span dir="rtl" lang="ar">صف</span> | saff |  |  |
| **times table** | G2 | The multiples of a number in order. | ___ is in the ___ times table. | <span dir="rtl" lang="ar">جدول الضرب</span> | jadwal ad-darb | times-table |  |
| **distributive** | G3 | Split a factor, multiply each part, add. | ___ × ___ = ___ × ___ + ___ × ___. | <span dir="rtl" lang="ar">خاصية التوزيع</span> | khassiyyat at-tawzi' (check) |  |  |
| **identity** | G3 | A number × 1 is the same number. | ___ × 1 = ___. | <span dir="rtl" lang="ar">خاصية العنصر المحايد</span> | khassiyyat al-'unsur al-muhayid (check) |  |  |
| **10 times** | G4 | 10 copies of it: each digit moves one place to the left. | ___ is 10 times ___. | <span dir="rtl" lang="ar">عشرة أمثال</span> | 'asharat amthal (check) |  |  |
| **adjust** | G4 | Change a little. | I adjust: ___. | <span dir="rtl" lang="ar">تعديل</span> | ta'dil (check) |  |  |
| **basic fact** | G4 | A times or divide fact we know: 9 × 5 = 45. | I use the basic fact ___. | <span dir="rtl" lang="ar">حقيقة أساسية</span> | haqiqa asasiyya (check) |  |  |
| **common factor** | G4 | A factor of both numbers. | ___ is a common factor of ___ and ___. | <span dir="rtl" lang="ar">عامل مشترك</span> | 'amil mushtarak |  |  |
| **common multiple** | G4 | A multiple of both numbers. | ___ is a common multiple of ___ and ___. | <span dir="rtl" lang="ar">مضاعف مشترك</span> | muda'af mushtarak | first common multiple, common |  |
| **composite number** | G4 | Has more than 2 factors. | ___ is composite because ___ × ___ = ___. | <span dir="rtl" lang="ar">عدد مركب</span> | 'adad murakkab | composite |  |
| **dividend** | G4 | The number we divide. | The dividend is ___. | <span dir="rtl" lang="ar">المقسوم</span> | al-maqsum |  |  |
| **divisor** | G4 | The number we divide by. | The divisor is ___. | <span dir="rtl" lang="ar">المقسوم عليه</span> | al-maqsum 'alayh |  |  |
| **factor pair** | G4 | Two factors that multiply to make a number. | ___ and ___ are a factor pair of ___. | <span dir="rtl" lang="ar">زوج من العوامل</span> | zawj min al-'awamil (check) |  |  |
| **greatest common factor** | G4 | The greatest factor of both numbers. | The greatest common factor of ___ and ___ is ___. | <span dir="rtl" lang="ar">العامل المشترك الأكبر</span> | al-'amil al-mushtarak al-akbar |  |  |
| **interpret** | G4 | Decide what it means. | The remainder means ___. | <span dir="rtl" lang="ar">تفسير</span> | tafsir (check) |  |  |
| **needed** | G4 | Everyone must fit: add 1 more. | ___ are needed. | <span dir="rtl" lang="ar">مطلوب</span> | matlub (check) |  |  |
| **partial product** | G4 | The product for one part of a number. | ___ × ___ = ___ is a partial product. | <span dir="rtl" lang="ar">ناتج جزئي</span> | natij juz'i (check) |  |  |
| **prime number** | G4 | Has exactly 2 factors: 1 and itself. | ___ is prime because its factors are 1 and ___. | <span dir="rtl" lang="ar">عدد أولي</span> | 'adad awwali | prime |  |
| **product** | G4 | The answer when we multiply. | The product of ___ and ___ is ___. | <span dir="rtl" lang="ar">ناتج الضرب</span> | natij ad-darb |  |  |
| **remainder** | G4 | What is left over after making equal groups. | ___ ÷ ___ = ___ r ___. | <span dir="rtl" lang="ar">باقي القسمة</span> | baqi al-qisma | r | leftovers |
| **short division** | G4 | A written way to divide, one place at a time. | ___ ÷ ___: ___ r ___. | <span dir="rtl" lang="ar">القسمة المختصرة</span> | al-qisma al-mukhtasara (check) |  |  |
| **split the divisor** | G4 | 8 = 2 × 4, so ÷ 8 is ÷ 2, then ÷ 4. | ÷ ___ is ÷ ___, then ÷ ___. | <span dir="rtl" lang="ar">تجزئة المقسوم عليه</span> | tajzi'at al-maqsum 'alayh (check) |  |  |
| **times as many** | G4 | Copies of the smaller amount. | ___ is ___ times as many as ___. | <span dir="rtl" lang="ar">أمثال</span> | amthal (check) | times as large, times the size, 10 times the size, how many times as many |  |
| **cube number** | G5 | A number times itself 3 times: 2 × 2 × 2 = 8. | ___ is a cube number because ___ × ___ × ___ = ___. | <span dir="rtl" lang="ar">عدد مكعب</span> | 'adad muka''ab (check) | cube numbers |  |
| **cubed** | G5 | Multiplied by itself 3 times: 2 cubed = 2 × 2 × 2. | ___ cubed is ___ × ___ × ___ = ___. | <span dir="rtl" lang="ar">تكعيب</span> | tak'ib (check) | to the power of 3 |  |
| **digit sum** | G5 | Add all the digits. | The digit sum is ___. | <span dir="rtl" lang="ar">مجموع الأرقام</span> | majmu' al-arqam (check) |  |  |
| **divisible by** | G5 | Divides with no remainder. | ___ is divisible by ___ because ___. | <span dir="rtl" lang="ar">يقبل القسمة على</span> | yaqbal al-qisma 'ala |  |  |
| **exponent** | G5 | A small raised number: how many times to multiply. | 10 to the power ___ is ___. | <span dir="rtl" lang="ar">الأس</span> | al-uss |  |  |
| **how many in** | G5 | How many groups fit. | There are ___ in ___. | <span dir="rtl" lang="ar">كم مرة يحتوي</span> | kam marra yahtawi (check) |  |  |
| **long division** | G5 | Divide, Multiply, Subtract, Bring down (DMSB). | D: ___ ÷ ___. M: ___ × ___. S: ___ − ___. B: bring down ___. | <span dir="rtl" lang="ar">القسمة المطولة</span> | al-qisma al-mutawwala | DMSB |  |
| **power of 10** | G5 | 10, 100, 1,000: 10s multiplied together. | ___ is a power of 10. | <span dir="rtl" lang="ar">قوة العشرة</span> | quwwat al-'ashara (check) |  |  |
| **proportion** | G5 | A part compared with the whole, or two equal ratios. | ___ out of ___ is the proportion. | <span dir="rtl" lang="ar">تناسب</span> | tanasub (check) |  |  |
| **quotient** | G5 | The answer when we divide. | The quotient is ___. | <span dir="rtl" lang="ar">ناتج القسمة</span> | natij al-qisma |  |  |
| **ratio** | G5 | Compares two amounts: for every 2 red, 3 blue. | For every ___ there are ___. | <span dir="rtl" lang="ar">نسبة</span> | nisba (check) |  |  |
| **scale (scaling)** | G5 | Make greater or less by multiplying. | ___ scaled by ___ is ___. | <span dir="rtl" lang="ar">تكبير أو تصغير</span> | takbir aw tasghir (check) |  |  |

## Fractions

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **fraction** | G1 | Equal parts of a whole. | ___ out of ___ equal parts is ___. | <span dir="rtl" lang="ar">كسر</span> | kasr |  |  |
| **quarter** | G1 | One of 4 equal parts (a fourth). | ___ is one quarter of ___. | <span dir="rtl" lang="ar">ربع</span> | rub' | quarters, fourths |  |
| **half** | G2 | One of 2 equal parts. | ___ is half of ___. | <span dir="rtl" lang="ar">نصف</span> | nisf | halves |  |
| **third** | G2 | One of 3 equal parts. | ___ is one third of ___. | <span dir="rtl" lang="ar">ثلث</span> | thulth | thirds |  |
| **denominator** | G3 | The bottom number: equal parts in 1 whole. | The denominator is ___. There are ___ equal parts in 1 whole. | <span dir="rtl" lang="ar">المقام</span> | al-maqam |  |  |
| **eighth** | G3 | One of 8 equal parts. | ___ is one eighth of ___. | <span dir="rtl" lang="ar">ثُمن</span> | thumn |  |  |
| **equal parts** | G3 | Parts that are the same size. | The whole has ___ equal parts. | <span dir="rtl" lang="ar">أجزاء متساوية</span> | ajza' mutasawiya | equal area, split equally | pieces, bits |
| **equivalent fractions** | G3 | Fractions with the same value, different numbers. | ___ is equivalent to ___. | <span dir="rtl" lang="ar">كسور متكافئة</span> | kusur mutakafi'a | equivalent, fraction family | the same fraction |
| **fifth** | G3 | One of 5 equal parts. | ___ is one fifth of ___. | <span dir="rtl" lang="ar">خُمس</span> | khums |  |  |
| **fourth** | G3 | One of 4 equal parts: a quarter. | ___ is one fourth of ___. | <span dir="rtl" lang="ar">ربع</span> | rub' |  |  |
| **improper fraction** | G3 | The numerator is the same as or greater than the denominator. | ___ is an improper fraction because the numerator is the same as or greater than the denominator. | <span dir="rtl" lang="ar">كسر غير فعلي</span> | kasr ghayr fi'li |  | top-heavy |
| **mixed number** | G3 | Wholes and a fraction, like 1 3/4. | ___ is ___ wholes and ___. | <span dir="rtl" lang="ar">عدد كسري</span> | 'adad kasri | whole number part, fraction part |  |
| **ninth** | G3 | One of 9 equal parts. | ___ is one ninth of ___. | <span dir="rtl" lang="ar">تُسع</span> | tus' |  |  |
| **non-unit fraction** | G3 | A fraction with a numerator more than 1. | ___ is a non-unit fraction. | <span dir="rtl" lang="ar">كسر غير الوحدة</span> | kasr ghayr al-wahda (check) |  |  |
| **numerator** | G3 | The top number: how many parts. | The numerator is ___. It shows ___ parts. | <span dir="rtl" lang="ar">البسط</span> | al-bast |  |  |
| **seventh** | G3 | One of 7 equal parts. | ___ is one seventh of ___. | <span dir="rtl" lang="ar">سُبع</span> | sub' |  |  |
| **sixth** | G3 | One of 6 equal parts. | ___ is one sixth of ___. | <span dir="rtl" lang="ar">سُدس</span> | suds |  |  |
| **unit fraction** | G3 | A fraction with 1 as the numerator. | ___ is a unit fraction. | <span dir="rtl" lang="ar">كسر الوحدة</span> | kasr al-wahda |  |  |
| **whole number** | G3 | 0, 1, 2, 3 and so on, no fraction. | ___ is a whole number. | <span dir="rtl" lang="ar">عدد كلي</span> | 'adad kulli |  |  |
| **compare the wholes** | G4 | More wholes = greater. | ___ has more wholes, so it is greater. | <span dir="rtl" lang="ar">مقارنة الأعداد الكلية</span> | muqaranat al-a'dad al-kulliyya (check) |  |  |
| **integer** | G5 | A whole number, or a whole number below 0. | ___ is an integer. | <span dir="rtl" lang="ar">عدد صحيح</span> | 'adad sahih |  |  |
| **simplify** | G5 | Divide the numerator and denominator by the same number. | ___ simplified is ___. | <span dir="rtl" lang="ar">تبسيط</span> | tabsit |  | reduce, cancel |

## Decimals and percents

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **decimal** | G4 | A number with a decimal point. | ___ is ___ ones and ___ tenths. | <span dir="rtl" lang="ar">عدد عشري</span> | 'adad 'ushri |  |  |
| **decimal point** | G5 | Separates the ones from the tenths. | The decimal point is between the ones and the tenths. | <span dir="rtl" lang="ar">الفاصلة العشرية</span> | al-fasila al-'ushriyya |  | dot |
| **hundredth** | G5 | One of 100 equal parts of 1 whole: 0.01. | ___ is ___ hundredths. | <span dir="rtl" lang="ar">جزء من مئة</span> | juz' min mi'a | hundredths |  |
| **percent** | G5 | Out of 100 (%). | ___ % is ___ out of 100. | <span dir="rtl" lang="ar">نسبة مئوية</span> | nisba mi'awiyya |  | percent |
| **tenth** | G5 | One of 10 equal parts of 1 whole: 0.1. | ___ is ___ tenths. | <span dir="rtl" lang="ar">جزء من عشرة</span> | juz' min 'ashara | tenths |  |
| **thousandth** | G5 | One of 1,000 equal parts of 1 whole: 0.001. | ___ is ___ thousandths. | <span dir="rtl" lang="ar">جزء من ألف</span> | juz' min alf | thousandths |  |

## Measurement

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **balance scale** | PK | A scale with 2 sides. The heavier side goes down. | The ___ side goes down. | <span dir="rtl" lang="ar">الميزان</span> | al-mizan (check) | balance |  |
| **balanced** | PK | Both sides are level. | The scale is balanced. | <span dir="rtl" lang="ar">متوازن</span> | mutawazin (check) |  |  |
| **big** | PK | Large, takes a lot of space. | The ___ is big. | <span dir="rtl" lang="ar">كبير</span> | kabir (check) |  |  |
| **empty** | PK | Nothing inside. | The ___ is empty. | <span dir="rtl" lang="ar">فارغ</span> | farigh (check) |  |  |
| **float** | PK | Stay on top of the water. | The ___ floats. | <span dir="rtl" lang="ar">يطفو</span> | yatfu (check) |  |  |
| **full** | PK | No more can go in. | The ___ is full. | <span dir="rtl" lang="ar">ممتلئ</span> | mumtali' (check) |  |  |
| **holds more** | PK | More can go inside. | ___ holds more than ___. | <span dir="rtl" lang="ar">يتسع أكثر</span> | yatasi' akthar (check) |  |  |
| **level** | PK | Flat and straight, not tipped. | The sides are level. | <span dir="rtl" lang="ar">مستوي</span> | mustawi (check) |  |  |
| **light** | PK | Easy to lift. | The ___ is light. | <span dir="rtl" lang="ar">خفيف</span> | khafif (check) |  |  |
| **long** | PK | A lot from end to end. | The ___ is long. | <span dir="rtl" lang="ar">طويل</span> | tawil (check) | tall |  |
| **longer** | PK | Has more length. | ___ is longer than ___. | <span dir="rtl" lang="ar">أطول</span> | atwal (check) | taller |  |
| **same length** | PK | The ends match. | ___ and ___ are the same length. | <span dir="rtl" lang="ar">نفس الطول</span> | nafs at-tul (check) | measure the same as |  |
| **short** | PK | A little from end to end, or not up high. | The ___ is short. | <span dir="rtl" lang="ar">قصير</span> | qasir (check) |  |  |
| **shorter** | PK | Has less length. | ___ is shorter than ___. | <span dir="rtl" lang="ar">أقصر</span> | aqsar (check) |  |  |
| **shortest** | PK | The shortest of all. | ___ is the shortest. | <span dir="rtl" lang="ar">الأقصر</span> | al-aqsar (check) |  |  |
| **sink** | PK | Go down under the water. | The ___ sinks. | <span dir="rtl" lang="ar">يغرق</span> | yaghraq (check) |  |  |
| **small** | PK | Little, takes not much space. | The ___ is small. | <span dir="rtl" lang="ar">صغير</span> | saghir (check) |  |  |
| **tallest** | PK | The tallest of all. | ___ is the tallest. | <span dir="rtl" lang="ar">الأطول</span> | al-atwal (check) | longest |  |
| **height** | K | How tall something is. | The height is ___. | <span dir="rtl" lang="ar">الارتفاع</span> | al-irtifa' |  |  |
| **length** | K | How long something is. | The length is ___. | <span dir="rtl" lang="ar">الطول</span> | at-tul |  | size |
| **measure** | K | Find how long, heavy or full. Start at 0. | It measures ___. | <span dir="rtl" lang="ar">قياس</span> | qiyas |  |  |
| **ruler** | G1 | A tool to measure length. Start at 0. | The ruler shows ___. | <span dir="rtl" lang="ar">مسطرة</span> | mistara |  |  |
| **unit** | G1 | What we measure with. | The unit is ___. | <span dir="rtl" lang="ar">وحدة</span> | wahda |  |  |
| **capacity** | G2 | How much a container can hold. | The capacity is ___. | <span dir="rtl" lang="ar">السعة</span> | as-si'a |  |  |
| **centimeter** | G2 | A small unit of length. | It is ___ cm. | <span dir="rtl" lang="ar">سنتيمتر</span> | santimitr |  |  |
| **distance** | G2 | How far it is. | The distance is ___. | <span dir="rtl" lang="ar">المسافة</span> | al-masafa |  |  |
| **foot** | G2 | 12 inches. 3 feet = 1 yard. | It is ___ feet. | <span dir="rtl" lang="ar">قدم</span> | qadam (check) | feet, foot (feet), foot (ft), ft |  |
| **gram** | G2 | A small unit of mass: 1,000 g = 1 kg. | It is ___ g. | <span dir="rtl" lang="ar">غرام</span> | ghram |  |  |
| **inch** | G2 | A small unit of length. 12 inches = 1 foot. | It is ___ inches. | <span dir="rtl" lang="ar">بوصة</span> | bawsa (check) | inches, inch (in) |  |
| **kilogram** | G2 | A unit of mass: 1 kg = 1,000 g. | It is ___ kg. | <span dir="rtl" lang="ar">كيلوغرام</span> | kilughram |  |  |
| **liter** | G2 | A unit of liquid volume: 1 L = 1,000 mL. | It holds ___ L. | <span dir="rtl" lang="ar">لتر</span> | litr |  |  |
| **mass** | G2 | How heavy something is. | The mass is ___. | <span dir="rtl" lang="ar">الكتلة</span> | al-kutla | heavy, heavier, lighter | weight |
| **meter** | G2 | A unit of length: 1 m = 100 cm. | It is ___ meters. | <span dir="rtl" lang="ar">متر</span> | mitr |  |  |
| **milliliter** | G2 | A small unit of liquid volume: 1,000 mL = 1 L. | It holds ___ mL. | <span dir="rtl" lang="ar">مليلتر</span> | mililitr |  |  |
| **millimeter** | G2 | A very small unit of length: 10 mm = 1 cm. | It is ___ mm. | <span dir="rtl" lang="ar">مليمتر</span> | milimitr |  |  |
| **width** | G2 | How wide something is. | The width is ___. | <span dir="rtl" lang="ar">العرض</span> | al-'ard |  |  |
| **yard** | G2 | 3 feet, or 36 inches. | It is ___ yards. | <span dir="rtl" lang="ar">ياردة</span> | yarda (check) | yards, yd |  |
| **area** | G3 | The space inside a shape, in squares. | The area is ___ square units. | <span dir="rtl" lang="ar">المساحة</span> | al-misaha |  | the inside |
| **convert** | G3 | Change to another unit, same amount. | ___ is the same as ___. | <span dir="rtl" lang="ar">تحويل</span> | tahwil |  | change it |
| **kilometer** | G3 | A long unit of length: 1 km = 1,000 m. | It is ___ km. | <span dir="rtl" lang="ar">كيلومتر</span> | kilumitr |  |  |
| **liquid volume** | G3 | How much liquid is in a container. | The liquid volume is ___. | <span dir="rtl" lang="ar">حجم السائل</span> | hajm as-sa'il (check) |  |  |
| **perimeter** | G3 | The distance all the way around. | The perimeter is ___ + ___ + ___ + ___ = ___. | <span dir="rtl" lang="ar">المحيط</span> | al-muhit |  | the outside |
| **temperature** | G3 | How hot or cold it is. | The temperature is ___ degrees. | <span dir="rtl" lang="ar">درجة الحرارة</span> | darajat al-harara |  |  |
| **gallon** | G4 | A big unit of capacity: 1 gallon = 4 quarts. | It holds ___ gallons. | <span dir="rtl" lang="ar">جالون</span> | galun (check) | gallons |  |
| **pound** | G4 | A unit of weight: 16 ounces. | It is ___ pounds. | <span dir="rtl" lang="ar">رطل</span> | ratl (check) | pounds, lb |  |
| **composite solid** | G5 | A solid made of 2 or more rectangular prisms. | The volume is ___ + ___ = ___. | <span dir="rtl" lang="ar">مجسم مركب</span> | mujassam murakkab (check) |  |  |
| **customary units** | G5 | Feet, inches, pounds, ounces, gallons, pints. | I use customary units: ___. | <span dir="rtl" lang="ar">وحدات عرفية</span> | wahdat 'urfiyya (check) |  |  |
| **ingredient** | G5 | One thing that goes into a recipe. | One ingredient is ___. | <span dir="rtl" lang="ar">مكوّن</span> | mukawwin (check) |  |  |
| **ounce** | G5 | 16 ounces = 1 pound (lb). | It weighs ___ ounces. | <span dir="rtl" lang="ar">أونصة</span> | unsa (check) | ounces, oz |  |
| **pint** | G5 | 8 pints = 1 gallon. | It holds ___ pints. | <span dir="rtl" lang="ar">باينت</span> | baynt (check) | pints |  |
| **recipe** | G5 | A list of ingredients and steps to make food. | The recipe needs ___. | <span dir="rtl" lang="ar">وصفة</span> | wasfa (check) |  |  |
| **scale (drawing)** | G5 | How a drawing or map size compares with the real size: 1 cm to 1 m. | 1 cm on the drawing is ___ in real life. | <span dir="rtl" lang="ar">مقياس الرسم</span> | miqyas ar-rasm (check) | scale drawing |  |
| **side length** | G5 | How long one side is. | The side length is ___. | <span dir="rtl" lang="ar">طول الضلع</span> | tul ad-dil' (check) |  |  |
| **unit square** | G5 | A square with sides of 1 unit. | It has ___ unit squares. | <span dir="rtl" lang="ar">مربع الوحدة</span> | murabba' al-wahda (check) |  |  |
| **volume** | G5 | The space a solid takes up, in cubes. | The volume is ___ cubic units. | <span dir="rtl" lang="ar">الحجم</span> | al-hajm |  |  |

## Time

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **day** | PK | It is light; the sun is up. | In the day I ___. | <span dir="rtl" lang="ar">النهار</span> | an-nahar (check) |  |  |
| **finally** | PK | The last part. | Finally, ___. | <span dir="rtl" lang="ar">في النهاية</span> | fi an-nihaya (check) |  |  |
| **first (sequence)** | PK | What happens at the start. | First, ___. | <span dir="rtl" lang="ar">في البداية</span> | fi al-bidaya (check) |  |  |
| **night** | PK | It is dark; the moon is up. | At night I ___. | <span dir="rtl" lang="ar">الليل</span> | al-layl (check) |  |  |
| **then** | PK | What happens after that. | First ___, then ___. | <span dir="rtl" lang="ar">ثم</span> | thumma |  |  |
| **timer** | PK | It shows how long. | The timer shows ___. | <span dir="rtl" lang="ar">مؤقت</span> | mu'aqqit (check) |  |  |
| **tomorrow** | PK | The day after today. | Tomorrow I will ___. | <span dir="rtl" lang="ar">الغد</span> | al-ghad (check) |  |  |
| **yesterday** | PK | The day before today. | Yesterday I ___. | <span dir="rtl" lang="ar">أمس</span> | ams (check) |  |  |
| **calendar** | K | It shows the days of a month. | The calendar shows ___. | <span dir="rtl" lang="ar">تقويم</span> | taqwim (check) |  |  |
| **month** | K | 1 of the 12 parts of a year. | The month is ___. | <span dir="rtl" lang="ar">شهر</span> | shahr (check) | months |  |
| **week** | K | 7 days. | There are 7 days in a ___. | <span dir="rtl" lang="ar">أسبوع</span> | usbu' (check) | weeks |  |
| **year** | K | 12 months, or 365 days. | There are 12 months in a ___. | <span dir="rtl" lang="ar">سنة</span> | sana (check) | years |  |
| **clock** | G1 | It shows the time. | The clock shows ___. | <span dir="rtl" lang="ar">ساعة</span> | sa'a |  |  |
| **day (24 hours)** | G1 | 24 hours: the day and the night. | There are 24 hours in 1 day. | <span dir="rtl" lang="ar">اليوم</span> | al-yawm (check) |  |  |
| **half past** | G1 | 30 minutes after the hour. | It is half past ___. | <span dir="rtl" lang="ar">والنصف</span> | wan-nisf |  |  |
| **hour** | G1 | 60 minutes. | It takes ___ hours. | <span dir="rtl" lang="ar">ساعة</span> | sa'a |  |  |
| **hour hand** | G1 | The short hand on a clock. | The hour hand points to ___. | <span dir="rtl" lang="ar">عقرب الساعات</span> | 'aqrab as-sa'at |  | little hand |
| **minute** | G1 | 60 seconds. | It takes ___ minutes. | <span dir="rtl" lang="ar">دقيقة</span> | daqiqa |  |  |
| **minute hand** | G1 | The long hand on a clock. | The minute hand points to ___. | <span dir="rtl" lang="ar">عقرب الدقائق</span> | 'aqrab ad-daqa'iq |  | big hand |
| **o'clock** | G1 | The minute hand points to 12. | It is ___ o'clock. | <span dir="rtl" lang="ar">تماما</span> | tamam (check) |  |  |
| **a.m.** | G2 | Before 12 noon. | ___ a.m. is in the morning. | <span dir="rtl" lang="ar">في الصباح</span> | fi as-sabah |  | morning time |
| **duration** | G2 | How long it takes. | The duration is ___. | <span dir="rtl" lang="ar">مدة</span> | mudda (check) |  |  |
| **end time** | G2 | When it finishes. | The end time is ___. | <span dir="rtl" lang="ar">وقت النهاية</span> | waqt an-nihaya (check) |  |  |
| **leap year** | G2 | A year with 366 days: February has 29 days. | A leap year has ___ days. | <span dir="rtl" lang="ar">سنة كبيسة</span> | sana kabisa (check) |  |  |
| **p.m.** | G2 | After 12 noon. | ___ p.m. is after noon. | <span dir="rtl" lang="ar">في المساء</span> | fi al-masa' |  |  |
| **quarter past** | G2 | 15 minutes after the hour. | It is quarter past ___. | <span dir="rtl" lang="ar">والربع</span> | war-rub' |  |  |
| **quarter to** | G2 | 15 minutes before the hour. | It is quarter to ___. | <span dir="rtl" lang="ar">إلا ربعا</span> | illa rub' |  |  |
| **start time** | G2 | When it begins. | The start time is ___. | <span dir="rtl" lang="ar">وقت البداية</span> | waqt al-bidaya (check) |  |  |
| **24-hour clock** | G3 | Counts the hours of the day from 00 to 23. | On the 24-hour clock it is ___. | <span dir="rtl" lang="ar">نظام 24 ساعة</span> | nizam 24 sa'a (check) |  |  |
| **elapsed time** | G3 | How long from the start to the end. | From ___ to ___ is ___ minutes. | <span dir="rtl" lang="ar">الزمن المنقضي</span> | az-zaman al-munqadi (check) | how long | time taken |
| **midnight** | G3 | 12 a.m., 00:00 on the 24-hour clock. | Midnight is ___. | <span dir="rtl" lang="ar">منتصف الليل</span> | muntasaf al-layl (check) |  |  |
| **noon** | G3 | 12 p.m., 12:00 on the 24-hour clock. | Noon is ___. | <span dir="rtl" lang="ar">الظهر</span> | az-zuhr (check) |  |  |
| **second** | G3 | A very short time. 60 make 1 minute. | It takes ___ seconds. | <span dir="rtl" lang="ar">ثانية</span> | thaniya |  |  |
| **arrive** | G4 | Get to a stop. | It arrives at ___. | <span dir="rtl" lang="ar">يصل</span> | yasil (check) |  |  |
| **leave** | G4 | Go from a stop. | It leaves at ___. | <span dir="rtl" lang="ar">يغادر</span> | yughadir (check) |  |  |
| **schedule** | G4 | A table of times. | The schedule shows ___. | <span dir="rtl" lang="ar">جدول المواعيد</span> | jadwal al-mawa'id (check) |  |  |

## Money

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **coin** | K | A round piece of money. | The coin is worth ___ dirhams. | <span dir="rtl" lang="ar">قطعة نقدية</span> | qit'a naqdiyya |  |  |
| **dirhams** | K | Small units of Qatar money (dh). 100 dirhams = QR 1. | ___ dirhams + ___ dirhams = ___ dirhams. | <span dir="rtl" lang="ar">درهم</span> | dirham | dirham, dh | cents, cent, ¢ |
| **money** | K | Coins and notes we pay with. | I have ___ in all. | <span dir="rtl" lang="ar">نقود</span> | nuqud |  |  |
| **change** | G2 | Money you get back. | My change is ___ − ___ = ___. | <span dir="rtl" lang="ar">الباقي</span> | al-baqi (check) |  |  |
| **cost** | G2 | What you pay. | It costs ___. | <span dir="rtl" lang="ar">التكلفة</span> | at-taklifa | price |  |
| **note** | G2 | Paper money. | The note is worth ___. | <span dir="rtl" lang="ar">ورقة نقدية</span> | waraqa naqdiyya | bill |  |
| **riyals** | G2 | Qatar money (QR). QR 1 = 100 dirhams. | It costs QR ___. | <span dir="rtl" lang="ar">ريال</span> | riyal | riyal, QR | dollars, dollar, $ |

## Geometry

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **almost** | PK | Nearly, but not quite. | It is almost a ___. | <span dir="rtl" lang="ar">قريب من</span> | qarib min (check) |  |  |
| **circle** | PK | A round 2D shape with no corners. | It is a circle. | <span dir="rtl" lang="ar">دائرة</span> | da'ira |  |  |
| **copy** | PK | Make it the same. | I copy the ___. | <span dir="rtl" lang="ar">نسخ</span> | naskh (check) |  |  |
| **corner** | PK | Where 2 sides meet (PK to G1). | It has ___ corners. | <span dir="rtl" lang="ar">ركن</span> | rukn (check) |  |  |
| **cut** | PK | Split it with scissors. | I cut it into ___. | <span dir="rtl" lang="ar">قص</span> | qass (check) |  |  |
| **fit** | PK | Edges meet: no gaps. | The ___ fits. | <span dir="rtl" lang="ar">يناسب</span> | yunasib (check) |  |  |
| **flat face** | PK | A flat side of a 3D shape. | It has a flat face. | <span dir="rtl" lang="ar">وجه مسطح</span> | wajh musattah (check) |  |  |
| **flip** | PK | Turn it over. | I flip the ___. | <span dir="rtl" lang="ar">قلب</span> | qalb (check) |  |  |
| **fold** | PK | Bend it so the edges meet. | I fold it. | <span dir="rtl" lang="ar">طي</span> | tayy (check) |  |  |
| **make** | PK | Build a new one. | I make a ___ with ___. | <span dir="rtl" lang="ar">تكوين</span> | takwin (check) |  |  |
| **object** | PK | A thing we can hold. | The ___ is like a ___. | <span dir="rtl" lang="ar">جسم</span> | jism (check) |  |  |
| **picture** | PK | A drawing or photo of a thing. | The picture shows ___. | <span dir="rtl" lang="ar">صورة</span> | sura (check) |  |  |
| **print** | PK | Press it in paint to make a mark. | The print is a ___. | <span dir="rtl" lang="ar">طبعة</span> | tab'a (check) |  |  |
| **rectangle** | PK | 4 sides and 4 right angles. | It is a rectangle. | <span dir="rtl" lang="ar">مستطيل</span> | mustatil |  |  |
| **roll** | PK | Move round and round. | The ___ can roll. | <span dir="rtl" lang="ar">دحرجة</span> | dahraja (check) |  |  |
| **round (shape)** | PK | Curved all the way, like a ball. | The ___ is round. | <span dir="rtl" lang="ar">دائري</span> | da'iri (check) |  |  |
| **shape** | PK | The outline of a thing: circle, square. | It is a ___. | <span dir="rtl" lang="ar">شكل</span> | shakl |  |  |
| **side** | PK | A straight edge of a 2D shape. | It has ___ sides. | <span dir="rtl" lang="ar">ضلع</span> | dil' | straight side |  |
| **slide** | PK | Move it along. | I slide the ___. | <span dir="rtl" lang="ar">انزلاق</span> | inzilaq (check) |  |  |
| **square** | PK | 4 equal sides and 4 right angles. | It is a square: 4 equal sides. | <span dir="rtl" lang="ar">مربع</span> | murabba' |  |  |
| **stack** | PK | Put one on top of another. | The ___ can stack. | <span dir="rtl" lang="ar">تكديس</span> | takdis (check) |  |  |
| **triangle** | PK | A 2D shape with 3 sides. | It is a triangle: 3 sides. | <span dir="rtl" lang="ar">مثلث</span> | muthallath |  |  |
| **build** | K | Make a shape with pieces. | I build a ___. | <span dir="rtl" lang="ar">بناء</span> | bina' (check) |  |  |
| **cone** | K | A 3D shape with a circle face and a point. | It is a cone. | <span dir="rtl" lang="ar">مخروط</span> | makhrut |  |  |
| **cube** | K | A 3D shape with 6 square faces. | It is a cube: 6 faces. | <span dir="rtl" lang="ar">مكعب</span> | muka''ab |  |  |
| **cylinder** | K | A 3D shape with 2 circle faces. | It is a cylinder. | <span dir="rtl" lang="ar">أسطوانة</span> | ustuwana |  |  |
| **sphere** | K | A round 3D shape, like a ball. | It is a sphere. | <span dir="rtl" lang="ar">كرة</span> | kura |  | ball |
| **2D shape** | G1 | A flat shape. | A ___ is a 2D shape with ___ sides. | <span dir="rtl" lang="ar">شكل ثنائي الأبعاد</span> | shakl thuna'i al-ab'ad | 2d shape, flat shape, 2-D shape |  |
| **3D shape** | G1 | A solid shape. | A ___ is a 3D shape with ___ faces. | <span dir="rtl" lang="ar">شكل ثلاثي الأبعاد</span> | shakl thulathi al-ab'ad | 3d shape, solid shape, solid, 3-D shape |  |
| **compose** | G1 | Join shapes to make a new shape. | I compose ___ and ___ to make ___. | <span dir="rtl" lang="ar">تركيب</span> | tarkib (check) |  |  |
| **composite shape** | G1 | A shape made of smaller shapes. | The ___ is made of ___ and ___. | <span dir="rtl" lang="ar">شكل مركب</span> | shakl murakkab (check) | larger shape |  |
| **curved surface** | G1 | A round surface, not flat. | A ___ has a curved surface. | <span dir="rtl" lang="ar">سطح منحني</span> | sath munhani | curved |  |
| **edge** | G1 | Where 2 faces meet. | It has ___ edges. | <span dir="rtl" lang="ar">حرف</span> | harf |  |  |
| **face** | G1 | A flat surface of a 3D shape. | It has ___ faces. | <span dir="rtl" lang="ar">وجه</span> | wajh |  |  |
| **flat** | G1 | Not curved. | The face is flat. | <span dir="rtl" lang="ar">مسطح</span> | musattah |  |  |
| **half circle** | G1 | 1 of 2 equal parts of a circle. | 2 half circles make a circle. | <span dir="rtl" lang="ar">نصف دائرة</span> | nisf da'ira (check) |  |  |
| **hexagon** | G1 | A 2D shape with 6 sides. | It is a hexagon: 6 sides. | <span dir="rtl" lang="ar">شكل سداسي</span> | shakl sudasi (check) |  |  |
| **horizontal** | G1 | Straight across. | The line is horizontal. | <span dir="rtl" lang="ar">أفقي</span> | ufuqi |  |  |
| **line of symmetry** | G1 | A fold line where the halves match. | The line of symmetry cuts it into 2 matching halves. | <span dir="rtl" lang="ar">محور التماثل</span> | mihwar at-tamathul |  | mirror line |
| **pentagon** | G1 | A 2D shape with 5 sides. | It is a pentagon: 5 sides. | <span dir="rtl" lang="ar">شكل خماسي</span> | shakl khumasi (check) |  |  |
| **pyramid** | G1 | A 3D shape with triangle faces meeting at a point. | It is a pyramid. | <span dir="rtl" lang="ar">هرم</span> | haram |  |  |
| **sort** | G1 | Put things into groups by a rule. | I sort by ___. | <span dir="rtl" lang="ar">تصنيف</span> | tasnif |  |  |
| **straight** | G1 | No bends, not curved. | The side is straight. | <span dir="rtl" lang="ar">مستقيم</span> | mustaqim |  |  |
| **symmetrical** | G1 | The same on both sides of a line. | It is symmetrical because ___. | <span dir="rtl" lang="ar">متماثل</span> | mutamathil |  |  |
| **vertex** | G1 | A corner point where sides or edges meet. | It has ___ vertices. | <span dir="rtl" lang="ar">رأس</span> | ra's | vertices | point |
| **vertical** | G1 | Straight up and down. | The line is vertical. | <span dir="rtl" lang="ar">رأسي</span> | ra'si |  |  |
| **angle** | G2 | The turn between two lines. | The angle is ___ degrees. | <span dir="rtl" lang="ar">زاوية</span> | zawiya |  |  |
| **opposite (facing)** | G2 | Across from each other, facing. | ___ and ___ are opposite sides. | <span dir="rtl" lang="ar">متقابل</span> | mutaqabil (check) |  |  |
| **opposite sides** | G2 | The 2 sides that face each other. | ___ and ___ are opposite sides. | <span dir="rtl" lang="ar">ضلعان متقابلان</span> | dil'an mutaqabilan (check) |  |  |
| **polygon** | G2 | A closed 2D shape with straight sides. | A ___ is a polygon. | <span dir="rtl" lang="ar">مضلع</span> | mudalla' |  |  |
| **quadrilateral** | G2 | A 2D shape with 4 sides. | A ___ is a quadrilateral. | <span dir="rtl" lang="ar">شكل رباعي</span> | shakl ruba'i |  |  |
| **rectangular prism** | G2 | A 3D shape with 6 rectangle faces. | It is a rectangular prism. | <span dir="rtl" lang="ar">متوازي مستطيلات</span> | mutawazi mustatilat | cuboid | box |
| **right angle** | G2 | A square corner: 90°. | It is a right angle. | <span dir="rtl" lang="ar">زاوية قائمة</span> | zawiya qa'ima |  |  |
| **equilateral triangle** | G3 | 3 equal sides. | It is an equilateral triangle: 3 equal sides. | <span dir="rtl" lang="ar">مثلث متساوي الأضلاع</span> | muthallath mutasawi al-adla' (check) |  |  |
| **isosceles triangle** | G3 | 2 equal sides. | It is an isosceles triangle: 2 equal sides. | <span dir="rtl" lang="ar">مثلث متساوي الساقين</span> | muthallath mutasawi as-saqayn (check) |  |  |
| **rectilinear shape** | G3 | A shape made of rectangles, with square corners. | The ___ is a rectilinear shape. | <span dir="rtl" lang="ar">شكل مستقيم الأضلاع</span> | shakl mustaqim al-adla' (check) |  |  |
| **regular** | G3 | All sides equal and all angles equal. | The ___ is regular. | <span dir="rtl" lang="ar">منتظم</span> | muntazam |  |  |
| **regular polygon** | G3 | All sides equal and all angles equal. | A ___ is a regular polygon. | <span dir="rtl" lang="ar">مضلع منتظم</span> | mudalla' muntazam |  |  |
| **rhombus** | G3 | 4 equal sides; angles may not be right angles. | It is a rhombus. | <span dir="rtl" lang="ar">معين</span> | mu'ayyan |  | diamond |
| **scalene triangle** | G3 | No equal sides. | It is a scalene triangle: no equal sides. | <span dir="rtl" lang="ar">مثلث مختلف الأضلاع</span> | muthallath mukhtalif al-adla' (check) |  |  |
| **acute angle** | G4 | Less than a right angle. | ___ is acute because it is less than 90°. | <span dir="rtl" lang="ar">زاوية حادة</span> | zawiya hadda | acute |  |
| **degree** | G4 | The unit for an angle: 90° is a right angle. | The angle is ___ degrees. | <span dir="rtl" lang="ar">درجة</span> | daraja (check) | degrees, ° |  |
| **line** | G4 | Straight, and goes on forever both ways. | ___ is a line. | <span dir="rtl" lang="ar">مستقيم</span> | mustaqim (check) |  |  |
| **line segment** | G4 | A straight path with 2 endpoints. | ___ is a line segment. | <span dir="rtl" lang="ar">قطعة مستقيمة</span> | qit'a mustaqima (check) |  |  |
| **obtuse angle** | G4 | Between 90° and 180°. | ___ is obtuse because it is more than 90°. | <span dir="rtl" lang="ar">زاوية منفرجة</span> | zawiya munfarija | obtuse |  |
| **parallel** | G4 | Lines that never meet. | ___ and ___ are parallel. | <span dir="rtl" lang="ar">متوازيان</span> | mutawaziyan |  |  |
| **perpendicular** | G4 | Lines that meet at a right angle. | ___ and ___ are perpendicular. | <span dir="rtl" lang="ar">متعامدان</span> | muta'amidan |  |  |
| **point** | G4 | An exact place, shown with a dot. | Point ___ is on the line. | <span dir="rtl" lang="ar">نقطة</span> | nuqta (check) | points, endpoint |  |
| **protractor** | G4 | A tool to measure and draw angles. | I measure with a ___. | <span dir="rtl" lang="ar">منقلة</span> | minqala (check) |  |  |
| **ray** | G4 | 1 endpoint; goes on forever one way. | ___ is a ray. | <span dir="rtl" lang="ar">شعاع</span> | shu'a' (check) |  |  |
| **base angles** | G5 | The 2 equal angles of an isosceles triangle. | The base angles are ___. | <span dir="rtl" lang="ar">زاويتا القاعدة</span> | zawiyata al-qa'ida (check) |  |  |
| **circumference** | G5 | The distance all the way around the edge of a circle. | The circumference is ___. | <span dir="rtl" lang="ar">محيط الدائرة</span> | muhit ad-da'ira (check) |  |  |
| **diameter** | G5 | A line from edge to edge through the center. | The diameter is ___. | <span dir="rtl" lang="ar">قطر</span> | qutr (check) |  |  |
| **enlarge** | G5 | Make bigger, the same shape. | I enlarge by ___. | <span dir="rtl" lang="ar">يكبّر</span> | yukabbir (check) |  |  |
| **hierarchy** | G5 | A family tree of shapes. | A ___ is also a ___. | <span dir="rtl" lang="ar">تسلسل هرمي</span> | tasalsul harami (check) |  |  |
| **original** | G5 | The shape we start with. | The original is ___. | <span dir="rtl" lang="ar">الشكل الأصلي</span> | ash-shakl al-asli (check) |  |  |
| **parallelogram** | G5 | A quadrilateral with 2 pairs of parallel sides. | It is a parallelogram because ___. | <span dir="rtl" lang="ar">متوازي الأضلاع</span> | mutawazi al-adla' (check) |  |  |
| **radius** | G5 | A line from the center to the edge of a circle. | The radius is ___. | <span dir="rtl" lang="ar">نصف القطر</span> | nisf al-qutr (check) |  |  |
| **scale factor** | G5 | The number we multiply every side by. | The scale factor is ___. | <span dir="rtl" lang="ar">معامل القياس</span> | mu'amil al-qiyas (check) |  |  |
| **sector** | G5 | One part (slice) of a pie chart. | The sector is ___ degrees. | <span dir="rtl" lang="ar">قطاع دائري</span> | qita' da'iri (check) | sectors |  |
| **similar** | G5 | The same shape, a different size: all sides scaled the same. | ___ and ___ are similar because ___. | <span dir="rtl" lang="ar">متشابه</span> | mutashabih (check) | similar shapes |  |

## Data

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **another** | PK | One more, a new one. | Another way is ___. | <span dir="rtl" lang="ar">آخر</span> | akhar (check) |  |  |
| **belong** | PK | It goes in the group. | ___ belongs because ___. | <span dir="rtl" lang="ar">ينتمي</span> | yantami (check) |  |  |
| **choose** | PK | Pick the things I want. | I choose ___. | <span dir="rtl" lang="ar">اختيار</span> | ikhtiyar (check) |  |  |
| **odd one out** | PK | The one that does not belong. | ___ is the odd one out because ___. | <span dir="rtl" lang="ar">المختلف عن الباقي</span> | al-mukhtalif 'an al-baqi (check) |  |  |
| **way** | PK | How we sort: color, size, shape. | I sort a different way: by ___. | <span dir="rtl" lang="ar">طريقة</span> | tariqa (check) |  |  |
| **least** | K | The smallest number. | ___ has the least. | <span dir="rtl" lang="ar">الأقل</span> | al-aqall |  |  |
| **most** | K | The greatest number. | ___ has the most. | <span dir="rtl" lang="ar">الأكثر</span> | al-akthar |  |  |
| **data** | G1 | The numbers or facts we collect. | The data shows ___. | <span dir="rtl" lang="ar">البيانات</span> | al-bayanat |  | information |
| **picture graph** | G1 | A graph that uses pictures. | Each picture stands for ___. | <span dir="rtl" lang="ar">التمثيل بالصور</span> | at-tamthil bis-suwar (check) |  | pictogram |
| **table** | G1 | Rows and columns of data. | The table shows ___. | <span dir="rtl" lang="ar">جدول</span> | jadwal |  |  |
| **tally chart** | G1 | Marks in groups of 5 to count. | ___ has ___ tally marks. | <span dir="rtl" lang="ar">جدول الإشارات</span> | jadwal al-isharat (check) | tally |  |
| **bar graph** | G2 | A graph that uses bars. | The ___ bar shows ___. | <span dir="rtl" lang="ar">التمثيل بالأعمدة</span> | at-tamthil bil-a'mida |  | bar chart |
| **key** | G2 | Tells what one picture is worth. | The key shows 1 picture = ___. | <span dir="rtl" lang="ar">مفتاح</span> | miftah |  |  |
| **line plot** | G2 | Xs above a number line. | ___ Xs are above ___. | <span dir="rtl" lang="ar">التمثيل بالنقاط</span> | at-tamthil bin-niqat (check) |  | dot plot |
| **scale** | G3 | The numbers along the side of a graph. | The scale counts in ___s. | <span dir="rtl" lang="ar">التدريج</span> | at-tadrij (check) |  |  |
| **overlap** | G5 | The middle part of a Venn diagram: in both. | ___ goes in the overlap. | <span dir="rtl" lang="ar">التقاطع</span> | at-taqatu' (check) |  |  |

## Position and direction

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **above** | PK | Higher than. | The ___ is above the ___. | <span dir="rtl" lang="ar">فوق</span> | fawq | on top of |  |
| **behind** | PK | At the back of. | The ___ is behind the ___. | <span dir="rtl" lang="ar">خلف</span> | khalf |  |  |
| **below** | PK | Lower than. | The ___ is below the ___. | <span dir="rtl" lang="ar">تحت</span> | taht | under |  |
| **from here** | PK | The place I look from. | From here I see ___. | <span dir="rtl" lang="ar">من هنا</span> | min huna (check) |  |  |
| **in front of** | PK | Ahead of, facing you. | The ___ is in front of the ___. | <span dir="rtl" lang="ar">أمام</span> | amam |  |  |
| **inside** | PK | In it. | The ___ is inside the ___. | <span dir="rtl" lang="ar">داخل</span> | dakhil | in |  |
| **instruction** | PK | Words that tell someone what to do. | My instruction is ___. | <span dir="rtl" lang="ar">تعليمة</span> | ta'lima (check) |  |  |
| **map** | PK | A picture that shows where places are. | On the map, ___ is next to ___. | <span dir="rtl" lang="ar">خريطة</span> | kharita (check) |  |  |
| **model** | PK | A small copy we build. | My model shows ___. | <span dir="rtl" lang="ar">نموذج</span> | namudhaj (check) |  |  |
| **move** | PK | Go to a new place. | Move ___. | <span dir="rtl" lang="ar">تحريك</span> | tahrik (check) |  |  |
| **next to** | PK | Right beside. | The ___ is next to the ___. | <span dir="rtl" lang="ar">بجانب</span> | bi-janib |  | near |
| **place (position)** | PK | Where something goes. | It goes in this place. | <span dir="rtl" lang="ar">مكان</span> | makan (check) |  |  |
| **route** | PK | The way you go. | The route goes past ___. | <span dir="rtl" lang="ar">مسار</span> | masar (check) |  |  |
| **story map** | PK | A map of where a character goes. | First ___ goes to ___. | <span dir="rtl" lang="ar">خريطة القصة</span> | kharitat al-qissa (check) |  |  |
| **backward** | K | The way your back is facing. | Move ___ backward. | <span dir="rtl" lang="ar">إلى الخلف</span> | ila al-khalf | backward |  |
| **bottom** | K | The lowest part. | The ___ is at the bottom. | <span dir="rtl" lang="ar">الأسفل</span> | al-asfal (check) |  |  |
| **down** | K | Towards the bottom. | Move ___ down. | <span dir="rtl" lang="ar">إلى الأسفل</span> | ila al-asfal (check) |  |  |
| **forward** | K | The way you are facing. | Move ___ forward. | <span dir="rtl" lang="ar">إلى الأمام</span> | ila al-amam | forward |  |
| **front** | K | The part that faces forward. | The ___ is at the front. | <span dir="rtl" lang="ar">الأمام</span> | al-amam (check) |  |  |
| **full turn** | K | 4 quarter turns: you face the same way again. | Make a full turn. | <span dir="rtl" lang="ar">دورة كاملة</span> | dawra kamila | whole turn |  |
| **half (turn)** | K | A half turn. | Make a half turn. | <span dir="rtl" lang="ar">نصف دورة</span> | nisf dawra |  |  |
| **half turn** | K | 2 quarter turns: you face the other way. | Make a half turn. | <span dir="rtl" lang="ar">نصف دورة</span> | nisf dawra |  |  |
| **left (direction)** | K | The side of your left hand. | The ___ is on the left. | <span dir="rtl" lang="ar">يسار</span> | yasar |  |  |
| **move backward** | K | Go the other way, back. | Move ___ backward. | <span dir="rtl" lang="ar">تحرّك إلى الخلف</span> | taharrak ila al-khalf (check) |  |  |
| **move forward** | K | Go the way you are facing. | Move ___ forward. | <span dir="rtl" lang="ar">تحرّك إلى الأمام</span> | taharrak ila al-amam (check) |  |  |
| **position** | K | Where something is. | The position of the ___ is ___. | <span dir="rtl" lang="ar">الموقع</span> | al-mawqi' (check) |  |  |
| **quarter (turn)** | K | A quarter turn. | Make a quarter turn. | <span dir="rtl" lang="ar">ربع دورة</span> | rub' dawra |  |  |
| **quarter turn** | K | A small turn: 1 of 4 equal turns, a right angle. | Make a quarter turn. | <span dir="rtl" lang="ar">ربع دورة</span> | rub' dawra |  |  |
| **right (direction)** | K | The side of your right hand. | The ___ is on the right. | <span dir="rtl" lang="ar">يمين</span> | yamin |  |  |
| **to the left** | K | The side of your left hand. | Turn to the left. | <span dir="rtl" lang="ar">إلى اليسار</span> | ila al-yasar | left side, turn left |  |
| **to the right** | K | The side of your right hand. | Turn to the right. | <span dir="rtl" lang="ar">إلى اليمين</span> | ila al-yamin | right side, turn right |  |
| **top** | K | The highest part. | The ___ is at the top. | <span dir="rtl" lang="ar">الأعلى</span> | al-a'la (check) |  |  |
| **up** | K | Towards the top. | Move ___ up. | <span dir="rtl" lang="ar">إلى الأعلى</span> | ila al-a'la (check) |  |  |
| **opposite (reverse)** | G1 | The other way round. | The opposite of ___ is ___. | <span dir="rtl" lang="ar">عكس</span> | 'aks (check) |  |  |
| **three-quarter turn** | G1 | 3 quarter turns. | Make a three-quarter turn. | <span dir="rtl" lang="ar">ثلاثة أرباع دورة</span> | thalathat arba' dawra | three quarter turn |  |
| **turn** | G1 | Move around a point. | Make a ___ turn. | <span dir="rtl" lang="ar">دوران</span> | dawaran (check) |  |  |
| **clockwise** | G2 | The way clock hands move. | Turn ___ clockwise. | <span dir="rtl" lang="ar">في اتجاه عقارب الساعة</span> | fi ittijah 'aqarib as-sa'a |  |  |
| **counterclockwise** | G2 | The other way to clock hands. | Turn ___ counterclockwise. | <span dir="rtl" lang="ar">عكس اتجاه عقارب الساعة</span> | 'aks ittijah 'aqarib as-sa'a |  | counterclockwise |
| **axis** | G5 | A number line on the grid: x across, y up. | The ___-axis goes ___. | <span dir="rtl" lang="ar">محور</span> | mihwar | axes, x-axis, y-axis |  |
| **coordinates** | G5 | A pair of numbers (x, y) for a point. | The coordinates are (___, ___). | <span dir="rtl" lang="ar">الإحداثيات</span> | al-ihdathiyyat |  |  |
| **ordered pair** | G5 | (x, y): x first, then y. | The ordered pair is (___, ___). | <span dir="rtl" lang="ar">زوج مرتب</span> | zawj murattab |  |  |
| **origin** | G5 | (0, 0), where the axes meet. | Start at the origin. | <span dir="rtl" lang="ar">نقطة الأصل</span> | nuqtat al-asl |  |  |
| **plot** | G5 | Mark a point: across x, then up y. | I plot (___, ___): across ___, up ___. | <span dir="rtl" lang="ar">تعيين نقطة</span> | ta'yin nuqta (check) |  |  |

## Algebra and patterns

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **again** | PK | One more time. | ___ comes again. | <span dir="rtl" lang="ar">مرة أخرى</span> | marra ukhra (check) |  |  |
| **continue** | PK | Keep it going. | I continue the pattern: ___. | <span dir="rtl" lang="ar">إكمال</span> | ikmal (check) |  |  |
| **finish** | PK | Make it to the end. | I finish with ___. | <span dir="rtl" lang="ar">إنهاء</span> | inha' (check) |  |  |
| **repeat** | PK | Happen again. | ___ repeats. | <span dir="rtl" lang="ar">تكرار</span> | takrar (check) |  |  |
| **spotty** | PK | Lots of spots. | It is spotted. | <span dir="rtl" lang="ar">منقط</span> | munaqqat (check) |  |  |
| **stripy** | PK | Lots of stripes. | It is striped. | <span dir="rtl" lang="ar">مخطط</span> | mukhattat (check) |  |  |
| **the part that repeats** | PK | The bit we say again. | The part that repeats is ___. | <span dir="rtl" lang="ar">الجزء المتكرر</span> | al-juz' al-mutakarrir (check) |  |  |
| **pattern** | G1 | Numbers or shapes that follow a rule. | The pattern is ___, ___, ___. | <span dir="rtl" lang="ar">نمط</span> | namat | growing pattern |  |
| **rule** | G1 | What we do each time. | The rule is ___. | <span dir="rtl" lang="ar">قاعدة</span> | qa'ida | function |  |
| **alternate** | G4 | Take turns: odd, even, odd, even. | The ___ alternate: ___, ___, ___. | <span dir="rtl" lang="ar">تبادل</span> | tabadul (check) |  |  |
| **feature** | G4 | Something you notice that the rule does not say. | A feature is ___. | <span dir="rtl" lang="ar">ميزة</span> | miza (check) |  |  |
| **term** | G4 | One number in a pattern. | The ___th term is ___. | <span dir="rtl" lang="ar">حد</span> | hadd | corresponding terms |  |
| **unknown** | G4 | The number we need to find. | The unknown is ___. | <span dir="rtl" lang="ar">المجهول</span> | al-majhul | missing number |  |
| **corresponding** | G5 | In the same place in both patterns. | ___ and ___ are corresponding terms. | <span dir="rtl" lang="ar">متناظر</span> | mutanazir (check) |  |  |
| **expression** | G5 | Numbers and signs with no =. | The expression ___ equals ___. | <span dir="rtl" lang="ar">عبارة عددية</span> | 'ibara 'adadiyya |  |  |
| **formula** | G5 | A rule written with letters, like A = l × w. | The formula is ___. | <span dir="rtl" lang="ar">صيغة</span> | sigha (check) |  |  |
| **input** | G5 | The number that goes in. | The input is ___. | <span dir="rtl" lang="ar">المدخلة</span> | al-mudkhala (check) |  |  |
| **order of operations** | G5 | Parentheses, then × and ÷, then + and −. | First ___, then ___. | <span dir="rtl" lang="ar">ترتيب العمليات</span> | tartib al-'amaliyyat | priority |  |
| **output** | G5 | The number that comes out. | The output is ___. | <span dir="rtl" lang="ar">المخرجة</span> | al-mukhraja (check) |  |  |
| **parentheses** | G5 | ( ): do this part first. | Do (___) first. | <span dir="rtl" lang="ar">الأقواس</span> | al-aqwas | brackets, braces |  |
| **substitute** | G5 | Put a number in place of a letter. | I substitute ___ for ___: ___. | <span dir="rtl" lang="ar">تعويض</span> | ta'wid (check) | substitution |  |

## Problem solving

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **because** | PK | The reason why. | I know because ___. | <span dir="rtl" lang="ar">لأن</span> | li'anna (check) |  |  |
| **mistake** | PK | Something is wrong. | The mistake is ___. | <span dir="rtl" lang="ar">خطأ</span> | khata' (check) |  |  |
| **notice** | PK | Look and see. | I notice ___. | <span dir="rtl" lang="ar">ملاحظة</span> | mulahaza (check) |  |  |
| **change (alter)** | G1 | Make it different. | The ___ changes. | <span dir="rtl" lang="ar">تغيير</span> | taghyir (check) |  |  |
| **check** | G1 | Do it another way to see it is right. | I check with ___. | <span dir="rtl" lang="ar">تحقق</span> | tahaqquq |  |  |
| **right (correct)** | G1 | Correct, not wrong. | My answer is right because ___. | <span dir="rtl" lang="ar">صحيح</span> | sahih |  |  |
| **strategy** | G1 | A way to solve it. | My strategy is ___. | <span dir="rtl" lang="ar">استراتيجية</span> | istiratijiyya |  |  |
| **efficient** | G2 | Quick and correct, with few steps. | The efficient way is ___ because ___. | <span dir="rtl" lang="ar">فعال</span> | fa''al (check) |  |  |
| **step** | G2 | One part of the working. | Step 1: ___. Step 2: ___. | <span dir="rtl" lang="ar">خطوة</span> | khutwa |  |  |
| **two-step** | G2 | Needs two calculations, one after the other. | First ___. Then ___. | <span dir="rtl" lang="ar">من خطوتين</span> | min khutwatayn (check) | two steps, multi-step, one step at a time |  |
| **always / sometimes / never** | G5 | True every time / some times / no times. | It is ___ true. | <span dir="rtl" lang="ar">كل مرة / بعض المرات / ولا مرة</span> | kull marra / ba'd al-marrat / wala marra (check) |  |  |
| **example** | G5 | One case that shows an idea. | An example is ___. | <span dir="rtl" lang="ar">مثال</span> | mithal (check) |  |  |
| **reason** | G5 | Explain why with math. | My reason is ___. | <span dir="rtl" lang="ar">يبرر</span> | yubarrir (check) |  |  |
| **reason (why)** | G5 | Why it is true. | My reason is ___. | <span dir="rtl" lang="ar">سبب</span> | sabab (check) |  |  |

## Words with two meanings

The Arabic depends on the meaning. A lesson picks it with the chip text ("left (direction)"; students see "left"), or `L["senses"] = {"left": "direction"}`; otherwise the sense whose cue matches the chip's meaning, otherwise the default sense (marked *), otherwise no Arabic (`ambiguous(L)` lists those chips).

| Word | Sense | Arabic | Say it |
|---|---|---|---|
| change | money * | <span dir="rtl" lang="ar">الباقي</span> | al-baqi |
| change | alter | <span dir="rtl" lang="ar">تغيير</span> | taghyir |
| day | light * | <span dir="rtl" lang="ar">النهار</span> | an-nahar |
| day | 24 hours | <span dir="rtl" lang="ar">اليوم</span> | al-yawm |
| eighth | fraction * | <span dir="rtl" lang="ar">ثُمن</span> | thumn |
| eighth | position | <span dir="rtl" lang="ar">الثامن</span> | ath-thamin |
| fifth | fraction * | <span dir="rtl" lang="ar">خُمس</span> | khums |
| fifth | position | <span dir="rtl" lang="ar">الخامس</span> | al-khamis |
| first | position * | <span dir="rtl" lang="ar">الأول</span> | al-awwal |
| first | sequence | <span dir="rtl" lang="ar">في البداية</span> | fi al-bidaya |
| fourth | fraction * | <span dir="rtl" lang="ar">ربع</span> | rub' |
| fourth | position | <span dir="rtl" lang="ar">الرابع</span> | ar-rabi' |
| half | fraction * | <span dir="rtl" lang="ar">نصف</span> | nisf |
| half | turn | <span dir="rtl" lang="ar">نصف دورة</span> | nisf dawra |
| left | remaining | <span dir="rtl" lang="ar">الباقي</span> | al-baqi |
| left | direction | <span dir="rtl" lang="ar">يسار</span> | yasar |
| ninth | fraction * | <span dir="rtl" lang="ar">تُسع</span> | tus' |
| ninth | position | <span dir="rtl" lang="ar">التاسع</span> | at-tasi' |
| opposite | facing | <span dir="rtl" lang="ar">متقابل</span> | mutaqabil |
| opposite | reverse | <span dir="rtl" lang="ar">عكس</span> | 'aks |
| place | value * | <span dir="rtl" lang="ar">منزلة</span> | manzila |
| place | position | <span dir="rtl" lang="ar">مكان</span> | makan |
| quarter | fraction * | <span dir="rtl" lang="ar">ربع</span> | rub' |
| quarter | turn | <span dir="rtl" lang="ar">ربع دورة</span> | rub' dawra |
| reason | explain | <span dir="rtl" lang="ar">يبرر</span> | yubarrir |
| reason | why * | <span dir="rtl" lang="ar">سبب</span> | sabab |
| right | direction | <span dir="rtl" lang="ar">يمين</span> | yamin |
| right | correct | <span dir="rtl" lang="ar">صحيح</span> | sahih |
| round | number * | <span dir="rtl" lang="ar">تقريب</span> | taqrib |
| round | shape | <span dir="rtl" lang="ar">دائري</span> | da'iri |
| same | number | <span dir="rtl" lang="ar">نفس العدد</span> | nafs al-'adad |
| same | alike * | <span dir="rtl" lang="ar">متشابه</span> | mutashabih |
| scale | numbers * | <span dir="rtl" lang="ar">التدريج</span> | at-tadrij |
| scale | scaling | <span dir="rtl" lang="ar">تكبير أو تصغير</span> | takbir aw tasghir |
| scale | drawing | <span dir="rtl" lang="ar">مقياس الرسم</span> | miqyas ar-rasm |
| second | time * | <span dir="rtl" lang="ar">ثانية</span> | thaniya |
| second | position | <span dir="rtl" lang="ar">الثاني</span> | ath-thani |
| seventh | fraction * | <span dir="rtl" lang="ar">سُبع</span> | sub' |
| seventh | position | <span dir="rtl" lang="ar">السابع</span> | as-sabi' |
| sixth | fraction * | <span dir="rtl" lang="ar">سُدس</span> | suds |
| sixth | position | <span dir="rtl" lang="ar">السادس</span> | as-sadis |
| tenth | fraction * | <span dir="rtl" lang="ar">جزء من عشرة</span> | juz' min 'ashara |
| tenth | position | <span dir="rtl" lang="ar">العاشر</span> | al-'ashir |
| third | fraction * | <span dir="rtl" lang="ar">ثلث</span> | thulth |
| third | position | <span dir="rtl" lang="ar">الثالث</span> | ath-thalith |

## Other forms with their own Arabic

Forms students meet whose Arabic is not the main term's word. The English is still the main term.

| Form | Main term | Arabic | Say it |
|---|---|---|---|
| equilateral | equilateral triangle | <span dir="rtl" lang="ar">متساوي الأضلاع</span> | mutasawi al-adla' (check) |
| isosceles | isosceles triangle | <span dir="rtl" lang="ar">متساوي الساقين</span> | mutasawi as-saqayn (check) |
| scalene | scalene triangle | <span dir="rtl" lang="ar">مختلف الأضلاع</span> | mukhtalif al-adla' (check) |
| degrees (°) | degree | <span dir="rtl" lang="ar">درجات</span> | darajat (check) |
| ounce (oz) | ounce | <span dir="rtl" lang="ar">أونصة</span> | unsa (check) |
| plus | add | <span dir="rtl" lang="ar">زائد</span> | za'id |
| + | add | <span dir="rtl" lang="ar">زائد</span> | za'id |
| minus | subtract | <span dir="rtl" lang="ar">ناقص</span> | naqis |
| − | subtract | <span dir="rtl" lang="ar">ناقص</span> | naqis |
| join | add | <span dir="rtl" lang="ar">ضمّ</span> | damm (check) |
| put together | add | <span dir="rtl" lang="ar">ضمّ</span> | damm (check) |
| more than | greater than | <span dir="rtl" lang="ar">أكثر من</span> | akthar min |
| multiple of 100 | multiple of 10 | <span dir="rtl" lang="ar">مضاعف المئة</span> | muda'af al-mi'a (check) |
| multiple of 1,000 | multiple of 10 | <span dir="rtl" lang="ar">مضاعف الألف</span> | muda'af al-alf (check) |
| next ten | multiple of 10 | <span dir="rtl" lang="ar">العشرة التالية</span> | al-'ashara at-taliya (check) |
| next 10 | multiple of 10 | <span dir="rtl" lang="ar">العشرة التالية</span> | al-'ashara at-taliya (check) |
| the other part | part | <span dir="rtl" lang="ar">الجزء الآخر</span> | al-juz' al-akhar |
| how many more | difference | <span dir="rtl" lang="ar">كم يزيد</span> | kam yazid (check) |
| how much more | difference | <span dir="rtl" lang="ar">كم يزيد</span> | kam yazid (check) |
| how many fewer | difference | <span dir="rtl" lang="ar">كم ينقص</span> | kam yanqus (check) |
| complement | number bond | <span dir="rtl" lang="ar">العدد المكمّل</span> | al-'adad al-mukammil (check) |
| make 10 | number bond | <span dir="rtl" lang="ar">تكوين العشرة</span> | takwin al-'ashara (check) |
| make a ten | number bond | <span dir="rtl" lang="ar">تكوين العشرة</span> | takwin al-'ashara (check) |
| line up | column method | <span dir="rtl" lang="ar">محاذاة الأرقام</span> | muhadhat al-arqam (check) |
| number sentence | equation | <span dir="rtl" lang="ar">جملة عددية</span> | jumla 'adadiyya (check) |
| multi-step | two-step | <span dir="rtl" lang="ar">متعدد الخطوات</span> | muta'addid al-khutuwat (check) |
| one step at a time | two-step | <span dir="rtl" lang="ar">خطوة خطوة</span> | khutwa khutwa (check) |
| missing number | unknown | <span dir="rtl" lang="ar">العدد المفقود</span> | al-'adad al-mafqud |
| first common multiple | common multiple | <span dir="rtl" lang="ar">المضاعف المشترك الأصغر</span> | al-muda'af al-mushtarak al-asghar (check) |
| common | common multiple | <span dir="rtl" lang="ar">مشترك</span> | mushtarak |
| share equally | divide | <span dir="rtl" lang="ar">التوزيع بالتساوي</span> | at-tawzi' bit-tasawi (check) |
| split equally | divide | <span dir="rtl" lang="ar">التوزيع بالتساوي</span> | at-tawzi' bit-tasawi (check) |
| how many groups | divide | <span dir="rtl" lang="ar">كم مجموعة</span> | kam majmu'a (check) |
| how many times as many | times as many | <span dir="rtl" lang="ar">كم مرة</span> | kam marra (check) |
| equal area | equal parts | <span dir="rtl" lang="ar">مساحات متساوية</span> | masahat mutasawiya (check) |
| equal intervals | interval | <span dir="rtl" lang="ar">فترات متساوية</span> | fatarat mutasawiya (check) |
| equal divisions | interval | <span dir="rtl" lang="ar">فترات متساوية</span> | fatarat mutasawiya (check) |
| whole number part | mixed number | <span dir="rtl" lang="ar">الجزء الصحيح</span> | al-juz' as-sahih (check) |
| fraction part | mixed number | <span dir="rtl" lang="ar">الجزء الكسري</span> | al-juz' al-kasri (check) |
| equivalent | equivalent fractions | <span dir="rtl" lang="ar">متكافئ</span> | mutakafi' |
| fraction family | equivalent fractions | <span dir="rtl" lang="ar">عائلة الكسور</span> | 'a'ilat al-kusur (check) |
| heavy | mass | <span dir="rtl" lang="ar">ثقيل</span> | thaqil |
| heavier | mass | <span dir="rtl" lang="ar">أثقل</span> | athqal |
| lighter | mass | <span dir="rtl" lang="ar">أخف</span> | akhaff |
| price | cost | <span dir="rtl" lang="ar">السعر</span> | as-si'r |
| solid | 3D shape | <span dir="rtl" lang="ar">مجسم</span> | mujassam (check) |
| curved | curved surface | <span dir="rtl" lang="ar">منحني</span> | munhani (check) |
| in | inside | <span dir="rtl" lang="ar">في</span> | fi |
| left side | to the left | <span dir="rtl" lang="ar">الجهة اليسرى</span> | al-jiha al-yusra |
| right side | to the right | <span dir="rtl" lang="ar">الجهة اليمنى</span> | al-jiha al-yumna |
| x-axis | axis | <span dir="rtl" lang="ar">محور السينات</span> | mihwar as-sinat |
| y-axis | axis | <span dir="rtl" lang="ar">محور الصادات</span> | mihwar as-sadat |
| x-coordinate | coordinates | <span dir="rtl" lang="ar">الإحداثي السيني</span> | al-ihdathi as-sini (check) |
| y-coordinate | coordinates | <span dir="rtl" lang="ar">الإحداثي الصادي</span> | al-ihdathi as-sadi (check) |
| growing pattern | pattern | <span dir="rtl" lang="ar">نمط متزايد</span> | namat mutazayid (check) |
| function | rule | <span dir="rtl" lang="ar">الدالة</span> | ad-dalla (check) |
| corresponding terms | term | <span dir="rtl" lang="ar">الحدود المتناظرة</span> | al-hudud al-mutanazira (check) |
| braces | parentheses | <span dir="rtl" lang="ar">الحاصرتان</span> | al-hasiratan (check) |
| priority | order of operations | <span dir="rtl" lang="ar">الأولوية</span> | al-awlawiyya (check) |
| not enough tens | not enough | <span dir="rtl" lang="ar">عشرات غير كافية</span> | 'asharat ghayr kafiya (check) |
| about | estimate | <span dir="rtl" lang="ar">حوالي</span> | hawali |
| nearest | round | <span dir="rtl" lang="ar">الأقرب</span> | al-aqrab |
| equal | equal to | <span dir="rtl" lang="ar">متساوي</span> | mutasawi |
| group of 10 | ten | <span dir="rtl" lang="ar">مجموعة من عشرة</span> | majmu'a min 'ashara (check) |
| groups of 10 | ten | <span dir="rtl" lang="ar">مجموعات من عشرة</span> | majmu'at min 'ashara (check) |
| without counting | subitize | <span dir="rtl" lang="ar">بدون عدّ</span> | bidun 'add (check) |
| in order | order | <span dir="rtl" lang="ar">بالترتيب</span> | bit-tartib |
| endpoint | point | <span dir="rtl" lang="ar">نقطة النهاية</span> | nuqtat an-nihaya (check) |
| piece | part | <span dir="rtl" lang="ar">قطعة</span> | qit'a |
| negative | negative number | <span dir="rtl" lang="ar">سالب</span> | salib (check) |

Same Arabic as the main term (explicit aliases): same amount → same (number), same number → same (number), ten fewer → 10 less, 10 fewer → 10 less, comes next → next, one hundred ___ → one hundred, in between → between, count forward → count on, count backward → count back, count in 2s → skip count, count in 3s → skip count, count in 5s → skip count, count in 10s → skip count, subitise → subitize, biggest → greatest, largest → greatest, tick → mark, tick mark → mark, gap → interval, midpoint → halfway, the middle → halfway, represents → represent, stands for → represent, split → partition, break apart → partition, decompose → partition, regroup → exchange, place holder → placeholder, placeholder zero → placeholder, round to the nearest → round (number), > → greater than, < → less than, is equal to → equal to, equals → equal to, = → equal to, roman numeral → Roman numerals, sum → total, in total → total, in all → total, altogether → total, all together → total, take away → subtract, less → fewer, remaining → left (remaining), left over → left (remaining), spare → left (remaining), the rest → left (remaining), bond → number bond, bond to 10 → number bond, bond to 100 → number bond, number bond to 10 → number bond, across a 10 → cross a ten, across a ten → cross a ten, bridge 10 → cross a ten, mental math → mental, in your head → mental, two steps → two-step, times → multiply, × → multiply, multiply by 3 → multiply, groups of → equal groups, groups of 3 → equal groups, times-table → times table, multiplication table → multiplication chart, times table square → multiplication chart, multiple of 2 → multiple, multiple of 3 → multiple, turnaround → commutative, prime → prime number, composite → composite number, ÷ → divide, r → remainder, dmsb → long division, times as large → times as many, times the size → times as many, 10 times the size → times as many, dirham → dirhams, dh → dirhams, riyal → riyals, qr → riyals, bill → note, dirham (dh) → dirhams, dirhams (dh) → dirhams, riyal (qr) → riyals, riyals (qr) → riyals, percentage → percent, 2d shape → 2D shape, flat shape → 2D shape, 2-d shape → 2D shape, 3d shape → 3D shape, solid shape → 3D shape, 3-d shape → 3D shape, straight side → side, cuboid → rectangular prism, acute → acute angle, obtuse → obtuse angle, tally → tally chart, on top of → above, under → below, turn left → to the left, turn right → to the right, forward → forward, backward → backward, counterclockwise → counterclockwise, counter-clockwise → counterclockwise, anti-clockwise → counterclockwise, three quarter turn → three-quarter turn, whole turn → full turn, brackets → parentheses, 0 → zero, closer → closer to, start, end → start and end, units digit → ones digit, one-tenth the size → one tenth, tall → long, taller → longer, longest → tallest, measure the same as → same length, balance → balance scale, inches → inch, inch (in) → inch, feet → foot, foot (feet) → foot, foot (ft) → foot, ft → foot, yards → yard, yd → yard, pounds → pound, lb → pound, gallons → gallon, larger shape → composite shape, ° → degree, how long → elapsed time, vertex (vertices) → vertex, meter (m) → meter, centimeter (cm) → centimeter, millimeter (mm) → millimeter, kilometer (km) → kilometer, gram (g) → gram, kilogram (kg) → kilogram, liter (l) → liter, milliliter (ml) → milliliter, pictogram → picture graph, pictograms → picture graph, bar chart → bar graph, dot plot → line plot, hundred chart → hundred square, 100 chart → hundred square, counterclockwise turn → counterclockwise, rectilinear → rectilinear shape, mirror line → line of symmetry, substitution → substitute, scale drawing → scale (drawing), cube numbers → cube number, negative numbers → negative number, to the power of 3 → cubed, rest → left (remaining), 1st → first (position), 2nd → second (position), 3rd → third (position), 4th → fourth (position), 5th → fifth (position), 6th → sixth (position), 7th → seventh (position), 8th → eighth (position), 9th → ninth (position), 10th → tenth (position).


## Arabic words to confirm

These are the words I am least sure are the usual Qatari classroom word. Please confirm or give the word you use.

| Term | Arabic | Say it |
|---|---|---|
| same | <span dir="rtl" lang="ar">نفس العدد</span> | nafs al-'adad |
| same (alike) | <span dir="rtl" lang="ar">متشابه</span> | mutashabih |
| 1 more | <span dir="rtl" lang="ar">أكثر بواحد</span> | akthar bi-wahid |
| 1 less | <span dir="rtl" lang="ar">أقل بواحد</span> | aqall bi-wahid |
| 10 more | <span dir="rtl" lang="ar">أكثر بعشرة</span> | akthar bi-'ashara |
| 10 less | <span dir="rtl" lang="ar">أقل بعشرة</span> | aqall bi-'ashara |
| count on | <span dir="rtl" lang="ar">العدّ التصاعدي</span> | al-'add at-tasa'udi |
| count back | <span dir="rtl" lang="ar">العدّ التنازلي</span> | al-'add at-tanazuli |
| skip count | <span dir="rtl" lang="ar">العدّ القفزي</span> | al-'add al-qafzi |
| subitize | <span dir="rtl" lang="ar">إدراك العدد</span> | idrak al-'adad |
| number track | <span dir="rtl" lang="ar">شريط الأعداد</span> | sharit al-a'dad |
| interval | <span dir="rtl" lang="ar">فترة</span> | fatra |
| hundred square | <span dir="rtl" lang="ar">لوحة المئة</span> | lawhat al-mi'a |
| 120 chart | <span dir="rtl" lang="ar">لوحة 120</span> | lawhat 120 |
| five frame | <span dir="rtl" lang="ar">إطار الخمسة</span> | itar al-khamsa |
| ten frame | <span dir="rtl" lang="ar">إطار العشرة</span> | itar al-'ashara |
| numeral | <span dir="rtl" lang="ar">العدد بالأرقام</span> | al-'adad bil-arqam |
| place (position) | <span dir="rtl" lang="ar">مكان</span> | makan |
| place value chart | <span dir="rtl" lang="ar">جدول المنازل</span> | jadwal al-manazil |
| partition | <span dir="rtl" lang="ar">تجزئة</span> | tajzi'a |
| exchange | <span dir="rtl" lang="ar">إعادة التجميع</span> | i'adat at-tajmi' |
| placeholder | <span dir="rtl" lang="ar">صفر</span> | sifr |
| round (shape) | <span dir="rtl" lang="ar">دائري</span> | da'iri |
| number bond | <span dir="rtl" lang="ar">رابطة عددية</span> | rabita 'adadiyya |
| part-whole model | <span dir="rtl" lang="ar">نموذج الجزء والكل</span> | namudhaj al-juz' wal-kull |
| fact family | <span dir="rtl" lang="ar">عائلة الحقائق</span> | 'a'ilat al-haqa'iq |
| column method | <span dir="rtl" lang="ar">الطريقة العمودية</span> | at-tariqa al-'amudiyya |
| bar model | <span dir="rtl" lang="ar">نموذج الأشرطة</span> | namudhaj al-ashrita |
| cross a ten | <span dir="rtl" lang="ar">تجاوز العشرة</span> | tajawuz al-'ashara |
| efficient | <span dir="rtl" lang="ar">فعال</span> | fa''al |
| two-step | <span dir="rtl" lang="ar">من خطوتين</span> | min khutwatayn |
| multiplication chart | <span dir="rtl" lang="ar">لوحة الضرب</span> | lawhat ad-darb |
| factor pair | <span dir="rtl" lang="ar">زوج من العوامل</span> | zawj min al-'awamil |
| short division | <span dir="rtl" lang="ar">القسمة المختصرة</span> | al-qisma al-mukhtasara |
| partial product | <span dir="rtl" lang="ar">ناتج جزئي</span> | natij juz'i |
| times as many | <span dir="rtl" lang="ar">أمثال</span> | amthal |
| power of 10 | <span dir="rtl" lang="ar">قوة العشرة</span> | quwwat al-'ashara |
| non-unit fraction | <span dir="rtl" lang="ar">كسر غير الوحدة</span> | kasr ghayr al-wahda |
| liquid volume | <span dir="rtl" lang="ar">حجم السائل</span> | hajm as-sa'il |
| o'clock | <span dir="rtl" lang="ar">تماما</span> | tamam |
| elapsed time | <span dir="rtl" lang="ar">الزمن المنقضي</span> | az-zaman al-munqadi |
| change | <span dir="rtl" lang="ar">الباقي</span> | al-baqi |
| change (alter) | <span dir="rtl" lang="ar">تغيير</span> | taghyir |
| corner | <span dir="rtl" lang="ar">ركن</span> | rukn |
| pentagon | <span dir="rtl" lang="ar">شكل خماسي</span> | shakl khumasi |
| hexagon | <span dir="rtl" lang="ar">شكل سداسي</span> | shakl sudasi |
| rectilinear shape | <span dir="rtl" lang="ar">شكل مستقيم الأضلاع</span> | shakl mustaqim al-adla' |
| opposite (facing) | <span dir="rtl" lang="ar">متقابل</span> | mutaqabil |
| opposite sides | <span dir="rtl" lang="ar">ضلعان متقابلان</span> | dil'an mutaqabilan |
| opposite (reverse) | <span dir="rtl" lang="ar">عكس</span> | 'aks |
| tally chart | <span dir="rtl" lang="ar">جدول الإشارات</span> | jadwal al-isharat |
| picture graph | <span dir="rtl" lang="ar">التمثيل بالصور</span> | at-tamthil bis-suwar |
| line plot | <span dir="rtl" lang="ar">التمثيل بالنقاط</span> | at-tamthil bin-niqat |
| scale | <span dir="rtl" lang="ar">التدريج</span> | at-tadrij |
| scale (scaling) | <span dir="rtl" lang="ar">تكبير أو تصغير</span> | takbir aw tasghir |
| move forward | <span dir="rtl" lang="ar">تحرّك إلى الأمام</span> | taharrak ila al-amam |
| move backward | <span dir="rtl" lang="ar">تحرّك إلى الخلف</span> | taharrak ila al-khalf |
| up | <span dir="rtl" lang="ar">إلى الأعلى</span> | ila al-a'la |
| down | <span dir="rtl" lang="ar">إلى الأسفل</span> | ila al-asfal |
| front | <span dir="rtl" lang="ar">الأمام</span> | al-amam |
| top | <span dir="rtl" lang="ar">الأعلى</span> | al-a'la |
| bottom | <span dir="rtl" lang="ar">الأسفل</span> | al-asfal |
| position | <span dir="rtl" lang="ar">الموقع</span> | al-mawqi' |
| turn | <span dir="rtl" lang="ar">دوران</span> | dawaran |
| plot | <span dir="rtl" lang="ar">تعيين نقطة</span> | ta'yin nuqta |
| input | <span dir="rtl" lang="ar">المدخلة</span> | al-mudkhala |
| output | <span dir="rtl" lang="ar">المخرجة</span> | al-mukhraja |
| zero | <span dir="rtl" lang="ar">صفر</span> | sifr |
| none | <span dir="rtl" lang="ar">لا شيء</span> | la shay' |
| nine | <span dir="rtl" lang="ar">تسعة</span> | tis'a |
| and | <span dir="rtl" lang="ar">و</span> | wa |
| not | <span dir="rtl" lang="ar">ليس</span> | laysa |
| all | <span dir="rtl" lang="ar">كل</span> | kull |
| pair | <span dir="rtl" lang="ar">زوج</span> | zawj |
| partner | <span dir="rtl" lang="ar">شريك</span> | sharik |
| set | <span dir="rtl" lang="ar">مجموعة</span> | majmu'a |
| match | <span dir="rtl" lang="ar">مطابقة</span> | mutabaqa |
| missing | <span dir="rtl" lang="ar">مفقود</span> | mafqud |
| different | <span dir="rtl" lang="ar">مختلف</span> | mukhtalif |
| dot plate | <span dir="rtl" lang="ar">صحن النقاط</span> | sahn an-niqat |
| see | <span dir="rtl" lang="ar">رؤية</span> | ru'ya |
| show | <span dir="rtl" lang="ar">إظهار</span> | izhar |
| closer to | <span dir="rtl" lang="ar">أقرب إلى</span> | aqrab ila |
| first number | <span dir="rtl" lang="ar">العدد الأول</span> | al-'adad al-awwal |
| last number | <span dir="rtl" lang="ar">العدد الأخير</span> | al-'adad al-akhir |
| start and end | <span dir="rtl" lang="ar">البداية والنهاية</span> | al-bidaya wan-nihaya |
| jump | <span dir="rtl" lang="ar">قفزة</span> | qafza |
| first (sequence) | <span dir="rtl" lang="ar">في البداية</span> | fi al-bidaya |
| each | <span dir="rtl" lang="ar">كل واحد</span> | kull wahid |
| ascending | <span dir="rtl" lang="ar">تصاعدي</span> | tasa'udi |
| descending | <span dir="rtl" lang="ar">تنازلي</span> | tanazuli |
| stays the same | <span dir="rtl" lang="ar">يبقى كما هو</span> | yabqa kama huwa |
| expanded form | <span dir="rtl" lang="ar">الصيغة الموسعة</span> | as-sigha al-muwassa'a |
| number word | <span dir="rtl" lang="ar">العدد بالحروف</span> | al-'adad bil-huruf |
| word form | <span dir="rtl" lang="ar">الصيغة اللفظية</span> | as-sigha al-lafziyya |
| ones digit | <span dir="rtl" lang="ar">رقم الآحاد</span> | raqm al-ahad |
| no tens | <span dir="rtl" lang="ar">لا توجد عشرات</span> | la tujad 'asharat |
| comma | <span dir="rtl" lang="ar">الفاصلة</span> | al-fasila |
| greatest place | <span dir="rtl" lang="ar">المنزلة الكبرى</span> | al-manzila al-kubra |
| one tenth | <span dir="rtl" lang="ar">عُشر</span> | 'ushr |
| added | <span dir="rtl" lang="ar">أُضيف</span> | udifa |
| taken away | <span dir="rtl" lang="ar">أُخذ</span> | ukhidha |
| not a double | <span dir="rtl" lang="ar">ليس ضعفا</span> | laysa di'f |
| not enough | <span dir="rtl" lang="ar">غير كافي</span> | ghayr kafi |
| share | <span dir="rtl" lang="ar">توزيع</span> | tawzi' |
| fair | <span dir="rtl" lang="ar">عادل</span> | 'adil |
| not fair | <span dir="rtl" lang="ar">غير عادل</span> | ghayr 'adil |
| both | <span dir="rtl" lang="ar">كلاهما</span> | kilahuma |
| not equal | <span dir="rtl" lang="ar">غير متساوي</span> | ghayr mutasawi |
| identity | <span dir="rtl" lang="ar">خاصية العنصر المحايد</span> | khassiyyat al-'unsur al-muhayid |
| distributive | <span dir="rtl" lang="ar">خاصية التوزيع</span> | khassiyyat at-tawzi' |
| basic fact | <span dir="rtl" lang="ar">حقيقة أساسية</span> | haqiqa asasiyya |
| adjust | <span dir="rtl" lang="ar">تعديل</span> | ta'dil |
| interpret | <span dir="rtl" lang="ar">تفسير</span> | tafsir |
| needed | <span dir="rtl" lang="ar">مطلوب</span> | matlub |
| split the divisor | <span dir="rtl" lang="ar">تجزئة المقسوم عليه</span> | tajzi'at al-maqsum 'alayh |
| digit sum | <span dir="rtl" lang="ar">مجموع الأرقام</span> | majmu' al-arqam |
| how many in | <span dir="rtl" lang="ar">كم مرة يحتوي</span> | kam marra yahtawi |
| compare the wholes | <span dir="rtl" lang="ar">مقارنة الأعداد الكلية</span> | muqaranat al-a'dad al-kulliyya |
| long | <span dir="rtl" lang="ar">طويل</span> | tawil |
| short | <span dir="rtl" lang="ar">قصير</span> | qasir |
| longer | <span dir="rtl" lang="ar">أطول</span> | atwal |
| shorter | <span dir="rtl" lang="ar">أقصر</span> | aqsar |
| shortest | <span dir="rtl" lang="ar">الأقصر</span> | al-aqsar |
| tallest | <span dir="rtl" lang="ar">الأطول</span> | al-atwal |
| same length | <span dir="rtl" lang="ar">نفس الطول</span> | nafs at-tul |
| big | <span dir="rtl" lang="ar">كبير</span> | kabir |
| small | <span dir="rtl" lang="ar">صغير</span> | saghir |
| light | <span dir="rtl" lang="ar">خفيف</span> | khafif |
| balance scale | <span dir="rtl" lang="ar">الميزان</span> | al-mizan |
| balanced | <span dir="rtl" lang="ar">متوازن</span> | mutawazin |
| level | <span dir="rtl" lang="ar">مستوي</span> | mustawi |
| full | <span dir="rtl" lang="ar">ممتلئ</span> | mumtali' |
| empty | <span dir="rtl" lang="ar">فارغ</span> | farigh |
| holds more | <span dir="rtl" lang="ar">يتسع أكثر</span> | yatasi' akthar |
| float | <span dir="rtl" lang="ar">يطفو</span> | yatfu |
| sink | <span dir="rtl" lang="ar">يغرق</span> | yaghraq |
| inch | <span dir="rtl" lang="ar">بوصة</span> | bawsa |
| foot | <span dir="rtl" lang="ar">قدم</span> | qadam |
| yard | <span dir="rtl" lang="ar">ياردة</span> | yarda |
| pound | <span dir="rtl" lang="ar">رطل</span> | ratl |
| gallon | <span dir="rtl" lang="ar">جالون</span> | galun |
| side length | <span dir="rtl" lang="ar">طول الضلع</span> | tul ad-dil' |
| unit square | <span dir="rtl" lang="ar">مربع الوحدة</span> | murabba' al-wahda |
| composite solid | <span dir="rtl" lang="ar">مجسم مركب</span> | mujassam murakkab |
| day | <span dir="rtl" lang="ar">النهار</span> | an-nahar |
| day (24 hours) | <span dir="rtl" lang="ar">اليوم</span> | al-yawm |
| night | <span dir="rtl" lang="ar">الليل</span> | al-layl |
| yesterday | <span dir="rtl" lang="ar">أمس</span> | ams |
| tomorrow | <span dir="rtl" lang="ar">الغد</span> | al-ghad |
| finally | <span dir="rtl" lang="ar">في النهاية</span> | fi an-nihaya |
| timer | <span dir="rtl" lang="ar">مؤقت</span> | mu'aqqit |
| object | <span dir="rtl" lang="ar">جسم</span> | jism |
| picture | <span dir="rtl" lang="ar">صورة</span> | sura |
| flat face | <span dir="rtl" lang="ar">وجه مسطح</span> | wajh musattah |
| almost | <span dir="rtl" lang="ar">حوالي</span> | hawali |
| make | <span dir="rtl" lang="ar">تكوين</span> | takwin |
| build | <span dir="rtl" lang="ar">بناء</span> | bina' |
| copy | <span dir="rtl" lang="ar">نسخ</span> | naskh |
| fit | <span dir="rtl" lang="ar">يناسب</span> | yunasib |
| cut | <span dir="rtl" lang="ar">قص</span> | qass |
| fold | <span dir="rtl" lang="ar">طي</span> | tayy |
| flip | <span dir="rtl" lang="ar">قلب</span> | qalb |
| slide | <span dir="rtl" lang="ar">انزلاق</span> | inzilaq |
| roll | <span dir="rtl" lang="ar">دحرجة</span> | dahraja |
| stack | <span dir="rtl" lang="ar">تكديس</span> | takdis |
| print | <span dir="rtl" lang="ar">طبعة</span> | tab'a |
| composite shape | <span dir="rtl" lang="ar">شكل مركب</span> | shakl murakkab |
| compose | <span dir="rtl" lang="ar">تركيب</span> | tarkib |
| half circle | <span dir="rtl" lang="ar">نصف دائرة</span> | nisf da'ira |
| degree | <span dir="rtl" lang="ar">درجة</span> | daraja |
| line | <span dir="rtl" lang="ar">مستقيم</span> | mustaqim |
| line segment | <span dir="rtl" lang="ar">قطعة مستقيمة</span> | qit'a mustaqima |
| ray | <span dir="rtl" lang="ar">شعاع</span> | shu'a' |
| parallelogram | <span dir="rtl" lang="ar">متوازي الأضلاع</span> | mutawazi al-adla' |
| hierarchy | <span dir="rtl" lang="ar">تسلسل هرمي</span> | tasalsul harami |
| belong | <span dir="rtl" lang="ar">ينتمي</span> | yantami |
| another | <span dir="rtl" lang="ar">آخر</span> | akhar |
| way | <span dir="rtl" lang="ar">طريقة</span> | tariqa |
| odd one out | <span dir="rtl" lang="ar">المختلف عن الباقي</span> | al-mukhtalif 'an al-baqi |
| choose | <span dir="rtl" lang="ar">اختيار</span> | ikhtiyar |
| overlap | <span dir="rtl" lang="ar">التقاطع</span> | at-taqatu' |
| move | <span dir="rtl" lang="ar">تحريك</span> | tahrik |
| from here | <span dir="rtl" lang="ar">من هنا</span> | min huna |
| instruction | <span dir="rtl" lang="ar">تعليمة</span> | ta'lima |
| map | <span dir="rtl" lang="ar">خريطة</span> | kharita |
| story map | <span dir="rtl" lang="ar">خريطة القصة</span> | kharitat al-qissa |
| route | <span dir="rtl" lang="ar">مسار</span> | masar |
| model | <span dir="rtl" lang="ar">نموذج</span> | namudhaj |
| again | <span dir="rtl" lang="ar">مرة أخرى</span> | marra ukhra |
| repeat | <span dir="rtl" lang="ar">تكرار</span> | takrar |
| the part that repeats | <span dir="rtl" lang="ar">الجزء المتكرر</span> | al-juz' al-mutakarrir |
| continue | <span dir="rtl" lang="ar">إكمال</span> | ikmal |
| finish | <span dir="rtl" lang="ar">إنهاء</span> | inha' |
| spotty | <span dir="rtl" lang="ar">منقط</span> | munaqqat |
| stripy | <span dir="rtl" lang="ar">مخطط</span> | mukhattat |
| alternate | <span dir="rtl" lang="ar">تبادل</span> | tabadul |
| feature | <span dir="rtl" lang="ar">ميزة</span> | miza |
| corresponding | <span dir="rtl" lang="ar">متناظر</span> | mutanazir |
| arrangement | <span dir="rtl" lang="ar">تنظيم</span> | tanzim |
| 10 times | <span dir="rtl" lang="ar">عشرة أمثال</span> | 'asharat amthal |
| point | <span dir="rtl" lang="ar">نقطة</span> | nuqta |
| cube number | <span dir="rtl" lang="ar">عدد مكعب</span> | 'adad muka''ab |
| cubed | <span dir="rtl" lang="ar">تكعيب</span> | tak'ib |
| negative number | <span dir="rtl" lang="ar">عدد سالب</span> | 'adad salib |
| substitute | <span dir="rtl" lang="ar">تعويض</span> | ta'wid |
| formula | <span dir="rtl" lang="ar">صيغة</span> | sigha |
| recipe | <span dir="rtl" lang="ar">وصفة</span> | wasfa |
| ingredient | <span dir="rtl" lang="ar">مكوّن</span> | mukawwin |
| ratio | <span dir="rtl" lang="ar">نسبة</span> | nisba |
| proportion | <span dir="rtl" lang="ar">تناسب</span> | tanasub |
| scale (drawing) | <span dir="rtl" lang="ar">مقياس الرسم</span> | miqyas ar-rasm |
| similar | <span dir="rtl" lang="ar">متشابه</span> | mutashabih |
| of | <span dir="rtl" lang="ar">من</span> | min |
| because | <span dir="rtl" lang="ar">لأن</span> | li'anna |
| notice | <span dir="rtl" lang="ar">ملاحظة</span> | mulahaza |
| mistake | <span dir="rtl" lang="ar">خطأ</span> | khata' |
| month | <span dir="rtl" lang="ar">شهر</span> | shahr |
| year | <span dir="rtl" lang="ar">سنة</span> | sana |
| week | <span dir="rtl" lang="ar">أسبوع</span> | usbu' |
| calendar | <span dir="rtl" lang="ar">تقويم</span> | taqwim |
| start time | <span dir="rtl" lang="ar">وقت البداية</span> | waqt al-bidaya |
| end time | <span dir="rtl" lang="ar">وقت النهاية</span> | waqt an-nihaya |
| duration | <span dir="rtl" lang="ar">مدة</span> | mudda |
| leap year | <span dir="rtl" lang="ar">سنة كبيسة</span> | sana kabisa |
| 24-hour clock | <span dir="rtl" lang="ar">نظام 24 ساعة</span> | nizam 24 sa'a |
| midnight | <span dir="rtl" lang="ar">منتصف الليل</span> | muntasaf al-layl |
| noon | <span dir="rtl" lang="ar">الظهر</span> | az-zuhr |
| schedule | <span dir="rtl" lang="ar">جدول المواعيد</span> | jadwal al-mawa'id |
| leave | <span dir="rtl" lang="ar">يغادر</span> | yughadir |
| arrive | <span dir="rtl" lang="ar">يصل</span> | yasil |
| equilateral triangle | <span dir="rtl" lang="ar">مثلث متساوي الأضلاع</span> | muthallath mutasawi al-adla' |
| isosceles triangle | <span dir="rtl" lang="ar">مثلث متساوي الساقين</span> | muthallath mutasawi as-saqayn |
| scalene triangle | <span dir="rtl" lang="ar">مثلث مختلف الأضلاع</span> | muthallath mukhtalif al-adla' |
| base angles | <span dir="rtl" lang="ar">زاويتا القاعدة</span> | zawiyata al-qa'ida |
| radius | <span dir="rtl" lang="ar">نصف القطر</span> | nisf al-qutr |
| diameter | <span dir="rtl" lang="ar">قطر</span> | qutr |
| circumference | <span dir="rtl" lang="ar">محيط الدائرة</span> | muhit ad-da'ira |
| sector | <span dir="rtl" lang="ar">قطاع دائري</span> | qita' da'iri |
| protractor | <span dir="rtl" lang="ar">منقلة</span> | minqala |
| scale factor | <span dir="rtl" lang="ar">معامل القياس</span> | mu'amil al-qiyas |
| enlarge | <span dir="rtl" lang="ar">يكبّر</span> | yukabbir |
| original | <span dir="rtl" lang="ar">الشكل الأصلي</span> | ash-shakl al-asli |
| customary units | <span dir="rtl" lang="ar">وحدات عرفية</span> | wahdat 'urfiyya |
| ounce | <span dir="rtl" lang="ar">أونصة</span> | unsa |
| pint | <span dir="rtl" lang="ar">باينت</span> | baynt |
| reason | <span dir="rtl" lang="ar">يبرر</span> | yubarrir |
| reason (why) | <span dir="rtl" lang="ar">سبب</span> | sabab |
| example | <span dir="rtl" lang="ar">مثال</span> | mithal |
| always / sometimes / never | <span dir="rtl" lang="ar">كل مرة / بعض المرات / ولا مرة</span> | kull marra / ba'd al-marrat / wala marra |
| equilateral | <span dir="rtl" lang="ar">متساوي الأضلاع</span> | mutasawi al-adla' |
| isosceles | <span dir="rtl" lang="ar">متساوي الساقين</span> | mutasawi as-saqayn |
| scalene | <span dir="rtl" lang="ar">مختلف الأضلاع</span> | mukhtalif al-adla' |
| degrees (°) | <span dir="rtl" lang="ar">درجات</span> | darajat |
| ounce (oz) | <span dir="rtl" lang="ar">أونصة</span> | unsa |
| join | <span dir="rtl" lang="ar">ضمّ</span> | damm |
| put together | <span dir="rtl" lang="ar">ضمّ</span> | damm |
| multiple of 100 | <span dir="rtl" lang="ar">مضاعف المئة</span> | muda'af al-mi'a |
| multiple of 1,000 | <span dir="rtl" lang="ar">مضاعف الألف</span> | muda'af al-alf |
| next ten | <span dir="rtl" lang="ar">العشرة التالية</span> | al-'ashara at-taliya |
| next 10 | <span dir="rtl" lang="ar">العشرة التالية</span> | al-'ashara at-taliya |
| how many more | <span dir="rtl" lang="ar">كم يزيد</span> | kam yazid |
| how much more | <span dir="rtl" lang="ar">كم يزيد</span> | kam yazid |
| how many fewer | <span dir="rtl" lang="ar">كم ينقص</span> | kam yanqus |
| complement | <span dir="rtl" lang="ar">العدد المكمّل</span> | al-'adad al-mukammil |
| make 10 | <span dir="rtl" lang="ar">تكوين العشرة</span> | takwin al-'ashara |
| make a ten | <span dir="rtl" lang="ar">تكوين العشرة</span> | takwin al-'ashara |
| line up | <span dir="rtl" lang="ar">محاذاة الأرقام</span> | muhadhat al-arqam |
| number sentence | <span dir="rtl" lang="ar">جملة عددية</span> | jumla 'adadiyya |
| multi-step | <span dir="rtl" lang="ar">متعدد الخطوات</span> | muta'addid al-khutuwat |
| one step at a time | <span dir="rtl" lang="ar">خطوة خطوة</span> | khutwa khutwa |
| first common multiple | <span dir="rtl" lang="ar">المضاعف المشترك الأصغر</span> | al-muda'af al-mushtarak al-asghar |
| share equally | <span dir="rtl" lang="ar">التوزيع بالتساوي</span> | at-tawzi' bit-tasawi |
| split equally | <span dir="rtl" lang="ar">التوزيع بالتساوي</span> | at-tawzi' bit-tasawi |
| how many groups | <span dir="rtl" lang="ar">كم مجموعة</span> | kam majmu'a |
| how many times as many | <span dir="rtl" lang="ar">كم مرة</span> | kam marra |
| equal area | <span dir="rtl" lang="ar">مساحات متساوية</span> | masahat mutasawiya |
| equal intervals | <span dir="rtl" lang="ar">فترات متساوية</span> | fatarat mutasawiya |
| equal divisions | <span dir="rtl" lang="ar">فترات متساوية</span> | fatarat mutasawiya |
| whole number part | <span dir="rtl" lang="ar">الجزء الصحيح</span> | al-juz' as-sahih |
| fraction part | <span dir="rtl" lang="ar">الجزء الكسري</span> | al-juz' al-kasri |
| fraction family | <span dir="rtl" lang="ar">عائلة الكسور</span> | 'a'ilat al-kusur |
| solid | <span dir="rtl" lang="ar">مجسم</span> | mujassam |
| curved | <span dir="rtl" lang="ar">منحني</span> | munhani |
| x-coordinate | <span dir="rtl" lang="ar">الإحداثي السيني</span> | al-ihdathi as-sini |
| y-coordinate | <span dir="rtl" lang="ar">الإحداثي الصادي</span> | al-ihdathi as-sadi |
| growing pattern | <span dir="rtl" lang="ar">نمط متزايد</span> | namat mutazayid |
| function | <span dir="rtl" lang="ar">الدالة</span> | ad-dalla |
| corresponding terms | <span dir="rtl" lang="ar">الحدود المتناظرة</span> | al-hudud al-mutanazira |
| braces | <span dir="rtl" lang="ar">الحاصرتان</span> | al-hasiratan |
| priority | <span dir="rtl" lang="ar">الأولوية</span> | al-awlawiyya |
| not enough tens | <span dir="rtl" lang="ar">عشرات غير كافية</span> | 'asharat ghayr kafiya |
| group of 10 | <span dir="rtl" lang="ar">مجموعة من عشرة</span> | majmu'a min 'ashara |
| groups of 10 | <span dir="rtl" lang="ar">مجموعات من عشرة</span> | majmu'at min 'ashara |
| without counting | <span dir="rtl" lang="ar">بدون عدّ</span> | bidun 'add |
| endpoint | <span dir="rtl" lang="ar">نقطة النهاية</span> | nuqtat an-nihaya |
| negative | <span dir="rtl" lang="ar">سالب</span> | salib |
