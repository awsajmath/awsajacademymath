"""G1 · Add to the next 10.
Sources: WRM Y2 Autumn Block 2 Step 8 teaching slides, worksheet, TA pre-teach, answers, true or false, and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: ten frames filled to the next 10 with the new
counters in yellow, base 10 with yellow ones added, and a ones number line that lands on the multiple of 10."""
import svg
from lessons import SBOX, lines, yes_no, _gd, choices
from defs._g1_w10 import bridge_line, eq, eqs
from defs._k_w09 import tfn, b10, _w
import re
from defs._yb26 import nowrite


def tall(s, pad=18):
    """room above a number line so a big jump label (+7, +8) is not cut off."""
    return re.sub(r'viewBox="0 0 ([\d.]+) ([\d.]+)" width="([\d.]+)" height="([\d.]+)"',
                  lambda m: f'viewBox="0 -{pad} {m[1]} {float(m[2]) + pad:g}" width="{m[3]}" height="{float(m[4]) + pad:g}"', s, count=1)

STEM = "The bond to 10 for {S} is {S}. I add {S} to get to {S}."

L = dict(
    id="G1_Add_to_the_next_10", warm_h=30, check_h=46,
    tools=["tenframe", "rod", "cube", "numberline", "counters"],
    grade="Grade 1",
    title="Add to the next 10",
    ican="I can use a bond to 10 to add to the next 10.",
    ccss="1.NBT.C.4, 1.OA.C.6",
    wrm="WRM Year 2 · Autumn Block 2 · Step 8",
    warm_domains=["Add", "Place value", "Compare", "Add tens"],
    warm=[],   # replaced by the 4-box spaced warm-up L["warm4"] (yb26)
    prereq=[
        dict(q=f'<div class="vis">{tfn(7, cell=26)}</div><p class="big">7 + {SBOX} = 10</p>', a="3", slide="7 + ___ = 10"),
        dict(q=f'Write how many ones are in 57.<p class="big">{SBOX}</p>', a="7", slide="Write how many ones are in 57."),
        dict(q=f'Write the <b>next 10</b> after 43.<p class="big">{SBOX}</p>', a="50", slide="Write the next 10 after 43."),
    ],
    intro=dict(
        vocab=[("bond to 10", "2 numbers that make 10"), ("next 10", "the multiple of 10 just after"), ("multiple of 10", "10, 20, 30 ...")],
        svg=tall(bridge_line(40, 50, hops=[(43, 50)], unit=56)),
        rule="Look at the ones. 43 has 3 ones. The bond to 10 for 3 is 7. 43 + 7 = 50.",
        stem="The bond to 10 for ___ is ___. I need to add ___ to get to the next 10.",
    ),
    ido=[
        dict(prompt="Use the ten frames.", svg=nowrite(tfn(16, cell=28, add=4, per=2)), work=eqs("6 + 4 = {B}", "16 + 4 = {B}"), a="10 · 20",
             notes="SAY: '6 and 4 make 10. 16 has 6 ones, so 16 + 4 fills the frame: 20.' ASK: 'What would 26 + 4 be?' (30)."),
        dict(prompt="Use the number line. Work out 43 + ___ = 50.", svg=tall(bridge_line(40, 50, hops=[(43, 50)], unit=46)), work=eq("43 + {B} = 50"),
             a="The bond to 10 for 3 is 7. 43 + 7 = 50.",
             notes="THINK ALOUD: '43 has 3 ones. The bond to 10 for 3 is 7. I add 7 to get to 50.' Jump from 43 to 50 and label it +7."),
        dict(prompt="Add ones to make the next 10.", svg=b10(57, s=13, add=3), work=eq("57 + {B} = 60"), a="3",
             notes="DO: Build 57. Add yellow ones until the ones make a ten: 58, 59, 60. SAY: '7 needs 3. 57 + 3 = 60.' Do not count all the cubes."),
    ],
    wedo=[
        dict(prompt="Draw ones to make the next 10.", svg=_w(b10(84, s=12)), work=eq("84 + {B} = 90"), a="6",
             notes="Partners: A says 'The bond to 10 for 4 is 6.' B says '84 + 6 = 90.' ASK: 'Why 90, not 100?'"),
        dict(prompt="Find the next 10.", work=eqs("The next 10 after 37 is {B}.", "37 + {B} = {B}"), a="40 · 37 + 3 = 40",
             notes="ASK: 'How many tens in 37? 3. The next ten is 4 tens: 40.' 'The bond to 10 for 7 is 3.'"),
        dict(prompt="Reem says: “2 + 8 = 10, so 72 + 8 = 80.” Is Reem right?", svg=tall(bridge_line(70, 80, hops=[(72, 80)], unit=40)), work=yes_no(),
             a="Yes. 72 has 2 ones. 2 + 8 = 10, so 72 + 8 = 80.",
             notes="ASK: 'Which ones digit? 2. Bond to 10 for 2? 8.' Jump on the line from 72 to 80 to check."),
        dict(prompt="Find the missing number.", svg=bridge_line(20, 30, unit=40, write=True), work=eq("{B} + 26 = 30"), a="4",
             notes="SAY: 'The box is first now. It still asks: what goes with 26 to make 30?' Draw the jump 26 to 30. 'Bond for 6 is 4.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw 2 counters in the ten frames.", svg=tfn(28, cell=46, per=3, write=True), work=eqs("8 + 2 = {B}", "28 + 2 = {B}"), a="10 · 30"),
        dict(stars=1, prompt="Draw ones to make the next 10.", svg=_w(b10(64, s=12)), work=eq("64 + {B} = 70"), a="6"),
        dict(stars=1, prompt="Write the next 10.", work=eqs("27 → {B}", "16 → {B}", "45 → {B}", "81 → {B}"), a="30 · 20 · 50 · 90"),
        dict(stars=2, prompt="Use the number line.", svg=bridge_line(30, 40, unit=60, write=True), work=eq("32 + {B} = 40"), a="8"),
        dict(stars=2, prompt="Fill in the missing numbers.", work=eqs("47 + {S} = 50", "75 + {S} = 80", "18 + {S} = 20", "91 + {S} = 100"), a="3 · 5 · 2 · 9"),
        dict(stars=2, prompt="Fill in the missing numbers.", work=eqs("{S} + 62 = 70", "{S} + 39 = 40", "80 = 74 + {S}", "100 = {S} + 93"), a="8 · 1 · 6 · 7"),
        dict(stars=3, prompt="Majid says: “4 + 6 = 10, so 14 + 6 = 20 and 24 + 6 = 30.” Write 3 more facts like Majid.", work=eqs("{B} + 6 = {B}", "{B} + 6 = {B}", "{B} + 6 = {B}"),
             a="e.g. 34 + 6 = 40, 44 + 6 = 50, 54 + 6 = 60"),
        dict(stars=3, prompt="Saad says: “56 + 5 = 60.” Is Saad right?", svg=bridge_line(50, 60, unit=36, write=True), work=yes_no() + eq("56 + {B} = 60"),
             a="No. The bond to 10 for 6 is 4. 56 + 4 = 60."),
    ],
    exit=[
        dict(wide=True, prompt="Work out the missing number.", work=eq("67 + {B} = 70"), svg=bridge_line(60, 70, unit=44, write=True), a="3"),
        dict(wide=True, prompt="Find the missing number. Say the bond.", work=eq("{B} + 53 = 60") + eq("The bond to 10 for 3 is {B}."), a="7"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 8 · Add to the next 10"
L["guide_url"] = "https://drive.google.com/file/d/1RL0LNMbHQO2T8TMU7X9ZspFkF1CCqkjV/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Look at the ones digit and add its bond to 10 to land on the next 10: “The bond to 10 for ___ is ___. I need to add ___ to get to the next 10.”</p>
<div class="dnm"><b>Do not miss:</b> the ones digit decides how much to add (57 has 7 ones, add 3, make 60). The missing number can be in any position: ___ + 53 = 60.</div>
<h4>Key model</h4><p>Ten frames and base 10 filling to a ten, then a number line landing on the multiple of 10.</p>
<h4>Avoid</h4><p>Counting on in ones. Adding past the ten (next step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: tens and ones, time, length, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bonds to 10: 7 + 3.</li><li>Ones in a 2-digit number: 57 has 7 ones.</li><li>The next 10 after 43 is 50.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not automatic, stay there. Run the instructional assistant pre-teach: 4 + ___ = 10 on a ten frame, then 14 + ___ = 20.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>bond to 10</b> = 2 numbers that make 10</li><li><b>next 10</b> = the multiple of 10 just after the number</li><li><b>multiple of 10</b> = 10, 20, 30 ...</li></ul>
<h4>Teacher words</h4><ul><li>“How many ones? What is the bond to 10?”</li><li>“What is the next 10?”</li><li>“What is the same? What is different?”</li></ul>
<h4>Routine</h4><p>Read the ones, say the bond, land on the ten, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Warm the bonds to 10.</li><li>Read the number: how many ones?</li><li>Say the bond to 10 for those ones.</li><li>Show it landing on the ten (frame, base 10, line).</li><li>Say the stem.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts ones one by one:</b> “Use the bond: 7 needs 3.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the bond to 10, B says the addition. Swap.</p>
<h4>Watch for</h4><ul><li><b>Wrong ten (84 + 6 = 100):</b> “8 tens, the next ten is 9 tens: 90.”</li><li><b>Box first confuses them:</b> “It still asks what goes with 26 to make 30.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, base 10 and bond strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: ten frames, base 10 and ___ + ___ = next 10. Leave the reasoning (★★★) until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>67 + 3 = 70. Shows: ones, bond, next ten.</li><li>7 + 53 = 60, bond for 3 is 7. Shows: missing number in a different place.</li></ul>
<h4>Show call</h4><p>Show 22 + ___ = 30, 23 + ___ = 30, 24 + ___ = 30, 25 + ___ = 30. “What do you notice? Why does the missing number go down by 1?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The bond to 10 for ___ is ___. I need to add ___ to get to the next 10.”</p><h4>Support</h4><p>Ten frames, base 10, a 0 to 100 line and a bonds to 10 strip.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Allow cubes to check the length.")
for p, g in zip(L["prereq"], [
    _gd(point="Bonds to 10 on a ten frame.", say="“Count the empty squares.”", ell="Frame: “7 and 3 make 10.”", tier2="Put counters in the empty squares.",
        watch="Writing 17. Response: “7 and what make 10?”", stuck="Gate: if bonds are slow, run the instructional assistant pre-teach first."),
    _gd(point="Ones in a 2-digit number.", say="“How many ones in 57?”", ell="Point to the ones digit: “ones.”", tier2="Build 57 with base 10; point to the cubes.",
        watch="Writing 5. Response: “5 is the tens. Which digit is ones?”"),
    _gd(point="The next multiple of 10.", say="“Next 10 after 43?”", ell="Teach “next”.", tier2="Count on a number line to the ten.",
        watch="Writing 40 or 44. Response: “40 is before 43. The next ten is after.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The ones digit and its bond to 10 take you to the next ten.", ell="Pre-teach 3 words: bond to 10, next 10, multiple of 10. Point to 40 and 50 on the line.",
                       student="“The bond to 10 for ___ is ___. I need to add ___ to get to the next 10.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill a ten frame, then a 2-digit number on base 10.")
for p, g in zip(L["ido"], [
    _gd(point="6 + 4 = 10, so 16 + 4 = 20.", say="“16 has 6 ones. 6 and 4 make 10.”", student="“16 + 4 = 20.”", ell="Point to the yellow counters: “add 4.”",
        tier2="Students fill real ten frames.", watch="Writing 21. Response: “Count only to the full frame: 20.”"),
    _gd(point="Number line: jump to the next ten.", say="“43 has 3 ones. Bond for 3 is 7.”", student="“The bond to 10 for 3 is 7. I add 7 to get to 50.”",
        steps="1. Ones: 3. 2. Bond to 10 for 3: 7. 3. Jump to 50. 4. 43 + 7 = 50.", ell="Choral read the stem.", tier2="Count the marks 44 to 50 to check once.",
        watch="Writing 6 (counting marks). Response: “Count the jumps, not the start.”"),
    _gd(point="Base 10: fill the ones to a ten.", say="“7 needs 3.”", student="“57 + 3 = 60.”", ell="Teach “fill up”.", tier2="Students add real cubes to 57.",
        watch="Counting all 57. Response: “Look at the ones only.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Next ten: 84 to 90.", say="“Bond for 4 is 6.”", student="“84 + 6 = 90.”", ell="Partners say both lines.", tier2="Add 6 yellow cubes.",
        watch="Writing 16 or saying 100. Response: “8 tens. The next ten is 90.”"),
    _gd(point="Name the next ten, then the bond.", say="“3 tens. The next ten is 4 tens.”", student="“37 + 3 = 40.”", ell="Frame: “The next 10 after 37 is 40.”",
        tier2="Use a 30 to 40 number line.", watch="Writing 30. Response: “30 is before 37.”"),
    _gd(point="Check a claim with the bond.", say="“Which ones digit? Bond for 2?”", student="“Reem is right. 2 + 8 = 10.”", ell="Thumbs up for yes, down for no.",
        tier2="Jump on the line.", watch="Saying no because 72 + 8 looks big. Response: “Jump it: 72 to 80.”"),
    _gd(point="Missing number first.", say="“What goes with 26 to make 30?”", student="“4 + 26 = 30.”", ell="Read “___ + 26 = 30” as “what and 26 make 30?”",
        tier2="Draw the jump from 26 to 30.", watch="Writing 56 (adding). Response: “26 and what make 30?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="8 + 2 = 10, so 28 + 2 = 30.", ell="Frame: “8 and 2 make 10.”", tier2="Put real counters on the frames.", steps="1. 8 + 2 = 10. 2. 28 has 8 ones. 3. 28 + 2 = 30.",
        tell="“Your 2 counters fill the last frame.”", watch="Writing 210. Response: “2 full frames and 1 more full frame: 30.”"),
    _gd(point="Base 10 to 70.", ell="Frame: “The bond to 10 for 4 is 6.”", tier2="Add cubes one at a time to check.", steps="1. Ones: 4. 2. Bond for 4: 6. 3. 64 + 6 = 70.",
        tell="“Look at the ones only.”", watch="Writing 4. Response: “4 is the ones you have. How many more?”"),
    _gd(point="Name the next ten.", ell="Read the arrow as “next ten”.", tier2="Use a hundred square: go to the end of the row.", steps="1. Read the tens. 2. Add 1 ten. 3. Write it: 27 → 30.",
        tell="“The next ten is bigger than the number.”", watch="27 → 20. Response: “20 is before 27.”"),
    _gd(point="★★ Draw the jump to 40.", ell="Say the stem before writing.", tier2="Count the marks to check once.", steps="1. Find 32. 2. Bond for 2 is 8. 3. Draw a jump to 40. 4. Write 8.",
        tell="“Land on the ten.”", watch="Writing 7. Response: “Count jumps, not marks.”"),
    _gd(point="★★ Use the bond, no picture.", ell="Choral: “bond for 7 is 3.”", tier2="Give a bonds to 10 strip.", steps="1. Read the ones. 2. Say its bond to 10. 3. Write it.",
        tell="“The answer is always the bond for the ones.”", watch="91 + 19. Response: “The next ten after 91 is 100.”"),
    _gd(point="★★ Missing number in any place.", ell="Teach “=” as “is the same as”.", tier2="Cover all but one line.", steps="1. Find the 2-digit number. 2. Bond for its ones. 3. Write it.",
        tell="“Look out: the box can be first, and the ten can be on the left.”", watch="___ + 39 = 40: writing 11. Response: “Bond for 9 is 1.”"),
    _gd(point="★★★ The same bond each ten.", ell="Frame: “34 + 6 = 40.”", tier2="Use the hundred square: down one row each time.", steps="1. Majid's ones are 4. 2. Keep 4 ones, next ten up: 34, 44, 54. 3. Add 6 each time.",
        tell="“The ones stay 4. The tens go up.”", watch="Writing 35 + 6. Response: “Keep 4 ones.”", reveals="Generalizes the bond. Skip if overloaded."),
    _gd(point="★★★ Check with the bond.", ell="Frame: “Saad is wrong. 56 + 4 = 60.”", tier2="Jump on the line.", steps="1. Ones: 6. 2. Bond for 6 is 4. 3. Circle No. 4. Write 4.",
        tell="“Check the ones digit.”", watch="Agreeing with Saad. Response: “56 + 5: jump it. Where do you land?”", reveals="Justifies with the bond. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Ones, bond, next ten.", reveals="3. Students who count on in ones or write 13 need tomorrow's pre-teach.", ell="Read aloud.",
        tier2="Read aloud; allow the line.", watch="Writing 4 (counting marks). Note it; do not correct during the exit ticket."),
    _gd(point="Missing number first.", reveals="7, bond for 3 is 7.", ell="Read aloud; point to the box.", tier2="Read aloud; allow a bond strip.",
        watch="Writing 113 or 3. Note it for tomorrow."),
]): p["guide"] = g

# ---------- New design (yb26): spaced warm-up, student line, intro + tools on every problem, test formats ----------
from defs._yb26 import finish, W, big, coins_row, mc  # noqa: E402
from defs._yb22 import fix_prompts  # noqa: E402
from lessons import BOX  # noqa: E402

L["youdo"][5] = dict(stars=2, prompt="Circle the number that makes the next 10.", work=f'<p class="big">64 + {SBOX} = 70</p>' + mc([4, 6, 16]),
    a="b) 6", guide=_gd(intro="In this problem we choose the number that makes the next 10. Assessments ask it this way.",
        steps=["Look at the ones: 64 has 4 ones.", "The bond to 10 for 4 is 6.", "64 + 6 = 70.", "Circle b) 6."],
        tools=[{"k": "numberline", "from": 60, "to": 70, "jumps": [[64, 70, "+?"]]}, {"k": "bundles", "tens": 6, "ones": 4}],
        point="The next 10 needs the bond to 10 for the ones digit.", ell="Read each choice aloud. Frame: “The bond to 10 for 4 is ___.”",
        tier2="Build 64 with base 10. Add ones until the ten is full.", tell="“Check each choice. Only one makes 70.”",
        watch="Circling 4 (same as the ones). Response: “4 + 4 is 8, not 10.”"))
fix_prompts(L)
finish(L, "In this lesson we will add to the next 10. We use a bond to 10.",
       [W(big("8 + 2 ="), "10", "8 + 2 = ___", "Add", "fluency", calc=True),
        W(f'Count the tens and ones.<div class="vis">{svg.base10(4, 0)}</div><p class="big">{BOX}</p>', "40", "Count the tens and ones: 4 tens.", "Place value", "last term"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
        W(f'Circle the <b>greater</b> number.{choices([58, 85])}', "85", "Circle the greater number: 58 or 85.", "Compare", "last month"),
        W(big("60 + 30 ="), "90", "60 + 30 = ___", "Add tens", "last week", calc=True)],
       "add, tens and ones, compare, add tens",
       "Read every box aloud. Let students point first. Help: a ten frame for 8 + 2; count the rods in 10s; compare the tens first; 6 tens and 3 tens with rods.",
       dict(prereq=["In this problem we find the bond to 10 for 7.", "In this problem we find the ones in 57.", "In this problem we find the next 10 after 43."],
            ido=["In this problem we add to 10, then to 20, with ten frames.", "In this problem we find 43 + ___ = 50 on a number line.", "In this problem we add ones to 57 to make 60."],
            wedo=["In this problem we add ones to 84 to make 90.", "In this problem we find the next 10 after 37.", "In this problem we check Reem.", "In this problem we find ___ + 26 = 30."],
            youdo=["In this problem we draw 2 counters to make 30.", "In this problem we draw ones to make 70.", "In this problem we write the next 10.",
                   "In this problem we use a number line to make 40.", "In this problem we fill in the missing numbers.", "",
                   "In this problem we write 3 more facts like Majid.", "In this problem we check Saad."],
            exit=["In this problem we find 67 + ___ = 70.", "In this problem we find ___ + 53 = 60 and say the bond."]),
       dict(prereq=[[{"k": "tenframe", "count": 7}], [{"k": "bundles", "tens": 5, "ones": 7}], [{"k": "hundred", "end": 100, "window": [41, 50]}]],
            ido=[[{"k": "tenframe", "count": 10, "count2": 6}], [{"k": "numberline", "from": 40, "to": 50, "jumps": [[43, 50, "+7"]]}], [{"k": "bundles", "tens": 5, "ones": 7}]],
            wedo=[[{"k": "bundles", "tens": 8, "ones": 4}], [{"k": "hundred", "end": 100, "window": [31, 40]}], [{"k": "numberline", "from": 70, "to": 80, "jumps": [[72, 80, "+8"]]}],
                  [{"k": "numberline", "from": 20, "to": 30}]],
            youdo=[[{"k": "tenframe", "count": 10, "count2": 8}], [{"k": "bundles", "tens": 6, "ones": 4}], [{"k": "hundred", "end": 100}],
                   [{"k": "numberline", "from": 30, "to": 40}], [{"k": "tenframe", "count": 7}], None, [{"k": "hundred", "end": 100}], [{"k": "numberline", "from": 50, "to": 60}]],
            exit=[[{"k": "numberline", "from": 60, "to": 70}], [{"k": "tenframe", "count": 3}]]))
L["wedo"][2]["prompt"] = "Reem says: “2 + 8 = 10, so 72 + 8 = 80.” Circle Yes or No."
L["youdo"][4]["prompt"] = "Complete the additions."
L["youdo"][7]["prompt"] = "Saad says: “56 + 5 = 60.” Circle Yes or No."


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): problem tools with its numbers, support card on every problem, warm-up guides ----------
def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _nx(n):
    t = (n // 10 + 1) * 10; b = t - n
    return dict(concrete=[f"Build {n}: {n // 10} rods and {n % 10} cubes.", f"Add cubes until the ones make a ten: {b} cubes.", f"Swap the 10 cubes for a rod: {t}."],
                visual=[f"Draw a number line {t - 10} to {t}.", f"Draw one jump from {n} to {t}. Label it +{b}."],
                say=f"“{n} has {n % 10} ones. The bond to 10 for {n % 10} is {b}. {n} + {b} = {t}.”",
                tools=[{"k": "bundles", "tens": n // 10, "ones": n % 10}, {"k": "numberline", "from": t - 10, "to": t, "jumps": [[n, t, "+?"]], "answer": b}, {"k": "tenframe", "count": n % 10}])


_sup(L["prereq"][0], concrete=["Put 7 counters on a ten frame.", "Fill the empty squares: 3."], visual=["Draw a part-whole model: 10 is 7 and ?", "Draw 3 dots in the empty squares."],
     say="“7 and 3 make 10.”", tools=[{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"]}])
_sup(L["prereq"][1], concrete=["Build 57: 5 rods and 7 cubes.", "Touch only the cubes: 7 ones."], visual=["Write 57 in a tens and ones chart.", "Circle the digit under O: 7."],
     say="“The right digit is the ones.”", tools=[{"k": "bundles", "tens": 5, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 57}])
_settools(L["prereq"][2], [{"k": "numberline", "from": 40, "to": 50, "marks": [43, {"at": 50, "show": "?"}]}, {"k": "hundred", "window": [41, 50], "shade": [43]}])
_sup(L["prereq"][2], concrete=["Build 43: 4 rods and 3 cubes.", "The next ten is 1 more rod: 5 rods, 50."], visual=["Find 43 on the hundred square.", "Go to the end of its row: 50."],
     say="“43 has 4 tens. The next 10 is 5 tens: 50.”", tools=[{"k": "hundred", "window": [41, 50], "shade": [43]}, {"k": "bundles", "tens": 4, "ones": 3}])
_settools(L["ido"][0], [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "tenframe", "count": 10, "count2": 6}])
_sup(L["ido"][0], concrete=["Put 6 counters on a ten frame. Add 4: full, 10.", "Put a full frame and 6 more. Add 4: 2 full frames, 20."],
     visual=["Draw 6 dots and 4 dots in a ten frame.", "Draw the same next to a full frame: 16 + 4 = 20."], say="“6 and 4 make 10, so 16 and 4 make 20.”",
     tools=[{"k": "tenframe", "count": 6, "count2": 4}, {"k": "tenframe", "count": 10, "count2": 6}])
_sup(L["ido"][1], **_nx(43))
_sup(L["ido"][2], **_nx(57))
_settools(L["wedo"][0], [{"k": "bundles", "tens": 8, "ones": 4}, {"k": "numberline", "from": 80, "to": 90, "jumps": [[84, 90, "+?"]], "answer": 6}])
_sup(L["wedo"][0], **_nx(84))
_settools(L["wedo"][1], [{"k": "hundred", "window": [31, 40], "shade": [37]}, {"k": "numberline", "from": 30, "to": 40, "jumps": [[37, 40, "+?"]], "answer": 3}])
_sup(L["wedo"][1], **_nx(37))
_sup(L["wedo"][2], **_nx(72) | dict(say="“72 has 2 ones. 2 + 8 = 10, so 72 + 8 = 80. Reem is right.”"))
_settools(L["wedo"][3], [{"k": "numberline", "from": 20, "to": 30, "jumps": [[26, 30, "+?"]], "answer": 4}, {"k": "tenframe", "count": 6}])
_sup(L["wedo"][3], **_nx(26) | dict(say="“The box is first. It still asks: what goes with 26 to make 30? 4.”"))
_settools(L["youdo"][0], [{"k": "tenframe", "count": 8, "count2": 2}, {"k": "tenframe", "count": 10, "count2": 8}])
_sup(L["youdo"][0], concrete=["Put 8 counters on a ten frame. Add 2: 10.", "Build 28 on 3 frames. Add 2: 3 full frames, 30."], visual=["Draw 2 dots in the empty squares.", "Count the full frames in 10s: 30."],
     say="“8 and 2 make 10, so 28 and 2 make 30.”", tools=[{"k": "tenframe", "count": 8, "count2": 2}, {"k": "bundles", "tens": 2, "ones": 8}])
_settools(L["youdo"][1], [{"k": "bundles", "tens": 6, "ones": 4}, {"k": "numberline", "from": 60, "to": 70, "jumps": [[64, 70, "+?"]], "answer": 6}])
_sup(L["youdo"][1], **_nx(64))
_settools(L["youdo"][2], [{"k": "hundred", "shade": [27, 16, 45, 81], "multiples": 10}])
_sup(L["youdo"][2], concrete=["Build each number with rods and cubes.", "Add 1 rod and take the cubes away: that is the next 10."], visual=["Find each number on the hundred square.", "Go to the end of its row: 30, 20, 50, 90."],
     say="“The next 10 is the ten just after the number.”", tools=[{"k": "hundred", "shade": [27, 16, 45, 81], "multiples": 10}, {"k": "bundles", "tens": 2, "ones": 7}])
_settools(L["youdo"][3], [{"k": "numberline", "from": 30, "to": 40, "jumps": [[32, 40, "+?"]], "answer": 8}, {"k": "tenframe", "count": 2}])
_sup(L["youdo"][3], **_nx(32))
_settools(L["youdo"][4], [{"k": "tenframe", "count": 7}, {"k": "tenframe", "count": 5}, {"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 1}])
_sup(L["youdo"][4], concrete=["For each number, put its ones on a ten frame: 7, 5, 8, 1.", "Count the empty squares: 3, 5, 2, 9."],
     visual=["Draw a jump to the next ten for each.", "Write the bond on the jump."], say="“The answer is the bond to 10 for the ones.”",
     tools=[{"k": "tenframe", "count": 7}, {"k": "tenframe", "count": 5}, {"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 1}])
_sup(L["youdo"][5], **_nx(64))
_settools(L["youdo"][6], [{"k": "hundred", "window": [1, 70], "shade": [4, 14, 24, 34, 44, 54, 10, 20, 30, 40, 50, 60]}])
_sup(L["youdo"][6], concrete=["Build 34. Add 6 cubes: 40.", "Build 44. Add 6 cubes: 50. Then 54 + 6 = 60."], visual=["On the hundred square, shade 4, 14, 24, 34 ... down the column.", "Each one plus 6 lands on the 10 at the end of the row."],
     say="“The ones stay 4. 4 and 6 make 10 every time.”", tools=[{"k": "hundred", "window": [1, 70], "shade": [4, 14, 24, 34, 44, 54, 10, 20, 30, 40, 50, 60]}, {"k": "tenframe", "count": 4, "count2": 6}])
_settools(L["youdo"][7], [{"k": "numberline", "from": 50, "to": 61, "jumps": [[56, 61, "+5"]]}, {"k": "bundles", "tens": 5, "ones": 6}])
_sup(L["youdo"][7], **_nx(56) | dict(say="“56 has 6 ones. The bond to 10 for 6 is 4, not 5. 56 + 5 = 61.”"))
_settools(L["exit"][0], [{"k": "numberline", "from": 60, "to": 70, "jumps": [[67, 70, "+?"]], "answer": 3}, {"k": "tenframe", "count": 7}])
_sup(L["exit"][0], **_nx(67))
_settools(L["exit"][1], [{"k": "numberline", "from": 50, "to": 60, "jumps": [[53, 60, "+?"]], "answer": 7}, {"k": "tenframe", "count": 3}])
_sup(L["exit"][1], **_nx(53))

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 2.", steps=["Show 8 on a ten frame.", "Add 2: it is full.", "Write 10."], point="8 and 2 is a bond to 10.",
        ell="Frame: “8 + 2 = ___.”", tier2="Use a ten frame.", watch="Writing 82. Response: “Add them. Is the frame full?”",
        tools=[{"k": "tenframe", "count": 8, "count2": 2}],
        support=dict(concrete=["Put 8 counters on a ten frame.", "Add 2. The frame is full: 10."], visual=["Draw a ten frame with 8 dots.", "Draw 2 more."],
                     say="“8 and 2 make 10.”", tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [8, 2]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20, 30, 40.", "There are no ones.", "Write 40."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “4 tens is 40.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 4, "ones": 0}],
        support=dict(concrete=["Take 4 ten rods.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 4 sticks.", "Count 10, 20, then the dots."],
                     say="“4 tens is 40.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}])),
    _gd(intro="In this box we compare 58 and 85.", steps=["58 has 5 tens. 85 has 8 tens.", "8 tens is more.", "Circle 85."], point="Compare the tens first.",
        ell="Frame: “___ is greater than ___.”", tier2="Build both with base 10.", watch="Circling 58. Response: “Count the tens in each.”",
        tools=[{"k": "compare", "a": 58, "b": 85}],
        support=dict(concrete=["Build 58 and 85 with rods and cubes.", "Count the rods: 5 and 8."], visual=["Mark 58 and 85 on a 0 to 100 number line.", "85 is further along."],
                     say="“85 has more tens, so it is greater.”", tools=[{"k": "bundles", "tens": 8, "ones": 5}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [58, 85]}])),
    _gd(intro="In this box we add 60 and 30.", steps=["6 tens and 3 tens.", "That is 9 tens.", "Write 90."], point="6 + 3 = 9, so 60 + 30 = 90.",
        ell="Frame: “6 tens and 3 tens is ___ tens.”", tier2="Use rods.", watch="Writing 9. Response: “9 tens is 90.”",
        tools=[{"k": "bundles", "tens": 9, "ones": 0}],
        support=dict(concrete=["Lay down 6 rods, then 3 rods.", "Count in 10s: 90."], visual=["Draw a number line in 10s.", "Jump 30 from 60: 90."],
                     say="“6 tens and 3 tens is 9 tens.”", tools=[{"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 90, "+30"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 2}, {"k": "partwhole", "whole": 10, "parts": [8, 2]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[8, 10, "+2"]]}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 40}],
        [{"k": "compare", "a": 58, "b": 85}, {"k": "bundles", "tens": 8, "ones": 5}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [58, 85]}],
        [{"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 90, "+30"]]}, {"k": "base10", "a": 60, "b": 30, "op": "+", "cols": ["T", "O"], "answer": 90}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"]}, {"k": "counters", "n": 7, "rows": 5}],
        [{"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 7}, {"k": "hundred", "end": 100, "shade": [57]}],
        [{"k": "numberline", "from": 40, "to": 50, "marks": [43, {"at": 50, "show": "?"}]}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "numberline", "from": 40, "to": 50, "jumps": [[43, 50, "+7"]]}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 3}],
        [{"k": "tenframe", "count": 7}, {"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 7}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 4}, {"k": "base10", "a": 84, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 4}],
        [{"k": "numberline", "from": 30, "to": 40, "jumps": [[37, 40, "+?"]], "answer": 3}, {"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 7}],
        [{"k": "numberline", "from": 70, "to": 80, "jumps": [[72, 80, "+8"]]}, {"k": "base10", "a": 72, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 2}],
        [{"k": "tenframe", "count": 6}, {"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 8, "count2": 2}, {"k": "base10", "a": 28, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 8}],
        [{"k": "tenframe", "count": 4}, {"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 4}],
        [{"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 7}, {"k": "hundred", "shade": [27, 16, 45, 81], "multiples": 10}],
        [{"k": "numberline", "from": 30, "to": 40, "jumps": [[32, 40, "+?"]], "answer": 8}, {"k": "tenframe", "count": 2}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}],
        [{"k": "tenframe", "count": 7}, {"k": "counters", "n": 7, "rows": 5}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "tenframe", "count": 4}, {"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 4}],
        [{"k": "tenframe", "count": 4, "count2": 6}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "ends", "marks": [4, 10, 14, 20, 24, 30]}, {"k": "partwhole", "whole": 10, "parts": [4, 6]}],
        [{"k": "numberline", "from": 50, "to": 61, "jumps": [[56, 61, "+5"]]}, {"k": "base10", "a": 56, "b": 5, "op": "+", "cols": ["T", "O"], "answer": 61}, {"k": "tenframe", "count": 6}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 7}, {"k": "base10", "a": 67, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 7}],
        [{"k": "tenframe", "count": 3}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 8, "count2": 2}),
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "base10", "a": 58, "b": 85, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [58, 85]}),
        ({"k": "bundles", "tens": 9, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 90, "+30"]]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"]}),
        ({"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 7}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "window": [41, 50], "shade": [43]}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 6, "count2": 4}, {"k": "tenframe", "count": 10, "count2": 6}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 40, "to": 50, "jumps": [[43, 50, "+?"]], "answer": 7}),
        ({"k": "base10", "a": 57, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 60, "jumps": [[57, 60, "+?"]], "answer": 3}),
    ],
    "wedo": [
        ({"k": "base10", "a": 84, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 80, "to": 90, "jumps": [[84, 90, "+?"]], "answer": 6}),
        ({"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "jumps": [[37, 40, "+?"]], "answer": 3}),
        ({"k": "base10", "a": 72, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 70, "to": 80, "jumps": [[72, 80, "+?"]], "answer": 8}),
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 20, "to": 30, "jumps": [[26, 30, "+?"]], "answer": 4}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 8, "count2": 2}, {"k": "bundles", "tens": 2, "ones": 8}),
        ({"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 60, "to": 70, "jumps": [[64, 70, "+?"]], "answer": 6}),
        ({"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [27, 16, 45, 81], "multiples": 10}),
        ({"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "jumps": [[32, 40, "+?"]], "answer": 8}),
        ({"k": "tenframe", "count": 7}, {"k": "tenframe", "count": 5}),
        ({"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 60, "to": 70, "jumps": [[64, 70, "+?"]], "answer": 6}),
        ({"k": "hundred", "window": [1, 70], "shade": [4, 14, 24, 34, 44, 54, 10, 20, 30, 40, 50, 60]}, {"k": "tenframe", "count": 4, "count2": 6}),
        ({"k": "base10", "a": 56, "b": 5, "op": "+", "cols": ["T", "O"], "answer": 61}, {"k": "numberline", "from": 50, "to": 60, "jumps": [[56, 60, "+?"]], "answer": 4}),
    ],
    "exit": [
        ({"k": "base10", "a": 67, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 60, "to": 70, "jumps": [[67, 70, "+?"]], "answer": 3}),
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 50, "to": 60, "jumps": [[53, 60, "+?"]], "answer": 7}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 + 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 8, 'count2': 2}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[58, 85], answer=85, correct_when='Points to or taps 85: 85', tool={'k': 'compare', 'a': 58, 'b': 85}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 30 with your number cards.', choices=[89, 90, 91], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'bundles', 'tens': 9, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'base10', 'a': 57, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'numberline', 'from': 40, 'to': 50, 'marks': [43, {'at': 50, 'show': '?'}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '6 + 4 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '16 + 4 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 10 and 20 (or holds up the cards): 10 · 20', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: The bond to 10 for 3 is 7. 43 + 7 = 50.', tool={'k': 'numberline', 'from': 40, 'to': 50, 'jumps': [[43, 50, '+7']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7}),
    ],
    "wedo": [
        dict(mode='build', prompt='Put counters to make the next 10.', correct_when='Builds it: 6', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The next 10 after 37 is ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '37 + ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '37 + 3 = ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says 40, 37, 3 and 40 (or holds up the cards): 40 · 37 + 3 = 40', tool={'k': 'numberline', 'from': 30, 'to': 40, 'jumps': [[37, 40, '+?']], 'answer': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Reem right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 72 has 2 ones. 2 + 8 = 10, so 72 + 8 = 80.', tool={'k': 'numberline', 'from': 70, 'to': 80, 'jumps': [[72, 80, '+8']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 6}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 2 counters in the ten frames.', correct_when='Builds it: 10 · 30', tool={'k': 'tenframe', 'count': 8, 'count2': 2}),
        dict(mode='build', prompt='Put counters to make the next 10.', correct_when='Builds it: 6', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '27 → ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '16 → ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '45 → ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '81 → ___.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}], correct_when='Says 30, 20, 50 and 90 (or holds up the cards): 30 · 20 · 50 · 90', tool={'k': 'base10', 'a': 27, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numberline', 'from': 30, 'to': 40, 'jumps': [[32, 40, '+?']], 'answer': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '47 + ___ = 50.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '75 + ___ = 80.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '18 + ___ = 20.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '91 + ___ = 100.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 3, 5, 2 and 9 (or holds up the cards): 3 · 5 · 2 · 9', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 6, 16], answer=6, correct_when='Points to or taps 6: b) 6', tool={'k': 'tenframe', 'count': 4}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ + 6 = ...', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}, {'prompt': '34 + 6 = ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '___ + 6 = ...', 'choices': [43, 44, 45], 'answer': 44, 'card': 'number'}, {'prompt': '44 + 6 = ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '___ + 6 = ...', 'choices': [53, 54, 55], 'answer': 54, 'card': 'number'}, {'prompt': '54 + 6 = ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says e.g. 34 + 6 = 40, 44 + 6 = 50, 54 + 6 = 60 (or holds up the cards): e.g. 34 + 6 = 40, 44 + 6 = 50, 54 + ...', tool={'k': 'tenframe', 'count': 4, 'count2': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The bond to 10 for 6 is 4. 56 + 4 = 60.', tool={'k': 'numberline', 'from': 50, 'to': 61, 'jumps': [[56, 61, '+5']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 3}),
    ],
})
