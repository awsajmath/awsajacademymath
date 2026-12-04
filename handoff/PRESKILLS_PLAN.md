# Preskills and pre-unit review lessons (Tim, 4 Dec)

## How placement works (Tim's design)
1. **Placement:** every student takes every strand assessment. Each strand's result puts the student on the grade level pathway or the Intervention pathway for that strand.
2. **Each unit:** every student takes the pre-assessment for their pathway: the unit assessment (grade level) or the rung assessment (Intervention).
3. **Preskills first:** every unit pre-assessment AND every rung pre-assessment starts with a short **Preskills** section, which checks the earlier skills this unit or rung needs.
   - **2 questions per preskill**, so 4 to 8 questions: 2 to 4 preskills × 2.
   - A student needs that preskill's review lesson if they miss **either** of its 2 questions. (Ask Tim whether it should be 1 or 2 misses; start with "any miss".)
4. **Pre-unit review lessons:** each unit and each rung gets **2 to 4 review lessons, one per preskill**. A student who placed on the pathway but missed a preskill does its review lesson before the unit starts. Usually the instructional assistant teaches it in a small group, using the Group view.

## Pilot first: the Counting and Place Value strand only
Do this for every Counting and Place Value grade level unit and every rung on its Intervention pathway. Then show Tim before doing the other 6 strands.

## How to build it
- **Choose the preskills.** Use the prerequisite chains already built (streams-p12, the "prereq" data under `lessons/_kit/strands/`) and the Intervention ladder steps. Pick the 2 to 4 skills from earlier grades that the unit uses most. Name each one in plain words, like "Count to 20" or "Compare numbers to 10".
- **Preskill questions.** Take them from the existing strand question banks (`lessons/_kit/tests/strand_items.json`) and the rung assessments. Write new ones only where needed. Same format, pictures and read-aloud as the other assessment questions.
  - Each question carries `preskill: <id>` and `review_lesson: <slug>`.
  - The key prints, for example: "Missed 2 or 3: teach review lesson *Count to 20* before the unit."
  - In the Google Form, the Preskills section comes first, and its questions are scored separately (`section: "preskills"`), so the record can list each student's review lessons.
- **Review lessons.** Use the same lesson format as now (slides, sheet, Group view, supports). Each is short (15 to 20 min), aimed at one skill, and uses concrete objects, then pictures, then numbers. List them with the unit as "Before the unit: review lessons", in the unit's color and grouped under the unit. Never count them as unit lessons.
- **Re-render** the unit, rung and strand assessments the usual way, then run `paper_cutouts.py`, so every Form question keeps a correct picture.
- **Wording:** say "Preskills" and "review lesson"; "assessment", never "test"; US spelling, no em dashes.

## Check it's done right
- Each preskill question appears on paper, on the key and in its Form, with the right cut-out picture.
- Each preskill links to a review lesson that exists.
- The menus test, the lesson list test (units never overlap, every lesson appears once) and the assessment gates pass.

## Pre-assessment length (Tim, 4 Dec): short pre, full post
Most students haven't learned the unit yet, so a full pre-assessment mostly measures what we already know. So:
- **Unit and rung pre-assessments are short, about 10 minutes:**
  - the **Preskills** section (4 to 8 questions, 2 per preskill);
  - **3 core unit questions**, one per key idea of the unit. They spot students who already know the unit (for faster pacing or going deeper) and give a starting point for growth (IEP goals).
- **The full assessment is given only as the post-assessment.**
- Weekly quizzes show progress between the pre- and post-assessments.
- In the key, the 3 core questions say what to do: "3 of 3: may already know this unit; check with the post-assessment and consider faster pacing."

## Review lesson rule (Tim, 4 Dec): the teacher decides, with guidance
The pre-assessment's Preskills section guides the choice; it never forces it. For each preskill (2 questions):
- **2 right:** no review lesson needed.
- **1 wrong:** **"Weak. Best to do the review lesson."** A strong suggestion, not a requirement; the teacher decides.
- **2 wrong:** **"Do the review lesson before the unit."**
- **If most of the class misses the same preskill:** teach that review lesson to the whole class.

The key and the record show this guidance per student. In preskills_cpv.json, set `miss_rule` to `{ "1": "suggest", "2": "recommend" }`, with the teacher deciding.

## Decisions after the pilot (Tim, 4 Dec)
Pilot: branch `preskills-pilot`, report `handoff/PRESKILLS_PILOT_REPORT.md`.
1. **The very first skills (PK.CC.1, the PK rung):** the Preskills part becomes **readiness checks**, 2 to 3 pre-math items (matching, same and different, pointing to a picture), labeled RC1, RC2 with the same "For the teacher" box.
2. **PK4 prerequisite links:** add proper prerequisite links between PK4 units in the data first, then pick the PK4 preskills from them (don't hand-pick).
3. **G4.NBT.5:** build its critical-path steps, its unit assessment and its short pre-assessment.
4. **The 22 reused strand questions:** same type and picture, **new numbers**.
5. **Unit questions:** hand-pick 3 per unit covering the main ideas, easy to hard, one idea each (split any 2-part question).
6. **Assessment player view (build it):** like the lesson player. Clicking an assessment's slides or PDF opens it in the player, question by question, with the same options as lesson problems (read aloud with a quality voice only, picture option, No-writing, teacher wording, Show steps on keys).
7. **"For the teacher" unit line:** "Unit questions show what is still to learn. No action needed. 3 of 3 right: this student may already know the unit; consider faster pacing or enrichment."
