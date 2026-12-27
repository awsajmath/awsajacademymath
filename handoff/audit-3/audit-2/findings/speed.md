# Speed and reliability (second audit, version 9e7dcfd9d)
How: the published copy, squeezed like the real hosts, 3 made-up internet speeds, laptop size. School speed was NOT measured. "Ready" = the page can be used. The first audit's lesson time may have waited for more files, so compare the "all loaded" column too.
| Page | 20 Mbps first / again | 3 Mbps first / again | 1 Mbps first | Size | First audit (3 Mbps) |
|---|---|---|---|---|---|
| Home | 1.0 / 0.3 s | 4.8 / 0.3 s | 14.4 s | 2.2 MB, 59 files | 4.7 s, 1.9 MB |
| Lesson | 1.5 / 0.8 s | 4.6 / 0.8 s, all loaded 11.3 s | 10.7 s, all loaded 32 s | 3.9 MB, 249 files | 10.0 s, 5.9 MB, 203 files |
| Number Fluency | 0.4 s | 1.4 s | not run | 0.6 MB, 26 files | 2.3 s |
## Score: old 3, new 4
A lesson is a third smaller and can be used in under 5 seconds on a busy network, and Get this week ready saves the week on the board. A 5 needs a lighter Home and Steps file.
## Dropped connection
Tested with the network off: a saved lesson opened, Home opened, an unsaved lesson showed the clear "Connection dropped" page with a backup link.
## Findings
| ID | What | Severity | Old |
|---|---|---|---|
| SP-1 | cpa_types.js is still 1.7 MB squeezed, 45% of a lesson | medium | not fixed |
| SP-2 | A lesson asks for 249 files (was 203) | medium | worse |
| SP-3 | Get this week ready | | FIXED |
| SP-4 NEW | Home's own page is 1.3 MB squeezed, 60% of what Home loads; it was the only page that did not get faster | medium | |
## Recommendations
RSP-1 split cpa_types.js: still open. RSP-2 done. RSP-3 still open. RSP-4 NEW: Home loads the year's lesson list after the tiles show (M, group 3).
Site copy: 866 MB, 15,996 files (warning at 900 MB, limit 19,000 files).
## Must still be tried in school
The 8 checks of the first audit; none has been done yet as far as the notes show.
## Live site looked at (26 Dec, 7:31 PM Qatar, Windows computer, github.io)
The live Home page and a Grade 3 lesson page are byte for byte the audited version; the live player files are the same code with the spaces taken out, so real sizes are a little smaller than the table. First Home open: page ready in 2.4 s, all in 2.7 s. Lesson: 2.6 s, every file in 3.9 s, no missing file. Help, the curriculum map, This week, Must say and the lesson work. English voices on that computer: Microsoft David, Mark, Zira. Year map dates run together there too (01-18). In a window 1,211 wide the Tools tab and "Pick one" are cut (check at iPad width).
