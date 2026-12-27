# Second look: Google Form answers and the strand test place (helper sec2)
Version 6b2c26af. I ran `lessons/student/form-questions.js` on every `items.json`, with the same hand list and pictures that the site uses. It gives 10,682 questions, 10,166 on Forms, and 3,102 with 2 or more boxes. "Places" counts every paper. "Questions" counts each different question once.

| Claim | Result | What the code gives | Count | My severity |
|---|---|---|---|---|
| 1. Boxes drop other right answers | Confirmed, but part of it is arguable | The printed key for quiz-g3-standard w21 question 1 lists "2; 7; 14" and "7; 2; 14". The Form boxes take only 2, then 7. A student who types 7 x 2 loses 2 of 3 points. domain-g5-nf pre 13 takes 5/10 and not 1/2, but its key lists 1/2. | My own count is 313 places (112 quiz, 56 step check, 145 other). The first reader had 315. Order 259 places, equal value 55, one place in both. It is 121 different questions if a new number makes a new question, and 102 by the words of the question alone. The first reader had 104. | Serious |
| 2. "7 r4" and "7r4" are wrong | Confirmed | quiz-g4-essential w37 question 1: the box takes only "7 r 4". The printed key also lists "7 r4". | 18 questions, 55 places. 8 of the 55 places show an example with spaces ("like 5 r 1"). 5 other questions (9 places) take "7r4". | Serious |
| 3. Open questions take one fixed answer | Confirmed, for 2 questions only | quiz-g5-essential w23 question 1: the key says any (4, y). The second box takes only 9, so (4, 5) is marked wrong. quiz-g5-essential w24 question 2 takes only (6, 5) then (9, 5). | 2 questions, 6 places. Other open questions are fine. "Write one fraction equal to 4/6" takes 7 answers. | Serious, but rare |
| 4. quiz-k-essential w28 question 3 | Confirmed | The first box takes only "6 frogs. 2". A child who types 2 is marked wrong. The other boxes take 4 and 6. The printed key shows the right sum, but its list of accepted answers has the same broken text. | 1 place | Serious, 1 item |
| 5. Grade 4 Decimals, two parts, one box | Confirmed | The picture shows both parts with empty boxes (6 hundredths and 55 hundredths). The Form has one answer box and takes only 55/100. "6/100" or "6/100, 55/100" is marked wrong. | 8 places in 6 papers, 4 different questions. All are in g4-decimals-tenths-and-hundredths. | Serious |
| 6. Unfinished answers count as right | Confirmed, but smaller | 7/9 - 5/9 takes "2". The list holds "2 ninths", and the code strips the word as if it were a unit. | Fractions: 3 questions, 10 places. Shapes and fruit, where "2" or "4" is right: 6 questions, 38 places. a.m. or p.m. takes "7:30": 1 question, 2 places. | Medium |
| 7. Strand test after 2 lessons (Grade 3 Multiplication and Division) | Partly | The timeline data is late. The calendar is right. See below. | 2 pacings for this strand | Medium |

## Which part of claim 1 is arguable
- 9 order places are not a fair loss. Example: "Factors, smallest first", or "a fraction = a mixed number".
- 68 order places are rows, groups or "times as many". Lessons may teach one order there. The key still accepts both.
- 46 order places are adding stories (5 on a bus, 3 more). The story gives an order. The key still accepts both.
- The other 136 order places give no clear order (area, volume, bonds, factor pairs, points "in any order").
- 6 of these places say "in any order" in the question, and the Form still takes one order.
So the strongest part is about 136 order places and 55 equal value places. I sorted these by the words of the question, so the split is approximate.

## Claim 7 in detail
- `lessons/player/seqbar.js` draws `home/sequence.json` in its own order. It does not sort it again and does not use the calendar for the order. So in Priority and Essential the timeline shows "Multiplication - equal groups" and "Introduce the multiplication symbol", then the strand test.
- The two lessons are tagged "Early start". The strand test tip says "Give it before Unit: Multiplication and Division A starts", so the timeline disagrees with itself.
- `home/calendar.js` is right. In Priority and Essential the strand test is on school day 15 and the first lesson is on day 19 (counted from 0). In Standard it is day 19 and day 21.
- For Kindergarten to Grade 5 the calendar has 111 strand starts and none is late.
- The timeline has 18 late strand tests by my count (Standard 2, Priority 10, Essential 6). 15 follow "Early start" lessons and 3 follow an "Extra lesson". The first reader had 22. I did not find the reason for the difference.
- I read the code. I did not open the timeline on a screen.

## Does the teacher get a warning?
No, for all the Form faults. The Assign panel calls the Form "A quiz that marks itself". After it is made, the panel names only the questions that stay on paper "because students draw or explain". None of the questions above is in that list. No note in the panel or the Form tells the teacher to check answers by hand. A teacher can see the replies in Google and change a score, but must notice the fault first.

## Not checked
- No real Google Form was made. How Google compares spaces and capitals was not tested. The site sends the exact answers listed above.
