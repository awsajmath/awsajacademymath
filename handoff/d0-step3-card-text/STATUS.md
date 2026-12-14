# STATUS: D0 step 3, K-3 card text (PR 86)

Updated: 14 Dec 2026 (new account, thread session).

## Branch
`claude/project-thread-tfhk8y`, draft PR 86. Main (858680844e) merged in on 14 Dec: clean, no lesson pages touched.

## Checks after the main merge (14 Dec)
- card_text_k3.py check: 543 lessons, 0 card copies would change
- outside.py: 543 files; only g1-o-clock-and-half-past changes outside cards (the known hand fix)
- escape_scan_test: 4,268 pages, 0 failed
- check_guide3: 37 failures (same as main)
- publish.py --check: OK (Cloudflare 18,572 of 19,000 files; GitHub Pages 0.893 GB)
- PR 96 is not on main yet, so no bundles rebuild is needed.

## Extra-high pass on question-slide cards (38 batches of 200, `sweep/final/`)
Done before the move: 00 to 14, 18, 19 (17 batches).
Left: 15, 16, 17, 20 to 37 (21 batches).

| Batch | State |
|---|---|
| 15, 16, 17, 20-26 | done 14 Dec (Opus xhigh, prompt FINAL_PROMPT_HTML.md: slide HTML in place of PNGs, no renderer here). Changed: 15: 67, 16: 76, 17: 107, 20: 99, 21: 67, 22: 79, 23: 87, 24: 62, 25: 82, 26: 38 (764 of 2,000). Kinds: steps 505, answer 220, tool 127, picture 48, wording 48, math 9. Script checks pass. |
| 27-36 | done 14 Dec, same way. Changed: 27: 78, 28: 84, 29: 65, 30: 71, 31: 104, 32: 68, 33: 69, 34: 116, 35: 82, 36: 105 (842 of 2,000). Kinds: steps 518, answer 240, tool 212, wording 66, picture 34, math 19. Script checks pass (base10 cols and gridmap char are keys the tool code reads). |
| 37 | done 14 Dec: 85 of 120 changed (answer 42, tool 42, steps 57, wording 1). |

All 38 batches done.

## Merge (14 Dec)
- `sweep/scripts/merge_final.py --write`: 2,966 cards in 2,946 card groups, 0 bad, 0 clashes. Kinds: steps 1,804, answer 964, tool 649, wording 223, picture 119, math 48 (all 38 batches). The built `pour` tool (PR 85) is allowed although tools_catalog.py EXISTING does not list it yet.
- Sample-3 fixes: 4 of the 5 fails were already fixed by the final pass (fids 2058 visual, 4647, 4717, 6383, 7437); the reviewer's concrete fix for 2058 is in `final/edits_s3.json`.
- rebuild.sh: apply 543 lessons, 29,625 card copies changed; check 0 would change.
- verify_final.py: 4,496 positions, 4 mismatches (fid 730, g1-estimate-numbers-on-a-number-line has no Visual part: known).
- outside.py: only g1-o-clock-and-half-past (hand fix). escape_scan_test 4,268 pages 0 failed. check_guide3 37 (= main). publish.py --check OK.
- Slide bugs the agents saw (not card text): k-understand-10 s24 (set B has 9 counters, answer says A and B) and s29 (the total blank holds 2, not 10); some slides show "Answer: N" in visible text.

## Then
1. ~~merge_final.py, rebuild.sh, checks~~ done
2. Browser tests vs main
3. Fable sample 4 (bar: no fails)
4. NOTE.md counts, PR body, tell L6, decision card for Ana

## Main merge with PR 96 and 98 (14 Dec, after the batch merge)
- Main 1217dd7c1 (PR 96 bundles, PR 98 shared styles, PR 99 G5 key lessons) merged in. The shallow clone gave an old merge base, so 9 QA screenshots in lessons/_kit/handoff/team/qa/guide_tabs conflicted; they now match main.
- After the merge: card_text_k3.py check 0 would change; verify_final 4 known mismatches; escape_scan 4,268 pages 0 failed; check_guide3 37 (= main); outside.py only the o'clock hand fix.
- publish.py --check: lessons/bundles and lessons/styles up to date (card text lives in index.html, not in the bundled papers, guide3, res or paper_matches files), so no bundle rebuild was needed. Published 11,164 files, 0.696 GB.

## Fable sample 4 (14 Dec; seed 20261218, medium, 15 per grade: 6 question, 5 teaching, 4 reused; `sweep/review_sample4/`)
Reviewers read each slide's HTML (no renderer here). K 11 pass / 3 minor / 1 fail; G1 7/8/0; G2 10/4/1; G3 6/6/3. **5 fails, all on question slides (5 of 24 question-slide cards).** Bar (no fails) not met.
- k-partition-into-tens-and-ones s20: "2 rods and 3 cubes" named the missing part 3.
- g2-add-and-subtract-capacity-and-volume s4: "10 boxes of 100 mL, count in 100s" handed over 1,000.
- g3-multiply-a-3-digit-number-by-a-1-digit-number s4: visual stated 30 and 12 (one add from 42); 42 loose counters.
- g3-11-times-table-and-division-facts s21: steps and bundles tool built 88 and 110 for a True/False item.
- g3-perimeter-of-rectilinear-shapes s19: number line tool left out the 4 cm side.
All 5 fixed in `final/edits_s4.json`, merged and re-applied (checks unchanged: 0 would change, escape 0, guide3 37, outside only o'clock, bundles and styles up to date).
3 of the 5 were cards the extra-high pass did not change (1885, 4944, 5256); 2 it changed for other reasons (6932, 3852).
Slide bugs seen (not card text): g2-understand-the-whole s19 Q1 answer box shows 1 (should be 3); g2-compare-numbers-to-1000 s18 Q1 sign box shows 583 instead of <.

## Paused 14 Dec, 09:20 (Tim: almost out of usage; record what is left, do not continue)
Head with all work: 9b3790a2 (9c7dd0a3e6 plus handoff notes) and this notes commit. Nothing on main.

Where things stand:
- All 38 card text batches are done and merged into the lessons. Every check matched main: 0 cards would change,
  escape scan 0 fails, guide check the same 37 failures as main. PR 96 is on main and was merged in.
- Fable sample 4 found 5 fails in 60 cards, all on question slides: the card still gave the answer away (a number in
  a step, or building the answer outright), and one tool left out a side. All 5 are fixed and pushed.
- The bar is zero fails, so the job is NOT finished.

Still to do later (in this order; nothing started):
1. RECOMMENDED next step: Fable reviews every question-slide card (about 7,520) against the style guide plus the 5
   new patterns from sample 4; Opus applies the fixes.
2. Rerun all checks, then a new spot check (Fable sample 5, new seed) with zero fails as the bar.
3. Ask Ana the go-live question (one decision card, before/after mockups).
4. Browser tests need a headless browser; ask Tim before setting one up.
Also later (Tim, 14 Dec 09:20): re-audit some cards and work out why the Opus extra-high pass did not catch the 5
sample-4 fails (3 of them were cards it left unchanged: 1885, 4944, 5256; 2 it changed for other reasons: 6932,
3852). Do this when Tim says; it can shape the step 1 prompt.
Other open items: NOTE.md counts, PR 86 body, tell the L6 thread.
Mockup of the sample-4 fixes: /mnt/project-files/card-text-mockups/sample4-before-after.png.
