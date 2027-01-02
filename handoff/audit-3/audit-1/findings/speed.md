# Speed and reliability
How: a local copy with the same file squeezing real hosts use, three made-up internet speeds, Chromium at Chromebook size. "Ready" = the page can be used. Real school speed was NOT measured.
| Page | Good (20 Mbps) first / again | Busy school (3 Mbps) first / again | Very slow (1 Mbps) first / again | Size |
|---|---|---|---|---|
| Home | 1.0 s / 0.2 s | 4.7 s / 0.2 s | 16.5 s (all loaded) | 1.9 MB, 52 files |
| Lesson | 1.9 s / 0.5 s | 10.0 s / 0.5 s | 29.2 s / 0.3 s | 5.9 MB, 203 files |
| Number Fluency | 1.0 s | 2.3 s | 5.1 s | 0.6 MB |
| Student page (assigned work) | 0.8 s / 0.1 s | 2.8 s / 0.1 s | 7.0 s / 0.1 s | 0.3 MB |
"Again" is the same page within 10 minutes. Later in the day the browser asks the site about each file again.
## Dropped connection
- A lesson already open keeps working (next slides, answers): passed.
- Reloading an opened lesson and Home with no internet: passed.
- A lesson never opened before: a clear "The school network dropped the connection" page that tries again and links to the backup site.
- Number Fluency not opened before: same page, so fluency cannot start.
## Findings
| ID | What | Severity |
|---|---|---|
| SP-1 | One file, cpa_types.js, is 1.7 MB squeezed: 29% of every first lesson load, about 4.5 of the 10 seconds at 3 Mbps | medium |
| SP-2 | A lesson asks for about 200 files. School filters that check every file make this slower than the size suggests | medium |
| SP-3 | No way to get today's lessons ready before class, so a drop at 8:00 stops any lesson not opened yet | medium |
## Recommendations
| ID | Change | Impact | Size | Group |
|---|---|---|---|---|
| RSP-1 | Split cpa_types.js by strand or grade, load what the lesson needs | M | M | 3 |
| RSP-2 | "Get this week ready" button: saves each group's lessons for the week on this board, with a green tick. Uses the offline part that already exists | H | M | 3 |
| RSP-3 | Join small player files into a few | M | M | 3 |
RSP-2 could go wrong if the board clears its memory each night: test on the real board first.
## Must be tried in school
1 Time Home and one new lesson on the Promethean board and one Chromebook, before 7:30 and at 10:00. 2 Pull the network mid lesson, go on teaching. 3 Does the board keep saved lessons overnight? 4 Pen, Magic and two-finger zoom on the board. 5 iPad: bottom bar, Print, pen. 6 Six Chromebooks open the same assigned link together. 7 Printing a sheet from the board and a Chromebook. 8 Do YouTube, IXL and Drive links open on student accounts?
