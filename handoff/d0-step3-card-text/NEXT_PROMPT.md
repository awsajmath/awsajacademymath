# Prompt for Claude Code: finish the K-3 card text pass (D0 step 3)

Repo awsajmath/awsajacademymath. Branch **claude/project-thread-tfhk8y**. Draft **PR 86** to main, assigned to
timjmills (GitHub would not take a review request: the PR came from his account). Keep PR 86 a draft, and post no
comment to Tim until Ana says yes.

Read first: this file, `handoff/d0-step3-card-text/NOTE.md` (what changed, for L6),
`handoff/d0-step3-card-text/BRIEF.md` (Ana's original brief, with every rule below), `handoff/PLAN.md`.

## Where things stand (13 Dec)

Done and pushed on the branch:
- 411 K-3 lessons, 3,352 card edits in `lessons/_kit/card_text_k3.json`, applied by `lessons/_kit/card_text_k3.py`.
  The page diff against main is only inside the teacher cards, plus one hand fix on `g1-o-clock-and-half-past`
  (box 6 to 2, def in `lessons/_kit/defs/g1_oclock_and_half_past.py`). Never restore that page from main.
- A bug fix in card_text_k3.py: tool rows with `data-meta` (planned tools) were missed, which gave 190 cards two tool
  rows for one part. There are now 0.
- Checks: check_guide3.py has the same 37 failures as main; escape_scan_test.py 4,239 pages, 0 failed;
  publish.py --check OK; tools_catalog audit OK. simplify_guide fails on main too (its line moved to slide 12).
  Browser tests did not run here (no Chrome); the earlier session ran menus, lessonlist, papers_land, home and
  guide_tabs with 0 failures.
- NOTE.md for L6 and six before/after pictures (`handoff/d0-step3-card-text/ba-*.png`, shown in the PR body).

Not done: Ana decided not to ask Tim about go-live yet. The second Fable sample had 10 fails out of 40, so she wants
EVERY K-3 card checked and fixed, then a fresh sample with no fails.

## The full sweep (the job now)

All 12,507 unique K-3 cards (as they read at commit 686c84508) are in `sweep/cards.json.gz`: id, slug, grade, slides,
q, section, slide_text, slide_has_picture, intro, point, concrete, visual, concrete_tool, visual_tool, teacher,
and rough machine flags from `sweep/scripts/detect.py`.

Failure kinds (from both Fable samples, `sweep/review/`), and the machine flag counts over all cards:
| Kind | What it means | Machine flags (rough) |
|---|---|---|
| math | numbers or answer wrong, or a You Do answer given away on a question slide | - |
| picture | a Point/Look/Find line names what the slide does not show; redraws or re-circles what is already there | K visual "Draw" on a slide with a picture: 198 |
| steps | concrete not a real hands-on action, over 30 loose pieces, 4-digit with loose blocks, odd folds, impossible real-object steps | no action 21, over 30 pieces 13, 4-digit loose 29, folds 25 |
| floor | floor walk on a card that is not the lesson's first number-line card, or on You Do / Check / Exit | You Do 13 |
| k_picture | K visual must point to the slide picture | (in picture) |
| tool | tool button opens a different material, or wrong numbers (worked totals, answers, other problem) | material 5,582, numbers 2,650 (very noisy) |
| wording | Ring (US: Circle), notes (bills), tick, sweets, brackets with asides, dashes | Ring 1,007, notes 257, brackets 1,167, tick 26 |

How far it got: 86 review batches (lessons kept whole, at most 160 cards, slug order). Batches **00 to 10** (G1, slugs
up to g1-make-a-pound, 1,624 cards) were checked by Opus at medium effort: **1,287 cards changed** (tool 702,
picture 602, math 398, wording 374, steps 295, floor 28). Their edits are in `sweep/edits/edits_NN.json` as
`{"id", "set": {concrete?, visual?, concrete_tool?, visual_tool?}, "kinds", "why"}`. They are NOT merged into
card_text_k3.json yet and not reviewed by Fable. Batches **11 to 85** (rest of G1, all G2, G3, K) are not done.

Steps:
1. `git fetch origin && git checkout claude/project-thread-tfhk8y && git merge origin/main` (resolve page conflicts by
   taking main's page and re-running `card_text_k3.py apply`; keep the g1-o-clock hand fix).
2. Rebuild the batches: `python3 sweep/scripts/make_chunks.py sweep/cards.json.gz <work>/chunks <work>/png`.
   Render every slide picture: `sweep/scripts/render_all.py` (weasyprint + pdftoppm; change its /tmp/s3 paths). It
   writes `<slug>_s<slide>.png`; slide number = the n-th `<section data-sec=...>` from 0. Renders have no JavaScript,
   so agents should read the slide's `<section>` in index.html when a picture is cut off.
3. Run batches 11 to 85 with agent teams, Opus at medium effort, prompt `sweep/SWEEP_PROMPT.md` (change its paths;
   it uses `sweep/TOOL_KEYS.md`, the built tools and setup keys). About 12 to 15 agents at a time.
4. Merge all edits (00 to 85) into `lessons/_kit/card_text_k3.json`: for each edit, take the card's MAIN lists (scan
   origin/main with `sweep/scripts/scan.py`; positions (slug, slide, q) line up with the branch). If an entry's `old`
   equals those main lists, update its `new` with the edit's `set`; otherwise append
   `{slide, part: "", old: {concrete, visual} from main, new: set, fix: "sweep: <kinds>", fix2: why}`.
   Reject edits with tool keys not in `tools_catalog.EXISTING`, empty lists, em/en dashes, "Ring", "hop", "lots of"
   (see `sweep/scripts/merge_edits.py`). A `*_tool: null` removes the tool row.
5. Rebuild the changed pages from main and apply: copy origin/main's `lessons/<slug>/index.html` for each changed slug
   (not g1-o-clock-and-half-past: re-apply its hand fix after), then `python3 lessons/_kit/card_text_k3.py apply` and
   `check` (must say 0 card copies would change). `sweep/scripts/outside.py` checks the diff is only inside cards.
6. Tests: `handoff/NEXT_SESSION.md` test list (`sweep/scripts/runtests.sh REPO PORT OUTDIR`, needs Chrome),
   check_guide3.py (37 failures = main), escape_scan_test.py, `cd lessons/_kit && python3 tools_catalog.py`,
   publish.py --check. Compare any failure with main before calling it new.
7. Fresh Fable 5.2 review (medium) of a seeded random sample of about 60 cards by grade and flag, against the slide
   picture, with `sweep/review/REVIEW_PROMPT.md`. Ana's bar: **no fails**. If a group fails, redo that group at high,
   then extra high (never max), and sample again.
8. Commit with `Co-Authored-By` as usual, merge main, push to the branch, update NOTE.md counts and the PR body.
9. Report to Ana: counts per failure kind found and fixed, and the final sample result. Then ask Ana (one question)
   whether to mark PR 86 ready and comment to Tim about going live. Merging needs Tim's yes.

## Also open
- `k-understand-10` slide 24: set B shows 9 blue counters but the answer says "A and B". Fix it if it is card or
  answer text you may change (not an assessment); otherwise report it.
- Materials lists (M9): `lessons/_kit/materials/<slug>.json` copies the Concrete steps. A trial
  `python3 -I lessons/_kit/materials_build.py` changes 256 files (173 lessons get different items). Leave it to the
  materials owner after go-live; tell Ana.
- Decisions for Ana or Tim: planned tools still on 463 tool rows (pour, seqcards, estimateline, perimeter, shapehunt,
  storymat...); stock items hoops (137 cards), play dough (7), marbles (7); Teacher words with "tick" / "sweets"
  (card_text_k3.py does not touch Teacher words); coin setups with no currency not checked on screen.
- Agent notes from batches 00 to 10 worth a look: card 1102 (balance tool has no melon), 1154 (paper fold 2 by 2
  setup), cards 999 and 1020 (floor walk removed on a strict reading), geoboard shapes set by hand in batch 06.
  Several agents treated Extra Practice / Exit slides with their own answer reveal as answer slides.

## Tim's standing rules
- Push only to claude/project-thread-tfhk8y; merge main in before starting and before each push. Never push to main
  without Tim's yes. Leave steps-guide-guard unmerged.
- Fable 5.2 designs and reviews every look and checks quality; Opus builds. Subagents start at medium; if a check fails
  redo at high, then extra high. Never max.
- Anything new needs mockups first: before (left) and after (right), shown to Tim before building.
- Questions as decision cards with options and a recommendation, one at a time.
- Student-friendly, uncluttered, ELL and SPED clear, mathematically correct; big blue circled problem numbers; plain
  Class echo wording, no rhymes; "groups of" not "lots of"; "jump" not "hop"; US spelling; no em dashes; CCSS pacing.
- Plan rules: never commit lessons/index.json; never touch lessons/tests/strand-measurement; say "assessment" not
  "test" and "instructional assistant" not "TA".
- Stop and ask before anything live or that cannot be undone, or that reaches someone outside the project.

## Do NOT touch
- lessons/player/probsteps.js and Steps CSS.
- PR 66 / branch claude/project-thread-3buu2p (pacing lock, intervention pathways, short lesson, short.js), pacing and
  calendar data, patch_site scripts.
- All assessments (unit pre/post, weekly quizzes, domain exams, strand and rung tests, their render scripts,
  tests/lesson_items.py).
- Short lesson homework, print stamps, folded teacher pages (branch claude/project-thread-9pa2rt).
- Class Progress page, teacher sign-in, tracker API. Fast facts (M2) and the fluency curriculum.
- Tool code and redesigns (lessons/player/tk/*.js, tk.js, tk.css, aplus.js), popup tips, left bar buttons, Board.
- Guide "How to do it" text and the students_say / tier23 data. steps-guide-guard: never merge.
