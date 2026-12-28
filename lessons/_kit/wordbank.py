"""Math word bank: one English term per idea, the same kid definition in every grade, sentence frames,
and the Arabic school word with an English-letter transliteration (key words only, never sentences).

Teacher's rule (Tim): "use standard language across grades: simple, ELL and SPED friendly but still accurate",
one word bank and sentence frames used in teacher notes and slides; Arabic key words on student sheets, slides and
teacher wording where appropriate; "with the arabic have english letter equivalent for those who cannot read arabic
script, only use for key words not sentences".

    from wordbank import ar, translit, entry, frames, standard, unknown_terms
    ar("number line")        -> "خط الأعداد"
    translit("Fractions")    -> "kasr"
    standard("top-heavy")    -> "improper fraction"
    frames("G2")             -> [(term, frame), ...] for every term first used in Grade 2 or before
    unknown_terms(L)         -> vocab terms in lesson L that the bank does not know
    ar("left", "the side of your left hand")  -> "يسار"   (a word with two meanings: the meaning picks the sense)
    ar("left (remaining)")   -> "الباقي";  label("left (remaining)") -> "left";  ambiguous(L) -> chips with no sense picked

Lookups are exact on the whole chip (term, "word (sense)", listed plural, explicit alias in AR_SAME or an A() row,
or a chip naming 2+ such words). English synonyms (syn/keep/avoid) never lend their term's Arabic: that is how
"left" once became الباقي in a position lesson, "forward" a counting word and "first" خطوتان.

Arabic: Modern Standard Arabic school math words as used in Gulf (Qatar) classrooms, single words without the article
where the word stands alone, no diacritics unless needed. conf="check" marks a word the teacher should confirm is the
usual Qatari classroom word (these go on the teacher's decisions page). WORDBANK.md is the readable table.
"""
import json
import re
from pathlib import Path

GRADES = ["PK", "K", "G1", "G2", "G3", "G4", "G5"]
GRADE_NAME = {"PK4": "PK", "Kindergarten": "K", "Grade 1": "G1", "Grade 2": "G2", "Grade 3": "G3", "Grade 4": "G4", "Grade 5": "G5"}

STRANDS = ["Counting", "Place value", "Add and subtract", "Multiply and divide", "Fractions", "Decimals and percents",
           "Measurement", "Time", "Money", "Geometry", "Data", "Position and direction", "Algebra and patterns",
           "Problem solving"]


def E(term, strand, grade, kid, frames, ar, tr, conf="sure", syn=(), keep=(), avoid=(), word=None, sense=None, cue=None,
      default=False, pl=()):
    """syn: other words that mean this and that we replace with the term in teacher notes and slides.
    keep: other words students still meet in problems (read them, but teach and say the term).
    avoid: words we never use for this idea (standard() still maps them, so a check can flag them).
    syn, keep and avoid are for the ENGLISH only: they never give a word its Arabic. A word gets Arabic only from its own
    entry, from AR_SAME (an explicit alias with the same Arabic) or from an A() row (an alias with its own Arabic).
    word/sense: one meaning of a word with two meanings, e.g. word="left", sense="direction" (يسار) and sense="remaining"
    (الباقي). A lesson picks the sense with the chip "left (direction)" or L["senses"] = {"left": "direction"}; otherwise
    the first sense whose cue (a regex) matches the chip's meaning, otherwise the default=True sense, otherwise no Arabic.
    pl: [(plural, arabic, translit)] when the plural has its own Arabic word ("tens": العشرات)."""
    return dict(term=term, strand=strand, grade=grade, kid=kid, frames=list(frames), ar=ar, tr=tr, conf=conf,
                syn=list(syn), keep=list(keep), avoid=list(avoid), word=word or term, sense=sense, cue=cue,
                default=default, pl=list(pl), alias_of=None)


def A(term, of, ar, tr, conf="check"):
    """An alias (a synonym or form students meet) that needs its own Arabic, e.g. "plus" (of "add") is زائد, not جمع.
    Arabic only: standard() still gives the parent term. Filled in from the parent below the bank."""
    return dict(term=term, alias_of=of, ar=ar, tr=tr, conf=conf, kid="", frames=[], syn=[], keep=[], avoid=[],
                word=term, sense=None, cue=None, default=False, pl=[])


BANK = [
    # ------------------------------------------------------------------ Counting
    E("count", "Counting", "PK", "Touch each one and say one number.", ["I count: 1, 2, 3, ___."], "عدّ", "'add"),
    E("number", "Counting", "PK", "It tells how many.", ["The number is ___."], "عدد", "'adad"),
    E("how many", "Counting", "PK", "The last number we say when we count.", ["There are ___."], "كم", "kam",
      avoid=["the amount"]),
    E("same", "Counting", "PK", "Not more, not fewer.", ["___ and ___ are the same."], "نفس العدد", "nafs al-'adad", "check",
      syn=["the same", "same amount", "same number"], sense="number", cue=r"number|how many|amount|fewer|more|equal|none left|not changed|partner|match up"),
    E("same (alike)", "Counting", "PK", "Looks just like it.", ["___ and ___ are the same."], "متشابه", "mutashabih", "check",
      word="same", sense="alike", default=True),
    E("more", "Counting", "K", "A greater number of things.", ["___ has more than ___."], "أكثر", "akthar"),
    E("fewer", "Counting", "PK", "A smaller number of things you count.", ["___ has fewer than ___."], "أقل", "aqall",
      keep=["less"]),
    E("1 more", "Counting", "PK", "The next number when we count.", ["1 more than ___ is ___."], "أكثر بواحد", "akthar bi-wahid", "check",
      avoid=["plus one", "add one more"]),
    E("1 less", "Counting", "PK", "The number just before.", ["1 less than ___ is ___."], "أقل بواحد", "aqall bi-wahid", "check"),
    E("10 more", "Counting", "K", "The number with 1 more ten.", ["10 more than ___ is ___."], "أكثر بعشرة", "akthar bi-'ashara", "check"),
    E("10 less", "Counting", "K", "The number with 1 less ten.", ["10 less than ___ is ___."], "أقل بعشرة", "aqall bi-'ashara", "check",
      syn=["ten fewer", "10 fewer"]),
    E("next", "Counting", "PK", "The number just after: 1 more.", ["The next number is ___."], "التالي", "at-tali", syn=["comes next"]),
    E("now", "Counting", "PK", "How many there are after the change.", ["Now there are ___."], "الآن", "al-an"),
    E("one hundred", "Place value", "G1", "100: ten tens. 101 is one hundred one.", ["one hundred ___ is 1___."], "مئة", "mi'a",
      keep=["one hundred ___"]),
    E("before", "Counting", "PK", "The number just before: 1 less.", ["___ comes before ___."], "قبل", "qabl", avoid=["behind"]),
    E("after", "Counting", "PK", "The number just after: 1 more.", ["___ comes after ___."], "بعد", "ba'd", avoid=["in front of"]),
    E("between", "Counting", "K", "In the middle of two numbers.", ["___ is between ___ and ___."], "بين", "bayn", syn=["in between"]),
    E("count on", "Counting", "G1", "Start at a number and say 1 more each time.", ["I start at ___. I count on: ___, ___, ___."], "العدّ التصاعدي", "al-'add at-tasa'udi", "check",
      syn=["count forward"], avoid=["count up"]),
    E("count back", "Counting", "G1", "Start at a number and say 1 less each time.", ["I start at ___. I count back: ___, ___, ___."], "العدّ التنازلي", "al-'add at-tanazuli", "check",
      syn=["count backward"], avoid=["count down"]),
    E("skip count", "Counting", "G1", "Count on by the same number each time.", ["I skip count in ___s: ___, ___, ___."], "العدّ القفزي", "al-'add al-qafzi", "check",
      keep=["count in 2s", "count in 3s", "count in 5s", "count in 10s"], avoid=["jump count"]),
    E("subitize", "Counting", "PK", "See how many without counting.", ["I see ___ without counting."], "إدراك العدد", "idrak al-'adad", "check",
      syn=["without counting"], keep=["subitise"]),
    E("order", "Counting", "K", "Put numbers from smallest to greatest.", ["In order: ___, ___, ___."], "ترتيب", "tartib", syn=["in order"]),
    E("greatest", "Counting", "K", "The one that is the most.", ["___ is the greatest."], "الأكبر", "al-akbar", syn=["biggest", "largest"]),
    E("smallest", "Counting", "K", "The one that is the least.", ["___ is the smallest."], "الأصغر", "al-asghar", syn=["least"]),
    E("number track", "Counting", "K", "Boxes with one number in each.", ["The missing number is ___."], "شريط الأعداد", "sharit al-a'dad", "check"),
    E("number line", "Counting", "K", "Numbers at points on a line, in order.", ["___ is on the number line between ___ and ___."], "خط الأعداد", "khatt al-a'dad"),
    E("mark", "Counting", "K", "A small line for one number.", ["The mark shows ___."], "علامة", "'alama", syn=["tick", "tick mark"]),
    E("interval", "Counting", "G1", "The gap between two marks.", ["Each interval is worth ___."], "فترة", "fatra", "check",
      syn=["equal intervals", "equal divisions", "gap"]),
    E("halfway", "Counting", "K", "The middle of two numbers.", ["Halfway between ___ and ___ is ___."], "المنتصف", "al-muntasaf",
      syn=["midpoint", "the middle"]),
    E("hundred square", "Counting", "K", "A grid of the numbers 1 to 100.", ["___ is under ___ on the hundred square."], "لوحة المئة", "lawhat al-mi'a", "check",
      avoid=["hundred chart", "number grid", "100 chart"]),
    E("120 chart", "Counting", "G1", "The numbers 1 to 120 in rows of 10.", ["___ is 10 more than ___."], "لوحة 120", "lawhat 120", "check"),
    E("five frame", "Counting", "PK", "A frame with 5 boxes in a row.", ["___ in the five frame. ___ more make 5."], "إطار الخمسة", "itar al-khamsa", "check"),
    E("ten frame", "Counting", "K", "A frame with 10 boxes, 2 rows of 5.", ["___ in the ten frame. ___ more make 10."], "إطار العشرة", "itar al-'ashara", "check"),
    E("estimate", "Counting", "K", "A close answer, not exact.", ["I estimate about ___."], "تقدير", "taqdir", keep=["about"], avoid=["guess"]),
    E("even", "Counting", "G2", "Makes pairs with none left over.", ["___ is even because ___."], "زوجي", "zawji"),
    E("odd", "Counting", "G2", "Makes pairs with 1 left over.", ["___ is odd because ___."], "فردي", "fardi"),
    # ------------------------------------------------------------------ Place value
    E("numeral", "Place value", "K", "A number written with digits: 114.", ["The numeral is ___."], "العدد بالأرقام", "al-'adad bil-arqam", "check"),
    E("digit", "Place value", "G1", "One of the symbols 0 to 9.", ["The digit ___ is in the ___ place."], "رقم", "raqm", avoid=["figure"]),
    E("ones", "Place value", "K", "Single things, not in a group of 10.", ["There are ___ ones."], "الآحاد", "al-ahad", avoid=["units", "unit"]),
    E("ten", "Place value", "K", "10 ones together.", ["___ tens is ___."], "عشرة", "'ashara", syn=["tens", "group of 10", "groups of 10"], avoid=["a stick"],
      pl=[("tens", "العشرات", "al-'asharat")]),
    E("hundred", "Place value", "G1", "10 tens together.", ["___ hundreds is ___."], "مئة", "mi'a", syn=["hundreds"],
      pl=[("hundreds", "المئات", "al-mi'at")]),
    E("thousand", "Place value", "G3", "10 hundreds together.", ["___ thousands is ___."], "ألف", "alf", syn=["thousands"],
      pl=[("thousands", "الآلاف", "al-alaf")]),
    E("place", "Place value", "G1", "Where a digit is in a number.", ["The ___ is in the ___ place."], "منزلة", "manzila", avoid=["column"],
      sense="value", default=True),
    E("place (position)", "Position and direction", "PK", "Where something goes.", ["It goes in this place."], "مكان", "makan", "check",
      word="place", sense="position", cue=r"where it goes|spot|seat"),
    E("value", "Place value", "G2", "What a digit is worth.", ["The value of the ___ is ___."], "قيمة", "qima"),
    E("place value", "Place value", "G3", "A digit's place tells its value.", ["In ___, the ___ has a value of ___."], "القيمة المنزلية", "al-qima al-manziliyya"),
    E("place value chart", "Place value", "G2", "A chart with a column for each place.", ["___ goes in the ___ column."], "جدول المنازل", "jadwal al-manazil", "check"),
    E("represent", "Place value", "G1", "Stands for, is worth.", ["The ___ represents ___."], "يمثل", "yumaththil", syn=["represents", "stands for"]),
    E("partition", "Place value", "G1", "Split a number into parts.", ["___ = ___ + ___."], "تجزئة", "tajzi'a", "check",
      syn=["split", "break apart", "decompose"]),
    E("exchange", "Place value", "G1", "Swap 10 of one place for 1 of the next.", ["I exchange 10 ___ for 1 ___."], "إعادة التجميع", "i'adat at-tajmi'", "check",
      keep=["regroup"], avoid=["carry", "borrow"]),
    E("placeholder", "Place value", "G3", "A 0 that keeps a place when it is empty.", ["The 0 is a placeholder in the ___ place."], "صفر", "sifr", "check",
      syn=["place holder", "placeholder zero"]),
    E("round", "Place value", "G3", "Change to the nearest ten, hundred, or other.", ["___ rounded to the nearest ___ is ___."], "تقريب", "taqrib",
      syn=["nearest", "round to the nearest"], avoid=["round off"], sense="number", default=True),
    E("round (shape)", "Geometry", "PK", "Curved all the way, like a ball.", ["The ___ is round."], "دائري", "da'iri", "check",
      word="round", sense="shape", cue=r"curved|ball|circle|roll|shape"),
    E("compare", "Place value", "G1", "Find which is greater or less.", ["___ is greater than ___."], "مقارنة", "muqarana"),
    E("greater than", "Place value", "K", "More than (>).", ["___ > ___. ___ is greater than ___."], "أكبر من", "akbar min",
      syn=["more than", ">"], avoid=["bigger than"]),
    E("less than", "Place value", "K", "Not as much as (<).", ["___ < ___. ___ is less than ___."], "أصغر من", "asghar min",
      syn=["<"], avoid=["smaller than"]),
    E("equal to", "Place value", "K", "The same value (=).", ["___ = ___. ___ is equal to ___."], "يساوي", "yusawi",
      syn=["is equal to", "equals", "=", "equal"]),
    E("multiple of 10", "Place value", "K", "A number in the 10 times table: 10, 20, 30.", ["___ is a multiple of 10."], "مضاعف العشرة", "muda'af al-'ashara",
      syn=["multiple of 100", "multiple of 1,000", "next ten", "next 10"]),
    E("symbol", "Place value", "G3", "A sign or letter that stands for something.", ["The symbol ___ stands for ___."], "رمز", "ramz"),
    E("Roman numerals", "Place value", "G3", "Letters that stand for numbers: I, V, X.", ["___ in Roman numerals is ___."], "الأرقام الرومانية", "al-arqam ar-rumaniyya",
      syn=["roman numeral"]),
    # ------------------------------------------------------------------ Add and subtract
    E("add", "Add and subtract", "K", "Put together to find the total.", ["___ + ___ = ___.", "I add ___ and ___."], "جمع", "jam'",
      syn=["plus", "+", "join"], keep=["put together"]),
    E("total", "Add and subtract", "PK", "The answer when we add.", ["The total is ___."], "المجموع", "al-majmu'",
      syn=["sum", "in total", "in all"], keep=["altogether", "all together"]),
    E("subtract", "Add and subtract", "K", "Take a part away.", ["___ − ___ = ___.", "I subtract ___ from ___."], "طرح", "tarh",
      syn=["minus", "−", "take away"], avoid=["less"]),
    E("left (remaining)", "Add and subtract", "G2", "What is still there after we take away.", ["There are ___ left."], "الباقي", "al-baqi",
      syn=["remaining", "left over", "spare"], word="left", sense="remaining",
      cue=r"still|stay|remain|over|take|subtract|spare|did not|rest|partner|not enough"),
    E("difference", "Add and subtract", "G3", "How many more or fewer one is.", ["The difference between ___ and ___ is ___."], "الفرق", "al-farq",
      keep=["how many more", "how many fewer"]),
    E("part", "Add and subtract", "K", "Some of the whole.", ["___ and ___ are the parts."], "جزء", "juz'", syn=["the other part"], avoid=["piece", "bit"]),
    E("whole", "Add and subtract", "K", "All of it, every part together.", ["The whole is ___."], "الكل", "al-kull"),
    E("number bond", "Add and subtract", "K", "A whole and its two parts.", ["___ and ___ make ___."], "رابطة عددية", "rabita 'adadiyya", "check",
      syn=["bond", "bond to 10", "bond to 100", "number bond to 10", "make 10", "make a ten", "complement"], avoid=["number pair"]),
    E("part-whole model", "Add and subtract", "K", "A picture of the whole and its parts.", ["The whole is ___. The parts are ___ and ___."], "نموذج الجزء والكل", "namudhaj al-juz' wal-kull", "check"),
    E("fact family", "Add and subtract", "K", "3 numbers, 2 add facts, 2 subtract facts.", ["___ + ___ = ___, so ___ − ___ = ___."], "عائلة الحقائق", "'a'ilat al-haqa'iq", "check",
      avoid=["turnaround facts"]),
    E("column method", "Add and subtract", "G2", "Line up the places; start with the ones.", ["Ones first: ___ + ___ = ___."], "الطريقة العمودية", "at-tariqa al-'amudiyya", "check",
      syn=["line up", "ones first", "check each column"], avoid=["stack it"]),
    E("column", "Add and subtract", "G2", "A line of places going down.", ["___ is in the ___ column."], "عمود", "'amud"),
    E("row", "Multiply and divide", "G2", "A line going across.", ["There are ___ in each row."], "صف", "saff"),
    E("inverse", "Add and subtract", "G2", "The operation that undoes it.", ["___ is the inverse of ___."], "العملية العكسية", "al-'amaliyya al-'aksiyya",
      avoid=["opposite"]),
    E("equation", "Add and subtract", "G4", "A number sentence with =.", ["___ = ___."], "معادلة", "mu'adala", syn=["number sentence"]),
    E("operation", "Add and subtract", "G4", "+, −, × or ÷.", ["The operation is ___ because ___."], "عملية", "'amaliyya"),
    E("bar model", "Add and subtract", "G2", "Bars that show the whole and its parts.", ["The whole bar is ___. One part is ___."], "نموذج الأشرطة", "namudhaj al-ashrita", "check"),
    E("double", "Add and subtract", "G2", "Add the same number again: 2 times.", ["Double ___ is ___."], "ضعف", "di'f"),
    E("cross a ten", "Add and subtract", "G1", "Go past a multiple of 10.", ["I make 10, then add ___."], "تجاوز العشرة", "tajawuz al-'ashara", "check",
      syn=["across a 10", "across a ten", "bridge 10"]),
    E("mental", "Add and subtract", "G5", "Done in your head.", ["I can do ___ in my head."], "الحساب الذهني", "al-hisab adh-dhihni", syn=["mental math", "in your head"]),
    E("efficient", "Problem solving", "G2", "Quick and correct, with few steps.", ["The efficient way is ___ because ___."], "فعال", "fa''al", "check"),
    E("step", "Problem solving", "G2", "One part of the working.", ["Step 1: ___. Step 2: ___."], "خطوة", "khutwa"),
    E("strategy", "Problem solving", "G1", "A way to solve it.", ["My strategy is ___."], "استراتيجية", "istiratijiyya"),
    E("check", "Problem solving", "G1", "Do it another way to see it is right.", ["I check with ___."], "تحقق", "tahaqquq"),
    E("two-step", "Problem solving", "G2", "Needs two calculations, one after the other.", ["First ___. Then ___."], "من خطوتين", "min khutwatayn", "check",
      syn=["two steps", "multi-step", "one step at a time"]),
    E("unknown", "Algebra and patterns", "G4", "The number we need to find.", ["The unknown is ___."], "المجهول", "al-majhul", syn=["missing number"]),
    # ------------------------------------------------------------------ Multiply and divide
    E("equal groups", "Multiply and divide", "G2", "Groups with the same number in each.", ["There are ___ equal groups of ___."], "مجموعات متساوية", "majmu'at mutasawiya",
      syn=["groups of", "groups of 3"], avoid=["lots of", "sets of"]),
    E("multiply", "Multiply and divide", "G2", "Find the total of equal groups.", ["___ × ___ = ___.", "___ groups of ___ is ___."], "ضرب", "darb",
      syn=["times", "×", "multiply by 3"], avoid=["times-ing"]),
    E("product", "Multiply and divide", "G4", "The answer when we multiply.", ["The product of ___ and ___ is ___."], "ناتج الضرب", "natij ad-darb"),
    E("repeated addition", "Multiply and divide", "G2", "Add the same number again and again.", ["___ + ___ + ___ = ___ × ___."], "الجمع المتكرر", "al-jam' al-mutakarrir"),
    E("array", "Multiply and divide", "G2", "Equal rows and equal columns.", ["___ rows of ___ is ___."], "مصفوفة", "masfufa"),
    E("times table", "Multiply and divide", "G2", "The multiples of a number in order.", ["___ is in the ___ times table."], "جدول الضرب", "jadwal ad-darb",
      syn=["times-table"]),
    E("multiplication chart", "Multiply and divide", "G2", "All the times tables in a grid. Read down.", ["Column ___, down to row ___: ___."], "لوحة الضرب", "lawhat ad-darb", "check",
      syn=["multiplication table", "times table square"], avoid=["times grid"]),
    E("multiple", "Multiply and divide", "G2", "A number in a times table, like 3, 6, 9.", ["___ is a multiple of ___ because ___ × ___ = ___."], "مضاعف", "muda'af",
      syn=["multiple of 2", "multiple of 3"]),
    E("commutative", "Multiply and divide", "G2", "Swap the order, same answer.", ["___ × ___ = ___ × ___."], "خاصية الإبدال", "khassiyyat al-ibdal",
      syn=["turnaround"]),
    E("factor", "Multiply and divide", "G2", "A number that multiplies to make another.", ["___ is a factor of ___ because ___ × ___ = ___."], "عامل", "'amil"),
    E("factor pair", "Multiply and divide", "G4", "Two factors that multiply to make a number.", ["___ and ___ are a factor pair of ___."], "زوج من العوامل", "zawj min al-'awamil", "check"),
    E("common factor", "Multiply and divide", "G4", "A factor of both numbers.", ["___ is a common factor of ___ and ___."], "عامل مشترك", "'amil mushtarak"),
    E("greatest common factor", "Multiply and divide", "G4", "The greatest factor of both numbers.", ["The greatest common factor of ___ and ___ is ___."], "العامل المشترك الأكبر", "al-'amil al-mushtarak al-akbar"),
    E("common multiple", "Multiply and divide", "G4", "A multiple of both numbers.", ["___ is a common multiple of ___ and ___."], "مضاعف مشترك", "muda'af mushtarak",
      syn=["first common multiple", "common"]),
    E("prime number", "Multiply and divide", "G4", "Has exactly 2 factors: 1 and itself.", ["___ is prime because its factors are 1 and ___."], "عدد أولي", "'adad awwali",
      syn=["prime"]),
    E("composite number", "Multiply and divide", "G4", "Has more than 2 factors.", ["___ is composite because ___ × ___ = ___."], "عدد مركب", "'adad murakkab",
      syn=["composite"]),
    E("divide", "Multiply and divide", "G2", "Share into equal groups.", ["___ ÷ ___ = ___.", "___ shared into ___ equal groups is ___ each."], "قسمة", "qisma",
      syn=["share equally", "split equally", "÷", "how many groups"], avoid=["goes into", "bus stop"]),
    E("divisor", "Multiply and divide", "G4", "The number we divide by.", ["The divisor is ___."], "المقسوم عليه", "al-maqsum 'alayh"),
    E("dividend", "Multiply and divide", "G4", "The number we divide.", ["The dividend is ___."], "المقسوم", "al-maqsum"),
    E("quotient", "Multiply and divide", "G5", "The answer when we divide.", ["The quotient is ___."], "ناتج القسمة", "natij al-qisma"),
    E("remainder", "Multiply and divide", "G4", "What is left over after making equal groups.", ["___ ÷ ___ = ___ r ___."], "باقي القسمة", "baqi al-qisma",
      syn=["r"], avoid=["leftovers"]),
    E("divisible by", "Multiply and divide", "G5", "Divides with no remainder.", ["___ is divisible by ___ because ___."], "يقبل القسمة على", "yaqbal al-qisma 'ala"),
    E("short division", "Multiply and divide", "G4", "A written way to divide, one place at a time.", ["___ ÷ ___: ___ r ___."], "القسمة المختصرة", "al-qisma al-mukhtasara", "check"),
    E("long division", "Multiply and divide", "G5", "Divide, Multiply, Subtract, Bring down (DMSB).", ["D: ___ ÷ ___. M: ___ × ___. S: ___ − ___. B: bring down ___."], "القسمة المطولة", "al-qisma al-mutawwala",
      syn=["DMSB"]),
    E("partial product", "Multiply and divide", "G4", "The product for one part of a number.", ["___ × ___ = ___ is a partial product."], "ناتج جزئي", "natij juz'i", "check"),
    E("times as many", "Multiply and divide", "G4", "Copies of the smaller amount.", ["___ is ___ times as many as ___."], "أمثال", "amthal", "check",
      syn=["times as large", "times the size", "10 times the size", "how many times as many"]),
    E("exponent", "Multiply and divide", "G5", "A small raised number: how many times to multiply.", ["10 to the power ___ is ___."], "الأس", "al-uss"),
    E("power of 10", "Multiply and divide", "G5", "10, 100, 1,000: 10s multiplied together.", ["___ is a power of 10."], "قوة العشرة", "quwwat al-'ashara", "check",
      pl=[("powers of 10", "قوى العشرة", "quwa al-'ashara")]),
    # ------------------------------------------------------------------ Fractions
    E("fraction", "Fractions", "G1", "Equal parts of a whole.", ["___ out of ___ equal parts is ___."], "كسر", "kasr"),
    E("equal parts", "Fractions", "G3", "Parts that are the same size.", ["The whole has ___ equal parts."], "أجزاء متساوية", "ajza' mutasawiya",
      syn=["equal area", "split equally"], avoid=["pieces", "bits"]),
    E("half", "Fractions", "G2", "One of 2 equal parts.", ["___ is half of ___."], "نصف", "nisf", syn=["halves"],
      sense="fraction", default=True, pl=[("halves", "أنصاف", "ansaf")]),
    E("third", "Fractions", "G2", "One of 3 equal parts.", ["___ is one third of ___."], "ثلث", "thulth", syn=["thirds"],
      sense="fraction", default=True, pl=[("thirds", "أثلاث", "athlath")]),
    E("quarter", "Fractions", "G1", "One of 4 equal parts (a fourth).", ["___ is one quarter of ___."], "ربع", "rub'", syn=["quarters", "fourths"],
      sense="fraction", default=True, pl=[("quarters", "أرباع", "arba'")]),
    E("fourth", "Fractions", "G3", "One of 4 equal parts: a quarter.", ["___ is one fourth of ___."], "ربع", "rub'",
      sense="fraction", default=True, pl=[("fourths", "أرباع", "arba'")]),
    E("fifth", "Fractions", "G3", "One of 5 equal parts.", ["___ is one fifth of ___."], "خُمس", "khums", sense="fraction", default=True,
      pl=[("fifths", "أخماس", "akhmas")]),
    E("sixth", "Fractions", "G3", "One of 6 equal parts.", ["___ is one sixth of ___."], "سُدس", "suds", sense="fraction", default=True,
      pl=[("sixths", "أسداس", "asdas")]),
    E("seventh", "Fractions", "G3", "One of 7 equal parts.", ["___ is one seventh of ___."], "سُبع", "sub'", sense="fraction", default=True,
      pl=[("sevenths", "أسباع", "asba'")]),
    E("eighth", "Fractions", "G3", "One of 8 equal parts.", ["___ is one eighth of ___."], "ثُمن", "thumn", sense="fraction", default=True,
      pl=[("eighths", "أثمان", "athman")]),
    E("ninth", "Fractions", "G3", "One of 9 equal parts.", ["___ is one ninth of ___."], "تُسع", "tus'", sense="fraction", default=True,
      pl=[("ninths", "أتساع", "atsa'")]),
    E("numerator", "Fractions", "G3", "The top number: how many parts.", ["The numerator is ___. It shows ___ parts."], "البسط", "al-bast"),
    E("denominator", "Fractions", "G3", "The bottom number: equal parts in 1 whole.", ["The denominator is ___. There are ___ equal parts in 1 whole."], "المقام", "al-maqam"),
    E("unit fraction", "Fractions", "G3", "A fraction with 1 as the numerator.", ["___ is a unit fraction."], "كسر الوحدة", "kasr al-wahda"),
    E("non-unit fraction", "Fractions", "G3", "A fraction with a numerator more than 1.", ["___ is a non-unit fraction."], "كسر غير الوحدة", "kasr ghayr al-wahda", "check"),
    E("improper fraction", "Fractions", "G3", "The numerator is the same as or greater than the denominator.", ["___ is an improper fraction because the numerator is the same as or greater than the denominator."], "كسر غير فعلي", "kasr ghayr fi'li",
      avoid=["top-heavy"]),
    E("mixed number", "Fractions", "G3", "Wholes and a fraction, like 1 3/4.", ["___ is ___ wholes and ___."], "عدد كسري", "'adad kasri",
      syn=["whole number part", "fraction part"]),
    E("equivalent fractions", "Fractions", "G3", "Fractions with the same value, different numbers.", ["___ is equivalent to ___."], "كسور متكافئة", "kusur mutakafi'a",
      syn=["equivalent", "fraction family"], avoid=["the same fraction"]),
    E("simplify", "Fractions", "G5", "Divide the numerator and denominator by the same number.", ["___ simplified is ___."], "تبسيط", "tabsit",
      avoid=["reduce", "cancel"]),
    E("whole number", "Fractions", "G3", "0, 1, 2, 3 and so on, no fraction.", ["___ is a whole number."], "عدد كلي", "'adad kulli"),
    E("integer", "Fractions", "G5", "A whole number, or a whole number below 0.", ["___ is an integer."], "عدد صحيح", "'adad sahih"),
    # ------------------------------------------------------------------ Decimals and percents
    E("decimal", "Decimals and percents", "G4", "A number with a decimal point.", ["___ is ___ ones and ___ tenths."], "عدد عشري", "'adad 'ushri"),
    E("decimal point", "Decimals and percents", "G5", "Separates the ones from the tenths.", ["The decimal point is between the ones and the tenths."], "الفاصلة العشرية", "al-fasila al-'ushriyya",
      avoid=["dot"]),
    E("tenth", "Decimals and percents", "G5", "One of 10 equal parts of 1 whole: 0.1.", ["___ is ___ tenths."], "جزء من عشرة", "juz' min 'ashara", syn=["tenths"],
      sense="fraction", default=True, pl=[("tenths", "أجزاء من عشرة", "ajza' min 'ashara")]),
    E("hundredth", "Decimals and percents", "G5", "One of 100 equal parts of 1 whole: 0.01.", ["___ is ___ hundredths."], "جزء من مئة", "juz' min mi'a", syn=["hundredths"],
      pl=[("hundredths", "أجزاء من مئة", "ajza' min mi'a")]),
    E("thousandth", "Decimals and percents", "G5", "One of 1,000 equal parts of 1 whole: 0.001.", ["___ is ___ thousandths."], "جزء من ألف", "juz' min alf", syn=["thousandths"],
      pl=[("thousandths", "أجزاء من ألف", "ajza' min alf")]),
    E("percent", "Decimals and percents", "G5", "Out of 100 (%).", ["___ % is ___ out of 100."], "نسبة مئوية", "nisba mi'awiyya", avoid=["percent"]),
    # ------------------------------------------------------------------ Measurement
    E("length", "Measurement", "K", "How long something is.", ["The length is ___."], "الطول", "at-tul", avoid=["size"]),
    E("height", "Measurement", "K", "How tall something is.", ["The height is ___."], "الارتفاع", "al-irtifa'"),
    E("width", "Measurement", "G2", "How wide something is.", ["The width is ___."], "العرض", "al-'ard"),
    E("distance", "Measurement", "G2", "How far it is.", ["The distance is ___."], "المسافة", "al-masafa"),
    E("measure", "Measurement", "K", "Find how long, heavy or full. Start at 0.", ["It measures ___."], "قياس", "qiyas"),
    E("unit", "Measurement", "G1", "What we measure with.", ["The unit is ___."], "وحدة", "wahda"),
    E("ruler", "Measurement", "G1", "A tool to measure length. Start at 0.", ["The ruler shows ___."], "مسطرة", "mistara"),
    E("mass", "Measurement", "G2", "How heavy something is.", ["The mass is ___."], "الكتلة", "al-kutla", syn=["heavy", "heavier", "lighter"], avoid=["weight"]),
    E("capacity", "Measurement", "G2", "How much a container can hold.", ["The capacity is ___."], "السعة", "as-si'a"),
    E("liquid volume", "Measurement", "G3", "How much liquid is in a container.", ["The liquid volume is ___."], "حجم السائل", "hajm as-sa'il", "check"),
    E("perimeter", "Measurement", "G3", "The distance all the way around.", ["The perimeter is ___ + ___ + ___ + ___ = ___."], "المحيط", "al-muhit", avoid=["the outside"]),
    E("area", "Measurement", "G3", "The space inside a shape, in squares.", ["The area is ___ square units."], "المساحة", "al-misaha", avoid=["the inside"]),
    E("volume", "Measurement", "G5", "The space a solid takes up, in cubes.", ["The volume is ___ cubic units."], "الحجم", "al-hajm"),
    E("convert", "Measurement", "G3", "Change to another unit, same amount.", ["___ is the same as ___."], "تحويل", "tahwil", avoid=["change it"]),
    E("meter", "Measurement", "G2", "A unit of length: 1 m = 100 cm.", ["It is ___ meters."], "متر", "mitr"),
    E("centimeter", "Measurement", "G2", "A small unit of length.", ["It is ___ cm."], "سنتيمتر", "santimitr"),
    E("kilogram", "Measurement", "G2", "A unit of mass: 1 kg = 1,000 g.", ["It is ___ kg."], "كيلوغرام", "kilughram"),
    E("millimeter", "Measurement", "G2", "A very small unit of length: 10 mm = 1 cm.", ["It is ___ mm."], "مليمتر", "milimitr"),
    E("kilometer", "Measurement", "G3", "A long unit of length: 1 km = 1,000 m.", ["It is ___ km."], "كيلومتر", "kilumitr"),
    E("gram", "Measurement", "G2", "A small unit of mass: 1,000 g = 1 kg.", ["It is ___ g."], "غرام", "ghram"),
    E("milliliter", "Measurement", "G2", "A small unit of liquid volume: 1,000 mL = 1 L.", ["It holds ___ mL."], "مليلتر", "mililitr"),
    E("liter", "Measurement", "G2", "A unit of liquid volume: 1 L = 1,000 mL.", ["It holds ___ L."], "لتر", "litr"),
    E("temperature", "Measurement", "G3", "How hot or cold it is.", ["The temperature is ___ degrees."], "درجة الحرارة", "darajat al-harara"),
    # ------------------------------------------------------------------ Time
    E("hour", "Time", "G1", "60 minutes.", ["It takes ___ hours."], "ساعة", "sa'a"),
    E("minute", "Time", "G1", "60 seconds.", ["It takes ___ minutes."], "دقيقة", "daqiqa"),
    E("second", "Time", "G3", "A very short time. 60 make 1 minute.", ["It takes ___ seconds."], "ثانية", "thaniya",
      sense="time", default=True, pl=[("seconds", "ثوانٍ", "thawanin")]),
    E("hour hand", "Time", "G1", "The short hand on a clock.", ["The hour hand points to ___."], "عقرب الساعات", "'aqrab as-sa'at", avoid=["little hand"]),
    E("minute hand", "Time", "G1", "The long hand on a clock.", ["The minute hand points to ___."], "عقرب الدقائق", "'aqrab ad-daqa'iq", avoid=["big hand"]),
    E("o'clock", "Time", "G1", "The minute hand points to 12.", ["It is ___ o'clock."], "تماما", "tamam", "check"),
    E("half past", "Time", "G1", "30 minutes after the hour.", ["It is half past ___."], "والنصف", "wan-nisf"),
    E("quarter past", "Time", "G2", "15 minutes after the hour.", ["It is quarter past ___."], "والربع", "war-rub'"),
    E("quarter to", "Time", "G2", "15 minutes before the hour.", ["It is quarter to ___."], "إلا ربعا", "illa rub'"),
    E("a.m.", "Time", "G2", "Before 12 noon.", ["___ a.m. is in the morning."], "في الصباح", "fi as-sabah", avoid=["morning time"]),
    E("p.m.", "Time", "G2", "After 12 noon.", ["___ p.m. is after noon."], "في المساء", "fi al-masa'"),
    E("elapsed time", "Time", "G3", "How long from the start to the end.", ["From ___ to ___ is ___ minutes."], "الزمن المنقضي", "az-zaman al-munqadi", "check",
      syn=["how long"], avoid=["time taken"]),
    E("clock", "Time", "G1", "It shows the time.", ["The clock shows ___."], "ساعة", "sa'a"),
    # ------------------------------------------------------------------ Money
    E("money", "Money", "K", "Coins and notes we pay with.", ["I have ___ in all."], "نقود", "nuqud"),
    E("coin", "Money", "K", "A round piece of money.", ["The coin is worth ___ dirhams."], "قطعة نقدية", "qit'a naqdiyya"),
    E("note", "Money", "G2", "Paper money.", ["The note is worth ___."], "ورقة نقدية", "waraqa naqdiyya", syn=["bill"]),
    # Qatari money only (Tim, 24 Nov, Q7 and Q8): dirham coins (1, 5, 10, 25, 50 dh) and riyal notes; 100 dirhams = QR 1.
    # Up to Grade 2 write dirhams ("120 dirhams"); from Grade 3 write riyals with dirhams ("QR 1.20"). No $, ¢, cents, dollars.
    E("dirhams", "Money", "K", "Small units of Qatar money (dh). 100 dirhams = QR 1.", ["___ dirhams + ___ dirhams = ___ dirhams."], "درهم", "dirham",
      syn=["dirham", "dh"], avoid=["cents", "cent", "¢"]),
    E("riyals", "Money", "G2", "Qatar money (QR). QR 1 = 100 dirhams.", ["It costs QR ___."], "ريال", "riyal", syn=["riyal", "QR"],
      avoid=["dollars", "dollar", "$"]),
    E("cost", "Money", "G2", "What you pay.", ["It costs ___."], "التكلفة", "at-taklifa", syn=["price"]),
    E("change", "Money", "G2", "Money you get back.", ["My change is ___ − ___ = ___."], "الباقي", "al-baqi", "check",
      sense="money", default=True),
    E("change (alter)", "Problem solving", "G1", "Make it different.", ["The ___ changes."], "تغيير", "taghyir", "check",
      word="change", sense="alter", cue=r"different|become|alter|not the same"),
    # ------------------------------------------------------------------ Geometry
    E("shape", "Geometry", "PK", "The outline of a thing: circle, square.", ["It is a ___."], "شكل", "shakl"),
    E("2D shape", "Geometry", "G1", "A flat shape.", ["A ___ is a 2D shape with ___ sides."], "شكل ثنائي الأبعاد", "shakl thuna'i al-ab'ad", syn=["2d shape", "flat shape", "2-D shape"]),
    E("3D shape", "Geometry", "G1", "A solid shape.", ["A ___ is a 3D shape with ___ faces."], "شكل ثلاثي الأبعاد", "shakl thulathi al-ab'ad", syn=["3d shape", "solid shape", "solid", "3-D shape"]),
    E("side", "Geometry", "PK", "A straight edge of a 2D shape.", ["It has ___ sides."], "ضلع", "dil'", syn=["straight side"], pl=[("sides", "أضلاع", "adla'")]),
    E("corner", "Geometry", "PK", "Where 2 sides meet (PK to G1).", ["It has ___ corners."], "ركن", "rukn", "check"),
    E("vertex", "Geometry", "G1", "A corner point where sides or edges meet.", ["It has ___ vertices."], "رأس", "ra's", syn=["vertices"], avoid=["point"], pl=[("vertices", "رؤوس", "ru'us")]),
    E("face", "Geometry", "G1", "A flat surface of a 3D shape.", ["It has ___ faces."], "وجه", "wajh", pl=[("faces", "أوجه", "awjuh")]),
    E("edge", "Geometry", "G1", "Where 2 faces meet.", ["It has ___ edges."], "حرف", "harf", pl=[("edges", "أحرف", "ahruf")]),
    E("curved surface", "Geometry", "G1", "A round surface, not flat.", ["A ___ has a curved surface."], "سطح منحني", "sath munhani", syn=["curved"]),
    E("straight", "Geometry", "G1", "No bends, not curved.", ["The side is straight."], "مستقيم", "mustaqim"),
    E("flat", "Geometry", "G1", "Not curved.", ["The face is flat."], "مسطح", "musattah"),
    E("circle", "Geometry", "PK", "A round 2D shape with no corners.", ["It is a circle."], "دائرة", "da'ira"),
    E("triangle", "Geometry", "PK", "A 2D shape with 3 sides.", ["It is a triangle: 3 sides."], "مثلث", "muthallath"),
    E("square", "Geometry", "PK", "4 equal sides and 4 right angles.", ["It is a square: 4 equal sides."], "مربع", "murabba'"),
    E("rectangle", "Geometry", "PK", "4 sides and 4 right angles.", ["It is a rectangle."], "مستطيل", "mustatil"),
    E("pentagon", "Geometry", "G1", "A 2D shape with 5 sides.", ["It is a pentagon: 5 sides."], "شكل خماسي", "shakl khumasi", "check"),
    E("hexagon", "Geometry", "G1", "A 2D shape with 6 sides.", ["It is a hexagon: 6 sides."], "شكل سداسي", "shakl sudasi", "check"),
    E("quadrilateral", "Geometry", "G2", "A 2D shape with 4 sides.", ["A ___ is a quadrilateral."], "شكل رباعي", "shakl ruba'i"),
    E("polygon", "Geometry", "G2", "A closed 2D shape with straight sides.", ["A ___ is a polygon."], "مضلع", "mudalla'"),
    E("regular polygon", "Geometry", "G3", "All sides equal and all angles equal.", ["A ___ is a regular polygon."], "مضلع منتظم", "mudalla' muntazam"),
    E("regular", "Geometry", "G3", "All sides equal and all angles equal.", ["The ___ is regular."], "منتظم", "muntazam"),
    E("rectilinear shape", "Geometry", "G3", "A shape made of rectangles, with square corners.", ["The ___ is a rectilinear shape."], "شكل مستقيم الأضلاع", "shakl mustaqim al-adla'", "check"),
    E("opposite (facing)", "Geometry", "G2", "Across from each other, facing.", ["___ and ___ are opposite sides."], "متقابل", "mutaqabil", "check",
      word="opposite", sense="facing", cue=r"face|facing|across|side"),
    E("opposite sides", "Geometry", "G2", "The 2 sides that face each other.", ["___ and ___ are opposite sides."], "ضلعان متقابلان", "dil'an mutaqabilan", "check"),
    E("opposite (reverse)", "Position and direction", "G1", "The other way round.", ["The opposite of ___ is ___."], "عكس", "'aks", "check",
      word="opposite", sense="reverse", cue=r"other way|reverse|undo|back"),
    E("rhombus", "Geometry", "G3", "4 equal sides; angles may not be right angles.", ["It is a rhombus."], "معين", "mu'ayyan", avoid=["diamond"]),
    E("cube", "Geometry", "K", "A 3D shape with 6 square faces.", ["It is a cube: 6 faces."], "مكعب", "muka''ab", pl=[("cubes", "مكعبات", "muka''abat")]),
    E("rectangular prism", "Geometry", "G2", "A 3D shape with 6 rectangle faces.", ["It is a rectangular prism."], "متوازي مستطيلات", "mutawazi mustatilat", syn=["cuboid"], avoid=["box"]),
    E("sphere", "Geometry", "K", "A round 3D shape, like a ball.", ["It is a sphere."], "كرة", "kura", avoid=["ball"]),
    E("cone", "Geometry", "K", "A 3D shape with a circle face and a point.", ["It is a cone."], "مخروط", "makhrut"),
    E("cylinder", "Geometry", "K", "A 3D shape with 2 circle faces.", ["It is a cylinder."], "أسطوانة", "ustuwana"),
    E("pyramid", "Geometry", "G1", "A 3D shape with triangle faces meeting at a point.", ["It is a pyramid."], "هرم", "haram"),
    E("angle", "Geometry", "G2", "The turn between two lines.", ["The angle is ___ degrees."], "زاوية", "zawiya"),
    E("right angle", "Geometry", "G2", "A square corner: 90°.", ["It is a right angle."], "زاوية قائمة", "zawiya qa'ima"),
    E("acute angle", "Geometry", "G4", "Less than a right angle.", ["___ is acute because it is less than 90°."], "زاوية حادة", "zawiya hadda", syn=["acute"]),
    E("obtuse angle", "Geometry", "G4", "Between 90° and 180°.", ["___ is obtuse because it is more than 90°."], "زاوية منفرجة", "zawiya munfarija", syn=["obtuse"]),
    E("parallel", "Geometry", "G4", "Lines that never meet.", ["___ and ___ are parallel."], "متوازيان", "mutawaziyan"),
    E("perpendicular", "Geometry", "G4", "Lines that meet at a right angle.", ["___ and ___ are perpendicular."], "متعامدان", "muta'amidan"),
    E("vertical", "Geometry", "G1", "Straight up and down.", ["The line is vertical."], "رأسي", "ra'si"),
    E("horizontal", "Geometry", "G1", "Straight across.", ["The line is horizontal."], "أفقي", "ufuqi"),
    E("line of symmetry", "Geometry", "G1", "A fold line where the halves match.", ["The line of symmetry cuts it into 2 matching halves."], "محور التماثل", "mihwar at-tamathul",
      avoid=["mirror line"]),
    E("symmetrical", "Geometry", "G1", "The same on both sides of a line.", ["It is symmetrical because ___."], "متماثل", "mutamathil"),
    E("sort", "Geometry", "G1", "Put things into groups by a rule.", ["I sort by ___."], "تصنيف", "tasnif"),
    E("group", "Counting", "PK", "Things put together.", ["There are ___ in the group."], "مجموعة", "majmu'a",
      pl=[("groups", "مجموعات", "majmu'at")]),
    # ------------------------------------------------------------------ Data
    E("data", "Data", "G1", "The numbers or facts we collect.", ["The data shows ___."], "البيانات", "al-bayanat", avoid=["information"]),
    E("tally chart", "Data", "G1", "Marks in groups of 5 to count.", ["___ has ___ tally marks."], "جدول الإشارات", "jadwal al-isharat", "check", syn=["tally"]),
    E("picture graph", "Data", "G1", "A graph that uses pictures.", ["Each picture stands for ___."], "التمثيل بالصور", "at-tamthil bis-suwar", "check", avoid=["pictogram"]),
    E("bar graph", "Data", "G2", "A graph that uses bars.", ["The ___ bar shows ___."], "التمثيل بالأعمدة", "at-tamthil bil-a'mida", avoid=["bar chart"]),
    E("line plot", "Data", "G2", "Xs above a number line.", ["___ Xs are above ___."], "التمثيل بالنقاط", "at-tamthil bin-niqat", "check", avoid=["dot plot"]),
    E("table", "Data", "G1", "Rows and columns of data.", ["The table shows ___."], "جدول", "jadwal"),
    E("key", "Data", "G2", "Tells what one picture is worth.", ["The key shows 1 picture = ___."], "مفتاح", "miftah"),
    E("scale", "Data", "G3", "The numbers along the side of a graph.", ["The scale counts in ___s."], "التدريج", "at-tadrij", "check",
      sense="numbers", default=True),
    E("scale (scaling)", "Multiply and divide", "G5", "Make greater or less by multiplying.", ["___ scaled by ___ is ___."], "تكبير أو تصغير", "takbir aw tasghir", "check",
      word="scale", sense="scaling", cue=r"multiply|greater or less|times as"),
    E("most", "Data", "K", "The greatest number.", ["___ has the most."], "الأكثر", "al-akthar"),
    E("least", "Data", "K", "The smallest number.", ["___ has the least."], "الأقل", "al-aqall"),
    # ------------------------------------------------------------------ Position and direction
    E("above", "Position and direction", "PK", "Higher than.", ["The ___ is above the ___."], "فوق", "fawq", syn=["on top of"]),
    E("below", "Position and direction", "PK", "Lower than.", ["The ___ is below the ___."], "تحت", "taht", syn=["under"]),
    E("next to", "Position and direction", "PK", "Right beside.", ["The ___ is next to the ___."], "بجانب", "bi-janib", avoid=["near"]),
    E("in front of", "Position and direction", "PK", "Ahead of, facing you.", ["The ___ is in front of the ___."], "أمام", "amam"),
    E("behind", "Position and direction", "PK", "At the back of.", ["The ___ is behind the ___."], "خلف", "khalf"),
    E("inside", "Position and direction", "PK", "In it.", ["The ___ is inside the ___."], "داخل", "dakhil", syn=["in"]),
    E("left (direction)", "Position and direction", "K", "The side of your left hand.", ["The ___ is on the left."], "يسار", "yasar",
      word="left", sense="direction", cue=r"side|hand|direction|turn|way|←|\bl\b"),
    E("right (direction)", "Position and direction", "K", "The side of your right hand.", ["The ___ is on the right."], "يمين", "yamin",
      word="right", sense="direction", cue=r"side|hand|direction|turn|way|→"),
    E("right (correct)", "Problem solving", "G1", "Correct, not wrong.", ["My answer is right because ___."], "صحيح", "sahih",
      word="right", sense="correct", cue=r"correct|true|not wrong"),
    E("to the left", "Position and direction", "K", "The side of your left hand.", ["Turn to the left."], "إلى اليسار", "ila al-yasar", syn=["left side", "turn left"]),
    E("to the right", "Position and direction", "K", "The side of your right hand.", ["Turn to the right."], "إلى اليمين", "ila al-yamin", syn=["right side", "turn right"]),
    E("forward", "Position and direction", "K", "The way you are facing.", ["Move ___ forward."], "إلى الأمام", "ila al-amam", syn=["forward"]),
    E("backward", "Position and direction", "K", "The way your back is facing.", ["Move ___ backward."], "إلى الخلف", "ila al-khalf", syn=["backward"]),
    E("move forward", "Position and direction", "K", "Go the way you are facing.", ["Move ___ forward."], "تحرّك إلى الأمام", "taharrak ila al-amam", "check"),
    E("move backward", "Position and direction", "K", "Go the other way, back.", ["Move ___ backward."], "تحرّك إلى الخلف", "taharrak ila al-khalf", "check"),
    E("up", "Position and direction", "K", "Towards the top.", ["Move ___ up."], "إلى الأعلى", "ila al-a'la", "check"),
    E("down", "Position and direction", "K", "Towards the bottom.", ["Move ___ down."], "إلى الأسفل", "ila al-asfal", "check"),
    E("front", "Position and direction", "K", "The part that faces forward.", ["The ___ is at the front."], "الأمام", "al-amam", "check"),
    E("top", "Position and direction", "K", "The highest part.", ["The ___ is at the top."], "الأعلى", "al-a'la", "check"),
    E("bottom", "Position and direction", "K", "The lowest part.", ["The ___ is at the bottom."], "الأسفل", "al-asfal", "check"),
    E("position", "Position and direction", "K", "Where something is.", ["The position of the ___ is ___."], "الموقع", "al-mawqi'", "check"),
    E("turn", "Position and direction", "G1", "Move around a point.", ["Make a ___ turn."], "دوران", "dawaran", "check"),
    E("quarter turn", "Position and direction", "K", "A small turn: 1 of 4 equal turns, a right angle.", ["Make a quarter turn."], "ربع دورة", "rub' dawra"),
    E("half turn", "Position and direction", "K", "2 quarter turns: you face the other way.", ["Make a half turn."], "نصف دورة", "nisf dawra"),
    E("three-quarter turn", "Position and direction", "G1", "3 quarter turns.", ["Make a three-quarter turn."], "ثلاثة أرباع دورة", "thalathat arba' dawra",
      syn=["three quarter turn"]),
    E("full turn", "Position and direction", "K", "4 quarter turns: you face the same way again.", ["Make a full turn."], "دورة كاملة", "dawra kamila",
      syn=["whole turn"]),
    E("quarter (turn)", "Position and direction", "K", "A quarter turn.", ["Make a quarter turn."], "ربع دورة", "rub' dawra",
      word="quarter", sense="turn", cue=r"turn"),
    E("half (turn)", "Position and direction", "K", "A half turn.", ["Make a half turn."], "نصف دورة", "nisf dawra",
      word="half", sense="turn", cue=r"turn"),
    E("clockwise", "Position and direction", "G2", "The way clock hands move.", ["Turn ___ clockwise."], "في اتجاه عقارب الساعة", "fi ittijah 'aqarib as-sa'a"),
    E("counterclockwise", "Position and direction", "G2", "The other way to clock hands.", ["Turn ___ counterclockwise."], "عكس اتجاه عقارب الساعة", "'aks ittijah 'aqarib as-sa'a", avoid=["counterclockwise"]),
    E("coordinates", "Position and direction", "G5", "A pair of numbers (x, y) for a point.", ["The coordinates are (___, ___)."], "الإحداثيات", "al-ihdathiyyat"),
    E("ordered pair", "Position and direction", "G5", "(x, y): x first, then y.", ["The ordered pair is (___, ___)."], "زوج مرتب", "zawj murattab"),
    E("axis", "Position and direction", "G5", "A number line on the grid: x across, y up.", ["The ___-axis goes ___."], "محور", "mihwar", syn=["axes", "x-axis", "y-axis"],
      pl=[("axes", "محاور", "mahawir")]),
    E("origin", "Position and direction", "G5", "(0, 0), where the axes meet.", ["Start at the origin."], "نقطة الأصل", "nuqtat al-asl"),
    E("plot", "Position and direction", "G5", "Mark a point: across x, then up y.", ["I plot (___, ___): across ___, up ___."], "تعيين نقطة", "ta'yin nuqta", "check"),
    # ------------------------------------------------------------------ Algebra and patterns
    E("pattern", "Algebra and patterns", "G1", "Numbers or shapes that follow a rule.", ["The pattern is ___, ___, ___."], "نمط", "namat", syn=["growing pattern"]),
    E("rule", "Algebra and patterns", "G1", "What we do each time.", ["The rule is ___."], "قاعدة", "qa'ida", syn=["function"]),
    E("term", "Algebra and patterns", "G4", "One number in a pattern.", ["The ___th term is ___."], "حد", "hadd", syn=["corresponding terms"]),
    E("expression", "Algebra and patterns", "G5", "Numbers and signs with no =.", ["The expression ___ equals ___."], "عبارة عددية", "'ibara 'adadiyya"),
    E("parentheses", "Algebra and patterns", "G5", "( ): do this part first.", ["Do (___) first."], "الأقواس", "al-aqwas", syn=["brackets", "braces"]),
    E("order of operations", "Algebra and patterns", "G5", "Parentheses, then × and ÷, then + and −.", ["First ___, then ___."], "ترتيب العمليات", "tartib al-'amaliyyat", syn=["priority"]),
    E("input", "Algebra and patterns", "G5", "The number that goes in.", ["The input is ___."], "المدخلة", "al-mudkhala", "check"),
    E("output", "Algebra and patterns", "G5", "The number that comes out.", ["The output is ___."], "المخرجة", "al-mukhraja", "check"),
    # ------------------------------------------------------------------ Added 24 Nov: vocab chips that had no Arabic (all "check" for Tim)
    # Counting
    E("zero", "Counting", "PK", "None, nothing there: 0.", ["There are zero ___."], "صفر", "sifr", "check", syn=["0"]),
    E("none", "Counting", "PK", "Not any: 0.", ["There are none."], "لا شيء", "la shay'", "check"),
    E("nine", "Counting", "PK", "9: one less than ten.", ["I see nine ___."], "تسعة", "tis'a", "check"),
    E("and", "Counting", "PK", "Put with it.", ["___ and ___."], "و", "wa", "check"),
    E("not", "Counting", "PK", "It is a different one.", ["It is not ___."], "ليس", "laysa", "check"),
    E("all", "Counting", "K", "None missing.", ["All of them are ___."], "كل", "kull", "check"),
    E("pair", "Counting", "PK", "2 together.", ["This is a pair."], "زوج", "zawj", "check"),
    E("partner", "Counting", "PK", "One of a pair of 2.", ["My partner is ___."], "شريك", "sharik", "check"),
    E("set", "Counting", "PK", "Things that go together.", ["The set has ___."], "مجموعة", "majmu'a", "check"),
    E("match", "Counting", "PK", "Goes with the one that is the same.", ["___ matches ___."], "مطابقة", "mutabaqa", "check"),
    E("missing", "Counting", "PK", "Not there: the gap.", ["___ is missing."], "مفقود", "mafqud", "check"),
    E("different", "Counting", "PK", "Not the same.", ["___ and ___ are different."], "مختلف", "mukhtalif", "check"),
    E("dot plate", "Counting", "PK", "A plate with dots on it.", ["The dot plate shows ___."], "صحن النقاط", "sahn an-niqat", "check"),
    E("see", "Counting", "PK", "Look and know how many.", ["I see ___."], "رؤية", "ru'ya", "check"),
    E("show", "Counting", "PK", "Make a number with things.", ["I show ___ with ___."], "إظهار", "izhar", "check"),
    E("closer to", "Counting", "K", "Nearer to.", ["___ is closer to ___."], "أقرب إلى", "aqrab ila", "check", syn=["closer"]),
    E("first number", "Counting", "K", "Where the line starts.", ["The first number is ___."], "العدد الأول", "al-'adad al-awwal", "check"),
    E("last number", "Counting", "K", "Where the line ends.", ["The last number is ___."], "العدد الأخير", "al-'adad al-akhir", "check"),
    E("start and end", "Counting", "G1", "The first and last numbers.", ["It starts at ___ and ends at ___."], "البداية والنهاية", "al-bidaya wan-nihaya", "check", syn=["start, end"]),
    E("jump", "Counting", "G2", "A move along the number line.", ["I jump ___."], "قفزة", "qafza", "check"),
    # ordinal numbers (position in a line or an order). second, third ... tenth also name a fraction or a time: the
    # position sense is picked by the chip "third (position)", L["senses"], or a meaning about a line, place or order.
    E("first", "Counting", "K", "Number 1 in the line: at the front.", ["___ is first."], "الأول", "al-awwal", syn=["1st"],
      sense="position", default=True),
    E("first (sequence)", "Time", "PK", "What happens at the start.", ["First, ___."], "في البداية", "fi al-bidaya", "check",
      word="first", sense="sequence", cue=r"happen|we do|the order we|before the rest|at the start"),
    E("second (position)", "Counting", "K", "Number 2 in the line.", ["___ is second."], "الثاني", "ath-thani", syn=["2nd"],
      word="second", sense="position", cue=r"position|line|place|after the first|2nd|order|ordinal"),
    E("third (position)", "Counting", "K", "Number 3 in the line.", ["___ is third."], "الثالث", "ath-thalith", syn=["3rd"],
      word="third", sense="position", cue=r"position|line|place|after the second|3rd|order|ordinal"),
    E("fourth (position)", "Counting", "K", "Number 4 in the line.", ["___ is fourth."], "الرابع", "ar-rabi'", syn=["4th"],
      word="fourth", sense="position", cue=r"position|line|place|after the third|4th|order|ordinal"),
    E("fifth (position)", "Counting", "K", "Number 5 in the line.", ["___ is fifth."], "الخامس", "al-khamis", syn=["5th"],
      word="fifth", sense="position", cue=r"position|line|place|after the fourth|5th|order|ordinal"),
    E("sixth (position)", "Counting", "K", "Number 6 in the line.", ["___ is sixth."], "السادس", "as-sadis", syn=["6th"],
      word="sixth", sense="position", cue=r"position|line|place|after the fifth|6th|order|ordinal"),
    E("seventh (position)", "Counting", "K", "Number 7 in the line.", ["___ is seventh."], "السابع", "as-sabi'", syn=["7th"],
      word="seventh", sense="position", cue=r"position|line|place|after the sixth|7th|order|ordinal"),
    E("eighth (position)", "Counting", "K", "Number 8 in the line.", ["___ is eighth."], "الثامن", "ath-thamin", syn=["8th"],
      word="eighth", sense="position", cue=r"position|line|place|after the seventh|8th|order|ordinal"),
    E("ninth (position)", "Counting", "K", "Number 9 in the line.", ["___ is ninth."], "التاسع", "at-tasi'", syn=["9th"],
      word="ninth", sense="position", cue=r"position|line|place|after the eighth|9th|order|ordinal"),
    E("tenth (position)", "Counting", "K", "Number 10 in the line.", ["___ is tenth."], "العاشر", "al-'ashir", syn=["10th"],
      word="tenth", sense="position", cue=r"position|line|place|after the ninth|10th|order|ordinal"),
    E("last", "Counting", "K", "At the end of the line.", ["___ is last."], "الأخير", "al-akhir"),
    E("then", "Time", "PK", "What happens after that.", ["First ___, then ___."], "ثم", "thumma"),
    E("each", "Counting", "PK", "Every one, one at a time.", ["Each ___ has ___."], "كل واحد", "kull wahid", "check"),
    E("ascending", "Counting", "G4", "Smallest to greatest.", ["In ascending order: ___, ___, ___."], "تصاعدي", "tasa'udi", "check"),
    E("descending", "Counting", "G4", "Greatest to smallest.", ["In descending order: ___, ___, ___."], "تنازلي", "tanazuli", "check"),
    # Place value
    E("stays the same", "Place value", "G1", "Does not change.", ["The ___ digit stays the same."], "يبقى كما هو", "yabqa kama huwa", "check"),
    E("expanded form", "Place value", "G2", "300 + 40 + 5.", ["In expanded form, ___ is ___ + ___ + ___."], "الصيغة الموسعة", "as-sigha al-muwassa'a", "check"),
    E("number word", "Place value", "G2", "The number written in words: three hundred forty-five.", ["___ in words is ___."], "العدد بالحروف", "al-'adad bil-huruf", "check"),
    E("word form", "Place value", "G5", "The number written in words.", ["In word form, ___ is ___."], "الصيغة اللفظية", "as-sigha al-lafziyya", "check"),
    E("ones digit", "Place value", "G2", "The last digit.", ["The ones digit is ___."], "رقم الآحاد", "raqm al-ahad", "check", keep=["units digit"]),
    E("no tens", "Place value", "G2", "A 0 in the tens place.", ["There are no tens."], "لا توجد عشرات", "la tujad 'asharat", "check"),
    E("comma", "Place value", "G3", "Sits after the thousands: 1,000.", ["The comma is after the thousands."], "الفاصلة", "al-fasila", "check"),
    E("greatest place", "Place value", "G4", "The place on the left: start there.", ["I start in the ___ place."], "المنزلة الكبرى", "al-manzila al-kubra", "check"),
    E("one tenth", "Place value", "G4", "÷ 10: one place to the right.", ["___ is one tenth of ___."], "عُشر", "'ushr", "check", syn=["one-tenth the size"]),
    # Add and subtract
    E("added", "Add and subtract", "PK", "Put in, so there are more.", ["___ were added."], "أُضيف", "udifa", "check"),
    E("taken away", "Add and subtract", "PK", "Moved out: gone.", ["___ were taken away."], "أُخذ", "ukhidha", "check"),
    E("not a double", "Add and subtract", "PK", "The two sides are different.", ["It is not a double."], "ليس ضعفا", "laysa di'f", "check"),
    E("not enough", "Add and subtract", "G1", "Too few to take away.", ["There are not enough ___."], "غير كافي", "ghayr kafi", "check", syn=["not enough tens"]),
    # Multiply and divide
    E("share", "Multiply and divide", "PK", "Give one to you, one to me.", ["I share ___ between ___."], "توزيع", "tawzi'", "check"),
    E("fair", "Multiply and divide", "PK", "Each one has the same.", ["It is fair."], "عادل", "'adil", "check"),
    E("not fair", "Multiply and divide", "PK", "One has more.", ["It is not fair."], "غير عادل", "ghayr 'adil", "check"),
    E("both", "Multiply and divide", "G2", "In the two groups.", ["___ is in both."], "كلاهما", "kilahuma", "check"),
    E("not equal", "Multiply and divide", "G2", "The groups are not the same.", ["The groups are not equal."], "غير متساوي", "ghayr mutasawi", "check"),
    E("identity", "Multiply and divide", "G3", "A number × 1 is the same number.", ["___ × 1 = ___."], "خاصية العنصر المحايد", "khassiyyat al-'unsur al-muhayid", "check"),
    E("distributive", "Multiply and divide", "G3", "Split a factor, multiply each part, add.", ["___ × ___ = ___ × ___ + ___ × ___."], "خاصية التوزيع", "khassiyyat at-tawzi'", "check"),
    E("basic fact", "Multiply and divide", "G4", "A times or divide fact we know: 9 × 5 = 45.", ["I use the basic fact ___."], "حقيقة أساسية", "haqiqa asasiyya", "check"),
    E("adjust", "Multiply and divide", "G4", "Change a little.", ["I adjust: ___."], "تعديل", "ta'dil", "check"),
    E("interpret", "Multiply and divide", "G4", "Decide what it means.", ["The remainder means ___."], "تفسير", "tafsir", "check"),
    E("needed", "Multiply and divide", "G4", "Everyone must fit: add 1 more.", ["___ are needed."], "مطلوب", "matlub", "check"),
    E("split the divisor", "Multiply and divide", "G4", "8 = 2 × 4, so ÷ 8 is ÷ 2, then ÷ 4.", ["÷ ___ is ÷ ___, then ÷ ___."], "تجزئة المقسوم عليه", "tajzi'at al-maqsum 'alayh", "check"),
    E("digit sum", "Multiply and divide", "G5", "Add all the digits.", ["The digit sum is ___."], "مجموع الأرقام", "majmu' al-arqam", "check"),
    E("how many in", "Multiply and divide", "G5", "How many groups fit.", ["There are ___ in ___."], "كم مرة يحتوي", "kam marra yahtawi", "check"),
    # Fractions
    E("compare the wholes", "Fractions", "G4", "More wholes = greater.", ["___ has more wholes, so it is greater."], "مقارنة الأعداد الكلية", "muqaranat al-a'dad al-kulliyya", "check"),
    # Measurement
    E("long", "Measurement", "PK", "A lot from end to end.", ["The ___ is long."], "طويل", "tawil", "check", syn=["tall"]),
    E("short", "Measurement", "PK", "A little from end to end, or not up high.", ["The ___ is short."], "قصير", "qasir", "check"),
    E("longer", "Measurement", "PK", "Has more length.", ["___ is longer than ___."], "أطول", "atwal", "check", syn=["taller"]),
    E("shorter", "Measurement", "PK", "Has less length.", ["___ is shorter than ___."], "أقصر", "aqsar", "check"),
    E("shortest", "Measurement", "PK", "The shortest of all.", ["___ is the shortest."], "الأقصر", "al-aqsar", "check"),
    E("tallest", "Measurement", "PK", "The tallest of all.", ["___ is the tallest."], "الأطول", "al-atwal", "check", syn=["longest"]),
    E("same length", "Measurement", "PK", "The ends match.", ["___ and ___ are the same length."], "نفس الطول", "nafs at-tul", "check", syn=["measure the same as"]),
    E("big", "Measurement", "PK", "Large, takes a lot of space.", ["The ___ is big."], "كبير", "kabir", "check"),
    E("small", "Measurement", "PK", "Little, takes not much space.", ["The ___ is small."], "صغير", "saghir", "check"),
    E("light", "Measurement", "PK", "Easy to lift.", ["The ___ is light."], "خفيف", "khafif", "check"),
    E("balance scale", "Measurement", "PK", "A scale with 2 sides. The heavier side goes down.", ["The ___ side goes down."], "الميزان", "al-mizan", "check", syn=["balance"]),
    E("balanced", "Measurement", "PK", "Both sides are level.", ["The scale is balanced."], "متوازن", "mutawazin", "check"),
    E("level", "Measurement", "PK", "Flat and straight, not tipped.", ["The sides are level."], "مستوي", "mustawi", "check"),
    E("full", "Measurement", "PK", "No more can go in.", ["The ___ is full."], "ممتلئ", "mumtali'", "check"),
    E("empty", "Measurement", "PK", "Nothing inside.", ["The ___ is empty."], "فارغ", "farigh", "check"),
    E("holds more", "Measurement", "PK", "More can go inside.", ["___ holds more than ___."], "يتسع أكثر", "yatasi' akthar", "check"),
    E("float", "Measurement", "PK", "Stay on top of the water.", ["The ___ floats."], "يطفو", "yatfu", "check"),
    E("sink", "Measurement", "PK", "Go down under the water.", ["The ___ sinks."], "يغرق", "yaghraq", "check"),
    E("inch", "Measurement", "G2", "A small unit of length. 12 inches = 1 foot.", ["It is ___ inches."], "بوصة", "bawsa", "check", syn=["inches", "inch (in)"]),
    E("foot", "Measurement", "G2", "12 inches. 3 feet = 1 yard.", ["It is ___ feet."], "قدم", "qadam", "check", syn=["feet", "foot (feet)", "foot (ft)", "ft"]),
    E("yard", "Measurement", "G2", "3 feet, or 36 inches.", ["It is ___ yards."], "ياردة", "yarda", "check", syn=["yards", "yd"]),
    E("pound", "Measurement", "G4", "A unit of weight: 16 ounces.", ["It is ___ pounds."], "رطل", "ratl", "check", syn=["pounds", "lb"]),
    E("gallon", "Measurement", "G4", "A big unit of capacity: 1 gallon = 4 quarts.", ["It holds ___ gallons."], "جالون", "galun", "check", syn=["gallons"]),
    E("side length", "Measurement", "G5", "How long one side is.", ["The side length is ___."], "طول الضلع", "tul ad-dil'", "check"),
    E("unit square", "Measurement", "G5", "A square with sides of 1 unit.", ["It has ___ unit squares."], "مربع الوحدة", "murabba' al-wahda", "check"),
    E("composite solid", "Measurement", "G5", "A solid made of 2 or more rectangular prisms.", ["The volume is ___ + ___ = ___."], "مجسم مركب", "mujassam murakkab", "check"),
    # Time
    E("day", "Time", "PK", "It is light; the sun is up.", ["In the day I ___."], "النهار", "an-nahar", "check",
      sense="light", default=True),
    E("day (24 hours)", "Time", "G1", "24 hours: the day and the night.", ["There are 24 hours in 1 day."], "اليوم", "al-yawm", "check",
      word="day", sense="24 hours", cue=r"24 hours"),
    E("night", "Time", "PK", "It is dark; the moon is up.", ["At night I ___."], "الليل", "al-layl", "check"),
    E("yesterday", "Time", "PK", "The day before today.", ["Yesterday I ___."], "أمس", "ams", "check"),
    E("tomorrow", "Time", "PK", "The day after today.", ["Tomorrow I will ___."], "الغد", "al-ghad", "check"),
    E("finally", "Time", "PK", "The last part.", ["Finally, ___."], "في النهاية", "fi an-nihaya", "check"),
    E("timer", "Time", "PK", "It shows how long.", ["The timer shows ___."], "مؤقت", "mu'aqqit", "check"),
    # Geometry
    E("object", "Geometry", "PK", "A thing we can hold.", ["The ___ is like a ___."], "جسم", "jism", "check"),
    E("picture", "Geometry", "PK", "A drawing or photo of a thing.", ["The picture shows ___."], "صورة", "sura", "check"),
    E("flat face", "Geometry", "PK", "A flat side of a 3D shape.", ["It has a flat face."], "وجه مسطح", "wajh musattah", "check"),
    E("almost", "Geometry", "PK", "Nearly, but not quite.", ["It is almost a ___."], "قريب من", "qarib min", "check"),
    E("make", "Geometry", "PK", "Build a new one.", ["I make a ___ with ___."], "تكوين", "takwin", "check"),
    E("build", "Geometry", "K", "Make a shape with pieces.", ["I build a ___."], "بناء", "bina'", "check"),
    E("copy", "Geometry", "PK", "Make it the same.", ["I copy the ___."], "نسخ", "naskh", "check"),
    E("fit", "Geometry", "PK", "Edges meet: no gaps.", ["The ___ fits."], "يناسب", "yunasib", "check"),
    E("cut", "Geometry", "PK", "Split it with scissors.", ["I cut it into ___."], "قص", "qass", "check"),
    E("fold", "Geometry", "PK", "Bend it so the edges meet.", ["I fold it."], "طي", "tayy", "check"),
    E("flip", "Geometry", "PK", "Turn it over.", ["I flip the ___."], "قلب", "qalb", "check"),
    E("slide", "Geometry", "PK", "Move it along.", ["I slide the ___."], "انزلاق", "inzilaq", "check"),
    E("roll", "Geometry", "PK", "Move round and round.", ["The ___ can roll."], "دحرجة", "dahraja", "check"),
    E("stack", "Geometry", "PK", "Put one on top of another.", ["The ___ can stack."], "تكديس", "takdis", "check"),
    E("print", "Geometry", "PK", "Press it in paint to make a mark.", ["The print is a ___."], "طبعة", "tab'a", "check"),
    E("composite shape", "Geometry", "G1", "A shape made of smaller shapes.", ["The ___ is made of ___ and ___."], "شكل مركب", "shakl murakkab", "check", syn=["larger shape"]),
    E("compose", "Geometry", "G1", "Join shapes to make a new shape.", ["I compose ___ and ___ to make ___."], "تركيب", "tarkib", "check"),
    E("half circle", "Geometry", "G1", "1 of 2 equal parts of a circle.", ["2 half circles make a circle."], "نصف دائرة", "nisf da'ira", "check"),
    E("degree", "Geometry", "G4", "The unit for an angle: 90° is a right angle.", ["The angle is ___ degrees."], "درجة", "daraja", "check", syn=["degrees", "°"],
      pl=[("degrees", "درجات", "darajat")]),
    E("line", "Geometry", "G4", "Straight, and goes on forever both ways.", ["___ is a line."], "مستقيم", "mustaqim", "check"),
    E("line segment", "Geometry", "G4", "A straight path with 2 endpoints.", ["___ is a line segment."], "قطعة مستقيمة", "qit'a mustaqima", "check"),
    E("ray", "Geometry", "G4", "1 endpoint; goes on forever one way.", ["___ is a ray."], "شعاع", "shu'a'", "check"),
    E("parallelogram", "Geometry", "G5", "A quadrilateral with 2 pairs of parallel sides.", ["It is a parallelogram because ___."], "متوازي الأضلاع", "mutawazi al-adla'", "check"),
    E("hierarchy", "Geometry", "G5", "A family tree of shapes.", ["A ___ is also a ___."], "تسلسل هرمي", "tasalsul harami", "check"),
    # Data
    E("belong", "Data", "PK", "It goes in the group.", ["___ belongs because ___."], "ينتمي", "yantami", "check"),
    E("another", "Data", "PK", "One more, a new one.", ["Another way is ___."], "آخر", "akhar", "check"),
    E("way", "Data", "PK", "How we sort: color, size, shape.", ["I sort a different way: by ___."], "طريقة", "tariqa", "check"),
    E("odd one out", "Data", "PK", "The one that does not belong.", ["___ is the odd one out because ___."], "المختلف عن الباقي", "al-mukhtalif 'an al-baqi", "check"),
    E("choose", "Data", "PK", "Pick the things I want.", ["I choose ___."], "اختيار", "ikhtiyar", "check"),
    E("overlap", "Data", "G5", "The middle part of a Venn diagram: in both.", ["___ goes in the overlap."], "التقاطع", "at-taqatu'", "check"),
    # Position and direction
    E("move", "Position and direction", "PK", "Go to a new place.", ["Move ___."], "تحريك", "tahrik", "check"),
    E("from here", "Position and direction", "PK", "The place I look from.", ["From here I see ___."], "من هنا", "min huna", "check"),
    E("instruction", "Position and direction", "PK", "Words that tell someone what to do.", ["My instruction is ___."], "تعليمة", "ta'lima", "check"),
    E("map", "Position and direction", "PK", "A picture that shows where places are.", ["On the map, ___ is next to ___."], "خريطة", "kharita", "check"),
    E("story map", "Position and direction", "PK", "A map of where a character goes.", ["First ___ goes to ___."], "خريطة القصة", "kharitat al-qissa", "check"),
    E("route", "Position and direction", "PK", "The way you go.", ["The route goes past ___."], "مسار", "masar", "check"),
    E("model", "Position and direction", "PK", "A small copy we build.", ["My model shows ___."], "نموذج", "namudhaj", "check"),
    # Algebra and patterns
    E("again", "Algebra and patterns", "PK", "One more time.", ["___ comes again."], "مرة أخرى", "marra ukhra", "check"),
    E("repeat", "Algebra and patterns", "PK", "Happen again.", ["___ repeats."], "تكرار", "takrar", "check"),
    E("the part that repeats", "Algebra and patterns", "PK", "The bit we say again.", ["The part that repeats is ___."], "الجزء المتكرر", "al-juz' al-mutakarrir", "check"),
    E("continue", "Algebra and patterns", "PK", "Keep it going.", ["I continue the pattern: ___."], "إكمال", "ikmal", "check"),
    E("finish", "Algebra and patterns", "PK", "Make it to the end.", ["I finish with ___."], "إنهاء", "inha'", "check"),
    E("spotty", "Algebra and patterns", "PK", "Lots of spots.", ["It is spotted."], "منقط", "munaqqat", "check"),
    E("stripy", "Algebra and patterns", "PK", "Lots of stripes.", ["It is striped."], "مخطط", "mukhattat", "check"),
    E("alternate", "Algebra and patterns", "G4", "Take turns: odd, even, odd, even.", ["The ___ alternate: ___, ___, ___."], "تبادل", "tabadul", "check"),
    E("feature", "Algebra and patterns", "G4", "Something you notice that the rule does not say.", ["A feature is ___."], "ميزة", "miza", "check"),
    E("corresponding", "Algebra and patterns", "G5", "In the same place in both patterns.", ["___ and ___ are corresponding terms."], "متناظر", "mutanazir", "check"),
    E("arrangement", "Counting", "PK", "The way we lay them out.", ["My arrangement shows ___."], "تنظيم", "tanzim", "check"),
    E("10 times", "Multiply and divide", "G4", "10 copies of it: each digit moves one place to the left.", ["___ is 10 times ___."], "عشرة أمثال", "'asharat amthal", "check"),
    E("point", "Geometry", "G4", "An exact place, shown with a dot.", ["Point ___ is on the line."], "نقطة", "nuqta", "check", syn=["points", "endpoint"],
      pl=[("points", "نقاط", "niqat")]),
    # Problem solving
    E("cube number", "Multiply and divide", "G5", "A number times itself 3 times: 2 × 2 × 2 = 8.", ["___ is a cube number because ___ × ___ × ___ = ___."], "عدد مكعب", "'adad muka''ab", "check",
      syn=["cube numbers"]),
    E("cubed", "Multiply and divide", "G5", "Multiplied by itself 3 times: 2 cubed = 2 × 2 × 2.", ["___ cubed is ___ × ___ × ___ = ___."], "تكعيب", "tak'ib", "check",
      syn=["to the power of 3"]),
    E("negative number", "Counting", "G5", "A number less than 0, like −3.", ["___ is a negative number because it is less than 0."], "عدد سالب", "'adad salib", "check",
      syn=["negative numbers", "negative"]),
    E("substitute", "Algebra and patterns", "G5", "Put a number in place of a letter.", ["I substitute ___ for ___: ___."], "تعويض", "ta'wid", "check",
      syn=["substitution"]),
    E("formula", "Algebra and patterns", "G5", "A rule written with letters, like A = l × w.", ["The formula is ___."], "صيغة", "sigha", "check",
      pl=[("formulas", "صيغ", "siyagh")]),
    E("recipe", "Measurement", "G5", "A list of ingredients and steps to make food.", ["The recipe needs ___."], "وصفة", "wasfa", "check"),
    E("ingredient", "Measurement", "G5", "One thing that goes into a recipe.", ["One ingredient is ___."], "مكوّن", "mukawwin", "check",
      pl=[("ingredients", "مكوّنات", "mukawwinat")]),
    E("ratio", "Multiply and divide", "G5", "Compares two amounts: for every 2 red, 3 blue.", ["For every ___ there are ___."], "نسبة", "nisba", "check"),
    E("proportion", "Multiply and divide", "G5", "A part compared with the whole, or two equal ratios.", ["___ out of ___ is the proportion."], "تناسب", "tanasub", "check"),
    E("scale (drawing)", "Measurement", "G5", "How a drawing or map size compares with the real size: 1 cm to 1 m.", ["1 cm on the drawing is ___ in real life."], "مقياس الرسم", "miqyas ar-rasm", "check",
      word="scale", sense="drawing", cue=r"drawing|map|plan|real (size|life|length)", syn=["scale drawing"]),
    E("similar", "Geometry", "G5", "The same shape, a different size: all sides scaled the same.", ["___ and ___ are similar because ___."], "متشابه", "mutashabih", "check",
      syn=["similar shapes"], pl=[("similar shapes", "أشكال متشابهة", "ashkal mutashabiha")]),
    E("of", "Multiply and divide", "G1", "Times: 1/2 of 6 is 1/2 × 6.", ["___ of ___ is ___."], "من", "min", "check"),
    E("because", "Problem solving", "PK", "The reason why.", ["I know because ___."], "لأن", "li'anna", "check"),
    E("notice", "Problem solving", "PK", "Look and see.", ["I notice ___."], "ملاحظة", "mulahaza", "check"),
    E("mistake", "Problem solving", "PK", "Something is wrong.", ["The mistake is ___."], "خطأ", "khata'", "check"),
    # ------------------------------------------------------------------ Time, circles and the last words with no Arabic (audit 25 Dec, QA-1)
    E("month", "Time", "K", "1 of the 12 parts of a year.", ["The month is ___."], "شهر", "shahr", "check", syn=["months"]),
    E("year", "Time", "K", "12 months, or 365 days.", ["There are 12 months in a ___."], "سنة", "sana", "check", syn=["years"]),
    E("week", "Time", "K", "7 days.", ["There are 7 days in a ___."], "أسبوع", "usbu'", "check", syn=["weeks"]),
    E("calendar", "Time", "K", "It shows the days of a month.", ["The calendar shows ___."], "تقويم", "taqwim", "check"),
    E("start time", "Time", "G2", "When it begins.", ["The start time is ___."], "وقت البداية", "waqt al-bidaya", "check"),
    E("end time", "Time", "G2", "When it finishes.", ["The end time is ___."], "وقت النهاية", "waqt an-nihaya", "check"),
    E("duration", "Time", "G2", "How long it takes.", ["The duration is ___."], "مدة", "mudda", "check"),
    E("leap year", "Time", "G2", "A year with 366 days: February has 29 days.", ["A leap year has ___ days."], "سنة كبيسة", "sana kabisa", "check"),
    E("24-hour clock", "Time", "G3", "Counts the hours of the day from 00 to 23.", ["On the 24-hour clock it is ___."], "نظام 24 ساعة", "nizam 24 sa'a", "check"),
    E("midnight", "Time", "G3", "12 a.m., 00:00 on the 24-hour clock.", ["Midnight is ___."], "منتصف الليل", "muntasaf al-layl", "check"),
    E("noon", "Time", "G3", "12 p.m., 12:00 on the 24-hour clock.", ["Noon is ___."], "الظهر", "az-zuhr", "check"),
    E("schedule", "Time", "G4", "A table of times.", ["The schedule shows ___."], "جدول المواعيد", "jadwal al-mawa'id", "check"),
    E("leave", "Time", "G4", "Go from a stop.", ["It leaves at ___."], "يغادر", "yughadir", "check"),
    E("arrive", "Time", "G4", "Get to a stop.", ["It arrives at ___."], "يصل", "yasil", "check"),
    E("equilateral triangle", "Geometry", "G3", "3 equal sides.", ["It is an equilateral triangle: 3 equal sides."], "مثلث متساوي الأضلاع", "muthallath mutasawi al-adla'", "check"),
    E("isosceles triangle", "Geometry", "G3", "2 equal sides.", ["It is an isosceles triangle: 2 equal sides."], "مثلث متساوي الساقين", "muthallath mutasawi as-saqayn", "check"),
    E("scalene triangle", "Geometry", "G3", "No equal sides.", ["It is a scalene triangle: no equal sides."], "مثلث مختلف الأضلاع", "muthallath mukhtalif al-adla'", "check"),
    E("base angles", "Geometry", "G5", "The 2 equal angles of an isosceles triangle.", ["The base angles are ___."], "زاويتا القاعدة", "zawiyata al-qa'ida", "check"),
    E("radius", "Geometry", "G5", "A line from the center to the edge of a circle.", ["The radius is ___."], "نصف القطر", "nisf al-qutr", "check"),
    E("diameter", "Geometry", "G5", "A line from edge to edge through the center.", ["The diameter is ___."], "قطر", "qutr", "check"),
    E("circumference", "Geometry", "G5", "The distance all the way around the edge of a circle.", ["The circumference is ___."], "محيط الدائرة", "muhit ad-da'ira", "check"),
    E("sector", "Geometry", "G5", "One part (slice) of a pie chart.", ["The sector is ___ degrees."], "قطاع دائري", "qita' da'iri", "check", syn=["sectors"]),
    E("protractor", "Geometry", "G4", "A tool to measure and draw angles.", ["I measure with a ___."], "منقلة", "minqala", "check"),
    E("scale factor", "Geometry", "G5", "The number we multiply every side by.", ["The scale factor is ___."], "معامل القياس", "mu'amil al-qiyas", "check"),
    E("enlarge", "Geometry", "G5", "Make bigger, the same shape.", ["I enlarge by ___."], "يكبّر", "yukabbir", "check"),
    E("original", "Geometry", "G5", "The shape we start with.", ["The original is ___."], "الشكل الأصلي", "ash-shakl al-asli", "check"),
    E("customary units", "Measurement", "G5", "Feet, inches, pounds, ounces, gallons, pints.", ["I use customary units: ___."], "وحدات عرفية", "wahdat 'urfiyya", "check"),
    E("ounce", "Measurement", "G5", "16 ounces = 1 pound (lb).", ["It weighs ___ ounces."], "أونصة", "unsa", "check", syn=["ounces", "oz"]),
    E("pint", "Measurement", "G5", "8 pints = 1 gallon.", ["It holds ___ pints."], "باينت", "baynt", "check", syn=["pints"]),
    E("reason", "Problem solving", "G5", "Explain why with math.", ["My reason is ___."], "يبرر", "yubarrir", "check", sense="explain", cue=r"explain"),
    E("reason (why)", "Problem solving", "G5", "Why it is true.", ["My reason is ___."], "سبب", "sabab", "check", word="reason", sense="why", default=True),
    E("example", "Problem solving", "G5", "One case that shows an idea.", ["An example is ___."], "مثال", "mithal", "check"),
    E("always / sometimes / never", "Problem solving", "G5", "True every time / some times / no times.", ["It is ___ true."], "كل مرة / بعض المرات / ولا مرة", "kull marra / ba'd al-marrat / wala marra", "check"),
    A("equilateral", "equilateral triangle", "متساوي الأضلاع", "mutasawi al-adla'"),
    A("isosceles", "isosceles triangle", "متساوي الساقين", "mutasawi as-saqayn"),
    A("bond to 10", "number bond", "رابطة عددية للعشرة", "rabita 'adadiyya lil-'ashara"),
    A("number bond to 10", "number bond", "رابطة عددية للعشرة", "rabita 'adadiyya lil-'ashara"),
    A("bond to 100", "number bond", "رابطة عددية للمئة", "rabita 'adadiyya lil-mi'a"),
    A("groups of 2", "equal groups", "مجموعات من اثنين", "majmu'at min ithnayn"),
    A("groups of 3", "equal groups", "مجموعات من ثلاثة", "majmu'at min thalatha"),
    A("groups of 5", "equal groups", "مجموعات من خمسة", "majmu'at min khamsa"),
    A("multiple of 2", "multiple", "مضاعف الاثنين", "muda'af al-ithnayn"),
    A("multiple of 3", "multiple", "مضاعف الثلاثة", "muda'af ath-thalatha"),
    A("multiple of 50", "multiple", "مضاعف الخمسين", "muda'af al-khamsin"),
    A("count in 2s", "skip count", "العدّ القفزي بمقدار اثنين", "al-'add al-qafzi bi-miqdar ithnayn"),
    A("count in 3s", "skip count", "العدّ القفزي بمقدار ثلاثة", "al-'add al-qafzi bi-miqdar thalatha"),
    A("count in 5s", "skip count", "العدّ القفزي بمقدار خمسة", "al-'add al-qafzi bi-miqdar khamsa"),
    A("count in 50s", "skip count", "العدّ القفزي بمقدار خمسين", "al-'add al-qafzi bi-miqdar khamsin"),
    A("count in 2s, 5s, 10s", "skip count", "العدّ القفزي بمقدار اثنين أو خمسة أو عشرة", "al-'add al-qafzi bi-miqdar ithnayn aw khamsa aw 'ashara"),
    A("50 more / 50 less", "1 more", "أكثر بخمسين · أقل بخمسين", "akthar bi-khamsin · aqall bi-khamsin"),
    A("add 20", "add", "جمع عشرين", "jam' 'ishrin"),
    A("subtract 30", "subtract", "طرح ثلاثين", "tarh thalathin"),
    A("multiply by 10", "multiply", "الضرب في عشرة", "ad-darb fi 'ashara"),
    A("divide by 10", "divide", "القسمة على عشرة", "al-qisma 'ala 'ashara"),
    A("divide by 100", "divide", "القسمة على مئة", "al-qisma 'ala mi'a"),
    A("10 times the size", "times as many", "عشرة أمثال", "'asharat amthal"),
    A("scale drawing", "scale (drawing)", "رسم بمقياس", "rasm bi-miqyas"),
    A("scalene", "scalene triangle", "مختلف الأضلاع", "mukhtalif al-adla'"),
    A("degrees (°)", "degree", "درجات", "darajat"),
    A("ounce (oz)", "ounce", "أونصة", "unsa"),
]

# ---------------------------------------------------------------- Arabic for other forms
# Synonyms and forms students meet whose Arabic is NOT the parent term's word (A rows, in the bank so a "check" reaches
# the decisions page). The English still standardizes to the parent: standard("plus") is "add".
BANK += [
    A("plus", "add", "زائد", "za'id", "sure"), A("+", "add", "زائد", "za'id", "sure"),
    A("minus", "subtract", "ناقص", "naqis", "sure"), A("−", "subtract", "ناقص", "naqis", "sure"),
    A("join", "add", "ضمّ", "damm"), A("put together", "add", "ضمّ", "damm"),
    A("more than", "greater than", "أكثر من", "akthar min", "sure"),
    A("multiple of 100", "multiple of 10", "مضاعف المئة", "muda'af al-mi'a"),
    A("multiple of 1,000", "multiple of 10", "مضاعف الألف", "muda'af al-alf"),
    A("next ten", "multiple of 10", "العشرة التالية", "al-'ashara at-taliya"), A("next 10", "multiple of 10", "العشرة التالية", "al-'ashara at-taliya"),
    A("the other part", "part", "الجزء الآخر", "al-juz' al-akhar", "sure"),
    A("how many more", "difference", "كم يزيد", "kam yazid"), A("how much more", "difference", "كم يزيد", "kam yazid"), A("how many fewer", "difference", "كم ينقص", "kam yanqus"),
    A("complement", "number bond", "العدد المكمّل", "al-'adad al-mukammil"),
    A("make 10", "number bond", "تكوين العشرة", "takwin al-'ashara"), A("make a ten", "number bond", "تكوين العشرة", "takwin al-'ashara"),
    A("line up", "column method", "محاذاة الأرقام", "muhadhat al-arqam"),
    A("number sentence", "equation", "جملة عددية", "jumla 'adadiyya"),
    A("multi-step", "two-step", "متعدد الخطوات", "muta'addid al-khutuwat"),
    A("one step at a time", "two-step", "خطوة خطوة", "khutwa khutwa"),
    A("missing number", "unknown", "العدد المفقود", "al-'adad al-mafqud", "sure"),
    A("first common multiple", "common multiple", "المضاعف المشترك الأصغر", "al-muda'af al-mushtarak al-asghar"),
    A("common", "common multiple", "مشترك", "mushtarak", "sure"),
    A("share equally", "divide", "التوزيع بالتساوي", "at-tawzi' bit-tasawi"), A("split equally", "divide", "التوزيع بالتساوي", "at-tawzi' bit-tasawi"),
    A("how many groups", "divide", "كم مجموعة", "kam majmu'a"),
    A("how many times as many", "times as many", "كم مرة", "kam marra"),
    A("equal area", "equal parts", "مساحات متساوية", "masahat mutasawiya"),
    A("equal intervals", "interval", "فترات متساوية", "fatarat mutasawiya"), A("equal divisions", "interval", "فترات متساوية", "fatarat mutasawiya"),
    A("whole number part", "mixed number", "الجزء الصحيح", "al-juz' as-sahih"),
    A("fraction part", "mixed number", "الجزء الكسري", "al-juz' al-kasri"),
    A("equivalent", "equivalent fractions", "متكافئ", "mutakafi'", "sure"),
    A("fraction family", "equivalent fractions", "عائلة الكسور", "'a'ilat al-kusur"),
    A("heavy", "mass", "ثقيل", "thaqil", "sure"), A("heavier", "mass", "أثقل", "athqal", "sure"), A("lighter", "mass", "أخف", "akhaff", "sure"),
    A("price", "cost", "السعر", "as-si'r", "sure"),
    A("solid", "3D shape", "مجسم", "mujassam"),
    A("curved", "curved surface", "منحني", "munhani"),
    A("in", "inside", "في", "fi", "sure"),
    A("left side", "to the left", "الجهة اليسرى", "al-jiha al-yusra", "sure"),
    A("right side", "to the right", "الجهة اليمنى", "al-jiha al-yumna", "sure"),
    A("x-axis", "axis", "محور السينات", "mihwar as-sinat", "sure"), A("y-axis", "axis", "محور الصادات", "mihwar as-sadat", "sure"),
    A("x-coordinate", "coordinates", "الإحداثي السيني", "al-ihdathi as-sini"), A("y-coordinate", "coordinates", "الإحداثي الصادي", "al-ihdathi as-sadi"),
    A("growing pattern", "pattern", "نمط متزايد", "namat mutazayid"),
    A("function", "rule", "الدالة", "ad-dalla"),
    A("corresponding terms", "term", "الحدود المتناظرة", "al-hudud al-mutanazira"),
    A("braces", "parentheses", "الحاصرتان", "al-hasiratan"),
    A("priority", "order of operations", "الأولوية", "al-awlawiyya"),
    A("not enough tens", "not enough", "عشرات غير كافية", "'asharat ghayr kafiya"),
    A("about", "estimate", "حوالي", "hawali", "sure"),
    A("nearest", "round", "الأقرب", "al-aqrab", "sure"),
    A("equal", "equal to", "متساوي", "mutasawi", "sure"),
    A("group of 10", "ten", "مجموعة من عشرة", "majmu'a min 'ashara"), A("groups of 10", "ten", "مجموعات من عشرة", "majmu'at min 'ashara"),
    A("without counting", "subitize", "بدون عدّ", "bidun 'add"),
    A("in order", "order", "بالترتيب", "bit-tartib", "sure"),
    A("endpoint", "point", "نقطة النهاية", "nuqtat an-nihaya"),
    A("piece", "part", "قطعة", "qit'a", "sure"),
    A("negative", "negative number", "سالب", "salib"),
]
for _e in BANK:
    if _e["alias_of"]:
        _p = next(p for p in BANK if p["term"] == _e["alias_of"])
        _e["strand"], _e["grade"] = _p["strand"], _p["grade"]

# Synonyms and forms that take the parent's Arabic word as it is (explicit: nothing else borrows a term's Arabic).
# The value is the bank term, or "word (sense)" for one sense of a word with two meanings.
AR_SAME = {
    "same amount": "same (number)", "same number": "same (number)",
    "ten fewer": "10 less", "10 fewer": "10 less", "comes next": "next", "one hundred ___": "one hundred",
    "in between": "between", "count forward": "count on", "count backward": "count back",
    "count in 2s": "skip count", "count in 3s": "skip count", "count in 5s": "skip count", "count in 10s": "skip count",
    "subitise": "subitize", "biggest": "greatest", "largest": "greatest", "tick": "mark", "tick mark": "mark", "gap": "interval",
    "midpoint": "halfway", "the middle": "halfway", "represents": "represent", "stands for": "represent",
    "split": "partition", "break apart": "partition", "decompose": "partition", "regroup": "exchange",
    "place holder": "placeholder", "placeholder zero": "placeholder", "round to the nearest": "round (number)",
    ">": "greater than", "<": "less than", "is equal to": "equal to", "equals": "equal to", "=": "equal to",
    "roman numeral": "Roman numerals", "sum": "total", "in total": "total", "in all": "total", "altogether": "total",
    "all together": "total", "take away": "subtract", "less": "fewer",
    "remaining": "left (remaining)", "left over": "left (remaining)", "spare": "left (remaining)", "the rest": "left (remaining)",
    "bond": "number bond", "bond to 10": "number bond", "bond to 100": "number bond", "number bond to 10": "number bond",
    "across a 10": "cross a ten", "across a ten": "cross a ten", "bridge 10": "cross a ten",
    "mental math": "mental", "in your head": "mental", "two steps": "two-step",
    "times": "multiply", "×": "multiply", "multiply by 3": "multiply", "groups of": "equal groups", "groups of 3": "equal groups",
    "times-table": "times table", "multiplication table": "multiplication chart", "times table square": "multiplication chart",
    "multiple of 2": "multiple", "multiple of 3": "multiple", "turnaround": "commutative", "prime": "prime number",
    "composite": "composite number", "÷": "divide", "r": "remainder", "dmsb": "long division",
    "times as large": "times as many", "times the size": "times as many", "10 times the size": "times as many",
    "dirham": "dirhams", "dh": "dirhams", "riyal": "riyals", "qr": "riyals", "bill": "note", "dirham (dh)": "dirhams",
    "dirhams (dh)": "dirhams", "riyal (qr)": "riyals", "riyals (qr)": "riyals", "percentage": "percent",
    "2d shape": "2D shape", "flat shape": "2D shape", "2-d shape": "2D shape",
    "3d shape": "3D shape", "solid shape": "3D shape", "3-d shape": "3D shape",
    "straight side": "side", "cuboid": "rectangular prism", "acute": "acute angle", "obtuse": "obtuse angle",
    "tally": "tally chart", "on top of": "above", "under": "below", "turn left": "to the left", "turn right": "to the right",
    "forward": "forward", "backward": "backward", "counterclockwise": "counterclockwise", "counter-clockwise": "counterclockwise",
    "anti-clockwise": "counterclockwise", "three quarter turn": "three-quarter turn", "whole turn": "full turn",
    "brackets": "parentheses", "0": "zero", "closer": "closer to", "start, end": "start and end", "units digit": "ones digit",
    "one-tenth the size": "one tenth", "tall": "long", "taller": "longer", "longest": "tallest",
    "measure the same as": "same length", "balance": "balance scale",
    "inches": "inch", "inch (in)": "inch", "feet": "foot", "foot (feet)": "foot", "foot (ft)": "foot", "ft": "foot",
    "yards": "yard", "yd": "yard", "pounds": "pound", "lb": "pound", "gallons": "gallon", "larger shape": "composite shape",
    "°": "degree", "how long": "elapsed time", "vertex (vertices)": "vertex",
    "meter (m)": "meter", "centimeter (cm)": "centimeter", "millimeter (mm)": "millimeter", "kilometer (km)": "kilometer",
    "gram (g)": "gram", "kilogram (kg)": "kilogram", "liter (l)": "liter", "milliliter (ml)": "milliliter",
    "pictogram": "picture graph", "pictograms": "picture graph", "bar chart": "bar graph", "dot plot": "line plot",
    "hundred chart": "hundred square", "100 chart": "hundred square", "counterclockwise turn": "counterclockwise",
    "rectilinear": "rectilinear shape", "mirror line": "line of symmetry", "substitution": "substitute", "scale drawing": "scale (drawing)", "cube numbers": "cube number", "negative numbers": "negative number",
    "to the power of 3": "cubed", "rest": "left (remaining)",
    "1st": "first (position)", "2nd": "second (position)", "3rd": "third (position)", "4th": "fourth (position)",
    "5th": "fifth (position)", "6th": "sixth (position)", "7th": "seventh (position)", "8th": "eighth (position)",
    "9th": "ninth (position)", "10th": "tenth (position)",
}
for _w in ["bond to 10", "number bond to 10", "bond to 100", "groups of 2", "groups of 3", "groups of 5", "multiple of 2", "multiple of 3", "multiple of 50", "count in 2s", "count in 3s", "count in 5s", "count in 50s", "count in 2s, 5s, 10s", "50 more / 50 less", "add 20", "subtract 30", "multiply by 10", "divide by 10", "divide by 100", "10 times the size", "scale drawing"]: AR_SAME.pop(_w, None)      # own Arabic (D30)

# PK4 and K say a simpler word for some terms (README "Fixed math words"); entry(term)["early"] gives it.
EARLY = {"count on": "count forward", "count back": "count backward", "subtract": "take away", "vertex": "corner",
         "1 more": "1 more", "equal to": "the same as", "greater than": "more than"}
for _e in BANK:
    _e["early"] = EARLY.get(_e["term"])

# Words that only mean something with their lesson's picture (sentence words, not math terms): unknown_terms skips them.
NOT_TERMS = {"all", "both", "full", "jump", "arrangement", "feature", "adjust", "added", "needed", "interpret", "alternate",
             "not enough", "not enough tens", "no tens", "not equal", "stays the same", "start, end", "first number",
             "last number", "closer to", "closer", "about", "ascending", "descending", "overlap",
             "greatest place", "pair", "digit sum", "ones digit", "units digit", "comma", "compare the wholes", "corresponding"}

# ---------------------------------------------------------------- lookup
_IRREG = {"vertices": "vertex", "axes": "axis", "halves": "half", "children": "child", "parentheses": "parentheses",
          "ones": "ones", "tens": "tens", "hundreds": "hundreds", "thousands": "thousands", "dirhams": "dirhams", "riyals": "riyals", "coordinates": "coordinates", "data": "data", "less": "less"}


def _norm(s):
    s = str(s or "")
    s = re.sub(r"<[a-zA-Z/][^>]*>", "", s)          # HTML tags only, so "< and >" survives
    s = s.replace("&gt;", ">").replace("&lt;", "<").replace("&amp;", "&").replace("’", "'").replace("‘", "'")
    s = s.strip().lower()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"^(a|an|the)\s+", "", s)
    s = s.strip(" .,:;?!")
    return s


_INDEX = {}      # normalized word -> entry (term, syn, keep, avoid)
_PRIMARY = {}    # normalized term -> entry


def _add(k, e, primary=False):
    k = _norm(k)
    if not k: return
    if primary: _PRIMARY[k] = e
    _INDEX.setdefault(k, e)


_TERMS = [e for e in BANK if not e["alias_of"]]   # the English terms (A rows are Arabic-only forms)
for _e in _TERMS:
    _add(_e["term"], _e, True)
_AVOIDS = {_norm(a) for e in _TERMS for a in e["avoid"]}
for _e in _TERMS:                                  # a word with two senses: the bare word finds its default (or first) sense
    if _e["word"] != _e["term"] and (_e["default"] or _norm(_e["word"]) not in _INDEX): _INDEX[_norm(_e["word"])] = _e
for _e in _TERMS:
    for _k in _e["syn"] + _e["keep"] + _e["avoid"]:
        _add(_k, _e)
# a primary term always wins over another entry's synonym of the same spelling
_INDEX.update(_PRIMARY)

# number patterns: "count in 4s", "multiple of 7", "add 20", "bond to 20", "10 more", "groups of 5"
_PATTERNS = [
    (r"^count in [\d,]+s$", "skip count"),
    (r"^multiple of (10|100|1,?000)$", "multiple of 10"),
    (r"^multiples? of [\d,]+$", "multiple"),
    (r"^(add|plus) [\d,]+$", "add"),
    (r"^(subtract|minus|take away) [\d,]+$", "subtract"),
    (r"^(number )?bonds? (to|of) [\d,]+$", "number bond"),
    (r"^groups? of [\d,]+$", "equal groups"),
    (r"^[\d,]+ times table$", "times table"),
    (r"^multiply by [\d,]+$", "multiply"),
    (r"^divide by [\d,]+$", "divide"),
    (r"^[\d,]+ (more|less|fewer)$", None),       # handled below
]


def _strip_sign(k):
    # "add +", "subtract −", "greater than (>)", "+ plus", "= is equal to"
    k = re.sub(r"\s*\([<>=+−×÷-]\)\s*$", "", k)
    k = re.sub(r"^[<>=+−×÷]\s+", "", k)
    k = re.sub(r"\s+[<>=+−×÷]$", "", k)
    return k.strip()


def _singular(k):
    if k in _IRREG: return [_IRREG[k]]
    out = []
    if k.endswith("ies"): out.append(k[:-3] + "y")
    if k.endswith("ices"): out.append(k[:-4] + "ex")
    if k.endswith("es"): out.append(k[:-2])
    if k.endswith("s") and not k.endswith("ss"): out.append(k[:-1])
    # plural on the first word of a phrase: "factors pair" is rare, but "numbers lines" never; try last word only
    return out


def entry(term):
    """The bank entry (a dict) for an English term, a synonym or a plural, or None."""
    k = _norm(term)
    if not k: return None
    for cand in (k, _strip_sign(k)):
        if cand in _INDEX: return _INDEX[cand]
        for s in _singular(cand):
            if s in _INDEX: return _INDEX[s]
        for pat, to in _PATTERNS:
            if re.match(pat, cand):
                if to is None:
                    m = re.match(r"^([\d,]+) (more|less|fewer)$", cand)
                    n, w = m.group(1), m.group(2)
                    if n in ("1", "10"): return _INDEX[n + (" more" if w == "more" else " less")]
                    return _INDEX["more" if w == "more" else "fewer"]
                return _INDEX[_norm(to)]
    # "a/b" pairs like "before · after", "numerator / denominator": the first part's entry
    parts = [p for p in re.split(r"\s*[·/]\s*|\s*,\s*| and ", k) if p]
    if len(parts) > 1:
        for p in parts:
            e = entry(p)
            if e: return e
    return None


# ---------------------------------------------------------------- Arabic lookup (exact)
# The Arabic comes only from the whole chip: a bank term, "word (sense)", a plural listed in pl, an A row, an AR_SAME
# alias, a number pattern (_PATTERNS), or a chip that names 2 or more such words ("before · after", "hundreds, tens, ones").
# No part of a chip, and no English synonym, ever lends its Arabic to the whole chip.
_AR = {}         # normalized key -> [target, ...]; more than one target = a word with two meanings


def _ar_add(k, t):
    k = _norm(k)
    if not k: return
    lst = _AR.setdefault(k, [])
    if not any(x is t for x in lst): lst.append(t)


for _e in BANK:
    _ar_add(_e["term"], _e)
    if _e["sense"]:
        _ar_add(_e["word"], _e)
        _ar_add(f'{_e["word"]} ({_e["sense"]})', _e)
    for _p, _a, _t in _e["pl"]:
        _ar_add(_p, dict(_e, term=_p, ar=_a, tr=_t, sense=None, cue=None, pl=[]))
for _k, _v in AR_SAME.items():
    for _t in _AR[_norm(_v)]:
        _ar_add(_k, _t)
SENSES = {w: [t["sense"] for t in ts] for w, ts in _AR.items() if len(ts) > 1}   # word -> its senses


def _split_sense(k):
    """'left (direction)' -> ('left', 'direction') when that is a known sense, else (k, None)."""
    m = re.match(r"^(.*?)\s*\(([^()]+)\)$", k)
    if m and m.group(2).strip() in SENSES.get(m.group(1).strip(), []): return m.group(1).strip(), m.group(2).strip()
    return k, None


def label(term):
    """The chip as students see it: 'left (direction)' -> 'left' (the sense picks the Arabic, it is not shown)."""
    w, s = _split_sense(_norm(term))
    if not s: return term
    return re.sub(r"\s*\([^()]+\)\s*$", "", str(term))


def _pick(k, ts, meaning="", senses=None):
    if len(ts) == 1: return ts[0]
    want = (senses or {}).get(k)
    if want:
        for t in ts:
            if t["sense"] == want: return t
    m = str(meaning or "").lower()
    for t in ts:
        if t["cue"] and m and re.search(t["cue"], m, re.I): return t
    for t in ts:
        if t["default"]: return t
    return None                                    # two meanings and nothing says which: no Arabic (see ambiguous())


def _lookup(k, meaning="", senses=None):
    """The target for one whole normalized key, or None."""
    w, s = _split_sense(k)
    if s: return _pick(w, _AR[w], meaning, {w: s})
    for cand in dict.fromkeys((k, _strip_sign(k))):
        if cand in _AR: return _pick(cand, _AR[cand], meaning, senses)
        for sg in _singular(cand):
            if sg in _AR: return _pick(sg, _AR[sg], meaning, senses)
        for pat, to in _PATTERNS:
            if re.match(pat, cand):
                if to is None:
                    n, w2 = re.match(r"^([\d,]+) (more|less|fewer)$", cand).groups()
                    to = (n + (" more" if w2 == "more" else " less")) if n in ("1", "10") else ("more" if w2 == "more" else "fewer")
                return _pick(_norm(to), _AR[_norm(to)], meaning, senses)
    return None


def resolve(term, meaning="", senses=None):
    """(arabic, translit) for a chip, or None. meaning: the chip's meaning in the lesson (picks a sense by its cue);
    senses: the lesson's {word: sense} choices (L["senses"])."""
    k = _norm(term)
    if not k: return None
    t = _lookup(k, meaning, senses)
    if t: return t["ar"], t["tr"]
    if _more(k, meaning): return _more(k, meaning)
    parts = [p for p in re.split(r"\s*[·/]\s*|\s*,\s*", k) if p]
    if len(parts) > 1:
        mparts = [p for p in re.split(r"\s*[·/]\s*", _norm(meaning))] if meaning else []
        got = []
        for i, p in enumerate(parts):
            pm = mparts[i] if len(mparts) == len(parts) else meaning
            t = _lookup(_norm(p), pm, senses)
            if not t: return None                  # every part must be a known word, or no Arabic at all
            got.append(t)
        got = [t for i, t in enumerate(got) if i == 0 or t["ar"] != got[i - 1]["ar"]]   # "left / spare": one الباقي
        return " · ".join(t["ar"] for t in got), " · ".join(t["tr"] for t in got)
    return None


# Key words with their Arabic but no bank entry of their own (wordbank_more.json, 25 Dec 2026): the whole chip, exactly.
# A word with a cue gets its Arabic only when the chip's meaning has the cue ("net" the folded shape, "past" the hour).
_MORE = {_norm(r["word"]): r for r in json.loads((Path(__file__).parent / "wordbank_more.json").read_text(encoding="utf-8"))}


def _more(k, meaning=""):
    r = _MORE.get(k)
    return (r["ar"], r["tr"]) if r and (not r.get("cue") or re.search(r["cue"], str(meaning or ""), re.I)) else None


def ar(term, meaning="", senses=None):
    """Arabic school word for a whole chip (term, explicit alias, listed plural, or "a · b"), or None.
    A word with two meanings ("left") needs a sense: "left (direction)", senses={"left": "direction"}, or a meaning
    that matches a sense's cue; see resolve()."""
    r = resolve(term, meaning, senses)
    return r[0] if r else None


def translit(term, meaning="", senses=None):
    """English-letter transliteration of the Arabic word (key words only), or None. Same lookup as ar()."""
    r = resolve(term, meaning, senses)
    return r[1] if r else None


def ambiguous(L):
    """Chips in lesson L that name a word with two meanings and get no Arabic because nothing picks the sense."""
    out = []
    for v in (L.get("intro") or {}).get("vocab") or []:
        t, m = (v[0], v[1] if len(v) > 1 else "") if isinstance(v, (list, tuple)) else (v, "")
        k = _norm(t)
        if k in SENSES and resolve(t, m, L.get("senses")) is None: out.append(t)
    return out


def standard(term):
    """The preferred English term for this word, or None if the bank does not know it."""
    e = entry(term)
    return e["word"] if e else None


def is_avoid(term):
    """True if this word is on an entry's avoid list (a word we do not use for that idea)."""
    k = _norm(term)
    return k in _AVOIDS                             # any entry's avoid list ("opposite" for inverse, though opposite is a word too)


def _gidx(g):
    g = GRADE_NAME.get(g, g)
    return GRADES.index(g) if g in GRADES else len(GRADES)


def frames(grade, only=False):
    """[(term, frame), ...] for every term first used in this grade or before (only=True: this grade only)."""
    gi = _gidx(grade)
    return [(e["word"], f) for e in _TERMS for f in e["frames"]
            if (_gidx(e["grade"]) == gi if only else _gidx(e["grade"]) <= gi)]


def terms(grade=None, strand=None):
    """Bank entries, optionally only those first used by this grade and/or in this strand."""
    out = _TERMS
    if grade is not None: out = [e for e in out if _gidx(e["grade"]) <= _gidx(grade)]
    if strand is not None: out = [e for e in out if e["strand"] == strand]
    return out


def unknown_terms(L):
    """Vocab terms in lesson L (intro.vocab) that the bank does not know (sentence-only words in NOT_TERMS are skipped)."""
    out = []
    for v in (L.get("intro") or {}).get("vocab") or []:
        t = v[0] if isinstance(v, (list, tuple)) else v
        if _norm(t) in NOT_TERMS: continue
        if entry(t) is None: out.append(t)
    return out


def checks():
    """Entries whose Arabic word the teacher should confirm."""
    return [e for e in BANK if e["conf"] == "check"]


RULES = """## Rules for teacher notes and slides
1. Use the bank's term every time, in every grade. If a problem uses another word (sum, altogether, in all), read it, then say the bank's term.
2. Steps are short imperative sentences, one action each, about 12 words or fewer: "Count the groups." Not "Now we are going to count the groups."
3. Teach a term with its kid definition, word for word, the same in every grade. Show it with a picture or gesture.
4. Students speak in the sentence frames. Rehearse: choral, partner, on your own.
5. PK4 and K say the simpler word in the Early column (count forward, take away, corner); the bank term starts in Grade 1.
6. Grade 3 may say "the top number" and "the bottom number" beside numerator and denominator; from Grade 4 use numerator and denominator.
7. Arabic: show the Arabic word and its English-letter form for key terms only (the vocab chips), never for sentences or frames.
8. Never use a word in a term's "Do not use" column. No em dashes. US spelling. Qatari money only: dirhams and riyals (dh coins, QR notes); no $, ¢, cents, dollars or coin names.
9. Math rules: DMSB long division; the multiplication chart is read down the columns; never "add a zero" or "move the decimal point" (the digits move, the point stays).
"""


def to_markdown():
    """WORDBANK.md: the bank as readable tables by strand, the rules, and the Arabic words to confirm."""
    esc = lambda t: str(t).replace("|", "\\|")
    by_g = {g: sum(1 for e in _TERMS if e["grade"] == g) for g in GRADES}
    out = ["# Math word bank", "",
           "One English term per idea, the same kid definition in every grade, sentence frames, and the Arabic school word with "
           "an English-letter form so students who cannot read Arabic script can say it (key words only, never sentences).", "",
           "Made from `lessons/_kit/wordbank.py` (`python3 wordbank.py --md > WORDBANK.md`). Grade is the grade the term is "
           "first taught as a vocab chip in our lessons, or the CCSS grade where no lesson teaches it yet.", "",
           "In code: `from wordbank import ar, translit, entry, frames, standard, unknown_terms`.", "",
           f"**{len(_TERMS)} terms**, {sum(1 for e in BANK if e['alias_of'])} other forms with their own Arabic. By grade first used: " + ", ".join(f"{g} {n}" for g, n in by_g.items()) +
           f". **{len(checks())} Arabic words to confirm** (marked check).", "", RULES,
           "## Early words (PK4 and K)", "", "| Term (Grade 1 on) | Say in PK4 and K |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in EARLY.items() if k != v]
    for st in STRANDS:
        rows = [e for e in _TERMS if e["strand"] == st]
        if not rows: continue
        rows.sort(key=lambda e: (_gidx(e["grade"]), e["term"].lower()))
        out += ["", f"## {st}", "", "| Term | Grade | Kid definition | Sentence frame | Arabic | Say it | Students also meet | Do not use |",
                "|---|---|---|---|---|---|---|---|"]
        for e in rows:
            flag = " (check)" if e["conf"] == "check" else ""
            also = ", ".join(e["keep"] + e["syn"])
            out.append(f"| **{esc(e['term'])}** | {e['grade']} | {esc(e['kid'])} | {esc(' / '.join(e['frames']))} | "
                       f"<span dir=\"rtl\" lang=\"ar\">{e['ar']}</span> | {esc(e['tr'])}{flag} | {esc(also)} | {esc(', '.join(e['avoid']))} |")
    out += ["", "## Words with two meanings", "",
            "The Arabic depends on the meaning. A lesson picks it with the chip text (\"left (direction)\"; students see "
            "\"left\"), or `L[\"senses\"] = {\"left\": \"direction\"}`; otherwise the sense whose cue matches the chip's meaning, "
            "otherwise the default sense (marked *), otherwise no Arabic (`ambiguous(L)` lists those chips).", "",
            "| Word | Sense | Arabic | Say it |", "|---|---|---|---|"]
    for w in sorted(SENSES):
        if w != _norm(w) or any(t.get("alias_of") for t in _AR[w]): continue
        for t in _AR[w]:
            if not t["sense"]: continue
            out.append(f"| {esc(w)} | {t['sense']}{' *' if t['default'] else ''} | <span dir=\"rtl\" lang=\"ar\">{t['ar']}</span> | {esc(t['tr'])} |")
    out += ["", "## Other forms with their own Arabic", "",
            "Forms students meet whose Arabic is not the main term's word. The English is still the main term.", "",
            "| Form | Main term | Arabic | Say it |", "|---|---|---|---|"]
    out += [f"| {esc(e['term'])} | {esc(e['alias_of'])} | <span dir=\"rtl\" lang=\"ar\">{e['ar']}</span> | {esc(e['tr'])}"
            f"{' (check)' if e['conf'] == 'check' else ''} |" for e in BANK if e["alias_of"]]
    out += ["", "Same Arabic as the main term (explicit aliases): " + ", ".join(f"{esc(k)} → {esc(v)}" for k, v in AR_SAME.items()) + ".", ""]
    out += ["", "## Arabic words to confirm", "",
            "These are the words I am least sure are the usual Qatari classroom word. Please confirm or give the word you use.", "",
            "| Term | Arabic | Say it |", "|---|---|---|"]
    out += [f"| {e['term']} | <span dir=\"rtl\" lang=\"ar\">{e['ar']}</span> | {e['tr']} |" for e in checks()]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--md"]:
        sys.stdout.write(to_markdown()); raise SystemExit
    for a in sys.argv[1:] or ["number line", "Fractions", "top-heavy", "vertices", "count in 4s", "greater than (&gt;)"]:
        print(f"{a!r:28} -> {standard(a)!r:24} {ar(a) or '-':22} {translit(a) or '-'}")
    print(len(_TERMS), "terms,", len(checks()), "to check")
