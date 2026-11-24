# Independent review: the 7 PK4 lessons (weeks 7 and 8)

I checked each lesson against README (PK4 section), BRIEF_W07 and the step's WRM Guide D, which I read from Drive. I did not re-read the WRM slides or step pages. I rendered every picture to PNG in out_PKrev/ (`<id>-N.png` contact pages, `<id>_mock-1/2.png` sheet mock-ups) and looked at each one.

Checks after the fixes: `import lessons` gives no skipped defs; check_new.py says OK for all 7 (16 slides each); audit.py reports "problems missing something: 0".

## Per lesson

- **Find 4 and 5**: no errors found. Counts, answers, the crossed-line match, the hoop sort, the exit (Guide D: count 5 aloud) and warm-ups (size, sorting) are all correct. No change.
- **Shapes in the environment**:
  - The mass warm-up balances were very small (the known item). Fixed through the helper.
  - In the ★★ "lighter" balance, the red balloon looked like the red apple. The balloons are now blue.
  - The ★★ pattern had 7 tiny pictures. It is now the same size as ★ (car, ball, ball, car, ball, then ball).
  - The ★★★ "odd one out" had two possible answers (the upside-down triangle could count), and the cake slice was the only different colour, which gave the answer away. It now reads "Circle the one that is not a triangle", and the triangles are the same colour as the cake slice.
- **Describe position**:
  - Teddy was called "him", "he" and "his" in the notes and guide. Now "teddy" or "it".
  - The ★★ warm-up said "juice" but showed blue water. Now "water".
  - The "behind the box" picture looked like "in the box". In the helper, teddy now stands at the back and peeks out at the side, part hidden.
  - The ★ cats were made bigger.
- **Subitise 4 and 5**: Guide D says composition comes later ("not yet: composition"). The "Do not miss" line (seeing 2 and 2, 3 and 2) and the ★★★ frame "I see 2 and 3" were teaching parts. They are now about arrangements, and the ★★★ is checked by a partner seeing 5. Counts, plates, hands and answers are all correct.
- **Represent 4 and 5**:
  - Guide D says "numerals are matched, not written", but ★★ was "trace the 4". It is now "How many camels? Circle the number" (cards 3, 4, 5), with its guide note, the Avoid line and the Skip line updated.
  - The exit guide now adds Guide D's "show 5 a different way".
- **1 more**:
  - The Very Hungry Caterpillar's Wednesday was "3 oranges". In the book it is 3 plums. I added a plum picture, fixed the story and replaced "he" with "the caterpillar".
  - The ★ guide said "red balls" but the balls are yellow. Fixed.
  - The ★★ prompt did not say what to compare with. It now reads "Here are 3 ducks. Circle the group with 1 more."
  - The warm-up balances were enlarged.
- **1 less**:
  - The check said "plate" but the picture shows boxed groups. Now "group".
  - The ★ "Colour how many cars stay" was unclear. Now "Count the cars that stay. Colour that number."
  - The ★★ warm-up asked for "in front of", which the earlier Describe position lesson does not teach as a target word. It now asks for "behind" (taught), with in front of as the other picture.

## Files changed
- lessons/_kit/defs/_pk_a.py: `balance()` redrawn with big objects and colours you can set; new `plum` picture; `pos(..., "behind", "box")` puts teddy at the back, peeking out at the side.
- lessons/_kit/defs/pk_shapes_in_the_environment.py, pk_describe_position.py, pk_subitise_4_and_5.py, pk_represent_4_and_5.py, pk_1_more.py, pk_1_less.py (text and picture parameters only).
- pk_find_4_and_5.py: no change.
- check_new.py re-rendered the 7 lesson folders, as the brief says.

## For the teacher to decide
1. **Tracing numerals in PK4.** README says numerals may be "traced or matched", but WRM Guide D for Represent 4 and 5 says "matched, not written". I followed Guide D and changed the item to matching. Say if you want tracing back.
2. **Talk about the groups children see.** Subitise 4 and 5 still asks "How did you see it?", and children may answer "3 and 1". WRM's teacher words allow this, and nothing asks children to name parts. Remove it if you want strict perceptual subitising.
3. **Smaller items, all acceptable for use as they are:**
   - The ★ "trace the triangles" hat is a dotted triangle with a pom-pom, so it does not look much like a hat.
   - The chair in Describe position is a simple side view.
   - The Resources lines name MW4K sheets as idea sources. I did not open those sheets.
