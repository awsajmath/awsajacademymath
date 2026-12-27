# Player 1: the lesson player, used like a teacher

Live site, `?layout=aplus&bar=simple&stems=auto`. Sizes: 1366x768 for most steps, and 1920x992 for the Grade 4 lesson only.
Lessons used (8): g3-compare-amounts-of-money, g4-efficient-division, g5-short-division, k-use-a-number-line-to-20, g1-10-more-10-less, pk-explore-simple-patterns, g2-equivalent-lengths-metres-and-centimetres, g1-the-2-times-table (Warm-up only). g4-numbers-to-1000000 was opened only to see that Next lesson goes there.

## Result for each feature

| Feature | Result | What I did and saw |
|---|---|---|
| F25 Slides, Both, Back, Next, unit list, part bar, dots | Works with a fault | Both scrolls the sheet to the same problem and rings it (about 2 to 10 seconds to load). Back, Next, arrow keys, part bar and dots go to the right place. Fault 5. PDF alone was not pressed. The Grade 3 money and Grade 2 lengths lessons show no unit button or Yesterday's homework button. I did not find out if that is meant. |
| F26 Whole class, 3 groups | Works | 3 groups showed Core 13 minutes (7 and 6), a "Who does what" table that fits 45 minutes, and the other parts gray. Changing group goes back to the title slide, so the teacher loses the place. 2 groups was not pressed. |
| F27 Stop point | Works with a fault | Grade 5 short division: the bar has a "Day 2 starts" flag. Next after We Do 3 opens "Stop here today?". A second Next lands on You Do 2, so You Do 1 is passed over (1 try). "Finish day 1" was not pressed. |
| F28 Clock and stations timer | Works with a fault | The clock runs and follows each part. The timer counts down and stays on when the lesson changes. Faults 5 and 6. |
| PR 515 One set of minutes | Works | Bar minutes and clock total agree in all 7 lessons I added up (for example Grade 5: 8 + 7 + 9 + 3 + 14 = 41). The total includes the 14 minute warm-up marked "If you have time". |
| F29 Yesterday's homework, Homework, Extra Practice | Works | Yesterday's homework opened the right lesson, and "Back to today's lesson" came back. Show answer works in Homework and in Extra Practice. In the Grade 4 homework the answer sat at the side and the big boxes stayed empty. |
| F30 Pens, board, undo, clear, zoom, full screen | Works | Pen, Magic pen, Undo, Clear, Zoom, Focus and Board all did their job. Full screen opens a second tab that needs one more tap, and the shown answer is hidden again there. Highlighter was not used and Redo was not proven. |
| F31 Text size, Settings | Not fully checked | The Aa panel opens (60 to 180 percent) and the More menu opens. I did not change a size or open Settings. |
| F32 and F89 Show answer | Works | Answers were hidden until Show answer on every slide I opened. About 12 answers in 7 lessons were solved by hand and all were right. Boxes fill, choices are ringed, match lines are drawn. |
| F33, PR 498, PR 532 Talk first | Works | The box did not cover the problem or picture in We Do 1 of Grade 3, Grade 5, Kindergarten or Pre-K at 1366x768. |
| F35 Key words | Works | "remainder" and "pattern" are highlighted. The word card has English, Arabic, sound buttons and a sentence. Its picture was blank in one screenshot taken at once. I did not look again, so this is not reported as a fault. Sound was not heard. |
| F37 Bigger number sentences | Works | Large and easy to read. |
| F38 and F97 Same, Easier, Harder | **Works with a fault** | Grade 3 money: right in the slide, right answers, and the Guide changed too. On 3 other problems the old window opened. Faults 1 and 2. |
| F39 Finish and Next lesson | Works | Finish opens with clear choices and Next lesson goes to the right lesson. "Mark as taught" was not pressed. |
| F40 Number line arrows | Works | Kindergarten jumps from 0 to 4 and the red arrow are clear. |
| F123 Answers slides | Works with a fault | Grade 1 the 2 times-table, slide 3: boxes fill with 11 and 68 and the longer line is ringed, but the triangle is not ringed. Fault 3. |

## Scores

| Ease | Visual | Teaching | Coherence | Steps | ELL and SPED | Accuracy | Talk | Accessibility |
|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 4 | 3 | n/a | 4 | 4 | 4 | 4 |

- Coherence is 3 because the Guide speaks of the old problem beside a new one, the change buttons act in two different ways, and the groups have three sets of names.
- Steps is n/a because I did not open Show me.
- Accessibility rests on size, contrast and arrow keys only. No screen reader was used.

## Faults

1. **Same, Easier, Harder: the old window has no Show answer, and the Guide is wrong for it. Medium to serious.** 1366x768, 4 tries of 4, on 3 problems: Grade 4 efficient division You Do 1 (Same) and You Do 2 (Same and Harder), Kindergarten number line We Do 1 (Same).
   - Show answer is gray. Key A says "No answer is stored for this problem."
   - The Guide beside it still shows the old problem's answer and mistake. Kindergarten: the arrow is at 9 and the Guide says "Look for: Talal: 6". A teacher who trusts the Guide gives a wrong answer.
   - Next does nothing useful until the window is closed.
   - The hidden Magic answer pen may give the answer. I did not try it, so the second reader should.
   - Where else: `newnums/README.md` says any problem the kits do not understand keeps this window. PR 545 names about 6,300 changed problems, and `regen_matches.json` holds 9,916 matches. So perhaps a third still use the window. This is an estimate, not a count.
2. **Harder gave an easier problem on another skill. Medium.** Grade 4 efficient division You Do 2, "Circle the way that is the same as ÷ 8", 1 try. Harder gave "True or False? 15 ÷ 5 = 3", labeled "Level 4 of 5: Enrichment". I did not count others.
3. **An Answers slide does not ring the right shape. Small to medium.** Grade 1 the 2 times-table, slide 3, box 2 "Circle the triangle". 1 slide, looked at again after 4 seconds. The words "the triangle" appear but no ring. The line in box 3 is ringed. The words "Circle the triangle" are in the files of about 85 lessons. I did not check how many miss the ring.
4. **Homework quick facts carry the lesson goal. Small to medium.** 2 of 2 seen. "7,370 − 60" sits under "I can divide and find the remainder". "8, 7, 6, □" sits under "I can find and name patterns". One rule in `stems.js` writes the line, so it is likely in many lessons. The Guide there also reads "7,370 − 60 equals" as a broken sentence, and gives "7310" with no comma.
5. **The bar and tools run out of room at 1366x768. Small to medium.** With the timer on, "Homework" was cut off in Pre-K, and "Who does what" was hidden in Grade 4 with 3 groups. It fits in Grade 1. In Both view the Best tools names overlap and cannot be read.
6. **Three sets of group names. Small to medium.** The timer says Group 1, 2, 3. "Who does what" says Group A, B, C. Finish says Tigers, Falcons, Lions.
7. **A dot between answers can look like multiply. Small.** Grade 4 You Do 1 shows "Answer: 12 · 12 ÷ 3 = 4 · 4". A script count found 563 answer lines in 147 of 952 lessons with a number, a dot and a number. 222 of them also hold operation signs.
8. **Small ones, each seen once or twice.**
   - Tips stay on the screen after a tap and cover the lesson title, the pens or part of a slide.
   - The Answer badge half covers the title in the slide header.
   - Pre-K We Do 1 lists "Pattern maker" twice in Best tools. The key words say "spotty" and "stripy", and the slide says "spotted" and "striped".
   - Grade 5 You Do 2 Guide says "carry", but the site's word is "exchange".
   - With one warm-up box in focus, the Guide still says "Do all 4 boxes".

At 1920x992 (Grade 4) every button was in sight. At 1366x768 every button was in sight except in fault 5.

## What would make it better, most useful first

1. Give every new problem a working Show answer, and hide or change the Guide while the old window is open.
2. Check that Harder stays on the same skill as the problem and is never easier.
3. Ring the choice on every Answers slide.
4. Use one set of group names everywhere.
5. Let the bar shrink when the timer is on, and stack the Best tools in Both view.
6. Leave the "I can" line off homework quick facts.
7. Keep the same slide when the teacher changes the group setting.

## What I did not open or prove

PDF alone, 2 groups, Finish day 1, Mark as taught, Settings, a changed text size, Highlighter, Redo, Exit slides, Mastery, Show me, Class echo, the sounds, the Magic answer pen, and 1920x992 outside Grade 4. The browser tool refused Ctrl+Z, so I tested the Undo button only.
