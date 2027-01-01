# PD audit, round 11: the live view (PR 660, 6977fae17)

Checked with the store's own code on a local copy: presenter in PD mode, one pair (Grade 3) and one person alone (K), wrong code, no team, lost connection and back, end and delete, reading without the key (refused). Not checked: Cloudflare, a school computer.

Works: start, the code on slide 3, joining, teams and the whole group, counted answers, Not connected on both sides, the book saves and sends later, the slides without the live part. Names, notes, own class and partner feedback are not sent.

## Must change
1. Done is too early.
   - p. 18: after the 3 "Delete your practice groups" steps, Ready turned green for the team. The list of 10 was empty.
   - The same rule makes p. 7 done with an empty card 1, and p. 12 done without "One student I teach".
   - Rule: a page is done only with its "We are ready when" box. The step bar already ends with that box, so nobody loses a tap.
2. "We are ready when" must be each person's own on p. 3, 4, 8 and 12. I ticked p. 3 as Partner A only, and Partner B counted as done with an empty page. The steps and the other pages can stay shared.
3. Who wrote it: with one answer, the board showed "1 person: I feel lost with groups" and "1 person: Not yet" for "How ready do I feel". The room can see who is typing. Show the answers to a question only when 5 people have answered it (before that: "3 answers so far"). For the exit ticket this matters most.
4. Typed comments go straight on the board. Mine said "my student Hassan": only the names of the two partners are taken out. The presenter needs to be able to take a comment away: keep comments closed behind "Show comments (4)", and a tap on one hides it, also in the saved summary.
5. The step bar cuts off most long steps at 1366 wide, and people do not go back to the book for the rest. "Tap + Add a group. Give it a name, a pathway and a pace ..." loses the part about Intervention. Use two lines, or a tap on the words opens the full step.
6. p. 11: step 6 in the bar is "Show me, then Next stepI Do and We Do...". That is a row of the table "Three ways to use a tool", found because its name holds "-step-". It must not be a step, not count, and stay each person's own.
7. p. 10: the four finds of the tool hunt are missing from the bar. Only "you have found all 4" shows. Add the four ticks.

## Small
8. The bar follows the page that is open in the book. Someone who did not turn the page sees old steps. Start the bar with the activity number, such as "2b · Step 1".
9. Slide 3, step 3: "Write your names. Tap your team. Type the live code." Show the code on slide 20 too, for a computer that joins in Session 2.
10. Activity 3 on the slides looks at p. 7 only. Add p. 8 (3b).
11. "1Not yet" needs a space: "1 Not yet".
12. Presenter notes: people with a paper book are not in the count, so tap for them. Tap a team's answers only after most are done, so that early answers do not lead the others.

## For the owner's yes
Merging also creates a new online store (a Cloudflare Worker). The card should say that in plain words: what is kept, for how long (7 days), and that there are no names.

# Second check: 49c4d8838 passes
All 12 points are done, tried with the store's code on a local copy. Done only with the "We are ready when" box; that box is each person's own on p. 3, 4, 8 and 12; answers from 5 people, also in the summary; comments closed first, and one taken away stays away after a reload and in the summary; the bar shows the activity number, two lines and the tool hunt.
Still to try after it is live: the real store with two or three school computers, from Ma3loomat, before January 3.
