# Review of the unmerged branches and the live check (4 Dec, from Tim's first account)

## Live site
- GitHub main 037a07df was deployed to awsaj-math as version e5a5939a.
- Before the deploy, menus_test passed 110 of 110.
- The live home page and 2 sample files match GitHub exactly.
- All 3,974 Form question picture links return 200.

## FIXED (4 Dec, first account): the Measurement strand assessment pictures
Re-cut with paper_cutouts.py only, with no re-render and no wording change; checked Q16 (G4).

### Previously: the Measurement pictures were wrong
The handoff left the Measurement strand assessment out, because the old container had unapproved wording changes. So its Form pictures still have the numbering bug: the K, G4 and G5 cut-outs show PK items. To fix:
1. Re-render it from the wording that is on main now: `python3 lessons/_kit/render_strand_test.py measurement`.
2. Re-cut its pictures: `python3 lessons/_kit/paper_cutouts.py <port> strand-measurement`.
3. Check 3 pictures. This must be fixed before the Forms are built.

## Test suites and kit files missing from main: FIXED (commit 'Restore 1,329 build-kit files')

Previously:
Main has only 5 of the 30 test files in `lessons/_kit/handoff/team/tests`: cards, lessonlist, menus, toolfb and tools_aplus. The rest are on the old release branch, which is on GitHub as the second parent of e9f5036b, under the same folder:
- tools_w0 to tools_w4;
- tools_planned_a/b/c and tools_planned1;
- besttools, pl1_player, pl1_pen, nopencil, guide_tabs, aplus, bubble_close, print_builder and fb2_feedback.

Bring them back with `git checkout e9f5036b^2 -- lessons/_kit/handoff/team/tests/` and run them before merging tool or player changes.

## Branches (merge-tree shows no conflicts; no two unmerged branches touch the same file)
- **checker-fixes** (52 Review and support lessons mapped to their unit): safe to merge.
- **The hands branch** (claude/keen-feynman-ve68yu: mockups and plans, handoff/ only): safe to merge. Read handoff/README.md afterwards; both sides edited it.
- **picture-audit-*** (reports only): safe to merge.
- **audit-assessments (WIP):** the items.json answer fixes and the key highlights are done. Rebuild the `*-key.pdf` files, which no longer match the HTML keys, and re-sync the Forms. Those 47 key pages still say "Unit test" and "Post-test"; change them to "assessment" while you're there.
- **paper-pilot (WIP):**
  - It adds kit files that main imports but doesn't track (tools_catalog, model_colors, pictures, drawn), so main's build needs them.
  - Render a few sheets and keys across grades before merging.
  - In tools_catalog.py, "Cube net test" is shown to users: say "check" instead.
- **tools-frame (WIP), not ready:**
  - No CSS for `.wy-bar` and `.wy-b`, so the bar is unstyled.
  - The step words reuse `.wy-say`, the class the help pop-up already uses.
  - The icons `download`, `list-ordered` and `pause` are not in vendor/lucide.js, so those buttons show no icon.
  - `winChrome()` still adds Help and Pen to the title bar, so they appear twice.
  - In page-embedded tools, `inkBtn()` still looks for `.wy-mbar`, which no longer exists.
  - Nothing calls `models()` and `touch()` yet; no tool uses `def.controls`, `def.steps` or `def.hideAnswer` yet.

## Picture audit problems that show up in every grade
- The strand-measurement cut-outs are wrong (see above).
- Key answer notes cover the answer boxes or pictures.
- Answers are in one wide box instead of digit boxes.
- Choice boxes stack instead of sitting in a row.

## Test run on main (037a07df; old suites run from e9f5036b^2)
- menus 110/0, lessonlist 2480/0, toolfb 247/0.
- **tools_w0: 12 failed; tools_w1a: 24 failed.** All are the same check: "💬 opens the tool feedback". The new tool feedback form fills its `tool` field with the tool's settings ("Settings: tens: 3 · ones: 12") instead of the tool name. Decide which is right:
  - If the form should name the tool, it's a bug in the tool-feedback merge.
  - If not, update the old suites to the new form.
- The rest of the run is still going; results will be added here.
