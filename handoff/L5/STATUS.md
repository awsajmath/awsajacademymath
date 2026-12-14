# L5 status (job: one pass per problem type, L6 + L5 together)

Started 14 Dec 2026 by the L6 + L5 thread. Branch claude/project-thread-ut1dxd (draft PR 88). Main merged in at 78012b2d60, then 87d3c18a9d.

## Done
| type | entries | lessons | notes |
|---|---|---|---|
| count-sequence | 409 | 94 (all new files in lessons/steps-write/) | the L6 template's problems plus the non-quick problems of the core counting lessons. Opus drafts from BRIEF-nb.md, Fable checked all 409 (math right; 7 wording fixes). check_write and chain.py clean on these files. |

## Found along the way (lesson data, not fixed here)
- About 20 Exit tickets have an empty answer key in their guide data (for example k-count-in-2s exit-0 and exit-1, g1-count-in-3s exit-0 and exit-1, g3-thousands exit-0). The drafts use the answers on each card's own Exit slide.
- k-count-from-20-to-50 ido-1: the "Before 30" box has data-an="30"; the answer text says 29.
- g1-count-objects-to-100-by-making-10s youdo-0, 1, 2: the answer text starts with card text ("1★Count the straws.2 groups of 10...").
- chain.py flags 4 lines in g1-fact-families-addition-and-subtraction-bonds-within-20 (ido-1, youdo-4) that came from main; they read as fact-family lists, not errors, but are worth a look.

## Next
shapes-2d, fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, then the rest of the L6 catalog. Then the Q4 D M S B strip for G4-G5.

## Not run here
steps_write_test and the other browser tests need Chromium, which this environment can't download.
