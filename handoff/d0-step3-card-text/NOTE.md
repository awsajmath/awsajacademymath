# K-3 card text (D0 step 3): note for the next session

Branch `claude/project-thread-hcq62n`, 22 December 2026. It replaces PR 86. Live since 22 December (PR 245).

## What changed
- The "Concrete (hands-on)" and "Visual" step lists, and the tool button under each, on the Concrete/visual cards
  (`<details class="gsupport">`, shown in the Support tab) of all 543 K to Grade 3 lessons.
- On the whole card, "lots of" is now "groups of", "hop" is "jump", and "swap 1 rod for 10 cubes" is "exchange".
  "Swap" stays when two parts, cards or coins change places.
- Not changed: How to do it, Introduce, Teaching point, ELL, Tier 2-3, slides, sheets, answer keys.

## Run this after every re-render
Any script that rebuilds the guide cards wipes the edits. Finish with:

    python3 lessons/_kit/card_text_k3.py apply
    python3 lessons/_kit/card_text_k3.py check      (must say 0 would change)

`card_text_k3.json` finds a card by a hash of its OLD lists and tools. If someone edits a card's Concrete list, Visual
list or tool in the source, that entry stops matching and the old card shows again. Change the "new" text in the JSON
instead.

## Rules the cards follow
- Question slides (Check, You Do, Exit, Extra Practice): the card and the opened tool never state the answer.
  Warm-up, I Do and We Do cards may state it.
- Short plain commands, at most 4 lines. Every card keeps a real hands-on step. K Visual steps point to the slide picture.
- 4-digit numbers use place value counters. No folding into 5, 7, 9, 10, 11 or 12 parts.
- The tool opens with the same material and numbers as the steps beside it.

## Checked
- Every question card (7,547) and every teaching card (5,146) was read against its slide text: 2,584 and 601 fixed.
- Three random samples of 120: 3, 5 and 2 fails; all faults found were fixed.
- Every tool set-up on the cards was opened in the player: no errors.
- Helper notes and edit lists: `/mnt/project-files/d0/step3/review-22dec/`.

## Left
- After changing cards, run `python3 -I lessons/_kit/materials_build.py`: the materials lists copy the Concrete steps.
  Done on 22 December for this text.
- Most warm-up cards state the answer, as they did before.
- Some cards name a planned tool that is not built; the player opens its closest built tool.
