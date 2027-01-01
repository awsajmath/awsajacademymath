# Audit 4.0, final: the rules every thread shares
Audit only. Change nothing on the site, in the repository, on Drive or in the owner's browser. Send no real Feedback note. List and rank faults; fixing waits for the owner's yes.

**Everyone audits main at commit `efe61ae452b120467abc33ad0775c12f0cbea695`** (pull request 661 merged). Do not move to a newer one. The live site should be the same; say so if it is not.

## Who does what (folder under /mnt/project-files/audit-4-final/)
lessons-pk4-g2 · lessons-g3-g5 · intervention · player-tools · papers · assessments-fluency · site-drive · help-feedback (Help and Feedback everywhere; not the site pages thread) · pd and monday (the lead). Write only in your own folder.

## Do first: anything that breaks Sunday 3 or Monday 4 January
Sunday is the PD, Monday is the first school day. If a fault would stop a teacher on either day, message the lead at once, with the place, the evidence and how sure you are. Look at week 15 (Mon 4 to Thu 7 January) of your area before the rest.

## Standards
On the branch `claude/audit-3-0`, folder `handoff/audit-3/` (`git fetch origin claude/audit-3-0 --depth=1`, then `git show FETCH_HEAD:handoff/audit-3/<file>`):
- `decisions.md`: what the owner decided. Never a fault.
- `READER_BRIEF.md`: how to read a lesson. `audit-1/README.md`: scale and areas. `briefs/`: Steps, tools, features.
- `tools/`: setup.sh, rv3.js (contact sheets), one.js (one slide large), steps_f3.js, tools_all.js.
- `/mnt/project-files/audit-3/ADDENDUM.md`: later decisions, features and traps.

**Decided since then, not faults**
- Time problems go hours first, then minutes. All other adding and subtracting starts with the smallest place; a place that breaks this IS a fault.
- Column method and area model tools are offered on every multiply or divide problem (column also on add and subtract). 4 or 5 tools on a problem is fine.
- Review days with dates fill the empty last weeks. Week 15 is Mon 4 to Thu 7 January.
- Real groups are made only after the strand assessment. In the PD, practice groups are deleted.
- PD: Session 1 and Session 2 with no times shown; no timings in the PD book; Pattern blocks look; the live view shows teams and the whole group, no names.
- Every topic should have Easier, Same and Harder on about 80% of its problems.

## Keep it fair: old scores stay closed
Write your own scores before you open `scores-1-and-2.md`, any old findings file, any audit report, `audit-4/scores.csv`, or the notes that name scores. After your scores are saved, open the old serious faults of your area and say for each: fixed, partly, or not fixed (look again, do not trust a note).

## Depth
Audit 3.0 read all 952 lessons on 28 December. For lessons: read whole every lesson taught in week 15 on any pacing, and every lesson whose content changed in a way a class sees since commit `49675a306`; then a random sample of about 1 in 10 of the rest, spread over every unit. Run scripts over all. Say exactly how many were read whole, sampled, checked by script only, or not checked. Never score what you did not check. Do not start helper agents: the owner has asked for threads, not for agents.

## Scores
Whole numbers 1 to 5 for: Ease of use, Visual, Teaching, Coherence, Step by step, ELL and SPED, Accuracy, Talk, Accessibility (n/a allowed). 5 ready to teach from; 4 strong, small fixes; 3 usable, the teacher works around problems; 2 weak; 1 wrong or unusable. A serious fault in more than 1 in 10 items caps the area at 3. A math error a student sees caps that item's accuracy at 2. Score what a teacher meets today, not the work done.
Score the audit's 11 parts that you own: 1 Site pages (site-drive), 2 Grade-level pathway and 4 Lesson slides (both lesson threads), 3 Intervention, 5 Steps, 6 Show me, 7 Tools (player-tools), 8 Number Fluency and 11 Assessments (assessments-fluency), 9 Teacher support (site-drive for the pages and downloads, help-feedback for Help and Feedback, each its own rows), 10 Student papers (papers). The Drive copy, the PD and Monday are scored apart, outside the 11.

## What to hand over, in your folder
1. `findings.csv` with the header `id,place,fault,should_be,severity,count,how_counted,how_seen,evidence,suggested_fix,sunday_or_monday,second_look`
   - `place`: the lesson and slide, or the address. `fault`: the exact words or what the picture shows.
   - `severity`: serious (a class sees something false, or it cannot be used), medium, small.
   - `count`: how many places in all. `evidence`: a picture in your `shots/` folder. `second_look`: yes only if you opened a serious fault again on a fresh page.
2. `scores.csv` with the header `part,area,score,reason`
3. `summary.md`, at most one page: what was checked and how, the 5 most important faults, old serious faults fixed or not, what is good, what was not checked.
Then message the lead: done, the count of serious, medium and small, and the Sunday or Monday faults.

## Traps
- Open lessons with `?layout=aplus&bar=simple&stems=auto`. Wait 4 seconds after Show answer. An animation still moving is not a fault.
- Playwright hides the first-visit tips (navigator.webdriver) and runs without normal storage rules; the service worker can serve old files (`serviceWorkers: 'block'`).
- Many old browser tests fail because the test is out of date. Open the page before you call it a fault.
- Before you say something is missing in many places, open several by hand.
- Read the project notes `tool-tests.md`, `paper-keys.md`, `drive-loading.md` and `school-calendar.md` when they touch your area.
- The repository is public: no names, emails, student data or private links in it. Write in plain short sentences.
