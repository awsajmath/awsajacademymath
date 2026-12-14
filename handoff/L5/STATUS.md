# L5 status (job: one pass per problem type, L6 + L5 together)

Started 14 Dec 2026 by the L6 + L5 thread. Branch claude/project-thread-ut1dxd (draft PR 88). Main merged in at 78012b2d60, 87d3c18a9d, then 9514c860b1 (after PR 96: lessons/bundles is on main; publish.py --check is up to date, steps-write is not bundled).

## Done
| type | entries | lessons | notes |
|---|---|---|---|
| count-sequence | 409 | 94 (all new files in lessons/steps-write/) | the L6 template's problems plus the non-quick problems of the core counting lessons. Opus drafts from BRIEF-nb.md, Fable checked all 409 (math right; 7 wording fixes). check_write and chain.py clean on these files. |
| shapes-2d | 531 | 179 (137 new files, 42 files with added keys, no key clashes) | the L6 template's problems (many are single shape Warm-ups in other lessons) plus the non-quick problems of the 20 core 2D shape lessons. Opus drafted from the shapes brief, Fable checked all entries (no math or key errors; wording fixes, mostly "vertex" not "corner" from G2, and lines that claimed more about a picture than the key or guide says). Every card or key fault is kept as a "note" on its entry. |

## Found along the way (lesson data, not fixed here)
- About 20 Exit tickets have an empty answer key in their guide data (for example k-count-in-2s exit-0 and exit-1, g1-count-in-3s exit-0 and exit-1, g3-thousands exit-0). The drafts use the answers on each card's own Exit slide.
- k-count-from-20-to-50 ido-1: the "Before 30" box had data-an="30"; fixed to 29 in index.html and sheet.html on the L6 branch (675048d7f6, Tim's yes). sheet.pdf is not rebuilt.
- g1-count-objects-to-100-by-making-10s youdo-0, 1, 2: the answer text starts with card text ("1★Count the straws.2 groups of 10...").
- chain.py flags 4 lines in g1-fact-families-addition-and-subtraction-bonds-within-20 (ido-1, youdo-4) that came from main; they read as fact-family lists, not errors, but are worth a look.

- shapes-2d: about 25 Exit tickets with an empty answer key (the drafts use the guide's answer, with a note). g1-sort-2d-shapes youdo-3 and g1-count-vertices-on-2d-shapes youdo-6 have garbled key text. g2-parallel-and-perpendicular wedo-1: the key's example line (5, 4) to (7, 1) is said to go 3 up, but it goes down. g5-circles wedo-1 and youdo-3: the card text shows only "Complete the table"; the values come from the guide.
- Shape problems whose pictures are not in the card text ("circle A, C and E"): where the guide does not describe the other shapes, the steps give them one shared verdict instead of one each.

## Next
fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, then the rest of the L6 catalog. Then the Q4 D M S B strip for G4-G5.

## Not run here
steps_write_test and the other browser tests need Chromium, which this environment can't download.
