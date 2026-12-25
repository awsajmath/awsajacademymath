# Awsaj Math style guide (for every website mockup)

**Rule (Tim, 13 Dec 2026): every website mockup uses the style and colors of our site.** Build mockups with `handoff/mockup-kit/site.css` and check them against this page. Sample before/after: `handoff/mockup-kit/sample.png` (source `sample.html`, render with `node handoff/mockup-kit/shot.js`).

Values are copied from the live code on main: `index.html`, `home/home.css`, `lessons/player/player.css`, `aplus.css`, `tips.css`, `probsteps.css`, `lessons/intervention/pathway.js`. If the site changes, the site wins: update this page.

Papers, slides and assessments have their own rules: `handoff/DESIGN.md` and `handoff/DESIGN_RULES.md`. This page is for screens (website pages, panels, the lesson player, tools).

## 1. Two looks
| Where | Look |
|---|---|
| Website pages (home, grade pages, My Teaching, Whole school, Progress, settings) | Warm cream page, black ink, Archivo text, Fraunces italic headings, JetBrains Mono caps labels, black buttons. |
| Student-facing screens (slides, Steps, tools, problem cards) | White, Lexend/Andika, big blue circled numbers, bold blue numbers in use. |

## 2. Colors
**Website neutrals** (CSS variables in `index.html`):

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#FBF7EF` | page background (cream) |
| `--paper` | `#FFFFFF` | cards, panels, top bar |
| `--ink` | `#1A1614` | text, main buttons, the active pill |
| `--ink-2` | `#3B322A` | second text, labels |
| `--ink-3` | `#6B6158` | hints, placeholders |
| `--line` | `#E5DED1` | dividers |
| `--line-2` | `#D6CDBD` | borders of buttons, inputs, cards |
| gold | `#F6C96A` | logo letter, "now" ring, highlight chips |
| notice | bg `#FFF4DC`, text `#5A3D00`, border `#E8D2A8` | banners |
| top strip | `#5B2A86` with gold links | "UPDATED" line above the top bar |

**Grade colors** (`GRADES` in `index.html`): fill / text on fill / tint.

| Grade | Fill | Text | Tint |
|---|---|---|---|
| PK4 | `#F2C8A0` | `#1A1614` | `#FAE7D2` |
| K | `#F6C96A` | `#1A1614` | `#FFF1C9` |
| 1 | `#E86A5C` | `#FFF7F3` | `#FADBD5` |
| 2 | `#9AB88B` | `#0F1C10` | `#DDE8D3` |
| 3 | `#7A9AC2` | `#F3F7FB` | `#D5E1EF` |
| 4 | `#C291B8` | `#FBF5FA` | `#ECD7E7` |
| 5 | `#8B7FC0` | `#F5F3FB` | `#DCD7EE` |

**CCSS domain colors** (`MA_DOM_COL`): CC `#F6C96A`, OA `#F2A99F`, NBT `#B9D2AE`, NF `#DDB9D6`, MD `#AFC4E0`, G `#C4BCE6`.

**Intervention strand colors** (`AwsajStrandCol`, fill / tint, text `#1A1614`): Counting and Place Value `#7A9AC2`/`#D5E1EF`; Addition and Subtraction `#F2C8A0`/`#FAE7D2`; Multiplication and Division `#8B7FC0`/`#DCD7EE`; Fractions, Decimals and Percentages `#F6C96A`/`#FFF1C9`; Measurement `#9AB88B`/`#DDE8D3`; Geometry `#E86A5C`/`#FADBD5`; Statistics and Data `#7FBFB4`/`#D6ECE8`; Operations and Algebra `#C291B8`/`#ECD7E7`.

**Lesson player and student screens:**

| Use | Hex |
|---|---|
| Big circled problem number, choice letter rings, slide title band | `#1F4E8C` |
| Steps: given number / Next step button | `#1565C0` |
| Steps: answer (bold blue) | `#0D47A1` |
| Sections: Warm-up / I Do / We Do / You Do / Exit / Check | `#D9731A` / `#1F5FA8` / `#2E7D32` / `#C0392B` / `#4A4F5A` / `#6A4C93` |
| Player page / stage | `#F3F1EC` / `#E9E6DF` |
| Hover tip | `#1b1b1f`, title `#ffd54f`, words white |
| Assessment red (CCSS, Today's assessment) | `#B3261E` |

## 3. Fonts and sizes
| Role | Font | Size |
|---|---|---|
| Body text | Archivo 400 | 16 px (cards 17 px) |
| Page heading | Fraunces italic 500 | 32 px ("Lessons"), hero 40 px |
| Card or panel heading | Fraunces italic 500 | 25 to 28 px |
| Strong card title | Archivo 800 | 22 to 26 px |
| Caps label ("TODAY · WEEK 7") | JetBrains Mono 500, caps, letter-spacing .14em | 12.5 px |
| Buttons | Archivo 600 | 17 px |
| A- / A+ | JetBrains Mono 700 | 21 px |
| Student text | Lexend (Andika backup) | 26 to 34 px |

Fonts: `home/fonts.css` (website) and `lessons/player/fonts/` (Lexend, Andika). The kit loads both.

## 4. Top bar (every website page)
White bar, line under it. Left to right: logo (black 32 px square, gold "A", then "Awsaj Math" 800), black **My Teaching** pill, "Grades" label after a thin line, seven grade pills (46 x 44, 10 px corners, grade fill), **Whole school ▾** outline button, then **A-** **A+** on the far right. The active grade gets a double ring (white 3 px, ink 6 px). Optional purple strip above it.

## 5. Buttons, pills and chips
- **Buttons:** 50 px tall, 12 px corners, 0 18px padding. Main action = black fill, cream text (one per area). Others = white with `--line-2` border. Disabled = gray `#7A746C`. Quiet action = underlined link text ("More settings").
- **Now ring:** a 3 px gold ring marks the one button to press next (Start, Teach).
- **Search box:** on every page, in the free room before A- A+ (home/search.js, `AwsajSearch.mount(el)`). 50 px high, 12 px corners, white; only the magnifying glass when there is little room; it grows over the buttons to its left while in use. Leave at least 50 px free for it.
- **Grade pills:** top bar 46 x 44; settings 56 x 56, 12 px corners, 20 px 800.
- **Chips:** round (999 px), 1 px border, 14 px 700; gold fill for the key one; caps mono chip for tags like "ENRICHMENT".
- **Segmented choice** (Standard / Priority / Essential): equal boxes, 2 px border, bold name + small line under it; picked = black fill.
- **Tick rows:** 56 px row, 30 px square box with 2 px ink border; ticked = black with a white tick.

## 6. Cards and panels
- **Cards:** white, 1 px `--line-2` border, 18 px corners. Setup or "do this first" card: cream with a 2 px ink border.
- **Today card:** grade-colored number column (big 900 number), caps label + chips + bold title in the middle, buttons on the right.
- **Grade cards:** grade fill, 14 px corners, huge number top left, name + small line at the bottom.
- **Side panel** (My class / Settings): slides in from the right, white, about 520 to 560 px wide, heading 22 px bold with a 52 x 50 close button, sections split by thin lines (heading 18 px, help line 15 px `--ink-2`), black Save at the bottom right. Dim the page behind with `rgba(20,16,12,.35)`.
- **Dialog** (sign-in style): 14 px corners, black head with caps mono title, cream body, black button.

## 7. Hover tips
Every tip: black box, 10 px corners, **gold title** line, white words, small arrow (from `lessons/player/tips.js`). Never all gold, never a native gray tip.

## 8. Student-facing rules (ELL and SPED)
- **Problems use big blue circled numbers:** a filled `#1F4E8C` circle with a white bold number (52 px on screens), top left of the problem, the same everywhere.
- Choices: blue letter rings A, B, C, then the bare answer; questions are numbered, choices lettered.
- Steps look: given numbers plain bold black; the number in use bold blue; one plain answer box with the answer in bold blue. No gold boxes, no underlines.
- Large visuals: the thing to look at is centered and the biggest item; models fill their space.
- Uncluttered: one idea per screen area, short plain words, lots of white space, no decoration.
- Words: "assessment" (not "test"), "instructional assistant", US spelling, no em dashes.

## 9. Making a mockup
1. Link `handoff/mockup-kit/site.css` (classes start `aw-`; see `sample.html`). Outside the repo, point its two font paths to the repo with absolute `file:///` paths.
2. Copy the real page's layout first (screenshot it with Playwright; serve files with `page.route`, since a local http server is blocked here). For the player use `?layout=aplus&bar=simple`.
3. Always show before (today's real screen) and after side by side.
