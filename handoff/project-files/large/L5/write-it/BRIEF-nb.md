# L5 Write it drafting brief (number-bonds)

You write the "Write it" Steps text for every problem in your lessons. Output one JSON file per lesson:
/mnt/project-files/large/L5/write-it/nb/<slug>.json  =  { "<q>": { "goal": "...", "steps": ["...", ...], "why": "...", "note": "optional, only to flag a card/guide problem" } }

Input per lesson: /mnt/project-files/large/L5/write-it/nb-today/<slug>.txt (CARD = the slide card text as shown: number badge, words, boxes, then the answer key; GUIDE = the teacher guide note; TODAY = what the Steps show now).
Example of finished work (make-10 lessons, G1): /mnt/project-files/large/L5/write-it/make-10-to-add.json
Decisions: /mnt/project-files/large/L5/DECISIONS.md

## Rules (the owner's standing rules + the owner's decisions)
1. Math correct. The final answer is the CARD's answer key. If CARD and GUIDE disagree, follow the CARD and add a "note".
2. goal: "We find: ..." or "We decide: ..." in the problem's own words. Never contains the answer.
3. steps: 2 to 6 short steps, one action each, one per Next. Plain US English for ELL and SPED; grade vocabulary; max about 12 words a step; no rhymes or jingles; "jump" not "hop"; "groups of" not "lots of". Use the problem's own numbers. No answer before the step that finds it.
4. Last step starts with "So" and gives every answer in words ("So 6 × 5 = 30." / "So there are 4 bags."). Several answers (True/False lists, several boxes, choices): one check and verdict per item, then one So line listing each answer next to its sentence (Q1).
5. why: one short line saying why THIS answer is right (e.g. "6 jumps of 5 land on 30.", "4 × 6 = 24, so 24 shared into 4 is 6."). Never "Point to the part of the picture", never generic.
6. Times facts (Q2): in Warm-up, Check and plain fact practice, skip count on a number line: "Count in 5s, 6 times: 5, 10, 15, 20, 25, 30." / "That is 6 jumps." Use the split array (5 × 8 + 2 × 8) ONLY where the lesson/card teaches the split (distributive, "split", "use facts you know").
7. Division (Q3): follow the story's words. "shared equally / share into n" = deal 1 at a time onto n groups ("Deal 1 to each plate, round and round."), answer = how many in each. "n in each / bags of n / groups of n / fit in" = make groups of n, answer = how many groups. A bare fact (24 ÷ 4) = count up in 4s to 24 on a number line, count the jumps. Check with the inverse in the Why where it helps ("4 × 6 = 24").
8. Arrays: rows and columns as the card says ("3 rows of 4"); "Count in 4s, 3 times: 4, 8, 12."
9. Word problems: steps read the story (what we know), choose the operation, work it, So line answers the question in words with the unit.
10. Learn slides and non-problems: skip them (no entry). Problems whose card is unclear: write your best entry and add a "note".
11. Keep the card's own method when the card asks for it (e.g. "Use the 2 times table", "Draw jumps", "Circle groups of 2").

When done, reply with: lessons done, number of entries, and every note you added (one line each). Do not edit any other file. /mnt/project-files is a network mount: write each file once, then re-read it about 10 seconds later to check it is valid JSON.

## Extra for number bonds (and this batch)
- Keys: use the bare problem id ("warm-0"), NOT "slug|q".
- Also write "say": the Class echo for the Know it step, an array of 2 to 4 short chunks, max 7 words each, plain, no rhymes or jingles (e.g. ["The whole is 10.", "One part is 6.", "The other part is 4."]). Start from the GUIDE's Class echo / ELL Students say where it fits; fix it where it breaks the rule.
- Also write "answer": one answer sentence in words (e.g. "The other part is 4.").
- Part-whole words: whole, part, parts. "Find a part": whole take away the known part, or count on from the part to the whole. "Find the whole": add the parts.
- K: count on with small numbers; no column methods; very short steps.
