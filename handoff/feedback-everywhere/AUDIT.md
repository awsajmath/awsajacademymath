# Feedback buttons everywhere: audit (14 Dec 2026)

Tim, 14 Dec: "make sure all problems, tools, and areas of the website have feedback buttons."
All buttons send to the same tracker list (POST /api/feedback, read at lessons/feedback.html).

## Already has feedback
| Where | Button | Code |
|---|---|---|
| Home page (index.html: My Teaching, Progress, grades, Stations, settings) | "Feedback" pill, bottom right | lessons/player/sitefb.js |
| Every problem on a slide and in the PDF view | speech bubble in the problem's corner | probmenu.js, regenbtns.js |
| Slides and PDF pages with no problem | bubble in the corner (pm-page) | probmenu.js |
| Guide: each problem heading | bubble | player.js fbGuideMarks, guide3.js |
| Tools in a panel | "Feedback" on the title bar | player.js (pfb), tk.js |
| Tools placed on a slide | "Feedback" chip | player.js (pcfb) |
| Magic pen | "Feedback on the magic pen" | aplus.js |
| Whole lesson | Feedback in the rail and the Lesson menu (problem, tool, slide, general) | aplus.js, simplebar.js |
| Best tools "We need this tool" | button | player.js |

## No feedback button today
Lesson player panels:
- Resources (resbtn.js), Print (nav.js), Stations timer (stationtimer.js), Lesson timer popover and Plan (coach.js), Board (board.js)
- Settings, Short lesson (short.js), Homework and Practice pages, Extra Practice builder (xpsheet.js), No-pencil way (nopencil.js), Number Fluency, Class echo (when it becomes a button)

Website pages (no sitefb.js):
- Intervention pathway: lessons/intervention/index.html + 8 strand pages
- PD guides: pd/guides (11), PD pages: lessons/pd (8), PD slides (pd-mode.html)
- about.html, lessons/feedback.html, preview/index.html
- Printable lesson pages opened on their own: sheet.html, cards.html, extra.html (about 935 x 3)

Cannot hold a button: PDF files (assessments, papers, keys). Their problems already have the bubble in the player's PDF view.

## Mockups
- sheet1.png: panels, before / after (Feedback button next to the close button)
- sheet2.png: website pages, before / after (the home page's Feedback pill)
