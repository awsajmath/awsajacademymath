# Tests 2: weekly quizzes, step checks, Google Forms, form pictures, test help

Commit 6b2c26af. Covers F77, F78, F81, F115, F117, F127 and changes 506, 521, 530, 550, 555, 584.

## Results

Scores in this order: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, accessibility.

| Feature | Verdict | Scores | Why |
|---|---|---|---|
| F77 Weekly quizzes and names | works | 4 4 4 4 n/a 4 5 3 4 | No wrong key found. Clean pages, the topic is under the title, each miss has a next step. Two week numbers show ("Week 1 quiz", "calendar week 20"). 164 of 821 quizzes have 3 questions or fewer. |
| F78 Step checks | works | 4 4 4 5 n/a 4 5 3 4 | No wrong key found. 2 questions a skill, a clear pass bar, a read-aloud line for every question. The key adds 3 or 4 pages, one with only 2 rows on it in 3 of the 6 I opened. |
| F81 and F117 Google Form questions and answers | works with a fault | 3 4 3 3 n/a 3 3 n/a 4 | The first answer of each box is right, except 1 broken key. But the Form marks many right answers wrong. See faults 1 to 6. |
| F127 Form pictures | works | 5 5 4 5 n/a 4 5 n/a 4 | All 9,243 entries have a file. None is left over from an old question. All 48 sampled pictures fit their question. |
| F115 Help uses the question's own numbers | works | 5 n/a 5 4 5 4 5 4 4 | Every question has help. No walk-through ends on another answer. 26 places use another child's name. |

Visual is n/a for F115 because I read the help as text only.

| Change | Verdict |
|---|---|
| 506, 521, 530 (test help) | work |
| 550 (label and old pictures) | the Form pictures are there. I did not open the 2 decimal grid papers. |
| 555 (Form answers) | works with a fault. The same kind of fault is still in many other questions. |
| 584 (Form pictures) | works |

## Faults

**1. Serious. The Form marks a right answer wrong when a question has 2 or more boxes.**
The question list already holds the other right answers, and the paper key prints them. `lessons/student/form-questions.js` keeps those answers for a question with 1 box, but drops them when it splits a question into boxes.
Count: 104 different questions, 315 places (113 in quizzes, 57 in step checks, 145 in other tests). I compared the accepted list in every `items.json` with the answers each Form box takes. This is 3% of the 10,166 questions on Forms, and 10% of the 3,102 with 2 or more boxes.
- Order (87 questions, 259 places). quiz-g3-standard w21 question 1: 7 cm by 2 cm. The Form takes only 2 x 7. A student who types 7 x 2 loses both boxes. Some of these are told by the lesson to go in one order (rows first), but the paper key still accepts both.
- quiz-g5-essential w23 question 2 says "in any order" and w27 question 3 does too. The Form takes one order only.
- Equal values (18 questions, 56 places). domain-g4-nf post 9: 6 x 1/4. The Form takes 1 2/4 and not 1 1/2. domain-g5-nf pre and post 13: 5 ÷ 10 takes 5/10 and not 1/2.

**2. Serious. Open questions have one fixed answer on the Form.**
quiz-g5-essential w23 question 1 (4 places): "Write a new point on the same line." Only (4, 9) is right on the Form. The paper key says any (4, y) is right, except J and K. quiz-g5-essential w24 question 2 (2 places): only (6, 5) then (9, 5). Count: 2 questions, 6 places, from a search of the prompts for open words. The first count above does not include these.

**3. Serious. One broken answer.**
quiz-k-essential w28 question 3, 2 frogs and 4 more. The first box takes only "6 frogs. 2". A child who types 2 is marked wrong. The paper key is right. Count: 1 place, from a search of all typed answers for sentences.

**4. Serious. Remainders need exact spaces.**
18 different questions, 55 places, take "7 r 4" but not "7 r4" or "7r4". Example: quiz-g4-essential w37 question 1. Most of these boxes say only "Type r for the remainder" and show no example with spaces. The remainder questions in 5 other places take all the ways.

**5. Medium. Number lists need a space after each comma.**
"14, 16, 18, 20" is right and "14,16,18,20" is wrong. 5 questions, 12 places: domain-g5-oa pre 8 (5 places, both patterns), g4-multiplication-and-division-a essential-post 1 (2), quiz-path-fractions-decimals-percentages-g5 w01 question 4 (1), rung-operations-algebra-g4 Form B question 1 (1), g4-operations-and-algebra standard-pre 9 (3).

**6. Medium. One box hides two or more answers.**
g3-multiplication-and-division-b standard-pre 16 (8 places): "Break apart 63. Then divide by 3." The Form takes only "60 and 3". The picture has 7 boxes, and a student would expect to type 21. quiz-g4-essential w06 question 3 (1 place) takes only "2,000 and 10".

**7. Medium. Points on the Form do not match the paper.**
Paper gives 1 point a question, only when every box is right. The Form gives 1 point for each box. So a 4-box question is worth 4 points. This touches the 3,102 questions with 2 or more boxes. A step check has a pass bar of 80%, so the Form score cannot be used for it without counting again.

**8. Medium. Some wrong or unfinished answers are taken as right.**
- 7/9 - 5/9 takes "2" as well as 2/9: 3 questions, 10 places (domain-g4-nf post 6, quiz-g4-essential w14 question 2, w18 question 4).
- g2-time essential-post 6 asks a.m. or p.m. and takes "7:30": 2 places.
- "Which shapes do you make? Type A, B or C" takes "2": g1-fractions standard-pre 1 (19 places) and rung-fractions PK Form A question 5 (1 place). "What shapes? Type the name" takes "2": 2 questions, 11 places. "Which fruit?" takes "4": 2 questions, 7 places.
- A cost of QR 34 takes "3400" with no unit: 2 places, strand-statistics-data 17.

**9. Medium. "Type the 1st answer" does not say which box.**
62 different questions, 589 boxes. Most are number tracks, where it is clear. It is not clear for two children sharing cakes (domain-g5-nf 12: 7/3, then 2 1/3) or for "octagon" then "equal" (domain-g3-g pre 3, 9 places).

**10. Small. Broken lines of text on the Form.** Example: "70 + / - 16 = ? ? = ? in" (domain-g2-md pre 10). Decimal questions say the same sum twice (g5-decimals standard-pre 17). I saw about 50 such different questions. This count is by eye.

**11. Small. The help uses another child's name.** Kim is Khadija, Kay is Khawla, Tom is Tariq, Sam is Saad, Mia is Maha, Tommy is Tamim. 6 different questions, about 25 places. Example: domain-k-g pre 6. The math is the same.

**12. Small. "Quarters" on the paper, "fourths" in the help.** Example: g1-fractions standard-pre 10. quiz-path-fractions-decimals-percentages-g3 w03 uses "fourths" and "quarters" on one quiz. I did not count all of them.

## Best repair

Faults 1 and 4 have one cause each, in `form-questions.js`. For a question with several boxes, use the accepted list. Where order is free, make it 1 box ("type the two numbers"), or name the box ("rows", "in each row"). Add the ways to type a remainder and a list for every question.

## What I checked

- By script, all 10,682 test questions (3,968 quiz, 1,398 step check, the rest strand, unit and domain). 10,166 are on a Form and 516 stay on paper.
- Answers worked out by script: about 2,000 questions (770 quiz, 298 step check). No wrong key. All 74 script warnings were read and were false alarms.
- Help, all questions: every one has steps. I compared the steps with the answer and checked the sums in 4,197 different walk-throughs. No wrong ending and no false sum. The site's own check also passes.
- By eye: 9 quizzes with keys, 6 step checks with keys, 48 Form questions with pictures and about 30 more suspect ones, and 43 help walk-throughs. I solved each one. All keys and help were right, apart from the Form faults above.

## What I did not check

- About 3,200 quiz questions and 1,100 step check questions need the picture or are in words. A script could not solve them, and I read only the ones in the samples.
- I did not make a real Google Form, because that needs a school sign-in. How Google treats capitals and extra spaces is not tested. The faults come from the exact answers the site sends to Google.
- I did not watch the help play as slides.
- I did not open quizzes or step checks on the board.
- I did not check the pictures one by one for the new place value colors. The place value pictures in my sample had them.
