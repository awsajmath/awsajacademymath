# Audit 4: what changed since Audit 3.0

> The four faults below were fixed in pull request 648.

Dec 30, 2026

**The site scores 4.1 out of 5, up a little from 4.0.** The serious faults from Audit 3.0 that were checked again are gone. The 26 changes since then brought in one new serious fault and three medium ones. Nothing on the site was changed during this audit.

## Scores

Each part is the plain average of its areas (1 to 5). Unrounded, the whole site went from 4.01 to 4.07, so this is a small step, not a jump.

| Part | Audit 3.0 | Now | Why it moved |
| --- | --- | --- | --- |
| Student papers | 4.2 | 4.3 | The overprinted PDFs are fixed (6,493 files checked) |
| Lesson slides | 4.3 | 4.2 | Same, Easier or Harder sometimes leaves the lesson’s skill |
| Intervention pathway | 4.1 | 4.1 |  |
| Show me | 4.1 | 4.1 |  |
| Teacher support | 4.1 | 4.1 |  |
| Assessments | 3.9 | 4.0 | Keys now show the answers in the boxes and drawings |
| Number Fluency | 4.0 | 4.0 |  |
| Site and pages | 4.0 | 4.0 |  |
| Steps | 3.8 | 4.0 | Homework steps now give a reason and a class echo |
| Tools | 3.9 | 4.0 | Scale, 100 chart and number line show the right numbers |
| Grade-level pathway | 3.7 | 3.9 | The calendar gaps are filled |
| **Whole site** | **4.0** | **4.1** |  |

Audit 1 was 3.5 and Audit 2 was 3.8.

## New faults worth fixing

### 1. Serious: the counters are missing in a Grade 5 ratio problem

Pressing Same or Harder opens “Look at the counters. Circle True or False” with no counters, so students cannot answer it. It happens on 3 problems in one lesson, Introduction to the ratio symbol: We Do 3, You Do 5 and Exit 2.

![Now and after a fix: the ratio problem without and with its counters](mockups/1-ratio-counters.webp)

### 2. Medium: some new problems leave the lesson

All 114 kinds of new problem that were opened had right answers. In about 21 of them, one of the buttons gave a different skill or level. Grade 3 Subtract two fractions opens a multiplying problem on Same. “Read the scale” opens a perimeter problem on Easier.

![Now and after a fix: the Same button in Subtract two fractions](mockups/4-same-button.webp)

### 3. Medium: six written answers run off the slide

The empty reason lines from Audit 3.0 are now filled in. On 6 of the 131 slides with a reason line, the words are too long and are cut off at the slide edge.

![Now and after a fix: a written answer cut off at the slide edge](mockups/2-answer-cut-off.webp)

| Lesson | Slide |
| --- | --- |
| Grade 2: Days and hours | 25 |
| Grade 3: Calculate with money | 23 |
| Grade 3: Compare amounts of money | 23 |
| Grade 3: Convert between pounds and pence | 22 |
| Grade 3: Estimate with money | 23 |
| Grade 4: 3D shapes | 22 |

### 4. Medium: number keys cover two buttons in the Column method

With three or more numbers to add, the number keys in Try it cover Show me and Try it. This came with the new lesson screen, because the Unit bar takes some of the tool’s height. It was seen at 1366 by 768. Two of the site’s own tests now fail for this reason.

![Now, and before the new lesson screen: number keys in the Column method](mockups/3-number-keys.webp)

## What got better

- **Old serious faults:** more than 25 of the wrong tool pictures, steps and answers were opened again, and all are right now. The class tracker files and the Downloads are right too.
- **Homework steps:** all 21,713 now have a reason and a class echo. About 10 area reasons do not fit the shape, such as “we count rows of squares” for a triangle.
- **New numbers:** 4,103 more problems have Easier, Same and Harder. That makes 14,017.
- **Column method and Area model:** eight were played to the end and all were right, from the ones up.
- **Lesson samples:** 27 lessons from every grade were looked through, and no wrong answer was found.

## Smaller things still there

- Help and Feedback still cover row buttons on a 1366 screen, and the first lesson is still below the fold on a grade page.
- Red rings still go around some numbers the question already gives.
- Searching “homework” or “exit ticket” finds nothing.
- In Both, the Start the lesson window runs off the right edge at 1366.
- In the Kindergarten equal groups lesson, most Advanced Practice questions have words but no picture.
- In Grade 3 Comparison, sum and difference, the Advanced Practice tables are very small.
- In Grade 5 Multi-step problems, the words “A pitcher has 2 1/4 L” overlap on the Extra Practice page.
- The first press of Easier, Same or Harder can take about 5 seconds.

## Whole-site checks

| Check | Result |
| --- | --- |
| Fits 45 minutes | Yes in the lessons seen: the lesson clock shows 39 to 46 minutes |
| Its own tests | The publish checks pass. 15 other tests were run to the end: 13 pass and 2 fail (fault 4) |
| Fits Qatar | Yes: riyals and dirhams, local names, metric units. A few lessons still use dollars, feet and inches |
| Fast and steady | Yes, except the first press of Easier, Same or Harder |
| Fast finishers | Yes: Extra Practice and Advanced Practice in the lessons seen |

## How far to trust this

- This audit checked what changed, plus a sample. Audit 3.0 read far more lessons.
- One reader scored it, and saw the old scores first. That makes small moves like 4.0 to 4.1 less certain.
- Not checked: every kind of new problem (114 of 340 were opened), sound, real phones and tablets, and three long tests that did not finish.
- The version checked was live on the main address on 30 December 2026.
