# Second look: lesson player (26 Dec, published copy 9e7dcfd9d, localhost:8123)
Fresh pages, real clicks, 1366x768 and 1920x1080, iPad 1180x820. Lessons not used by the testers unless said. Opened from the grade page row and by the plain address; two checks also with `?layout=aplus&bar=simple`.

## READ FIRST: the test browser hid a fault from everybody
The site looks for an automatic browser (`navigator.webdriver`). In one, it turns off the "I can" line, the first-visit tour and the new layout. The parameters `?layout=aplus&bar=simple` bring back only the layout. So testers and contact sheets did NOT see the slides a teacher sees. I turned that flag off, so the page behaves as in a teacher's Chrome.
**To test as a teacher: start Chromium with `--disable-blink-features=AutomationControlled`, or add `&stems=auto` to the address (read in the code, not tried).** The parameters themselves cause none of the faults below.

### NEW, SERIOUS (F33): the Talk first box covers the problem on We Do 1
- What a teacher sees: "Who is right? Why?" and the two student boxes lie on top of the picture, table, number line or answer boxes. Examples: g2-add-and-subtract-mass (the 450 g and 300 g labels are hidden), g3-round-to-the-nearest-10 (number line numbers hidden), g4-prime-numbers (table rows hidden), g1-unit-fractions.
- Count, by script at 1366x768 (a picture or table goes more than 12 px under the box): **643 of 722 lessons in Grades 1 to 5** (G1 120 of 133, G2 138 of 151, G3 128 of 146, G4 136 of 152, G5 121 of 140). PK4 and K: 38 of 39 sampled. More than 40 px: 630 of the 722. I looked at 16 flagged slides by eye: all 16 are really covered. g2-compare-lengths, not flagged, also looks as if its two lengths are hidden, so the count may be low.
- Also at 1920x1080 (3 of 3 measured, 1 more seen) and iPad (2 of 2 seen).
- Same lesson, same size, only the flag changed: flag on = picture ends 15 px above the box; flag off = 96 px under it, with and without the parameters.
- Cause: stems.css line 2 sets the bottom of the problem area with `!important`, which beats the room player.js (line 1081) leaves for the Talk first box.
- Turning "I can" off in More does not help (still 84 px under).
- Tester C's "0 cover anything" and talk_first_test (0 failed) are true only in the test browser. **F33 "works" must change to "works with a serious fault".**
- Pictures: 04-2x-talk-first-covers-picture, 04-2x-talk-first-covers-mass-labels

## The claims
| # | Claim | Verdict | My level | What I did and saw |
|---|---|---|---|---|
| 1a | F38: new problem on a slide has no Show answer | confirmed | serious | g3-round-to-the-nearest-100 We Do 1, g2-multiples-of-10 We Do 1, g2-days-and-hours You Do 1, g3-subtract-two-4-digit-numbers-more-than-one-exchange We Do 1 (board). Gray 4 of 4; key A gives nothing |
| 1b | Magic answer does nothing | confirmed | part of 1a | By More and by Shift+M, 3 boxes tapped each time, stay empty (1 lesson) |
| 1c | Pen, Highlight, Magic, Zoom, Board close it | confirmed, with one way round | serious | 5 of 5 buttons in 3 lessons; Pen, Highlight, Board and Zoom also in a 4th. **But the key P keeps the problem open and the pen draws on it** (4 of 4 stayed open, 1 drawn on). No teacher would guess this. With the pen on first, the corner button cannot be opened |
| 1d | Guide, Show me, Best tools stay on the old problem | confirmed | serious | Board shows 830, Guide says 460 and 500, Show me teaches 460. Guide words the same before and after in 4 of 4; Show me opened in 1 |
| 1e | Warm-up set has no answers for new boxes | confirmed, and worse | serious | 3 of 3 lessons (1 on the board): Show answer fills only the boxes marked "same". The next slide, "Warm-up answers", has **empty white boxes** for the new problems, also after Show answer (4 of 4 lessons, waited 6 s). The words are in the page but cannot be seen |
| 1f | Any other way to see the answer? | no | | Red bar: Easier, Same, Harder, Practice, Close. Practice opens a new tab with 8 OTHER problems, and their key at the end; the one on the board (830) was not among them. The corner button is behind the new problem |
| 1g | NEW: Next is dead while a new problem is open | found | medium | 4 of 4 lessons. Next pressed 3 times: same slide, same problem, no word |
| 2 | F38: Harder is often a poor "harder" | confirmed, and more common | serious | See the list below: 12 of 25 poor |
| 3 | F86: lit Next, Show answer, Guide, Tools do not do their job | confirmed | medium, fix first | g2-days-and-hours, k-measure-mass (with the parameters), g3-round-to-the-nearest-100 (board). Next: Help closes, slide does not move. Show answer: Help closes, no answer. Guide: stays on Step 1 of 2. Tools: tab opens under the dark layer, stays on Step 1 of 2. On the board my slide had no answer to show, so that one try does not count. Cause: help.js line 151 to 165 catches the press |
| 4a | F26: Next dead at the end of a group plan | confirmed | medium | g3-properties-of-multiplication (Group button on the Grade 3 page, 2 groups), g2-days-and-hours (3 groups), g2-draw-bar-charts (2 groups, board): 3 of 3, no card, no word |
| 4b | Group opened a second time starts at the last slide | confirmed | medium | 3 of 3. "Exit 1, slide 9 / 9" or "We Do 3, slide 7 / 7", and Next is dead at once. Same tab, as the grade page opens it |
| 5a | F28: part bar and clock show different minutes | confirmed | medium | Bar: Warm-up 14, I Do 8, We Do 12. Clock: Warm-up 5, I Do 10, We Do 10. Different in every lesson I opened (6 looked at). Groups too: a 20 minute plan shows "Exit clock / 5 min" and "/ 45 min" |
| 5b | F29: end card of yesterday's lesson | confirmed | medium | 3 of 3, 1 on the board |
| 5c | F29: a lesson inside a lesson, two sets of bars, no way back | partly | small to medium | Open does load a lesson inside the lesson, 3 of 3. But there is **one** set of bars, it looks like a normal lesson, and "Back to today's lesson" is in reach while the card shows. In g2-days-and-hours it opened a different lesson (Add money), so the teacher loses today's lesson |
| 5d | F39: end card with groups hides Next lesson at 1366x768 | confirmed for most | medium | 2 of 3: Open, Print and Back are under the edge. 1 of 3 (g2-days-and-hours): Open can be pressed, only Back is hidden. All fits on the board and without groups. The card can scroll, nothing says so |
| 5e | F39: review day shows the old date | confirmed | medium | g2-subtract-lengths, Week 14: next "Wed 18 Nov, Week 10". g3-comparison-sum-and-difference, Week 29: next "Mon 8 Feb, Week 20". No word "Review" (g2-subtract-lengths was also used by the tester) |
| 6a | F25: first PDF press from Extra Practice or Homework jumps to Warm-up | confirmed | medium | Extra Practice 3 of 3, Homework 3 of 3 (1 of each on the board). Slides then also shows Warm-up. Second press: right |
| 6b | Start card covers the PDF | confirmed | medium | 3 of 3. Comes at Check 5, was still there at You Do 1 or We Do 3, where I stopped. 846 x 123 px; on the HP it also covers the Guide tabs and Must say. On the board it covers only the paper |
| 6c | Both view: tool names overlap at 1366x768 | confirmed | medium | 2 of 2. **Also on the board** when there are 5 tools (g2-multiples-of-10), so "fine on the board" is not always true |
| 7 | F32: green answer covers the step buttons | confirmed | medium | 7 of 23 slides in 6 lessons (HP), 5 of 7 slides in 2 lessons (board). Know it 7 of 7, Write it 4 of 7, See it 1 of 7, Make it never |
| 8 | Known fault: Show me on a Warm-up at 1366x768 | **fixed** | none | g3-fractions-on-a-number-line slide 2 and 7 more lessons (g2-days-and-hours, g2-compare-lengths, g3-round-to-the-nearest-100, g2-tell-the-time-to-5-minutes, g3-perimeter-of-a-rectangle, k-measure-mass, g4-add-fractions-within-1), all 4 boxes, first to last step: Back, Play, Next step, See the answer, Feedback, More steps, ? and X all in sight. I did not know which 5 other lessons were meant |

### Harder: 25 random problems, Grades 2 and 3, first press, by eye
**Truly harder: 11.** 28÷4 to 48÷4; 7,405−404 to 3,647−467; which column to 188+629; 125+346 to 188+629; 27×10 to 811×10; count past 1 whole to tenths past 8; 63−28 to 749−196; arrow to 700 to arrow to 330; 0.8+0.2 to 0.35+__; half of 10 to half of 14; tenths to hundredths.
**Poor: 12.**
- True or False fact, other skill or easier: 18 as a double to "3 × 9 = 27"; is 9 odd or even to "3 × 9 = 27"; 16 tens to "67 + 52 = 19"; 8 × 6 with factor pairs to "64 ÷ 8 = 8"; 12 in groups of 3 to "2 × 5 = 10"
- Not harder, same kind: 8 × 4 to 6 groups of 2; round 250 (halfway) to round 830; QR 7.60 − 3.20 to QR 4.50 − 1.10; 634 − 275 (2 exchanges) to 2,548 − 1,217 (none)
- Other skill: which is greater, 1/3 or 1/5, to 1/6 of 60; parts in one fourth to "1/4 of a number is 4" (Grade 4); 9 + 6 to counting a ten and 8 ones
**Not sure: 2.** 7:35 to 12:05; 200 more than 345 to True or False 391 − 233.
The testers' 467 + 324 of 2,850 (27%) counts only by type. By eye it is 12 of 25 (48%); small sample, so say "between a quarter and a half".

## iPad 1180x820, 3 lessons (g3-round-to-the-nearest-100, g2-days-and-hours, g2-draw-bar-charts; each window in 2)
| Where | Result | Level |
|---|---|---|
| Part bar, whole class | **Homework is out of sight and On my own is cut in half.** The row is wider than its place (978 px in 833 px). A finger swipe did not move it (2 of 2). Way round: Print, Homework, or Next from Mastery | medium |
| Part bar, 2 and 3 groups | **"Who does what" is behind Finish**, so the teacher cannot see that the table exists (2 of 2). Opened, the table itself fits | medium |
| Settings | Done and the last row are under the edge; it scrolls | small |
| More | last row under the edge; it scrolls | small |
| Print | main button in sight, last line of links at the edge | small |
| We Do 1 | Talk first box covers the problem | serious, see top |
| Title, slide, Guide (Must say and Full guide), Support, Tools, Steps, end card without groups | nothing cut off | none |

## Small things seen on the way
- With a new warm-up problem open, the name under the slide reads "Warm-up 2001" (3 of 3 lessons).

## Not checked
PDF view of F38; Magic answer in more than 1 lesson; Home opened inside a lesson; end card with groups on the iPad; the live address.

## Pictures (2x size)
04-2x-talk-first-covers-picture, 04-2x-talk-first-covers-mass-labels, 04-2x-new-problem-no-answer-old-guide, 04-2x-warm-up-answers-empty, 04-2x-answer-covers-write-know. Scripts: /tmp/a3/feat/S (t.js opens pages as a teacher gets them).
