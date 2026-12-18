# Number Fluency, Phase 1 (job M2), 18 Dec 2026

Spec: /mnt/project-files/m-jobs/fast-facts/NUMBER_FLUENCY.md. Pictures: /mnt/project-files/number-fluency/built/.

Built (branch claude/project-thread-set5ph):
- lessons/player/numfluency.js: header button (before Resources), panel (This lesson's mix, Pick skills, Settings, Print), whole class round, one student, recording paper. Loaded by nav.js. The panel lives in a shadow root so the player's .row/.bar/.card rules cannot leak in.
- lessons/player/fluency/<grade>.json + index.json: made by lessons/_kit/build_number_fluency.py from lessons/papers/fluency/<grade>.json (the paper ladders). Re-run it when the ladders change.
- lessons/_kit/check_number_fluency.py: works out every fact again (2,536 facts, 0 wrong).
- No student or class data: only settings in localStorage awsajNF:set; picks in sessionStorage per lesson.

Not in Phase 1: new skills beyond the ladders (time, money, measures), the 22 print page types, the pathway card.
