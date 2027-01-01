# Round 6: practice groups and guidelines (31 Dec 2026)

## PD book and "Delete my groups" (PR 653, ee1d051bc): PASSES
- Button tried with real clicks in all 7 grades: 1 or 2 groups made on 3 Jan, asked with the names, Keep them changes nothing, Yes deletes. Home then shows the class, its next lesson and "Continue the set-up" (looked at on 3, 4 and 5 Jan for K to Grade 5, 3 Jan for PK4). Not tried by hand: 3 groups, Intervention groups (the thread's own test has one Intervention group).
- delete_groups 17, my_teaching 65, home_row 42 checks pass.
- p. 8 guidelines agree with set-up step 4 (more than 2 years behind AND cannot access), home/nextstep.js (Catch-up 1 or 2, Short 3 or more, Full after a step check not passed) and PD Guide 2 (grade table, 1 or 2 behind stays on grade level with support). The Catch-up row for "1 or 2 behind and cannot access" comes from nextstep.js; Guide 2 does not name it.
- Answers for students A, B, C on p. 34 are right.
- The lines listed in round 5 are gone. No page says that the site suggests a path.
Small, not blocking:
 a. p. 18: the "Delete" box touches the black table header. Add a small gap.
 b. p. 5: the six cards stand in another order than on slide 9. The same starting order helps when the room does it together: Make groups, See where we are, Domain assessment, Mark it, Teach, Strand assessment.

## Slides (PR 651, bafab80b8): three small changes, then it passes
All 35 slides fit and have no contrast fault. Ordering cards, guideline buttons, recall question and both grade pickers work. First lessons and dates match the book.
 1. Slide 17: the time is too short for what the pair has to do. The slide has two new cases, and book p. 8 asks for a pathway for A, B and C. That is five decisions plus the guidelines in 1:15. Use the book's students A, B and C (in Grade 4) on the slide in place of the two new cases. They follow from slide 16, and the answers are on p. 34. Timer 2:00. Activity 3 has 3:30 left over outside its timers, so it stays at 11 minutes.
    To give an answer, the slide must say who can access the lessons: A (starts at Grade 2) and B (starts at Grade 3) keep up with help, C (starts at Kindergarten) cannot do the lessons.
 2. Slide 33 notes and run sheet: "Home then shows ... the strand assessment as the next step" is true on Home only for Grade 1. Say: "Home then shows the class with no groups, its next lesson and Continue the set-up."
 3. Activity 8 is tight: delete (0:45), 10 ticks and a Monday box on p. 18, 5 exit questions on p. 36, and slide 35, in 4 minutes. Activity 4 has about 10 minutes outside its timers. Move 1 minute: Activity 4 = 24, Activity 8 = 5, Session 2 stays 45. Slide 33 timer 1:00, slide 34 timer 2:30.
Activity 2 is fine: 6:15 of timers in 9 minutes.
All times are estimates. Nobody has run the session with people.

Order of going live: 653 first, then 651 (slide 33 uses the new button).

## Second look
- PD book at e6b95d474 (p. 5, 8, 18, 34 changed): PASSES.
- Slides at f7ff75da5: timers, minutes and notes are right. Two small faults left:
  1. Slide 17: after two wrong taps on one card, "Look again:" makes the buttons so wide that the third card leaves the screen. Tested fix in deck.css: minmax(0,1fr) columns, and content:none for button.no::before on this slide only (the dashed pink button still shows "not this one").
  2. Slides 16 and 17 say "Group A, B, C"; the book says "Student A, B, C" and then asks which two could be one group. Use "Student" on both slides and in the notes.
