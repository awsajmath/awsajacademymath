# Second look at the serious faults of part 5 (fresh reviewer, tries to prove each one wrong)
## 10 Wrong printed answer keys: CONFIRMED, serious. Corrected: 184 (161 wrong, 23 missing) in 117 lessons, plus 1 more found
- Read all 185 rows against the student sheet. 93 rows opened in the real key page in the browser: every one shows the wrong answer in red (or none).
- Teacher path checked by clicks: Grade 2 list > Measure in millimeters > PDF > purple Key button. The key says 12 - 5 = 20. Printed to PDF: the same (17 - 9 = 40, 60 - 24 = 9).
- One row is not a math error: g1-recognise-three-quarters extra 4, key "c) three quarters", sheet "c) three fourths" (small word fault). 
- One more found: g5-vertically-opposite-angles sheet youdo-6. The key explains the old drawing (a = 140 / 2 = 70), the new problem lets students choose the angle.
- Own script over all 1,904 papers and 21,689 boxes (question changed but key the same; number in the box not in the key; sums worked out again): nothing else.
- In 5fffb4e9a: only 6 of the 184 were there (4 exit tickets, 2 missing). All others are new.
- Cause, checked in the history: commit ced14c995 (25 Dec, "Warm-ups: 120 boxes in 94 lessons moved to skills already taught") changed slides and sheets but not the lesson data (lessons.py) the key is made from. The rest: 021d8be8e / e3bac0373 (new I Do) and e509aa871 (challenge problems) in 29 lessons. The check `add_keys.py --check` still says "0 pages out of date", because it compares the key with the same old data, never with the sheet.
- Shot: 10-wrong-key-17-minus-9-real-key.png
## 1 Wrong retest when an Intervention group starts a new strand: CONFIRMED, bigger than said, serious
- Done by clicks: Grade 4 group, first domain and both its tests marked given; the site's own "A new domain starts" window fills in the new strand; Confirm. Next line: "Strand retest (Form B) · Fractions ... Compare it with the first strand assessment to see growth", for a strand never taught. Mark given: the start test (Form A) is gone, and in February the same Form B is asked again as the retest.
- Not right under the owner's rule: that rule is for the SAME strand (a given Counting retest starts the next Counting block). Here the group has no first test to compare with.
- Count with the site's own functions, all grades and pacings, tests of the old domain given: 85 of 85 moves to a different strand ask for the wrong Form B; in all 85 marking it given removes Form A; in 58 it is the top "Next" line. If the old strand's retest was not yet given, it vanishes from the list (85 of 85).
- Shot (after pressing Confirm in the site's own window): 03-retest-asked-for-strand-never-taught.png
## 2 "The Intervention pathway itself": CONFIRMED, medium
- Same class of two Intervention groups, set-up saved with "grade" and with "pathway": Home, My Teaching and the strand page have exactly the same words (0 lines different). No code reads the choice except the set-up window itself. The third choice, "My own dates", also changes nothing there, but its text sends the teacher to the strand page.
- Softer than said: the strand page has its own "Pacing with" menu where "The pathway itself" does work, for that page's countdown only.
## 3 Grade 4 Geometry strand test: CONFIRMED, medium
- Standard: lessons 22 Feb to 16 Mar (10), test 21 Mar, domain assessment 17 Mar. Priority: 21 Feb to 14 Mar (8), test 16 Mar, domain 15 Mar. Essential: 21 Feb to 4 Mar (8), test 14 Mar, domain 17 Mar. In two pacings the "start" test is even after the domain assessment.
- The Grade 4 page says "This week ... Sun 21 Mar, before the strand begins" on 23 Feb.
- Cause: the pacing has the test twice, once in the right place (week 21, just before Geometry) and once in week 25 or 26. The site looks only in the domain's own weeks and finds the second.
- Same check over all grades and pacings: only Grade 3 Operations is also late (test 6 Oct after 2 lessons in Standard, 1 in Priority): small.
## 4 Catch-up check asks something the short lesson did not show: CONFIRMED, bigger than said, serious
Random 40 of 228 (seed 7), read whole: Make it and See it, 4 problems, 2 check questions. "Learn" is not in the short lesson's own steps, so it does not count.
- Clearly new skill (11): g2-measure-in-metres (1 m and 90 cm on a scale in 20s), g5-line-graphs (when does it stop), g3-round-100 (44 to 0, 250 halfway), g2-solve-two-step (compare, then total), g2-8-times (find 9 x 8 from 10 x 8), g4-read-and-write to 1,000,000 (zeros, and words to digits), g1-measure-in-centimetres (line starts at cube 3), g4-solve-problems x and ÷ (two steps), g5-form-ordered-pairs (y is 3 times x), pk-describe-positions ("in between"), g1-equal-and-unequal (draw a line to split).
- Also new to me, softer (4): g4-place-value (one tenth), g1-tally and g2-add-four (make your own, open), g5-evaluate (first braces).
- Not counted: g4-classify, g2-draw-polygons and others where only the picture or wording is new.
- Rate: 11 of 40 = 28% (range 16 to 43%), with the softer ones 15 of 40 = 38% (24 to 54%). For 228: about 63 to 86, range about 36 to 122. So more than 41.
## 5 Paper and screen show different problems: CONFIRMED, exactly 5 of 228, medium
- All 1,261 other or same problems compared by script (screen words against paper words); only these 5 differ. All 5 papers opened: the paper has the old problem, the screen the new challenge problem. The paper's key fits the paper, not the board.
- 19 PK4 lessons have their first We Do on screen only, as planned.
## 6 Fluency level does not have today's skill: TRUE as a count, SMALLER as a fault, medium
- Own mapping (lesson name to ladder skill), Standard pacing, K to Grade 5: 65 of 130 lessons that teach a ladder skill open a level without it. The same half as the first helper found.
- But the ladder follows the weeks and brings the skill soon after. Weeks until it comes: 1 or 2 weeks 32 lessons, 3 or 4 weeks 8, 5 to 8 weeks 13, 11 to 15 weeks 10. Two Grade 3 times-10 lessons come after their level. Practice a little after teaching is good, so the first 40 are not faults.
- Real gap: 23 lessons wait 5 weeks or more. Grade 1 Bonds to 10 and Add to the next 10 (week 6, level comes week 19: 13 weeks), Add by making 10 (15), Add across a 10 (14); Grade 2 two-digit add and subtract (11 to 12), subtract within 20 (12).

## 7. Class echo gives an answer before marking (paper rounds): CONFIRMED. Severity: small to medium
- Default settings: Class echo is on, the answer mode is paper. The round's `finish()` puts the echo over the answer boxes, so it always comes first.
- Played a real Grade 3 Level 8 round (10 problems, 5 s). After problem 10: "Missing factor? Think division. What times 8 is 32? It is 4". Then the button "Mark your paper". Problem 3 of that round was □ × 8 = 32.
- Count: every whole-class paper round on default settings, 1 problem of 10 (the partner fact is a second answer when there is one).
- Turn off: Number Fluency settings > "Class echo at the end". A round in "say it" mode has no paper to mark, so no fault there.
- Not checked: Four boxes and Chain rounds.
- Picture: shots/08-echo-answer-before-marking.png

## 8. Help over Print and Written methods: CONFIRMED. Severity: medium
- number-fluency.html, Print a sheet, Help. It says "You are on: Number Fluency" and has no word about the Print page that is open.
- "Show me this page": 5 of 5 steps light a part of the page BELOW. Step 1 "Choose your grade and level" lights the Timer. Step 3 "Print practice" lights a tall strip across two columns.
- "How do I": 3 of 3 jobs say "Press the lit button" for a button that is covered (Start, Practice sheets, Next level).
- The same on Print (1366 x 768), Written methods (1366 x 768) and Recording paper (1920 x 1080). So 8 of 8 steps on each.
- Pictures: shots/08-help-lights-wrong-place-on-print.png and 08-help-print-practice-step-lights-nothing-real.png

## 9. Same fact twice in a row in a 5-set print: CONFIRMED. Severity: medium
- Printed the teacher way: Number Fluency > Print a sheet > pick the page style > Sets 5 > Print. 9 levels: K L10, G1 L5, G2 L8 and L15, G3 L2, L7 and L12, G4 L6, G5 L5. 55 packets, 275 sheets. Compared each problem with the next one.
- Across the page (the default style): 0 of 45 sheets. Clean.
- Other styles, sheets 2 to 5 with at least one pair: Ladder 31 of 32, Runs 17 of 20, Stacked 21 of 32, Sprint 14 of 32, Half-page homework 7 of 36, Eight-up 6 of 36. Together 96 of 188.
- Pairs in all: Ladder 80, Stacked 42, Runs 32, Sprint 19, Homework 7, Eight-up 6.
- Sheet 1 is clean but for Runs (2 of 5 first sheets). So "from day 2" is right for the others.
- Looked at the PDF: Grade 3 Level 7 Stacked, set 2: 15 and 16 are both 3 × 9, 31 and 32 both 9 × 1, 35 and 36 both 1 × 7.
- The answers are right. It wastes practice and looks careless.
- Picture: shots/08-stacked-set2-same-fact-twice.png
- Not checked: other levels, Sections, Picture facts, Division three ways, Four-box pages.

## 11. Mastery paper: long sums run out of the box: CONFIRMED (29 in 8 lessons). Severity: medium; serious for the 8 that are cut
- Measured every Mastery paper in the browser: 952 lessons. 29 problems in 8 lessons go past their box. Same count.
- 5 of the 29 (g2-add-up-to-four-two-digit-numbers) are only 3 px over. A teacher would not see it. 24 can be seen.
- 8 problems in 5 lessons go off the PAPER, so part of the sum is lost: g5-add-and-subtract-integers 6 and 12; g4-find-missing-numbers 6, 12, 20; g1-add-equal-groups 6; g1-introduce-the-multiplication-symbol 6; k-add-equal-groups 6.
- PDF looked at: g5 problem 6 prints 2,161,37 (the 5 is lost). True. Worse: Grade 1 "Write 10 + 10 + 10 + 10 + 10" loses the last 10, so the child writes 4 x 10, not 5 x 10. Grade 4 problem 6 loses its + sign.
- The others run into the next box or over its number circle. The answer key pages have the same fault.
- Pictures: shots/10-mastery-last-digit-cut-pdf.png, 10-mastery-g1-last-ten-cut-pdf.png

## 12. Family page G3.NF.1: CONFIRMED. Severity: medium (one line on one page, but wrong math sent home)
- The PDF (family/g3/nf-1.pdf) prints: "1/2 is more. 2 equal parts are bigger than 4 equal parts of the same bread." Together, 2 halves and 4 fourths are the same bread, so as written it is not true. Only a kind reader hears "each part".
- The Arabic is right: "if we cut the bread into 2 equal parts, each part is bigger than if we cut it into 4". So the two languages do not say the same thing.
- One page of 170 has this line. Fix: "Each of 2 equal parts is bigger than each of 4 equal parts of the same bread."

## 13. Tanween on the family pages: CONFIRMED (140 of 170). Severity: small to medium
- Counted in the words files and again in the text of the 170 PDFs: 140 pages both times. 446 marked words: 443 with -an, 3 with -in (متساوٍ, منحنٍ, باقٍ), 0 with -un.
- Plain accusative alif with no mark: 0 words found. So nothing here is "normal spelling only"; every one of the 140 pages has the written mark.
- 377 are nouns and adjectives (ريالًا 31+, كوبًا 27+). These lose only the mark. 69 are everyday adverbs (معًا, أولًا, أيضًا, تقريبًا). 19 pages have only adverbs.
- 10 words have a short vowel (نُظهر, رُبع, أضفتُ). None is a case ending. Not a fault.
- The written rule (lessons/_kit/hearit/README.md: "No grammar endings, -an, -un or -in", marks off what shows, adverbs said another way) is for Hear it. If it holds for the family pages too, all 446 break it. The Arabic is right as standard Arabic.
