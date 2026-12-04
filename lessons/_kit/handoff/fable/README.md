# Fable prep pack: audit and redesign the lesson player

**Master plan: [PLAN.md](PLAN.md)** (approved by Tim, 27 Nov 2026). This pack is stages 1-2 of that plan (prep pack and
baseline); your work starts at stage 2b (interview Tim) and stage 3 (audit).

## Teach it as a teacher (read this first)

You are not testing a web app. You are a teacher in Doha with 25 children aged 4 to 11, most learning English, some with
special needs, standing at a Promethean board. Every pass you make through a lesson is **that lesson taught to those
children**: read the guide before you act, say the Say line, model on the slide with the pen, open the tool the guide
suggests when it suggests it, let the students try it on their sheet, check answers, and when "a student doesn't get
it", go back with the support card's concrete tool. At every step, write down what you **meant to do** ("I want
students to see 10 tens make 100") and whether the screen **helped or got in the way**. That judgement is the audit.

## Mission

Tim (Grade 5 teacher, curriculum lead, owner) wants the lesson player to feel like one calm space: the current problem
always whole and clear, the right tool one tap away already showing the problem's numbers and the right mode, and
smooth movement between slides ↔ student sheet ↔ PDFs ↔ tools ↔ writing on the page. His words: the main container and
the menu "do not feel smooth"; and his decimal-model example (CONTEXT.md item 31). Scope (PLAN.md): the lesson
container, the menu and toolbar, the teacher guide, the tool framework, every tool, and each tool's teaching value.

## Phases (your part of PLAN.md)

1. **Interview Tim (stage 2b)** before auditing. Use [QUESTIONS.md](QUESTIONS.md) (80 quick questions in groups A-L; ask
   8-12 at a time, multiple choice or 1-5 with "Other"), show baseline clips beside screen questions, add your own.
   Record every answer in [TIM_ANSWERS.md](TIM_ANSWERS.md) (verbatim + what it means for the design).
2. **Audit only (stage 3)**. No code changes. Play the 26 sample lessons ([SAMPLE.md](SAMPLE.md)) as a teacher in
   **multiple passes per lesson** (slides-first, sheet-first, mixed-heavy, plus seeded free play: [JOURNEYS.md](JOURNEYS.md)),
   on 1920×1080, 1366×768 and a touch config. Run the harness, watch its videos, then play by hand where the harness is
   blind (pedagogy, wording, feel). Score with [RUBRIC.md](RUBRIC.md). Output: `findings.json` (template in RUBRIC.md)
   and an audit report. Tim reads the top findings.
3. **Redesign (stage 4)**: a design system (layout, type, colour, spacing, motion, touch targets) and **clickable
   prototypes** (artifacts) of the container, menu / toolbar, guide and tool framework. Before each design decision ask
   Tim focused follow-up questions (2-3 options, a recommendation). **Tim approves on the Promethean** before any build.
4. **Build (stage 5)** on a branch (never main): the approved container, menu, guide and tool framework, plus 3 model
   tools (base-ten mat, fraction strips, counting mat). The journeys are the regression tests: they must pass (or
   improve, with reasons) against the baseline.
5. **Trial (stages 7-8)**: Tim trials on the Promethean; his 💬 feedback becomes findings; ask him again after each trial.

## Audit protocol (multiple passes)
- For each sample lesson: run p1, p2, p3 and free play (`--free 25 --seed N`, a different seed per lesson); then play
  at least one pass yourself.
- **Log findings per pass** (pass id in `where.pass` and `passes_seen`), then **compare passes**: a problem seen only
  sheet-first, or only on touch, or only after free-play step 14, is a different finding from one seen every time.
  Note what got better or worse between passes (state carried over, remembered settings, ink).
- **Review your own videos** (`--video --mp4`): watch each pass end to end at 1×, as Tim would see it. The caption bar
  shows the part, your intent and the teacher's words; the small red badge marks a failed check. Note the moments where
  the UI got in the way of the lesson even when no check failed (hunting for a control, a jump, a wait).
- **Share selected clips with Tim** (10-40 s, the chapter list gives the seconds) in the interview and with each design
  decision: "this is what happens now; here is the option".
- Label every failure caused by work in progress as **"known, fix in progress"** (hlfix: highlight frame covering
  problems, tools shrinking / clipping the lesson, number-line window not resizable; magicpen: magic colour ink and
  magic answer pen) and still score it: the redesign must solve the cause.

## Interview protocol (stage 2b and every later stage)
1. Before the audit: QUESTIONS.md groups A-L over 2-3 short sessions; record in TIM_ANSWERS.md.
2. Before each design decision: 2-5 focused questions with options, a screenshot or clip of the current behaviour,
   and your recommendation.
3. After each prototype and each trial: what worked, what did not, what to change (QUESTIONS.md L for format).
4. Never assume a classroom preference you can ask about. Group questions so they are quick to answer.

## Rules
- **Never push to main** (or to drafts-w09 without the lead). Work on your own branch from drafts-w09.
- Publishing goes ONLY through `cd lessons/_kit && python3 publish_main.py ...` (the gate). Never commit a partial
  `lessons/index.json`: after `python3 render_site.py <ID>` always run `git checkout -- lessons/index.json`.
- Player changes need no lesson re-render (lessons load `../player/*` at run time).
- Keep every rule in `lessons/HANDOFF.md`: one guide only; the whole problem always visible; stacked fractions;
  decimals only from G4 (CCSS); landscape answer boxes; page caps; 4-box warm-up; teacher wording on screen as a
  script; Qatari money; US spelling; no pig-related words.
- During stages 4-5 only Fable changes player code; content work continues on the same data model.
- Commit messages end with the session's attribution lines. Every stage ends with a short note in `lessons/HANDOFF.md`.

## Reading order
1. **README.md** (this) → 2. [PLAN.md](PLAN.md) → 3. [CONTEXT.md](CONTEXT.md) (users, board, lesson structure, the
player today, **Tim's 46 requests and past bugs with status**) → 4. [QUESTIONS.md](QUESTIONS.md) +
[TIM_ANSWERS.md](TIM_ANSWERS.md) → 5. [CODEMAP.md](CODEMAP.md) (files, functions, data attributes, tests) →
6. [SAMPLE.md](SAMPLE.md) → 7. [JOURNEYS.md](JOURNEYS.md) + `journeys/` → 8. [RUBRIC.md](RUBRIC.md) →
9. [TOOLS_INVENTORY.md](TOOLS_INVENTORY.md) → 10. [BASELINE/](BASELINE/) (`HOW_TO_RUN.md`, `BASELINE.md`, `smoke/`).
Also: `lessons/HANDOFF.md`, `lessons/README.md` (Player section), `lessons/_kit/handoff/team/BESTTOOLS.md`,
`team/TOOLS_CATALOG.md`, `team/qa/player_qa_27nov.md`.

## Files in this folder
| Path | What |
|---|---|
| `PLAN.md` | the approved master plan (do not edit without Tim) |
| `CONTEXT.md`, `CODEMAP.md`, `SAMPLE.md`, `JOURNEYS.md`, `RUBRIC.md`, `TOOLS_INVENTORY.md` | the pack |
| `QUESTIONS.md`, `TIM_ANSWERS.md` | interview bank and the living answer record |
| `journeys/lib.js` | the harness (server, Teacher helpers, invariants, smoothness probes, video overlay, free play) |
| `journeys/passes.js` | the 3 standard teaching passes |
| `journeys/j01-…js` … `j16-…js` | 16 lesson journeys (narrative, intents, scripted passes) |
| `journeys/run.js`, `journeys/report.js` | runner and HTML report |
| `journeys/tools_inventory.js` | opens every tool and measures it (TOOLS_INVENTORY.md) |
| `inventory/` | tool thumbnails + inventory.json |
| `BASELINE/` | how to run the full baseline, the smoke run (2 passes, 2 videos) |
