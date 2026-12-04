You are helping me, the curriculum lead, build the Google Forms for our 2026-27 math assessments with Google Apps Script, in our school Google Drive. Work in the TEST record first: the Google Sheet "Elementary Math Strand Record TEST 2026-27" in the Curriculum hub (TEST). Its Apps Script (Extensions > Apps Script) already has Forms.gs, Normalize.gs and Router.gs from earlier work, and the sample Form for the Multiplication, Division, Operations strand assessment. Read those files before you change anything, and build on them.

## What to build
1. Read the list of Forms to make: https://awsaj-math.tjm-my-worker.workers.dev/lessons/tests/forms-manifest.json
   - It lists 142 Forms: 14 strand assessments, 43 rung assessments and 85 unit assessments, with 3,994 questions in all.
   - Each entry has the Form title, its type, and an `items_json` link.
   - That link holds the questions: blank items and answer keys only, with no student data.
2. Make one Google Form per manifest entry, using the entry's `form` value as the title:
   - **Strand assessment:** one Form for Form A (pre) and one for Form B (post). Each has one section per grade, in the order given (`forms.A.sections[]`).
   - **Rung assessment:** one Form per rung with two sections, Pre and Post (`versions.rung.forms.pre/post.items`). An opening question "Pre-assessment or Post-assessment?" sends students to the right section.
   - **Unit assessment:** one Form per unit with six sections:
     - Standard pacing pre, Standard pacing post;
     - Priority pacing pre, Priority pacing post;
     - Essential pacing pre, Essential pacing post.

     One opening question, "Which assessment?", has these 6 choices and sends students to the right section. (This is one Form per unit, not one per grade, so each Form stays a manageable size.)
3. **Opening questions** on every Form, before the assessment questions:
   1. "How is this being taken?" (Student online / Teacher entered paper copy / Teacher read aloud), required.
   2. "Student ID": "Your school ID. No school ID yet? Type your Qatar ID." It must accept the school ID pattern or an 11-digit Qatar ID. Use the patterns in the script's config; the Form holds no list of IDs.
   3. "Name".
4. **Each assessment question**, from its item in items.json:
   - First an image item showing `image`. Add the GitHub address in front of it: https://raw.githubusercontent.com/timjmills/awsajacademymath/main/ + image (the cut-outs are kept on GitHub and are not on the live site, Tim 4 Dec). This is a cut-out of the actual paper question, so students see exactly what is on paper.
   - Then the question, titled "<n>. <form_prompt>", with `help` as its help text (it is also the read-aloud line).
   - `kind` "choice": a multiple choice item with `choices`. Mark the one in `accept` correct and give it `points`.
   - `kind` "choice" with `"multi": true` ("Circle all ..." questions): a **checkbox** item with `choices`, not a multiple choice item. Mark **every** value in `accept` correct (each is exactly one of the choices); the student must tick all of them and no others to get the `points`.
   - `mistakes` (on some choice items) names the common mistake behind each wrong choice. It is for the teacher's key only: do not show it on the Form.
   - `kind` number, text, measure, time, fraction or money: a short-answer item worth `points`. Apps Script cannot set correct answers on short-answer items. Do not try; the Router scores these from `accept` with the `normalize` rules at the top of each items.json.
   - `form` "paper" or `scoring` "teacher": the teacher marks these. Make a multiple choice item "Teacher: Right / Wrong / Not answered" with the help text "The teacher marks this one from the paper or by watching."
5. **Settings on every Form:**
   - It is a quiz.
   - No sign-in required.
   - Do not collect email addresses.
   - Do not limit to one response.
   - Do not show scores to students.
   - Responses go to the one central responses spreadsheet the Router already uses.
6. **Save and list:**
   - Put the Forms in the Drive folder "Assessments 2026-27" (folder ID 1NubVVe8VchrcydTaoHEozRIeVobyWvFv), in a subfolder "Forms".
   - In the Google Sheet "Assessments index 2026-27" (ID 1finZCUDyEfKKspYyQV4Z97Jkdet-iAW41VtYr_nKAJc), add two columns: "Google Form (students)" (the live link) and "Google Form (edit)".
   - Fill them on the matching rows: same type, grade, strand or unit, and version.
7. **Router:** rung assessment responses must be recorded too.
   - Route them to the Lesson Tests tab, with "Assessment given" (column N) set to "Rung assessment (Intervention)" and "Unit tested" (column O) set to the strand and rung grade.
   - If the record has a better place for them, ask me before you change it.

- Wording everywhere in the Forms: "assessment", never "test" (Form titles, section names, questions).

## How to work
- Apps Script stops after 6 minutes, so build in batches. Save progress (for example with PropertiesService), and make a run carry on where the last one stopped. Never make a second copy of a Form: if a Form with that title is already in the Forms folder, skip it, or update it if I ask.
- **Pilot first:** build one strand assessment (Form A), one rung assessment and one unit assessment. Open each Form as a student would: the images show, the branching works and nothing asks for sign-in. Send me the 3 links and screenshots. Then wait for my OK before you build the rest.
- After each part, copy the full text of every .gs file you changed into a Google Doc called "Apps Script source 29 Nov" in the Curriculum hub (TEST).
- Wording: US spelling, no em dashes, and "instructional assistant" (never "TA").
- No student data anywhere in the Forms. Do not share the Forms outside the school except by their link.

## Report back
- The 3 pilot links and screenshots.
- After my OK: how many Forms were made, any item that failed (title and item id), and anything you had to decide.
