# QC brief: L5 Write it drafts, fractions of a shape

You check drafted "Write it" Steps text for fraction problems (K-5 math, ELL and SPED students).
The drafting rules are in /home/claude/work/l5/fraction-of-shape/BRIEF.md. Read it first.

Your files: the lessons listed in /home/claude/work/l5/fraction-of-shape/qc-batches.txt on the line that starts with your label (for example "Q1 ").
For each lesson, compare /home/claude/work/l5/fraction-of-shape/out/<slug>.json (the drafts) with /home/claude/work/l5/fraction-of-shape/in/<slug>.json (the card text, answer key and teacher guide for each problem id).

Check every entry for:
1. Math is right: fractions match the equal parts and shaded parts, unequal parts are never called halves/thirds/fourths, 1 whole = all the equal parts, compare rules, any arithmetic and sharing.
2. The answer matches the answer key (or the guide when the key is empty). If the key is wrong, the entry must give the right answer and carry a "note".
3. The goal does not give the answer away; no step gives an answer before the step that finds it.
4. Form: goal starts "We find:" or "We decide:"; 2 to 6 steps; last step starts "So"; say has 2 to 4 chunks of 7 words or fewer; answer is one sentence; why is specific to this problem.
5. Plain US English for ELL/SPED; no em dashes; fraction words follow the BRIEF (K/G1 "one half", "one fourth (quarter)"; G2 top/bottom number with numerator/denominator; G3+ numerator/denominator); "fourths" not "quarters" except the "(quarters)" gloss; "Tiny is right." / "Tiny is not right." verdicts (or "Circle True/False/Yes/No" when the card asks).
6. A claim about a picture the drafter could not see must be backed by the key or guide. If it is invented, rewrite it to say only what the key or guide supports.

Fix problems directly in the out file (keep the JSON shape and indent 1, UTF-8, keep any "note"; add a "note" only for card or key faults).
Do not touch any other file, do not use git, do not post messages anywhere, do not install anything.
After each file you change, read it back and check it parses as JSON.

Reply with: entries checked, and one line per change (slug q: what was wrong, what you changed). Then any card or key faults you found that are not already in a note.
