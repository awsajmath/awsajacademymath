# Changes since 27 December, checked (third audit)
Pull requests 591 to 616. All are merged except 614, which is not a pull request. Opened on the local copy at 1366 x 768. "Others" means a finding or a line by another reader in this audit. Size is the size of the fault.

Result: **works 13, works with a fault 9, by test or by others only 3.** None is broken as a whole.

| PR | Promised | Result | What was opened | Fault and where | Size |
|---|---|---|---|---|---|
| 591 | Mend what audit 3 found: papers, Catch-up, new problems, Forms, Guide, Steps words | works with a fault | 22 slides with Steps in 22 lessons. The numbers are right | g4-line-plots-with-fractions Warm-up 3 (402 - 156): Steps and Guide say "Write 402/156" as a fraction. The echo counts up while the Steps use columns in g4-estimate-volume Warm-up 4, g3-make-a-whole-with-tenths Warm-up 1, g2-interpret-bar-charts Warm-up 4, g2-equivalent-capacities Warm-up 3. Very small boxes on 6 warm-up answer slides, for example g2-sharing-and-grouping box 2. Papers, Forms and Catch-up: see others | medium |
| 592 | English and Arabic sound for review days and stories | works, English voice not heard | 10 lessons, 10 review days, 47 stories. Arabic text opens, its sound file answers, its numbers match the English | The test browser has no English voice. See hear-it.md | none |
| 593 | The paused bar no longer overlaps itself | works with a fault | 5 widths, 1024 to 1920 | At 1024 wide the heading breaks into 4 lines, is cut at the top and touches the bar | small |
| 594 | Ladders, strands and grades open and close | works | Lists in K, Grade 2 and Grade 5 lessons | Others: 08-fluency | none |
| 595 | One screen to choose, print and run | works | As 594, with Print and run | An opened list shows only its first row of level buttons at 1366 | small |
| 596 | 16 ones in columns of 5, no taller than the ten | works | The one place it is for: g2-flexible-partitioning-of-numbers-to-1000 I Do 2. It shows 5, 5, 5, 1 | | none |
| 597 | January plans, weeks 15 to 38; the pacing guide follows | works with a fault | 6 grade pages, all their tabs. The plan is there; MAP in week 30 stands in Grades 3 to 5 only | **The Downloads on the grade pages still show the old plan.** See 1 below. Known from others: Enrichment shows 0 lessons, Grade 5 weeks 37 and 38 are empty | serious |
| 598 | Big number tiles for the lists | works | As 594 | | none |
| 599 | The Chain drill always starts | works | 20 starts at Grade 5 level 15, 0 empty | | none |
| 600 | Audit 3 fixes, second set | works with a fault | 22 places, numbers right | "Now find another way" shows when every way is already drawn, in about 15 of 22 (A3-player-10) | small |
| 601 | PK4 year in color tiles, dates on one line | works | Year charts of PK4, K, G1, G3, G4, G5 | | none |
| 602 | Advanced Practice, no exit ticket | works | Bar, papers and page of 1 lesson. Others: 0 exit tickets in 951 files | | none |
| 603 | PDF view tools show the problem's numbers | works | 4 lessons | "Start the lesson" covers the top of the tool (A3-player-04) | small |
| 604 | Show or Print on every button, new Print screen | works with a fault | g2-multiply-by-3 | Opening takes 5 to 13 seconds; the hover note covers part of it (28-10-14) | small |
| 605 | The whole problem stays on top of every step | works with a fault | About 70 Steps windows | The problem stands twice at the top: g4-line-plots-with-fractions Check 7 (7/8 - 3/8), g2-subtract-fractions Check 5 (3/7 + 2/7). The head runs under "Step 5 of 5" in g3-divide-a-2-digit-number You Do 6 | small |
| 606 | Show answer fills 7 slides again | by others only | Not opened here. The readers read all 7 slides and report no empty box | | none |
| 607 | One tracker file for each grade | works with a fault | All 8 files download. Contents by others | Wrong color bands (28-11-01) | serious |
| 608 | Shade required and suggested assessments | works | K, G1, G3, G4, G5 pages. Required: full color, thick border, star. Suggested: lighter, dashed. Strand pages not opened | Help and Feedback cover Assign at 1366 (01-19, not from this change) | small |
| 609 | Test only | by test only | Nothing on the site to see | | none |
| 610 | Fraction pieces go on a bar, pictures match | works | 20 fraction problems, all right | | none |
| 611 | Smallest place first on the whole site | works with a fault | 22 places, 21 right | g2-add-2-digit-and-3-digit-numbers We Do 4 (234 + 57) and Extra Practice 3 (346 + 48): the words say ones first, the Steps number line jumps the tens first. Also the echo in g2-mixed-review-27 | medium |
| 612 | Test only | works | The change is only in a test. Assign is the fourth assessment button on the pages of 608 | | none |
| 613 | MW4K sheets: tools go full size | by test only | 2 tries here with a stand-in sheet; it did not load in 60 seconds, so it was not seen. Others: the mw4k_large test passes 93 checks | | not known |
| 615 | Smallest place first in the last 4 lessons | works with a fault | 9 places | g2-mixed-review-15 slides 3 and 6: the answer picture still jumps the tens first | medium |
| 616 | Move blocks | works | 3 lessons (2 in Grade 2, 1 in Grade 1). Exchange turns 12 ones into 1 ten and 2 ones | Undo stands only inside More (26/3-07-07) | small |

Fewer than 3 places were opened for 596 (it has only one), 602, 604, 606, 609, 612 and 613.

## Found beside the changes
1. **The Downloads show the old plan (597). Serious.** Every grade page K to 5 offers "Year at a glance", "Weekly Pacing Guide" and "Handbook" as PDFs. They were last changed on 26 December, before the January plans. A teacher who prints one teaches from another order than the site.
   - A script compared Year at a glance with the Standard plan: site lessons that stand in the same week in the PDF: K 23 of 98, G1 1 of 99, G2 18 of 93, G3 0 of 97, G4 33 of 115, G5 17 of 83. Some lessons are only 1 week off, and some have another name in the PDF, so read these as a sign, not as an exact count.
   - Read by eye, Grade 3: the PDF starts with Operations; the site starts with Number, and Operations comes in weeks 5 to 15. Kindergarten: Operations is second in the PDF and last on the site (weeks 25 to 35). The Kindergarten PDF also has a MAP window in week 30; the owner wants it only in Grades 3 to 5.
   - Right: make the PDFs again from the new plan, or take them off until then. The weekly guides of Grades 1, 2, 4 and 5 were not read by eye.
2. **The Steps window leaves out the last column in column adding and subtracting (605, older code). Medium.** For 35 + 26 it goes from the ones to "61". The step "Tens: 3 + 2 + the exchanged 1 = 6" is never said. 32 of 34 sets opened by script do this; seen by eye in g1-add-two-2-digit-numbers-across-a-10 Exit 1. 187 written sets have such a step. Likely place: lessons/player/probsteps.js, near lines 185 and 303.

## The 15 rows "not finished" in the old file
The lesson readers have now read 952 lessons. A word search of their lines answers most rows.

| PR | Promised | Result now | How it is known |
|---|---|---|---|
| 513, 539, 563, 573 | Finished pictures after Show answer, all grades | works with a fault, medium | The search finds about 260 picture faults of this kind in about 225 lessons (9 serious, 80 medium, 171 small); this includes a few of another kind. Most of the serious ones are a red ring round a given number, for example g5-proportion-problems 22, pk-continue-patterns-beyond-10-14-20 11. On review days about 50 slides are unfinished: exchange not shown, chart row empty |
| 507 | Tools, Help, group plans, fluency | not checked as one change | Its parts are in 03, 07, 08 and 09 of the findings |
| 510, 517 | Challenge Steps draw as they speak | not checked here | See challenge.md and 05-steps.md |
| 514 | Check every answer slide (report only) | done by reading | The readers read the answer slides of the 952 lessons. The check itself only reports |
| 528, 551 | Tools show the slide's things and colors | works with a fault, serious | 26/3-07-01: Scale draws things off the pans. 26/3-07-09: the tool misses the problem |
| 532 | Wrong slides corrected; problem stays visible in Talk first | works with a fault, medium | The problem stays visible in 34 of 34 (player.md). In about 8 K and Grade 1 lessons Talk first hides the sentence, word or sign to complete, for example k-doubles 10, k-compare-numbers 11 |
| 538 | Next counts once on slow boards | not checked on a slow board | |
| 541 | Exit corrections: 3-line lists fit | works, by readers' lines | No reader reports a cut list on an Exit slide |
| 564 | Extra tool buttons mended or taken off | works with a fault | See 07-tools.md, 26/3-07-08 and 26/3-07-09 |
| 566 | Home opens the assessment on its day | not checked | Needs another date. The Help button still covers Assign (01-19) |

## Not checked
The English voice; 613 on screen; strand pages of 608; real boards, iPads and printers; 507, 510, 517, 538 and 566 as said above.
