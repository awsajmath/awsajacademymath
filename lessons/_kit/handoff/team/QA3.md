# Content QA wave 3 (25 Nov) — same as QA2.md, with these changes
Follow QA2.md fully (read it first), with:
- Your grades and branch are in your task. Skip lessons listed in qa/qa1_log.md or qa/qa2_log.md as reviewed.
- SKIP every lesson in qa/r7_fail_ids.txt (the round 7 session owns those). Do not edit renderer files.
- Slash fractions: change any a/b fraction shown to students into a stacked fraction in the defs (use the kit's
  stacked-fraction helper, see how other defs do it). Never change a fraction that is already stacked.
- Push your branch after every ~10 lessons reviewed (commit defs, lesson folders, your log), so the lead can merge and
  publish them. Never commit lessons/index.json or index.html.
- Use subagents in parallel (each owns separate lessons) to go faster. Work until every lesson in scope is reviewed.

## Added 26 Nov (Tim's requests, lessons/HANDOFF.md 1, 2, 3, 9): do these for every lesson you review
- Visual / concrete support card for EVERY problem (warm-up boxes, check, I Do, We Do, You Do, exit, Extra
  Practice): `_gd(..., support=dict(concrete=..., visual=..., say=..., ideas=..., tools=[...]))` (see lessons.py _gd).
  A hands-on way and a picture way to do THIS problem, for students not getting pen and paper; teacher words; builds
  understanding (why), no tricks; short SPED/ELL wording.
- Warm-up teacher wording + tools: L['warm4_guides'] = [4 x _gd(...)], one per warm-up box, each with tools.
- Every problem's tools pre-load that problem's values (e.g. {"k": "placevalue", ...the exact number}); check the
  tool's setup keys in lessons/README.md / player tools*.js.
- Practice level: operations problems in warm-ups, fluency and Extra Practice are from at least one grade lower;
  the lesson's own new skill stays at grade level. Fix too-hard practice items.
- Long answers (millions, 3-place decimals): the round 7 renderer sizes boxes from the answer; just make sure the
  answer text is in the def so it can.
Lessons in qa/r7_fail_ids.txt: still skip the review, the round 7 session owns them.
