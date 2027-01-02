# The prompt for audit 3.0
Paste everything below the line.

---
Run audit 3.0 of my Elementary Math site (Pre-K to Grade 5, 952 lessons, for ELL and SPED students in Qatar). The repo is awsajmath/awsajacademymath. This is an audit only: change nothing on the site.

**Before you start, check three things. If one is not true, stop and ask me.**
1. I have told you the tools work is finished and merged.
2. One check of everything together was done after the last merge (all 952 answer slides, every copy of each problem, and the publish check), and what it found was mended.
3. Nothing else is waiting to merge.

**Where everything is.** Pull the latest main. The audit folder is handoff/audit-3. If it is not on main yet, take it from the branch claude/project-thread-p7xlc9: git fetch origin claude/project-thread-p7xlc9, then git checkout origin/claude/project-thread-p7xlc9 -- handoff/audit-3. Read handoff/audit-3/README.md first and follow it. It holds the rules, the reader brief, the scoring, the feature lists, what audits 1 and 2 found, my decisions and the tools. Audit the latest main, never that branch. Write the commit number down and keep to that one version until the end.

**Job 1: check all the new changes for anything.** Run handoff/audit-3/tools/changes.sh to bring the list of changes since audit 2 up to date (78 are listed, more came after). Open what each change touched on the served site and use it like a teacher. Say works, works with a fault, or broken, and look for anything it broke beside it.

**Job 2: check all the same areas as before, with the same scoring.** Same 11 parts, same 9 areas, same 1 to 5 scale, same five whole-site checks. Read all 952 lessons whole, and use every feature, old and new. Show the three audits side by side for every part and area: audit 1 was 3.5, audit 2 was 3.8, and then the new one. Tell me plainly what went up, what went down and why.

**Keep it fair.** Use fresh readers who built none of this. They score before they see an old score. Do not raise a score because work was done. Every serious fault gets a second fresh reader who tries to prove it wrong, and a count of where else it happens. Open the old serious faults again. Do not trust a note that says they are fixed.

**My standing rules**
- Use helpers on Opus 5.6 at medium effort. Step up to high or extra high only if quality falls short. Never use max.
- Pull main first and work on your own branch. Put results only in handoff/audit-3/results, and open a draft pull request. Do not merge or push to main without asking me. Leave steps-guide-guard unmerged.
- The repo is public. Write no names, emails, student information or private links in it.
- Read handoff/PLAN.md and the handoff folder. Do not report my decisions in handoff/audit-3/decisions.md as faults, and do not ask about them again.
- Show a mockup before you ask me about building anything, with before and after side by side, in the site's style. Ask one question at a time, with options and the one you recommend.
- Write to me in short, plain, full sentences.

**Usage.** The last audit used about 10 to 13 million tokens. That is a guess, not a measurement. The check of the new changes may add 1 to 2 million, also a guess. After the first 100 lessons, tell me the real cost so far and what the whole audit will cost, and carry on unless I say stop. Save and push after every part, so that a stop loses nothing. If the budget runs short, finish job 1 and whole parts first, and say clearly what was not checked. Do not give a score to something you did not check.

**At the end give me** the report with the three audits side by side, the list of changes checked, the findings for each part, and the new recommendations with the most useful first. Then ask me about them one at a time. Build nothing until I answer.
