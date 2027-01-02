# Where we are (1 January 2027)

Read this first. It replaces the "what is next" parts of `README.md`, `LATEST-4DEC.md`, `NEXT_SESSION.md` and `NEXT_JOBS.md` in this folder; they are kept for their details. The job list is `PLAN.md`. The design and wording rules still hold: `DESIGN_RULES.md`, `STYLE_GUIDE.md` and `SPED_ELL_DECISIONS.md`.

`main` is the source of truth and is what the site shows. All site work up to pull request 663 is merged. Each pull request says what changed and how it was checked.

## Done, 26 December to 1 January (the main work)

| Work | Pull requests |
|---|---|
| Help on every area, This week on the grade page, curriculum map, search and Home changes | 489 to 491, 500, 516, 519, 566 |
| Answers stay hidden until Show answer, and pictures finish when it is pressed, in every grade | 493, 513, 539, 556, 563, 567, 573, 581, 606 |
| Show me steps for the first three Best tools of every problem; tools that did not suit a problem swapped | 492, 560, 564, 569, 582, 583, 585 to 588 |
| Reteach page after any assessment | 503, 537 |
| Intervention: one next step for each group, Catch-up lessons, the Catch-up chart | 501, 504, 509, 543, 635 |
| Mixed review weeks, January plans (weeks 15 to 38), review days with dates in weeks 36 to 38 | 522, 597, 620, 625 |
| Calendar follows the school calendar, January to June 2027 | 652, 656 |
| Sound in English and Arabic for the lesson and review day stories | 592 |
| Number Fluency: one screen to choose, print and run a skill; class goal, chime and confetti | 505, 520, 593 to 595, 598, 599, 638 |
| Show or Print on every lesson button, and the new Print screen | 604 |
| Mastery Practice is now Advanced Practice, without an exit ticket | 602 |
| Class tracker: a blank Excel file for each grade, and one for Intervention only | 607 |
| Adding and subtracting start with the smallest place. Time problems keep hours first, then minutes | 611, 615, 633 |
| Column method and Area model tools always offered; Move blocks mode; clearer arrow cards | 616, 623, 627, 634, 636, 650 |
| Paper keys: boxes filled, red answers drawn | 624, 632 |
| Fixes after Audit 3.0 and Audit 4, and publish checks that catch the same faults | 591, 600, 617 to 619, 621, 622, 626, 628, 629, 631, 637, 639, 648 |
| Easier, Same and Harder: number topics 83% to 87%, data about 80%, measurement 67%, geometry 50% of problems | 640 to 643 |
| Steps keep the whole problem in view, fraction pieces on a bar; tools in the PDF view and on MW4K sheets work as in a lesson | 603, 605, 610, 613 |
| Required and suggested assessments shaded in the domain's color; PK4 year in color | 601, 608 |
| Lesson screen: Slides, PDF and Both at the bottom left, Unit under the Guide | 644 |
| January 3 PD: slides, PD book, pair page, switch and pen; Delete my groups | 646, 647, 649, 651, 653 to 655 |
| January 3 PD: a book teachers fill in on the computer, the live view by team, Go live, and static copies | 657, 658, 660, 661 |
| Tools that make the school Drive copy | 645 |
| Final Audit 4.0: fixes before the PD and the first lessons, then answer keys, lesson faults and Where we are | 662, 663 |

## Still open

- **Final Audit 4.0:** step 4 is done but for: the owner's design choices (smaller phone bar, Today line, 12 px text, Ruler beside the slide, larger tool words, a second I Do in Grade 3 Two-step word problems; built on branches or commits, not merged), calendar choices (AF-03, AF-06, G35-07, G35-08, G35-11, G35-14, INT-01, INT-04, INT-10 to INT-12, INT-14, PKG2-17, SD-15), standards tags (G35-13, AF-14), the decimal point size (P23), 46 small pictures on papers (P21), 206 empty boxes on keys (P19), and the Google Forms question pictures of 5 changed questions. The report: `audits/audit-4-final/report.md`.
- **School Drive copy:** sheets and keys changed by pull requests 662 and 663 may still be the older ones there. The PDFs are not kept in git, because they are about 3.5 GB and can be made again (`drive-export/REPORT.md`).
- **PLAN.md:** M2 (class charts, only if wanted) and the standing rule S18.
- **Pull requests 25 and 145** stay open on purpose. **590** holds audit notes and is not for merging.

## Audits and project files

- `audits/`: the reports, scores, faults and pictures of Audit 3.0, Audit 4, the final Audit 4.0 and the PD audit. Read its README before a new audit.
- `project-files/`: before and after pictures, lists and notes of each job.

## Good to know

- Lesson pages, papers and calendars are made by the builders in `lessons/_kit/`. Change the source and build again; do not edit a made file.
- When two branches change lesson files, the packed files in `lessons/bundles/` conflict. Take either side, run `publish.py --write`, commit, then `publish.py --check`.
- `lessons/player/regen_matches.json` is one line and cannot be joined by hand. Take either side and run `lessons/player/build_regen_matches.py`, then `publish.py --write`.
- **Do not run `python3 lessons/_kit/build_assess_help.py` without `--check` before mending its table.** The help on the site is there and right, but on 31 December the table it is built from no longer finds 707 of the 10,895 question places, because their cards were drawn again. A run would take the help off those questions. `before_publish.py` does not look at this.
- Tests are in `lessons/_kit/handoff/team/tests/`. Running them changes pictures in `lessons/_kit/handoff/team/qa/`; put those back with `git checkout -- lessons/_kit/handoff/team/qa`.
- No student data anywhere in this repository.
