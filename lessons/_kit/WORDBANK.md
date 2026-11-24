# Math word bank

One English term per idea, the same kid definition in every grade, sentence frames, and the Arabic school word with an English-letter form so students who cannot read Arabic script can say it (key words only, never sentences).

Made from `lessons/_kit/wordbank.py` (`python3 wordbank.py --md > WORDBANK.md`). Grade is the grade the term is first taught as a vocab chip in our lessons, or the CCSS grade where no lesson teaches it yet.

In code: `from wordbank import ar, translit, entry, frames, standard, unknown_terms`.

**242 terms.** By grade first used: PK 27, K 42, G1 50, G2 52, G3 25, G4 22, G5 24. **47 Arabic words to confirm** (marked check).

## Rules for teacher notes and slides
1. Use the bank's term every time, in every grade. If a problem uses another word (sum, altogether, in all), read it, then say the bank's term.
2. Steps are short imperative sentences, one action each, about 12 words or fewer: "Count the groups." Not "Now we are going to count the groups."
3. Teach a term with its kid definition, word for word, the same in every grade. Show it with a picture or gesture.
4. Students speak in the sentence frames. Rehearse: choral, partner, on your own.
5. PK4 and K say the simpler word in the Early column (count forwards, take away, corner); the bank term starts in Grade 1.
6. Grade 3 may say "the top number" and "the bottom number" beside numerator and denominator; from Grade 4 use numerator and denominator.
7. Arabic: show the Arabic word and its English-letter form for key terms only (the vocab chips), never for sentences or frames.
8. Never use a word in a term's "Do not use" column. No em dashes. US spelling. Qatari money only: dirhams and riyals (dh coins, QR notes); no $, ¢, cents, dollars or coin names.
9. Math rules: DMSB long division; the multiplication chart is read down the columns; never "add a zero" or "move the decimal point" (the digits move, the point stays).

## Early words (PK4 and K)

| Term (Grade 1 on) | Say in PK4 and K |
|---|---|
| count on | count forwards |
| count back | count backwards |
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
| **before** | PK | The number just before: 1 less. | ___ comes before ___. | <span dir="rtl" lang="ar">قبل</span> | qabl |  | behind |
| **count** | PK | Touch each one and say one number. | I count: 1, 2, 3, ___. | <span dir="rtl" lang="ar">عدّ</span> | 'add |  |  |
| **fewer** | PK | A smaller number of things you count. | ___ has fewer than ___. | <span dir="rtl" lang="ar">أقل</span> | aqall | less |  |
| **five frame** | PK | A frame with 5 boxes in a row. | ___ in the five frame. ___ more make 5. | <span dir="rtl" lang="ar">إطار الخمسة</span> | itar al-khamsa (check) |  |  |
| **how many** | PK | The last number we say when we count. | There are ___. | <span dir="rtl" lang="ar">كم</span> | kam |  | the amount |
| **next** | PK | The number just after: 1 more. | The next number is ___. | <span dir="rtl" lang="ar">التالي</span> | at-tali |  |  |
| **now** | PK | How many there are after the change. | Now there are ___. | <span dir="rtl" lang="ar">الآن</span> | al-an |  |  |
| **number** | PK | It tells how many. | The number is ___. | <span dir="rtl" lang="ar">عدد</span> | 'adad |  |  |
| **same** | PK | Not more, not fewer. | ___ and ___ are the same. | <span dir="rtl" lang="ar">نفس العدد</span> | nafs al-'adad (check) | the same, same amount, same number |  |
| **subitize** | PK | See how many without counting. | I see ___ without counting. | <span dir="rtl" lang="ar">إدراك العدد</span> | idrak al-'adad (check) | without counting |  |
| **10 less** | K | The number with 1 less ten. | 10 less than ___ is ___. | <span dir="rtl" lang="ar">أقل بعشرة</span> | aqall bi-'ashara (check) | ten fewer, 10 fewer |  |
| **10 more** | K | The number with 1 more ten. | 10 more than ___ is ___. | <span dir="rtl" lang="ar">أكثر بعشرة</span> | akthar bi-'ashara (check) |  |  |
| **between** | K | In the middle of two numbers. | ___ is between ___ and ___. | <span dir="rtl" lang="ar">بين</span> | bayn |  |  |
| **estimate** | K | A close answer, not exact. | I estimate about ___. | <span dir="rtl" lang="ar">تقدير</span> | taqdir | about | guess |
| **greatest** | K | The one that is the most. | ___ is the greatest. | <span dir="rtl" lang="ar">الأكبر</span> | al-akbar | biggest, largest |  |
| **halfway** | K | The middle of two numbers. | Halfway between ___ and ___ is ___. | <span dir="rtl" lang="ar">المنتصف</span> | al-muntasaf | midpoint, the middle |  |
| **hundred square** | K | A grid of the numbers 1 to 100. | ___ is under ___ on the hundred square. | <span dir="rtl" lang="ar">لوحة المئة</span> | lawhat al-mi'a (check) |  | hundred chart, number grid, 100 chart |
| **mark** | K | A small line for one number. | The mark shows ___. | <span dir="rtl" lang="ar">علامة</span> | 'alama | tick, tick mark |  |
| **more** | K | A greater number of things. | ___ has more than ___. | <span dir="rtl" lang="ar">أكثر</span> | akthar |  |  |
| **number line** | K | Numbers at points on a line, in order. | ___ is on the number line between ___ and ___. | <span dir="rtl" lang="ar">خط الأعداد</span> | khatt al-a'dad |  |  |
| **number track** | K | Boxes with one number in each. | The missing number is ___. | <span dir="rtl" lang="ar">شريط الأعداد</span> | sharit al-a'dad (check) |  |  |
| **order** | K | Put numbers from smallest to greatest. | In order: ___, ___, ___. | <span dir="rtl" lang="ar">ترتيب</span> | tartib | in order |  |
| **smallest** | K | The one that is the least. | ___ is the smallest. | <span dir="rtl" lang="ar">الأصغر</span> | al-asghar | least |  |
| **ten frame** | K | A frame with 10 boxes, 2 rows of 5. | ___ in the ten frame. ___ more make 10. | <span dir="rtl" lang="ar">إطار العشرة</span> | itar al-'ashara (check) |  |  |
| **120 chart** | G1 | The numbers 1 to 120 in rows of 10. | ___ is 10 more than ___. | <span dir="rtl" lang="ar">لوحة 120</span> | lawhat 120 (check) |  |  |
| **count back** | G1 | Start at a number and say 1 less each time. | I start at ___. I count back: ___, ___, ___. | <span dir="rtl" lang="ar">العدّ التنازلي</span> | al-'add at-tanazuli (check) | count backwards, backwards | count down |
| **count on** | G1 | Start at a number and say 1 more each time. | I start at ___. I count on: ___, ___, ___. | <span dir="rtl" lang="ar">العدّ التصاعدي</span> | al-'add at-tasa'udi (check) | count forwards, forwards | count up |
| **interval** | G1 | The gap between two marks. | Each interval is worth ___. | <span dir="rtl" lang="ar">فترة</span> | fatra (check) | equal intervals, equal divisions, gap |  |
| **skip count** | G1 | Count on by the same number each time. | I skip count in ___s: ___, ___, ___. | <span dir="rtl" lang="ar">العدّ القفزي</span> | al-'add al-qafzi (check) | count in 2s, count in 3s, count in 5s, count in 10s | jump count |
| **even** | G2 | Makes pairs with none left over. | ___ is even because ___. | <span dir="rtl" lang="ar">زوجي</span> | zawji |  |  |
| **odd** | G2 | Makes pairs with 1 left over. | ___ is odd because ___. | <span dir="rtl" lang="ar">فردي</span> | fardi |  |  |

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
| **place value chart** | G2 | A chart with a column for each place. | ___ goes in the ___ column. | <span dir="rtl" lang="ar">جدول المنازل</span> | jadwal al-manazil (check) |  |  |
| **value** | G2 | What a digit is worth. | The value of the ___ is ___. | <span dir="rtl" lang="ar">قيمة</span> | qima |  |  |
| **place value** | G3 | A digit's place tells its value. | In ___, the ___ has a value of ___. | <span dir="rtl" lang="ar">القيمة المنزلية</span> | al-qima al-manziliyya |  |  |
| **placeholder** | G3 | A 0 that keeps a place when it is empty. | The 0 is a placeholder in the ___ place. | <span dir="rtl" lang="ar">صفر</span> | sifr (check) | place holder, placeholder zero |  |
| **Roman numerals** | G3 | Letters that stand for numbers: I, V, X. | ___ in Roman numerals is ___. | <span dir="rtl" lang="ar">الأرقام الرومانية</span> | al-arqam ar-rumaniyya | roman numeral |  |
| **round** | G3 | Change to the nearest ten, hundred, or other. | ___ rounded to the nearest ___ is ___. | <span dir="rtl" lang="ar">تقريب</span> | taqrib | nearest, round to the nearest | round off |
| **symbol** | G3 | A sign or letter that stands for something. | The symbol ___ stands for ___. | <span dir="rtl" lang="ar">رمز</span> | ramz |  |  |
| **thousand** | G3 | 10 hundreds together. | ___ thousands is ___. | <span dir="rtl" lang="ar">ألف</span> | alf | thousands |  |

## Add and subtract

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **total** | PK | The answer when we add. | The total is ___. | <span dir="rtl" lang="ar">المجموع</span> | al-majmu' | altogether, all together, sum, in total, in all |  |
| **add** | K | Put together to find the total. | ___ + ___ = ___. / I add ___ and ___. | <span dir="rtl" lang="ar">جمع</span> | jam' | put together, plus, +, join |  |
| **fact family** | K | 3 numbers, 2 add facts, 2 subtract facts. | ___ + ___ = ___, so ___ − ___ = ___. | <span dir="rtl" lang="ar">عائلة الحقائق</span> | 'a'ilat al-haqa'iq (check) |  | turnaround facts |
| **number bond** | K | A whole and its two parts. | ___ and ___ make ___. | <span dir="rtl" lang="ar">رابطة عددية</span> | rabita 'adadiyya (check) | bond, bond to 10, bond to 100, number bond to 10, make 10, make a ten, complement | number pair |
| **part** | K | Some of the whole. | ___ and ___ are the parts. | <span dir="rtl" lang="ar">جزء</span> | juz' | the other part | piece, bit |
| **part-whole model** | K | A picture of the whole and its parts. | The whole is ___. The parts are ___ and ___. | <span dir="rtl" lang="ar">نموذج الجزء والكل</span> | namudhaj al-juz' wal-kull (check) |  |  |
| **subtract** | K | Take a part away. | ___ − ___ = ___. / I subtract ___ from ___. | <span dir="rtl" lang="ar">طرح</span> | tarh | minus, −, take away | less |
| **whole** | K | All of it, every part together. | The whole is ___. | <span dir="rtl" lang="ar">الكل</span> | al-kull |  |  |
| **cross a ten** | G1 | Go past a multiple of 10. | I make 10, then add ___. | <span dir="rtl" lang="ar">تجاوز العشرة</span> | tajawuz al-'ashara (check) | across a 10, across a ten, bridge 10 |  |
| **bar model** | G2 | Bars that show the whole and its parts. | The whole bar is ___. One part is ___. | <span dir="rtl" lang="ar">نموذج الأشرطة</span> | namudhaj al-ashrita (check) |  |  |
| **column** | G2 | A line of places going down. | ___ is in the ___ column. | <span dir="rtl" lang="ar">عمود</span> | 'amud |  |  |
| **column method** | G2 | Line up the places; start with the ones. | Ones first: ___ + ___ = ___. | <span dir="rtl" lang="ar">الطريقة العمودية</span> | at-tariqa al-'amudiyya (check) | line up, ones first, check each column | stack it |
| **double** | G2 | Add the same number again: 2 times. | Double ___ is ___. | <span dir="rtl" lang="ar">ضعف</span> | di'f |  |  |
| **inverse** | G2 | The operation that undoes it. | ___ is the inverse of ___. | <span dir="rtl" lang="ar">العملية العكسية</span> | al-'amaliyya al-'aksiyya |  | opposite |
| **left** | G2 | What is still there after we take away. | There are ___ left. | <span dir="rtl" lang="ar">الباقي</span> | al-baqi | remaining, left over, spare |  |
| **difference** | G3 | How many more or fewer one is. | The difference between ___ and ___ is ___. | <span dir="rtl" lang="ar">الفرق</span> | al-farq | how many more, how many fewer |  |
| **equation** | G4 | A number sentence with =. | ___ = ___. | <span dir="rtl" lang="ar">معادلة</span> | mu'adala | number sentence |  |
| **operation** | G4 | +, −, × or ÷. | The operation is ___ because ___. | <span dir="rtl" lang="ar">عملية</span> | 'amaliyya |  |  |
| **mental** | G5 | Done in your head. | I can do ___ in my head. | <span dir="rtl" lang="ar">الحساب الذهني</span> | al-hisab adh-dhihni | mental math, in your head |  |

## Multiply and divide

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **array** | G2 | Equal rows and equal columns. | ___ rows of ___ is ___. | <span dir="rtl" lang="ar">مصفوفة</span> | masfufa |  |  |
| **commutative** | G2 | Swap the order, same answer. | ___ × ___ = ___ × ___. | <span dir="rtl" lang="ar">خاصية الإبدال</span> | khassiyyat al-ibdal | turnaround |  |
| **divide** | G2 | Share into equal groups. | ___ ÷ ___ = ___. / ___ shared into ___ equal groups is ___ each. | <span dir="rtl" lang="ar">قسمة</span> | qisma | share equally, split equally, ÷, how many groups | goes into, bus stop |
| **equal groups** | G2 | Groups with the same number in each. | There are ___ equal groups of ___. | <span dir="rtl" lang="ar">مجموعات متساوية</span> | majmu'at mutasawiya | groups of, groups of 3, each | lots of, sets of |
| **factor** | G2 | A number that multiplies to make another. | ___ is a factor of ___ because ___ × ___ = ___. | <span dir="rtl" lang="ar">عامل</span> | 'amil |  |  |
| **multiple** | G2 | A number in a times table, like 3, 6, 9. | ___ is a multiple of ___ because ___ × ___ = ___. | <span dir="rtl" lang="ar">مضاعف</span> | muda'af | multiple of 2, multiple of 3 |  |
| **multiplication chart** | G2 | All the times tables in a grid. Read down. | Column ___, down to row ___: ___. | <span dir="rtl" lang="ar">لوحة الضرب</span> | lawhat ad-darb (check) | multiplication table, times table square | times grid |
| **multiply** | G2 | Find the total of equal groups. | ___ × ___ = ___. / ___ groups of ___ is ___. | <span dir="rtl" lang="ar">ضرب</span> | darb | times, ×, multiply by 3, 10 times | times-ing |
| **repeated addition** | G2 | Add the same number again and again. | ___ + ___ + ___ = ___ × ___. | <span dir="rtl" lang="ar">الجمع المتكرر</span> | al-jam' al-mutakarrir |  |  |
| **row** | G2 | A line going across. | There are ___ in each row. | <span dir="rtl" lang="ar">صف</span> | saff |  |  |
| **times table** | G2 | The multiples of a number in order. | ___ is in the ___ times table. | <span dir="rtl" lang="ar">جدول الضرب</span> | jadwal ad-darb | times-table |  |
| **common factor** | G4 | A factor of both numbers. | ___ is a common factor of ___ and ___. | <span dir="rtl" lang="ar">عامل مشترك</span> | 'amil mushtarak |  |  |
| **common multiple** | G4 | A multiple of both numbers. | ___ is a common multiple of ___ and ___. | <span dir="rtl" lang="ar">مضاعف مشترك</span> | muda'af mushtarak | first common multiple, common |  |
| **composite number** | G4 | Has more than 2 factors. | ___ is composite because ___ × ___ = ___. | <span dir="rtl" lang="ar">عدد مركب</span> | 'adad murakkab | composite |  |
| **dividend** | G4 | The number we divide. | The dividend is ___. | <span dir="rtl" lang="ar">المقسوم</span> | al-maqsum |  |  |
| **divisor** | G4 | The number we divide by. | The divisor is ___. | <span dir="rtl" lang="ar">المقسوم عليه</span> | al-maqsum 'alayh |  |  |
| **factor pair** | G4 | Two factors that multiply to make a number. | ___ and ___ are a factor pair of ___. | <span dir="rtl" lang="ar">زوج من العوامل</span> | zawj min al-'awamil (check) |  |  |
| **greatest common factor** | G4 | The greatest factor of both numbers. | The greatest common factor of ___ and ___ is ___. | <span dir="rtl" lang="ar">العامل المشترك الأكبر</span> | al-'amil al-mushtarak al-akbar |  |  |
| **partial product** | G4 | The product for one part of a number. | ___ × ___ = ___ is a partial product. | <span dir="rtl" lang="ar">ناتج جزئي</span> | natij juz'i (check) |  |  |
| **prime number** | G4 | Has exactly 2 factors: 1 and itself. | ___ is prime because its factors are 1 and ___. | <span dir="rtl" lang="ar">عدد أولي</span> | 'adad awwali | prime |  |
| **product** | G4 | The answer when we multiply. | The product of ___ and ___ is ___. | <span dir="rtl" lang="ar">ناتج الضرب</span> | natij ad-darb |  |  |
| **remainder** | G4 | What is left over after making equal groups. | ___ ÷ ___ = ___ r ___. | <span dir="rtl" lang="ar">باقي القسمة</span> | baqi al-qisma | r | leftovers |
| **short division** | G4 | A written way to divide, one place at a time. | ___ ÷ ___: ___ r ___. | <span dir="rtl" lang="ar">القسمة المختصرة</span> | al-qisma al-mukhtasara (check) |  |  |
| **times as many** | G4 | Copies of the smaller amount. | ___ is ___ times as many as ___. | <span dir="rtl" lang="ar">أمثال</span> | amthal (check) | times as large, times the size, 10 times the size, how many times as many |  |
| **divisible by** | G5 | Divides with no remainder. | ___ is divisible by ___ because ___. | <span dir="rtl" lang="ar">يقبل القسمة على</span> | yaqbal al-qisma 'ala |  |  |
| **exponent** | G5 | A small raised number: how many times to multiply. | 10 to the power ___ is ___. | <span dir="rtl" lang="ar">الأس</span> | al-uss |  |  |
| **long division** | G5 | Divide, Multiply, Subtract, Bring down (DMSB). | D: ___ ÷ ___. M: ___ × ___. S: ___ − ___. B: bring down ___. | <span dir="rtl" lang="ar">القسمة المطولة</span> | al-qisma al-mutawwala | DMSB |  |
| **power of 10** | G5 | 10, 100, 1,000: 10s multiplied together. | ___ is a power of 10. | <span dir="rtl" lang="ar">قوى العشرة</span> | quwa al-'ashara |  |  |
| **quotient** | G5 | The answer when we divide. | The quotient is ___. | <span dir="rtl" lang="ar">ناتج القسمة</span> | natij al-qisma |  |  |

## Fractions

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **fraction** | G1 | Equal parts of a whole. | ___ out of ___ equal parts is ___. | <span dir="rtl" lang="ar">كسر</span> | kasr |  |  |
| **quarter** | G1 | One of 4 equal parts (a fourth). | ___ is one quarter of ___. | <span dir="rtl" lang="ar">ربع</span> | rub' | quarters, fourth, fourths |  |
| **half** | G2 | One of 2 equal parts. | ___ is half of ___. | <span dir="rtl" lang="ar">نصف</span> | nisf | halves |  |
| **third** | G2 | One of 3 equal parts. | ___ is one third of ___. | <span dir="rtl" lang="ar">ثلث</span> | thulth | thirds |  |
| **denominator** | G3 | The bottom number: equal parts in 1 whole. | The denominator is ___. There are ___ equal parts in 1 whole. | <span dir="rtl" lang="ar">المقام</span> | al-maqam |  |  |
| **equal parts** | G3 | Parts that are the same size. | The whole has ___ equal parts. | <span dir="rtl" lang="ar">أجزاء متساوية</span> | ajza' mutasawiya | equal area, split equally | pieces, bits |
| **equivalent fractions** | G3 | Fractions with the same value, different numbers. | ___ is equivalent to ___. | <span dir="rtl" lang="ar">كسور متكافئة</span> | kusur mutakafi'a | equivalent, fraction family | the same fraction |
| **improper fraction** | G3 | The numerator is the same as or greater than the denominator. | ___ is an improper fraction because the numerator is the same as or greater than the denominator. | <span dir="rtl" lang="ar">كسر غير فعلي</span> | kasr ghayr fi'li |  | top-heavy |
| **mixed number** | G3 | Wholes and a fraction, like 1 3/4. | ___ is ___ wholes and ___. | <span dir="rtl" lang="ar">عدد كسري</span> | 'adad kasri | whole number part, fraction part |  |
| **non-unit fraction** | G3 | A fraction with a numerator more than 1. | ___ is a non-unit fraction. | <span dir="rtl" lang="ar">كسر غير الوحدة</span> | kasr ghayr al-wahda (check) |  |  |
| **numerator** | G3 | The top number: how many parts. | The numerator is ___. It shows ___ parts. | <span dir="rtl" lang="ar">البسط</span> | al-bast |  |  |
| **unit fraction** | G3 | A fraction with 1 as the numerator. | ___ is a unit fraction. | <span dir="rtl" lang="ar">كسر الوحدة</span> | kasr al-wahda |  |  |
| **whole number** | G3 | 0, 1, 2, 3 and so on, no fraction. | ___ is a whole number. | <span dir="rtl" lang="ar">عدد كلي</span> | 'adad kulli |  |  |
| **integer** | G5 | A whole number, or a whole number below 0. | ___ is an integer. | <span dir="rtl" lang="ar">عدد صحيح</span> | 'adad sahih |  |  |
| **simplify** | G5 | Divide the numerator and denominator by the same number. | ___ simplified is ___. | <span dir="rtl" lang="ar">تبسيط</span> | tabsit |  | reduce, cancel |

## Decimals and percents

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **decimal** | G4 | A number with a decimal point. | ___ is ___ ones and ___ tenths. | <span dir="rtl" lang="ar">عدد عشري</span> | 'adad 'ushri |  |  |
| **decimal point** | G5 | Separates the ones from the tenths. | The decimal point is between the ones and the tenths. | <span dir="rtl" lang="ar">الفاصلة العشرية</span> | al-fasila al-'ushriyya |  | dot |
| **hundredth** | G5 | One of 100 equal parts of 1 whole: 0.01. | ___ is ___ hundredths. | <span dir="rtl" lang="ar">جزء من مئة</span> | juz' min mi'a | hundredths |  |
| **percent** | G5 | Out of 100 (%). | ___ % is ___ out of 100. | <span dir="rtl" lang="ar">نسبة مئوية</span> | nisba mi'awiyya |  | per cent |
| **tenth** | G5 | One of 10 equal parts of 1 whole: 0.1. | ___ is ___ tenths. | <span dir="rtl" lang="ar">جزء من عشرة</span> | juz' min 'ashara | tenths |  |
| **thousandth** | G5 | One of 1,000 equal parts of 1 whole: 0.001. | ___ is ___ thousandths. | <span dir="rtl" lang="ar">جزء من ألف</span> | juz' min alf | thousandths |  |

## Measurement

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **height** | K | How tall something is. | The height is ___. | <span dir="rtl" lang="ar">الارتفاع</span> | al-irtifa' | tall, taller |  |
| **length** | K | How long something is. | The length is ___. | <span dir="rtl" lang="ar">الطول</span> | at-tul | long, longer, shorter | size |
| **measure** | K | Find how long, heavy or full. Start at 0. | It measures ___. | <span dir="rtl" lang="ar">قياس</span> | qiyas |  |  |
| **ruler** | G1 | A tool to measure length. Start at 0. | The ruler shows ___. | <span dir="rtl" lang="ar">مسطرة</span> | mistara |  |  |
| **unit** | G1 | What we measure with. | The unit is ___. | <span dir="rtl" lang="ar">وحدة</span> | wahda |  |  |
| **capacity** | G2 | How much a container can hold. | The capacity is ___. | <span dir="rtl" lang="ar">السعة</span> | as-si'a |  |  |
| **centimeter** | G2 | A small unit of length. | It is ___ cm. | <span dir="rtl" lang="ar">سنتيمتر</span> | santimitr |  |  |
| **distance** | G2 | How far it is. | The distance is ___. | <span dir="rtl" lang="ar">المسافة</span> | al-masafa |  |  |
| **kilogram** | G2 | A unit of mass: 1 kg = 1,000 g. | It is ___ kg. | <span dir="rtl" lang="ar">كيلوغرام</span> | kilughram |  |  |
| **liter** | G2 | A unit of liquid volume: 1 L = 1,000 mL. | It holds ___ L. | <span dir="rtl" lang="ar">لتر</span> | litr |  |  |
| **mass** | G2 | How heavy something is. | The mass is ___. | <span dir="rtl" lang="ar">الكتلة</span> | al-kutla | heavy, heavier, lighter | weight |
| **meter** | G2 | A unit of length: 1 m = 100 cm. | It is ___ meters. | <span dir="rtl" lang="ar">متر</span> | mitr |  |  |
| **width** | G2 | How wide something is. | The width is ___. | <span dir="rtl" lang="ar">العرض</span> | al-'ard |  |  |
| **area** | G3 | The space inside a shape, in squares. | The area is ___ square units. | <span dir="rtl" lang="ar">المساحة</span> | al-misaha |  | the inside |
| **convert** | G3 | Change to another unit, same amount. | ___ is the same as ___. | <span dir="rtl" lang="ar">تحويل</span> | tahwil |  | change it |
| **liquid volume** | G3 | How much liquid is in a container. | The liquid volume is ___. | <span dir="rtl" lang="ar">حجم السائل</span> | hajm as-sa'il (check) |  |  |
| **perimeter** | G3 | The distance all the way around. | The perimeter is ___ + ___ + ___ + ___ = ___. | <span dir="rtl" lang="ar">المحيط</span> | al-muhit |  | the outside |
| **temperature** | G3 | How hot or cold it is. | The temperature is ___ degrees. | <span dir="rtl" lang="ar">درجة الحرارة</span> | darajat al-harara |  |  |
| **volume** | G5 | The space a solid takes up, in cubes. | The volume is ___ cubic units. | <span dir="rtl" lang="ar">الحجم</span> | al-hajm |  |  |

## Time

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **clock** | G1 | It shows the time. | The clock shows ___. | <span dir="rtl" lang="ar">ساعة</span> | sa'a |  |  |
| **half past** | G1 | 30 minutes after the hour. | It is half past ___. | <span dir="rtl" lang="ar">والنصف</span> | wan-nisf |  |  |
| **hour** | G1 | 60 minutes. | It takes ___ hours. | <span dir="rtl" lang="ar">ساعة</span> | sa'a |  |  |
| **hour hand** | G1 | The short hand on a clock. | The hour hand points to ___. | <span dir="rtl" lang="ar">عقرب الساعات</span> | 'aqrab as-sa'at |  | little hand |
| **minute** | G1 | 60 seconds. | It takes ___ minutes. | <span dir="rtl" lang="ar">دقيقة</span> | daqiqa |  |  |
| **minute hand** | G1 | The long hand on a clock. | The minute hand points to ___. | <span dir="rtl" lang="ar">عقرب الدقائق</span> | 'aqrab ad-daqa'iq |  | big hand |
| **o'clock** | G1 | The minute hand points to 12. | It is ___ o'clock. | <span dir="rtl" lang="ar">تمامًا</span> | tamaman (check) |  |  |
| **a.m.** | G2 | Before 12 noon. | ___ a.m. is in the morning. | <span dir="rtl" lang="ar">صباحًا</span> | sabahan |  | morning time |
| **p.m.** | G2 | After 12 noon. | ___ p.m. is after noon. | <span dir="rtl" lang="ar">مساءً</span> | masa'an |  |  |
| **quarter past** | G2 | 15 minutes after the hour. | It is quarter past ___. | <span dir="rtl" lang="ar">والربع</span> | war-rub' |  |  |
| **quarter to** | G2 | 15 minutes before the hour. | It is quarter to ___. | <span dir="rtl" lang="ar">إلا ربعًا</span> | illa rub'an |  |  |
| **elapsed time** | G3 | How long from the start to the end. | From ___ to ___ is ___ minutes. | <span dir="rtl" lang="ar">الزمن المنقضي</span> | az-zaman al-munqadi (check) | how long | time taken |
| **second** | G3 | A very short time. 60 make 1 minute. | It takes ___ seconds. | <span dir="rtl" lang="ar">ثانية</span> | thaniya |  |  |

## Money

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **coin** | K | A round piece of money. | The coin is worth ___ dirhams. | <span dir="rtl" lang="ar">قطعة نقدية</span> | qit'a naqdiyya |  |  |
| **dirhams** | K | Small units of Qatar money (dh). 100 dirhams = QR 1. | ___ dirhams + ___ dirhams = ___ dirhams. | <span dir="rtl" lang="ar">درهم</span> | dirham | dirham, dh | cents, cent, ¢ |
| **money** | K | Coins and notes we pay with. | I have ___ in all. | <span dir="rtl" lang="ar">نقود</span> | nuqud |  |  |
| **change** | G2 | Money you get back. | My change is ___ − ___ = ___. | <span dir="rtl" lang="ar">الباقي</span> | al-baqi |  |  |
| **cost** | G2 | What you pay. | It costs ___. | <span dir="rtl" lang="ar">التكلفة</span> | at-taklifa | price |  |
| **note** | G2 | Paper money. | The note is worth ___. | <span dir="rtl" lang="ar">ورقة نقدية</span> | waraqa naqdiyya | bill |  |
| **riyals** | G2 | Qatar money (QR). QR 1 = 100 dirhams. | It costs QR ___. | <span dir="rtl" lang="ar">ريال</span> | riyal | riyal, QR | dollars, dollar, $ |

## Geometry

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **circle** | PK | A round 2D shape with no corners. | It is a circle. | <span dir="rtl" lang="ar">دائرة</span> | da'ira |  |  |
| **corner** | PK | Where 2 sides meet (PK to G1). | It has ___ corners. | <span dir="rtl" lang="ar">ركن</span> | rukn (check) |  |  |
| **rectangle** | PK | 4 sides and 4 right angles. | It is a rectangle. | <span dir="rtl" lang="ar">مستطيل</span> | mustatil |  |  |
| **shape** | PK | The outline of a thing: circle, square. | It is a ___. | <span dir="rtl" lang="ar">شكل</span> | shakl |  |  |
| **side** | PK | A straight edge of a 2D shape. | It has ___ sides. | <span dir="rtl" lang="ar">ضلع</span> | dil' | straight side |  |
| **square** | PK | 4 equal sides and 4 right angles. | It is a square: 4 equal sides. | <span dir="rtl" lang="ar">مربع</span> | murabba' |  |  |
| **triangle** | PK | A 2D shape with 3 sides. | It is a triangle: 3 sides. | <span dir="rtl" lang="ar">مثلث</span> | muthallath |  |  |
| **cone** | K | A 3D shape with a circle face and a point. | It is a cone. | <span dir="rtl" lang="ar">مخروط</span> | makhrut |  |  |
| **cube** | K | A 3D shape with 6 square faces. | It is a cube: 6 faces. | <span dir="rtl" lang="ar">مكعب</span> | muka''ab |  |  |
| **cylinder** | K | A 3D shape with 2 circle faces. | It is a cylinder. | <span dir="rtl" lang="ar">أسطوانة</span> | ustuwana |  |  |
| **sphere** | K | A round 3D shape, like a ball. | It is a sphere. | <span dir="rtl" lang="ar">كرة</span> | kura |  | ball |
| **2D shape** | G1 | A flat shape. | A ___ is a 2D shape with ___ sides. | <span dir="rtl" lang="ar">شكل ثنائي الأبعاد</span> | shakl thuna'i al-ab'ad | 2d shape, flat shape |  |
| **3D shape** | G1 | A solid shape. | A ___ is a 3D shape with ___ faces. | <span dir="rtl" lang="ar">شكل ثلاثي الأبعاد</span> | shakl thulathi al-ab'ad | 3d shape, solid shape, solid |  |
| **curved surface** | G1 | A round surface, not flat. | A ___ has a curved surface. | <span dir="rtl" lang="ar">سطح منحن</span> | sath munhani | curved |  |
| **edge** | G1 | Where 2 faces meet. | It has ___ edges. | <span dir="rtl" lang="ar">حرف</span> | harf |  |  |
| **face** | G1 | A flat surface of a 3D shape. | It has ___ faces. | <span dir="rtl" lang="ar">وجه</span> | wajh |  |  |
| **flat** | G1 | Not curved. | The face is flat. | <span dir="rtl" lang="ar">مسطح</span> | musattah |  |  |
| **hexagon** | G1 | A 2D shape with 6 sides. | It is a hexagon: 6 sides. | <span dir="rtl" lang="ar">شكل سداسي</span> | shakl sudasi (check) |  |  |
| **horizontal** | G1 | Straight across. | The line is horizontal. | <span dir="rtl" lang="ar">أفقي</span> | ufuqi |  |  |
| **line of symmetry** | G1 | A fold line where the halves match. | The line of symmetry cuts it into 2 matching halves. | <span dir="rtl" lang="ar">محور التماثل</span> | mihwar at-tamathul |  | mirror line |
| **pentagon** | G1 | A 2D shape with 5 sides. | It is a pentagon: 5 sides. | <span dir="rtl" lang="ar">شكل خماسي</span> | shakl khumasi (check) |  |  |
| **pyramid** | G1 | A 3D shape with triangle faces meeting at a point. | It is a pyramid. | <span dir="rtl" lang="ar">هرم</span> | haram |  |  |
| **sort** | G1 | Put things into groups by a rule. | I sort by ___. | <span dir="rtl" lang="ar">تصنيف</span> | tasnif | group |  |
| **straight** | G1 | No bends, not curved. | The side is straight. | <span dir="rtl" lang="ar">مستقيم</span> | mustaqim |  |  |
| **symmetrical** | G1 | The same on both sides of a line. | It is symmetrical because ___. | <span dir="rtl" lang="ar">متماثل</span> | mutamathil |  |  |
| **vertex** | G1 | A corner point where sides or edges meet. | It has ___ vertices. | <span dir="rtl" lang="ar">رأس</span> | ra's | vertices | point |
| **vertical** | G1 | Straight up and down. | The line is vertical. | <span dir="rtl" lang="ar">رأسي</span> | ra'si |  |  |
| **angle** | G2 | The turn between two lines. | The angle is ___ degrees. | <span dir="rtl" lang="ar">زاوية</span> | zawiya |  |  |
| **polygon** | G2 | A closed 2D shape with straight sides. | A ___ is a polygon. | <span dir="rtl" lang="ar">مضلع</span> | mudalla' |  |  |
| **quadrilateral** | G2 | A 2D shape with 4 sides. | A ___ is a quadrilateral. | <span dir="rtl" lang="ar">شكل رباعي</span> | shakl ruba'i |  |  |
| **rectangular prism** | G2 | A 3D shape with 6 rectangle faces. | It is a rectangular prism. | <span dir="rtl" lang="ar">متوازي مستطيلات</span> | mutawazi mustatilat | cuboid | box |
| **right angle** | G2 | A square corner: 90°. | It is a right angle. | <span dir="rtl" lang="ar">زاوية قائمة</span> | zawiya qa'ima |  |  |
| **rhombus** | G3 | 4 equal sides; angles may not be right angles. | It is a rhombus. | <span dir="rtl" lang="ar">معين</span> | mu'ayyan |  | diamond |
| **acute angle** | G4 | Less than a right angle. | ___ is acute because it is less than 90°. | <span dir="rtl" lang="ar">زاوية حادة</span> | zawiya hadda | acute |  |
| **obtuse angle** | G4 | Between 90° and 180°. | ___ is obtuse because it is more than 90°. | <span dir="rtl" lang="ar">زاوية منفرجة</span> | zawiya munfarija | obtuse |  |
| **parallel** | G4 | Lines that never meet. | ___ and ___ are parallel. | <span dir="rtl" lang="ar">متوازيان</span> | mutawaziyan |  |  |
| **perpendicular** | G4 | Lines that meet at a right angle. | ___ and ___ are perpendicular. | <span dir="rtl" lang="ar">متعامدان</span> | muta'amidan |  |  |

## Data

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **least** | K | The smallest number. | ___ has the least. | <span dir="rtl" lang="ar">الأقل</span> | al-aqall |  |  |
| **most** | K | The greatest number. | ___ has the most. | <span dir="rtl" lang="ar">الأكثر</span> | al-akthar |  |  |
| **data** | G1 | The numbers or facts we collect. | The data shows ___. | <span dir="rtl" lang="ar">البيانات</span> | al-bayanat |  | information |
| **picture graph** | G1 | A graph that uses pictures. | Each picture stands for ___. | <span dir="rtl" lang="ar">التمثيل بالصور</span> | at-tamthil bis-suwar (check) |  | pictogram |
| **table** | G1 | Rows and columns of data. | The table shows ___. | <span dir="rtl" lang="ar">جدول</span> | jadwal |  |  |
| **tally chart** | G1 | Marks in groups of 5 to count. | ___ has ___ tally marks. | <span dir="rtl" lang="ar">جدول الإشارات</span> | jadwal al-isharat (check) | tally |  |
| **bar graph** | G2 | A graph that uses bars. | The ___ bar shows ___. | <span dir="rtl" lang="ar">التمثيل بالأعمدة</span> | at-tamthil bil-a'mida |  | bar chart |
| **key** | G2 | Tells what one picture is worth. | The key shows 1 picture = ___. | <span dir="rtl" lang="ar">مفتاح</span> | miftah |  |  |
| **line plot** | G2 | Xs above a number line. | ___ Xs are above ___. | <span dir="rtl" lang="ar">التمثيل بالنقاط</span> | at-tamthil bin-niqat (check) |  | dot plot |
| **scale** | G3 | The numbers along the side of a graph. | The scale counts in ___s. | <span dir="rtl" lang="ar">مقياس الرسم</span> | miqyas ar-rasm (check) |  |  |

## Position and direction

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **above** | PK | Higher than. | The ___ is above the ___. | <span dir="rtl" lang="ar">فوق</span> | fawq | on top of |  |
| **behind** | PK | At the back of. | The ___ is behind the ___. | <span dir="rtl" lang="ar">خلف</span> | khalf |  |  |
| **below** | PK | Lower than. | The ___ is below the ___. | <span dir="rtl" lang="ar">تحت</span> | taht | under |  |
| **in front of** | PK | Ahead of, facing you. | The ___ is in front of the ___. | <span dir="rtl" lang="ar">أمام</span> | amam |  |  |
| **inside** | PK | In it. | The ___ is inside the ___. | <span dir="rtl" lang="ar">داخل</span> | dakhil | in |  |
| **next to** | PK | Right beside. | The ___ is next to the ___. | <span dir="rtl" lang="ar">بجانب</span> | bi-janib |  | near |
| **to the left** | K | The side of your left hand. | Turn to the left. | <span dir="rtl" lang="ar">يسار</span> | yasar | left side, turn left |  |
| **to the right** | K | The side of your right hand. | Turn to the right. | <span dir="rtl" lang="ar">يمين</span> | yamin | right side, turn right |  |
| **turn** | G1 | Move around a point. | Make a ___ turn. | <span dir="rtl" lang="ar">دوران</span> | dawaran | quarter turn, half turn, full turn |  |
| **clockwise** | G2 | The way clock hands move. | Turn ___ clockwise. | <span dir="rtl" lang="ar">مع عقارب الساعة</span> | ma'a 'aqarib as-sa'a |  |  |
| **counterclockwise** | G2 | The other way to clock hands. | Turn ___ counterclockwise. | <span dir="rtl" lang="ar">عكس عقارب الساعة</span> | 'aks 'aqarib as-sa'a |  | anticlockwise |
| **axis** | G5 | A number line on the grid: x across, y up. | The ___-axis goes ___. | <span dir="rtl" lang="ar">محور</span> | mihwar | axes, x-axis, y-axis |  |
| **coordinates** | G5 | A pair of numbers (x, y) for a point. | The coordinates are (___, ___). | <span dir="rtl" lang="ar">الإحداثيات</span> | al-ihdathiyyat |  |  |
| **ordered pair** | G5 | (x, y): x first, then y. | The ordered pair is (___, ___). | <span dir="rtl" lang="ar">زوج مرتب</span> | zawj murattab |  |  |
| **origin** | G5 | (0, 0), where the axes meet. | Start at the origin. | <span dir="rtl" lang="ar">نقطة الأصل</span> | nuqtat al-asl |  |  |
| **plot** | G5 | Mark a point: across x, then up y. | I plot (___, ___): across ___, up ___. | <span dir="rtl" lang="ar">تعيين نقطة</span> | ta'yin nuqta (check) |  |  |

## Algebra and patterns

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **pattern** | G1 | Numbers or shapes that follow a rule. | The pattern is ___, ___, ___. | <span dir="rtl" lang="ar">نمط</span> | namat | growing pattern |  |
| **rule** | G1 | What we do each time. | The rule is ___. | <span dir="rtl" lang="ar">قاعدة</span> | qa'ida | function |  |
| **term** | G4 | One number in a pattern. | The ___th term is ___. | <span dir="rtl" lang="ar">حد</span> | hadd | corresponding terms |  |
| **unknown** | G4 | The number we need to find. | The unknown is ___. | <span dir="rtl" lang="ar">المجهول</span> | al-majhul | missing number |  |
| **expression** | G5 | Numbers and signs with no =. | The expression ___ equals ___. | <span dir="rtl" lang="ar">عبارة عددية</span> | 'ibara 'adadiyya |  |  |
| **input** | G5 | The number that goes in. | The input is ___. | <span dir="rtl" lang="ar">المدخلة</span> | al-mudkhala (check) |  |  |
| **order of operations** | G5 | Parentheses, then × and ÷, then + and −. | First ___, then ___. | <span dir="rtl" lang="ar">ترتيب العمليات</span> | tartib al-'amaliyyat | priority |  |
| **output** | G5 | The number that comes out. | The output is ___. | <span dir="rtl" lang="ar">المخرجة</span> | al-mukhraja (check) |  |  |
| **parentheses** | G5 | ( ): do this part first. | Do (___) first. | <span dir="rtl" lang="ar">الأقواس</span> | al-aqwas | brackets, braces |  |

## Problem solving

| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |
|---|---|---|---|---|---|---|---|
| **check** | G1 | Do it another way to see it is right. | I check with ___. | <span dir="rtl" lang="ar">تحقق</span> | tahaqquq |  |  |
| **strategy** | G1 | A way to solve it. | My strategy is ___. | <span dir="rtl" lang="ar">استراتيجية</span> | istiratijiyya |  |  |
| **efficient** | G2 | Quick and correct, with few steps. | The efficient way is ___ because ___. | <span dir="rtl" lang="ar">فعال</span> | fa''al (check) |  |  |
| **step** | G2 | One part of the working. | Step 1: ___. Step 2: ___. | <span dir="rtl" lang="ar">خطوة</span> | khutwa |  |  |
| **two-step** | G2 | Needs two calculations, one after the other. | First ___. Then ___. | <span dir="rtl" lang="ar">خطوتان</span> | khutwatan (check) | two steps, multi-step, first, then, one step at a time |  |

## Arabic words to confirm

These are the words I am least sure are the usual Qatari classroom word. Please confirm or give the word you use.

| Term | Arabic | Say it |
|---|---|---|
| same | <span dir="rtl" lang="ar">نفس العدد</span> | nafs al-'adad |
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
| place value chart | <span dir="rtl" lang="ar">جدول المنازل</span> | jadwal al-manazil |
| partition | <span dir="rtl" lang="ar">تجزئة</span> | tajzi'a |
| exchange | <span dir="rtl" lang="ar">إعادة التجميع</span> | i'adat at-tajmi' |
| placeholder | <span dir="rtl" lang="ar">صفر</span> | sifr |
| number bond | <span dir="rtl" lang="ar">رابطة عددية</span> | rabita 'adadiyya |
| part-whole model | <span dir="rtl" lang="ar">نموذج الجزء والكل</span> | namudhaj al-juz' wal-kull |
| fact family | <span dir="rtl" lang="ar">عائلة الحقائق</span> | 'a'ilat al-haqa'iq |
| column method | <span dir="rtl" lang="ar">الطريقة العمودية</span> | at-tariqa al-'amudiyya |
| bar model | <span dir="rtl" lang="ar">نموذج الأشرطة</span> | namudhaj al-ashrita |
| cross a ten | <span dir="rtl" lang="ar">تجاوز العشرة</span> | tajawuz al-'ashara |
| efficient | <span dir="rtl" lang="ar">فعال</span> | fa''al |
| two-step | <span dir="rtl" lang="ar">خطوتان</span> | khutwatan |
| multiplication chart | <span dir="rtl" lang="ar">لوحة الضرب</span> | lawhat ad-darb |
| factor pair | <span dir="rtl" lang="ar">زوج من العوامل</span> | zawj min al-'awamil |
| short division | <span dir="rtl" lang="ar">القسمة المختصرة</span> | al-qisma al-mukhtasara |
| partial product | <span dir="rtl" lang="ar">ناتج جزئي</span> | natij juz'i |
| times as many | <span dir="rtl" lang="ar">أمثال</span> | amthal |
| non-unit fraction | <span dir="rtl" lang="ar">كسر غير الوحدة</span> | kasr ghayr al-wahda |
| liquid volume | <span dir="rtl" lang="ar">حجم السائل</span> | hajm as-sa'il |
| o'clock | <span dir="rtl" lang="ar">تمامًا</span> | tamaman |
| elapsed time | <span dir="rtl" lang="ar">الزمن المنقضي</span> | az-zaman al-munqadi |
| corner | <span dir="rtl" lang="ar">ركن</span> | rukn |
| pentagon | <span dir="rtl" lang="ar">شكل خماسي</span> | shakl khumasi |
| hexagon | <span dir="rtl" lang="ar">شكل سداسي</span> | shakl sudasi |
| tally chart | <span dir="rtl" lang="ar">جدول الإشارات</span> | jadwal al-isharat |
| picture graph | <span dir="rtl" lang="ar">التمثيل بالصور</span> | at-tamthil bis-suwar |
| line plot | <span dir="rtl" lang="ar">التمثيل بالنقاط</span> | at-tamthil bin-niqat |
| scale | <span dir="rtl" lang="ar">مقياس الرسم</span> | miqyas ar-rasm |
| plot | <span dir="rtl" lang="ar">تعيين نقطة</span> | ta'yin nuqta |
| input | <span dir="rtl" lang="ar">المدخلة</span> | al-mudkhala |
| output | <span dir="rtl" lang="ar">المخرجة</span> | al-mukhraja |
