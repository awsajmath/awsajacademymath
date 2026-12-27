# Audit 3.0: start here
The third full audit of the Elementary Math site (Pre-K to Grade 5, 952 lessons). **Audit only: change nothing on the site.** This folder is not published. The repo is public, so write no person's name, email, student name or private link here. Say "the owner".

The owner's ask, 26 December: "new audit needs to 1. check all new changes for anything and 2. check all areas as before, it will be audit 3.0, and I want all the same scoring to see if we went up."

## When it may start
All three must be true. If one is not, stop and ask the owner.
1. The owner says the tools work is finished and merged.
2. One check of everything together was done after the last merge, and what it found was mended. That check is: the answer slide check over all 952 lessons (`lessons/_kit/slide_check.js`), the copy check (`lessons/_kit/check_copies.py`), and `python3 lessons/_kit/publish.py --check`. How to run each is at the top of its file.
3. No other work is about to merge.

Then write the full commit number of main into `results/VERSION.txt`. Everybody audits that one version to the end.

## What is in this folder
| File | Use |
|---|---|
| `changes-since-audit-2.md` | Job 1: every change since audit 2. Bring it up to date first with `tools/changes.sh` |
| `new-features.md` | The parts that are new since audit 2 (F95 and up). Graded like the others |
| `features-audit-2.md` | The 94 features of audit 2 (F01 to F94). A name in brackets is a private note you cannot open: read the pull request instead |
| `decisions.md` | What the owner has decided. **Never report these as faults, and do not ask again** |
| `READER_BRIEF.md` | Give this to every lesson reader, word for word |
| `briefs/` | Briefs for the Steps, tools and feature testers, and extra reading rules |
| `audit-1/README.md`, `audit-2/README.md` | The scale, the nine areas, the layout of a findings file. These rules still hold. This file wins where they differ |
| `audit-1/`, `audit-2/` findings, recommendations, lists | What was wrong before. Audit 2's recommendations have the owner's answer beside each |
| `scores-1-and-2.md` | Old scores. **Closed until you have written your own** |
| `tools/` | The scripts. `tools/setup.sh VERSION` first |

## Set up
    git fetch origin main
    bash handoff/audit-3/tools/setup.sh "$(cat handoff/audit-3/results/VERSION.txt)"
    export NODE_PATH=$(npm root -g); cd /tmp/a3

The published copy is then at http://localhost:8123, packed as on the live site. It needs about 6 GB, node with Playwright and Chromium, and python3. If you audited another version on this machine before, remove that work folder first (`git worktree remove /tmp/a3/repo`, then `/tmp/a3/site`).

| Tool | What it does |
|---|---|
| `LIST=file W=6 node rv3.js` | Contact sheets and words of whole lessons, into `run1/`. One lesson alone takes about 50 seconds, a long list about 9 seconds a lesson. About 100 lessons a run |
| `node one.js SLUG SLIDE one/NAME.png answers` | One slide large. Add `steps:wedo-0` for its Steps |
| `node tools_all.js LIST OUT.jsonl 4` | Plays every Best tool to its last word and judges it. About 15 seconds a lesson |
| `node steps_f3.js LIST OUT.jsonl 4` | Clicks every Steps to the end. About 17 seconds a lesson |
| `lib.js`, `helprun.js` | Open any page at board, Chromebook or iPad size. `cut()` lists buttons out of sight. `helprun` follows every Help |
| `ax.js`, `ax-slides.js` | Accessibility scan. First `npm install axe-core` in /tmp/a3 |
| `meas.js`, `cnt.js`, `samp.js`, `ana.py` | Type sizes, lessons per pacing, answers hidden until Show answer, joining results |

**Traps that cost us time**
- Always open a lesson with `?layout=aplus&bar=simple&stems=auto`. Without it you see an old layout.
- Wait 3.8 seconds after Show answer. A picture still moving is not a fault.
- `rv3.js` runs timers 6 times faster, so Help lying over the Back button on its sheets is a false alarm.
- "Find all" problems keep one empty box on purpose. Their answers are in the green bar.
- Before you say a tool has no Show me, or that something is missing in many places, open 20 of them by hand. A script of audit 2 reported 1,324 missing that were there.
- Many old tests fail for reasons known before. Run a failing test on audit 2's version too, before you call it a new fault.
- The copy check can miss a mistake in newly written Steps and Guide notes. Read those by eye.
- Printed teacher guides and training pages may still show old screens. Check their pictures against the site.
- Do not send a real Feedback note. Do not play sound on the owner's computer or make groups in their browser.

## Job 1: check all the new changes
For every row of `changes-since-audit-2.md`: open what it changed on the served site, use it as a teacher would, and look beside it for something it broke. Look at 3 places or more for a small change, and at 1 lesson in 20 (at least 20) for a change over many lessons. Read the pull request to learn what it promised.
Write `results/changes-checked.md`: PR | promised | works / works with a fault / broken | what you opened | fault and where | serious, medium or small.
Look hardest at the changes over whole grades: finished answer pictures, tool colors, Show me steps, exit tickets that ask the whole goal, new numbers in the slide, mixed review days and Extra Practice in star order. Several of them touched the same slides.

## Job 2: the same audit again
The same 11 parts, 9 areas, 1 to 5 scale and five whole-site checks. Every one of the 952 lessons is read whole. Every feature F01 to F94 and every new one is used, and gets works / works with a fault / broken and its area scores.

| Reader group | Lessons read whole | Parts | Files in `results/findings/` |
|---|---|---|---|
| 1 | pk-, k-, g1- | 2 and 4 for these grades | 02a, 04a |
| 2 | g2-, g3- | 2 and 4 for these grades, the lesson player, Hear it | 02b, 04b, player, hear-it |
| 3 | g4-, g5- | 2 and 4 for these grades, lesson timing, fast finishers, all challenge problems | 02c, 04c, timing, fast-finishers, challenge |
| 4 | | 5 Steps, 6 Show me, 7 Tools, problems with no tool | 05, 06, 07, no-tool |
| 5 | | 3 Intervention, 8 Number Fluency, 10 Papers, 11 Assessments, do the tests work | 03, 08, 10, 11, tests-work |
| Lead | | 1 Site, 9 Teacher support, Qatar, speed, second looks, joining, report | 01, 09, qatar, speed |

**Rules that keep the scores fair**
- Readers are fresh: they built none of it. They get their brief and their lessons, not the old scores.
- Old findings files hold old scores too. Score your part first, then open them and check each old finding again.
- Write your score before you open `scores-1-and-2.md`. Then say what moved it, with an example. A score may go down.
- Do not raise a score because work was done. Score what a teacher and a student meet today.
- The lead checks 1 in 10 of each reader's scores by eye, so all readers score alike.
- Every serious fault gets a second look by another fresh reader who tries to prove it wrong. Search for the same fault everywhere and give the count.
- Open every old serious finding of audit 1 and 2 again and say fixed, partly or not fixed. Do not trust a note that says it is done.
- Look at every window at 1920 x 1080 and 1366 x 768. The school uses Promethean boards and HP computers.

## What to hand over
Write only in `handoff/audit-3/results/`. Save and push after each part, so a stop loses nothing.
1. `report.md`: the result in five lines, then the table with **audit 1 (3.5), audit 2 (3.8) and audit 3 side by side** for every part and every area, what went up, what went down and why.
2. `changes-checked.md` (job 1).
3. `findings/`, one file per part, in the layout of `audit-2/README.md`.
4. `recommendations.md`: new ones only, most useful first, each with who it helps, size, what could go wrong, and a small first version.
5. `mockups/`: before and after side by side, in the site's own style (`handoff/STYLE_GUIDE.md`), for each recommendation that needs the owner to choose. Few and small: 300 KB each at most.

The owner then answers the recommendations one at a time. Nothing is built before that.
