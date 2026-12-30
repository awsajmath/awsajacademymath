# MW4K sheets in the lesson player

`lessons/sheet/?id=<Drive id>&t=<title>&g=<grade>&from=<lesson slug>` opens one MathWorksheets4Kids PDF in the lesson player, with the pens, Magic pen, zoom, undo, board and tools. The lesson's Resources panel (`lessons/player/resbtn.js`) links here.

- **Never commit a sheet.** MW4K's terms do not allow republishing. The PDF is read from the school Drive into the open page only.
- **The key:** `DRIVE_KEY` at the top of `sheet.js`. It was made 23 Dec 2026 in the Google Cloud project "Awsaj Math sheets" (school account), limited to this site's two addresses and to the Google Drive API; any other address is refused, so a sheet does not open from Drive on localhost. The files must be shared "Anyone with the link: Viewer".
- **No key, or Drive refuses:** the start screen asks the teacher to download the sheet and pick the file.
- **Answer keys:** `home/mw4k_keys.json`, built by `node lessons/_kit/build_mw4k_keys.js`. A key opens in a new tab.
- **Print:** clean, or with the writing on it. Each page is drawn again from the PDF at print size.
- **Best tools:** `home/mw4k_tools.json`, built by `node lessons/_kit/build_mw4k_tools.js` (up to 3 tool set-ups for each sheet, by topic).
- **Always there:** a sheet or problem that adds, subtracts, multiplies or divides also has the Column method, and the Area
  model when it multiplies or divides (`lessons/player/tk/always.js`; the sheet's list: `ALWAYS` in the builder), after its other tools.
- **Steps (a sample of 7 sheets):** `steps.js` and `home/mw4k_steps.json`. The data holds each problem's numbers and its place on the page, never the sheet's own words or pictures. `KINDS` in `steps.js` turns the numbers into steps, a picture and the 3 tools with those numbers. A new sheet of a known kind needs data only. Check with `node lessons/_kit/mw4k_steps_test.js`.
- **Fraction bars** show up to 4 wholes here: the tool stops at 64 parts, so a bigger number would open wrong.

## Numbers and steps on every other sheet, every page (23 Dec)
- `types.js`: the kinds of problem (`T.add(12, 5)` gives the problem line, the answer and up to 3 tool set-ups), used by the page and by the build.
- `lessons/_kit/mw4k_p1.jsonl`: one line per sheet with the numbers of page 1 and where each printed number is; `more` has the same for page 2, page 3 and so on (`{}` = nothing to open on that page). Edit this, then run `node lessons/_kit/build_mw4k_p1.js` (`--check` tells when the built files are old). `need` on a line says what our tools cannot show yet.
- `home/mw4k_p1/<0 to 31>.json`: the built files the page reads (the 7 sheets in `mw4k_steps.json` keep their own steps).
- Tools made for these sheets (`lessons/player/tk/`): `uscoins.js` (US coins and bills), `quadgrid.js` (4-quadrant grid: slide, flip, turn), `piegraph.js` (pie graph). Check every set-up with `node lessons/_kit/mw4k_newtools_test.js [port]`.
- The picked problem's words and answer go to the tools through `window.AwsajSheetProblem` (read by `probEl` in `tk/tk.js`), so a tool's Show me works the problem step by step. They are never shown on the page.
- Only numbers, places and our own words are kept: never a sheet's text or pictures.

## Steps on every other sheet (23 Dec)
- The first tab, **Steps**, shows each problem one step at a time. `steps.js` puts in the Show me of the first of the problem's tools that has one (`AwsajTK.embed` in `tk/tk.js`). When no tool can show the problem, or a tool shows only a part of it (`FIRST` in `ownsteps.js`), the steps of `ownsteps.js` are used, made from the same numbers.
- Checks: `node lessons/_kit/mw4k_ownsteps_test.js` (every problem, the answer is the one of `types.js`) and, in the browser, `node lessons/_kit/mw4k_showsteps_test.js [port] [0/4]` (samples of every kind have steps).

## Parts and graph questions (23 Dec)
- A graph question is `T.ask(graph, op, ...values)` in `types.js`: each printed question is its own numbered problem with its own answer. Its Steps draw the sheet's own kind of graph.
- A problem with several things to do is `T.multi(...problems)`, for example area and perimeter. `parts(x)` gives its parts, and Steps shows a button for each. The odd and even lists and the shape lists are split the same way when the page opens. Shapes are called 1st, 2nd, 3rd, because a name would give the answer away.

## Opening fast (23 Dec)
- While the sheet comes from Drive, `sheet.js` asks for all the player's files at once. The list is `files.js`; build it with `node lessons/_kit/build_sheet_files.js` when the player gets new files (`--check`: every file is there). An old list does no harm.
- Page 1 shows as a picture (`#mwCover`) as soon as it is drawn. It goes when the player is ready, or after 20 s.
- The player's page is written only when the files are here: writing it sooner stops them half way.
- `LESSON.mwSheet` tells the player to skip `cpa_types.js` (5 MB) and `regen_matches.json`, which only lessons use.

## The hand on a problem (23 Dec)
- With the Pointer on, a click anywhere in a problem's box (or on its number) opens that problem: in the tool that is open when it is one of the problem's own tools, else in Steps (`tap`, `load` in `steps.js`). A tool tab opened again later also gets the problem picked now (`fresh`). A pen, the magic pens and a drag do not pick.
- The click also zooms in, with the player's own camera (the gold frame is its focus frame, `.sfocus`). **Whole page** or Focus goes back.
- The big Back and Next, and the left and right keys, go from problem to problem and its parts, then to the next page (`AwsajSheetNav` in `steps.js`). What is open stays open and a zoom moves along. The Page buttons and Page Up, Page Down turn the pages. A sheet with no numbered problems turns pages with Back and Next.

## The large window (28 Dec)
- Tools go large here as in a lesson: ⤢ on a tool's tab gives it the room of the sheet, with the picked problem's number and numbers in the line on top (`AwsajSheetNav.line`). The Steps tab, which holds a tool of its own, has the same button at the end of the row of problem numbers (`A.steps` in `aplus.js`). **Back to the sheet** goes back, and Next problem keeps the large window open. Test: `node lessons/_kit/handoff/team/tests/mw4k_large_test.js [port]` (it uses a page of its own, never an MW4K sheet).
