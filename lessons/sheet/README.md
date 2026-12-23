# MW4K sheets in the lesson player

`lessons/sheet/?id=<Drive id>&t=<title>&g=<grade>&from=<lesson slug>` opens one MathWorksheets4Kids PDF in the lesson player, with the pens, Magic pen, zoom, undo, board and tools. The lesson's Resources panel (`lessons/player/resbtn.js`) links here.

- **Never commit a sheet.** MW4K's terms do not allow republishing. The PDF is read from the school Drive into the open page only.
- **The key:** `DRIVE_KEY` at the top of `sheet.js`. It was made 23 Dec 2026 in the Google Cloud project "Awsaj Math sheets" (school account), limited to this site's two addresses and to the Google Drive API; any other address is refused, so a sheet does not open from Drive on localhost. The files must be shared "Anyone with the link: Viewer".
- **No key, or Drive refuses:** the start screen asks the teacher to download the sheet and pick the file.
- **Answer keys:** `home/mw4k_keys.json`, built by `node lessons/_kit/build_mw4k_keys.js`. A key opens in a new tab.
- **Print:** clean, or with the writing on it. Each page is drawn again from the PDF at print size.
- **Best tools:** `home/mw4k_tools.json`, built by `node lessons/_kit/build_mw4k_tools.js` (up to 3 tool set-ups for each sheet, by topic).
- **Steps (a sample of 7 sheets):** `steps.js` and `home/mw4k_steps.json`. The data holds each problem's numbers and its place on the page, never the sheet's own words or pictures. `KINDS` in `steps.js` turns the numbers into steps, a picture and the 3 tools with those numbers. A new sheet of a known kind needs data only. Check with `node lessons/_kit/mw4k_steps_test.js`.
- **Fraction bars** show up to 4 wholes here: the tool stops at 64 parts, so a bigger number would open wrong.
