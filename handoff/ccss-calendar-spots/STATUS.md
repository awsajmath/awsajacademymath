# Off-Common Core calendar spots (Tim, 21 Dec 2026)

Found by the Number Fluency CCSS audit (20 Dec). Tim chose on two cards (21 Dec): move the lessons to Enrichment, their days become support (catch-up) blocks.

| Spot | What | Done |
|---|---|---|
| G1 weeks 6-8 | Add two 2-digit numbers (not across / across a 10), Mixed addition and subtraction: Grade 2 work (2.NBT.B.5), tagged 1.NBT.C.4 | Off the G1 calendar on all pacings, review copies too; on the G1 Enrichment list (2.NBT.B.5); CCSS map and Units tab updated |
| G3 week 10 | 11 and 12 times-table lessons, tagged 3.OA.C.7 (which stops at 10 x 10) | Same, G3 Enrichment list ("not CCSS") |
| G4 decimals to 3 places | Not a real spot: the G4 calendar stops at hundredths. The flagged lessons (g4-* folders) are in the G5 calendar, on grade (5.NBT.A.3, 5.NBT.B.7) | No change |

How: `lessons/_kit/ccss_calendar_spots.py` (lock_pacing.py REMOVE machinery + Enrichment + CCSS map). Safe to run again.
Then: build_sequence.js, testdays/sync_domain_tests.py (0 weeks changed), build_unit_map.py, assess/sequence.py.
Rebuilt: G1 Addition and Subtraction and G3 Multiplication and Division A unit tests; quiz-g1-* and quiz-g3-* weekly quizzes
(G1 Essential W06, G1 Standard W08, G3 Essential W11 now have no new lesson, so no quiz); G3 Operations domain exam (no 11/12 items).
Gates 0 FAIL. Other G1/G3 unit folders that rebuilt with only unrelated drift (name changes) were reverted to keep this change small.
Not changed: Intervention pathway, pathway quizzes and the restored strand placement tests (they follow the pathway, not the calendar).
Mockups and built before/after: /mnt/project-files/ccss-calendar-spots/.
