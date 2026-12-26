# How to write "Exit ticket corrections"

After an exit ticket the teacher opens this page, taps the wrong answer students wrote and sees: what it means, a 5-minute reteach in 3 pictures, and one new problem to check with. Teachers also use it when no student made the mistake ("Someone wrote 56. Why is it wrong?").
Readers: busy teachers in Qatar. Students: ELL and special education, many are 1 to 3 years behind. So: plain, short, visual, exactly right.

Read `kit.py` (all the names, with how to call them) and `words/g2_add_subtract.py` (the model for quality and length). Write `words/<your batch>.py`: `from kit import *`, `D = {}`, then `D['slug'] = [Q(...), ...]`.

## What to write
1. One `Q` for each exit question that has a wrong answer worth fixing; in most lessons every question. `Q.a` is the slide's own right answer (short). `Q.q` = the question with its answer in it, at most 60 letters ('62 − 18 = 44', '3/4 of 12 = 9', '6:18 on the clock').
2. Each lesson: 2 to 3 wrong answers for 1 question; 3 to 4 in total for 2 or more questions. Never more than 5. They must all be answers a real student would write or say, each from a different way of thinking.
3. The lesson Guide's own common mistake is given in your batch file: it is always one of them (skip it only if it is mathematically wrong or cannot happen on this question; say so in your report).
4. Work every wrong answer out by hand: it must come from exactly the wrong step that "what it means" names. If two mistakes give the same answer, say both in "means".
5. `W(w, name, means, short, steps, check, show=, use=)`
   - `w`: what is on the paper, at most 22 letters (shorter is better: '56', 'B', '3/9', 'Yes'). For drawings, talk or actions start with what they did: 'Drew 4 sides', 'Picked the ball', 'Said 5' (the page then says “Someone picked the ball. Why is it wrong?”; without such a verb it says “Someone wrote ...”).
   - `name`: the mistake in 2 to 5 words ('Forgot the new ten', 'Counted the tick marks').
   - `means`: 1 or 2 short sentences, what the student did, with the wrong working. A false sum may never be written as a sum: write "Added the tops and the bottoms: 1 + 1 = 2 and 4 + 8 = 12", not "1/4 + 1/8 = 2/12".
   - `short`: the reteach in one line for the printed page.
   - `steps`: 3 steps `S(title, picture, say)`. Step 1 shows the problem or the idea with things or a picture, step 2 is the step the student got wrong, step 3 ends with the right answer to THIS question. Title = a short order to the teacher or class ('Exchange 1 ten', 'Count the jumps'). `say` = the words in “curly quotes”, at most about 85 letters, one idea.
   - `check`: a NEW problem of the same kind (different numbers), its answer, and the answer a student gets with the SAME mistake. Work both out by hand. For picture lessons describe it so that a teacher can do it with no paper ('Draw a clock at 7:20. What time is it?', 'Show 6 fingers. How many?').
   - `show`: the step whose picture goes on the printed page (the one that fixes the mistake; default 1 = the second). `use`: what is on the table ('base-ten blocks', 'counters', 'a paper clock', 'fraction strips').
6. The 3 pictures must be exactly right for the numbers in the step (count them), big and simple, and different from each other. Use a picture, not a number sentence, in at least 2 of the 3 steps whenever the topic allows. A picture never shows the wrong idea without a red cross or red words.
7. Repeat good reteaches: write small functions at the top of your file (like `sub_exchange` in kit.py) when several lessons fix the same mistake. But each page must read as if it was written for that question.

8. Multiplication: a × b is a groups (rows) of b: 4 × 3 is 4 groups of 3. When another order is easier, say it: "8 × 6 has the same answer as 6 × 8".
9. A lesson with 4 wrong answers prints on one page only when the texts are short: `means` about 85 letters, `short` about 38, the check question about 45.
10. True for every case, not only here: not "4 sides is a square" (a rectangle has 4 too), not "a square is not a rhombus". The new problem must give everything needed to do it, and the same mistake must really happen on it.
11. The page never prints a wrong picture with a right word: check counts, clock hands (the short hand moves on between hours), scale marks and shaded parts.

## Words
US words: math, meters, liters, color, center, zero. "Exchange" (never regroup, borrow, carry). "Assessment", never "test". Qatar: riyals and dirhams unless the slide itself uses dollars. No names of real students. No em dashes or en dashes. Minus is −, times ×, divide ÷. Fractions as 3/4 and 1 3/4 (drawn as real fractions). Grades K and PK: `say` very short, "What do you see?" style; the wrong answer is often something the child says or does.
Teacher talk is warm and plain, never "obviously" or "just". No idioms.

## Check your batch
    python3 lessons/_kit/exit_corrections/build.py <batch>            # must say 0 faults (every number sentence must be true, lengths, words)
    mkdir -p /tmp/shots/<batch>; node lessons/_kit/handoff/team/tests/exit_corrections_test.js 8841 /tmp/shots/<batch> /tmp/exit-corrections/<batch>   # must say 0 failed
Then LOOK at your pages (`python3 /tmp/ex/sheet.py /tmp/shots/<batch> /tmp/shots/<batch>/sheet- 8` puts 8 on one picture; read every sheet). Look for: a picture that does not match its words, a wrong count, words on top of each other, tiny pictures, a step 3 that does not end with the right answer, a check answer that is wrong.
