# Arabic sounds and the Qatar check (F36, F91, F95)
Version 6b2c26af. All checks are by script on the files, except 148 Arabic lines read by eye (seed 303: 22 for each grade, 16 for Grade 5). I did not listen to a sound and did not open a browser. No fluent Arabic teacher read this.

## Result
| Feature | Verdict | ELL | SPED | Accuracy | Teaching | Coherence |
|---|---|---|---|---|---|---|
| F36 Key word sounds | works with a fault (small) | 4 | 4 | 4 | 4 | 4 |
| F91 Hear it, word problems | works with a fault (serious, 81 or more slides) | 3 | 3 | 3 | 4 | 3 |
| F95 English and Arabic on every key word line | works | 5 | 5 | 4 | 5 | 4 |
| Qatar check | good, 9 odd places | 4 | 4 | 4 | 4 | 4 |

## What is right
- F36: 1,357 sound files. None is missing, unused or empty. All 2,857 key words on the 952 Let's learn slides have an English and an Arabic sound.
- F95: 4,775 lines in 952 lessons. All have Arabic and a sound (3,880 different lines checked). No file is missing or broken.
- F91: 1,265 word problem slides have Arabic. All 1,258 texts have a sound that opens.
- Old numbers in the lesson as it opens: **0**. The site matches a sound to the exact English, so a changed slide loses its buttons and never plays old numbers.
- Arabic numbers against English numbers, all 5,138 live texts: 0 wrong numbers. 1,146 differ only in form (a word for a digit, 4/4 for a stacked fraction, or "2, 4, 6" for "in 2s").
- No file is far too short. The fastest is 0.10 second a letter. The middle is 0.16.
- 0 grammar ending marks on the shown Arabic or in the words given to the voice. The last alif stays in the spelling, which is normal.
- By eye: 148 of 148 have the same meaning and question. The Arabic is short and plain. The names match in every word problem with one of the 25 most used names (script).

## Faults
1. **SERIOUS (needs a second reader on the screen). F91: after New numbers (Easier, Same, Harder), the English and Arabic buttons still give the OLD problem.** `newnums.js` writes the new words in the slide. `wordproblem.js` puts the buttons on once and keeps the first text (`data-t`; `slides()` skips a slide that already has buttons). Nothing in the player removes or changes them.
   - The student then hears old numbers in both languages, and reads old numbers in Arabic under the new English.
   - Example: g1-fact-families-addition-and-subtraction-bonds-within-20, We Do 4. "6 girls and 9 boys" becomes, for example, "9 girls and 8 boys". The buttons still say 6 and 9.
   - Count: at least **81 slides in 41 lessons** (PK 5, K 2, G1 21, G2 14, G3 22, G4 10, G5 7). I ran the site's own new number code (node, no browser) on the 1,265 slides with Arabic. 81 took new numbers and changed the words. The true count can be higher, because 803 slides did not match a problem type in my script.
   - It does not happen until a teacher presses Easier, Same or Harder.
2. **MEDIUM. F91: story problems with no Arabic and no English sound.** Counted by words such as has, buys, shares, each, there are, with a number, and without "Ali says" problems. The count is close, not exact. It includes some that are not real stories.

| | PK | K | G1 | G2 | G3 | G4 | G5 | All |
|---|---|---|---|---|---|---|---|---|
| Slides with sound | 58 | 120 | 211 | 293 | 172 | 187 | 224 | 1,265 |
| Lesson stories with no sound | 5 | 26 | 48 | 26 | 29 | 41 | 46 | 221 |
| Review day stories with no sound | none | 14 | 34 | 45 | 66 | 9 | 14 | 182 |

   - **No mixed review day has any word problem sound** (0 of 138 days).
   - Some gaps are in the word problem lessons: g1-solve-one-step-word-problems-within-20-using-bar-models You Do 1 and 5, g1-word-problems-put-together-and-take-apart (3 slides), g3-solve-problems-with-money We Do 2. A teacher sees the buttons on one problem and not on the next.
   - About 775 more slides with a name or a claim ("Ali says ... Is Ali right?") have no sound. These have the most reading.
   - 49 recordings are still in the files but no slide uses them, because the English was changed later (G1 18, G4 9, G5 7, G2 5, G3 5, K 3, PK 2). Many of those problems lost their buttons.
3. **SMALL. F36: the Arabic key word loses the number** in about 15 labels: "bond to 10" and "bond to 100" both say only "number bond"; "groups of 2, 3, 5" say "equal groups"; "multiple of 2, 3, 50" say "multiple"; "divide by 10, 100" say "division"; "add 20", "subtract 30". The line after it has the full meaning.
4. **SMALL. F36: wrong or uneven words.** "scale drawing" has the Arabic for "scale" (مقياس الرسم; it should be رسم بمقياس). "whole number" is عدد كلي as a key word but عدد صحيح in the lines, and عدد صحيح is also "integer". "exchange" is إعادة التجميع as a word but نبدل in the lines. "counter" is قطعة عدّ as a word but قرص in the lines. "interval" is فترة as a word but مسافة in the lines.
5. **SMALL. F95: about 5 lines may show a sum or a minus sign in the wrong order**, because the direction marks are missing: g4-understand-negative-numbers (first −3 in the Rule), g3-related-facts-multiplication-and-division, g3-solve-problems-with-money, g4-multiply-and-divide-multiples-of-10. Found in the text, not seen on the screen.
6. **SMALL. F91: at least 4 of the 22 Pre-K and Kindergarten word problems read add "equally" or a place** that the English does not say (pk-sharing: "Share 4 cookies between 2 plates" becomes "share equally"). The answer is the same.

## Qatar check (all 952 lessons and 138 review days, slides)
- Money: QR and riyals in 187 lessons, dirhams in 199. **0** dollars, cents, pounds, pence or euros. "Pound" is only the weight (11 lessons).
- No pig words, alcohol, Christmas, Easter or Halloween: 0. Birthday: 1 lesson (k-months-of-the-year).
- Names: nearly all are Gulf or Arab names (Ali 237, Sara 196, Omar 154, Noor 141 in the pattern I counted). 70 lessons use Mo, which is fine.
- Foods: dates, cookies, bread, pizza, rice. Dates are used 327 times. Places: Doha, Al Wakra, Al Khor, souq, museum, camels. The weekend is Friday and Saturday (k-days-of-the-week). Good.
- US words: no meters or liters with UK spelling, no "maths", "colour" or "sweets" on the slides.

**A Qatar class would find these strange (all small)**
- "Ali pays with a QR 20 note": g1-two-step-problems, You Do 3. Qatar has no QR 20 note. (1 place)
- Western names in 6 lessons: Ray, Dev, Amy, Lily, Mrs Rose, Juan. Mr Gumpy (a story book) in pk-how-many-did-i-add.
- Dogs as pets in 44 lessons. Some families may not like it. It is not wrong.
- "WRM Year 4 · Spring Block 1" on the title slide of 757 lessons. UK year names beside "Grade 3" can confuse a parent or a new teacher.
- g2-interpret-pictograms has a Monday to Friday week of ice cream sales. A Qatar week is Sunday to Thursday.
- "Each dice", "The dice goes to 5": US English is "die" (2 lessons).

## Not checked
The voice itself (clear or not), the buttons on the screen, the PDF view, the English computer voice, and pictures that changed while the words stayed the same. Homework and tests have no such sounds and were not part of this.
