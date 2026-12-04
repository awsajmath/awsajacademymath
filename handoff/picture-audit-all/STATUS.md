# picture-audit-all: status

## Done
- All 7 grades audited by eye (report only, no site files changed): PK4 110/110, K 119/119, G1 128/128, G2 149/149, G3 144/144, G4 150/150, G5 135/135 lessons, plus all assessments and keys (earlier pass). Each grade's report is on its own branch: picture-audit-<grade>, handoff/picture-audit/<GRADE>.md.
- handoff/picture-audit/SUMMARY.md: counts by grade, severity and fault type (3,546 rows: 80 wrong, 1,310 misleading, 2,156 cosmetic), 8 shared patterns, hands, questions for Tim, and 88 example crops.
- Example crops: handoff/picture-audit/examples/<grade>/ (README in each).

## Limits
- No-writing pop-ups/boards were opened on screen only in the first 73 PK4 and first 29 G1 lessons; G2's second pass checked them from board data.
- Grade 1 counts are lesson rows; its assessment faults are notes in G1.md.

## Tests
- No site files changed, so no site tests were run.

## Questions for Tim (see SUMMARY.md)
1. Fix the 8 shared patterns once in shared code first (recommended: yes; start with lost < > signs and lost fraction bars).
2. Fix the 80 "wrong" rows as the first batch (recommended: yes).
3. Use the example crops as the per-grade before/after sample (recommended: yes).
