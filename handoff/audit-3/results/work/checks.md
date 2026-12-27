# The checks, the About page and the packed site (F122, F126, PR 502, 511, 527, 578, 516, 508)

Audited version: 6b2c26af. No browser was used. Faults were planted only in a scratch copy, which is now deleted.

## The six changes

| PR | Promised | Result | What I did | Fault | Severity |
|---|---|---|---|---|---|
| 502 | A check that every copy of a problem matches its slide | Works with a fault | Ran it on the clean version: 0 differ, 24,602 problems in 1,090 lessons and 10,682 test questions, about 30 seconds. Then planted 272 faults of 34 kinds (table below). | It found 73 of 272. It finds a changed slide question or answer line and swapped slides or Steps every time. It misses most single wrong numbers on a sheet, in Steps, in the Guide, in tools and in test help. "0 differ" means "no copy is about another problem". It does not mean "every number is right". | Medium |
| 511 | It also finds copies that change places, and PDFs not printed again | Works with a fault | Swapped Steps, keys and slide answers, 8 of each. Ran `--pdf` with 32 changed sheet pages whose PDFs were not printed again. | Swaps: Steps 8 of 8, slides 8 of 8, printed keys 5 of 8. PDFs: 12 of 32 out-of-date PDFs found. The publish runs do not use `--pdf`, so an old PDF never stops a publish. | Medium |
| 578 | A copy that differs stops both publish runs | Works | Read both workflow files. Ran `--check` on a lesson with a caught fault: exit 1. Ran it on 176 lessons with only missed faults: exit 0. The step has no "continue on error" and comes before the deploy in both files, so exit 1 stops both hosts. | It only stops what the check catches. A missed fault is published on both hosts. | None of its own |
| 527 | 19 test screenshots off the site, 14 packed files made new | Works | Looked for 8805 in the published copy: no folder, no file, no page that links to it. All 19 are still in the repo. Unpacked all 1,417 packed data files and compared 11,291 parts with the repo: 0 differ. | None. The GitHub Pages run does not run `publish.py --check`, so out-of-date packed files stop only the Cloudflare run. | Small |
| 516 | About page counts are right | Works with a fault | Counted all four (below). | It says 247 fluency skills. The site has 249. Two Grade 1 skills came in at about the same time, in another change. | Small |
| 508 | Lesson slides are packed and every lesson still opens | Works | Ran the page's own decoder on every packed page and compared with the repo. | None found. Speed, and opening in a real browser, are not checked here. | None |

## F122: does the check find a planted fault?

34 kinds, 8 lessons or tests for each kind, one fault in each, 272 in all. Lessons were picked at random. All went in together, then the check ran once.
Caught every time: 4 kinds. Caught sometimes: 12 kinds. Never caught: 18 kinds.

"Stops a publish" is the exit code of the copy check, which is what the workflows use.

| No. | Planted fault | Caught | Stops a publish | A missed example |
|---|---|---|---|---|
| 01 | slide: number in the words | 8 of 8 | yes | none |
| 02 | slide: number on the answer line | 8 of 8 | yes | none |
| 03 | slide: number in an answer box | 2 of 8 | yes, when caught | g3-number-lines-with-mixed-numbers ido-0: 5 became 8 |
| 04 | slide: number in the picture | 0 of 8 | no | k-measure-length-in-centimetres wedo-2: 0 became 3 |
| 05 | sheet: number in the words | 1 of 8 | yes, when caught | g3-divide-by-10 ido-0: 220 became 233 |
| 06 | Extra Practice page: number in the words | 4 of 8 | yes, when caught | g4-add-and-subtract-decimals-across-1 youdo-8: 1 became 14 |
| 07 | sheet: number in the picture | 0 of 8 | no | k-find-a-part ido-0: 1 became 4 |
| 08 | printed key (sheet): answer number | 5 of 8 | yes, when caught | g3-compare-and-order-mixed-numbers wedo-1: 6 became 9 |
| 09 | printed key (Extra Practice): answer number | 3 of 8 | yes, when caught | g3-divide-by-100 youdo-7: 900 became 913 |
| 10 | Steps: the answer line only | 1 of 8 | yes, when caught | g5-fractions-to-percentages exit-1: 20 became 33 |
| 11 | Steps: answer wrong everywhere | 5 of 8 | yes, when caught | g2-hundreds youdo-1: 15 became 18 |
| 12 | Steps: number in a middle step | 0 of 8 | no | k-equal-parts exit-0: 2 became 5 |
| 13 | Steps: number in a step picture | 0 of 8 | no | g2-units-of-time exit-0: 1 became 4 |
| 14 | Guide note: last number of How to do it | 0 of 8 | no | g5-volume-of-composite-solids youdo-4: 3 became 6 |
| 15 | Guide note: Class echo number | 0 of 8 | no | k-subtraction-counting-back wedo-0: 5 became 8 |
| 16 | Best tool: a number of the tool | 0 of 8 | no | g3-factor-pairs youdo-2: 0 became 3 |
| 17 | Guide slide notes (guide3): the right answer to look for | 0 of 8 | no | g5-multiplication-as-scaling: 1 became 4 |
| 18 | two answers swapped: Steps of two problems | 8 of 8 | yes | none |
| 19 | two answers swapped: printed key | 5 of 8 | yes, when caught | g2-solve-one-step-word-problems-using-bar-models: youdo-0 and youdo-3 |
| 20 | two answers swapped: slides | 8 of 8 | yes | none |
| 21 | slide: a wrong word in the question | 1 of 8 | yes, when caught | g2-sharing-and-grouping youdo-6: left became right |
| 22 | sheet: a wrong word in the question | 0 of 8 | no | k-add-ones-using-number-bonds youdo-1: ones became tens |
| 23 | Steps: a wrong word | 0 of 8 | no | g1-add-across-a-10 youdo-10: more became fewer |
| 24 | Mastery: a wrong answer | 0 of 8 | no | k-find-and-make-number-bonds-to-20: 1 became 4 |
| 25 | homework: a wrong answer | 0 of 8 | no | g1-word-problems-join-and-take-away: 4 became 7 |
| 26 | warm-up paper: a wrong answer | 0 of 8 | no | pk-identify-and-name-shapes-with-4-sides: 4 became 7 |
| 27 | group page (group.html): a number | 0 of 8 | no | pk-conceptual-subitising-to-5: 5 became 8 |
| 28 | Reteach (exit corrections): the right answer | 0 of 8 | no | g3-partition-numbers-to-1000: 6 became 9 |
| 29 | Reteach (exit corrections): two picks swapped | 0 of 8 | no | g3-polygons: hexagon and regular |
| 30 | slide: the whole answer changed on slide, sheet key and boxes together (a wrong key everywhere but Steps) | 5 of 8 | yes, when caught | g3-plot-coordinates youdo-10: 1 became 4 |
| 31 | test help: the answer of its steps | 0 of 8 | no | quiz-k-standard quiz-k-standard-w07-2: 0 became 3 |
| 32 | test help: points at another problem | 7 of 8 | yes, when caught | quiz-path-statistics-data-g3 quiz-path-statistics-data-g3-w01-4: youdo-5 became youdo-0 |
| 33 | test help: number in its question | 2 of 8 | yes, when caught | quiz-path-measurement-g4 quiz-path-measurement-g4-w04-2: 6 became 9 |
| 34 | test help: number in a middle step | 0 of 8 | no | rung-geometry-g1 RUNG_geometry_G1-rung-post-9: 1 became 4 |
Fair limits of this test:
- The script chose the numbers and words. A few plants are small or odd (for example a "0" on a picture, or "left" for "right" where it means "correct"). Most are plain wrong facts.
- Kind 29 changes the pick that a teacher reads. It was counted by lesson.
- Kinds 14 to 16 change the page, so the run prints a line such as "185 problems are new or changed". That line is only a notice. It does not stop anything.

### Clear examples that would go live
- Sheet: "Divide **233** by 10" with the key "220 ÷ 10 = 22" (the slide says 220).
- Sheet: "Complete the table for **21** people" with the key for 8 people.
- Printed key: "3. **5**." where the slide says "3. 2.".
- Printed key: "b) 90 + **6**" where the slide says "b) 90 + 3".
- Steps: "Double 3 is **9**." Steps: "8 + 2 = **13**".
- Test help: "312 × **36** = 7,176" for the question 312 × 23.

### Why they are missed
1. A sheet passes when 60 in 100 of the slide's numbers are there, or when only 1 number is different (`same_problem` in copy_rules.py).
2. A key passes when the right numbers are anywhere in the key or in the question's own words. A wrong number beside them is not looked at (`reaches`).
3. Steps pass when the right number is said once, anywhere. The answer line alone is not compared.
4. A Guide note passes when it shares one number with the slide.

### Two more checks beside it
- Tool check: it noticed that the lesson had changed for all 8 changed tools, and for changed Steps, Mastery and homework. It then plays the Best tools only. By its own notes it takes a bad tool off, and it never stops a publish. I did not run it, because it needs a browser. It does not compare a Mastery or homework answer with anything.
- Answer slide check: it is a separate run that only reports. It never stops a publish. It says that 815 of 1,090 lessons changed since they were last marked as read. Each run stops after 12 minutes, and the full reading takes about 4 hours by its own note, so one push cannot read a waiting list that long. I did not test whether it finds a planted fault, because it needs a browser.

## Kinds of copies that no check covers before a publish
- Mastery: questions, answers and steps.
- Homework and warm-up papers: questions, answers and steps (core and support).
- Reteach pages (exit corrections): the right answer, the wrong answers and which reteach goes with which.
- Guide slide notes (guide3): what to say, what to ask and the right answer to look for.
- The group page of a lesson, and the lesson's answer cards (the check never opens either file).
- Numbers inside pictures: on the slide, on the sheet and in Steps pictures.
- Middle steps in Steps and in test help, and the Class echo line.
- Numbers in a tool. Only the tool check looks, and only at how the tool ends.
- A question's words, when the numbers stay the same.
- PDFs: `--pdf` is there but no publish run uses it.
- Test papers and printed test keys against each other. The copy check reads the test question and its help only.
- Not looked for in the check, so also not covered: challenge pages, family cards, word cards, Number Fluency answers.

## Is the live version itself wrong anywhere?
I also ran a stricter comparison on the clean version: numbers that stand only on the slide and only on the copy, for sheets, keys and Steps answers. It listed 71 of 24,602 problems. I read 55 of them. All 55 are right, only worded another way.
One Steps line is loose. g1-describe-movement, You Do 10: the slide says "2 squares left, 2 right, 2 up, 2 down" and the Steps answer says "4 dots: 1 left, 1 right, 1 up, 1 down". It means one dot on each side. Small.
The other 16 rows were not read (all Steps answers). My comparison also cannot see a wrong number inside a picture.

## F126: does a difference stop a publish?
Yes, for every difference that the check finds. Both workflows run the check before the deploy step and pass its exit code on. A planted fault that it missed gave exit 0. That was so for 18 of the 34 kinds every time.

## About page counts

| It says | I counted | Right? |
|---|---|---|
| 952 lessons | 952 lesson folders (and 138 mixed review days, not counted there) | Yes |
| 1,904 student sheets, each with a key | 952 sheet.pdf and 952 extra.pdf; all 1,904 pages hold a key | Yes |
| 1,500+ quizzes and assessments | 1,675 student test PDFs (and 1,657 keys) | Yes |
| 247 daily fluency skills | 249 in the fluency list: PK 29, K 25, G1 37, G2 38, G3 32, G4 47, G5 41 | No, 2 short |

The two extra ones are in Grade 1: "6 and 7; 8 and 9" and "Addition and subtraction within 10". It was 247 in the version where the About page was changed.

## Packed site

| Looked at | Result |
|---|---|
| Lesson pages packed | 1,090 of 1,090 (952 lessons and 138 mixed review days) |
| Lesson data the same as the repo after unpacking | 1,090 of 1,090 |
| Slides the same as the repo after unpacking | 1,090 of 1,090, 25,515 slides |
| Mastery files packed and the same | 952 of 952 |
| Packed data files | 1,417 files, 11,291 parts, 0 differ |
| Size | 831 MB (831,056,641 bytes) of the 1 GB limit, 169 MB free. PR 508 said 793 MB, so it grew 38 MB in a day of work |
| Files | 16,808 of the 19,000 limit, 2,192 free |
| Largest file | 13.6 MB, under the 25 MB limit |

## Not checked
- Nothing was opened in a browser. "Opens" here means that the page's own decoder gives back the same data and slides.
- Slow internet and loading time.
- The tool check and the answer slide check with planted faults.
- The real runs on GitHub. I read the workflow files and ran the same commands.

## Recommendation, most useful first
1. Compare the numbers one by one: a sheet, key or Steps answer that has a number the slide does not have, while a slide number is missing, goes on the list. My quick version of this listed only 71 rows in the whole site, so the reading is small.
2. Check each Mastery, homework and warm-up answer by working out the sum.
3. Use `--pdf` in the publish run. It took about 1 minute.
4. Change 247 to 249, or let the page count by itself.
