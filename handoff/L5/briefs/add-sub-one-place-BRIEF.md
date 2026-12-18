# L5 Write it drafting brief: add-sub-one-place (add or take away in one place)

You write the "Write it" Steps text for problems that add or take away in ONE place: 1 more / 1 less, 10 more / 10 less, 100, 1,000, 10,000, 100,000 more or less, and "342 + 20", "6,347 + 2,000", "8,039 − 30" (one digit in one place). Students are ELL and SPED, K-5, so keep every line short, plain and mathematically correct.

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/add-sub-one-place.md, 278 problems in 40 lessons) plus the non-quick problems of the 15 core lessons (k-1-more, k-1-less, k-1-more-and-1-less, k-1-more-1-less, k-add-or-subtract-1-or-2, g1-10-more-10-less, g1-add-and-subtract-1s, g1-add-and-subtract-10s, g2-add-and-subtract-1s, g2-add-and-subtract-10s, g2-add-and-subtract-100s, g2-find-1-10-or-100-more-or-less, g2-add-10s-across-a-100, g2-subtract-10s-across-a-100, g3-add-and-subtract-1s-10s-100s-and-1000s, g3-find-1-10-100-1000-more-or-less, g4-10-100-1000-10000-100000-more-or-less). Keys that already have a Write it entry are left alone.
- Per problem: q (problem id), part, mode, problem (card text as shown), answer (the answer key), guide (teacher guide note: How to do it, Students say), and the L6 Make it / See it steps.
- Output per lesson: { "<q>": { "goal": "...", "steps": ["...", ...], "why": "...", "say": ["...", ...], "answer": "...", "note": "optional" } }. Keys are the bare problem id ("wedo-1"). JSON, UTF-8, no em dashes.

## Format rules (Tim's standing rules and Ana's decisions)
1. Math correct. Check every number. The final answer is the CARD's answer key. If the card text, the key and the guide disagree, follow the key when it is right and add a "note". If the key is wrong or empty, write the correct answer and add a "note".
2. goal: "We find: ..." or "We decide: ..." in the problem's own words ("We find: 10 more than 32."). Never contains the answer.
3. steps: 2 to 6 short steps, one action each. Plain US English, grade vocabulary, about 12 words a step at most, no rhymes or jingles. Use the problem's own numbers. Never give the answer before the step that finds it.
4. The last step starts with "So" and gives every answer ("So 10 more than 32 is 42."). Several answers (two boxes, True/False lists, choices): one check and one verdict per item, then one So line listing each answer next to its item (Q1).
5. why: one short line saying why THIS answer is right ("Only the tens digit changes: 3 tens become 4 tens."). Never generic.
6. say: the Class echo for the Know it step: 2 to 4 plain chunks, 7 words each at most (numbers and signs count as words), no rhymes. Start from the guide's "Students say" where it fits.
7. answer: one answer sentence in words, the same as the So line.
8. "Tiny says" items: "Tiny is right." / "Tiny is not right." When the card asks to circle True/False or Yes/No: "So circle False."
9. Learn slides and non-problems: skip. A card that is unclear (a table or picture whose numbers are not in the text): write your best entry from the key and guide, say only what they support, and add a "note".
10. Keep the card's own method when it asks for one ("Use base 10", "Jump in 10s", "Use the number line", "Cross out 4 hundreds", "Use the fact 3 + 5 = 8").

## Place value words for this type
- Name the place that changes: "100 more: the hundreds digit goes up by 1." "Only the tens digit changes: 4 tens become 6 tens." The other digits stay the same; say so.
- 1 more / 1 less is the number just after / just before when we count. K: "count on 1" / "step back 1", towers of cubes, the track, the number line. Very short steps.
- 10 more / 10 less: one more ten rod / one ten rod less; on a hundred square one row down / up.
- When a column passes 9 or runs out, say "exchange" (never swap, regroup, trade, borrow, carry): "10 tens are 1 hundred. Exchange 10 tens for 1 hundred." / "There are 0 tens. Exchange 1 hundred for 10 tens." Then more than one digit changes; say which.
- Read the place from the number added: 30 is 3 tens, 400 is 4 hundreds, 2,000 is 2 thousands. Write numbers of 4 or more digits with commas (6,347).
- Number lines: "Start at 270. Jump 6 tens: 280, 290, 300, 310, 320, 330." Count the jumps.
- Inverse checks where they help: "Check: 245 + 30 = 275."
- Word problems: read the story, choose add or subtract, work in the one place, answer in words with the unit (riyals, stickers, cakes).
- Use "ones, tens, hundreds, thousands, ten thousands, hundred thousands"; "digit"; "place"; "increase / decrease" only where the card uses them.

## QC (self check, done for every entry)
Math and every number; answer matches the key; no give-away in the goal or early steps; form rules above; plain ELL/SPED wording; claims about pictures backed by the key or guide.
