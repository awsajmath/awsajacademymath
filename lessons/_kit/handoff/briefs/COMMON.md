# Common rules for every builder on this team (read first)

Repo: /home/claude/awsajacademymath (branch drafts-w09). Lesson kit: lessons/_kit. 203 lesson defs in lessons/_kit/defs (171 are live). Spec and rules: lessons/README.md. Tools spec: lessons/_kit/TOOLS_SPEC.md.
Sheets: render_sheet2.build_html(L) makes sheet HTML; render_sheet_weasy.build_pdf(L, path) makes the PDF (WeasyPrint, no Chrome, never launch or install a browser). CLI: `cd lessons/_kit && python3 render_sheet_weasy.py OUT_DIR -j 4 IDS`. Slides and player data: render_html.build(L) and render_site.py.
The 7 sample lessons: PK_1_more, K_Count_from_50_to_100, G1_Count_on_to_120, G2_The_3_times_table, G3_Understand_improper_fractions, G4_Multiples, G5_Solve_multi_step_problems. Sample render script: bash /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/samp.sh OUTDIR (PNG contact sheets *_all.png); write your own outputs under /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/team7/<your name>/.

Hard rules
- Do NOT git commit, push, stash, reset or checkout. Leave changes uncommitted; the lead commits. Other builders are editing other files in the same tree right now: touch ONLY the files your brief says you own. If you need a change in a file you don't own, write it as a proposed patch in your report.
- Do not delete or rewrite lessons beyond what your task needs. No em dashes anywhere. No pig-related words (pig, hog, ham, pork, lard, sow, bacon). US spelling (color, center, liter, meter, gray, favorite, recognize). Generic money only (¢ circles, $ or QR notes; no US coin names or designs).
- Math language: DMSB long division; the multiplication chart is read down the columns; never "add a zero" or "move the decimal point". Tiny is "they"; never guess anyone's pronouns.
- Simple English for ELL and SPED, still accurate.
- Do not use any mcp__hearthbot__ tools. Do not message anyone. No sign-ins, payments, messages or new accounts. Don't retry hosts the proxy blocks.
- Python 3 is installed; WeasyPrint works. Test what you build. Finish with a short report: files changed, how to run, what you tested, open questions for the teacher (Tim).
