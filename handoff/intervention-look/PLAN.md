# Plan: intervention pathway redesign to match the grade level pathway

Job 1e in handoff/NEXT_JOBS.md. Branch `intervention-look`. Starts after the 5-hour reset, alongside the Steps audit (1c). Run it separately from job 4 (interactive pacing/pathway strips), because both change the same page.

## What Tim asked (5 Dec, night)

- "These intervention lessons still look the old way. I want them to look like the grade level pathway as much as possible. Redesign the look and organization to look more like the grade level."
- "I like the grade level pathway much better because it's much easier to see the organization."
- "The styling of the grade level helps, like the side color bar for example."
- "The smaller lesson chips etc."
- "All of the options immediately available: Sheet, Slides, Print, etc. Only thing that needs adding is the paperclips."

## Page to change

- lessons/intervention/pathway.js
- Model to copy: the grade level pacing view.
- Share CSS and markup with the grade level view where possible, rather than copying it, so the two stay matched.

## 1. Organization (the main goal)

At a glance, a teacher sees the order, where each group starts and ends, and what to click.

1. **Top to bottom in order:** strand assessment first, then the rung pre-assessment, then the lessons in order, then "Last day · Stop" at the bottom. No more first-day and last-day assessments side by side above the lessons.
2. **Strand assessment block first,** like "1 Before the unit": Form A and Form B, alternating from unit to unit as the "When to give the assessments" note says. Each form has Slides, Key and Key slides.
3. **Each grade is its own card,** like a unit card: a header with the grade and a lesson count, and the numbered blocks:
   - 1, First day: rung pre-assessment.
   - 2, the lessons.
   - 3, Last day · Stop: rung post-assessment.
4. **One row per lesson.** This replaces the Teach / Parts / Group buttons under each standard.
5. **A timeline on the left,** with grade markers like the week markers.
6. **Keep** the Critical path / Full chain switch, Open all / Close all, the Checklist chip and the "When to give the assessments" note.

## 2. Styling (copy the grade level exactly)

- Coloured side bar on the left of every lesson row, in the grade's colour.
- Light tint on each grade card's background.
- Coloured assessment blocks, each with a thick left border:
  - purple for Before (strand assessment);
  - green for First day;
  - red for Last day · Stop.
- Dashed "Slides" and "Key slides" buttons; outlined "Key" button.
- Compact lesson rows ("the smaller lesson chips"): the title, a small unit and standard line under it, and the buttons on the same line.
- "Builds on" becomes one small line under the title, not a row of chips.
- Match every other detail. Where unsure, do what the grade level page does.

## 3. Buttons on every lesson row

- Sheet, Slides, Print, Group and HW, all right on the row. Nothing behind a Teach click or a menu.
- Plus the **paperclips**. Tim (5 Dec): "I mean the paper clips attached to every lesson in the weekly pacing." Every intervention lesson row gets the same paperclip attachments that each lesson has in the grade level weekly pacing view. Find how the weekly pacing builds them, and reuse that code and look. Keep the intervention's own Parts button as well. One paperclip for EACH lesson, holding that lesson's outside resources (Tim, 5 Dec): the WR4K sheets, the Twinkl link, the IXL link, and the original lesson from WRM (White Rose Maths). Use the same links the weekly pacing already has for that lesson; where an intervention lesson has none in the pacing, list it as missing in STATUS.md (do not invent links). What goes in the paperclip (Tim, 5 Dec): keep everything the weekly pacing paperclip has EXCEPT the items already on the row (presentation, student sheet, print, extra practice). Keep all the White Rose items (WR4K sheets, the original WRM lesson, any other White Rose material), Twinkl, and IXL skills and standards. Leave out the Tools. Do not lose the tools: record every tool listed in the pacing paperclips (lesson, tool name, link) in handoff/intervention-look/TOOLS.csv as a source of ideas for future lessons and problems.
- Same order and look as the grade level rows.

## 4. Checks before merging

- Every link still opens.
- Full test list on the merge with main:
  - menus, lessonlist, paper_player, papers_land, home, guide_tabs, probsteps, fullscreen_link, station_timer, regen_buttons;
  - check_guide3, escape_scan, publish --check.
- New lessons/_kit/handoff/team/tests/intervention_look_test.js that clicks every button on 3 strands.
- Before and after screenshots of the same strand at 1366x768 and 1920x1080, in handoff/intervention-look/.
- STATUS.md in handoff/intervention-look/.

## Standing rules for the agent

- Never push to main.
- Never commit lessons/index.json.
- Don't touch lessons/tests/strand-measurement.
- No em dashes.
- Say "assessment" and "instructional assistant".
- Use your own scratch folder.
- Push once, with the commit trailers.
