# Player and tools redesign: the plan

Started 27 Nov 2026. Owner: Tim. This plan is a living document: update the status column as stages finish.

## Goal

A teacher on a Promethean board moves smoothly through a lesson. The current problem is always clear and whole on screen, and the right tool is one tap away, already showing the problem's numbers. Moving between slides, the student sheet, the PDFs, the tools and writing on the page feels like one calm space, not separate windows fighting for room. Every tool earns its place because it makes the maths visible and bridges concrete → pictorial → abstract for ELL and SPED students.

## Scope

1. **Lesson container (the shell).** One container holds the slides, the student sheet and the PDFs (sheet, extra practice, print). It covers how they switch, scroll, fit the screen and keep the focus on the current problem, and the transitions between them.
2. **Menu and toolbar.** The bottom bar covers navigation, view switch, pen, highlighter, eraser, magic colour and magic answer ink, tools, PDF, guide, settings and feedback. It is redesigned for touch, clarity and fewer taps. Tim's note: the main container and the menu "do not feel smooth".
3. **Teacher guide.** One guide only (side, top or bottom), with the best tools row, the support card with its concrete and visual tools, and the warm-up box guides. The teacher wording is short and arrives at the right moment.
4. **Tool framework.** How a tool opens, where it is placed, floating vs docked, drag and resize, the close button, fitting its content, values loaded from the problem, feedback 💬, and transitions. Tools must never cover, shrink or clip the problem.
5. **Tools.** There are 52 built tools (71 keys) and 31 planned ones (see `../team/TOOLS_CATALOG.md`). Existing tools are brought onto the new framework, and planned tools are built to a shared template.
6. **Teaching value.** For each tool: does it make the problem's structure visible, does it fit the grade, and does it match the problem's values? The guide wording that goes with each tool is checked as well.

## Who does what

| Model | Role |
|---|---|
| Opus 5.5 (now) | Work that survives any redesign: best tools for every problem, support-card tools, content fixes, current player bugs, teaching specs for the planned tools, and the prep pack. Later: the volume build to Fable's template. |
| Fable 5.2 | Audit, redesign, design system, the hard design calls, model tools, review and polish. |
| Tim | Approves the redesign prototypes and model tools, and trials everything on the Promethean. His 💬 feedback feeds the findings. |

## Stages

| # | Stage | Who | Output | Gate to move on | Status |
|---|---|---|---|---|---|
| 0 | **Stabilise.** Finish and merge the player work in progress: highlight frame covering problems, tools shrinking or clipping the lesson, number line window that won't widen (branch `hlfix`), and magic colour and magic answer ink (branch `magicpen`). Finish the warm-up guide and support card gap-fill. Assign best tools to at least the 25 sample lessons (PK first, then K, then G1–G5 for all lessons). | Opus | Live on main | All live and passing the gate; best tools in the sample lessons | in progress |
| 1 | **Prep pack.** Brief, context and Tim's request history, code map, sample of 25 lessons, scripted teacher journeys (multiple passes per lesson, taught as a teacher, covering every kind of interaction), test harness with invariant checks, scoring rubric, tools inventory. | Opus | `lessons/_kit/handoff/fable/` | Harness smoke test passes on 2 lessons | in progress |
| 1b | **Teaching specs for the planned tools.** For each planned tool: what the teacher does, what students see, how it bridges concrete → pictorial → abstract, setup values, the problems it serves, and its build priority. Starts with base10, areamodel, fractionstrips, barbuilder, countmat, storymat. | Opus | `TOOL_SPECS.md` | Tim skims the top 10 | written: `TOOL_SPECS.md` (31 tools), waiting for Tim to skim the top 10 |
| 2 | **Baseline.** Run the full multi-pass teacher journeys on the stable build and save the "before" evidence. | Opus (just before Fable starts) | `BASELINE/` | Report complete | waits for stage 0 |
| 2b | **Interview Tim.** Before auditing, Fable asks Tim many questions about how he teaches with the board: his routines, what feels slow or confusing, favourite and least-used tools, how students respond, what "smooth" means to him, and his priorities. It starts from the question bank in `QUESTIONS.md` and adds its own. It keeps asking at every later stage, before each design choice and after each prototype, and records Tim's answers in `TIM_ANSWERS.md`. | Fable + Tim | `TIM_ANSWERS.md` | Tim's answers recorded | before stage 3 |
| 3 | **Audit.** Fable plays the teacher through every sample lesson in multiple passes: slides ↔ sheet ↔ PDFs ↔ tools ↔ writing, pen colours, magic ink, docking and pop-ups. It logs findings per pass, ranked by severity, scored with the rubric, covering the container, menu, guide, every tool and the teaching value. | Fable | `findings.json` + an audit report | Tim reads the top findings | after stage 2 (ideally after the weekly usage reset, about 3 Dec) |
| 4 | **Redesign.** A design system (layout, type, colour, spacing, motion, touch targets) and clickable prototypes of the new lesson container, menu and toolbar, guide, and tool framework (open, place, dock, transitions, focus). | Fable | Prototypes as artifacts + `DESIGN.md` | **Tim approves** on the Promethean | |
| 5 | **Build the foundation.** Implement the approved container, menu, guide and tool framework in the player on a branch, with the journeys as regression tests. Rebuild 3 model tools on the new framework: base-ten mat (place value and regrouping), fraction strips (fractions), counting mat (early years). | Fable | Branch + tests green | **Tim trials** the model tools | |
| 6 | **Build at volume.** Bring the existing 52 tools onto the new framework, and build the planned tools to the template and the teaching specs, by priority. Parallel helpers, each with tests. | Opus (helpers) | Branches merged | Journeys and per-tool tests green | |
| 7 | **Review and polish.** Fable reviews the batch, polishes the most-used tools, and re-runs the full multi-pass teacher audit, comparing it with the baseline. | Fable | Audit v2 | No open severe findings | |
| 8 | **Release.** Publish through the gate (`publish_main.py`), then Tim trials it in class. 💬 feedback goes back into the findings for the next round. | Opus + Tim | Live | Tim happy | |

## Rules that hold throughout

- **Ask Tim, often.** Fable asks Tim many questions at every stage: before auditing, before each design choice, after each prototype and after each trial. It never assumes a classroom preference it can ask about, and it groups its questions so they're quick to answer.

- During stages 4–5, only Fable changes player code. Content work (best tools data, lesson fixes) can carry on, because the data model stays the same.
- Nothing reaches main without passing `lessons/_kit/publish_main.py`. Never commit the partial `lessons/index.json` that `render_site.py` writes.
- Keep every existing rule in `lessons/HANDOFF.md`, including:
  - only one guide;
  - the whole problem always visible;
  - stacked fractions;
  - decimals only from G4, following CCSS;
  - landscape answer boxes;
  - page caps;
  - warm-up has 4 boxes;
  - teacher wording option 2 on screen.
- Every stage ends with a short note in `lessons/HANDOFF.md`.

## Decisions for Tim

1. ~~Approve this plan and its order.~~ Approved (27 Nov, "do everything as recommended").
2. ~~Start date for the Fable audit~~ After the weekly usage reset, about 3 Dec, once stage 0 is live (recommended, accepted).
3. Skim the top 10 planned-tool specs (stage 1b) before Fable sees them.

## Change of plan (Tim, 27 Nov): "I am not going to use fable for now we will implement this redesign of tools- UI/UX here in opus 5.5."
Opus 5.5 does the whole redesign: the chosen layout is **A+ (Calm stage with tabs)** — mockups/a2.html — and the chosen tool style is **Touch + Context (W + Y)** with step-by-step help, recolouring and drawing on tools — tool-looks/ and TOOL_DESIGN.md / TOOL_AUDIT.md. Order: (1) Tim confirms the WY tool mockup; (2) build the A+ container, menu/toolbar, tabbed deck, placements, focus, contents and dark mode into lessons/player behind a setting, with the journeys/tests as regression; (3) build the shared tool template + help system and rebuild tools in waves (most-used first), then the planned tools; (4) Tim trials on the Promethean; (5) publish through the gate. The prep pack (README, JOURNEYS, RUBRIC, QUESTIONS) is reused for our own multi-pass teacher audits; Fable stays optional for a later review.
