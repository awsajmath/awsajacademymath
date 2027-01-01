# Reader 1 progress
Round 1 done: lessons 1 to 34 of list1.txt, all read whole. Next: lesson 35. Left: 329 lessons.
Also done: 02a working version, 8 review days, open list items of these grades.
Averages (34): ease 4.91, visual 4.38, teaching 4.76, coherence 4.50, steps 4.18, ell 4.35, accuracy 4.79, talk 4.50. All: 4.55.
Faults: 1 serious, 14 medium, 62 small.
Patterns (lessons):
- Answers slide: Guide talks about a problem that is not there, or has a cut or wrong number (6): g1-divide-by-5, g1-add-two-2-digit, g1-mixed-addition, g1-language-of-position, g1-make-equal-groups, k-compare-mass (small).
- Steps picture shows a later or other answer than the words (5): g1-find-a-third, g1-language-of-position, k-fact-families, g1-find-three-quarters, k-subtract-ones.
- Pictures too small with empty room (6): k-sort-3-d, k-heavier exit, pk-shapes, pk-find-9-and-10, k-20-30, k-equal-parts.
- Whole problem at the top of the Steps ends empty or wrong (2): g1-count-on-to-120 slide 19, g1-10s slide 34.
Scripts in results/work1: nx.sh SLUG (wait and print text), big.sh SLUG:SLIDE[:steps-key], add.py (adds lesson lines), clip.js FROM TO (finds Steps pictures cut off; the first step is often cut on purpose, so look at the last step). Round 1 clip.js result: clip-1-34.txt, only k-sort-3-d-shapes is a real fault.
Note: the Guide lines in slim/ are not always what the screen shows. Check Guide faults with one.js.

## Round 2
State: lessons 35 to 125 read whole and written (reader1.jsonl has 125 lines). Last lesson read: 125, k-fact-families-addition-facts. Next: 126.

Round 2 averages (91 lessons): ease 4.99, visual 4.37, teaching 4.59, coherence 4.62, steps 4.52, words 4.51, accuracy 4.98, talk 4.75. All 4.66.
All 125: 4.63. Faults: 4 serious, 38 medium, 282 small.

Serious:
- pk-build-numbers-beyond-10-14-20: Steps of slides 8, 9, 12, 14. The yellow tower of 10 is not on the screen.
- pk-find-9-and-10: Steps of slide 11. The domino card is cut in half, and the count numbers are not on the dots. Missed in round 1; I changed the scores (steps 5 to 2, visual 5 to 3).
- g1-count-in-2s-5s-and-10s: Steps of slide 8 count back to -8.
- k-sort-3-d-shapes: slide 9 (round 1).

Script checks over all 363 lessons:
- asks.js reads the text of all Steps on the page (6,184 in core and extra slides). Only 1 goes below zero. No other wrong number sentence, apart from mistakes shown on purpose.
- clip4.js looks for pictures cut off in the last step. It is not finished; clip-done.txt has the lessons done. Run it again and it goes on.
