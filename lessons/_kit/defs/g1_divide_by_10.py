"""G1 · Divide by 10 (support block; WRM Year 2 content).
Sources: WRM Y2 Spring Block 2 Step 14 teaching slides, worksheet, true or false, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: rows of 10 counters ringed as groups, tens rods, a 0 to 100
number line in jumps of 10, plates for sharing, plain dirham coins (Qatari money instead of pence).
Separate from G3_Divide_by_10 (a different lesson for Grade 3; slug g1-divide-by-10)."""
import svg
from lessons import BOX, SBOX, coins_svg, _gd
from defs._yb02 import eq, eqs, calc, picks, W, guides, plates, share_start, array, DRAW, RED, GRN, YEL, BLUE
from defs.g1_recognise_equal_groups import grp, rod_row, tens_rows, nline10, TF, EG

_F = 'font-family="Andika, sans-serif"'


def boxes10(w=34, h=70):
    """10 empty boxes in a row: 10 groups to share into (students draw)."""
    body = "".join(f'<rect x="{4 + i * w}" y="4" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>' for i in range(10))
    return svg._svg(8 + 10 * w, h + 8, body).replace('<svg ', '<svg data-write="1" ', 1)


NL = lambda to, jumps=None: {"k": "numberline", "from": 0, "to": to, "step": 10, "labels": "all",
                             "jumps": [[i * 10, i * 10 + 10, "10"] for i in range((jumps if jumps is not None else to // 10))]}
GRP = lambda total: {"k": "barmodel", "mode": "group", "total": total, "each": 10, "groups": total // 10}
SHARE = lambda total: {"k": "barmodel", "mode": "share", "total": total, "groups": 10, "each": total // 10}

L = dict(
    id="G1_Divide_by_10", warm_h=30, check_h=46,
    tools=["equalgroups", "bundles", "numberline", "array", "barmodel"],
    grade="Grade 1",
    title="Divide by 10",
    ican="I can divide by 10 to find how many groups of 10.",
    ccss="3.OA.A.2, 3.OA.C.7",
    wrm="WRM Year 2 · Spring Block 2 · Step 14",
    warm_domains=["Add", "Place value", "Place value", "Counting"],
    warm=[],
    prereq=[
        dict(q=f'4 × 10 = ?{picks(14, 40, 410)}', a="40", slide="4 × 10 = ___: circle 14, 40 or 410."),
        dict(q='Count in 10s.<div class="vis">' + svg.track(["0", "10", "20", "", "40"], w=48, h=40) + '</div>', a="30", slide="Count in 10s: 0, 10, 20, ___, 40"),
        dict(q='How many tens?' + eq("60 = {S} tens"), a="6", slide="60 = ___ tens"),
    ],
    intro=dict(
        vocab=[("divide", "split into equal groups"), ("equal groups", "the same number in each group"), ("ten", "a group of 10")],
        svg=tens_rows(4, r=9, gap=23),
        rule="40 in groups of 10 makes 4 groups. We write 40 ÷ 10 = 4. Count the groups of 10.",
        stem="There are ___ altogether. There are 10 in each group. There are ___ groups. ___ ÷ 10 = ___.",
    ),
    ido=[
        dict(prompt="40 candies. 10 go in each jar. How many jars?", svg=tens_rows(4, r=10, gap=26),
             work=eq("{B} groups of 10") + eq("40 ÷ 10 = {B}"), a="4 groups of 10 · 40 ÷ 10 = 4 jars",
             notes="DO: Ring each row of 10: 'One jar, two, three, four.' SAY: '40 in groups of 10 makes 4 groups. 40 ÷ 10 = 4. ÷ means divide.'"),
        dict(prompt="30 cookies. Share them between 10 plates.", svg=share_start(30, 10, r=9, per_row=5),
             work=eq("{B} on each plate") + eq("30 ÷ 10 = {B}"), a="3 on each plate · 30 ÷ 10 = 3",
             notes="THINK ALOUD: 'Give 1 to each plate: that is 10. Again: 20. Again: 30. Each plate has 3.' SAY: '30 shared between 10 is 3 each. 30 ÷ 10 = 3.'"),
    ],
    wedo=[
        dict(prompt="Use the tens. How many tens in 80?", svg=rod_row(8, s=16, gap=14),
             work=eq("{B} tens in 80") + eq("80 ÷ 10 = {B}"), a="8 tens · 80 ÷ 10 = 8",
             notes="ASK: 'Each rod is 10. Count in 10s: 10, 20 ... 80. How many rods?' 8. SAY: 'There are 8 tens in 80, so 80 ÷ 10 = 8.'"),
        dict(prompt="Count the jumps of 10 from 0 to 90.", svg=nline10(90, unit=46, jumps=9),
             work=eq("90 ÷ 10 = {B}"), a="9 jumps · 90 ÷ 10 = 9",
             notes="Partners count the jumps aloud. ASK: 'How many groups of 10 make 90?' 9. 'So 90 ÷ 10 = 9.'"),
        dict(prompt="Use the array. Complete the facts.", svg=array(2, 10, r=11, gap=30, color=RED),
             work=eq("2 × 10 = {B}") + eq("20 ÷ 10 = {B}"), a="2 × 10 = 20 · 20 ÷ 10 = 2",
             notes="ASK: 'How many rows? How many in each row?' 2 rows of 10 is 20. SAY: 'Divide goes back: 20 ÷ 10 = 2 rows.'"),
        dict(prompt="Rashid has 70 balls. 10 balls fit in a bag. How many bags?", svg=nline10(70, unit=52),
             work=eq("70 ÷ 10 = {B} bags"), a="70 ÷ 10 = 7 bags",
             notes="ASK: 'What do we know? 70 balls, 10 in each bag.' Jump in 10s on the line to 70: 7 jumps. Or: 'I know 7 × 10 = 70.'"),
    ],
    youdo=[
        dict(stars=1, prompt="60 crayons. 10 fit in a pack. How many packs?", svg=tens_rows(6, r=8, gap=21, color=YEL),
             work=eq("60 ÷ 10 = {B}"), a="6 packs"),
        dict(stars=1, prompt="Share 40 counters between 10 boxes. Draw them.", svg=boxes10(),
             work=eq("40 ÷ 10 = {B}"), a="4 in each box · 40 ÷ 10 = 4"),
        dict(stars=1, prompt="", work=calc("50 ÷ 10"), calc=True, a="5"),
        dict(stars=2, prompt="Write the missing numbers.", work=eq("{B} ÷ 10 = 2") + eq("{B} ÷ 10 = 6"), a="20 · 60"),
        dict(stars=2, prompt="Circle the answer to 100 ÷ 10.", work=picks(1, 10, 90, 100), a="10"),
        dict(stars=2, work=True, prompt="Saad has 80 dirhams. One coin is 20 dh. The rest are 10 dh coins. How many 10 dh coins does Saad have?",
             svg=coins_svg([20], grade="Grade 1"), a="80 − 20 = 60 · 60 ÷ 10 = 6 coins"),
        dict(stars=3, prompt="Circle all that equal 3.", work=picks("30 ÷ 10", "40 ÷ 10", "1 + 2", "10 ÷ 10"), a="30 ÷ 10 and 1 + 2"),
        dict(stars=3, prompt="100 ÷ 10 = 20 ÷ 2. True or false? Explain why.", work=TF + eq("100 ÷ 10 = {B}") + eq("20 ÷ 2 = {B}"),
             a="True. 100 ÷ 10 = 10 and 20 ÷ 2 = 10."),
    ],
    exit=[
        dict(wide=True, prompt="Use the tens. Find 50 ÷ 10.", svg=rod_row(5, s=16, gap=16), work=eq("50 ÷ 10 = {B}"), a="5"),
        dict(wide=True, prompt="Joud has 100 stickers. 10 fit on a page. How many pages?", work=eq("100 ÷ 10 = {B} pages"), a="10 pages"),
    ],
)
for _k, _i in (("ido", 0), ("ido", 1), ("wedo", 1), ("wedo", 3), ("youdo", 0), ("youdo", 1), ("youdo", 6)):
    L[_k][_i]["wide"] = True

L["student_intro"] = "In this lesson we will divide by 10. We find how many groups of 10."

L["warm4"] = [
    W(calc("9 + 6"), "15", "9 + 6 = ___", "Add", "fluency", calc=True),
    W('Complete.' + eq("70 + {B} = 100"), "30", "70 + ___ = 100", "Place value", "last week"),
    W(f'Circle the <b>smaller</b> number.{picks(38, 83)}', "38", "Circle the smaller number: 38 or 83.", "Place value", "last month"),
    W('Count in 5s.<div class="vis">' + svg.track(["5", "10", "15", "", ""], w=48, h=40) + '</div>', "20, 25", "Count in 5s: 5, 10, 15, ___, ___", "Counting", "last term"),
]

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 14 · Divide by 10"
L["guide_url"] = "https://drive.google.com/file/d/1N8UpHiozCn7kIVvtdZFpH-p5c5XgxqVy/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Dividing by 10 finds how many groups of 10 (or how many in each of 10 groups): “40 in groups of 10 makes 4 groups. 40 ÷ 10 = 4.”</p>
<div class="dnm"><b>Do not miss:</b> link to the 10 times-table. 4 × 10 = 40, so 40 ÷ 10 = 4. Count the groups of 10.</div>
<h4>Key model</h4><p>Rows of 10 ringed as groups, tens rods, a number line in jumps of 10.</p>
<h4>Avoid</h4><p>“Take off the zero” or “cross out the zero”: it hides the groups. Remainders (not in this step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), bonds to 100, compare numbers, count in 5s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 × 10 = 40.</li><li>Count in 10s: 30.</li><li>60 = 6 tens.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 10s is not secure, stay here. Count tens rods aloud: 10, 20, 30 ... and say how many rods.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divide</b> (÷) = split into equal groups</li><li><b>equal groups</b> = the same number in each</li><li><b>ten</b> = a group of 10</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 10?”</li><li>“There are ___ tens in ___.”</li><li>“I know ___ × 10 = ___, so ___ ÷ 10 = ___.”</li></ul>
<h4>Routine</h4><p>Make groups of 10, count the groups, write the division, check with × 10.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Grouping: 40 candies in jars of 10 is 4 jars.</li><li>Sharing: 30 cookies between 10 plates is 3 each.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 40 or 10:</b> “How many GROUPS? Count the rings.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts in 10s; B counts the groups (rods, jumps, rows). Swap.</p>
<h4>Watch for</h4><ul><li><b>Counts the jumps' numbers, not the jumps:</b> touch each jump: 1, 2, 3.</li><li><b>Mixes up × and ÷:</b> “× finds the total; ÷ finds the groups.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep tens rods and a 0 to 100 number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: groups of 10 to a division. Leave the ★★★ “circle all” and true or false problems until dividing by 10 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50 ÷ 10 = 5 with tens. Shows: counts groups of 10.</li><li>100 stickers, 10 a page: 10 pages. Shows: divides in context.</li></ul>
<h4>Show call</h4><p>“Rashid has 70 balls, 10 in each bag. How many bags?” Show counters, a number line and 7 × 10 = 70. (7 bags)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ tens in ___. ___ ÷ 10 = ___.”</p><h4>Support</h4><p>Tens rods, counters, a 0 to 100 number line.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, tens rods and a number track.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: divide, equal groups, ten.",
    point="Divide by 10 asks: how many groups of 10? 40 is 4 tens, so 40 ÷ 10 = 4. It undoes 4 × 10 = 40.",
    ell="Pre-teach “divide” with 40 counters: make groups of 10 and say “divide into groups of 10”. Show the ÷ sign.",
    student="“There are ___ tens in ___. ___ ÷ 10 = ___.” Rehearse: choral, partner, on your own.",
    tier2="Real tens rods first: build the number, count the rods, then write the division.")

guides(L, "prereq", [
    _gd(intro="In this problem we multiply 4 by 10.", steps=["4 groups of 10.", "Count in 10s: 10, 20, 30, 40.", "Circle 40."],
        tools=[EG(4, 10)], point="× 10 facts help us divide by 10.", say="“4 groups of 10?”", ell="Frame: “4 × 10 = ___.”",
        tier2="Count 4 tens rods.", watch="Circling 14 (added). Response: “4 GROUPS of 10. Count in 10s.”"),
    _gd(intro="In this problem we count in 10s.", steps=["0, 10, 20.", "The next is 30.", "Then 40."],
        tools=[{"k": "numbertrack", "from": 0, "to": 40, "hide": [30]}], point="Counting in 10s counts groups of 10.",
        say="“0, 10, 20, what comes next?”", ell="Clap on each 10.", tier2="Lay tens rods one by one.", watch="Writing 21. Response: “Jump 10, not 1.”",
        stuck="Gate: if counting in 10s is not secure, count tens rods aloud before the lesson."),
    _gd(intro="In this problem we find the tens in 60.", steps=["Count in 10s to 60.", "Count the 10s: 6.", "Write 6."],
        tools=[{"k": "bundles", "tens": 6, "ones": 0}], point="60 is 6 tens: this is 60 ÷ 10.", say="“How many tens make 60?”",
        ell="Frame: “60 = ___ tens.”", tier2="Count 6 tens rods.", watch="Writing 60. Response: “How many rods?”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we put 40 candies in jars of 10.", steps=["10 in each jar: ring each row of 10.", "Count the rings: 4.", "4 groups of 10.", "40 ÷ 10 = 4 jars."],
        tools=[GRP(40), EG(4, 10)], point="Grouping: 40 ÷ 10 asks how many groups of 10 make 40.", say="“40 in groups of 10 makes 4 groups.”",
        student="“There are 40 altogether. There are 10 in each group. There are 4 groups.”", ell="Show ÷ and say “divide” together.",
        tier2="Real counters: make groups of 10, then count the groups.", watch="Writing 10 (the group size). Response: “How many GROUPS? Count the rings.”"),
    _gd(intro="In this problem we share 30 cookies between 10 plates.", steps=["Give 1 to each plate: 10 used.", "Again: 20. Again: 30.", "Each plate has 3.", "30 ÷ 10 = 3."],
        tools=[SHARE(30), EG(10, 3)], point="Sharing: 30 ÷ 10 also tells how many in each of 10 groups. Same answer as grouping.",
        say="“One for each plate, again and again.”", student="“30 shared between 10 is 3 each.”", ell="Act out “share” with 10 students and 30 cubes.",
        tier2="10 real plates and 30 cubes.", watch="Putting all 30 on a few plates. Response: “Fair: the same on every plate.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we count the tens in 80.", steps=["Each rod is 10.", "Count in 10s to 80.", "Count the rods: 8.", "80 ÷ 10 = 8."],
        tools=[{"k": "bundles", "tens": 8, "ones": 0}], point="The number of tens is the answer to ÷ 10.", say="“How many rods make 80?”",
        student="“There are 8 tens in 80. 80 ÷ 10 = 8.”", ell="Frame: “There are ___ tens in ___.”", tier2="Count real rods, touching each.",
        watch="Writing 80. Response: “Count the rods, not the cubes.”"),
    _gd(intro="In this problem we count jumps of 10 to 90.", steps=["Touch each jump.", "Count: 1, 2 ... 9.", "90 ÷ 10 = 9."],
        tools=[NL(90)], point="Each jump is one group of 10: the number of jumps is the answer.", say="“How many jumps of 10?”",
        student="“There are 9 jumps of 10 in 90.”", ell="Count the jumps aloud together.", tier2="Put a finger on each jump.",
        watch="Writing 90 or 10. Response: “Count the jumps.”"),
    _gd(intro="In this problem we use an array of 2 rows of 10.", steps=["2 rows of 10.", "2 × 10 = 20.", "20 ÷ 10 = 2."],
        tools=[{"k": "array", "rows": 2, "cols": 10, "showTotal": True}], point="× and ÷ are a fact family: 2 × 10 = 20, so 20 ÷ 10 = 2.",
        say="“Divide goes back.”", student="“2 × 10 = 20, so 20 ÷ 10 = 2.”", ell="Point to rows and say “rows of 10”.",
        tier2="Cover one row to show 1 row of 10.", watch="Writing 20 ÷ 10 = 10. Response: “How many rows of 10?”"),
    _gd(intro="In this problem Rashid puts 70 balls in bags of 10.", steps=["70 balls, 10 in each bag.", "Jump in 10s to 70: 7 jumps.", "70 ÷ 10 = 7 bags."],
        tools=[NL(70), GRP(70)], point="A word problem: “10 in each” means groups of 10, so divide by 10.", say="“What do we know? What do we find?”",
        student="“I know 7 × 10 = 70, so 70 ÷ 10 = 7.”", ell="Pre-teach “fit in a bag”. Act it out with a bag.", tier2="7 tens rods as bags.",
        watch="Writing 80 (adding 70 + 10). Response: “10 in EACH bag. How many bags?”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem 60 crayons go in packs of 10.", steps=["1. Each ringed row is 1 pack.", "2. Count the rows: 6.", "3. 60 ÷ 10 = 6."],
        tools=[GRP(60)], point="Count the groups of 10.", tell="“Count the rings, not the crayons.”", ell="Frame: “There are ___ packs.”",
        tier2="Count in 10s with a finger on each row.", watch="Writing 10. Response: “How many packs?”"),
    _gd(intro="In this problem we share 40 counters between 10 boxes.", steps=["1. Draw 1 dot in each box: 10.", "2. Again: 20, 30, 40.", "3. 4 in each box."],
        tools=[SHARE(40)], point="Sharing between 10: one for each box, again and again.", tell="“One in each box, then go round again.”",
        ell="Frame: “There are ___ in each box.”", tier2="Share real counters into 10 cups first.", watch="Drawing 10 in one box. Response: “Share fairly: one in each box.”"),
    _gd(intro="In this problem we divide 50 by 10.", steps=["1. How many tens in 50?", "2. Count in 10s: 5.", "3. Write 5 on the grid."],
        tools=[{"k": "bundles", "tens": 5, "ones": 0}], point="50 ÷ 10: 5 tens.", tell="“Count in 10s. Write the answer on the grid.”",
        ell="Say it: “50 ÷ 10 = 5.”", tier2="5 tens rods.", watch="Writing 50. Response: “How many tens?”"),
    _gd(intro="In this problem we find the missing numbers.", steps=["1. ___ ÷ 10 = 2: 2 tens is 20.", "2. ___ ÷ 10 = 6: 6 tens is 60.", "3. Check: 2 × 10, 6 × 10."],
        tools=[{"k": "bundles", "tens": 2, "ones": 0}, {"k": "bundles", "tens": 6, "ones": 0}], point="★★ Work back with × 10.",
        tell="“Think: 2 tens is what number?”", ell="Frame: “2 tens is ___.”", tier2="Build 2 rods, then 6 rods.", watch="Writing 2 or 12. Response: “2 groups of 10 is?”"),
    _gd(intro="In this problem we choose the answer to 100 ÷ 10.", steps=["1. How many tens in 100?", "2. Count in 10s: 10 tens.", "3. Circle 10."],
        tools=[NL(100)], point="★★ Assessment format: choose 1 of 4. 100 is 10 tens.", tell="“Count the jumps of 10 to 100.”",
        ell="Read each choice aloud.", tier2="Use a 0 to 100 number line.", watch="Circling 1 or 90. Response: “Count the tens in 100.”"),
    _gd(intro="In this problem Saad has 80 dh with one 20 dh coin.", steps=["1. Take away the 20 dh coin: 80 − 20 = 60.", "2. 60 in 10 dh coins: 60 ÷ 10 = 6.", "3. Write 6 coins on the grid."],
        tools=[{"k": "coins", "coins": [20, 10, 10, 10, 10, 10, 10]}, GRP(60)], point="★★ Two steps: subtract the 20 first, then divide by 10.",
        tell="“Two steps. First take away the 20. Then find the 10s.”", ell="Pre-teach “the rest”. Frame: “Saad has ___ coins of 10 dh.”",
        tier2="Real coins: one 20 and tens to make 80.", watch="Writing 8 (80 ÷ 10). Response: “Did you take away the 20 dh coin first?”"),
    _gd(intro="In this problem we circle all that equal 3.", steps=["1. 30 ÷ 10 = 3. 2. 40 ÷ 10 = 4.", "3. 1 + 2 = 3. 4. 10 ÷ 10 = 1.", "5. Circle 2 answers."],
        tools=[{"k": "bundles", "tens": 3, "ones": 0}], point="★★★ Assessment format: “circle all”. Work out every one.",
        tell="“There may be more than one answer. Check all 4.”", ell="Pre-teach “circle all”.", tier2="Work out one at a time; cover the others.",
        watch="Circling only 30 ÷ 10. Response: “Check 1 + 2 too.”", reveals="Checks each expression. Skip if overloaded."),
    _gd(intro="In this problem we check if 100 ÷ 10 = 20 ÷ 2.", steps=["1. 100 ÷ 10 = 10.", "2. 20 ÷ 2 = 10.", "3. Both 10: True."],
        tools=[GRP(100), {"k": "equalgroups", "groups": 2, "each": 10, "total": 20}], point="★★★ Assessment format: true or false with an explanation. = means the same value on both sides.",
        tell="“Work out each side. Same? Then true.”", ell="Frame: “It is true because both are ___.”", tier2="Use rods for 100 and 20.",
        watch="Saying False because the numbers look different. Response: “Work out each side.”", reveals="Reads = as “the same value”. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we find 50 ÷ 10 with tens.", steps=["Count the rods: 5.", "50 ÷ 10 = 5."],
        point="Counts groups of 10.", reveals="5. Students who write 50 count cubes, not rods.", ell="Read aloud.",
        tier2="Read aloud; allow real rods.", watch="Writing 50. Note it for tomorrow."),
    _gd(intro="In this problem Joud puts 100 stickers on pages of 10.", steps=["10 on each page.", "100 ÷ 10 = 10 pages."],
        point="Divides by 10 in a story.", reveals="10 pages. Students who write 90 or 110 add or subtract.", ell="Read aloud.",
        tier2="Read aloud; allow a number line.", watch="Writing 1000. Note it."),
])


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, EQG, ARR, CMP, COINS  # noqa: E402
_J10 = lambda n: NL(0, n, *[[i, i + 10, "10"] for i in range(0, n, 10)], step=10, labels="all")
_GRP = lambda n: {"k": "barmodel", "mode": "group", "total": n, "each": 10, "groups": n // 10}
_SHR = lambda n: {"k": "barmodel", "mode": "share", "total": n, "groups": 10, "each": n // 10}


def _tens(n, thing="cubes", say=None):
    """how many groups of 10 in n: bundle and count the bundles."""
    return S([f"Count out {n} {thing}.", "Snap them into towers of 10.", f"Count the towers: {n // 10}."], [f"Draw {n // 10} rods of 10.", f"Count in 10s to {n}. Count the rods: {n // 10}."],
             say or f"“{n} is {n // 10} tens. {n} ÷ 10 = {n // 10}.”", [BUN(n), _GRP(n), _J10(n)])


add_support(L, {
    "prereq": [
        S(["Make 4 towers of 10 cubes.", "Count in 10s: 10, 20, 30, 40."], ["Draw 4 rods.", "Count in 10s: 40."], "“4 groups of 10 is 40.”", [EQG(4, 10, total=40), BUN(40)]),
        S(["Put out rods one at a time.", "Count in 10s: 10, 20, 30, 40."], ["Draw a number line in 10s.", "Fill in the missing 30."], "“10 more each time.”", [_J10(40), HUND([10, 20, 30, 40])]),
        S(["Make 60 with rods.", "Count the rods: 6."], ["Draw 6 rods.", "Count in 10s: 60."], "“60 is 6 tens.”", [BUN(60), _J10(60)]),
    ],
    "ido": [
        S(["Count 40 cubes (candies).", "Put 10 in each cup (jar).", "Count the cups: 4."], ["Draw jars of 10.", "Count in 10s to 40. Count the jars: 4."],
          "“How many groups of 10 in 40? 4.”", [EQG(4, 10, "sweets", 40), _GRP(40)]),
        S(["Put out 10 paper plates.", "Deal 30 counters one at a time onto the plates.", "Count 1 plate: 3."], ["Draw 10 plates.", "Draw 1 dot on each, again and again, until 30."],
          "“Share equally. Each plate gets 3.”", [EQG(10, 3, "cookies", 30), _SHR(30)]),
    ],
    "wedo": [
        _tens(80, say="“80 is 8 tens. 80 ÷ 10 = 8.”"),
        S(["Make a floor number line in 10s.", "Hop 10 at a time from 0 to 90.", "Count the hops: 9."], ["Draw jumps of 10 from 0 to 90.", "Count the jumps."],
          "“9 jumps of 10 make 90.”", [_J10(90), BUN(90)]),
        S(["Make 2 rows of 10 counters.", "2 rows of 10 is 20.", "20 split into rows of 10: 2 rows."], ["Draw the array: 2 rows of 10.", "Count the rows: 2."],
          "“2 × 10 = 20, so 20 ÷ 10 = 2.”", [ARR(2, 10), EQG(2, 10, total=20)]),
        _tens(70, "balls", say="“70 balls, 10 in a bag: 7 bags.”"),
    ],
    "youdo": [
        _tens(60, "crayons", say="“60 crayons, 10 in a pack: 6 packs.”"),
        S(["Put out 10 boxes (cups).", "Deal 40 counters one at a time into the boxes.", "Count 1 box: 4."], ["Draw 10 boxes.", "Draw 1 dot in each, again and again, until 40."],
          "“Share equally. Each box gets 4.”", [EQG(10, 4, total=40), _SHR(40)]),
        _tens(50),
        S(["Make 2 rods. Count: 20. 20 ÷ 10 = 2.", "Make 6 rods. Count: 60. 60 ÷ 10 = 6."], ["Draw 2 rods, then 6 rods.", "Count each in 10s."],
          "“2 tens is 20. 6 tens is 60.”", [BUN(20), BUN(60), _J10(60)]),
        _tens(100, say="“100 is 10 tens. 100 ÷ 10 = 10.”"),
        S(["Put out 80 dh: one 20 dh coin and 10 dh coins.", "Take away the 20: 60 left.", "Count the 10 dh coins: 6."], ["Draw a bar of 80.", "Cut off 20. Split 60 into tens: 6."],
          "“Take away the 20 first. Then count the tens.”", [COINS([20, 10, 10, 10, 10, 10, 10]), _GRP(60)]),
        S(["Make 30 with rods: 3 rods.", "Make 40: 4 rods. Make 10: 1 rod.", "Add 1 + 2: 3."], ["Write each answer under it: 3, 4, 3, 1.", "Circle the 3s."],
          "“Work out each one. Which make 3?”", [BUN(30), _J10(40), CMP(3, 3)]),
        S(["Make 100 with rods: 10 rods.", "Share 20 counters onto 2 plates: 10 each.", "Both are 10."], ["Draw 10 rods. Draw 2 plates of 10.", "Same answer: 10."],
          "“Both sides are 10. True.”", [_GRP(100), EQG(2, 10, total=20)]),
    ],
    "exit": [
        _tens(50),
        _tens(100, "stickers", say="“100 stickers, 10 on a page: 10 pages.”"),
    ],
})

warm_guides(L, [
    W("In this box we add 9 and 6.", ["Show 9 on a ten frame.", "Move 1 from the 6 to fill it.", "10 and 5 is 15."], "Make 10 first: 6 is 1 and 5.",
      "Frame: “9 + 6 = ___.”", "Use two ten frames.", "Writing 14 or 16. Response: “Fill the frame. How many are left?”", [TF(9, 6)],
      S(["Put 9 and 6 counters on two ten frames.", "Move 1 to fill the first frame.", "10 and 5 is 15."], ["Draw a number line 0 to 20.", "Jump 1 to 10, then 5 more."],
        "“Make 10. 10 and 5 is 15.”", [TF(9, 6), NL(0, 20, [9, 10, "+1"], [10, 15, "+5"])])),
    W("In this box we make 100 from 70.", ["70 is 7 tens.", "100 is 10 tens.", "7 tens and 3 tens make 10 tens: 30."], "Use a bond to 10: 7 and 3 make 10, so 70 and 30 make 100.",
      "Frame: “70 and ___ make 100.”", "Use 10 rods: cover 7.", "Writing 3 or 40. Response: “Count on in 10s from 70.”", [NL(0, 100, [70, 100, "?"], step=10, labels="all"), BUN(70)],
      S(["Put out 7 rods.", "Add rods to make 10 rods (100): 3 more.", "3 rods is 30."], ["Draw a number line in 10s.", "Jump from 70 to 100: 3 jumps of 10."],
        "“7 and 3 make 10. 70 and 30 make 100.”", [NL(0, 100, [70, 80, "10"], [80, 90, "10"], [90, 100, "10"], step=10, labels="all")])),
    W("In this box we find the smaller number.", ["Look at the tens first.", "38 has 3 tens. 83 has 8 tens.", "Circle 38."], "Fewer tens means smaller.",
      "Frame: “38 is less than 83.”", "Build both with rods and cubes.", "Circling 83. Response: “Smaller means less. Which has fewer tens?”", [CMP(38, 83), BUN(38), BUN(83)],
      S(["Build 38 and 83 with rods and cubes.", "38 has fewer rods."], ["Find both on a hundred square.", "38 comes first: it is smaller."], "“Fewer tens means smaller.”", [BUN(38), HUND([38, 83])])),
    W("In this box we count in 5s.", ["Say 5, 10, 15.", "Add 5 each time.", "Next: 20, 25."], "Counting in 5s: 5 more each time.",
      "Frame: “After 15 comes ___.”", "Count fingers on hands: 5 each.", "Writing 16, 17. Response: “We count in 5s.”", [NL(0, 25, [15, 20, "+5"], [20, 25, "+5"], step=5, labels="all"), HUND([5, 10, 15, 20, 25])],
      S(["Hold up hands one at a time.", "Count 5 fingers each: 5, 10, 15, 20, 25."], ["Draw a number line in 5s.", "Jump 5 each time."], "“5 more each time.”",
        [NL(0, 25, [0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], step=5, labels="all")])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Division is Grade 3 (3.OA.A.2, 3.OA.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'frames': 2, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[70, 100, '?']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[38, 83], answer=38, correct_when='Points to or taps 38: 38', tool={'k': 'compare', 'a': 38, 'b': 83}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 20 and 25 (or holds up the cards): 20, 25', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'jumps': [[15, 20, '+5'], [20, 25, '+5']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'equalgroups', 'groups': 4, 'each': 10, 'total': 40}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numbertrack', 'from': 0, 'to': 40, 'hide': [30]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many tens on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of 10.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '40 ÷ 10 = ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 4, 10, 40, 10 and 4 (or holds up the cards): 4 groups of 10 · 40 ÷ 10 = 4 jars', tool={'k': 'barmodel', 'mode': 'group', 'total': 40, 'each': 10, 'groups': 4}),
        dict(mode='build', prompt='Share them between 10 plates, using cubes on the bar model.', correct_when='Builds it: 3 on each plate · 30 ÷ 10 = 3', tool={'k': 'barmodel', 'mode': 'share', 'total': 30, 'groups': 10, 'each': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens in 80.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '80 ÷ 10 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 8, 80, 10 and 8 (or holds up the cards): 8 tens · 80 ÷ 10 = 8', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='90 ÷ 10 = ___', correct_when='Says 9, 90, 10 and 9 (or holds up the cards): 9 jumps · 90 ÷ 10 = 9', tool={'k': 'numberline', 'from': 0, 'to': 90, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '10'], [10, 20, '10'], [20, 30, '10'], [30, 40, '10'], [40, 50, '10'], [50, 60, '10'], [60, 70, '10'], [70, 80, '10'], [80, 90, '10']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '2 × 10 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 ÷ 10 = ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 2 × 10 = 20 · 20 ÷ 10 = 2 (or holds up the cards): 2 × 10 = 20 · 20 ÷ 10 = 2', tool={'k': 'array', 'rows': 2, 'cols': 10, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many bags on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 70 ÷ 10 = 7 bags', tool={'k': 'numberline', 'from': 0, 'to': 70, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '10'], [10, 20, '10'], [20, 30, '10'], [30, 40, '10'], [40, 50, '10'], [50, 60, '10'], [60, 70, '10']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many packs on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 packs', tool={'k': 'barmodel', 'mode': 'group', 'total': 60, 'each': 10, 'groups': 6}),
        dict(mode='build', prompt='Share 40 counters between 10 boxes.', correct_when='Builds it: 4 in each box · 40 ÷ 10 = 4', tool={'k': 'barmodel', 'mode': 'share', 'total': 40, 'groups': 10, 'each': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ ÷ 10 = 2.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '___ ÷ 10 = 6.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says 20 and 60 (or holds up the cards): 20 · 60', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 10, 90, 100], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '10'], [10, 20, '10'], [20, 30, '10'], [30, 40, '10'], [40, 50, '10'], [50, 60, '10'], [60, 70, '10'], [70, 80, '10'], [80, 90, '10'], [90, 100, '10']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 after the steps: 80 − 20 = 60 · 60 ÷ 10 = 6 coins', tool={'k': 'coins', 'coins': [20, 10, 10, 10, 10, 10, 10]}),
        dict(mode='point', prompt='Point to all that equal 3.', correct_when='Points to 30 ÷ 10 and 1 + 2', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 100 ÷ 10 = 10 and 20 ÷ 2 = 10.', tool={'k': 'barmodel', 'mode': 'group', 'total': 100, 'each': 10, 'groups': 10}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 50 ÷ 10 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pages on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 pages', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
    ],
})
