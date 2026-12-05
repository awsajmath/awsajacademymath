# stations: STATUS

Tim picked mockup A (5 Dec). Decisions: SPED_ELL_DECISIONS.md "Station rotation" and "Stations timing".

## Built (home/stations.js, home/home.css; index.html loads the script)
- **Stations view for every lesson**, the three cards side by side with the rotation table and the timer under them. It opens from the Today card ("Stations" beside Teach and Parts), from the Parts pop-up (any lesson in Today / This week), and by link: `index.html#stations=lessons/<folder>/`.
- **1 Lesson (teacher):** today's lesson, "New learning: only at this table". Slides / Sheet / Print. Script: the lesson's student intro and the quoted lines from its guide (Lesson in one sentence, I Do, We Do), leaving out quotes the guide lists to avoid. Routine: start, learn (its key words), together, alone, check (exit ticket), done.
- **2 Small group instruction (instructional assistant):** the lesson taught just before it on the class's pacing (the lesson list's plan; Standard if no class is set). Group page / Slides / Print. Script: that lesson's SAY lines. Routine: start, model, together, alone, stuck (from its guide's "If stuck"), done.
- **3 Independent practice (on their own):** the flow is always 3 steps (1. Get it, 2. Answer, 3. Check). Default work: Warm-up + fluency. That is the warm-up paper on the front, then a full A4 page of fluency on the back: 40 facts from the grade's fluency ladder at the lesson's level, with joined digit boxes at the grade size, and an answer card page. Warm-up answer card = the paper's key. The teacher can pick Sheet, Homework or IXL instead (the IXL skills the site already links). Kept on the device.
- **Options:** 3 groups (15 / 18 / 20 minutes, 15 by default, 45 minutes in all) or 2 groups (about 22 minutes; no small group station, the instructional assistant helps at independent practice). The order for each group is in the rotation table. First day of a unit note.
- **Timer:** Start counts down the round; Pause; Reset. At 0 it says "Time is up: rotate" in red, and the rotation table moves to the next round (that column is highlighted, earlier rounds dimmed). "Start round 2" runs the next one; after the last round, "Rotation done".

## Tests
home_test 167 passed, 0 failed (the new Stations checks: the 3 stations and their data, scripts and routines, wording, the 3-step flow, 15 by default, every material link a real file, the timer to time up and round 2, 2 groups x 22, the work options, Today button, the fluency page). Others: see the message to the coordinator.

## Screenshots
`handoff/stations/8-stations.png` (G2 Add two numbers across a 10, 1366 x 768), `8-stations-time-up.png` (round 1 over, round 2 highlighted).
