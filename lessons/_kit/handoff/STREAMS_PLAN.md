# Build plan: Grade level and Intervention streams

Source: Tim's handoff "Claude Code plan: Grade level and Intervention streams" (28 Nov). This file is the working build plan that maps it onto what the site already has. The committee deck, two-page summary and leadership brief (v4) describe the same design.

The handoff is the spec. This plan adds:
- what already exists;
- what in-flight work must change;
- the order of work and its cost;
- one new requirement: a printout of every real Form result.

## 1. What exists today vs what the handoff needs

| Area | Today (live or on drafts-w09) | Needed | Gap |
|---|---|---|---|
| Lessons | 935 lessons, best tools, A+ player, redesigned tools | Same lessons, tagged by strand, with prerequisite chains | Strand tags, chains |
| Strands | 12-strand map (`unit_map.json`) | 7 final strands, `units.json` (96 units), Strand Map (49 cells), coverage check | All new data files |
| Pacing | Standard / Priority / "Intervention" tracks in `index.html` | Standard / Priority / **Essential** | Relabel, rename key `intervention` to `essential` (old key still readable) |
| Website front door | Grade pages; menu A being built with a provisional pathway switch | Two pathway cards per grade, 7 strand ladder pages, unit "Intervention stream for this unit" panel, intervention units, planner by level only, Group view per lesson, PD pages | Most of Phase 5 |
| Lesson tests | Place value pilot in 3 pacing versions, one form, no accepted answers; K–G2 session still building that format | Pre and post (parallel forms), about 8 min, at the level taught; `accept` lists, `kind`, read-aloud script, `items.json` for Forms | Pre/post forms, timing, accept, script, items.json, Essential naming |
| Strand tests | Diagnostic ladders: one rung per unit (place value pilot) | One rung per grade, 3 items, pass 2 of 3, stop rule; Forms A (pre), B (post), C (diagnostic); post = level taught + 1 grade | Rework ladders, items for all 7 strands |
| Google Drive | Record template built by Tim (Sheet) | Apps Script: Forms, Normalize, Router, StartUnit, Archive, Rollover, History, ReplaceId, plus result printouts | All new; deployed from the curriculum lead's account |
| Tracker (Cloudflare) | Feedback only | Refuse any student field (400) and add a test | Hardening |
| Data rule | Site holds no student data | Same, plus CI scans | Scans |

## 2. New requirement: keep every Form result and print it (Tim, 28 Nov)
"All Google Form exams should be kept in records so we can get a printout of the actual real result when needed."
- **Keep everything.**
  - Every submission stays in the central responses Spreadsheet: the raw answers exactly as typed, plus the version (online, paper entered or read aloud).
  - Nothing is ever deleted or overwritten.
  - The Router copies the scored row into Strand Tests or Lesson Tests and keeps a link back to the response row.
- **Printout on demand.**
  - New `Printout.gs`, menu "Math record" > "Print a result". It works from a Strand Tests or Lesson Tests row, or from a School ID plus date.
  - It builds a one- or two-page PDF of that real attempt:
    - student, grade, unit, test, form (A/B/C, pre/post), date and how it was taken;
    - every item with the student's answer, the accepted answers, a right or wrong mark and the CCSS code;
    - grade-section scores and placement for strand tests, or score, percent and band for lesson tests.
  - It saves to `Results/<school year>/<grade>/<School ID>/` in the curriculum hub, and only the curriculum lead and that grade's teachers can open it.
  - It also writes a link column on the log row.
- **Record change (needs Tim's OK).**
  - Add one entry column at the end of Strand Tests and of Lesson Tests: "Response row", which the Router writes.
  - Add one computed column, "Printout", a link filled by the script.
  - The handoff says no column moves without updating sections 6 and 7; these are appended columns only.
- **Optional: auto-print.** A setting to make the PDF automatically for every post-test, so report-card time needs no clicks.
- **Data rule holds.** PDFs live only in the school Drive. The site keeps only blank tests and keys.

## 3. Work packages, in the handoff's phase order

Each phase is one draft PR to `main`, for Tim to review. Rough cost is from measured rates: about $28 per 1% of budget, and an average helper run is about 1%.

| Phase | What | Who does it | ≈ % |
|---|---|---|---|
| **1. Strand data and coverage** | Export Units (96) and Strand Map (49) from Tim's template, read with the Google Drive connector; `units.json`, `strand_map.json`, `ccss_k5.json`; `coverage_check.py` and `coverage.md` with Leftovers | 1 helper | 0.8 |
| **2. Prerequisite chains** | `prereq.json` for every small step, `build_prereq.py` (no cycles; every chain reaches the strand's lowest grade); `prereq_review.md` of inferred edges. Tim reviews one strand (Multiplication, Division, Operations) | 2 helpers (split by strand) | 2.0 |
| **3. Strand tests** | `ladders.py` reworked to one rung per grade; 3 items per grade per strand, Forms A and B, plus C from the pilot ladders; `accept` lists and normalizers; paper, key and read-aloud script; `items.json`; placement check against the section 6.3 fixtures | 2 helpers | 2.5 |
| **4. Lesson tests** | Replaces the current unit-test job: pre and post parallel forms, about 8 min, Standard / Priority / Essential pacing (only the lessons each pacing taught), CCSS on every item (key; student page only if Tim asks), `accept`, read-aloud, `items.json`. The intervention stream uses the lower grade's lesson test at the level taught | 2 cloud sessions (reuse the K–G2 work) | 4.4 (already budgeted) |
| **5. Website** | Two pathway cards per grade (menu A part 6 already started); `/lessons/intervention/` and its 7 strand ladder pages; unit page panel; `build_intervention_units.py`; planner by level only ("Intervention group A: G2, Instructional assistant"); printable Group view per lesson; Essential relabel and key rename; PD pages `/lessons/pd/`; tracker refuses student fields; site scans | 2 helpers | 3.0 |
| **6. Apps Script** (in repo under `apps-script/`, deployed by the curriculum lead with clasp) | Forms (one Form per assessment, no sign-in, ID typed), Normalize, Router (by School ID, never drops a row, ID Check), StartUnit, Archive, Rollover, History, ReplaceId, **Printout**; Node tests on SAMPLE fixtures | 1–2 helpers, then Tim deploys | 3.0 |
| **7. Pilot** | One G5 class, G5.NBT.2, both streams | Tim | none |

Total for Phases 1–6: **about 15.7%**, with Phase 4 already in the budget. That leaves about 11.3% of new work.

## 4. Budget reality (meter 71% now; hard stop 88%)
- **Still committed: about 6%.**
  - 12 planned tools in 3 sessions: about 4.9%, partly spent.
  - Visual audit: 1.6%.
  - Menu A: about 0.4% left.
- **That leaves about 11% for the streams work,** and Phases 1–6 need about 15.7%. Options for Tim:
  - **A. Recommended.** Do Phases 1, 3, 4, 5 and 6 fully. Do Phase 2 in a cheaper form: chains drafted by script for all strands, with hand review only for the pilot strand (about 0.8% instead of 2%). Cut the last planned-tool batch if needed. Total about 13%, finishing near 88%.
  - **B.** Pilot-first: everything for the G5 pilot unit and one strand (Phases 1–6 scoped to G5.NBT.2 and Multiplication, Division, Operations), about 6%. The rest after the pilot.
  - **C.** Pause tool work and put everything into the streams build.

## 5. In-flight work that changes now
- **K–G2 unit test session.** It is still building the old format (versions named intervention, priority, normal, single form). I could not stop it. When it lands, a short conversion renames the versions to Standard, Priority and Essential and splits each bank into pre and post. Its banks are reusable.
- **G3–G5 unit test session.** Stopped. It restarts with the Phase 4 rules.
- **Menu A (pathway switch).** Updated with the final 7 strands and slugs, the "Grade level pathway / Intervention pathway" labels, the banner text and the wording rules.
- **Pacing relabel.** This is Phase 5, done in one place to avoid clashes in `index.html`.

## 5b. Work moved to Claude Duet (Tim: more than 3%)
| Moved | Saves here (≈ %) | Duet task |
|---|---|---|
| Phase 6 Apps Script: write, deploy and test in the TEST record | 2.5 (Claude Code only imports the source into `apps-script/` and adds Node tests: 0.5) | D13 |
| Phase 3 strand-test question drafting, 7 strands × 42 items | 1.2 (Claude Code imports, checks answers and renders: 1.3) | D14 |
| Phase 2 chain pre-review | 0.3 | D15 |
| PD guides, report comment bank, sample Form, feedback export, tool and lesson checks | about 0.5, plus new work that was not budgeted | D7 to D12 |
| **Total** | **about 4.5%** | |

The new Claude Code total for Phases 1–6 is about 11%, which fits before 88% alongside the work already committed.

## 6. Decisions Tim still owes (from the handoff's section 14, plus new ones)
1. Accept the assumptions A1–A16 as written? (The defaults are reasonable. The ones to look at are A2, where the strand test starts, A8, no percentages in K–5 items, and A16, the Qatar ID pattern.)
2. Printouts: add the two columns to Strand Tests and Lesson Tests? Auto-print post-tests?
3. Budget option A, B or C (section 4).
4. Lesson tests: show the CCSS code on the student page, or only on the key? The handoff says key-only unless Tim asks; Tim earlier asked for it next to each problem.
5. G3.NBT.2 (calendar vs enrichment mismatch) and the G1 place value Normal test length.

## 7. Rules every helper follows (from the handoff's section 0)
- **The three-group lesson is optional (Tim, 28 Nov).** The 45-minute launch, 3 rotations of 12 min and exit is one way a class can run, not a requirement. The website, planner, Group view and PD pages present it as one option beside whole-class teaching. Nothing (planner, record, tests) may assume a class always has three groups.
- No student data anywhere in the repo, site, tracker or browser storage. Use SAMPLE-0001 style fixtures only, and never a real Qatar ID.
- No em dashes, no pig-related words, US spelling, Qatari money (QR and dh), no decimals before G4.
- Words: curriculum lead, instructional assistant, grade band teacher leaders, Grade level stream, Intervention stream, Standard / Priority / Essential pacing. Never "reteach" for Essential.
- One short sentence per prompt; pictures and models wherever possible.
