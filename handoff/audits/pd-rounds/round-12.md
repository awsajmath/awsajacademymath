# Round 12: Go live, Ready check, site cues (pull request 661)
Commit tested: 19d84af0509620b82dcb867f7fff7cf6c3085a75. Result: not yet. 5 points to fix first, 6 smaller ones.
Every Go live list was tapped through on the real pages in PD mode, with two books (Grade 3 and K) on a local copy of the store. Times for Go live are estimates: nobody has run it with a room.

## Fix first
1. "Look at the board" stays on, and hides a Send. A pair in Site or Pair page on the same page number: after Your turn, the red message stays. When the presenter then sends their team to that activity, no Go there / Stay here comes, but the board says "Sent". Cause: come() returns early when cur === i + 1 and the view is not the book.
2. The same red message stays after "Back to the slides" (slides 4 and 12), until OK or the next start.
3. Time, Session 2, block 4 (22 min): timers 12:30 without Teach one, and the notes give Teach one 8 minutes. That leaves 1:30 for four Go lives. The Go live of the Tool hunt also gives the hunt's answers before pairs look.
4. Cue numbers do not match the book. Slide 10 says "steps 1 to 5"; in the book, and in the yellow bar on the site, step 5 is Add a group and Save is step 6. Same kind: slides 11, 13, 18, 26, 31, 33.
5. Activity 3 sends people two ways. Slide 18 and the book's blue button say Pair page; step 1 on p. 7 and in the yellow bar says "Tap Assessments in the top bar", which the Pair page does not have.

## Smaller
6. Go live, groups: between "Point at the 4 steps" and "Make my groups now" the presenter must type a name, tap a grade, Next, Next.
7. Go live, 4b: the tool opens on Show me already. Tapping Show me in the Guide opens a second window behind it.
8. Go live, 4c No writing access: close the window before Correct when. 4d: Support is still open, so Guide comes first.
9. Go live, drill: after 5 s comes a strategy card, then Start the round. A whole round takes about 2 minutes.
10. Go live, Delete: it ends on My Teaching, so the last line needs "Tap Home".
11. Slides 6 and 30: the book step sits between two site steps.

## Right
All 15 Go live pages open, lessons on We Do 2. Ready check: one team, every team, Go there, Stay here, open the slide, no send for Intervention. Only the presenter's key can start or send (403 without it). A pair is moved with Go back. Links and numbers in both PDFs. Numbers in the computer book and in PD mode's book. The 465 answer places have the same names. Who does what and the Feedback window open. No note was sent. No page errors.

# Second check: aa8db2915826639e1b61b8ef85f3046b7b9ed5e7 passes
Tried again with two books and a local copy of the store: Your turn and Go there / Stay here now show for a pair on the site with the same page; Look at the board goes away after Back to the slides; Activity 3 opens Assessments; the new 4c and drill lists work. The other word changes were read in the code and on the slides.
Time: every block now fits on paper, but activity 4 has no spare time (22:00 of 22:00). Go live times are estimates.
Not tested: the real store with this version, the real Ma3loomat, school computers.
