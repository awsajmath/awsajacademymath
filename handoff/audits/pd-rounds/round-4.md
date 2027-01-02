# PD audit, round 4: new look, switch and pen (PR 651, commit 172d8d076)

## Passes
- **Look:** all 32 slides fit, no page errors, and every text I could measure has a contrast of at least 4.5 to 1. The smallest text is the small label in capitals (16 px on a 1280 px slide), the same as before.
- **Switch:** Slides, PD book (tested with the 36 pages made from the shared PDF) and Site keep their place after a switch and after a reload. In a lesson the PD pens step aside.
- **Pen with a mouse:** marks land where you draw on slide, book and Home. Next works with the pen on. Marks stay with their slide or page. Undo, Clear and Clear all are right.
- **Pen with touch (emulated at 1366, 1920 and 1024 wide, not a real board):** drawing works on all three. The book does not scroll while you draw, and scrolls with a finger when Point is on.

## Must fix, pd/session/pen.js (touch only)
1. **The tap right after a quick stroke is lost.** After a fast line, the next tap within about a quarter of a second (Next, PD book) does nothing: the browser takes it as the end of a swipe. After 1.5 seconds it works.
   Fix, tested: in bind(), before the pointerdown listener:
   `s.addEventListener('touchstart', function (e) { if (tool !== 'point') e.preventDefault(); }, { passive: false });`
2. **A second finger or a palm ruins the line.** The first line is lost, and a zigzag between the two fingers is saved in its place.
   Fix, tested: keep the pointerId of the stroke. pointerdown: return when a stroke is on. pointermove, pointerup and pointercancel: return when e.pointerId is another one.

## After the calendar moves to 4 to 7 January (its own pull request)
- first-steps.json must be made again: the Wed 6 Jan first lessons (Grade 1, Grade 5 Priority) become Thu 7 Jan, and some assessment dates move too. Then build.py, and the book.
- On 3 January, My Teaching and Home will then show no lesson for today for any grade. Slide 10 step 2 ("today's lesson") should say "your next lesson". Book p. 5 and p. 9 to 10 need the same look.
- The 3 January sentences ("The site dates some of these lessons Sun 3 Jan") go away on the grade pages.
- The slide 6 notes count the lessons "on January 3": count them again.
