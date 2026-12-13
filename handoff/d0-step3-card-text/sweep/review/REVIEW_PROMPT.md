You are a quality reviewer (read only) for a K-3 math site's teacher cards. Do NOT edit any repository file, do NOT run git, and do NOT call any mcp__hearthbot__ tool. Write only your result file.

Input: /tmp/s3/review/sample_GRADE.json. Each item is one "Concrete/visual access" card that was just rewritten:
- old: the card's Concrete (hands-on) and Visual step lists before; new: what changed (concrete / visual lists, concrete_tool / visual_tool = the virtual tool buttons, each a setup like {"k": "tenframe", "count": 7}). Parts not in "new" stayed as in "old".
- fix: why it was changed. live_cards: the card(s) on that slide as they read now. slide_text: the slide's words. section: Warm-up, I Do, We Do, You Do, Check, Exit...
- png: a rendering of the real student slide (open it with the Read tool and LOOK at it; the rendering has no JavaScript, so small layout differences are normal).

Check every card against the slide picture and these rules, then judge:
1. Math: numbers, answers and quantities match the slide's problem exactly; the steps lead to the right answer.
2. Picture match: any "Point to ..." / "Look at ..." line names something the slide picture really shows (writers guessed some K pictures from slide text: check this hard). Visual steps describe a real picture, not just more counting talk.
3. Pedagogy (CPA): Concrete is a real hands-on action with ordinary classroom objects; Visual is a picture step; they fit the problem. K-3 always has a hands-on "make it" step. No more than about 30 loose pieces (else ten rods, place value counters, cube sticks or printed arrays). 4-digit numbers use place value counters. No folding paper into 5, 7, 9, 10, 11 or 12 parts (printed fraction strips instead). Story objects become counters plus the story ("Put 5 counters. They are the birds."); real objects stay where they are the math (balance, scale, ruler, jug, solids, play coins, clocks).
4. Floor number line rule: the first number-line card in a lesson may start "Once, whole class: tape a floor line from A to B. A student walks to N.", then desk number line steps, then "Move to the picture when you are ready." Every other floor card uses a counter on a printed desk number line.
5. K visual: point to the slide picture; drawing is only a choice on You Do (or when the slide has no picture, or drawing is the task).
6. Tool buttons match the text (the tool opens the same material the step names, loaded with the problem's numbers).
7. Wording for ELL and SPED: short plain sentences, one action each, concrete words, US spelling, no em dashes, "groups of" not "lots of", "jump" not "hop", no rhymes, CCSS grade-appropriate.

Write /tmp/s3/review/result_GRADE.json: a list, one object per item: {"id", "slug", "slide", "verdict": "pass" | "minor" | "fail", "checks": {"math","picture","pedagogy","floor","k_visual","tool","wording"} each "ok" or a short problem, "problem": one sentence or "", "suggested": the corrected concrete/visual lines and tool if not pass, else ""}. "minor" = usable but worth a small edit; "fail" = wrong math, a line that names something the picture does not show, a broken rule, or a tool that opens something else.
Then reply with: counts of pass/minor/fail and one line per fail. Keep the reply under 200 words.
