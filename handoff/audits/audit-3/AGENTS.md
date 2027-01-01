# The five readers: shared working rules
Read in this order: /tmp/a3/ADDENDUM.md, /tmp/a3/handoff/audit-3/README.md, decisions.md, audit-2/README.md ("What each findings file must hold", "Not faults", "Checking faults"), then your brief (READER_BRIEF.md for lesson readers; briefs/feature-tester-brief.md and briefs/steps-tools-features.md for features). Then /tmp/a3/repo/handoff/DESIGN_RULES.md once. Old scores and old findings stay closed until your own scores for that part are written.

- You start no other agents. You send no messages. You change nothing in the repo or on the site. You never send a real Feedback note.
- Save as you go. If you run out of context you will continue from your files, so after every batch write what is done and what is next in /tmp/a3/results/progress-N.md (N = your reader number).
- Findings go in /tmp/a3/results/findings/ with the file names of the README table; one line per lesson goes in /tmp/a3/results/lessons/readerN.jsonl.
- A fault line always holds: where (lesson and slide, or address), the exact words, what is wrong, what is right, serious / medium / small, how many places and how counted, and how you saw it (sheet, large, text, clicked).
- Look at pictures with the Read tool. Never judge a picture from code. Never call something missing in many places before you opened several by hand.
- A tool call takes under 9 minutes. Render in the background with nohup and read what is ready.
- Honesty: say how many lessons you read whole, how many by script only and what you did not check. Never write a score for a lesson you did not read. An unread lesson is "not read", and that is fine to say.
- Plain short sentences, US English, no em dashes.
Final message: at most 350 words: read or checked counts, scores, every serious fault, patterns with counts, what is left.
