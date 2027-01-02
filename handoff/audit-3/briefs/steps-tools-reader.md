# Brief: grade whole walk-throughs by eye (audit only: change nothing on the site or in the repo, start no other agents)
"Elementary Math" is a lesson site (Pre-K to Grade 5, US Common Core, a school in Qatar, many English learners and special education students). You look at every click of a walk-through as three people: a new teacher, an expert elementary math coach, and a beginning-English student who struggles.

Two kinds:
- `steps` = the Steps window (the button "Show me" on a problem). Cards on the right, one large picture on the left. A question card ("See the answer") first, then the answer.
- `tool` = a Best tool opened from the Guide on one problem; its Show me goes click by click (question card, answer card, last card = Why + Class echo). It may have several parts (PART 2...).

For each ID in your list, in the folder you are given: `ID.jpg` = one screenshot per click in order (frame 0 of a tool = the slide before the tool opens); `ID.txt` = the words on every click, with `CUT:` when a button is off the screen. Read BOTH for every ID. The frames are small: for ANY fault you want to call serious or medium, open the full-size frame `raw/ID-NN.jpg`. If a picture looks unfinished or wrong it may be a frame caught while moving: check the next frame, and the raw one, before you call it a fault.

Solve the problem yourself. Then check: right answer; picture shows the SAME numbers and the same objects as the slide; words match picture on that click; one idea a click; the question does not already show its answer (in words OR in the picture); it finishes the WHOLE problem and ends on the slide's answer (yes/no, true/false, all parts); the Why is a real reason; picture large enough to see from the back of a room; no overlaps, cut words, empty boxes; words short enough for an English learner; terms right (Common Core US English). "exchange" for regroup is right here.
NOT faults: plain look with no games; Class echo shows the answer; base ten first; "fourth" with "quarter"; the Guide panel on the right staying the same; the answer boxes in the question filling in only near the end.

Write one JSON line per ID, as you go, to your OUTFILE:
{"id","slug","q","kind","name":"Steps type or tool","ease":1-5,"visual":1-5,"teaching":1-5,"coherence":1-5,"steps":1-5,"ell":1-5,"accuracy":1-5,"talk":1-5,"access":1-5,"overall":1-5,"clicks":n,"own_numbers":true|false,"finishes":"yes|part|no","faults":[{"frame":n,"sev":"serious|medium|small","kind":"wrong math|picture not match|gives answer away|does not finish|other problem|layout|words|why|too small|other","what":"exact words or what the picture shows, why it is wrong, what it should be","raw":true|false}],"good":"one thing worth copying, or empty"}
Scale (whole numbers): 5 ready to teach from, 4 strong with small fixes, 3 usable but the teacher works around problems, 2 weak and likely to confuse, 1 wrong or unusable. Any wrong math a student sees caps accuracy at 2. Do not be kind, and do not be harsh for show. Serious = a student sees something false, or the walk-through works a different problem or ends on a different answer.
`FAIL`, `NO TOOL OPEN` or `STUCK` in the .txt: report it as a line with "overall":null and say what it says.

At the end reply in at most 300 words, plain sentences: how many read; average of each area; every serious fault (ID, slug, problem, what, frame); patterns seen in 3 or more with a count; best 3 and weakest 3 with a reason; one that would make a strong before and after picture.
