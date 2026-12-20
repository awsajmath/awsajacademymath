"""G1 · Bonds to 100 (tens).
Sources: WRM Y2 Autumn Block 2 Step 4 teaching slides, worksheet, TA pre-teach, answers, true or false, and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two groups of tens rods, a 100-bead rekenrek and a
shaded hundred square, so 100 stays whole and visible."""
import svg
from lessons import SBOX, lines, choices, yes_no, _gd
from defs._g1_w10 import eq, eqs
from defs._k_w09 import trk, rod_ones
from defs._g1_w09 import rek, tens2, hsq

IF = "If {S} + {S} = 10, then {S} + {S} = 100."

L = dict(
    id="G1_Bonds_to_100_tens", warm_h=30, check_h=46,
    tools=["rod", "hundred", "counters", "tenframe"],
    grade="Grade 1",
    title="Bonds to 100 (tens)",
    ican="I can use bonds to 10 to find bonds to 100 in tens.",
    ccss="1.NBT.B.2, 1.NBT.C.4, K.OA.A.4",
    wrm="WRM Year 2 · Autumn Block 2 · Step 4",
    warm_domains=["Add", "Place value", "Place value", "10 more"],
    warm=[],   # replaced by the 4-box spaced warm-up L["warm4"] (yb26)
    prereq=[
        dict(q=f'<p class="big">3 + {SBOX} = 10</p>', a="7", slide="3 + ___ = 10"),
        dict(q=f'<div class="vis">{rod_ones(s=12)}</div><p class="big">1 ten = {SBOX} ones</p>', a="10", slide="1 ten = ___ ones"),
        dict(q=f'Count in tens.<div class="vis">{trk([60, 70, 80, None, None], cell=48, h=46, fs=22)}</div>', a="90, 100", slide="60, 70, 80, ___, ___"),
    ],
    intro=dict(
        vocab=[("ten", "10 ones"), ("hundred", "10 tens"), ("bond to 100", "2 numbers that make 100")],
        svg=svg.side_by_side(tens2(3, 7, s=16), rek(3, r=8), gap=40),
        rule="3 + 7 = 10, so 3 tens + 7 tens = 10 tens. 30 + 70 = 100.",
        stem="If ___ + ___ = 10, then ___ + ___ = 100.",
    ),
    ido=[
        dict(prompt="What bonds can you see?", svg=tens2(3, 7, s=14), work=eqs("3 + 7 = {B}", "30 + 70 = {B}"), a="3 + 7 = 10 · 30 + 70 = 100",
             notes="SAY: '3 sticks and 7 sticks: 3 + 7 = 10 sticks.' Count in tens: '10, 20, 30 ... 100.' 'Same digits. Now they are tens: 30 + 70 = 100.'"),
        dict(prompt="What bonds can you see?", svg=tens2(1, 9, s=14), work=eqs("1 + 9 = {B}", "10 + {B} = 100"), a="1 + 9 = 10 · 10 + 90 = 100",
             notes="THINK ALOUD: '1 ten and 9 tens. 1 + 9 = 10, so 10 + 90 = 100.' Write the ones bond above the tens bond."),
        dict(prompt="How many more to make 100?", svg=rek(7, r=11), work=eq("70 + {B} = 100"), a="30",
             notes="DO: Count the red rows in tens: 70. ASK: 'How many white rows?' 3 rows: 30. SAY: '7 + 3 = 10, so 70 + 30 = 100.' All 100 beads stay."),
    ],
    wedo=[
        dict(prompt="The yellow is 50. Find the white.", svg=hsq(5, cell=26), work=eq("50 + {B} = 100"), a="50 + 50 = 100",
             notes="ASK: 'How many rows are yellow? 5 tens: 50. How many white? 50.' Partners say: 'If 5 + 5 = 10, then 50 + 50 = 100.'"),
        dict(prompt="How many more to make 100?", svg=rek(9, r=11), work=eq("90 + {B} = 100"), a="10",
             notes="ASK: 'What goes with 9 to make 10? 1. So 90 + 10 = 100.' Count the white row to check: 1 row is 10."),
        dict(prompt="Ebtisam says: “3 + 7 = 10, so 30 + 7 = 100.” What mistake has Ebtisam made?", work=lines(1) + eq("30 + {B} = 100"),
             a="Ebtisam only made one number into tens. 30 + 70 = 100.",
             notes="ASK: 'Is 30 + 7 really 100? It is 37!' SAY: 'Both numbers become tens: 30 and 70.' Build it with rods to check."),
        dict(prompt="Which is NOT a bond to 100? Circle it.", work=choices(["30 + 70", "60 + 40", "20 + 90"]), a="20 + 90 (2 + 9 is 11, not 10)",
             notes="Partners check each one with the bond to 10: 3 + 7, 6 + 4, 2 + 9. ASK: 'Which bond is not 10?' 2 + 9 = 11, so 20 + 90 = 110."),
    ],
    youdo=[
        dict(stars=1, prompt="How many more to make 100?", svg=rek(6, r=11), work=eq("60 + {B} = 100"), a="40"),
        dict(stars=1, prompt="What bonds can you see?", svg=tens2(2, 8, s=14), work=eqs("2 + 8 = {B}", "20 + 80 = {B}"), a="10 · 100"),
        dict(stars=1, prompt="Fill in the missing numbers.", work=eqs("5 + {B} = 10", "50 + {B} = 100"), a="5 · 50"),
        dict(stars=2, prompt="Fill in the missing numbers.", work=eqs("{B} + 10 = 100", "100 = 40 + {B}", "{B} + 20 = 100"), a="90 · 60 · 80"),
        dict(stars=2, prompt="Use the bond to 10.", work=eqs("{S} + {S} = 10, so", "{S} + {S} = 100.", "{S} + {S} = 10, so", "{S} + {S} = 100."), a="Any 2, e.g. 6 + 4 = 10, 60 + 40 = 100 · 9 + 1 = 10, 90 + 10 = 100"),
        dict(stars=2, prompt="Complete the pattern. What do you notice?", work=eqs("10 + 90 = 100", "20 + {B} = 100", "30 + {B} = 100", "40 + {B} = 100"),
             a="80 · 70 · 60: one number goes up 10, the other goes down 10."),
        dict(stars=3, prompt="Hamad says: “6 + 40 = 100.” Is Hamad right?", svg=tens2(6, 4, s=12), work=yes_no() + eq("{B} + 40 = 100"),
             a="No. 6 + 40 = 46. 60 + 40 = 100."),
        dict(stars=3, prompt="Write 3 different bonds to 100. Use tens.", work=eqs("{B} + {B} = 100", "{B} + {B} = 100", "{B} + {B} = 100"),
             a="Any 3, e.g. 10 + 90, 50 + 50, 70 + 30"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=rek(4, r=8), work=eq("40 + {B} = 100"), a="60 (4 tens + 6 tens = 10 tens)"),
        dict(wide=True, prompt="If 8 + 2 = 10, what is 80 + ___ = 100? How do you know?", work=eq("80 + {B} = 100") + lines(1),
             a="20. 8 + 2 = 10, so 8 tens + 2 tens = 10 tens = 100."),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 4 · Bonds to 100 (tens)"
L["guide_url"] = "https://drive.google.com/file/d/1kIhrqwlOv6lI-0DiyPoPPbIAJj2V_TMZ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A bond to 10 gives a bond to 100 in tens: “If 3 + 7 = 10, then 30 + 70 = 100.”</p>
<div class="dnm"><b>Do not miss:</b> same digits, now counting tens. BOTH numbers become tens: 30 + 7 is not 100. Ebtisam's 2 + 80 = 100 is wrong.</div>
<h4>Key model</h4><p>Tens rods to 100, then the 100-bead rekenrek (100 stays whole and visible).</p>
<h4>Avoid</h4><p>Bonds to 100 that are not tens (45 + 55): later.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: time, data, length, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bonds to 10: 3 + 7.</li><li>1 ten = 10 ones.</li><li>Count in tens to 100.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not automatic, stay there. Run the instructional assistant pre-teach (recall all bonds to 10) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten</b> = 10 ones</li><li><b>hundred</b> = 10 tens</li><li><b>bond to 100</b> = 2 numbers that make 100</li></ul>
<h4>Teacher words</h4><ul><li>“What is the same? What is different?”</li><li>“How many more tens to make 100?”</li><li>“Which bond to 10 helps?”</li></ul>
<h4>Routine</h4><p>Bond to 10 first, then the tens bond under it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Say the bond to 10.</li><li>Swap ones for tens: 3 sticks is 30.</li><li>Count in tens to 100.</li><li>Say “3 tens + 7 tens = 100.” Write it.</li></ol>
<h4>Watch for</h4><ul><li><b>30 + 7 = 100:</b> “Both numbers are tens. 7 tens is 70.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the bond to 10, B says the bond to 100. Swap.</p>
<h4>Watch for</h4><ul><li><b>Picks 30 + 70 as the odd one:</b> “Check the bond to 10 for each: 2 + 9 is 11.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep tens rods and a hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read the bond off rods and the rekenrek, and ___ + ___ = 100. Leave the pattern and own bonds (★★★) until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>40 + 60 = 100, 4 tens + 6 tens. Shows: reads and states the tens bond.</li><li>80 + 20 = 100. Shows: maps the bond to 10 to 100 with reasons.</li></ul>
<h4>Show call</h4><p>Ebtisam says: “2 + 8 = 10, so 2 + 80 = 100.” “Do you agree? Fix it.” (No: 20 + 80 = 100.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“If ___ + ___ = 10, then ___ + ___ = 100.”</p><h4>Support</h4><p>Tens rods, a rekenrek or hundred square, a bonds to 10 strip.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Allow cubes to check the length.")
for p, g in zip(L["prereq"], [
    _gd(point="Bonds to 10.", say="“What goes with 3 to make 10?”", ell="Frame: “3 and 7 make 10.”", tier2="Fill a ten frame: 3 red, count the empty squares.",
        watch="Writing 13. Response: “3 and what make 10?”", stuck="Gate: if bonds to 10 are slow, run the instructional assistant pre-teach first."),
    _gd(point="1 ten = 10 ones.", say="“How many ones in one ten stick?”", ell="Hold up a stick: “one ten, ten ones.”", tier2="Lay 10 cubes along a rod.",
        watch="Writing 1. Response: “Count the cubes.”"),
    _gd(point="Count in tens to 100.", say="“60, 70, 80 ...”", ell="Stretch “nine-TY”, “one hun-dred”.", tier2="Point to rods while counting.",
        watch="Writing 81. Response: “1 more ten, not 1 more.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A bond to 10 in ones is a bond to 100 in tens.", ell="Pre-teach 3 words: ten, hundred, bond to 100. Hold up rods for each.",
                       student="“If ___ + ___ = 10, then ___ + ___ = 100.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: 10 real tens rods split into 2 groups.")
for p, g in zip(L["ido"], [
    _gd(point="3 sticks + 7 sticks: 30 + 70 = 100.", say="“Same digits. Now they are tens.”", student="“3 + 7 = 10, so 30 + 70 = 100.”",
        ell="Point to each group: “3 tens, 7 tens.”", tier2="Students split 10 real rods 3 and 7.", watch="Writing 37. Response: “Count all the rods in tens.”"),
    _gd(point="1 ten and 9 tens.", say="“1 + 9 = 10, so 10 + 90 = 100.”", student="“10 + 90 = 100.”", ell="Frame: “1 ten and 9 tens make 10 tens.”",
        tier2="Cover the 9 rods, count 1; uncover, count on in tens.", watch="Writing 9 for 90. Response: “9 rods. Each is 10.”"),
    _gd(point="Read the bond off the rekenrek.", say="“How many white rows?”", student="“70 + 30 = 100.”", steps="1. Count red rows: 7 tens, 70. 2. Count white rows: 3 tens, 30. 3. 70 + 30 = 100.",
        ell="Teach “row”: run a finger along it.", tier2="Cover the red rows and count the white ones.", watch="Writing 3. Response: “3 rows of 10 is 30.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Half of 100: 50 + 50.", say="“How many rows are yellow?”", student="“If 5 + 5 = 10, then 50 + 50 = 100.”", ell="Partners say the stem together.",
        tier2="Count the yellow rows with a finger.", watch="Writing 5 + 5. Response: “Each row is 10.”"),
    _gd(point="How many more tens to 100.", say="“What goes with 9 to make 10?”", student="“90 + 10 = 100.”", ell="Frame: “9 and 1 make 10.”",
        tier2="Count the white row.", watch="Writing 1. Response: “1 row of 10 is 10.”"),
    _gd(point="Both numbers must be tens.", say="“Is 30 + 7 really 100?”", student="“Ebtisam made only 30 into tens. It is 30 + 70.”",
        ell="Frame: “Ebtisam is wrong because ___.”", tier2="Build 30 + 7 with base 10: it is 37.", watch="Agreeing with Ebtisam. Response: “Build it. Count it.”"),
    _gd(point="Check each with its bond to 10.", say="“Which bond is not 10?”", student="“2 + 9 = 11, so 20 + 90 is not 100.”", ell="Teach “NOT”: shake head.",
        tier2="Write the ones bond under each.", watch="Circling 60 + 40 (order). Response: “6 + 4 is 10. Order does not matter.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Rekenrek: 60 + 40.", ell="Frame: “60 and 40 make 100.”", tier2="Cover the red rows.", steps="1. Red rows: 6 tens. 2. White rows: 4 tens. 3. 60 + 40 = 100.",
        tell="“Count rows, not beads. Each row is 10.”", watch="Writing 4. Response: “4 tens is 40.”"),
    _gd(point="Rods: 2 + 8 and 20 + 80.", ell="Point and say “2 tens, 8 tens”.", tier2="Copy with real rods.", steps="1. Count rods: 2 and 8. 2. 2 + 8 = 10. 3. In tens: 20 + 80 = 100.",
        tell="“First the ones bond, then the tens bond.”", watch="Writing 10 for the second line. Response: “10 tens is 100.”"),
    _gd(point="Bond to 10, then to 100.", ell="Read both lines aloud.", tier2="Give a bonds to 10 strip.", steps="1. 5 + 5 = 10. 2. Same digits as tens: 50 + 50 = 100.",
        tell="“Same digit. Now it is tens.”", watch="Writing 5 in both. Response: “50 needs 5 tens: 50.”"),
    _gd(point="★★ Missing number in different places.", ell="Read “100 = 40 + ___” as “100 is 40 and ___”.", tier2="Use the rekenrek for each.",
        steps="1. Find the tens you know. 2. Bond to 10 for that digit. 3. Write it as tens.", tell="“Look out: 100 can be on the left.”",
        watch="Writing 6 for 60. Response: “Tens: 6 tens is 60.”"),
    _gd(point="★★ Make your own pair.", ell="Partners say their bonds aloud.", tier2="Give a list of bonds to 10 to choose from.",
        steps="1. Pick a bond to 10. 2. Write it. 3. Write the same digits as tens to 100.", tell="“Pick a bond to 10 you know well.”",
        watch="Writing 6 + 4 = 10, then 60 + 4 = 100. Response: “Both numbers become tens.”"),
    _gd(point="★★ Pattern: one up 10, one down 10.", ell="Teach “goes up” and “goes down” with hands.", tier2="Use the rekenrek: move one row each time.",
        steps="1. 20 + ? : bond for 2 is 8, so 80. 2. Then 70. 3. Then 60.", tell="“What changes? What stays 100?”",
        watch="Writing 90 again. Response: “2 + 9 is not 10.”"),
    _gd(point="★★★ Spot the error: 6 is not 60.", ell="Frame: “Hamad is wrong. 6 + 40 is 46.”", tier2="Build 6 + 40 with base 10.",
        steps="1. 6 + 40 = 46, not 100. 2. Circle No. 3. 60 + 40 = 100.", tell="“Is 6 a ten?”", watch="Agreeing with Hamad. Response: “Count it: 40, 41 ... 46.”",
        reveals="Knows both numbers must be tens. Skip if overloaded."),
    _gd(point="★★★ Find bonds yourself.", ell="Frame: “___ + ___ = 100.”", tier2="Allow the rekenrek.", steps="1. Think of a bond to 10. 2. Make both numbers tens. 3. Do 3 different ones.",
        tell="“Make each bond different.”", watch="Writing 50 + 50 three times. Response: “Can you find a new one?”", reveals="Works systematically. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Read and state the tens bond.", reveals="60, 4 tens + 6 tens. Students who write 6 need tomorrow's pre-teach.", ell="Read aloud.",
        tier2="Read aloud; allow the rekenrek.", watch="Writing 6. Note it; do not correct during the exit ticket."),
    _gd(point="Bond to 10 to bond to 100, with a reason.", reveals="20, and a reason using 8 + 2 = 10.", ell="Allow a sentence frame: “8 + 2 = 10, so ___.”",
        tier2="Read aloud; accept a spoken reason.", watch="Writing 2. Note it for tomorrow."),
]): p["guide"] = g

# ---------- New design (yb26): spaced warm-up, student line, intro + tools on every problem, test formats ----------
from defs._yb26 import finish, W, big, coins_row, tf_rows  # noqa: E402
from defs._yb22 import fix_prompts  # noqa: E402
from lessons import BOX  # noqa: E402

L["youdo"][4] = dict(stars=2, prompt="True or false? Circle.", work=tf_rows("40 + 60 = 100", "20 + 70 = 100", "50 + 50 = 100"),
    a="True · False (20 + 80 = 100) · True", guide=_gd(intro="In this problem we decide if each bond to 100 is true or false. Assessments ask it this way.",
        steps=["Cover the 0s: 4 + 6, 2 + 7, 5 + 5.", "Is it a bond to 10?", "Yes: the tens make 100. Circle True.", "No: circle False."],
        tools=[{"k": "hundred", "end": 100, "multiples": 10}, {"k": "rekenrek", "beads": 100, "show": 40}],
        point="4 tens + 6 tens = 10 tens = 100, because 4 + 6 = 10.", ell="Teach “true” (it is right) and “false” (it is wrong). Thumbs up, thumbs down.",
        tier2="Build each with tens rods: do they make 10 rods?", tell="“Look at the tens digits. Do they make 10?”",
        watch="Circling True for 20 + 70. Response: “2 tens and 7 tens is 9 tens: 90.”"))
fix_prompts(L)
finish(L, "In this lesson we will use bonds to 10 to find bonds to 100. We use tens.",
       [W(big("7 + 3 ="), "10", "7 + 3 = ___", "Add", "fluency", calc=True),
        W(f'Count the tens and ones.<div class="vis">{svg.base10(3, 0)}</div><p class="big">{BOX}</p>', "30", "Count the tens and ones: 3 tens.", "Place value", "last term"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
        W(f'Count the tens and ones.<div class="vis">{svg.base10(3, 6)}</div><p class="frame">{BOX} tens</p><p class="frame">{BOX} ones</p>', "3 tens 6 ones (36)", "Count the tens and ones.", "Place value", "last month"),
        W(big("Double 4 ="), "8", "Double 4 = ___", "Doubles", "last week", calc=True)],
       "add, tens and ones, place value, doubles",
       "Read every box aloud. Let students point first. Help: a ten frame for 7 + 3; count the rods in 10s; touch each rod, then each cube; 4 cubes and 4 more for double 4.",
       dict(prereq=["In this problem we find the bond to 10 for 3.", "In this problem we see that 1 ten is 10 ones.", "In this problem we count in tens to 100."],
            ido=["In this problem we see 3 + 7 = 10 and 30 + 70 = 100.", "In this problem we see 1 + 9 = 10 and 10 + 90 = 100.", "In this problem we find 70 + ___ = 100."],
            wedo=["In this problem we write the bond to 100 on the hundred square.", "In this problem we find 90 + ___ = 100.", "In this problem we find Ebtisam's mistake.",
                  "In this problem we find the one that is NOT a bond to 100."],
            youdo=["In this problem we find 60 + ___ = 100.", "In this problem we write the bonds we see.", "In this problem we use 5 + 5 to find 50 + 50.",
                   "In this problem we fill in the missing tens.", "", "In this problem we complete a pattern.", "In this problem we check Hamad. Is 6 + 40 = 100?",
                   "In this problem we write 3 bonds to 100."],
            exit=["In this problem we find 40 + ___ = 100.", "In this problem we use 8 + 2 = 10 to find 80 + ___ = 100."]),
       dict(prereq=[[{"k": "tenframe", "count": 3}], [{"k": "bundles", "tens": 1, "ones": 0}], [{"k": "hundred", "end": 100, "multiples": 10}]],
            ido=[[{"k": "rekenrek", "beads": 100, "show": 30}], [{"k": "rekenrek", "beads": 100, "show": 10}], [{"k": "rekenrek", "beads": 100, "show": 70}]],
            wedo=[[{"k": "hundred", "end": 100, "shade": list(range(1, 51))}], [{"k": "rekenrek", "beads": 100, "show": 90}], [{"k": "bundles", "tens": 3, "ones": 0}],
                  [{"k": "hundred", "end": 100, "multiples": 10}]],
            youdo=[[{"k": "rekenrek", "beads": 100, "show": 60}], [{"k": "bundles", "tens": 2, "ones": 0}], [{"k": "tenframe", "count": 5}],
                   [{"k": "hundred", "end": 100, "multiples": 10}], None, [{"k": "hundred", "end": 100, "multiples": 10}], [{"k": "bundles", "tens": 6, "ones": 0}],
                   [{"k": "rekenrek", "beads": 100}]],
            exit=[[{"k": "rekenrek", "beads": 100, "show": 40}], [{"k": "bundles", "tens": 8, "ones": 0}]]))
# rekenreks and hundred squares here are pictures to read, not to write in: off-white beads and squares (sheet sizing)
from defs._yb26 import nowrite  # noqa: E402
for _k in ("prereq", "ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        if _p.get("svg") and ("<circle" in _p["svg"] or "hsq" or True) and 'data-write' not in _p["svg"][:80]:
            _p["svg"] = nowrite(_p["svg"])

for _k, _i, _t in (("ido", 0, "Write the bonds you see."), ("ido", 1, "Write the bonds you see."), ("ido", 2, "Find how many more make 100."),
                   ("wedo", 1, "Find how many more make 100."), ("wedo", 2, "Ebtisam says: “3 + 7 = 10, so 30 + 7 = 100.” Find the mistake."),
                   ("youdo", 0, "Find how many more make 100."), ("youdo", 1, "Write the bonds you see."), ("youdo", 2, "Complete."), ("youdo", 3, "Complete."),
                   ("youdo", 4, "Circle True or False."), ("youdo", 5, "Complete the pattern. Explain what you notice."),
                   ("youdo", 6, "Hamad says: “6 + 40 = 100.” Circle Yes or No."), ("exit", 1, "8 + 2 = 10. Complete 80 + ___ = 100. Explain how you know.")):
    L[_k][_i]["prompt"] = _t


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): problem tools with its numbers, support card on every problem, warm-up guides ----------
import re as _re  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


REK = lambda n: {"k": "rekenrek", "beads": 100, "show": n}
NL100 = lambda a: {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[a, 100, f"+{100 - a}"]]}


def _t(a):
    """support for a tens + ___ = 100 (a in tens)."""
    t = a // 10; r = 10 - t
    return dict(concrete=[f"Lay out 10 ten rods.", f"Split them: {t} rods and {r} rods.", f"Count each part in 10s: {a} and {100 - a}."],
                visual=[f"Write the bond to 10 first: {t} + {r} = 10.", f"Under it write the tens: {a} + {100 - a} = 100.", f"Or jump from {a} to 100 in 10s: {r} jumps."],
                say=f"“{t} + {r} = 10, so {t} tens and {r} tens make 10 tens: 100.”",
                tools=[REK(a), {"k": "bundles", "tens": t, "ones": 0}, NL100(a)])


_sup(L["prereq"][0], concrete=["Put 3 counters on a ten frame.", "Fill the empty squares: 7."], visual=["Draw a part-whole model: 10, then 3 and ?.", "Draw 7 dots in the empty squares."],
     say="“3 and 7 make 10.”", tools=[{"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [3, "?"]}])
_sup(L["prereq"][1], concrete=["Lay 10 cubes along a ten rod.", "They are the same length: 10 ones."], visual=["Draw a rod split into 10 squares.", "Count the squares: 10."],
     say="“1 ten is 10 ones.”", tools=[{"k": "bundles", "tens": 1, "ones": 0}, {"k": "tenframe", "count": 10}])
_settools(L["prereq"][2], [{"k": "numbertrack", "from": 60, "to": 100, "hide": [90, 100]}, {"k": "hundred", "multiples": 10, "hide": [90, 100]}])
_sup(L["prereq"][2], concrete=["Lay down rods while counting: 60, 70, 80.", "Add 1 rod: 90. Add 1 more: 100."], visual=["Shade the 10s column on a hundred square.", "Read down: 60, 70, 80, 90, 100."],
     say="“Each count is 1 more ten.”", tools=[{"k": "bundles", "tens": 10, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [90, 100]}])
_settools(L["ido"][0], [{"k": "bundles", "tens": 3, "ones": 0}, REK(30)])
_sup(L["ido"][0], **_t(30))
_settools(L["ido"][1], [{"k": "bundles", "tens": 1, "ones": 0}, REK(10)])
_sup(L["ido"][1], **_t(10))
_sup(L["ido"][2], **_t(70))
_settools(L["wedo"][0], [{"k": "hundred", "end": 100, "shade": list(range(1, 51))}, REK(50)])
_sup(L["wedo"][0], **_t(50))
_sup(L["wedo"][1], **_t(90))
_settools(L["wedo"][2], [{"k": "bundles", "tens": 3, "ones": 7}, {"k": "bundles", "tens": 10, "ones": 0}])
_sup(L["wedo"][2], concrete=["Build 30 + 7: 3 rods and 7 cubes. Count: 37.", "Now build 30 + 70: 3 rods and 7 rods. Count: 100."], visual=["Draw 3 sticks and 7 dots: 37.", "Draw 3 sticks and 7 sticks: 100."],
     say="“Both numbers must be tens: 7 tens is 70.”", tools=[{"k": "bundles", "tens": 3, "ones": 7}, {"k": "bundles", "tens": 10, "ones": 0}])
_settools(L["wedo"][3], [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "bundles", "tens": 2, "ones": 0}])
_sup(L["wedo"][3], concrete=["Build each pair with rods: 3 and 7, 6 and 4, 2 and 9.", "Count the rods in each: 10, 10, 11."], visual=["Write the bond to 10 under each.", "2 + 9 = 11, not 10."],
     say="“20 + 90 is 11 tens: 110. It is not a bond to 100.”", tools=[{"k": "bundles", "tens": 10, "ones": 0}, {"k": "bundles", "tens": 11, "ones": 0}])
_sup(L["youdo"][0], **_t(60))
_settools(L["youdo"][1], [{"k": "bundles", "tens": 2, "ones": 0}, REK(20)])
_sup(L["youdo"][1], **_t(20))
_settools(L["youdo"][2], [{"k": "tenframe", "count": 5}, REK(50)])
_sup(L["youdo"][2], **_t(50))
_settools(L["youdo"][3], [REK(10), REK(40), REK(20)])
_sup(L["youdo"][3], concrete=["Lay out 10 rods.", "Take away 1 rod: 9 rods left, 90.", "Do the same for 40 (6 rods left) and 20 (8 rods left)."],
     visual=["Write the bond to 10 for each: 9 + 1, 4 + 6, 8 + 2.", "Write them as tens."], say="“100 can be on the left: 100 = 40 + 60.”", tools=[REK(10), REK(40), REK(20)])
_settools(L["youdo"][4], [REK(40), REK(20), REK(50)])
_sup(L["youdo"][4], concrete=["Build each with rods.", "Count the rods: 10 rods is 100."], visual=["Write the bond to 10: 4 + 6, 2 + 7, 5 + 5.", "2 + 7 = 9: False."],
     say="“True only when the tens make 10 tens.”", tools=[REK(40), REK(20), REK(50)])
_settools(L["youdo"][5], [REK(20), REK(30), REK(40)])
_sup(L["youdo"][5], concrete=["Start with 1 red row and 9 white on the rekenrek.", "Move 1 row across each time.", "Read: 20 + 80, 30 + 70, 40 + 60."],
     visual=["Write the list.", "Draw arrows: one side up 10, the other down 10."], say="“One number goes up 10. The other goes down 10. The total stays 100.”", tools=[REK(20), REK(30), REK(40)])
_sup(L["youdo"][6], concrete=["Build 6 + 40: 6 cubes and 4 rods. Count: 46.", "Build 60 + 40: 6 rods and 4 rods. Count: 100."], visual=["Draw both.", "Only rods make tens."],
     say="“6 is 6 ones. 60 is 6 tens.”", tools=[{"k": "bundles", "tens": 4, "ones": 6}, {"k": "bundles", "tens": 10, "ones": 0}])
_settools(L["youdo"][7], [REK(50), {"k": "bundles", "tens": 10, "ones": 0}])
_sup(L["youdo"][7], concrete=["Lay out 10 rods.", "Split them 3 different ways.", "Count each part in 10s."], visual=["Write 3 bonds to 10.", "Write each as tens."],
     say="“Each bond to 10 gives a bond to 100 in tens.”", tools=[REK(10), REK(50), REK(70)])
_sup(L["exit"][0], **_t(40))
_settools(L["exit"][1], [{"k": "bundles", "tens": 8, "ones": 0}, REK(80)])
_sup(L["exit"][1], **_t(80))

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Show 7 on a ten frame.", "Add 3: it is full.", "Write 10."], point="7 and 3 is a bond to 10.",
        ell="Frame: “7 + 3 = ___.”", tier2="Use a ten frame.", watch="Writing 11. Response: “Is the frame full?”",
        tools=[{"k": "tenframe", "count": 7}],
        support=dict(concrete=["Put 7 counters on a ten frame.", "Add 3. It is full: 10."], visual=["Draw a ten frame with 7 dots. Draw 3 more."],
                     say="“7 and 3 make 10.”", tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20, 30.", "There are no ones.", "Write 30."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “3 tens is 30.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 3, "ones": 0}],
        support=dict(concrete=["Take 3 ten rods.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 3 sticks.", "Count 10, 20, then the dots."],
                     say="“3 tens is 30.”", tools=[{"k": "bundles", "tens": 3, "ones": 0}])),
    _gd(intro="In this box we count the tens and ones.", steps=["Count the rods in 10s: 10, 20, 30.", "Count the cubes: 6.", "Write 3 tens 6 ones."], point="A rod is a ten, a cube is a one.",
        ell="Frame: “___ tens ___ ones.”", tier2="Touch each rod, then each cube.", watch="Writing 6 tens 3 ones. Response: “Rods are tens.”",
        tools=[{"k": "bundles", "tens": 3, "ones": 6}],
        support=dict(concrete=["Build 3 rods and 6 cubes.", "Count the rods in 10s, then the cubes."], visual=["Write 3 under T and 6 under O."],
                     say="“3 tens and 6 ones is 36.”", tools=[{"k": "bundles", "tens": 3, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}])),
    _gd(intro="In this box we double 4.", steps=["Show 4 cubes.", "Show 4 more.", "Count: 8."], point="Double means the same number again.",
        ell="Frame: “Double 4 is ___.”", tier2="Use 2 towers of 4 cubes.", watch="Writing 44. Response: “4 and 4 more.”",
        tools=[{"k": "dice", "n": 2, "values": [4, 4], "doubles": True}],
        support=dict(concrete=["Build 2 towers of 4 cubes.", "Count all: 8."], visual=["Draw 4 dots and 4 dots.", "Count all: 8."],
                     say="“Double 4 is 4 and 4: 8.”", tools=[{"k": "dice", "n": 2, "values": [4, 4], "doubles": True}, {"k": "tenframe", "count": 8}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 10, "+3"]]}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 30}],
        [{"k": "bundles", "tens": 3, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}],
        [{"k": "dice", "n": 2, "values": [4, 4], "doubles": True}, {"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 10, "parts": [3, "?"]}, {"k": "rekenrek", "beads": 20, "show": 3}, {"k": "tenframe", "count": 3}],
        [{"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "rekenrek", "beads": 20, "show": 10}, {"k": "bundles", "tens": 1, "ones": 0}],
        [{"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "bundles", "tens": 10, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [90, 100]}],
    ],
    "ido": [
        [{"k": "rekenrek", "beads": 100, "show": 30}, {"k": "base10", "a": 30, "b": 70, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [30, 70]}],
        [{"k": "rekenrek", "beads": 100, "show": 10}, {"k": "base10", "a": 10, "b": 90, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [10, 90]}],
        [{"k": "rekenrek", "beads": 100, "show": 70}, {"k": "base10", "a": 70, "b": 30, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [70, 30]}],
    ],
    "wedo": [
        [{"k": "rekenrek", "beads": 100, "show": 50}, {"k": "base10", "a": 50, "b": 50, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [50, 50]}],
        [{"k": "rekenrek", "beads": 100, "show": 90}, {"k": "base10", "a": 90, "b": 10, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [90, 10]}],
        [{"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": "?", "parts": [3, 7], "answer": 10}, {"k": "bundles", "tens": 3, "ones": 7}],
        [{"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 0}, {"k": "hundred", "end": 100, "shade": [30]}],
    ],
    "youdo": [
        [{"k": "rekenrek", "beads": 100, "show": 60}, {"k": "base10", "a": 60, "b": 40, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [60, 40]}],
        [{"k": "rekenrek", "beads": 100, "show": 20}, {"k": "base10", "a": 20, "b": 80, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [20, 80]}],
        [{"k": "rekenrek", "beads": 100, "show": 50}, {"k": "base10", "a": 50, "b": 50, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [50, 50]}],
        [{"k": "rekenrek", "beads": 100, "show": 10}, {"k": "base10", "a": 10, "b": 90, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [10, 90]}],
        [{"k": "rekenrek", "beads": 100, "show": 40}, {"k": "base10", "a": 40, "b": 60, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [40, 60]}],
        [{"k": "rekenrek", "beads": 100, "show": 20}, {"k": "base10", "a": 20, "b": 80, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [20, 80]}],
        [{"k": "base10", "a": 6, "b": 40, "op": "+", "cols": ["T", "O"], "answer": 46}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "end": 100, "shade": [6, 46]}],
        [{"k": "rekenrek", "beads": 100, "show": 50}, {"k": "base10", "a": 50, "b": 50, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [50, 50]}],
    ],
    "exit": [
        [{"k": "rekenrek", "beads": 100, "show": 40}, {"k": "base10", "a": 40, "b": 60, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [40, 60]}],
        [{"k": "rekenrek", "beads": 100, "show": 80}, {"k": "base10", "a": 80, "b": 20, "op": "+", "cols": ["H", "T", "O"]}, {"k": "partwhole", "whole": 100, "parts": [80, 20]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 7}),
        ({"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 0}),
        ({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 6}),
        ({"k": "dice", "n": 2, "values": [4, 4], "doubles": True}, {"k": "dotcards", "n": 8, "layout": "frame"}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 3}, {"k": "partwhole", "whole": 10, "parts": [3, "?"]}),
        ({"k": "bundles", "tens": 1, "ones": 0}, {"k": "tenframe", "count": 10}),
        ({"k": "bundles", "tens": 10, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [90, 100]}),
    ],
    "ido": [
        ({"k": "rekenrek", "beads": 100, "show": 30}, {"k": "bundles", "tens": 3, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 10}, {"k": "bundles", "tens": 1, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 70}, {"k": "bundles", "tens": 7, "ones": 0}),
    ],
    "wedo": [
        ({"k": "rekenrek", "beads": 100, "show": 50}, {"k": "bundles", "tens": 5, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 90}, {"k": "bundles", "tens": 9, "ones": 0}),
        ({"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 7}),
        ({"k": "bundles", "tens": 10, "ones": 0}, {"k": "bundles", "tens": 11, "ones": 0}),
    ],
    "youdo": [
        ({"k": "rekenrek", "beads": 100, "show": 60}, {"k": "bundles", "tens": 6, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 20}, {"k": "bundles", "tens": 2, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 50}, {"k": "bundles", "tens": 5, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 10}, {"k": "rekenrek", "beads": 100, "show": 40}),
        ({"k": "rekenrek", "beads": 100, "show": 40}, {"k": "rekenrek", "beads": 100, "show": 20}),
        ({"k": "rekenrek", "beads": 100, "show": 20}, {"k": "rekenrek", "beads": 100, "show": 30}),
        ({"k": "bundles", "tens": 4, "ones": 6}, {"k": "bundles", "tens": 10, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 10}, {"k": "rekenrek", "beads": 100, "show": 50}),
    ],
    "exit": [
        ({"k": "rekenrek", "beads": 100, "show": 40}, {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "rekenrek", "beads": 100, "show": 80}, {"k": "bundles", "tens": 8, "ones": 0}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 tens ___ ones.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 3, 6 and 36 (or holds up the cards): 3 tens 6 ones (36)', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'partwhole', 'whole': 10, 'parts': [3, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'base10', 'a': 10, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}], correct_when='Says 90 and 100 (or holds up the cards): 90, 100', tool={'k': 'base10', 'a': 100, 'op': 'show', 'cols': ['H', 'T', 'O']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '3 + 7 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '30 + 70 = ___.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}], correct_when='Says 3 + 7 = 10 · 30 + 70 = 100 (or holds up the cards): 3 + 7 = 10 · 30 + 70 = 100', tool={'k': 'rekenrek', 'beads': 100, 'show': 30}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '1 + 9 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '10 + ___ = 100.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}], correct_when='Says 1 + 9 = 10 · 10 + 90 = 100 (or holds up the cards): 1 + 9 = 10 · 10 + 90 = 100', tool={'k': 'rekenrek', 'beads': 100, 'show': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'rekenrek', 'beads': 100, 'show': 70}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 after the steps: 50 + 50 = 100', tool={'k': 'rekenrek', 'beads': 100, 'show': 50}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'rekenrek', 'beads': 100, 'show': 90}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 after the steps: Ebtisam only made one number into tens. 30 + 70 = 100.', tool={'k': 'base10', 'a': 37, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 + 90 (2 + 9 is 11, not 10)', tool={'k': 'base10', 'a': 30, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'rekenrek', 'beads': 100, 'show': 60}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 + 8 = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '20 + 80 = ___.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}], correct_when='Says 10 and 100 (or holds up the cards): 10 · 100', tool={'k': 'rekenrek', 'beads': 100, 'show': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '5 + ___ = 10.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '50 + ___ = 100.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 5 and 50 (or holds up the cards): 5 · 50', tool={'k': 'rekenrek', 'beads': 100, 'show': 50}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ + 10 = 100.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}, {'prompt': '100 = 40 + ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': '___ + 20 = 100.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 90, 60 and 80 (or holds up the cards): 90 · 60 · 80', tool={'k': 'rekenrek', 'beads': 100, 'show': 10}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True · False (20 + 80 = 100) · True', tool={'k': 'rekenrek', 'beads': 100, 'show': 40}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='10 + 90 = 100, 20 + ___ = 100, 30 + ___ = 100, 40 + ___ = 100', correct_when='Says 80, 70, 60, 10 and 10 (or holds up the cards): 80 · 70 · 60: one number goes up 10, the other goes down ...', tool={'k': 'rekenrek', 'beads': 100, 'show': 20}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Hamad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 6 + 40 = 46. 60 + 40 = 100.', tool={'k': 'base10', 'a': 6, 'b': 40, 'op': '+', 'cols': ['T', 'O'], 'answer': 46}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ + ___ = 100, ___ + ___ = 100, ___ + ___ = 100', correct_when='Says Any 3, e.g. 10 + 90, 50 + 50, 70 + 30 (or holds up the cards): Any 3, e.g. 10 + 90, 50 + 50, 70 + 30', tool={'k': 'rekenrek', 'beads': 100, 'show': 50}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 after the steps: 60 (4 tens + 6 tens = 10 tens)', tool={'k': 'rekenrek', 'beads': 100, 'show': 40}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 after the steps: 20. 8 + 2 = 10, so 8 tens + 2 tens = 10 tens = 100.', tool={'k': 'rekenrek', 'beads': 100, 'show': 80}),
    ],
})
