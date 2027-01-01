# Speed and reliability
Audited: main 49675a306, 28 and 29 December 2026. Made-up internet speeds, laptop size, on a busy test machine with other readers at work. **School speed was not measured.**

| Page | 20 Mbps first / again | 3 Mbps first / again | Size | Second audit |
|---|---|---|---|---|
| Home | 1.7 / 1.3 s | 5.6 / 1.5 s | 2.28 MB, 66 files | 1.0 s, 4.8 s, 2.2 MB, 59 files |
| Lesson | 2.7 / 2.3 s | 5.0 / 2.6 s | 4.19 MB, 286 files | 1.5 s, 4.6 s, 3.9 MB, 249 files |
| Number Fluency | 0.8 s | 1.5 s | 0.70 MB, 32 files | 0.4 s, 1.4 s, 0.6 MB, 26 files |

The times are a little higher in part because the machine was busy. The sizes and file counts are exact: a lesson grew by 7% in size and 15% in files.

## Score: old 4, new 4
Still usable in about 5 seconds on a slow network. A 5 needs a lighter Home and Steps file.

## Network off
Home opens. A lesson never opened before shows "The school network dropped the connection", with Try again and the backup site.

## Findings
| ID | What | Size | State |
|---|---|---|---|
| SP-1 | cpa_types.js is 1.72 MB squeezed, 41% of a lesson | medium | not fixed |
| SP-2 | A lesson asks for 286 files (249 before) | medium | worse |
| SP-4 | Home's own page is 1.33 MB squeezed, 58% of what Home loads | medium | not fixed |
| 26/3-SP-01 | Site copy: 870 MB, 17,145 files (866 MB, 15,996 before). Limit of 19,000 files, warning at 900 MB: 1,855 files and 30 MB left. New sound files will use these up | medium | new, counted |

## Recommendations
Split cpa_types.js by grade (M, group 3). Load the year's lesson list on Home after the tiles show (M, group 3). Count the files and MB of the sound recordings before they are added, and choose their home first (S, group 1).
## Not checked
School network, 1 Mbps, the live address, Get this week ready.
