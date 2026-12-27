# Second look, part 1 (independent check)

Method: pages opened with Playwright at localhost:8123, clock set (Asia/Qatar), 1366 x 768. State file used: `/tmp/a3/L/st.json` (it was not at `/tmp/a3/st.json`). The saved groups start on Mon 11 Jan, so in a throwaway browser I set the start date to 10 Jan (week 16) or 6 Sep (other weeks). "Kept to the calendar" = earlier lessons marked Taught on their calendar day. No site file was changed. Pictures: `handoff/audit-3/audit-2/shots/second/`.

## 1. Calendar against My Teaching

"Calendar" = grade page unit lists (weeks 16 to 19); for Nov and Dec only `home/calendar.js`. D = domain test, S = strand test (both required).

### Week 16, 10 to 14 Jan: do not agree
| Day | Tigers calendar | Tigers My Teaching | Falcons calendar | Falcons My Teaching |
|---|---|---|---|---|
| Sun 10 | D Base Ten, no lesson | **Denominators** + D | D Base Ten, no lesson | **Denominators** + D |
| Mon 11 | nothing | **Numerators** | **S Fractions**, no lesson | **Numerators** + S |
| Tue 12 | **S Fractions**, no lesson | **The whole** + S | unit pre-test (suggested) | **The whole** |
| Wed 13 | unit pre-test (suggested) | **Number line** | Denominators (first lesson) | **Compare unit fractions** |
| Thu 14 | Denominators (first lesson) | **Compare unit fractions** | Numerators | **Number line** |

"Today", opened each day and pressing Taught, showed the same lessons as "This week". My Teaching does not show the unit pre-test.

### Week 19, 31 Jan to 4 Feb (domain test), kept to the calendar: tests agree
| Day | Tigers calendar | Tigers My Teaching | Falcons calendar | Falcons My Teaching |
|---|---|---|---|---|
| Sun 31 | unit test | unit test | Equivalent families | Equivalent families |
| Mon 1 | Improper fractions (repeat, under More lessons) | catch-up | unit test | unit test |
| Tue 2 | D | D | nothing | catch-up |
| Wed 3 | nothing | strand test again (suggested) | nothing | catch-up |
| Thu 4 | nothing | quiz, skipped | D | D + quiz, skipped |

A group with no lessons marked, opened on 1 Feb, gets lesson 2 on the domain test day (Tue 2 Feb).

### Week 18, 24 to 28 Jan (no test), kept to the calendar
- Tigers: 5 of 5 days agree.
- Falcons calendar: lessons Sun, Tue, Thu. My Teaching: the next four lessons Sun, Mon, Tue, Wed; none Thu.
- Carrying on from week 16 as My Teaching shows: Tigers finish Fractions Thu 21 Jan (calendar 28 Jan), Falcons Wed 20 Jan (calendar 31 Jan).

### Same fault in two more strand test weeks (My Teaching against calendar.js)
- Tigers, S Operations and Algebra Tue 15 Dec: Patterns on the multiplication table shown Mon 14 (calendar Thu 17).
- Falcons, S Operations and Algebra Tue 24 Nov: Properties of multiplication shown Sun 22 (calendar Thu 26).

### Why
`home/teaching.js` `weekBlocks` (line 471) puts the next unmarked lesson on every school day from today. The only days it skips come from `testDay` (line 469), which starts with `!!v.iv`, so only Intervention groups are covered, and only for their two end tests. The lesson's own calendar date is not used to place it. The row under the tile still says "On the calendar: Thu 14 Jan".

## 2. Grade 3 Standard, end of Fractions
| Where | Fractions ends | Domain test | Next strand test (Measurement) |
|---|---|---|---|
| Home set-up, step 2 | Thu 4 Feb | Tue 2 Feb, called "the last school day" of Fractions | "From Sun 7 Feb" (domain start; test "comes in step 3") |
| My Teaching > My groups window | no dates | no dates | no dates |
| My Teaching, group band | "This domain ends Thu 4 Feb" | Tue 2 Feb | Sun 7 Feb |
| Grade page | 2 Feb (card: 14 Jan to 2 Feb) | Tue 2 Feb | Sun 7 Feb |

Also seen: on 10 Jan with Base Ten chosen, the grade page says "Domain assessment today ... then the new strand assessment, Tue 6 Oct", a past date.

## 3. Help > Set up my groups (Home, groups saved)
| Step | Card says | Lit | Opens |
|---|---|---|---|
| 1 of 2 | Press here. It takes 4 short steps. | Get this week ready | the Get this week ready print window |
| 2 of 2 | Type your name and tap your grade. | nothing | card sits over the print window; Done leaves that window open |

Cause: `home/help-words.js` line 203 looks for `[data-act=setup2]`, then `[data-act=mygroups]`, then any `#hm2Row button`. With groups saved the first two were not on Home, so the first button in the row is lit. The right button, "Change my groups", is inside "Open Your groups".

## Pictures
- Week 16: `mt-follow-Tigers-2027-01-10.png` to `-14.png`, `mt-follow-Falcons-2027-01-10.png` to `-14.png` (some days only)
- Other weeks: `mt-calendar-<group>-<date>.png` (a "new domain" pop-up covers part of these)
- Grade page: `grade-Standard-2-G3.NF.1.png`, `grade-Essential-2-G3.NF.1.png`, `grade-Standard-baseten-exam.png`, `grade-banner-<date>.png`
- Dates: `setup-Where.png`, `mt-mygroups.png`, `mt-toend-2027-01-11.png`
- Help: `help-0-menu.png`, `help-1.png`, `help-2.png`, `help-3.png`
