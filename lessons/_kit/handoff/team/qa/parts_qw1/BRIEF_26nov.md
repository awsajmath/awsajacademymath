# qw1 reviewer brief, 27 Nov run (K, QA wave 3 + 26 Nov additions)

Your lessons: lessons/_kit/handoff/team/qa/parts_qw1/wN.tsv (N in your task). None of them has been reviewed before:
do the FULL review (parts_qw1/BRIEF.md + QA_BRIEF.md + QA2.md + QA3.md) AND the 26 Nov additions below.
Repo root /home/user/awsajacademymath, branch qw1 (already checked out; never switch branches).

Changes to parts_qw1/BRIEF.md for this run:
- Scratch dir: /tmp/claude-0/-home-user-awsajacademymath/65cd56cf-5490-5ed9-849e-2583870791ae/scratchpad/qa
- Commit + push helper (serialized, safe to call from many reviewers):
  `bash /tmp/claude-0/-home-user-awsajacademymath/65cd56cf-5490-5ed9-849e-2583870791ae/scratchpad/gitpush.sh "QA qw1: K lessons A, B, C" <paths...>`
  Pass ONLY your def files, your lesson folders (lessons/<slug>/) and your log. Never lessons/index.json or index.html.
  Push after every 3 or so finished lessons and at the end.
- 6 reviewers share 4 CPUs: a render takes 1-3 min. Run qa_lesson.sh in the foreground with timeout 600000.
- Never git add/commit/push/checkout/stash/reset/restore yourself; only the helper.
- If a lesson's def file is shared with a lesson in another part or in qa/r7_fail_ids.txt, edit only the parts of the
  file for your lesson.

## 26 Nov additions (every lesson, every problem) — see QA3.md and lessons/HANDOFF.md "NEW REQUESTS from Tim" 1, 2, 3, 9
1. Visual / concrete support card on EVERY problem: check/prereq, I Do, We Do, You Do, exit, and any Extra-only items.
   `support=dict(concrete=..., visual=..., say=..., ideas=..., tools=[...])` in that problem's guide (lessons._gd, see
   lessons.py line ~364). Most helpers pass **kw through to _gd: add `support=` to the helper call. If the helper drops
   kwargs, rebuild in the def only (e.g. `p["guide"] = lessons._gd(**{...same fields..., "support": ...})`). Never edit helpers.
   Content for K: a hands-on way (counters, cubes, ten frame, fingers, rekenrek, real objects, number track, shapes, cubes
   for length) and a picture way (dots, ten frame drawing, number track, part-whole sketch) for THIS problem with its own
   numbers; teacher words (1-2 short lines); ideas optional. Builds understanding (why), no tricks. Short SPED/ELL wording,
   concrete/visual as 2-4 short numbered steps.
2. Warm-up teacher wording + tools: `L["warm4_guides"] = [_gd(...) x 4]` (from lessons import _gd), one per warm4 box in
   order, set after any finish/upgrade call: intro, steps, point (why), ell, tier2, watch, tools pre-loaded with that box's
   numbers, and a support card.
3. Every tools list (problem tools and support tools) pre-loads that problem's exact values. Use only keys/fields in
   lessons/_kit/TOOLS_SPEC.md and README "Fixed tool list" (check setup keys in player tools*.js if unsure). Fix generic
   or wrong-number tools entries.
4. Practice level: operations problems in warm-ups, fluency and Extra Practice that are NOT today's skill must be from at
   least one grade lower (for K: PK level, e.g. within 5 or 10). Today's skill stays at K level. Replace too-hard items
   (keep answers, slides, strands and notes in step).
5. Long answers: make sure the exact answer text is in the def (`a=`).

Log the additions per lesson, e.g. `- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded`, and each
practice change `- [practice-level] where: old -> new`. Add support, practice-level, tools to the COUNTS line.
After each edit: `cd lessons/_kit && python3 -c "import lessons"` must still work; after your last fix every lesson shows
audit "problems missing something: 0", check_layout 0 FAIL, within K 4 pages / Extra 2 pages.
Final answer: COUNTS line, lessons still failing anything (why), Needs shared fix items. Short.
