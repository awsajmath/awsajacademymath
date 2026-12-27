# Give every first-three tool its Show me steps (Tim: a Best tool must work through its problem step by step)

Repo: (the repo root) (`R`). You write ONE file: `R/lessons/_kit/gaps/<NAME>.js`, for the problems in `WORK/w/<NAME>.txt` (readable) = `WORK/w/<NAME>.json` (for the checker). Change nothing else in the repo, do not commit, post nothing, start no agents.

Each problem line: `lesson|problem`, its words, `K:` the answer key, `HAS:` tools that already work (with their last words, so you know the right answer and the lesson's way), `NEED:` tools that open with no steps, `+n`: the row has only 3-n tools.
For every NEED tool write one of (read lessons/_kit/gaps/dsl.js, 30 lines):
- `put(id, 'tool', work)` steps for the tool itself. Use it when the tool can honestly show this problem (counters, ten frame, equal groups, part-whole, bundles, number track, bar model ... can show most number problems).
- `swap(id, 'tool', 'newtool', work)` when the tool does not suit the problem (a times chart on a clock question). The new tool must fit, must not be in the row already, and must be a real tool name (grep the names in lessons/player/tk/names.js).
- (`bars` now makes fraction bars. In `cards`, keep `<` outside `*...*`.) Earlier files in lessons/_kit/gaps (a1.js to a6.js) hold good builders for these kinds of problems: grep them for your kind (`grep -n "const .* = (" a3.js`) and copy the builder instead of writing a new one.
- `off(id, 'tool', 'why')` only when nothing fits.
For `+n` write `add(id, 'newtool', work)` n times. Leave a row at 2 when no third tool truly fits.
Two tools of one row must not show the same picture with the same words: show the idea each tool is for.

`work` = a drawing in steps. The kinds, all drawn already (read the comment at the top of each file, then copy real examples from its table):
- `cnt(eq,S,why,echo)` counters, frames, things, hands, number track: tk/extra_a_count.js. Marks in words: {given} [on the way] *answer*
- `bx(eq, [words,pic], ...)` sticks and bundles (`cubes(...)` the same with cubes), towers, plates, bars, money, part-whole, track, lines of words: tk/extra_b_groups.js. Marks: {given} ~on the way~ [answer] *bold*; the last step's words end with `|| why | class echo`; eq has the answer in [ ]
- `paper(C,R,eq,S,why,echo,o)` squared paper, arrays, shapes, areas, graphs; `bars(rep,eq,S,why,echo)` fraction bar, line, grid, circle: tk/extra_c_parts.js. Marks: ~given~ _on the way_ *answer*
- `work('scene'|'face'|'jugs'|'strips'|'pans'|'dial'|'map', {...})` shapes, clocks, jugs, lengths, balances, scales, maps: tk/extra_d_shapes.js
- `cards(eq,S,why,echo)` number cards: tk/extra_e_last.js. `work('table',{head,rows:[['a','b@2']],hl,say:[...],eq})` a table (see tk/datatable.js); `work('boxes',...)` sorting (tk/sorter.js)
(tk = R/lessons/player/tk.) Write small builder functions at the top of your file for the kinds of problem you meet: one function covers many problems. That is how you go fast: a family of 20 problems should be 20 short lines.

Rules for the steps: 2 to 5 steps, one idea each, at most about 12 to 16 short words a step. Simple words for ELL and SPED students, US words and spelling, math correct. The picture changes every step and shows what the words say. The problem's OWN numbers. The last step says the WHOLE answer of the key (every number, yes / no / true / false). A short Why, and a plain Class echo of at most 7 words. "Find 3 ways": show ways one by one (all of them if the key lists them), else end with "Now find another way." No jokes, no decorations.
You cannot see the slide's picture; HAS and K tell what it shows. If you cannot be sure what the picture shows, do not invent it: say only what the words and the key say.

Check (fast, run it often, after every 25 to 40 problems):
`cd R && node lessons/_kit/gaps/check.js WORK/w/<NAME>.json lessons/_kit/gaps/<NAME>.js --shot WORK/w/<NAME>-shot`
It lists steps that do not draw or do not say the whole answer; look at the picture sheets (6 problems each) with Read: look at 1 sheet for each builder, not at all of them. `--only text` checks part. Fix until every ✗ is gone or is a false alarm you have read.
Order: We Do, You Do and exit problems first. Work through your whole list. Do not stop early, do not write a plan first. Keep output short: write the file in pieces of about 40 problems.
Last message, under 120 words: how many put / swap / add / off, false alarms left, problems whose answer key or words look wrong.
