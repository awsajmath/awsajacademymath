# MW4K sheets in the lesson player

`lessons/sheet/?id=<Drive id>&t=<title>&g=<grade>&from=<lesson slug>` opens one MathWorksheets4Kids PDF in the lesson player, with the pens, Magic pen, zoom, undo, board and tools. The lesson's Resources panel (`lessons/player/resbtn.js`) links here.

- **Never commit a sheet.** MW4K's terms do not allow republishing. The PDF is read from the school Drive into the open page only.
- **The key:** `DRIVE_KEY` at the top of `sheet.js`. In Google Cloud, limit it to this site's two addresses and to the Google Drive API. The files must be shared "Anyone with the link: Viewer".
- **No key, or Drive refuses:** the start screen asks the teacher to download the sheet and pick the file.
- **Answer keys:** `home/mw4k_keys.json`, built by `node lessons/_kit/build_mw4k_keys.js`. A key opens in a new tab.
- **Print:** clean, or with the writing on it. Each page is drawn again from the PDF at print size.
