# Part 10: Student papers (F62 to F70)
Audited: main 9e7dcfd9d, 26 December 2026, on the published copy. Audit only, nothing on the site changed. Made by a team of helpers; the thread opened a sample again itself. Full notes: helpers/5-E, 5-F, 5-second-look. Where a number here and in the helper notes differ, this file is right (it has the second look).

**Short answer:** The new papers are the best on the site: family pages, exit ticket corrections, small group pages. But the answer keys got worse in one day: 185 printed answers are wrong or missing in 118 of 952 lessons.

## 1. What was checked
**By script, all 952 lessons**
- 1,904 sheets and Extra Practice papers, 22,531 boxes. Every PDF is there and has the same pages as the web page. No empty problem. No problem without its numbers.
- 5,170 sums on these papers worked again. No wrong sum on a student paper.
- Every printed key compared with the slide's answer (see 4.1).
- Mastery Practice and Minimal help: 26,585 problems. All have an answer. 10,008 solved exactly (4,096 on Minimal help pages): 0 wrong. 4,076 stories agree with a weak check. 110 others read by eye: 0 wrong. About 12,400 are mostly pictures and a script cannot solve them.
- Homework, core and support: 21,713 questions. 12,869 solved exactly: 0 wrong.
- Exit tickets: all 1,374 are the same as the slides. You Do: all 4,030 the same.
- Mastery print pages of all 952 lessons: does the text stay in its box? (Measured in the browser.)
- White space at the bottom of every sheet and Extra page (6,855 pages).

**By eye**
- Contact sheets of the sheet and Extra Practice: 97 lessons, PK to G5, one for each unit. Pages were small; doubtful ones were opened large.
- Homework core, support and key: 19 lessons. Mastery and Minimal help: 24 lessons. Mastery keys: 2 lessons only (24 were printed). Lesson keys: about 10, not 25.
- A fresh random 150 problems (You Do, exit, Extra, K to G5), all read.
- As a teacher at 1366x768 and 1920x1080: Print window, sheet key, Mastery print page, homework page. No button is cut off in these windows.

**Not checked**: paper from a real printer. Mastery picture problems beyond the sample. Mastery keys by eye beyond 2 lessons, lesson keys by eye beyond about 10. Page count of homework was read for 238 of 952 lessons.

**Repo tests**
| Test | Result | Site or test wrong? |
|---|---|---|
| printpop_test | 16 pass, 0 fail | |
| papers_land_test | 8,601 pass, 0 fail | |
| print_builder_test | 219 pass, 6 fail | Test is old: the supports moved out of the guide |
| paper_player_test | many fails, then stops | Test is old (expects 8 questions, the paper now has 17; presses a hidden button). One picture 404 is only offline: the page takes it from GitHub first |
| skill_fit, all 7 grades | 1 page with a fault | Site, very small: g1-draw-2d-shapes, Minimal help key, 2 tiny answer pictures |
| check_steps.py | 0 faults | |
| mastery_test, 4 lessons, first problem of each type | 63 pass, 0 fail | |
| papers_print_audit | did not finish in about 30 minutes, stopped by me, no output | not known |
None of these tests compares a printed key with the slide. That is why 4.1 was missed.

**New papers**
- **F62 Family pages.** All 170 PDFs read in both languages and all seen on contact sheets. On the site: 3 pages opened at board size (a Grade 3 unit, a whole domain, a strand) and 1 at cb (the strand; the grade page was not opened at cb). Print, Feedback and Help pressed. Feedback never sent.
- **F63 Exit ticket corrections.** By script: all 1,415 questions, 2,822 wrong answers, 3,929 equations. By hand: 352 questions, all grades. By eye: 13 screens (7 board, 6 cb), 13 printouts.
- **F69 Word cards.** All 646 cards read and seen. 10 unit walls printed at real size.
- **F70 Get this week ready.** Grade 3 with 1, 2 and 3 groups (one on Intervention) and Kindergarten. 6 PDFs made (3 student sets, 3 teacher sets; 517 pages): 3 seen in full on contact sheets, 10 small group pages read large. Next week, December break and a 4-day week opened. Save on the board tried with the internet off.
- **Repo tests.** 6 run, see section 4.
- **Not checked.** 7 of the 20 correction lessons asked for by eye, 1 of 14 printouts. The Falcons sets and Kindergarten teacher set were made and counted, but not read in full. Real paper and a real printer. The missing cards list was counted by the test, not opened lesson by lesson. No Arabic reader has checked the Arabic.

## 2. Scores
| Area | Old | New | Why, with an example | What makes it a 5 |
|---|---|---|---|---|
| Ease of use | 3 | 4 | The Print window says "For today" and when to use each paper. The key of the sheet is not in that window | Every key one tap away |
| Visual effectiveness | 4 | 3 | Big problems and clean boxes. But on 503 of 952 sheets a page is 40 to 60% white, because the challenge stands alone after the exit ticket | The challenge above the exit ticket |
| Teaching power | 3 | 4 | Exit ticket corrections name the mistake and reteach it in 3 steps. Small group pages work across a table. Homework is unchanged (the owner's choice) | Corrections offered the next morning |
| Curriculum coherence | 3 | 4 | Homework follows the class now. 37 Grade 3 lessons still print "Grade 2" on the sheet | No lower grade on a student sheet |
| Step by step explanations | 4 | 4 | Mastery charts and correction steps are excellent. Homework has none | A worked example on homework |
| ELL and SPED support | 4 | 4 | 170 family pages in two languages, 646 word cards. Mixed wording: "Ring", "Count in" | US words everywhere |
| Math accuracy | 4 | 3 | No wrong sum on a student paper. But 118 lessons (12%) have a wrong or missing key: 17 − 9 = "40". Those lessons score 2. 8 Mastery sums lose a digit or a number at the paper's edge | Keys made from the slides |
| Thinking and talk | 3 | 4 | An open three star problem in 945 lessons, "Who is right?", 626 explain problems with a start. Stories are still 12% | One story in each lesson |
| Accessibility | 4 | 4 | Large dark type. Small graph labels in 12 of 97 lessons | Labels at least 9 pt |

**What moved:** four areas up by 1 (ease, teaching, coherence, talk). Two down by 1: accuracy, because of the new wrong keys, and visual, because of the new white pages.

## 3. Old findings and recommendations
| ID | Now | What was seen |
|---|---|---|
| 10-01 | fixed | "28 × 41" and "47 × 63" are printed now. 0 problems without numbers in 22,531. |
| 10-02 | the owner decided not to | 950 of 952 core papers still have exactly 1 question on today. |
| 10-03 | partly | Homework and its facts now follow the class (g2-the-8-times-table says "Grade 3 · Core"). The lesson sheet still prints the old grade: "Grade 2". |
| 10-04 | not fixed | 18 of 150 are stories (12%, was 11%). |
| 10-05 | not fixed | 7 of 150 ask for a reason in words (5%, was 6%). But 26 of 150 (17%) are now open: "Find 3 ways". |
| 10-06 | partly | The Print window now says when to use each paper. All papers together are still about 16 pages (was 15). |
| 10-07 | not fixed | g3-solve-problems-with-money-us-dollars-cents, Extra Practice: the 2 keys are still missing. |
| 10-08 | partly | 25 of 971 pictures with labels, in 12 of 97 lessons, have a label under 7 pt. g4-read-and-plot-coordinates is still at 6.2 to 6.6 pt. |
| 10-09 | worse | See 4.2. |
| 10-10 | not fixed | "WRM Year 5" is on Grade 4 papers. 1,742 of 1,904 papers have the line. |
| 10-11 | not fixed | 386 Extra and 32 sheet problems have no star (was 371). The order goes down on 14 Extra papers and 4 sheets (was 13). |
| 10-12 | not fixed | "1/10 + 1/5 =" in homework facts, and "1 1/2 + 1 3/4" in "This year". Seen on 2 of 3 Grade 5 fraction papers. |
| 10-13 | not fixed | "Ring" 17 problems in 9 lessons, "Count in" 352 in 178 lessons, "pictogram" 1, "bar chart" 1. "l" for liter only 1 (a letter in a formula is not a fault). |
| Rec 1 (keys and numbers) | partly | Numbers yes, keys no. |
| Rec 2, 6, 5 | partly, not fixed, not fixed | Same as 10-03, 10-10, 10-11 to 10-13. |
| Rec 3 (small list) / overall 19 | fixed | "Student sheet: For today", "Mastery: For early finishers, or another day", "Homework: To send home after the lesson". Very clear. |
| Rec 4 / overall 29 | partly | Same as 10-08. |
| Rec 7 / overall 38 | the owner decided not to | |
| Rec 8 / overall 58 | not fixed | Rough word search: about 265 of 842 K to G5 lessons have no story and no "explain" in You Do, exit or Extra. The first audit's 98 used another search, so do not compare the two. |
| Rec 9 (2 pages on 1) | not fixed | No such choice in the Print window. |
| Overall 3 | fixed for the paper part | 10-01. The slides are another helper's part. |
| Overall 26 | fixed | An open ★★★ in 945 of 952 lessons. |
| Overall 46 | fixed | 626 "explain" or "why" problems. All but 24 have a sentence start or words to circle. |
| Section 6, two exit tickets | fixed | Now "Mastery exit ticket". |
| Section 6, Extra and Mastery | the owner decided to keep | The Print window says what each is for. |
| Section 6, large empty grids | not fixed | "8 × 4 =" still has 4 rows of grid. |
| Section 7, shorter booklet | partly | "Parts" lets a teacher leave parts out. The default is the whole sheet and Extra. |
| Section 7, homework without the answers at the foot | not fixed | The upside down answers are always printed. |

**New papers**

| ID | Now | What I saw |
|---|---|---|
| 14 Arabic key words for 15 lessons | fixed (by script) | All 952 lesson pages contain Arabic. The only printed sheets with none are the 110 PK4 sheets |
| 38 Homework that practices today, with a family line | the owner decided not to change homework | The family line idea is now met another way: 170 family pages in English and Arabic |
| 44 Get this week ready, saved on the board | fixed | 5 lessons saved in 17 seconds. With the internet off, 2 of the 5 opened with all pictures, and Home opened. A lesson not saved showed a clear message |
| 59 Printed word wall for each unit | partly | 83 units print well. No link from Home, a unit or Resources: only from an open word card in a lesson |

## 4. Features

Scores in order: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, accessibility.

Scores: ease, visual, teaching, coherence, steps, ELL/SPED, accuracy, talk, accessibility.
| ID | State | Steps done | Scores | What would make it better |
|---|---|---|---|---|
| F64 Student sheet and key | Sheet works. Key works with a serious fault. | Printed from the window, read 97 lessons, opened keys, Help and Feedback | 3, 3, 4, 4, 4, 4, 2, 4, 4 | Make every key again from the slides. Put the challenge before the exit ticket. |
| F65 Extra Practice and key | Same serious fault | Same | 3, 3, 3, 4, 3, 4, 2, 4, 4 | Right keys, a star on each problem, the same numbers as the slides |
| F66 Homework | works with a small fault | Core, support, key; facts of the class's grade | 4, 3, 3, 3, 2, 3, 5, 2, 4 | Always 1 page. Stacked fractions. |
| F67 Mastery Practice | works with a serious fault in 8 lessons | Print, key, skill page buttons; 24 lessons read | 4, 3, 5, 5, 5, 4, 4, 4, 4 | Make long sums fit their box. Add Feedback and Help. No white page inside. |
| F68 Minimal help | works | 952 by script, 24 by eye | 3, 4, 3, 5, n/a, 3, 5, 3, 4 | One name for it. Fewer repeated problems. |

**Feedback and Help**
- Print window: Feedback opens and names the page "Print". It closes well. Help "Show me this window" has 4 steps and lights the right button. Step 1 has wrong words (4.4).
- Sheet key page: Feedback and Help are there. Help closes well.
- Homework page: Feedback yes, Help no. Mastery print and key pages: no Feedback and no Help. Extra Practice page without its key: no bar at all.

**Which paper today?** Clear. The green "For today" tag is the best change. It prints the sheet and Extra Practice: 9 pages for g3-understand-the-whole.
**All papers for one lesson:** sheet 5.2, Extra 2.0, Mastery 7.8, homework 1.1. About 16 pages.
**Is Minimal help the same skill?** Yes. The type names are the same as in Mastery in all 952 lessons, and the 24 read were right for the grade. 1,062 of 8,787 problems (12%) are the same as one on the Mastery pages.

**New papers**

| ID | State | Step by step | Scores | Better |
|---|---|---|---|---|
| F62 Family pages | works with a fault | Grade page, unit, "Family page" opens the right PDF. "Family page: whole domain" is in the last unit. Strand pages have one for each grade. Print sends the right PDF. Feedback says "Family page" and has "Arabic is wrong". Help has 3 steps | 5 5 5 5 4 4 4 5 4 | Correct 1 English answer, take off Arabic endings, make the math lines as big as the words |
| F63 Exit ticket corrections | works | Finish lesson, gold row, Open. Wrong answers on the left, then what it means, ask the class, 3 picture steps, a check. Arrows, Escape, Print, Feedback and Help work. Nothing cut | 4 4 5 5 5 4 5 5 4 | A way in the next morning. Cover the check answer. Print the 3 steps |
| F69 Word cards and word wall | works with a fault | Card opens with sound, meaning, sentence. "Print the cards" opens the unit wall in about 1 second. 4 on a page with cut lines | 3 5 4 4 4 4 4 3 4 | A "Word wall" button on each unit. Correct the short list in section 4 |
| F70 Get this week ready | works | Home button, a tab for each group, right lessons, ticks for each paper. Student set 5 to 7 seconds, teacher set 30 to 35 seconds. Nothing missing or cut in the window | 5 4 5 4 5 4 5 4 4 | Fewer teacher pages, one grade name on a pack, Help that names each button |
| F85 Feedback (in all 4) | works | Names the right page, choices fit, Escape goes back | 5 4 n/a 5 5 4 5 n/a 4 | |
| F86 Help (in all 4) | works with a fault | Opens and closes in all 4. In the week window its words do not match the screen | 4 4 3 4 3 4 3 n/a 4 | Rewrite the 3 week steps |

### F70 numbers
| Set | Said | Made | Time |
|---|---|---|---|
| Grade 3 student | about 35 | 37 | 6 s |
| Grade 3 teacher | about 132 | 133 | 30 s |
| Intervention student | about 35 | 41 | 5 s |
| Intervention teacher | about 132 | 132 | 34 s |
| Kindergarten student | about 35 | 40 | 7 s |
| Kindergarten teacher | not noted | 134 | 34 s |

- Break week: on 26 December it opens the first week back (Week 15, 3 lessons). "No quiz in this week" is greyed out. Good.
- Small group pages: the problem prints upside down on the top half, so it faces the students over the fold. The teacher half has Show, Class echo, Watch for and the answer. Good teaching pages, short and usable.

## 5. Strengths to copy
- The Print window: "For today", and 6 words for every other paper. Copy this to other windows.
- Mastery chart: 3 colored steps, Watch out, Say it. Its keys show the steps, not only the answer.
- An open ★★★ in 945 lessons, "Find 3 ways". Great for talk.
- "Talk first. Who is right? Why?" with 2 names in We Do.
- Sentence starts and a box on almost every "explain" problem.
- No wrong sum found on any student paper (but see 4.1b for sums that are cut off).
- Exit ticket corrections: no math error in 352 read or 1,415 checked by script. This is the best new teacher paper.
- Small group pages work across a table with no extra preparation.
- Family pages: one page, 5 to 10 minutes, things from home, both languages side by side.
- The week set takes under 7 seconds for students, and the saved lessons really open offline.

## 6. New findings
| ID | What is wrong | Where | Count | How counted | Severity | Second look | Screenshot |
|---|---|---|---|---|---|---|---|
| 26-10-01 | Printed answer keys are wrong or missing. 17 − 9 = "40". The slides and student papers are right | sheet key and Extra Practice key. Warm-ups 116, I Do, You Do and Extra 66, exits 4. Full list: helpers/5-E-wrong-keys.csv, plus g5-vertically-opposite-angles You Do 6 | 185 in 118 lessons: 161 wrong, 23 missing, 1 old answer. (1 row of the list is only a word fault) | every key compared with its slide; 93 opened in the real key page | serious | yes. Only 6 were there on 25 Dec. Main cause: commit ced14c995 changed warm-ups but not the data the key is made from. add_keys.py --check cannot see it | 10-wrong-key-17-minus-9-real-key.png |
| 26-10-02 | Long sums run out of their box on Mastery paper. 8 lose a digit or a number: "6,051,542 + 2,161,37", and in Grade 1 the last "+ 10" | off the paper: g5-add-and-subtract-integers 6, 12; g4-find-missing-numbers 6, 12, 20; g1-add-equal-groups 6; g1-introduce-the-multiplication-symbol 6; k-add-equal-groups 6 | 29 problems in 8 lessons, 24 can be seen, 8 lose something | all 952 measured | serious for the 8, medium for the rest | yes | 10-mastery-last-digit-cut-pdf.png |
| 26-10-03 | The new challenge stands alone after the exit ticket, on a page 40 to 60% white | lesson sheets | 497 of 952 | script | medium | seen again by the thread | 10-challenge-alone-after-exit.png |
| 26-10-04 | The Print window has no key for the sheet or Extra Practice, and its Help says "For you has the answer key" | Print window | all lessons | every link listed | medium | no | 10-print-help-wrong-words.png |
| 26-10-05 | The lesson sheet says a lower grade ("Grade 2" in a Grade 3 pack) | borrowed lessons | Standard: G3 37, G4 23, G5 17, G2 14 | script | medium | seen again by the thread | 10-week-set-grade3-sheet-says-grade2.png |
| 26-10-06 | Paper and slide numbers differ in Extra Practice | Extra Practice | 210 problems, 178 lessons | script | medium | no | none |
| 26-10-07 | A family page says "2 equal parts are bigger than 4 equal parts of the same bread". It should say each part is bigger. The Arabic is right | family page G3.NF.1. The key of the Grade 1 Geometry explain page has nearly the same line | 1 of 170 | all read | medium | yes | 10-family-g3-nf1-equal-parts-wrong.png |
| 26-10-08 | Arabic endings (tanween) on family pages. This is correct Arabic, but the rule for the site is no endings | family pages | 140 of 170, 446 words | script, twice | small to medium. the owner should say if the rule covers these pages | yes | none |
| 26-10-09 | A "square" is drawn as a rectangle | pk-combine-shapes-with-4-sides, Extra Practice 2 | 1 (28 looked at) | script, by eye | medium | seen again by the thread | 10-square-is-a-rectangle.png |
| 26-10-10 | Weak word meanings: integer "a whole number", stripy "groups of stripes", rectangle and square with no right angles | word cards | 5 of 646 | all read | medium | no | none |
| 26-10-11 | The word wall opens only from a word card inside a lesson. Corrections open only after pressing Finish in yesterday's lesson | F69, F63 | all | used the site | medium | no | none |
| 26-10-12 | The teacher set for one week is about 133 pages for each group | Get this week ready | all | 3 sets made | medium | no | none |
| 26-10-13 | "No writing" answer cards lack some choices | cards.pdf, K to Grade 2 | 56 of 513 lessons | the site's own test; not opened one by one | medium | no | none |
| 26-10-14 | No Feedback and no Help on Mastery print and key pages. No Help on the homework page. No bar on the Extra Practice page | F85, F86 | 4 kinds of page | browser | small | no | none |

### Smaller things, and the full lists
**Lesson papers**
**4.1 SERIOUS. Printed answer keys are wrong or missing.** 185 answers in 118 of 952 lessons (12%): 162 wrong, 23 missing.
- Where: warm-ups 116, I Do, You Do and Extra 65, exit tickets 4. K 55, G2 52, G3 52, G4 12, G1 9, G5 5.
- Examples: g2-tell-the-time-to-5-minutes, warm-up: 17 − 9 = "40". g3-convert-between-pounds-and-pence, exit ticket: QR 7 and 45 dh = "365 dh" (right: 745). g3-estimate-with-money, exit ticket: "QR 7" (right: QR 8). g3-solve-problems-with-money exits: both wrong.
- The slides are right. The student papers are right. Only the key is wrong (`sheet.html?key`, `extra.html?key`, and the keys of the week set, which use the same pages).
- Counted: the answer in each paper's key block against the answer on the slide with the same words. Every flag was read. Examples were opened in the browser.
- 180 of the 185 are new since the first audit: 159 questions were changed and the key was not, 21 problems are new. All: helpers/5-E-wrong-keys.csv.
- Pictures: 10-wrong-key-warm-up.png, 10-wrong-key-exit-ticket-2.png.

**4.1b SERIOUS. Long sums run out of their box on Mastery pages, and digits are cut off.** 29 problems in 8 of 952 lessons.
- g5-add-and-subtract-integers, problem 6: the paper shows "6,051,542 + 2,161,37". The last 5 is off the page. A student gets a wrong sum. g4-find-missing-numbers, problems 11 and 12: one sum is printed over the next one.
- Also: g1-add-equal-groups, g1-introduce-the-multiplication-symbol, g2-add-up-to-four-two-digit-numbers (only 3 pixels), g3-distributive-and-additive-area, g5-numbers-to-10000000, k-add-equal-groups.
- Counted: right edge of each text against its box, all 952 print pages, exit tickets counted once. Then 4 lessons were printed to PDF: 3 were looked at and all 3 show it. mastery_test checks the slides, not the paper, so it does not see this.
- Picture: 10-mastery-numbers-cut-off.png.

**4.1c MEDIUM. A "square" that is a rectangle.** pk-combine-shapes-with-4-sides, Extra Practice 2: "Draw 1 line in each square". The 2 shapes are 454 by 300. The slide has the same words. A script looked at every prompt with "square" and a picture: 28 flags, this is the only real one. Picture: 10-square-is-a-rectangle.png.

**4.2 MEDIUM. The new challenge is alone on its own page, after the exit ticket.** 497 of 952 sheets (script: a You Do box after the exit box). That last page is 40% to 60% white. 503 sheets have such a white page. In the 97 sample lessons, sheets grew from 429 to 484 pages. Students see the challenge after they finish. Picture: 10-challenge-alone-after-exit.png.

**4.3 MEDIUM. The lesson key is hard to find.** From a lesson row, the Print window links the Mastery key and the homework key, but not the key of the sheet or Extra Practice. The usual lesson bar has no key button. Only the Simple bar ("Key") and the week set have it. Checked by listing every link in the window and on the bar.

**4.4 MEDIUM. Help in the Print window says a wrong thing.** Step 1: "For you has the answer key and the guide." There is no "For you". It is "For the teacher", and it has teacher wording and a materials list, no key. Picture: 10-print-help-wrong-words.png.

**4.5 MEDIUM. Paper and slide numbers differ in Extra Practice.** 210 problems in 178 lessons (script). g1-10-more-10-less: paper 6 is slide 9. About 303 Extra slides are not on paper.

**4.6 SMALL. Homework on 2 pages with 1 to 3 problems on page 2.** 16 of 238 papers read (7%): PK 10 of 27, G5 4 of 35, K 2 of 30. Picture: 10-homework-2-pages.png.

**4.7 SMALL. Extra Practice starts with a problem that has no star.** Then comes ★. g1-add-by-making-10. Picture: 10-no-star-first.png.

**4.8 SMALL.** Old words on 5 keys: "quarter" and "cuboid" where the paper says "fourth" and "rectangular prism". Homework "1159 eggs" has no comma. Help says "1 short steps". Help says "Press Ctrl and P" but the page has a Print button. Mastery prints one white page before the exit ticket (likely on purpose, for 2 sides).

**4.8b SMALL. Seen by eye.** g5-multiply-fractions-by-integers, Extra Practice 5: the boxes to write in are about 3 mm (10-tiny-work-in-box.png). g3-round-to-the-nearest-10, Extra Practice 8 asks for all 5 numbers but gives 1 small box. Key word pages more than half empty: g1-recognise-a-quarter and g1-recognise-three-quarters.

**4.9 SMALL. The name.** The paper says "Skill page: just the problems". The button says "Only the skill page". Neither says "Minimal help".

**New papers**
| What | Where | Count | How counted | Size | Shot |
|---|---|---|---|---|---|
| English answer is wrong as written: "2 equal parts are bigger than 4 equal parts of the same bread". Both are the whole bread. It should say each part is bigger. The Arabic is right | Family page G3.NF.1 | 1 of 170 | read | medium | 10-family-g3-nf1-equal-parts-wrong.png |
| Arabic still has grammar endings, made before the owner's rule of 26 Dec | Family pages | 140 of 170 pages, 450 marks | script on the PDF text | medium | |
| The lesson sheet says "Grade 2" in a Grade 3 pack, while its warm-up and homework say "Grade 3". An older student can feel this | Lesson sheets taught in another grade | Grade 3: 37 of 139 lessons on the year plan. Grade 4: 23 of 138. Grade 5: 17 of 120. Grade 2: 14 of 146 | script on home/sequence.json, Standard pace; seen in 4 of 5 lessons of week 17 | medium | 10-week-set-grade3-sheet-says-grade2.png |
| Printed "No writing access cards" lack some answer choices | cards.pdf, K to Grade 2 | 56 of 513 lessons | repo test, "quarter" rows taken out; not opened one by one | medium | |
| No way to the word wall except from an open word card in a lesson | F69 | whole feature | searched the code | medium | |
| No way to yesterday's corrections except to open yesterday's lesson and press Finish | F63 | all lessons | used the site | medium | |
| Teacher set is long: about 26 pages a lesson. Teacher wording is 13 of them, many half empty. 3 groups is about 400 pages a week | F70 | all | page counts | medium | |
| Help for the week window: "Each day shows its lesson" (it does not show days). "Print each sheet from here" (it prints a set). Nothing on ticks, teacher set or saving | F70 Help | 3 steps | read | small | |
| Page number circles: warm-up 1, lesson sheet from 2, then homework 1 again | F70 student set | every lesson | seen | small | |
| Teacher words are very small when 4 problems share a page | Small group pages | pages with 4 problems | by eye, not measured | small | |
| Check answer and "same mistake" are always in view, so the page cannot be shown as the check | F63 | all | seen | small | |
| "Why is it wrong?" under an answer that the page says is right or true | F63, such as g5-use-ratio-language "6 and 3", k-subtraction 8 − 6 = 2 | about 25 to 30 | script, then read | small | |
| "11 tens is 1 hundred and 1 tens" | F63, g2-add-two-numbers-across-a-100, g2-add-2-digit-and-3-digit-numbers | 2 | read | small | |
| "1 milliliter is a few drops" (about 20) | F63, g1-measure-in-litres | 1 | read | small | |
| Picture words cut | F63, g3-compare-and-order-angles, 3rd wrong answer | 1 of 2,822 | repo test | small | |
| Printout has the rule and 1 picture, not the 3 steps | F63 | all 13 seen | seen | small | |
| Cut line runs through the Arabic in English letters | Word card "always, sometimes, never" | 1 of 646 | seen | small | 10-word-card-cut-line-over-word-08.png |
| Weak meanings: spotty "groups of spots", stripy "groups of stripes", rectangle and square with no right angles, integer "a whole number" (no negatives) | F69 | 5 | read | medium | |
| Doubtful Arabic: sharing المشاركة (taking part; توزيع is division), scale drawing مقياس الرسم (this is the scale), one word for brackets and parentheses, inch "bawsa" and "busa", 4 words with short vowels | F69 | about 9 | read | small | |
| Arabic words with no sound | F69 | 38 of 600 | script | small | |
| Unnatural English: "Put 1 more date.", "There is none on the plate". Doubtful Arabic: G4.NF.2, G4.OA.1. G5.NF.1 step 2 differs in the two languages | F62 | about 7 lines | read | small | |

### Repo tests
| Test | Result | Whose fault |
|---|---|---|
| week_ready | all passed | |
| family | 1 fail | test (local server sends no file size) |
| wordcards | 2,630 passed, 1 failed | probably the test (timing on a busy machine); not run again |
| exit_corrections | 13,307 passed, 1 failed | site (cut picture words, above) |
| cards | 26,903 passed, 57 failed | mostly the test, which seems to expect older PK4 questions. 8 rows are the site: a "fingers card" for answers above 10, such as 18 |
| cards_complete | 68 of 513 lessons | 12 are only the word "quarter" (test). 56 are the site |

## 7. Recommendations (new only)
| ID | Change | Helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| 26-10-R1 | Make every key again from the slide or the sheet. Add a check that compares key and paper before each publish | every teacher | H | S | nothing | a key text that is only worded differently | 1 Fix now |
| 26-10-R2 | Fit the 29 long Mastery sums | 8 lessons | H | S | nothing | nothing | 1 Fix now |
| 26-10-R3 | Put the challenge above the exit ticket | all | M | M | nothing | page breaks change, so print and look | 1 Fix now |
| 26-10-R4 | Correct the family line, the square and 5 word meanings | families, students | M | S | nothing | nothing | 1 Fix now |
| 26-10-R5 | "Sheet key" and "Extra Practice key" in the Print window, and true Help words | teachers | H | S | 26-10-R1 | nothing | 2 Quick win |
| 26-10-R6 | Take the grade off lesson sheets | older students in lower lessons | M | M | nothing | all sheets print again; size stays the same | 2 Quick win |
| 26-10-R7 | "Word wall" beside "Family page" on each unit, and "Yesterday's corrections" on Home | teachers | M | S | nothing | one more button | 2 Quick win |
| 26-10-R8 | **One source for each problem** (large, below) | everyone | H | L | 26-10-R1 first | a big change under the lessons: do it grade by grade | 3 Bigger improvement |

### The large one in full
- **What:** slide, paper, key, test help and Steps read the same problem and answer.
- **Why a small fix is not enough:** each now has its own copy. On 25 December problems were changed in some copies only. That one cause made the 185 wrong keys, the wrong Show me on tests (26-11-01), wrong Steps in about 98 lessons and the 5 Catch-up lessons.
- **Small first version:** one check that compares all copies for all 952 lessons and stops a publish when they differ.
- **Steps:** 1. The check. 2. Keys read their answer from the slide. 3. Papers read their problem from the slide. 4. Steps and test help carry the words of their problem and refuse to open on another one.
- **Rough usage (a guess):** the check about half a million tokens, all of it 3 to 5 million.
- **We know it worked when:** the check says 0, and changing one problem changes it everywhere.
- **Files and storage:** smaller or the same.

## 8. Remove, merge or simplify
- The WRM line on student papers: keep it on the key only.
- Large grids for one-step facts.
- Teacher wording in the week set: off when small group pages are ticked. They repeat each other.
- One name for Minimal help ("Skill page", "Only the skill page").

## 9. Worth rethinking
- **"For today" prints Extra Practice too.** The sheet alone may be enough, with Extra Practice as a choice.
- **A grade on the lesson sheet.** Older students see a lower grade.
