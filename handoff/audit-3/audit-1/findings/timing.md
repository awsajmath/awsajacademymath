# Whole-site check: does a lesson fit the period?

Version audited: main 5fffb4e9a (PR 408), 25 December 2026. Data: data/02-04/timing.json and sitemin.json (minutes for every lesson).

## The short answer

**The period is 45 minutes.** the owner already wrote it on 5 December: "The whole station rotation fits about 45 minutes (3 groups x 15 minutes, or 2 groups x about 22 minutes)" (handoff/SPED_ELL_DECISIONS.md).

**A full lesson does not fit in Grades 1 to 5.** By the site's own minutes, 333 of 946 lessons fit 45 minutes with no time to move. When 3 minutes are added for moving, 136 fit, and 80 of those are Pre-K. **The Short lesson does fit**, but it is hidden in the Lesson menu.

## 1. What was checked

- **In full, by script:** all 946 lessons. Each part was counted with the minutes the site itself uses for a Short lesson. Extra Practice, Mastery Practice, homework and moving were left out.
- **A second estimate** gave harder problems more time. It gave means 2 to 3 minutes lower, with the same pattern.
- **Not checked:** real classes. Nobody has timed a lesson. The class observation sheet should do this when school is back.

## 2. Minutes

**Each part, using the site's own minutes**

| Part | Minutes | Note |
|---|---|---|
| Warm-up | 8 | about 6 problems |
| Check | 6 | |
| Let's learn | 2 | |
| I Do (2 or 3 slides) | 4 to 8 | |
| We Do (4 or 5 slides) | 11 | |
| You Do (1 to 5 slides) | 4 to 16 | the part that changes most |
| Exit ticket | 3 | |
| Moving between groups | 1 to 2 each time | 2 or 3 moves |

Warm-up and Check take 14 minutes. That is about a third of the period before anything new is taught.

**The full lesson, by grade**

| Grade | Mean minutes | Fit 45 | Fit 42 (3 minutes to move) | Over 50 | Teaching part only (Learn to Exit) |
|---|---|---|---|---|---|
| Pre-K | 41.5 | 109 of 110 | 80 | 0 | 27.5 |
| K | 45.3 | 69 of 120 | 34 | 17 | 31.3 |
| 1 | 47.4 | 49 of 129 | 4 | 26 | 33.4 |
| 2 | 47.7 | 46 of 149 | 8 | 40 | 33.7 |
| 3 | 49.8 | 19 of 146 | 2 | 61 | 35.8 |
| 4 | 51.1 | 22 of 152 | 4 | 86 | 37.1 |
| 5 | 50.8 | 19 of 140 | 4 | 74 | 36.8 |

**With groups, 45 minutes**

| Set-up | Time with the teacher for each group | Full lesson (31 to 37 minutes of teaching) | Short lesson (9 slides) |
|---|---|---|---|
| 1 group | 36 minutes | Fits only if the Warm-up and Check are cut to about 5 minutes | Fits easily |
| 2 groups | 18 to 20 | Does not fit | Fits |
| 3 groups | 12 to 15 | Does not fit | Fits at 15 minutes, tight at 12 |
| 4 groups | 9 | Does not fit | Does not fit |

**Longest lessons** (second estimate): g4-round-to-1-decimal-place 66 minutes, g5-consolidation-of-arithmetic 65, g4-add-whole-numbers-with-more-than-four-digits 62, g5-long-division-with-remainders 59, g5-introduction-to-long-division 59.

## 3. Score

| Area | Score | Reason | What makes it a 5 |
|---|---|---|---|
| Lesson timing | 2 | The Short lesson fits and is well chosen. But the default lesson is too long in 613 of 946 lessons, the site does not say so, and the Short lesson is hard to find. | The lesson opens on a plan that fits 45 minutes, with minutes shown on each part. |

## 4. Findings

| ID | What is wrong | Where | Count | Severity | Second look |
|---|---|---|---|---|---|
| T-01 | The full lesson is longer than the period, and nothing tells the teacher which slides to skip. | Every grade from K up | 613 of 946 over 45 minutes; 810 over 42 | Serious | No. It is an estimate, so time real classes first |
| T-02 | The Short lesson is only in the Lesson menu. A new teacher will not find it. | Lesson player | All lessons | Medium | No. Seen in the code |
| T-03 | Warm-up and Check take 14 minutes together. | All lessons | 946 | Medium | |
| T-04 | Two places give different plans. The "Lesson flow" on the grade page says 3 groups of 12 minutes. The Short lesson says 3 groups of 15. | Grade page and Short lesson | 2 plans | Medium | |
| T-05 | The 4 group plan gives 9 minutes a group. Neither lesson fits it. the owner's own advice is 1 to 3 groups. | Lesson flow | 1 plan | Small | |
| T-06 | Long written methods need more than one day. Long division and adding large numbers take about an hour. | Grade 4 and 5 | 86 G4 and 74 G5 lessons over 50 minutes | Medium | |

## 5. What to cut

Cut in this order. The first two cuts make almost every lesson fit for one group.

1. **Warm-up and Check become one 6 minute start.** 3 fact problems and 2 questions on what today needs. Saves 8 minutes. the owner already chose to join them on 4 December.
2. **We Do 4 and 5 become "if they need it".** Saves about 4 minutes.
3. **You Do 3, 4 and 5 move to stations** or Extra Practice. Saves 3 to 9 minutes.
4. **Never cut:** I Do 1, We Do 1 to 3, You Do 1 and the Exit ticket.

## 6. Recommendations

| ID | Change | Who it helps | Impact | Size | Depends on | What could go wrong | Group |
|---|---|---|---|---|---|---|---|
| RT-1 | Put a clear "45 minutes" button beside "Slides" that opens the Short lesson. | New teachers, mixed classes | High | Small | A mockup first | One more button on a busy row; it could replace a less used one | 2 Quick wins |
| RT-2 | Make one plan for groups: 1, 2 or 3 groups, with the same minutes on the grade page and in the lesson. Remove the 4 group plan. | All teachers | Medium | Small | the owner's yes | A class with 4 groups needs advice | 2 Quick wins |
| RT-3 | Join Warm-up and Check into one 6 minute start. | All | High | Medium | A mockup, and new warm-up slides for every lesson | Less review; the daily fluency round covers facts | 3 Bigger improvements |
| RT-4 | **LARGE. A lesson that opens on a 45 minute plan.** Details below. | All teachers, most of all new ones and mixed classes | High | Large | RT-2 | See below | 3 Bigger improvements |
| RT-5 | Mark the longest 40 or so lessons as "2 days" with a clear stop point. | Grades 4 and 5 | Medium | Medium | Room in the calendar (Part 2, repeat weeks) | The calendar moves | 3 Bigger improvements |

**RT-4 in detail**

*Why a smaller fix is not enough.* A button (RT-1) helps a teacher who knows to press it. Most will press "Slides" and run out of time, so students miss the You Do and the Exit ticket. Those are the two parts that show if they learned.

*What it is.* The lesson opens on the slides that fit the class set-up (1, 2 or 3 groups). Each part shows its minutes. The other slides stay in the lesson under "More if you have time". Nothing is deleted.

*Smaller first version.* RT-1 and RT-2.

*Build steps, in order, with rough usage.* 1. Mockups of the opening screen, two choices. 2. Time 6 to 8 real lessons with the observation sheet. 3. Use the present Short lesson code as the default view, with the class set-up from "Your groups today". 4. Check the slide choice on every lesson: the exit skill must be taught in the slides that stay (see 04-05). About 1.5 million tokens in total, mostly for step 4.

*How we would know it worked.* In class visits, most lessons reach the Exit ticket inside the period.

*Effect on limits.* Almost none. It is code and a short list for each lesson, under 1 MB.

*What could go wrong.* Teachers may think slides are gone. Show the full count: "9 of 24 slides. Show all."

## 7. Worth rethinking

- **5 to 6 warm-up problems every day, plus a Check, plus a fluency round.** Together they can take 20 of 45 minutes. All three are good. Choose two each day.

## 8. Good before and after picture

The start of a lesson: today it opens on 24 or more slides with no minutes. After, it opens on "45 minutes, 2 groups, 9 slides", with the minutes for each part.
