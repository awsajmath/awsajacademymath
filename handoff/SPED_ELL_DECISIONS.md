# SPED and ELL design decisions (Tim, 4 Dec): build list for the other account

Students are SPED and ELL, and almost all of them are at the very **beginning** level of English.

| # | Suggestion | Tim's decision |
|---|---|---|
| 1 | Unit readiness check | Replaced by Tim's own design: **Preskills** at the start of every unit AND rung pre-assessment (2 questions per preskill, 4 to 8 in all), plus 2 to 4 **review lessons** per unit and rung. Pilot Counting and Place Value. See PRESKILLS_PLAN.md. |
| 2 | ELL language levels | **Beginning level only.** Picture word cards, pointing and gesture answers, and very short frames with a word bank. No Developing or Expanding levels. |
| 3 | Arabic glossary | Skip for now. |
| 4 + 5 | Weekly progress check + built-in review | **Weekly assessment quizzes on both pathways** (grade level units and Intervention rungs), used for assessment AND review. See below. |

## Weekly assessment quizzes
- **What's in them:** 6 to 8 questions, about 10 minutes. Most are on this week's lessons; 2 or 3 are spaced review from earlier units or rungs in the same strand (last week, 2 weeks ago, a month ago).
- **Both pathways:** one quiz per week per unit (grade level) and per rung (Intervention). Each follows its own pacing (Standard, Priority, Essential): the questions come from the lessons taught that week in that pacing.
- **Same parts as the other assessments:** paper, key, Google Form, read-aloud on every question, cut-out pictures (`paper_cutouts.py`), and the No-writing access options. Show them in the assessment strip as "Weekly quiz" in the unit's color, using teal like the unit and rung assessments.
- **Record:** each quiz is recorded in the TEST record like the other assessments, so teachers can graph a student's weeks. Real student data stays in the Sheet only, never on the site.
- **Pilot:** Counting and Place Value, both pathways. Show Tim before the other strands.
- **Wording:** "Weekly quiz" and "assessment", never "test"; US spelling, no em dashes.

## Decisions 6 to 16

| # | Suggestion | Tim's decision |
|---|---|---|
| 6 | The same lesson routine everywhere | **Audit and fix, and add a step strip.** Every lesson follows the same steps, icons and colors. A small "you are here" step strip on each slide shows where the class is. |
| 7 | One new idea per lesson; worked examples that fade | **Audit and fix.** A reviewer said lessons don't practice one problem type enough before moving on. Add the partly worked step; flag lessons with two new ideas so Tim can decide whether to split them. **This also starts Regenerate and Practice pages (see below).** |
| 8 | Concrete, then pictures, then numbers | **Audit and fix.** Also give a **picture option from the start** of every lesson, for when the teacher has no objects, and so older students can start from pictures with picture scaffolds and move to numbers. |
| 9 | Answering without writing | **Keep No-writing access as an option, not the default. Make sure it is high quality** (the cards audit continues). |
| 10 | A decision point after each check for understanding | **Add one to every check.** When students don't get it, name a **concrete prerequisite skill to teach** and give a ready reteach. Build it from the instructional assistant pre-teach pages as a starting point. |
| 11 | Vocabulary before the lesson | Key words stay part of the lesson. **Add good pictures to the key words on the slides** as lessons are worked on. Keep them off the student sheets, which would get too long. |
| 12 | Cut the language load, not the math | **Audit and rewrite** the word problems: short sentences, present tense, familiar Qatar settings and names, the same question verbs every time. The math stays identical. |
| 13 | One question per problem, white space, answer box always in the same place | **Audit and fix**, on sheets and assessments, together with the digit-box paper pilot. |
| 14 | Pictures that carry the math | **Add a "helps solve" rule** to the picture audits **and to the tools**: every picture shows the math, none is decoration. **Also: Show solution / Show steps for every problem.** See below. |
| 15 | Wrong answer choices that show the mistake | **Audit and fix** multiple-choice questions on assessments and quizzes. Each wrong choice is a common mistake, and the key names it. |
| 16 | Read-aloud and point/say/write answers | **Both.** A play button on every problem (slides, on-screen sheets, Forms), using the existing read-aloud lines. **The voice must be high quality (natural, clear, slow enough for beginning English learners); if it isn't, keep the play button off** (Tim). On all assessments students may point, say or write, and the key notes this. |

## Regenerate and Practice pages (Tim, from item 7)
- **Regenerate** button on each problem: a new problem of the same type.
- **Practice page** button: a full printable page of just that problem type. Alternatively, list every problem type in the lesson; the teacher prints them **in sections** or **mixed**.
- **Start with problems that are easy to generate** (numbers, pictures, models). Do word problems and other complex types later, from a checked bank of 12 to 15 versions each (Tim, 29 Nov).
- Pilot on Counting and Place Value first, the same strand as the other pilots.

## Show steps for every problem (Tim, from item 14)
- Where an answer is revealed ("Show answer", "Show solution", "Show steps"), the solution is **worked step by step**: each click shows the next step, cleanly animated, for **all** problems, on slides and in tools.
- This joins the tool frame work, which already has Show steps (tools-frame branch), and should reuse the same step engine.

## Warm-up, homework and quiz delivery (Tim, 4 Dec)
- **Weekly quizzes: each pacing gets its own quiz.** Standard, Priority and Essential each get a quiz built from the lessons that pacing taught that week. The 2 or 3 spaced review questions can be shared across pacings. They appear in the assessment strip for each week of each pacing tab.
- **Warm-up and homework go with each lesson:** every lesson gets a **Warm-up** button and a **Homework** button (lesson page and lesson row). It is the same paper whatever the pacing, because a slower pacing just reaches the lesson later.
- **Two levels per paper:** **Support** (more pictures, smaller numbers, fewer words) and **Core**. The teacher chooses per student. Keys for both.
- **Every homework page covers three parts** (Tim, 4 Dec):
  1. **Fluency:** facts and quick skills from the fluency curriculum;
  2. **Long-term recall from various domains:** earlier years and earlier units, across different domains;
  3. **Shorter-term learning from this year:** the prerequisites for the current lessons, and the recent lessons themselves.
- **Every daily warm-up starts with a fluency block** (Tim, 4 Dec):
  - 4 to 10 quick problems;
  - it follows a **fluency scope and sequence** per grade, moving a step each day;
  - earlier facts keep coming back, so everything is hit and then reviewed again over the year.
  - Base it on our fluency curriculum and the White Rose fluency materials.
- **Warm-up layout** (Tim, 4 Dec):
  - **top:** one row of **4 to 8 quick fluency problems**;
  - **underneath:** **3 or 4 larger problems**, the review and prior-knowledge mix (earlier this year, earlier years, and the current lesson's prerequisites).
- Content: a mix of recent learning, earlier this year, and the year or years before (see the warm-up audit, branch warmup-audit).

## Teacher wording (Tim, 4 Dec)
Every new warm-up, homework page, weekly quiz, preskills pre-assessment and review lesson has **teacher wording**, in the same format as the lessons' teacher guide:
- launch lines;
- the routine;
- a prompt for each problem, plus "if stuck, say or show..." naming the prerequisite to reteach;
- going over answers;
- what to do next from the results.

Homework also gets a short, picture-based note for families, with little English.

**Also (Tim, 4 Dec): teacher wording for everything a teacher runs:**
- Intervention rung lessons and review lessons;
- every tool, in the collapsible teacher-wording bar the tool frame redesign plans: what to say while modeling with the tool, and "if stuck" prompts;
- every support option: Additional supports, ELL access, Tier 2-3 access, Concrete/visual access, No-writing access.

Check which of these already have wording, and fill the gaps in the same format.

## The same options everywhere (Tim, 4 Dec)
Every new piece has **the same options and the same teacher wording format as the lesson problems**:
- warm-ups, homework, weekly quizzes, preskills pre-assessments and review lessons;
- Intervention rung lessons and tools.

The options are Additional supports, ELL access, Tier 2-3 access, Concrete/visual access, No-writing access, Show steps, Show answer and teacher wording. Reuse the lesson code for them; don't make new versions.
