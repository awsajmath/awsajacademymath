# START HERE: latest updates from the first account (4 Dec)

> **All work moved to the new session (4 Dec, end).** Start from `handoff/MASTER_PROMPT.md`.

> **To run a coordinator session with sub-sessions:** use `handoff/ORCHESTRATOR_PROMPT.md` (start the session in Auto mode, never Plan).

**Second account: read this first.** Then read the files it links. Everything below is on GitHub `main`, apart from the work-in-progress branches listed.

## 1. What changed on main today
- **GitHub main = the live site.** Main was deployed to Cloudflare as version adab7e1d; the tracker is unchanged. **No more Cloudflare deploys until Tim asks.** `handoff/deploy_main.sh` deploys main, to `awsaj-math` only.
- **1,329 missing build-kit files were restored to main:**
  - paper_cutouts.py;
  - the strand and rung sources (`lessons/_kit/tests/`, `lessons/_kit/strands/`);
  - 34 test files;
  - tools and docs.

  Assessments can now be re-rendered from main. This clears the blocker in your PICTURE_AUDIT_PLAN.md.
- **Measurement strand assessment Form pictures re-cut** (K, G4 and G5 showed PK items). Pictures only; the wording is unchanged.
- **Old tool tests updated to the new tool Feedback form:** the tool name is in the title, with the settings line under it.
- Your branches merged into main before today: handoff-4dec, tool-feedback, card-fixes, tool-fixes, lesson-list, audit-cards.

## 2. Rules and decisions to follow (read all of these)
| File | What it is |
|---|---|
| `handoff/DESIGN_RULES.md` | **Universal design rules and checks.** Answer boxes (one per digit, sizes by grade, never one wide box), choices (option 5: a lettered list at the bottom), spacing, pictures (they help solve; hops for ×/÷ 10ⁿ), language, access, lessons, data. Plus a "Checks before you push" list. |
| `handoff/SPED_ELL_DECISIONS.md` | Tim's 16 SPED/ELL decisions, then: weekly quizzes (one per pacing), Warm-up and Homework buttons on every lesson (Support and Core levels), homework in three parts (fluency, long-term recall across domains, this year's prerequisites and lessons), the warm-up layout (one top row of 4 to 8 fluency problems, then 3 or 4 review problems, on a fluency scope and sequence), teacher wording everywhere (same format as lesson problems), and the same options everywhere. |
| `handoff/PRESKILLS_PLAN.md` | Preskills on every unit AND rung pre-assessment (2 questions per preskill, from the critical path), 2 to 4 review lessons each, **short pre-assessment** (Preskills plus 3 core unit questions, about 10 min; the full assessment is the post-assessment only), and **the teacher decides** (1 wrong: "Weak. Best to do the review lesson"; 2 wrong: "Do the review lesson before the unit"). |
| `handoff/REVIEW-4dec.md` | Review of your unmerged branches and test results. |
| `handoff/WHO_IS_DOING_WHAT.md` | Who owns what. **Check it before you start anything.** |
| `handoff/STRAND_ROLLOUT_PROMPTS.md` | Prompts for one new session per strand (the other 6 strands), for after Tim approves the pilot. |
| `handoff/PLAN-first-account.md` | The first account's full plan history. |

## 3. Being built now by the first account (branches; please don't edit these files)
| Branch | Work | State |
|---|---|---|
| `preskills-pilot` | Preskills pilot, Counting and Place Value: preskill library, short pre-assessments, review lessons, a **student walkthrough** (strand assessment, then pre-assessment, then key decision, then review lesson, then unit, then weekly quiz), teacher wording | Being fixed to DESIGN_RULES; Tim reviews the walkthrough next |
| `weekly-quiz-pilot` | Weekly quizzes, Counting and Place Value, both pathways, one per pacing, teacher wording | In progress (the Week 1 sample is on audit-reports-4dec) |
| `audit-reports-4dec` | Report-only audits for decisions 6, 7, 8, 12 and 15 (`handoff/audits/`) | Done |
| `fix-answer-choices` | Fixes the **24 assessment questions with no right option on the Google Form** (must be done before the Forms are built). Touches `lessons/tests/*/items.json`: **it may overlap your `audit-assessments` branch**, and the report will list the shared files. | In progress |
| `cpv-lesson-fixes` | Counting and Place Value lessons: plain-English word problems, partly worked "We do" step, at least 3 of one problem type in a row, picture options, teacher-wording gaps | In progress |
| `warmup-audit` | Audit of the current warm-ups, the White Rose slides, the fluency curriculum and Corbett 5-a-day; research-based fluency scope and sequence (for SPED); warm-up and homework design plus Grade 2 mockups (Support and Core, with teacher wording) | In progress |

## 4. Your branches (from the review)
- **Safe to merge:** checker-fixes; the hands branch (claude/keen-feynman-ve68yu: afterwards, read handoff/README.md, which both sides edited); the picture-audit-* reports.
- **Merge after:**
  - audit-assessments: rebuild the key PDFs first; also check its overlap with fix-answer-choices;
  - paper-pilot: test-render a few sheets first.
- **Not ready:** tools-frame (no CSS for the new bar, missing icons, Help and Pen show twice). See REVIEW-4dec.md.
- **Approved by Tim but not yet swapped in:** the hands. Swap them in for the 8 places that draw hands plus the fingers tool, starting with the PK4 Numbers 1, 2 & 3 Q1 card.

## 5. Not owned yet
Listed in WHO_IS_DOING_WHAT.md:
- the step strip;
- the picture option from the start;
- decision points after checks;
- key word pictures;
- plain English for the other strands;
- layout fixes;
- the "helps solve" rule and Show steps everywhere;
- read-aloud (a quality voice, or none);
- Regenerate and Practice pages;
- teacher wording for tools and support options.

Claim an item in WHO_IS_DOING_WHAT.md before you start it.
