# qw7 b20 log

## G4_Multiples
- source: G4 dict in lessons/_kit/lessons.py (not a defs/ file); only G4's data edited (support= on its _gd calls, warm4 / warm items, new G4["warm4_guides"] after G4["student_intro"]); no function, helper or other lesson touched
- [support] support cards on 19 problems (3 check, 2 I Do, 4 We Do, 8 You Do, 2 exit) + 4 warm4_guides; tools preloaded (array / equalgroups with each problem's groups, each, total and remainder (13 = 4 threes r 1, 47 = 11 fours r 3, 53 = 10 fives r 3, 57 = 9 sixes r 3), hundred square shading that problem's multiples (3, 5, 7, 9, 10, Rosie and Jack's 15s shaded), number lines with that problem's jumps (+3, +4, +5, +6, +7, +8, +9, +15 from 90 with 100 and 160 marked), bundles 10 tens 5 ones for the 15s; warm: numberline 300 to 400 with 372 marked + pvchart 372, column 506 − 248 + open number line 248 to 506, multchart 4s hit 9 + equalgroups ? groups of 4 in 36, clock 8:10 to 8:45 + minutes time line)
- [practice-level] warm4 box 1: Round 4,372 to the nearest 100 = 4,400 (G4, 4-digit) -> Round 372 to the nearest 100 = 400 (round_line 300 to 400; slide, answer updated)
- [practice-level] warm4 box 3: 73 ÷ 4 = 18 r 1 (G4, 2-digit ÷ 1-digit with remainder) -> 36 ÷ 4 = 9 (G3 fact; slide, answer updated; strand Divide and guide "Rotate" line still right)
- [practice-level] old warm rows (data only, warm4 is what renders): 6,358 + 2,794 = 9,152 -> 458 + 276 = 734; Round 4,372 to the nearest hundred -> Round 372 = 400; Round 386,519 to the nearest 10,000 -> Round 386 to the nearest ten = 390
- warm4 boxes 2 (506 − 248 = 258) and 4 (8:10 to 8:45 = 35 minutes) are G3: no change
- [tools] existing problem tools were already pre-loaded with each problem's numbers: no change needed; all new tools use only TOOLS_SPEC.md keys / fields
- answers rechecked (15, 20; 30; Yes; 3, 6, 9 and 3 × 2 = 6; 35, 70, 84; 5, 10, 15, 20; 9s track 0 to 90; 2s to 20; 6, 18, 21; 4s to 20; 28, 35, 56, 63; 0, 24, 32, 48, 56, 64, 72, 80; 25, 40, 70, 85; 47 No; 6; 105, 120, 135, 150; Rosie and Jack 30; exit 6, 12, 18, 24, 30 and 57 No): no errors; steps already lists; no slash fractions or decimals students see in the rendered warm-up
- check_layout before edit: 0 FAIL, 7 WARN; after: 0 FAIL, 7 WARN (same space WARNs); support check prints `[] 4`; `import lessons` clean
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- G4_Multiples lives in lessons.py (shared file) rather than a defs/ file, so every later content pass needs a lessons.py exception; moving the G4 dict (and its guides) to defs/g4_multiples.py would make it like every other lesson.
- G4["warm"] / G4["warm_domains"] are dead data once G4["warm4"] exists (render_html.warm4 uses warm4); still read by the old render_sheet.py / render_slides.py only. Kept in step anyway.

COUNTS reviewed=1 found=5 fixed=5 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=1, practice-level=4, tools=0
