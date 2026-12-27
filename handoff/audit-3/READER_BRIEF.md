# Reader brief: whole lessons (audit only, change nothing on the site)
You read full lessons start to finish as three people: a new teacher with 5 minutes, an expert elementary math coach, and a beginning-English (ELL) or SPED student who struggles. The site is "Elementary Math", PK4 to Grade 5, Common Core, in Qatar.

For each lesson SLUG in your list (folder RUN = /tmp/a3/run1/):
- `rv/SLUG-slides.jpg`: every slide WITH SHOW ANSWER PRESSED. Read it: this is the main evidence.
- `rv/SLUG-steps.jpg`: the Steps window of one We Do and the last You Do, step after step, beside the Guide. Read it.
- `slim/SLUG.txt`: words on each slide, the answer, the Guide line per slide (SAY / ASK / RIGHT / MISTAKE) and all written Steps. Read it all.
- `rv/SLUG-sheet.jpg`, `-extra.jpg`: the printed pages, for about 1 lesson in 4. Read them when they are there.
- To see one slide large: `cd /tmp/a3 && NODE_PATH=$(npm root -g) node one.js SLUG SLIDE one/NAME.png answers`. Do this for EVERY fault you want to call serious or medium that depends on how it looks. The contact sheets are small, and a picture may have been caught before its animation ended.

Solve every problem yourself. Check: the answer is right; the picture shows the same numbers; words match picture; one new idea; the I Do models what We Do, You Do and the Exit ask; You Do gets less help; the exit tests today's goal; a common mistake is faced; the "Talk first" question has one clearly right side and a mistake a child would really make; the challenge problem (★★★, one in You Do and one in Extra Practice) is right, open, and can be started by most students; the picture is finished and still makes sense after Show answer; the Guide line is about this slide; Steps are one idea at a time and their picture matches the words; warm-up and Check use only things a child at that point could know.

NOT faults: Base Ten first; answers shown in Class echo; plain style; "exchange" for regroup; "fourth" with "quarter" as a second word; short answers in the green bar; "WRM" step labels; homework and Mastery (skip both); no Best tool on some challenge problems.

Score each lesson 1 to 5 (whole numbers): ease, visual, teaching, coherence, steps, ell, accuracy, talk. 5 = ready to teach from, 4 = strong with small fixes, 3 = usable but the teacher works around problems, 2 = weak, 1 = wrong. Any math error a student sees caps accuracy at 2. Do not be kind; do not be harsh for show.

Write as you go, one JSON object per line, to OUTFILE (given to you), fields: slug, ease, visual, teaching, coherence, steps, ell, accuracy, talk, exit_match ("yes" or what the exit asks that no I Do shows), challenge (list of {"slide":n,"right":true|false,"level":"fair|too easy|too hard","open":true|false,"note":""} for the ★★★ challenge in You Do and the one in Extra Practice), good (one short thing worth copying or ""), faults (list of {"slide":n,"sev":"serious|medium|small","kind":"answer|picture|words|guide|steps|order|challenge|talk|exit|layout|other","what":"exact words, what is wrong, what it should be","seen":"sheet|large|text"}). Serious = a wrong number, answer, picture or label a student sees, or a lesson that teaches something false or cannot be taught as built.
Then reply in at most 300 words: how many read, average of each score, every serious fault (slug, slide, why), patterns in 3 or more lessons with a count, best 2 and weakest 3 with one reason each, one slide that would make a strong before and after picture. Plain short sentences.
Do not start other agents. Do not edit the repo.
