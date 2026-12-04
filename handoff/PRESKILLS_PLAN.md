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

## PS naming and the "For the teacher" box (Tim, 4 Dec)
- **Name the preskills PS1, PS2, PS3 (PS4)** for Preskill 1, 2, 3: in the score strip ("PS1 __ / 2") and in the section bars ("PS1: Tens and ones"), on the paper and on the key.
- **"For the teacher" box** under the score strip on page 1 of the pre-assessment: small on the student paper, the same text larger on the key. Word for word: "2 right: ready, no review needed. 1 wrong: weak, best to do the review lesson (not required). 2 wrong: do the review lesson before the unit. Most of the class misses it: teach the review lesson to the whole class." Then the review lesson's title for each PS, so the teacher knows which one to use. The Unit score line says: "Unit questions show what is still to learn. No action needed."
- Pilot: `lessons/_kit/preskills/render_preskills.py` (the rule text is `ps_rule` in `lessons/_kit/tests/preskills_cpv.json`).
