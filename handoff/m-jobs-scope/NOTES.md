# Scope notes for M1, M3, M8 and the g4-factors slide bug (11 Dec 2026)

Handed to Tim's other account (Tim, 11 Dec). Counts taken read-only on main 76ad3c07. Re-print jobs wait until S10 is on main.

## M1 answer keys
- key_plan_scan.py: 642 keys; 303 still have the taller title, 172 have blocks off the student plan (same as 7 Dec). 640 still have " · ANSWER KEY" on the title.
- assessment_space.py --pdf needs `weasyprint` (pip install outside the repo). About 28 s for one student page plus its key (~14 s per page).
- 475 flagged keys with their student pages is about 950 pages, about 3.7 h on one core or about 1 h split 4 ways. Since almost every key has the old title, a full re-run may be simpler. Then margin_scan.py and key_plan_scan.py again.

## M3 K/PK recheck (229 lessons, 1366x768)
- slide_overlap_scan: 0 overlaps on 4,777 slides. ican_overlap_scan: 0 on 229 Learn slides. Warm-up pictures past their card (slide_fit3): 0.
- slide_fit3 picture rule misses: 1,239 (748 slide, 491 box). You Do 409, Warm-up 270, We Do 221, Check 149, I Do 106, Exit 72, Learn 12.
- picfill small picture in a box with room: 125 (Warm-up 84, Check 34, We Do 3, You Do 3, Exit 1).
- Examples: k-1-more slide 2 Warm-up box 2; k-count-by-making-groups-of-tens slide 18 You Do; k-tell-the-time-to-the-hour slide 12 We Do; pk-doubles-to-10-find-a-double slide 10 We Do; k-make-doubles slide 3 Warm-up (picture fills 8% of its box).
- So what is left is fill and sizing (player.js fill, warm-up picture sizes), not layout breakage.
- Note: picfill and slide_fit3 do not add bar=simple to their URLs.

## M8 Learn slides picture block (1d-2)
- Still one block on main: render_html.py about line 724 builds `<div class="learn"><div class="chips">...</div>{lvis}</div>`. No learn-pictures branch or commit exists.
- player.js growLearn (lines 571-591, added 6 Dec) already cut Learn misses from 224 to 37 (sample: every 4th lesson, 234 lessons x 2 sizes). The renderer split plus a full re-render now only buys those 37.
- On the same sample other sections are higher than in slide-fit-3/STATUS.md: You Do 892, We Do 495, I Do 392.

## g4-factors slide 17
- Shows "2 x 10 = 50" and "5 x 25 = 50"; should be 2 x 25 and 5 x 10. Fix in the def (lessons/_kit/defs), re-render the lesson. Found during M4 review.
