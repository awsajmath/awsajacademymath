# Number Fluency, Phase 1 (job M2), 18 Dec 2026

Spec: /mnt/project-files/m-jobs/fast-facts/NUMBER_FLUENCY.md. Pictures: /mnt/project-files/number-fluency/built/.

Built (branch claude/project-thread-set5ph):
- lessons/player/numfluency.js: header button (before Resources), panel (This lesson's mix, Pick skills, Settings, Print), whole class round, one student, recording paper. Loaded by nav.js. The panel lives in a shadow root so the player's .row/.bar/.card rules cannot leak in.
- lessons/player/fluency/<grade>.json + index.json: made by lessons/_kit/build_number_fluency.py from lessons/papers/fluency/<grade>.json (the paper ladders). Re-run it when the ladders change.
- lessons/_kit/check_number_fluency.py: works out every fact again (2,536 facts, 0 wrong).
- No student or class data: only settings in localStorage awsajNF:set; picks in sessionStorage per lesson.

Not in Phase 1: new skills beyond the ladders (time, money, measures), the 22 print page types, the pathway card.

## Part 2: practice sheets (18 Dec)
- lessons/player/nfprint.js (window.AwsajNFPrint), loaded by numfluency.js when Print > Practice sheets opens.
- Page types: across (one skill; mixed review when several picks), stacked, runs, sections, division three ways, picture facts. Options: 20/30/40/fill the page, timer (sprint strip), answer key page, twin sets, set code NF-#### (same picks + page + code = same problems).
- Long facts take 2+ columns (pack() keeps numbers in reading order); full pages share space by fr rows.
- Paper shows levels only; skill picks show the skill pill, no level pill.
- Checks: node lessons/_kit/check_nfprint.js (pictures, stacked, division, numbering, no grade on paper). Fit sweep: every grade x level x page x options, no cell spills (script was /tmp/nf2/sweep.js, scratch).
- Pictures: /mnt/project-files/number-fluency/print-built/.
- Not built (catalog, later): homework half page, ladder 20, eight-up, four-box cards/work, chains, step practice, level map, progress chart (no student data), answer-only templates beyond the recording paper.

## Change a round while it runs (23 Dec, Tim)
- A tap on the page (Pointer), the seconds, the time bar or the "7 seconds" words pauses and opens the settings (adjHTML): seconds, Easier / Harder, problems. New seconds give the problem its whole new time.
- Easier / Harder (lvStep, stepPick) also stand beside the seconds while the round runs. A level goes one step on the ladder and over to the next grade at its end; one skill goes to its neighbor in the same strand. Problems already done keep their marks.
- Each problem and each big answer card has its own pen page (penKey). After a round the answers open one by one on the big screen (SET.reveal 'big'; SET.oneBy moves old saved settings once).
- Test: node lessons/_kit/handoff/team/tests/nf_midround_test.js PORT

## The top bar over Number Fluency (Tim, 23 Dec)
- Resources, Print, How this works and More opened UNDER the Number Fluency screen (z-index 70 to 9700 under 9750). While it is
  open `<html>` has the class `nf-over`, which raises them above the panel and its pens; a running round pauses.
- In More, a lesson button (Guide, Tools, Highlight...) brings the lesson to the front first (`ANYWHERE` lists the ones that stay).
- A new top-bar panel must be added to that CSS rule and to `TOPS`. Test: `nf_topbar_test.js`.

## Print for this drill (Tim, 23 Dec: choice B)
- Run a drill shows the sheets at the right at every step (`shHTML`, `shList`, `shDoc` in numfluency.js): the drill's answer sheet,
  its own page when the facts have one, Mixed, By section, Single skill. Paused in a round: "Sheets" on the settings bar.
- Packet 1, 2, 3, 4, 5 or 10 days (`SET.pdays`): a page a day (5 = Monday to Friday), keys at the end; Single skill goes day by day.
- `opt.fresh` (nfprint.js twinRows): later sets no longer print a fact twice side by side. The sheet code carries it, so codes
  printed before still rebuild the same sheet. Test: `nf_drillsheets_test.js`.

## 23 Dec: Practice a skill, and what / why / when (Tim)
- "Pick skills" is now **Practice a skill**: print it (four sheets, packets of 1 to 10 days, Eight-up, Ladder of 20, Number of the Day, All styles) or run it as a drill (opens at Ready).
- Every drill and every style of paper has a round **?**: what it is, why use it, when to use it. The words are in `GUIDE` in `numfluency.js`. A new paper type needs a line there (`nf_drillsheets_test.js` checks it).
- Sheets printed beside a drill are kept in My sheets, Recently printed.

## One screen, and big answer boxes (28 Dec: design A, box size 1)
- Practice a skill is the one place to choose, see, print and run: `pickView` (the list) and `seeView` (the page and the right side).
  The tabs Run a drill and Print > Practice sheets are gone; `open('run')` and `open('print')` with `psub: 'sheets'` still lead there.
  "Time and how many" opens the old step by step screen. Print is now Other papers (recording paper, Number of the Day, written methods, My sheets).
- A page that does not work for the chosen skill is not shown, and "Why not the others?" gives the reason. Never gray one out.
- Runs, Timed sprint, Four-box work page and Step practice are not offered for new sheets. Their old codes still print.
- `lessons/player/nfbig.js` draws the big pages. The size for each grade is one table at its top (`F`, times 6.3 x 9.6 mm; `MAX`, problems on a page).
  The size follows the grade of the SKILL, never the open lesson; several grades on one page use the youngest.
- The sheet code has one more bit (big), so a sheet printed before is made again just as it was.
- Tests: `node lessons/_kit/check_nfbig.js` (every level and skill, layout and keys), `nf_drillsheets_test.js`, `nf_groups_test.js`, `nf_oldcodes_test.js`.
- Not changed: the online student version (`lessons/student/fluency.js`).

## The lists in Practice a skill: big number tiles (28 Dec, option 3)
- Every ladder, strand and grade that opens and closes (`fold` in numfluency.js) has a color tile with a big number or sign, a thick ink outline
  and a hard shadow. The open list has a black bar; a checked skill is gold. Grade colors are `GCOL`; a strand's color and sign are `BCOL` and `BSIGN`.
- For strands, and for every list on screens up to 1400 px wide, the "checked" chip sits under the name, so the name is never squeezed.
- The Dark rules come from `lessons/_kit/build_looks.py`: change them there and run it, never by hand in `looks.css`. Test: `nf_lists_test.js`.

## Class goal with thumbs, a chime and confetti (Ana, 30 Dec)
- Settings, "Class goal and confetti": off by default. On: 7, 8, 9 or 10 of 10 (the same share for 15 or 20 problems). Only for the whole class, one at a time (on paper) and Say it, around the class.
- On paper: after each answer the class shows thumbs and the teacher taps Most got it or Not yet, on the big card or in the bar under the boxes. In Say it, Right and Wrong do the same work.
- Thumbs up: a chime and a little confetti. The end: "We met our goal!" with more confetti and a tune, or "6 of 10 today" and the facts to practice. Nothing is kept after the round. The old count of hands and the fixed "Goal: 90%" are gone; Move up to the next level still shows at 90%.
- Test: node lessons/_kit/handoff/team/tests/nf_goal_test.js PORT
