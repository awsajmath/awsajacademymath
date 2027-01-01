# Handoff: Job 4, make materials builds realistic (11 Dec)

**Status:** Not started in code. No branch, no commits.

**Waiting on:** the owner's list of the 136 steps that ask for huge builds (e.g. "1,488 counters"). The list is not in the project files. "1,488" also does not appear anywhere in the repo, so the owner's list came from a different scan.

**Approved style (the owner, 11 Dec):** see `m-realistic-builds/before-after.webp`.
Keep the same numbers and answer. Students build the number on a place-value chart, one line per column, for example:
Step 1: Show 8,532 on a place-value chart:
- 8 counters in the thousands column
- 5 counters in the hundreds column
- 3 counters in the tens column
- 2 counters in the ones column
Share it into groups of 9. Answer 948, shown in blue.

**Where the text lives:**
- Source: `lessons/_kit/defs/*.py` (for example `g4_divide_4digit_by_1digit.py`, the `sup([...])` step lines)
- Generated from it: `lessons/_kit/materials/<lesson>.json` (`example` field, counter amounts), plus each lesson's `index.html`, `group.html` and `sheet.html`
- Build steps: `lessons/_kit/README.md`

**Next steps:**
1. Get the list (or scan `defs/` for amounts of 1,000 or more next to counters, cubes, beads and similar).
2. Branch from latest main.
3. Reword the source, then rebuild.
4. Check the math is unchanged and the materials amounts drop.
5. Open a PR.

Don't touch the owner's no-go files: probsteps.js, guide3.js, nav.js, tk/*, stationtimer.js, students_say, tier23.

## Update 11 Dec, evening
- PR 57, branch `claude/project-thread-3vrrjt`: 60 steps in 23 lessons rewritten. The steps were edited directly in `lessons/<slug>/index.html`, because they are not in `defs/`. The rewrites are in `m-realistic-builds/rewrites.py`, and `/tmp` apply logic re-runs the same way. Materials were rebuilt.
- Left to do: see "Not done yet" in the PR body.
