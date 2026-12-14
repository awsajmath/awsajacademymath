# Know it lines for existing Write it data

You add two fields to every problem entry of some lessons of a K-5 US math site (CCSS; ELL and SPED students):
- "say": the Class echo for the Know it step. An array of 2 to 4 short chunks, MAX 7 words each (count numbers, +, −, ×, ÷, = as words), plain US English, no rhymes or jingles. "groups of" never "lots of"; "jump" never "hop". The teacher says a chunk, the class says it back. Start from the lesson guide's Class echo / ELL "Students say" where it fits this problem; fix it where it breaks a rule. Example: ["4 groups of 8.", "Count in 8s.", "That is 32."] or ["The whole is 10.", "One part is 6.", "The other part is 4."].
- "answer": one answer sentence in words, matching the entry's So line and the card's answer (e.g. "There are 4 bags.", "6 × 5 = 30."). For several answers, one sentence listing them.

Input:
- The Write it data, read only: /home/user/awsajacademymath/lessons/steps-write/<slug>.json ({q: {goal, steps, why}}). The math and the method there are already checked: the say must use the same method and numbers, and answer must agree with the last ("So") step.
- The card/guide dump: /mnt/project-files/large/L5/write-it/tta-today/<slug>.txt (for the 3 make-10 lessons g1-add-across-a-10, g1-add-by-making-10, g1-subtract-across-10 use /mnt/project-files/large/L5/write-it/make-10-to-add-TODAY.txt). GUIDE has the class echo.

Output: /mnt/project-files/large/L5/write-it/know/<slug>.json = {q: {"say": [...], "answer": "..."}} with exactly the same keys as the data file. Do not edit any other file. /mnt/project-files is a network mount: create the folder if needed, write each file once, re-read it about 10 seconds later to check it parses and has every key. Check with a script that every say chunk is at most 7 words and there are 2-4 chunks.

Reply: lessons done, entry count, and anything odd (one line each).
