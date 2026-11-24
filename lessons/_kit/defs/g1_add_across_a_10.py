"""G1 · Add across a 10.
Sources: WRM Y2 Autumn Block 2 Step 9 teaching slides, worksheet, TA pre-teach, answers, true or false, and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two ten frames with the added counters in yellow,
a part-whole model to split the number we add, and a ones number line with a jump to the ten and a jump on."""
import svg
from lessons import SBOX, yes_no, _gd, choices
from defs._g1_w10 import bridge_line, eq, eqs
from defs._k_w09 import tfn, b10
from defs._g1_w09 import pw_split
from defs._yb26 import nowrite

STEM = "The bond to 10 for {S} is {S}. Then I add {S} more."


def two(a, b):
    """two steps: a + first part = ten, ten + rest = answer (all boxes)."""
    return eqs(f"{a} + {{S}} = {{S}}", "{S} + {S} = {S}")


L = dict(
    id="G1_Add_across_a_10", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numberline", "rod", "cube"],
    grade="Grade 1",
    title="Add across a 10",
    ican="I can add across a 10 by making the ten first.",
    ccss="1.NBT.C.4, 1.OA.C.6",
    wrm="WRM Year 2 · Autumn Block 2 · Step 9",
    warm_domains=["Add", "Money", "Place value", "Add tens"],
    warm=[],   # replaced by the 4-box spaced warm-up L["warm4"] (yb26)
    prereq=[
        dict(q=f'<p class="big">The bond to 10 for 8 is {SBOX}</p>', a="2", slide="The bond to 10 for 8 is ___"),
        dict(q=f'Split 5.<div class="vis">{pw_split(5, 4, None, r=26)}</div>', a="1", slide="5 is 4 and ___"),
        dict(q=f'<p class="big">10 + 3 = {SBOX}</p>', a="13", slide="10 + 3 = ___"),
    ],
    intro=dict(
        vocab=[("make a ten", "fill up to 10 first"), ("split", "break a number into 2 parts"), ("across a 10", "go past a ten")],
        svg=svg.side_by_side(tfn(8, cell=40, add=6, frames=2), pw_split(6, 2, 4, r=32), gap=40),
        rule="8 + 6: 8 needs 2 to make 10. Split 6 into 2 and 4. 8 + 2 = 10, then 10 + 4 = 14.",
        stem="The bond to 10 for ___ is ___. Then I need to add ___ more.",
    ),
    ido=[
        dict(prompt="Work out 6 + 5. Make the ten first.", svg=svg.stack(nowrite(tfn(6, cell=30, add=5, frames=2, per=1)), pw_split(5, 4, 1, r=28), gap=14),
             work=eqs("6 + 4 = {S}", "10 + 1 = {S}"), a="6 + 4 = 10, 10 + 1 = 11. 6 + 5 = 11",
             notes="SAY: 'We go past 10. Let's make the ten first.' 6 needs 4. Split 5 into 4 and 1. 'The bond to 10 for 6 is 4. Then I add 1 more: 11.'"),
        dict(prompt="Work out 18 + 7.", svg=bridge_line(18, 25, hops=[(18, 20), (20, 25)], unit=42), work=eq("18 + 2 = {S}") + eq("20 + 5 = {S}"),
             a="18 + 2 = 20, 20 + 5 = 25",
             notes="THINK ALOUD: '18 has 8 ones. Bond for 8 is 2. Jump to 20. 7 is 2 and 5. Then jump 5 more: 25.'"),
        dict(prompt="Work out 28 + 7. What is the same?", svg=bridge_line(28, 35, hops=[(28, 30), (30, 35)], unit=36), work=eq("28 + 7 = {B}"),
             a="35. Same split: 2 and 5. 28 + 2 = 30, 30 + 5 = 35.",
             notes="ASK: 'What is the same as 18 + 7?' (8 ones, split 7 into 2 and 5). 'What is different?' (the ten: 30)."),
    ],
    wedo=[
        dict(prompt="Work out 8 + 4. Make the ten first.", svg=svg.side_by_side(nowrite(tfn(8, cell=30, add=4, frames=2, per=1)), pw_split(4, 2, None, r=28), gap=24),
             work=eqs("8 + 2 = {S}", "10 + {S} = {S}"), a="8 + 2 = 10, 10 + 2 = 12",
             notes="Partners: A moves 2 counters to fill the frame, B says 'The bond to 10 for 8 is 2. Then I add 2 more: 12.'"),
        dict(prompt="Work out 25 + 7.", svg=bridge_line(25, 33, unit=48, write=True), work=two(25, 7), a="25 + 5 = 30, 30 + 2 = 32",
             notes="ASK: 'Bond for 5? 5. Split 7 into 5 and 2.' Draw a jump to 30, then 2 more: 32."),
        dict(prompt="Work out 59 + 5.", svg=bridge_line(59, 65, unit=56, write=True), work=two(59, 5), a="59 + 1 = 60, 60 + 4 = 64",
             notes="ASK: 'How many to the next ten?' (1). 'Split 5 into 1 and 4.' 59 + 1 = 60, 60 + 4 = 64."),
        dict(prompt="Jack works out 78 + 6. Jack says: “8 + 2 = 10, but how many more?”", svg=pw_split(6, 2, None, r=26), work=two(78, 6), a="78 + 2 = 80, 80 + 4 = 84",
             notes="ASK: 'Jack used 2 of the 6. How many are left?' (4). 'So 80 + 4 = 84.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the number line.", svg=bridge_line(16, 22, unit=46, write=True), work=eqs("16 + 4 = {S}", "16 + 5 = {S}", "16 + 6 = {S}"), a="20 · 21 · 22"),
        dict(stars=1, prompt="Work out 7 + 5. Make the ten first.", svg=svg.stack(nowrite(tfn(7, cell=30, add=5, frames=2, per=1)), pw_split(5, 3, None, r=28), gap=14),
             work=eqs("7 + 3 = {S}", "10 + {S} = {S}"), a="7 + 3 = 10, 10 + 2 = 12"),
        dict(stars=1, prompt="Work out 9 + 6. Make the ten first.", svg=pw_split(6, None, None, r=28), work=eqs("9 + {S} = 10", "10 + {S} = {S}"), a="9 + 1 = 10, 10 + 5 = 15"),
        dict(stars=2, prompt="Complete the additions.", work=eqs("14 + 7 = {B}", "13 + 9 = {B}", "19 + 6 = {B}", "4 + 19 = {B}"), a="21 · 22 · 25 · 23"),
        dict(stars=2, prompt="Work out 47 + 5.", svg=b10(47, s=12, add=5), work=two(47, 5), a="47 + 3 = 50, 50 + 2 = 52"),
        dict(stars=2, prompt="Complete the additions.", work=eqs("25 + 6 = {B}", "38 + 4 = {B}", "54 + 8 = {B}", "9 + 57 = {B}"), a="31 · 42 · 62 · 66"),
        dict(stars=3, prompt="Max says: “17 + 5 = 21.” Is Max right?", svg=bridge_line(17, 23, unit=50, write=True), work=yes_no() + eq("17 + 5 = {B}"),
             a="No. 17 + 3 = 20, 20 + 2 = 22."),
        dict(stars=3, prompt="Work out 76 + 8. Show your jumps.", svg=bridge_line(76, 85, unit=42, write=True), work=two(76, 8) + eq("76 + 8 = {B}"),
             a="76 + 4 = 80, 80 + 4 = 84"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 8 + 5 by making a ten. Draw 5 counters.", svg=tfn(8, cell=28, frames=2, write=True),
             work=eq("The bond to 10 for 8 is {S}.") + eq("10 + {S} = {S}"), a="2 · 10 + 3 = 13"),
        dict(wide=True, prompt="Work out 18 + 4.", svg=bridge_line(18, 23, unit=60, write=True), work=eq("18 + 4 = {B}"), a="22 (make 20 first)"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 9 · Add across a 10"
L["guide_url"] = "https://drive.google.com/file/d/1aL4qJtdK4akKJgW8Z4dq_ocm_L6ha9N3/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An addition that crosses a ten is easier if we make the ten first, then add the rest: “The bond to 10 for ___ is ___. Then I need to add ___ more.”</p>
<div class="dnm"><b>Do not miss:</b> split the number we add using the bond to 10 (6 + 5: 5 is 4 and 1). It works with 2-digit numbers too: 18 + 7 = 18 + 2 + 5 = 25.</div>
<h4>Key model</h4><p>Ten frame and counters, then the part-whole split, then the number line (jump to the ten, then jump on).</p>
<h4>Avoid</h4><p>Counting on in ones without making the ten. The column layout is only another way to write the same sum (tests use it): ones under ones, tens under tens.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: money, data, time, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bond to 10 for 8 is 2.</li><li>Split 5 into 4 and 1.</li><li>10 + 3 = 13.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not automatic, stay there. Run the TA pre-teach: 8 + 4 on two ten frames, move 2 across to make 10, then 10 + 2.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>make a ten</b> = fill up to 10 first</li><li><b>split</b> = break a number into 2 parts</li><li><b>across a 10</b> = go past a ten</li></ul>
<h4>Teacher words</h4><ul><li>“Does this cross a ten?”</li><li>“How do you make a ten to help?”</li><li>“Which ten did you make first?”</li></ul>
<h4>Routine</h4><p>Bond, split, make the ten, add the rest. Say the stem each time.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Does it cross a ten?</li><li>Find the bond to 10 for the ones.</li><li>Split the second number with that bond.</li><li>Add the first part to make the ten.</li><li>Add the rest.</li></ol>
<h4>Watch for</h4><ul><li><b>Splits the wrong way (5 into 3 and 2 for 6 + 5):</b> “What does 6 need to make 10?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the bond and the split, B does the two jumps. Swap.</p>
<h4>Watch for</h4><ul><li><b>Forgets the rest (78 + 6 = 80):</b> “You used 2 of the 6. How many are left?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and number lines on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 1-digit + 1-digit with ten frames, then the number line from 16. Leave 2-digit starts above 40 and the ★★★ until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>8 + 5: bond 2, then 10 + 3 = 13. Shows: bridges through 10.</li><li>18 + 4 = 22. Shows: bridges to the next ten from a 2-digit start.</li></ul>
<h4>Show call</h4><p>Show 47 ___ 39 + 7. “Which is greater? Do not work it out. How does making the ten help?” (39 + 1 = 40, so 39 + 7 is 46: 47 is greater.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The bond to 10 for ___ is ___. Then I need to add ___ more.”</p><h4>Support</h4><p>Ten frames, counters, a bonds to 10 strip and number lines.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Have a clock with hands ready to show the time.")
for p, g in zip(L["prereq"], [
    _gd(point="Bond to 10 for 8.", say="“8 needs how many to make 10?”", ell="Frame: “8 and 2 make 10.”", tier2="Fill a ten frame with 8 counters.",
        watch="Writing 18. Response: “8 and what make 10?”", stuck="Gate: if bonds are slow, run the TA pre-teach first."),
    _gd(point="Split a number into 2 parts.", say="“5 is 4 and ___.”", ell="Teach “split”: chop with your hand.", tier2="Split 5 cubes into 4 and 1.",
        watch="Writing 9. Response: “5 is the whole. 4 is one part.”"),
    _gd(point="10 + ones.", say="“10 and 3 more?”", ell="Read “ten plus three is thirteen”.", tier2="Full frame and 3 counters.",
        watch="Writing 103. Response: “1 ten and 3 ones: 13.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Make the ten first, then add the rest.", ell="Pre-teach 3 words: make a ten, split, across a 10. Show each on the ten frames.",
                       student="“The bond to 10 for ___ is ___. Then I need to add ___ more.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: move real counters into the first frame until it is full.")
for p, g in zip(L["ido"], [
    _gd(point="6 + 5: split 5 into 4 and 1.", say="“Let's make the ten first.”", student="“The bond to 10 for 6 is 4. Then I add 1 more: 11.”",
        steps="1. 6 needs 4. 2. Split 5: 4 and 1. 3. 6 + 4 = 10. 4. 10 + 1 = 11.", ell="Point to the yellow counters in each frame.",
        tier2="Students move real counters.", watch="Splitting 5 into 3 and 2. Response: “What does 6 need?”"),
    _gd(point="18 + 7: jump to 20, then on.", say="“Bond for 8 is 2. Jump to 20.”", student="“18 + 2 = 20. Then I add 5 more: 25.”",
        ell="Trace the two jumps with a finger.", tier2="Use a ten frame for the ones: 8 + 2.", watch="Writing 24 (counting on badly). Response: “7 is 2 and 5.”"),
    _gd(point="Same split, different ten.", say="“What is the same? What is different?”", student="“28 + 2 = 30, then 5 more: 35.”", ell="Frame: “It is the same because ___.”",
        tier2="Put 18 + 7 and 28 + 7 side by side.", watch="Writing 25. Response: “Which ten do you land on?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="8 + 4 on ten frames.", say="“Move 2 to fill the frame.”", student="“8 + 2 = 10. 10 + 2 = 12.”", ell="Partners say the stem.",
        tier2="Real counters on the frames.", watch="Writing 11. Response: “4 is 2 and 2.”"),
    _gd(point="25 + 7: bond for 5 is 5.", say="“Split 7 into 5 and 2.”", student="“25 + 5 = 30. 30 + 2 = 32.”", ell="Frame: “Then I add 2 more.”",
        tier2="Draw the jumps together.", watch="Writing 31. Response: “7 is 5 and 2, not 5 and 1.”"),
    _gd(point="59 + 5: 1 to the next ten.", say="“How many to the next ten?”", student="“59 + 1 = 60. 60 + 4 = 64.”", ell="Stretch “six-TY”.",
        tier2="Hundred square: 59, then down to the 60 row.", watch="Writing 54 or 514. Response: “59 and 1 is 60.”"),
    _gd(point="Add the rest after the ten.", say="“Jack used 2 of the 6. How many are left?”", student="“78 + 2 = 80. 80 + 4 = 84.”",
        ell="Teach “left”: what is still there.", tier2="6 cubes: take 2, count the rest.", watch="Stopping at 80. Response: “Did you add all 6?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count on past 20 on the line.", ell="Read each line aloud.", tier2="Put a finger on 16 and jump.", steps="1. Start at 16. 2. Jump 4 to 20. 3. For +5 and +6, jump 1 or 2 more.",
        tell="“Land on 20 first.”", watch="Writing 21 for 16 + 4. Response: “Count jumps, not marks.”"),
    _gd(point="7 + 5 with ten frames.", ell="Frame: “The bond to 10 for 7 is 3.”", tier2="Move real counters.", steps="1. 7 needs 3. 2. 5 is 3 and 2. 3. 7 + 3 = 10. 4. 10 + 2 = 12.",
        tell="“Fill the first frame, then count the rest.”", watch="Writing 11. Response: “5 is 3 and 2.”"),
    _gd(point="9 + 6: split 6.", ell="Point to the part-whole: whole on top.", tier2="Give 6 cubes to split.", steps="1. 9 needs 1. 2. 6 is 1 and 5. 3. 10 + 5 = 15.",
        tell="“Write 1 and 5 in the circles.”", watch="Writing 16. Response: “10 + 5, not 10 + 6.”"),
    _gd(point="★★ No picture: make the ten.", ell="Say the stem for each.", tier2="Allow a ten frame or line.", steps="1. Bond for the ones. 2. Split the second number. 3. Ten plus the rest.",
        tell="“Which ten do you make first? For 4 + 19, start with 19.”", watch="19 + 6 = 24. Response: “19 + 1 = 20, then 5 more.”"),
    _gd(point="★★ Base 10: 47 + 5.", ell="Frame: “47 needs 3 to make 50.”", tier2="Exchange 10 cubes for a rod.", steps="1. 47 needs 3. 2. 5 is 3 and 2. 3. 47 + 3 = 50. 4. 50 + 2 = 52.",
        tell="“The yellow cubes fill the ten, then 2 more.”", watch="Writing 412. Response: “10 ones make a new ten.”"),
    _gd(point="★★ Bigger numbers, same steps.", ell="Read 9 + 57 as “57 and 9”.", tier2="Cover all but one line.", steps="1. Bond for the ones. 2. Make the ten. 3. Add the rest.",
        tell="“Look out: 9 + 57, start with the big number.”", watch="Writing 61 for 54 + 8. Response: “54 + 6 = 60, then 2 more.”"),
    _gd(point="★★★ Check a claim.", ell="Frame: “Max is wrong. It is 22.”", tier2="Draw the jumps on the line.", steps="1. 17 needs 3. 2. 5 is 3 and 2. 3. 20 + 2 = 22. 4. Circle No.",
        tell="“Do the jumps, then check Max.”", watch="Agreeing 21. Response: “Show the jumps.”", reveals="Checks with the method. Skip if overloaded."),
    _gd(point="★★★ 76 + 8 with jumps.", ell="Say each jump aloud.", tier2="Give the split 4 and 4.", steps="1. 76 needs 4. 2. 8 is 4 and 4. 3. 76 + 4 = 80. 4. 80 + 4 = 84.",
        tell="“Two jumps: to 80, then on.”", watch="Writing 83. Response: “8 is 4 and 4.”", reveals="Bridges with a 2-digit start. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Make the ten: 8 + 5.", reveals="2, then 10 + 3 = 13. Students who write 12 need tomorrow's pre-teach.", ell="Read aloud.",
        tier2="Read aloud; allow counters.", watch="Writing 10 + 5. Note it; do not correct during the exit ticket."),
    _gd(point="Bridge from a 2-digit start.", reveals="22, made 20 first.", ell="Read aloud.", tier2="Read aloud; allow the line.",
        watch="Writing 21. Note it for tomorrow."),
]): p["guide"] = g


# ---------- New design (yb26): spaced warm-up, student line, intro + tools on every problem, CCSS test formats ----------
from defs._yb26 import finish, W, big, frame, colsum, nowrite  # noqa: E402
from defs._yb20 import vcol  # noqa: E402
from defs._yb22 import fix_prompts  # noqa: E402
from lessons import BOX  # noqa: E402

L["wedo"].insert(2, dict(prompt="Find 27 + 6. Write it in columns.", svg=colsum(27, 6),
    a="33. 7 + 6 = 13: write 3 ones, 1 ten goes to the tens. 2 tens + 1 ten = 3 tens.",
    notes="Line up ones under ones, tens under tens. Add the ones: 7 + 6 = 13 = 1 ten and 3 ones. Write 3, the ten joins the tens. Check by making the ten: 27 + 3 = 30, 30 + 3 = 33.",
    guide=_gd(intro="In this problem we add 27 + 6 in columns. Tests write sums this way.",
              steps=["Write 27. Write 6 under the 7: ones under ones.", "Add the ones: 7 + 6 = 13.", "13 is 1 ten and 3 ones. Write 3 in the ones.", "Add the tens: 2 + 1 = 3. Write 3. The answer is 33."],
              tools=[{"k": "column", "op": "+", "a": 27, "b": 6, "mode": "steps"}, {"k": "tenframe", "count": 7, "count2": 6}],
              point="Columns are the same sum written down: the ones make a new ten, just like making the ten.", say="“Ones under ones. 7 + 6 = 13. That is 1 ten and 3 ones.”",
              student="“7 and 6 is 13. I write 3 ones and 1 more ten.”", ell="Point to the T and O heads: “tens”, “ones”. Partners say the frame.",
              tier2="Build 27 and 6 with base 10. Exchange 10 ones for a ten, then write it.", watch="Writing 213 or 23. Response: “13 ones is 1 ten and 3 ones. Where does the ten go?”")))
L["youdo"].insert(4, dict(stars=2, prompt="Complete. Make the ten first.", work="".join(frame(t) for t in (
        f"5 + 6 = 10 + {BOX}", f"8 + 7 = 10 + {BOX}", f"9 + 4 = 10 + {BOX}")), a="1 · 5 · 3",
    guide=_gd(intro="In this problem we show the same sum as 10 plus a number.",
              steps=["5 needs 5 to make 10.", "6 is 5 and 1.", "So 5 + 6 = 10 + 1.", "Do the same for 8 + 7 and 9 + 4."],
              tools=[{"k": "tenframe", "count": 5, "count2": 6}],
              point="“Is the same as” means both sides are equal: 5 + 6 and 10 + 1 are both 11.", ell="Teach “is the same as” = “equals”. Frame: “5 + 6 is the same as 10 + ___.”",
              tier2="Two ten frames: move counters to fill the first frame, then read 10 + the rest.", tell="“Fill the ten. What is left over goes in the box.”",
              watch="Writing 11 in the box (the total). Response: “10 + 11 is 21. What do we add to 10 to make 11?”")))
L["youdo"].append(dict(stars=3, prompt="Find 38 + 5. Write it in columns.", svg=colsum(38, 5), a="43",
    guide=_gd(intro="In this problem we add 38 + 5 in columns.",
              steps=["Ones under ones: 5 under the 8.", "8 + 5 = 13: 1 ten and 3 ones.", "Write 3 ones. 3 tens + 1 ten = 4 tens.", "38 + 5 = 43. Check: 38 + 2 = 40, 40 + 3 = 43."],
              tools=[{"k": "column", "op": "+", "a": 38, "b": 5, "mode": "manual"}],
              point="★★★ The column sum makes a new ten, like the number line jump to 40.", ell="Say “ones” and “tens” as you point to each column.",
              tier2="Base 10 on a place value mat.", tell="“Line up the ones. 13 ones is a new ten.”", watch="Writing 313. Response: “13 ones: 1 ten and 3 ones.”",
              reveals="Uses columns with a new ten. Skip if overloaded.")))
fix_prompts(L)
L["exit"][0]["prompt"] = "Find 8 + 5. Make a ten. Draw 5 counters."

from defs._yb26 import coins_row  # noqa: E402
finish(L, "In this lesson we will add across a 10. We make the ten first, then add the rest.",
       [W(big("6 + 4 ="), "10", "6 + 4 = ___", "Add", "fluency", calc=True),
        W(f'How much money?<div class="vis">{coins_row(3, 5)}</div><p class="big">{BOX} dirhams</p>', "15 dirhams", "How much money? 3 coins of 5 dh.", "Money", "last term"),
        W(f'Count the tens and ones.<div class="vis">{svg.base10(5, 2)}</div><p class="frame">{BOX} tens {BOX} ones</p>', "5 tens 2 ones (52)", "Count the tens and ones.", "Place value", "last month"),
        W(big("40 + 30 ="), "70", "40 + 30 = ___", "Add tens", "last week", calc=True)],
       "add, money, place value, add tens",
       "Read every box aloud. Let students point first. Help: a ten frame for 6 + 4; count the coins in 5s; touch each rod, then each cube; 4 tens and 3 tens with rods.",
       dict(prereq=["In this problem we find the bond to 10 for 8.", "In this problem we split 5 into 2 parts.", "In this problem we add 10 + 3."],
            ido=["In this problem we find 6 + 5. We make the ten first.", "In this problem we find 18 + 7. We jump to 20 first.", "In this problem we find 28 + 7. What is the same?"],
            wedo=["In this problem we find 8 + 4 on ten frames.", "In this problem we find 25 + 7 on a number line.", "",
                  "In this problem we find 59 + 5. We jump to 60 first.", "In this problem we help Jack finish 78 + 6."],
            youdo=["In this problem we jump on the number line from 16.", "In this problem we find 7 + 5 with ten frames.", "In this problem we split 6 to find 9 + 6.",
                   "In this problem we make the ten with no picture.", "", "In this problem we find 47 + 5 with base 10.", "In this problem we add bigger numbers.",
                   "In this problem we check Max. Is 17 + 5 = 21?", "In this problem we find 76 + 8 with 2 jumps.", ""],
            exit=["In this problem we find 8 + 5. We make a ten.", "In this problem we find 18 + 4."]),
       dict(prereq=[[{"k": "tenframe", "count": 8}], [{"k": "partwhole", "whole": 5, "parts": [4, "?"]}], [{"k": "tenframe", "count": 10, "count2": 3}]],
            ido=[[{"k": "tenframe", "count": 6, "count2": 5}], [{"k": "numberline", "from": 18, "to": 25, "jumps": [[18, 20, "+2"], [20, 25, "+5"]]}],
                 [{"k": "numberline", "from": 28, "to": 35, "jumps": [[28, 30, "+2"], [30, 35, "+5"]]}]],
            wedo=[[{"k": "tenframe", "count": 8, "count2": 4}], [{"k": "numberline", "from": 25, "to": 33, "jumps": [[25, 30, "+5"], [30, 32, "+2"]]}], None,
                  [{"k": "numberline", "from": 59, "to": 65, "jumps": [[59, 60, "+1"], [60, 64, "+4"]]}], [{"k": "partwhole", "whole": 6, "parts": [2, "?"]}, {"k": "numberline", "from": 78, "to": 85}]],
            youdo=[[{"k": "numberline", "from": 16, "to": 22}], [{"k": "tenframe", "count": 7, "count2": 5}], [{"k": "partwhole", "whole": 6, "parts": ["?", "?"]}],
                   [{"k": "numberline", "from": 10, "to": 30}], None, [{"k": "bundles", "tens": 4, "ones": 7}], [{"k": "hundred", "end": 100}],
                   [{"k": "numberline", "from": 17, "to": 23}], [{"k": "numberline", "from": 76, "to": 85}], None],
            exit=[[{"k": "tenframe", "count": 8, "count2": 5}], [{"k": "numberline", "from": 18, "to": 23}]]))

# page cap (G1: 5 pages): the column and "10 + ___" test formats stay on the main sheet; 28 + 7, 59 + 5 and the 2nd list go
_ido, _wd, _yd = L["ido"], L["wedo"], L["youdo"]
L["ido"] = _ido[:2]
L["wedo"] = [_wd[0], _wd[2], _wd[1], _wd[4]]
_col = _yd[9]; _col["stars"] = 2; _col["guide"] = _col["guide"].replace("★★★ ", "★★ ").replace(" Skip if overloaded.", "")
L["youdo"] = _yd[:3] + [_col, _yd[4], _yd[3], _yd[5], _yd[7], _yd[8]]
