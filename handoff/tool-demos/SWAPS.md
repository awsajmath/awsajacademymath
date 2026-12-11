# Missing tools: swap, mode or new (M18, 11 Dec)

The player swaps the "swap" rows at run time (lessons/player/player.js SWAP, toolSwap). A set-up the built tool cannot show stays a coming-soon chip. "mode" and "new" rows each need a mockup for Tim first.

# Missing tool keys: swap, mode or new (M18, 11 Dec 2026)

Source: lessons/player/tk/*.js headers and init(), the lessons' data-best rows (all 951 lessons), and a Playwright check of each swap with "Load this problem" on. Full set-ups and examples: map.json.

Verdicts: swap = an existing tool does it today with the set-up in map.json; mode = right home, needs new code; new = no tool fits.

| Key | Set-ups | Verdict | Target | Reason |
|---|---|---|---|---|
| flashdots | 183 | swap | dotcards | Same keys renamed (style -> layout, seconds -> flash); fingers style -> fingers tool. |
| percentgrid | 180 | swap | decimalgrid | 100 grid, shaded hundredths; reading is decimal, no % label. |
| estimateline | 171 | swap | numberline | Mark '?' between ticks; midpoint via step; labels ends. |
| ratiotable | 161 | swap | convert | Own names + factor; all rows proportional. |
| storymat | 146 | new | - | Before -> after join / separate story with a scene; nothing has it. |
| perimeter | 134 | swap | geoboard | Perimeter + area readings; sides over 10 (34 rows) don't fit. grid has no perimeter. |
| venn | 124 | swap | sorter | Boxes for 1-rule and carroll; 2-3 rule overlap (42 rows) lost. |
| shapehunt | 120 | mode | shapes3d | Mostly 3D (not shapes2d); needs real-object pictures and overlay. |
| timeline | 119 | swap | clock | Two clocks + time line + Time between; no stop-over jumps. |
| pour | 118 | mode | jug | Compare containers are always big / small; no scoops mode. |
| thousandgrid | 116 | swap | decimalgrid | 1000 grid, shaded thousandths. |
| fractionofset | 108 | swap | sharemat | Deal total to den plates; num > 1 not highlighted; totals > 100 don't fit. |
| placescene | 96 | mode | position | Only 'thing vs table'; needs other references, left / right, maps. |
| pvslide | 94 | mode | pvchart | Digits shown, but no x / / 10 slide. |
| nets | 81 | swap | shapes3d | show ['net'] for all 4 shapes. |
| actionpattern | 78 | mode | patternmaker | Same pattern keys; needs clap / stamp pictures. |
| sequencecards | 77 | new | - | Order picture cards; sort rows could use sorter. |
| topview | 74 | mode | gridmap | Map with labeled items works; side view missing. |
| dots | 72 | swap | geoboard | Already a working chip (slide dot paper); geoboard is better. |
| seqcards | 59 | new | - | Ordered months / days / line-ups; months could use calendar year. |
| numrods | 50 | swap | cube | Towers per rod, Difference, Total; no Cuisenaire colors / trains. |
| numeralwrite | 49 | new | - | Trace / write a numeral; nothing takes it. |
| equationbalance | 41 | mode | scale | Balance has no numbers, 6 things a pan. |
| shapepicture | 29 | mode | shapes2d | Needs picture presets and copy / spot modes. |
| symmetry | 28 | swap | shapes2d | Lines of symmetry reading; 'draw the other half' (17 rows) not. |
| rod | 25 | swap | base10 | Already a working chip (slide ten rods); base10 in the kit. |
| linegraph | 24 | mode | coordgrid | Plots (x, y) points; needs a joining line, axis step. |
| thermometer | 20 | swap | numberline | Scale reading as a horizontal line. |
| pourfill | 19 | mode | jug | Needs 'fill with cups' counting. |
| expression | 12 | new | - | Order of operations steps; nothing fits. |
| sequence | 9 | new | - | Same as sequencecards (2 picture cards). |
| flat | 1 | swap | base10 | Already a working chip (slide hundred flat). |

Totals: swap 16 keys (1573 set-ups), mode 10 (693), new 6 (352).

## Merges (tool audit, Tim 11 Dec): built tools that hand their set-up to the tool that now does the job
Done in each tool's `def.redirect(cfg, problem)` (tk.js openWin), not in the SWAP map, because the old tools are built.

| From | When | Opens | Set-up |
|---|---|---|---|
| sharemat | plain share or group of counters (no pictures, pairs, Fair or start) | equalgroups (Share and group) | share: total, groups, each "?"; group: total, each, groups "?" |
| counters | the problem is a ÷ sum (a ≤ 120, b ≤ 20) and the chip has a set-up | equalgroups (Share and group) | total a, groups b, each "?" |

Pictures, pairs and Fair keep opening sharemat (also titled Share and group) until the new tool has them.
