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
