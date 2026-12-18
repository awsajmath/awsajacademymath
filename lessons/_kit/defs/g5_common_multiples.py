"""G5 · Common multiples.
Sources: WRM Y6 Autumn Block 2 Step 3 teaching slides, worksheet, TA pre-teach, true or false and its Guide D
teaching guide (Curriculum Hub). Pictures are redrawn: a hundred square (multiples of 5 shaded, of 6 ringed),
rows of multiples with the common multiples ringed green, and Venn diagrams."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w10_g4g5 import grid100
from defs._g5_w09 import venn, mult_rows, LIST


def _w(sv):
    """mark a picture as write-in (students ring numbers on it)."""
    return sv if "data-write" in sv[:80] else sv.replace("<svg ", '<svg data-write="1" ', 1)

L = dict(
    id="G5_Common_multiples", warm_h=30, check_h=44,
    tools=["hundred", "multchart", "cube", "counters"],
    grade="Grade 5",
    title="Common multiples",
    ican="I can find common multiples of two numbers: the numbers that are in both times tables.",
    ccss="4.OA.B.4, 6.NS.B.4",
    wrm="WRM Year 6 · Autumn Block 2 · Step 3",
    warm_domains=["Place value", "Add", "Fractions", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="frame">4,683 rounded to the nearest 10 is {SBOX}</p>', a="4,680", slide="Round 4,683 to the nearest 10."),
             high=dict(q=f'<p class="frame">6,941 rounded to the nearest 1,000 is {SBOX}</p>', a="7,000", slide="Round 6,941 to the nearest 1,000.")),
        dict(low=dict(q=f'<p class="big">6,850 − 2,400 = {BOX}</p>', a="4,450", slide="6,850 − 2,400 = ___"),
             high=dict(q=f'<p class="big">24,350 + 18,775 = {BOX}</p>', a="43,125", slide="24,350 + 18,775 = ___")),
        dict(low=dict(q=f'<p class="big">⅗ − ⅖ = {BOX}</p>', a="⅕", slide="⅗ − ⅖ = ___"),
             high=dict(q=f'<p class="big">1⅗ + ⅘ = {BOX}</p>', a="2⅖", slide="1⅗ + ⅘ = ___")),
        dict(low=dict(q=f'<p class="frame">90 minutes = {SBOX} hour {SBOX} minutes</p>', a="1 hour 30 minutes", slide="90 minutes = ___ hour ___ minutes"),
             high=dict(q=f'Lunch is at 11:45. It is now 10:58. How many minutes until lunch?<p class="big">{BOX} minutes</p>', a="47", slide="Lunch is at 11:45. It is now 10:58. How many minutes until lunch?")),
    ],
    prereq=[
        dict(q=f'<p class="frame">7, 14, {SBOX}, 28, 35</p>', a="21", slide="7, 14, ___, 28, 35"),
        dict(q=f'Is 24 a multiple of 6?{choices(["Yes", "No"])}', a="Yes: 6 × 4 = 24", slide="Is 24 a multiple of 6?"),
        dict(q=f'12 is a ___ of 3.{choices(["factor", "multiple"])}', a="multiple", slide="12 is a factor / multiple of 3?"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in the times table"), ("common multiple", "a multiple of both numbers"),
               ("first common multiple", "the smallest number in both lists")],
        svg=mult_rows([4, 6], count=8, ring={12, 24}),
        rule="List the multiples of each number. Numbers in both lists are common multiples. The smallest one is the first common multiple.",
        stem="___ is a common multiple of ___ and ___ because it is in both times tables.",
    ),
    ido=[
        dict(wide=True, prompt="Multiples of 5 are shaded. Multiples of 6 are ringed. Which numbers are both?",
             svg=grid100(60, shade=set(range(5, 61, 5)), ring=set(range(6, 61, 6)), cell=46, fs=20, write=True),
             work=S("Common multiples of 5 and 6: □ and □"), a="30 and 60",
             notes="DO: Point to a shaded square: “a multiple of 5.” Point to a ring: “a multiple of 6.” SAY: “Find a square that is shaded AND ringed.” 30 and 60. “These are common multiples. 30 is the first common multiple.”"),
        dict(prompt="Find the common multiples of 4 and 6.",
             svg=_w(mult_rows([4, 6], count=7)),
             work=S("Common multiples: □ □", "First common multiple: □"), a="12 and 24. First: 12.",
             notes="THINK ALOUD: “I list 4s, then 6s, lined up.” Ring 12 and 24. “4 × 6 = 24, but 12 comes first. The product is a common multiple, but not always the first.”"),
        dict(prompt="Dana builds two towers the same height: one of 5 cm bricks, one of 8 cm bricks. How tall could they be?",
             svg=_w(mult_rows([5, 8], count=8)),
             work=S("The towers could be □ cm tall."), a="40 cm (or 80 cm, 120 cm: any common multiple of 5 and 8).",
             notes="SAY: “The 5 cm tower grows in 5s. The 8 cm tower grows in 8s.” “Same height means a number in both lists.” 40 cm: 8 bricks and 5 bricks. Next: 80 cm."),
    ],
    wedo=[
        dict(prompt="Sort into the Venn: <b>12, 35, 28, 70, 56, 20</b>",
             svg=venn("multiples of 4", "multiples of 7", write=True),
             work=S("Common multiples: □ and □"), a="4 only: 12, 20. Both: 28, 56. 7 only: 35, 70.",
             notes="Partners test each number: “In the 4 times table? In the 7 times table?” Both yes: middle. 28 = 4 × 7 and 56 = 8 × 7."),
        dict(prompt="Continue the lists. Ring the common multiples of 5 and 7.",
             svg=mult_rows([5, 7], count=7, blank_from=3),
             work=S("Common multiple: □"), a="35 (the next is 70)",
             notes="ASK: “Count on in 5s. Now in 7s.” Ring 35. “What comes next? 70. Would we ever run out? No: keep adding 35.”"),
        dict(prompt="Jassim says: “4 × 6 = 24. I add on 24 each time: 24, 48, 72.” Reem says: “You might miss some.” Who is right?",
             work=choices(["Jassim", "Reem"]) + lines(1), a="Reem. 12 and 36 are common multiples too.",
             notes="ASK: “Look at our 4 and 6 lists. Is 12 a common multiple?” Yes. “Jassim's way misses 12 and 36.”"),
        dict(prompt="Find the first common multiple of 6 and 8.",
             svg=_w(mult_rows([6, 8], count=6)),
             work=S("First common multiple: □"), a="24 (not 48)",
             notes="Partners ring numbers in both rows. ASK: “Is it 6 × 8 = 48?” No: 24 is first."),
    ],
    youdo=[
        dict(stars=1, prompt="Ring the common multiples of 2 and 3.",
             svg=_w(mult_rows([2, 3], count=8)),
             work=S("Common multiples: □ and □"), a="6 and 12"),
        dict(stars=1, prompt="Is 36 a common multiple of 4 and 9?",
             work=yes_no() + S("4 × □ = 36 &nbsp; 9 × □ = 36"), a="Yes. 4 × 9 = 36 and 9 × 4 = 36."),
        dict(stars=1, prompt="Continue the lists. What is the first common multiple of 3 and 4?",
             svg=mult_rows([3, 4], count=7, blank_from=2),
             work=S("First common multiple: □"), a="12"),
        dict(stars=2, prompt="Write the first five common multiples of 3 and 12.",
             work=LIST("3:") + LIST("12:") + LIST("Common:"), a="12, 24, 36, 48, 60"),
        dict(stars=2, prompt="Sort into the Venn: <b>25, 30, 16, 20, 24, 60, 75, 40</b>",
             svg=venn("multiples of 5", "multiples of 4", write=True),
             work="", a="5 only: 25, 30, 75. Both: 20, 40, 60. 4 only: 16, 24."),
        dict(stars=2, prompt="Write the first three common multiples of 15 and 10.",
             work=LIST("15:") + LIST("10:") + S("Common: □ □ □"), a="30, 60, 90"),
        dict(stars=3, prompt="Scott uses 3 cm blocks. Dana uses 8 cm blocks. Their towers are the same height, taller than 50 cm and shorter than 100 cm. How tall?",
             work=LIST("3:", 24) + LIST("8:", 24) + S("□ cm or □ cm"), a="72 cm or 96 cm (common multiples of 3 and 8 are 24, 48, 72, 96)."),
        dict(stars=3, prompt="Hot dogs come in packs of 10. Buns come in packs of 8. What is the smallest number of each you can buy to have the same number?",
             work=S("Same number: □", "Packs of hot dogs: □ &nbsp; Packs of buns: □"), a="40: 4 packs of hot dogs and 5 packs of buns."),
    ],
    exit=[
        dict(wide=True, prompt="Find the first three common multiples of 4 and 8.",
             work=LIST("4:") + LIST("8:") + S("Common: □ □ □"), a="8, 16, 24"),
        dict(wide=True, prompt="Nia plays every 4 days. Khadija plays every 6 days. They both play today. In how many days will they next play on the same day?",
             work=S("□ days"), a="12 days"),
    ],
)

# ---------- Guide D (Y6 Aut B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 3 · Common multiples"
L["guide_url"] = "https://drive.google.com/file/d/16F3-9ltd-4NVMbiMDMYmz3EthFpT0Tbm/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A common multiple is in both times tables: list the multiples of each number, lined up, and ring the numbers in both lists. The smallest one is the first common multiple. “___ is a common multiple of ___ and ___.”</p>
<div class="dnm"><b>Do not miss:</b> the product is a common multiple but not always the first (4 and 6: 12 comes before 24). Common multiples never run out.</div>
<h4>Key model</h4><p>Hundred square (shade one, ring the other) → two rows of multiples → Venn overlap.</p>
<h4>Avoid</h4><p>Just multiplying the two numbers. Mixing up factor and multiple. Requiring the formal term “least common multiple”: “first common multiple” is enough (extension only).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, fractions, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>7, 14, 21, 28, 35.</li><li>24 is a multiple of 6.</li><li>12 is a multiple of 3 (not a factor).</li></ul>
<div class="dnm"><b>Gate:</b> students must count on in steps fluently. If not, use the times table square for every list.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple</b> = in the times table</li><li><b>common multiple</b> = in both times tables</li><li><b>first common multiple</b> = the smallest number in both lists</li></ul>
<h4>Routine</h4><p>List the first number's multiples → list the second underneath → ring what is in both → say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hundred square to 60: 5s shaded, 6s ringed: 30 and 60 (next 90).</li><li>Rows of 4s and 6s: 12 first, not 24.</li><li>Towers of 5 cm and 8 cm: 40 cm.</li></ol>
<h4>Watch for</h4><ul><li><b>Product only:</b> “Is there a smaller one? Check the lists.”</li><li><b>Factor for multiple:</b> “Multiples come out of the times table: they get bigger.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts in the first number, Partner B in the second. Stop when you say the same number.</p>
<h4>Watch for</h4><ul><li><b>Jassim's method:</b> adding on the product misses 12 and 36.</li><li><b>Times-table slips:</b> check on the times table square.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 28 in the 4 times table? In the 7 times table?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Times table square on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: listing multiples and ringing the common ones. Leave ★★★ (towers, hot dogs) until lists are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 and 8: 8, 16, 24. Shows: the first common multiple is not the product (32).</li><li>Every 4 and every 6 days: 12 days. Shows: uses the first common multiple in context.</li></ul>
<h4>Show call</h4><p>Lulwa says: “4 × 10 = 40, so the common multiples of 4 and 10 are 40, 80, 120.” “What did Lulwa miss?” (20 and 60.) Then true or false: “Any two numbers have common multiples that never run out.” (True.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The multiples of ___ are ___.” “___ is a common multiple of ___ and ___ because ___.” “The first common multiple is ___.”</p><h4>Support</h4><p>Times table square, hundred square, cubes.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow a number line and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 7s.", say="“What comes after 14 in the 7s?”",
        ell="Choral count in 7s with fingers.", tier2="Times table square: the 7 row.",
        watch="Writing 20 (adding 6). “Add 7 each time.”",
        stuck="Gate: if counting on is slow, give the times table square for the whole lesson."),
    _gd(point="Recognize a multiple.", say="“Is 24 in the 6 times table?”",
        ell="Frame: “24 is a multiple of 6 because 6 × 4 = 24.”", tier2="Count in 6s on fingers.",
        watch="Saying no because 24 is not 6 × 6. “Count 6, 12, 18, 24.”"),
    _gd(point="Factor goes into; multiple comes out of.", say="“Is 12 bigger or smaller than 3?”",
        ell="Gesture: factor = hands in, multiple = hands out.", tier2="Forced choice with a picture: 3 groups of 4 = 12.",
        watch="Choosing factor. “3 goes into 12, so 12 is a multiple of 3.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A common multiple is in both lists. The smallest one is the first common multiple.",
                       ell="Pre-teach 3 words: multiple, common multiple, first common multiple. Interlock fingers for “common: in both”.",
                       student="“___ is a common multiple of ___ and ___ because it is in both times tables.” Choral, partner, alone.",
                       tier2="Times table square on the desk. Line up the two rows.")
for p, g in zip(L["ido"], [
    _gd(point="Shaded AND ringed = a common multiple.", say="“Which squares are shaded and ringed?”",
        student="“30 is a common multiple of 5 and 6.”",
        steps="1. Shade the 5s. 2. Ring the 6s. 3. Find both: 30 and 60.",
        ell="Point and say “shaded”, “ringed”, “both”.", tier2="Give a printed hundred square to color.",
        watch="Reading only rings. “Is 36 shaded too?”"),
    _gd(point="Line up two lists; the first match is the first common multiple.", say="“4 × 6 = 24, but which comes first?”",
        student="“The first common multiple of 4 and 6 is 12.”",
        steps="1. Count in 4s. 2. Count in 6s underneath. 3. Ring the matches. 4. The first match is the first common multiple.",
        ell="Teach “first” = smallest, earliest in the list.", tier2="Cubes: towers of 4 and of 6 side by side.",
        watch="Saying 24 because 4 × 6 = 24. “Look: 12 is in both rows.”"),
    _gd(point="Same height = a common multiple.", say="“Which heights can each tower be?”",
        student="“The towers could be 40 cm tall.”",
        steps="1. 5 cm tower: count in 5s. 2. 8 cm tower: count in 8s. 3. Ring the matches.",
        ell="Gesture growing towers with stacked fists.", tier2="Snap cubes: 5-sticks and 8-sticks.",
        watch="Adding 5 + 8 = 13. “Each tower grows by its own brick.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Sort into a multiples Venn.", say="“In the 4 times table? In the 7 times table?”",
        ell="Frame: “28 is a multiple of 4 and 7.”", tier2="Number cards; times table square.",
        watch="Putting 70 in the middle. “Is 70 in the 4 times table?”"),
    _gd(point="Continue both lists; ring 35 and 70.", say="“Count on in 5s. Now in 7s.”",
        ell="Partners count aloud together.", tier2="Times table square rows 5 and 7.",
        watch="Stopping at 35. “Is there another? Keep going.”"),
    _gd(point="Adding on the product misses common multiples.", say="“Is 12 a common multiple of 4 and 6?”",
        student="“I agree with Reem because Jassim missed 12.”",
        ell="Frame: “I agree with ___ because ___.”", tier2="Use the 4 and 6 rows from I Do.",
        watch="Agreeing with Jassim. “Check 12 in both lists.”", reveals="The product is not always the first."),
    _gd(point="First common multiple of 6 and 8: 24.", say="“Is it 48? Check the lists.”",
        ell="Teach “first”: point to the first ring.", tier2="Snap cubes in 6s and 8s.",
        watch="Answering 48. “24 is in both rows. It comes first.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Ring numbers in both rows.",
        steps="1. Read the 2 row. 2. Is it in the 3 row? 3. Ring it in both.",
        tell="“Common means in both rows.”",
        ell="Frame: “6 is a common multiple of 2 and 3.”", tier2="Point to each box with a finger.",
        watch="Ringing every even number. “Is 4 in the 3 row?”"),
    _gd(point="Check a number is in both times tables.",
        steps="1. 4 × ? = 36. 2. 9 × ? = 36. 3. Both work: Yes.",
        tell="“It must be in BOTH times tables.”",
        ell="Frame: “36 is a common multiple because ___.”", tier2="Times table square: the 4 and 9 columns.",
        watch="Checking only 4. “Test 9 too.”"),
    _gd(point="Continue the lists; the first match is 12.",
        steps="1. Count in 3s. 2. Count in 4s. 3. Ring the first number in both.",
        tell="“Line up the rows. Look for the first match.”",
        ell="Teach “first” = earliest.", tier2="Times table square rows 3 and 4.",
        watch="Writing 7 (3 + 4). “Count in 3s and 4s.”"),
    _gd(point="★★ Multiples of 12 are all multiples of 3.",
        steps="1. Count in 12s. 2. Check each is in the 3s. 3. Write five.",
        tell="“12 is in the 3 times table, so every 12s number is too.”",
        ell="Frame: “The common multiples are ___.”", tier2="Give the 3s list to check against.",
        watch="Writing 3, 6, 9. “Common means in both lists.”"),
    _gd(point="★★ Sort into a Venn of multiples of 5 and 4.",
        steps="1. In the 5s? 2. In the 4s? 3. Both: middle. 4. Cross it off.",
        tell="“Ask two questions for every number. Look out: 30 is not in the 4s.”",
        ell="Point to “5 only”, “both”, “4 only” first.", tier2="Number cards to place.",
        watch="Putting 30 in the middle. “4 × 7 = 28, 4 × 8 = 32.”"),
    _gd(point="★★ Common multiples of 15 and 10: 30, 60, 90.",
        steps="1. Count in 15s. 2. Count in 10s. 3. Ring three matches.",
        tell="“The first one is not 150.”",
        ell="Partners count aloud in 15s.", tier2="Hundred square: shade 10s, ring 15s.",
        watch="Answering 150 first. “Is 30 in both lists?”"),
    _gd(point="★★★ Common multiples of 3 and 8 between 50 and 100.",
        steps="1. Common multiples: 24, 48, 72, 96. 2. Keep the ones from 50 to 100.",
        tell="“Find all common multiples first, then check the size.”",
        ell="Teach “taller than” and “shorter than”.", tier2="Give the 24s list.",
        watch="Answering 48. “Is 48 taller than 50?”", reveals="Applies common multiples with limits. Skip if overloaded."),
    _gd(point="★★★ First common multiple in context: 40.",
        steps="1. Count in 10s. 2. Count in 8s. 3. First match: 40. 4. Packs: 40 ÷ 10, 40 ÷ 8.",
        tell="“Same number of hot dogs and buns. Find the first match.”",
        ell="Teach “packs of” with a picture.", tier2="Draw packs of 10 and 8 until they match.",
        watch="Answering 80 (10 × 8). “Is there a smaller match?”", reveals="Uses the first common multiple in context. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Common multiples of 4 and 8: 8, 16, 24.", reveals="Sees the first common multiple is not 32.",
        ell="Read it aloud. Point to “common”.", tier2="Times table square allowed. No other help.",
        watch="Writing 32, 64, 96. Note it: re-teach lining up lists."),
    _gd(point="Every 4 and every 6 days: 12 days.", reveals="Uses the first common multiple in context.",
        ell="Read it aloud. Teach “every 4 days”.", tier2="Allow a calendar strip to mark.",
        watch="Answering 24 or 10. Note it: re-teach with lists of 4s and 6s."),
]): p["guide"] = g


# ---------- New design (yb28, 24 Nov): spaced 4-box warm-up, intro lines, tools, landscape boxes, test formats ----------
from defs._yb28 import upgrade28, swap, Wm, calc, fr, mc, circ, fillpics

HS = lambda **k: dict(k="hundred", **k)
MC = lambda col, **k: dict(k="multchart", col=col, **k)
swap(L, "youdo", 2, dict(stars=1, prompt="Continue the lists. What is the first common multiple of 3 and 4? Circle it.",
                          svg=mult_rows([3, 4], count=7, blank_from=2), work=mc(["7", "12", "24", "1"]), a="b) 12"),
     intro="In this problem we find the first common multiple of 3 and 4.", point="★ 12 is the first number in both lists: 3 × 4 = 12 and 4 × 3 = 12.",
     steps="1. Count in 3s. 2. Count in 4s. 3. Find the first number in both rows: 12. 4. Circle b.",
     tell="“Look out: 7 is 3 + 4, not a multiple. Look for the first match.”", ell="Frame: “The first common multiple of 3 and 4 is ___.”",
     tier2="Times table square rows 3 and 4.", watch="Circling 24 (a common multiple, not the first). Response: “Is 12 in both rows? It comes first.”",
     tools=[MC(3), HS(multiples=3, window=[1, 30])])
swap(L, "youdo", 5, dict(stars=2, prompt="Circle all the common multiples of 6 and 9.",
                          svg=mult_rows([6, 9], count=9), work=circ(["18", "27", "36", "45", "54"]), a="18, 36, 54", wide=True),
     intro="In this problem we circle every common multiple of 6 and 9.", point="★★ 18, 36 and 54 are in both lists; 27 and 45 are only in the 9s.",
     steps="1. Read the 6 row. 2. Read the 9 row. 3. For each number: is it in both rows? 4. Circle every one that is.",
     tell="“Circle ALL that fit. Check each number in both rows.”", ell="Teach “circle all”. Frame: “___ is in both lists.”",
     tier2="Hundred square: shade the 6s, ring the 9s.", watch="Circling 27 or 45. Response: “Is 27 in the 6 row?”",
     tools=[MC(6), HS(multiples=6, window=[1, 60])])
L["youdo"][6]["multistep"] = True
L["youdo"][7]["multistep"] = True

upgrade28(L,
    warm4=[
        Wm(calc("7 × 9 ="), "63", "7 × 9 = ___", "Times facts", "fluency", calc=True),
        Wm(f'Circle the larger decimal.{mc(["0.6", "0.45"])}', "a) 0.6", "Which is larger: 0.6 or 0.45?", "Decimals", "last week"),
        Wm(calc("4,350 + 2,775 ="), "7,125", "4,350 + 2,775 = ___", "Add", "last month", calc=True),
        Wm(f'Circle the fraction equal to 1 half.{mc(["2/3", "3/6", "3/5"])}', "b) 3 sixths", "Which fraction is equal to 1 half: 2 thirds, 3 sixths or 3 fifths?", "Fractions", "last term"),
    ],
    student_intro="In this lesson we will find common multiples: numbers in both times tables. We find the first one.",
    warm_tier2="Multiplication chart for box 1; place value chart for box 2; grid paper for box 3; fraction strips for box 4.",
    intros=dict(
        prereq=["In this problem we count on in 7s.", "In this problem we decide if 24 is a multiple of 6.", "In this problem we choose factor or multiple."],
        ido=["In this problem we find numbers that are shaded and ringed.", "In this problem we find the common multiples of 4 and 6.",
             "In this problem we find how tall the 2 towers could be."],
        wedo=["In this problem we sort numbers into the Venn diagram.", "In this problem we continue the lists of 5s and 7s.",
              "In this problem we decide who is right: Jassim or Reem.", "In this problem we find the first common multiple of 6 and 8."],
        youdo=["In this problem we ring the common multiples of 2 and 3.", "In this problem we check if 36 is a common multiple of 4 and 9.", "",
               "In this problem we write 5 common multiples of 3 and 12.", "In this problem we sort numbers into the Venn diagram.", "",
               "In this problem we find the tower heights between 50 cm and 100 cm.", "In this problem we find the smallest same number of hot dogs and buns."],
        exit=["In this problem we find 3 common multiples of 4 and 8.", "In this problem we find when Nia and Khadija next play on the same day."]),
    tools=dict(
        prereq=[[MC(7)], [MC(6, hit=[4, 6])], [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]],
        ido=[[HS(multiples=5, window=[1, 60])], [MC(4), MC(6)], [MC(5), MC(8)]],
        wedo=[[MC(4), MC(7)], [HS(multiples=5, window=[1, 70])], [MC(4), MC(6)], [MC(6), MC(8)]],
        youdo=[[HS(multiples=2, window=[1, 20])], [MC(9, hit=[4, 9])], None, [MC(12)], [HS(multiples=4, window=[1, 80])], None,
               [MC(3), MC(8)], [MC(10), MC(8)]],
        exit=[[MC(4), MC(8)], [MC(4), MC(6)]]))
fillpics(L, skip={("ido", 0), ("wedo", 0), ("youdo", 4)})
L["ido"][0]["svg"] = grid100(60, shade=set(range(5, 61, 5)), ring=set(range(6, 61, 6)), cell=34, fs=16, write=True)


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _cm(a, b, common, upto=None):
    c = common[0]; upto = upto or max(common[-1], c)
    return SC([f"Build a tower of {a}-cube sticks and a tower of {b}-cube sticks.", f"Add one stick at a time to the shorter tower.",
               f"Stop when both towers are the same height: {c} cubes. That height is in both times tables."],
              [f"Draw a number line from 0 to {upto}.", f"Jump in {a}s above the line and in {b}s below it.", f"Where the jumps land together: {', '.join(map(str, common))}."],
              f"“A common multiple is a number we land on counting in {a}s and counting in {b}s.”",
              [{"k": "numberline", "from": 0, "to": upto, "step": 1, "labels": "ends", "jumps": [[i, i + a, ""] for i in range(0, upto, a)][:12], "marks": common},
               HS(multiples=a, window=[1, max(20, -(-upto // 10) * 10)])])
_support(L, {
    "prereq": [SC(["Make sticks of 7 cubes.", "Lay them in a line: 7, 14, then one more stick: 21."], ["Number line 0 to 35, jumps of 7.", "The third jump lands on 21."],
                  "“Each jump adds 7.”", [{"k": "numberline", "from": 0, "to": 35, "step": 7, "labels": "all", "jumps": [[0, 7, ""], [7, 14, ""], [14, 21, ""], [21, 28, ""], [28, 35, ""]]}]),
               SC(["Take 24 counters.", "Make groups of 6: 4 groups, none left over."], ["Draw 4 rows of 6 (an array).", "4 × 6 = 24, so 24 is in the 6 times table."],
                  "“24 is a multiple of 6 because 6 fits exactly 4 times.”", [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}]),
               SC(["Make 3 groups of 4 counters: 12.", "12 is made from 3s, so it is a multiple of 3."], ["Draw a 3 by 4 array: 12.", "3 is a factor (goes in); 12 is the multiple (comes out)."],
                  "“A multiple comes out of the times table. It is the bigger number.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}])],
    "ido": [_cm(5, 6, [30, 60], 60), _cm(4, 6, [12, 24], 28), _cm(5, 8, [40], 40)],
    "wedo": [SC(["Number cards 12, 35, 28, 70, 56, 20 and 2 hoops on the table.", "Test each card: make it with 4-sticks? with 7-sticks? Put it in a hoop or the middle."],
                ["Draw the Venn.", "Write 4 × 7 = 28 and 8 × 7 = 56 in the middle."], "“The middle is for numbers in both times tables.”",
                [{"k": "multchart", "col": 4}, {"k": "multchart", "col": 7}]),
             _cm(5, 7, [35], 35), _cm(4, 6, [12, 24, 36], 36), _cm(6, 8, [24], 24)],
    "youdo": [_cm(2, 3, [6, 12], 16), SC(["Take 36 counters.", "Make groups of 4: 9 groups. Make groups of 9: 4 groups. None left over."],
                                       ["Draw a 4 by 9 array.", "Read it both ways: 4 × 9 and 9 × 4."], "“36 is in both times tables, so it is a common multiple.”",
                                       [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}]),
              _cm(3, 4, [12], 24), _cm(3, 12, [12, 24, 36, 48, 60], 60),
              SC(["Number cards 25, 30, 16, 20, 24, 60, 75, 40 and 2 hoops.", "Test each card with 5-sticks and 4-sticks."], ["Draw the Venn.", "Middle: 20, 40, 60 (in the 4s and the 5s)."],
                 "“Ask 2 questions for every number.”", [HS(multiples=5, window=[1, 80]), HS(multiples=4, window=[1, 80])]),
              _cm(6, 9, [18, 36, 54], 54), _cm(15, 10, [30, 60, 90], 90), _cm(3, 8, [24, 48, 72, 96], 96)],
    "exit": [_cm(4, 8, [8, 16, 24], 24), _cm(4, 6, [12], 24)],
}, [
    dict(intro="In this box we multiply 7 by 9.", point="7 × 9 is 7 groups of 9: 7 × 10 = 70, take away 7: 63.", steps=["7 × 10 = 70.", "70 − 7 = 63."],
         ell="Frame: “7 times 9 is ___.”", tier2="Multiplication chart: read down the 9 column.", watch="Saying 56 or 72. Response: “7 tens, then take one 7 away.”",
         tools=[{"k": "array", "rows": 7, "cols": 9, "showTotal": True}],
         support=SC(["Make 7 rows of 10 cubes. Take 1 cube off each row.", "Count what is left: 63."], ["Draw a 7 by 10 array. Cross out the last column.", "70 − 7 = 63."],
                    "“9 is 1 less than 10, so 7 nines is 7 less than 70.”", [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    dict(intro="In this box we compare 2 decimals.", point="0.6 is 6 tenths = 60 hundredths; 0.45 is 45 hundredths. 60 hundredths is more.",
         steps=["Compare the tenths: 6 and 4.", "6 tenths is more: 0.6 is larger."], ell="Frame: “___ is larger than ___.”", tier2="Shade both on a hundred grid.",
         watch="Choosing 0.45 because 45 > 6. Response: “Compare tenths first.”", tools=[{"k": "decimalgrid", "shaded": 60}, {"k": "decimalgrid", "shaded": 45}],
         support=SC(["Put 0.6 and 0.45 as place value counters on a chart.", "6 tenth counters beat 4 tenth counters."], ["Shade 60 squares on one hundred grid and 45 on another.", "60 is more."],
                    "“Tenths are worth more than hundredths. Compare the tenths first.”", [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}, {"k": "decimalgrid", "shaded": 45}])),
    dict(intro="In this box we add two 4-digit numbers.", point="Ones 5 + 0 = 5; tens 5 + 7 = 12, so 1 hundred is regrouped; hundreds 3 + 7 + 1 = 11, so 1 thousand is regrouped.",
         steps=["Ones: 0 + 5 = 5.", "Tens: 5 + 7 = 12. Write 2, regroup 1 hundred.", "Hundreds: 3 + 7 + 1 = 11. Write 1, regroup 1 thousand.", "Thousands: 4 + 2 + 1 = 7."],
         ell="Frame: “The total is ___.”", tier2="Place value counters on a chart.", watch="Not regrouping. Response: “12 tens: more than 9?”",
         tools=[{"k": "column", "op": "+", "a": "4,350", "b": "2,775"}],
         support=SC(["Show 4,350 and 2,775 with counters on a place value chart.", "Join each column. 10 tens make 1 hundred; 10 hundreds make 1 thousand."],
                    ["Column method: write each regrouped 1 above the next column."], "“10 of one place make 1 of the next place.”",
                    [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,350"}, {"k": "column", "op": "+", "a": "4,350", "b": "2,775"}])),
    dict(intro="In this box we find the fraction equal to 1 half.", point="3/6: 3 is half of 6, so 3 sixths is half the whole.",
         steps=["Is the top number half of the bottom number?", "3 is half of 6: circle 3/6."], ell="Frame: “___ is equal to 1 half.”", tier2="Fraction strips: halves and sixths.",
         watch="Choosing 3/5 (3 on top). Response: “Is 3 half of 5?”", tools=[{"k": "fractionlines", "dens": [2, 6], "marks": ["1/2", "3/6"]}],
         support=SC(["Lay a 1 half strip on top of sixths strips.", "3 sixths cover it exactly."], ["Draw a bar in 6 parts. Shade 3.", "It is half the bar."],
                    "“Equal fractions cover the same amount.”", [{"k": "fractionlines", "dens": [2, 6], "marks": ["1/2", "3/6"]}, {"k": "fractionbar", "den": 6, "shaded": 3}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# hundred multchart venn numberline array (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}, {"k": "thousandgrid", "shaded": 600}],
        [{"k": "column", "op": "+", "a": "4,350", "b": "2,775"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,350"}, {"k": "base10", "a": 4350, "b": 2775, "op": "+"}],
        [{"k": "fractionlines", "dens": [2, 6], "marks": ["1/2", "3/6"]}, {"k": "fractionbar", "den": 6, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 2, 6], "line": "1/2"}],
    ],
    "prereq": [
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 7}, {"k": "multchart", "col": 7}, {"k": "numberline", "from": 0, "to": 35, "step": 7, "labels": "all", "jumps": [[0, 7, ""], [7, 14, ""], [14, 21, ""], [21, 28, ""], [28, 35, ""]]}],
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 6}, {"k": "multchart", "col": 6, "hit": [4, 6]}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 3}, {"k": "multchart", "col": 4, "hit": [3, 4]}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
    ],
    "ido": [
        [{"k": "hundred", "multiples": 5, "window": [1, 60]}, {"k": "multchart", "col": 5}, {"k": "venn", "rules": ["multiple of 5", "multiple of 6"], "items": [5, 6, 10, 12, 15, 18, 20, 24, 25, 30, 35, 36, 42], "type": "venn"}],
        [{"k": "hundred", "multiples": 4, "window": [1, 30]}, {"k": "multchart", "col": 4}, {"k": "venn", "rules": ["multiple of 4", "multiple of 6"], "items": [4, 6, 8, 12, 16, 18, 20, 24, 28, 30, 36, 42], "type": "venn"}],
        [{"k": "hundred", "multiples": 5, "window": [1, 40]}, {"k": "multchart", "col": 5}, {"k": "numberline", "from": 0, "to": 40, "step": 1, "labels": "ends", "jumps": [[0, 5, ""], [5, 10, ""], [10, 15, ""], [15, 20, ""], [20, 25, ""], [25, 30, ""], [30, 35, ""], [35, 40, ""]], "marks": [40]}],
    ],
    "wedo": [
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 4}, {"k": "multchart", "col": 4}],
        [{"k": "hundred", "multiples": 5, "window": [1, 70]}, {"k": "multchart", "col": 5}, {"k": "venn", "rules": ["multiple of 5", "multiple of 7"], "items": [5, 7, 10, 14, 15, 20, 21, 25, 28, 30, 35, 42, 49], "type": "venn"}],
        [{"k": "hundred", "multiples": 4, "window": [1, 40]}, {"k": "multchart", "col": 4}, {"k": "numberline", "from": 0, "to": 36, "step": 1, "labels": "ends", "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""], [16, 20, ""], [20, 24, ""], [24, 28, ""], [28, 32, ""], [32, 36, ""]], "marks": [12, 24, 36]}],
        [{"k": "hundred", "multiples": 6, "window": [1, 30]}, {"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 6, ""], [6, 12, ""], [12, 18, ""], [18, 24, ""]], "marks": [24]}],
    ],
    "youdo": [
        [{"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "multchart", "col": 2}, {"k": "venn", "rules": ["multiple of 2", "multiple of 3"], "items": [2, 3, 4, 6, 8, 9, 10, 12, 14, 15, 18, 21], "type": "venn"}],
        [{"k": "hundred", "start": 1, "end": 100, "multiples": 4, "shade": [36, 72]}, {"k": "multchart", "col": 9, "hit": [4, 9]}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}],
        [{"k": "hundred", "multiples": 3, "window": [1, 30]}, {"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 3, ""], [3, 6, ""], [6, 9, ""], [9, 12, ""], [12, 15, ""], [15, 18, ""], [18, 21, ""], [21, 24, ""]], "marks": [12]}],
        [{"k": "hundred", "multiples": 3, "window": [1, 60]}, {"k": "multchart", "col": 12}, {"k": "venn", "rules": ["multiple of 3", "multiple of 12"], "items": [3, 6, 9, 12, 15, 18, 21, 24, 36, 48, 60], "type": "venn"}],
        [{"k": "hundred", "multiples": 4, "window": [1, 80]}, {"k": "multchart", "col": 4}],
        [{"k": "hundred", "multiples": 6, "window": [1, 60]}, {"k": "multchart", "col": 6}, {"k": "venn", "rules": ["multiple of 6", "multiple of 9"], "items": [6, 9, 12, 18, 24, 27, 30, 36, 42, 45, 54], "type": "venn"}],
        [{"k": "hundred", "multiples": 15, "window": [1, 90]}, {"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 90, "step": 1, "labels": "ends", "jumps": [[0, 15, ""], [15, 30, ""], [30, 45, ""], [45, 60, ""], [60, 75, ""], [75, 90, ""]], "marks": [30, 60, 90]}],
        [{"k": "hundred", "multiples": 3, "window": [1, 100]}, {"k": "multchart", "col": 10}, {"k": "numberline", "from": 0, "to": 96, "step": 1, "labels": "ends", "jumps": [[0, 3, ""], [3, 6, ""], [6, 9, ""], [9, 12, ""], [12, 15, ""], [15, 18, ""], [18, 21, ""], [21, 24, ""], [24, 27, ""], [27, 30, ""], [30, 33, ""], [33, 36, ""]], "marks": [24, 48, 72, 96]}],
    ],
    "exit": [
        [{"k": "hundred", "multiples": 4, "window": [1, 30]}, {"k": "multchart", "col": 4}, {"k": "venn", "rules": ["multiple of 4", "multiple of 8"], "items": [4, 8, 12, 16, 20, 24, 28, 32, 40, 48, 56], "type": "venn"}],
        [{"k": "hundred", "multiples": 4, "window": [1, 30]}, {"k": "multchart", "col": 4}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""], [16, 20, ""], [20, 24, ""]], "marks": [12]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 9}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}, {"k": "decimalgrid", "shaded": 45}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,350"}, {"k": "column", "op": "+", "a": "4,350", "b": "2,775"}),
        ({"k": "fractionstrips", "dens": [1, 2, 6], "line": "1/2"}, {"k": "fractionbar", "den": 6, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 35, "step": 7, "labels": "all", "jumps": [[0, 7, ""], [7, 14, ""], [14, 21, ""], [21, 28, ""], [28, 35, ""]]}, {"k": "multchart", "col": 7}),
        ({"k": "counters", "n": 24, "rows": 6}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 60, "step": 1, "labels": "ends", "jumps": [[0, 5, ""], [5, 10, ""], [10, 15, ""], [15, 20, ""], [20, 25, ""], [25, 30, ""], [30, 35, ""], [35, 40, ""], [40, 45, ""], [45, 50, ""], [50, 55, ""], [55, 60, ""]], "marks": [30, 60]}, {"k": "hundred", "multiples": 5, "window": [1, 60]}),
        ({"k": "numberline", "from": 0, "to": 28, "step": 1, "labels": "ends", "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""], [16, 20, ""], [20, 24, ""], [24, 28, ""]], "marks": [12, 24]}, {"k": "hundred", "multiples": 4, "window": [1, 30]}),
        ({"k": "numberline", "from": 0, "to": 40, "step": 1, "labels": "ends", "jumps": [[0, 5, ""], [5, 10, ""], [10, 15, ""], [15, 20, ""], [20, 25, ""], [25, 30, ""], [30, 35, ""], [35, 40, ""]], "marks": [40]}, {"k": "hundred", "multiples": 5, "window": [1, 40]}),
    ],
    "wedo": [
        ({"k": "multchart", "col": 4}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4}),
        ({"k": "numberline", "from": 0, "to": 35, "step": 1, "labels": "ends", "jumps": [[0, 5, ""], [5, 10, ""], [10, 15, ""], [15, 20, ""], [20, 25, ""], [25, 30, ""], [30, 35, ""]], "marks": [35]}, {"k": "hundred", "multiples": 5, "window": [1, 40]}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "numberline", "from": 0, "to": 36, "step": 1, "labels": "ends", "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""], [16, 20, ""], [20, 24, ""], [24, 28, ""], [28, 32, ""], [32, 36, ""]], "marks": [12, 24, 36]}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 6, ""], [6, 12, ""], [12, 18, ""], [18, 24, ""]], "marks": [24]}, {"k": "hundred", "multiples": 6, "window": [1, 30]}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": "ends", "jumps": [[0, 2, ""], [2, 4, ""], [4, 6, ""], [6, 8, ""], [8, 10, ""], [10, 12, ""], [12, 14, ""], [14, 16, ""]], "marks": [6, 12]}, {"k": "hundred", "multiples": 2, "window": [1, 20]}),
        ({"k": "counters", "n": 36, "rows": 9}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 3, ""], [3, 6, ""], [6, 9, ""], [9, 12, ""], [12, 15, ""], [15, 18, ""], [18, 21, ""], [21, 24, ""]], "marks": [12]}, {"k": "hundred", "multiples": 3, "window": [1, 30]}),
        ({"k": "numberline", "from": 0, "to": 60, "step": 1, "labels": "ends", "jumps": [[0, 3, ""], [3, 6, ""], [6, 9, ""], [9, 12, ""], [12, 15, ""], [15, 18, ""], [18, 21, ""], [21, 24, ""], [24, 27, ""], [27, 30, ""], [30, 33, ""], [33, 36, ""]], "marks": [12, 24, 36, 48, 60]}, {"k": "hundred", "multiples": 3, "window": [1, 60]}),
        ({"k": "hundred", "multiples": 5, "window": [1, 80]}, {"k": "multchart", "col": 4}),
        ({"k": "numberline", "from": 0, "to": 54, "step": 1, "labels": "ends", "jumps": [[0, 6, ""], [6, 12, ""], [12, 18, ""], [18, 24, ""], [24, 30, ""], [30, 36, ""], [36, 42, ""], [42, 48, ""], [48, 54, ""]], "marks": [18, 36, 54]}, {"k": "hundred", "multiples": 6, "window": [1, 60]}),
        ({"k": "numberline", "from": 0, "to": 90, "step": 1, "labels": "ends", "jumps": [[0, 15, ""], [15, 30, ""], [30, 45, ""], [45, 60, ""], [60, 75, ""], [75, 90, ""]], "marks": [30, 60, 90]}, {"k": "hundred", "multiples": 15, "window": [1, 90]}),
        ({"k": "numberline", "from": 0, "to": 96, "step": 1, "labels": "ends", "jumps": [[0, 3, ""], [3, 6, ""], [6, 9, ""], [9, 12, ""], [12, 15, ""], [15, 18, ""], [18, 21, ""], [21, 24, ""], [24, 27, ""], [27, 30, ""], [30, 33, ""], [33, 36, ""]], "marks": [24, 48, 72, 96]}, {"k": "hundred", "multiples": 3, "window": [1, 100]}),
    ],
    "exit": [
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""], [16, 20, ""], [20, 24, ""]], "marks": [8, 16, 24]}, {"k": "hundred", "multiples": 4, "window": [1, 30]}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": "ends", "jumps": [[0, 4, ""], [4, 8, ""], [8, 12, ""], [12, 16, ""], [16, 20, ""], [20, 24, ""]], "marks": [12]}, {"k": "hundred", "multiples": 4, "window": [1, 30]}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Common multiples and the least common multiple are Grade 6 (6.NS.B.4); multiples (4.OA.B.4) are taught in Multiples."
