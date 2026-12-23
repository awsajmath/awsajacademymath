"""G1 · Add equal groups (support block; WRM Year 2 content).
Sources: WRM Y2 Spring Block 2 Step 3 teaching slides, worksheet, true or false, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: counters on plates, cube towers, hands, plain dirham coins
(Qatari money instead of pence). Repeated addition only: no × symbol yet (next steps)."""
import svg
from lessons import BOX, SBOX, yes_no, coins_svg, _gd
from defs._yb02 import eq, eqs, calc, picks, W, guides, plates, DRAW, RED, GRN, YEL, BLUE
from defs.g1_recognise_equal_groups import grp, hands, TF, EG

_F = 'font-family="Andika, sans-serif"'


def towers(n, h, s=20, gap=22, color="#e0457b"):
    """n towers of h cubes standing side by side."""
    body = ""
    for i in range(n):
        x = 4 + i * (s + gap)
        for j in range(h):
            body += f'<rect x="{x}" y="{4 + j * s}" width="{s}" height="{s}" fill="{color}" stroke="#222" stroke-width="1.4"/>'
    return svg._svg(8 + n * s + (n - 1) * gap, 8 + h * s, body)


def plus(n, total="{B}", box="{S}"):
    """an addition frame with n boxes: [ ] + [ ] + [ ] = total."""
    return eq(" + ".join([box] * n) + f" = {total}")


L = dict(
    id="G1_Add_equal_groups", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "numberline", "coins", "barmodel"],
    grade="Grade 1",
    title="Add equal groups",
    ican="I can add equal groups to find the total.",
    ccss="2.OA.C.4, 3.OA.A.1",
    wrm="WRM Year 2 · Spring Block 2 · Step 3",
    warm_domains=["Add", "Place value", "Place value", "Money"],
    warm=[],
    prereq=[
        dict(q=f'Count how many in each group.<div class="vis">{grp([3, 3, 3, 3], r=12, per_row=2)}</div>' + eq("{S} in each"),
             a="3 in each group", slide="4 equal groups. Count how many in each group."),
        dict(q=f'Circle the answer.<p class="big">5 + 5 + 5</p>{picks(10, 15, 555)}', a="15", slide="5 + 5 + 5 = ___: circle 10, 15 or 555."),
        dict(q='Count in 2s.<div class="vis">' + svg.track(["2", "4", "6", "", ""], w=70, h=58) + '</div>', a="8, 10", slide="Count in 2s: 2, 4, 6, ___, ___"),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("repeated addition", "add the same number again"), ("total", "how many in all")],
        svg=grp([4, 4, 4], r=12),
        rule="3 equal groups with 4 in each group. Add the groups: 4 + 4 + 4 = 12. Write one number for each group.",
        stem="There are ___ equal groups with ___ in each group. ___ + ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="Each box has 6 cakes. Complete the sentences.", svg=plates(3, 6, r=13, shape="box", color=YEL),
             work=eq("{B} equal groups of {B}") + plus(3, "{B}"), a="3 equal groups of 6 · 6 + 6 + 6 = 18",
             notes="DO: Touch each box: '3 equal groups. 6 in each group.' Write a 6 for each box: 6 + 6 + 6. Count on: 6, 12, 18. SAY: 'One 6 for each group.'"),
        dict(prompt="Draw a picture for 3 + 3 + 3 + 3 + 3 = 15.", work=DRAW + eq("{B} equal groups of {B}"), a="5 circles with 3 in each · 5 equal groups of 3",
             notes="THINK ALOUD: 'How many 3s? Count them: 5. So 5 groups. 3 in each.' Draw 5 circles, then 3 dots in each. Count in 3s to check: 15."),
    ],
    wedo=[
        dict(prompt="Each tower has 5 cubes. Complete the addition.", svg=towers(4, 5, s=32, gap=34), work=plus(4, "{B}"), a="5 + 5 + 5 + 5 = 20",
             notes="ASK: 'How many towers? How many cubes in each?' Partners write a 5 for each tower. Count in 5s: 5, 10, 15, 20."),
        dict(prompt="Count the fingers. Write the addition.", svg=hands(3), work=plus(3, "{B}"), a="5 + 5 + 5 = 15",
             notes="ASK: 'How many fingers on one hand? 5.' Hold up your own hands. Write 5 + 5 + 5. Count in 5s: 15."),
        dict(prompt="Majid has 5 coins. Each coin is 10 dh. Find how many dirhams.", svg=coins_svg([10, 10, 10, 10, 10], grade="Grade 1"),
             work=eq("10 + 10 + 10 + 10 + 10 = {B}"), a="10 + 10 + 10 + 10 + 10 = 50 · 50 dirhams",
             notes="ASK: 'Are the coins the same? Yes: equal groups of 10.' Count in 10s: 10, 20, 30, 40, 50. SAY: 'Majid has 50 dirhams.'"),
        dict(prompt="Esraa says: “5 + 5 = 2 + 2 + 2 + 2 + 2.” Circle True or False.", svg=svg.stack(grp([5, 5], r=10, color=RED), grp([2, 2, 2, 2, 2], r=10), gap=14),
             work=TF + eq("Both make {B}."), a="True. Both make 10.",
             notes="ASK: 'Top: 2 groups of 5. Bottom: 5 groups of 2. Count each.' Both 10. SAY: 'Different groups, the same total. Esraa is right.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentences.", svg=grp([2, 2, 2, 2], r=14, color=GRN),
             work=eq("{B} equal groups of {B}") + plus(4, "{B}"), a="4 equal groups of 2 · 2 + 2 + 2 + 2 = 8"),
        dict(stars=1, prompt="Write the addition.", svg=grp([6, 6], r=13, color=RED), work=plus(2, "{B}"), a="6 + 6 = 12"),
        dict(stars=1, prompt="Work it out.", work=calc("10 + 10 + 10"), calc=True, a="30"),
        dict(stars=2, prompt="Circle the addition that matches the picture.", svg=grp([4, 4, 4], r=12),
             work=picks("4 + 4 + 4", "3 + 3 + 3", "3 + 4", "4 + 4"), a="4 + 4 + 4"),
        dict(stars=2, prompt="3 + 3 + 3 + 3 = 12. Complete the sentence.", work=eq("{B} equal groups of {B}"), a="4 equal groups of 3"),
        dict(stars=2, prompt="Khadija has 20 dirhams in coins. 1. Find how many 10 dh coins make 20 dh. 2. Find how many 5 dh coins make 20 dh.",
             svg=coins_svg([[10], [5]], sep=80, grade="Grade 1"), work=eqs("1. {B} coins of 10 dh", "2. {B} coins of 5 dh"),
             a="1. 2 coins (10 + 10 = 20) · 2. 4 coins (5 + 5 + 5 + 5 = 20)"),
        dict(stars=3, prompt="Circle all the additions that make 12.", work=picks("6 + 6", "4 + 4 + 4", "5 + 5", "3 + 3 + 3 + 3"),
             a="6 + 6, 4 + 4 + 4 and 3 + 3 + 3 + 3"),
        dict(stars=3, prompt="Are 2, 2, 2 and 3 equal groups? Circle Yes or No. Explain why.", work=yes_no() + eq("One group has {B}, not 2."), a="No. One group has 3, not 2."),
    ],
    exit=[
        dict(wide=True, prompt="3 equal groups. 6 in each group. Write the addition.", work=plus(3, "{B}"), a="6 + 6 + 6 = 18"),
        dict(wide=True, prompt="Write the addition.", svg=grp([5, 5, 5], r=13, color=YEL), work=plus(3, "{B}"), a="5 + 5 + 5 = 15"),
    ],
)
for _k, _i in (("ido", 0), ("ido", 1), ("wedo", 0), ("wedo", 2), ("wedo", 3), ("youdo", 0), ("youdo", 1), ("youdo", 3), ("youdo", 6)):
    L[_k][_i]["wide"] = True

L["student_intro"] = "In this lesson we will add equal groups. We add the same number again to find the total."

L["warm4"] = [
    W(calc("6 + 6"), "12", "6 + 6 = ___", "Add", "fluency", calc=True),
    W('Complete.' + eq("60 + {B} = 100"), "40", "60 + ___ = 100", "Place value", "last week"),
    W('Find 1 more.' + eq("1 more than 45 is {B}"), "46", "1 more than 45 is ___", "Place value", "last month"),
    W(f'How much money?{coins_svg([10, 5, 1], grade="Grade 1")}' + eq("{B} dirhams"), "16 dirhams", "10 dh + 5 dh + 1 dh = ___ dirhams", "Money", "last term"),
]

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 3 · Add equal groups"
L["guide_url"] = "https://drive.google.com/file/d/1Ni6i4CsSHdrcitGxEThGelV3lu6ir9zD/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Equal groups can be added to find the total: “There are ___ equal groups with ___ in each group. ___ + ___ + ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> write one number for each group, and every number is the same. Count the groups to know how many numbers to write.</div>
<h4>Key model</h4><p>Counters on plates, cube towers, hands, coins of one value.</p>
<h4>Avoid</h4><p>The × symbol and multiplication sentences (next step). Say “groups of”, never “lots of”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: doubles (fluency), add tens to 100, 1 more, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>In each group: 3.</li><li>5 + 5 + 5 = 15.</li><li>Count in 2s: 8, 10.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say how many groups and how many in each (yesterday), stay there with real plates.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = the same in each</li><li><b>repeated addition</b> = add the same number again</li><li><b>total</b> = how many in all</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups? How many in each group?”</li><li>“Write one number for each group.”</li><li>“Count in 2s, 5s or 10s to add.”</li></ul>
<h4>Routine</h4><p>Count the groups, count in each, write the addition, find the total.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Picture to addition: 3 boxes of 6, 6 + 6 + 6 = 18.</li><li>Addition to picture: 3 + 3 + 3 + 3 + 3 is 5 groups of 3.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes the number of groups as the addend:</b> “Each number is how many in ONE group.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the groups; B says how many in each; together write the addition and count in steps.</p>
<h4>Watch for</h4><ul><li><b>Wrong number of addends:</b> touch each group as you write each number.</li><li><b>Counts all in 1s:</b> “Count in 5s.”</li><li><b>Thinks 5 + 5 and 2 + 2 + 2 + 2 + 2 are different:</b> count both: 10.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters, cubes and plain dirham coins on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: picture to addition and addition to groups. Leave the ★★★ “circle all” and “explain why” problems until the addition is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 equal groups of 6: 6 + 6 + 6 = 18. Shows: groups to repeated addition.</li><li>3 groups of 5: 5 + 5 + 5 = 15. Shows: picture to addition.</li></ul>
<h4>Show call</h4><p>Show 3 equal groups of 4. “How many equal groups? How many in each? Write the addition.” (4 + 4 + 4 = 12)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ equal groups with ___ in each group. ___ + ___ + ___ = ___.”</p><h4>Support</h4><p>Counters, cubes, plates, plain dirham coins.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, a hundred square and plain coins.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal groups, repeated addition, total.",
    point="Each number in the addition is one group. The groups are equal, so we add the same number again: 4 + 4 + 4 = 12.",
    ell="Pre-teach 3 words with plates. Point to one plate and say “4”, the next “plus 4”, and so on.",
    student="“There are ___ equal groups with ___ in each group. ___ + ___ + ___ = ___.” Rehearse: choral, partner, on your own.",
    tier2="Put a number card under each plate, then read the cards as an addition.")

guides(L, "prereq", [
    _gd(intro="In this problem we count how many in each group.", steps=["There are 4 plates.", "Count one plate: 3.", "Write 3."],
        tools=[EG(4, 3)], point="Groups first, then in each (yesterday).", say="“How many plates? How many on one plate?”",
        ell="Frame: “___ groups of ___.”", tier2="Use real plates.", watch="Writing 12 (all the counters). Response: “Look at ONE plate.”",
        stuck="Gate: if groups and in each are mixed up, rehearse with real plates before the lesson."),
    _gd(intro="In this problem we add 5 three times.", steps=["5 + 5 = 10.", "10 + 5 = 15.", "Circle 15."],
        tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 5, 10, 15, 20], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        point="Adding the same number again.", say="“Count in 5s: 5, 10, 15.”", ell="Hold up 3 hands of 5.", tier2="Use 3 towers of 5 cubes.",
        watch="Circling 555 (writing the digits). Response: “Add them. Count in 5s.”"),
    _gd(intro="In this problem we count in 2s.", steps=["Say 2, 4, 6.", "2 more: 8.", "2 more: 10."],
        tools=[{"k": "numbertrack", "from": 0, "to": 10, "hide": [8, 10]}], point="Counting in steps adds equal groups fast.",
        say="“2, 4, 6, what comes next?”", ell="Whisper 1, say 2 loud.", tier2="Pairs of cubes.", watch="Writing 7, 8. Response: “Jump 2 each time.”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we add 3 boxes of 6 cakes.", steps=["Count the boxes: 3 groups.", "6 in each box.", "Write a 6 for each box: 6 + 6 + 6.", "Count on: 6, 12, 18."],
        tools=[EG(3, 6)], point="Each 6 in the addition is one box: 3 boxes, so 3 sixes.", say="“One 6 for each group.”",
        student="“There are 3 equal groups with 6 in each group. 6 + 6 + 6 = 18.”", ell="Point to a box as you say each 6.",
        tier2="Put a 6 card under each box.", watch="Writing 3 + 3 + 3 + 3 + 3 + 3. Response: “Each number is how many in ONE box.”"),
    _gd(intro="In this problem we draw a picture for 3 + 3 + 3 + 3 + 3.", steps=["Count the 3s: 5.", "Draw 5 circles.", "Draw 3 dots in each.", "Count in 3s: 15."],
        tools=[EG(5, 3)], point="The number of 3s is the number of groups; each 3 is one group.", say="“How many 3s? That is how many groups.”",
        student="“There are 5 equal groups with 3 in each group.”", ell="Tap each 3 in the sentence and count aloud.",
        tier2="Cross out each 3 as you draw its group.", watch="Drawing 3 groups of 5. Response: “Count the 3s. How many?”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we add 4 towers of 5.", steps=["Count the towers: 4.", "5 cubes in each.", "Write 5 + 5 + 5 + 5.", "Count in 5s: 20."],
        tools=[EG(4, 5)], point="Equal towers are equal groups.", say="“How many towers? How many in each?”", student="“5 + 5 + 5 + 5 = 20.”",
        ell="Frame: “There are ___ towers with ___ in each.”", tier2="Build 4 towers of 5 cubes.", watch="Writing 4 + 4 + 4 + 4 + 4. Response: “Each number is one tower.”"),
    _gd(intro="In this problem we add the fingers on 3 hands.", steps=["1 hand has 5 fingers.", "3 hands: 5 + 5 + 5.", "Count in 5s: 15."],
        tools=[EG(3, 5), {"k": "fingers", "n": 5}], point="A hand is a group of 5.", say="“How many fingers on one hand?”", student="“5 + 5 + 5 = 15.”",
        ell="Students hold up a hand and say “5”.", tier2="3 students hold up one hand each; count in 5s.", watch="Writing 3 + 3 + 3 + 3 + 3. Response: “How many fingers on ONE hand?”"),
    _gd(intro="In this problem Majid has 5 coins of 10 dh.", steps=["5 coins, all 10 dh.", "10 + 10 + 10 + 10 + 10.", "Count in 10s: 50 dirhams."],
        tools=[{"k": "coins", "coins": [10, 10, 10, 10, 10]}, EG(5, 10)], point="Coins of one value are equal groups: each 10 dh coin is a group of 10.",
        say="“Count in 10s: 10, 20 ...”", student="“Majid has 50 dirhams.”", ell="Pre-teach “coin” and “dirham” with real coins.",
        tier2="Count 5 ten-rods: 10, 20, 30, 40, 50.", watch="Writing 5 dirhams (counting coins). Response: “Each coin is worth 10, not 1.”"),
    _gd(intro="In this problem we check Esraa's words.", steps=["Top: 5 + 5 = 10.", "Bottom: 2 + 2 + 2 + 2 + 2 = 10.", "Both 10: True."],
        tools=[EG(2, 5), EG(5, 2)], point="Assessment format: true or false. Different equal groups can make the same total.",
        say="“Count each picture. Same total?”", student="“True. Both make 10.”", ell="Teach “true” and “false” with thumbs.",
        tier2="Build both with 10 cubes: regroup them.", watch="Saying False because the sentences look different. Response: “Find each total.”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we add 4 groups of 2.", steps=["1. Count the plates: 4 groups.", "2. 2 in each.", "3. Write a 2 for each plate.", "4. Count in 2s: 8."],
        tools=[EG(4, 2)], point="One number for each group.", tell="“Touch a plate, write a 2.”", ell="Frame: “There are ___ equal groups of ___.”",
        tier2="Put a 2 card under each plate.", watch="Writing 4 + 4. Response: “How many on ONE plate?”"),
    _gd(intro="In this problem we add 2 groups of 6.", steps=["1. 2 plates.", "2. 6 on each.", "3. 6 + 6 = 12."],
        tools=[EG(2, 6)], point="2 equal groups: a double.", tell="“2 plates, so 2 numbers.”", ell="Frame: “___ + ___ = ___.”",
        tier2="Use a ten frame for 6 + 6.", watch="Writing 2 + 6. Response: “Each number is one plate.”"),
    _gd(intro="In this problem we add 10 three times.", steps=["1. Count in 10s.", "2. 10, 20, 30.", "3. Write 30 on the grid."],
        tools=[{"k": "bundles", "tens": 3, "ones": 0}], point="Count in 10s to add groups of 10.", tell="“Count in 10s. Write the answer on the grid.”",
        ell="Say it: “10, 20, 30.”", tier2="3 ten-rods.", watch="Writing 101010. Response: “Add them. Count in 10s.”"),
    _gd(intro="In this problem we choose the addition for 3 groups of 4.", steps=["1. 3 plates, 4 on each.", "2. A 4 for each plate: 4 + 4 + 4.", "3. Circle it."],
        tools=[EG(3, 4)], point="★★ Assessment format: choose 1 of 4. The addition has one number for each group.",
        tell="“Count the plates. That is how many numbers.”", ell="Read each choice aloud.", tier2="Cover the choices; write your own first.",
        watch="Circling 3 + 3 + 3. Response: “Is there 3 on each plate?”"),
    _gd(intro="In this problem we find the groups in 3 + 3 + 3 + 3.", steps=["1. Count the 3s: 4.", "2. 4 equal groups.", "3. 3 in each group."],
        tools=[EG(4, 3)], point="★★ Addition to groups: the number of 3s is the number of groups.", tell="“Count the 3s. Draw it if it helps.”",
        ell="Frame: “There are ___ equal groups of ___.”", tier2="Draw 4 circles with 3 in each.", watch="Writing 3 equal groups of 4. Response: “How many 3s did you count?”"),
    _gd(intro="In this problem Khadija has 20 dirhams in coins.", steps=["1. 10 dh coins: 10 + 10 = 20, so 2 coins.", "2. 5 dh coins: 5 + 5 + 5 + 5 = 20, so 4 coins.", "3. Write both on the grid."],
        tools=[{"k": "coins", "coins": [10, 10]}, {"k": "coins", "coins": [5, 5, 5, 5]}], point="★★ Two steps: equal coins add up to 20. Smaller coins, more coins.",
        tell="“Two questions. Add 10s until 20. Then add 5s until 20.”", ell="Pre-teach “could have”. Frame: “Khadija could have ___ coins.”",
        tier2="Real coins: lay 10 dh coins to 20, then 5 dh coins to 20.", watch="Writing 20 coins. Response: “Each coin is worth 10, not 1.”"),
    _gd(intro="In this problem we circle all the additions that make 12.", steps=["1. 6 + 6 = 12. 2. 4 + 4 + 4 = 12.", "3. 5 + 5 = 10. 4. 3 + 3 + 3 + 3 = 12.", "5. Circle 3 answers."],
        tools=[{"k": "counters", "n": 12}], point="★★★ Assessment format: “circle all”. 12 can be made with different equal groups.",
        tell="“Check every one. There may be more than one answer.”", ell="Pre-teach “circle all”.", tier2="12 counters: try each one.",
        watch="Circling only 6 + 6. Response: “Check the others too.”", reveals="Sees one total as many equal groups. Skip if overloaded."),
    _gd(intro="In this problem we explain why it is not equal groups.", steps=["1. Look at each number: 2, 2, 2, 3.", "2. 3 is not 2.", "3. Circle No. Write 3."],
        tools=[EG(3, 2)], point="★★★ Assessment format: “Explain why”. Equal groups have the same number every time.",
        tell="“Say why with numbers.”", ell="Frame: “One group has ___, not 2.”", tier2="Build the 4 groups with cubes.",
        watch="Circling Yes. Response: “Is every number the same?”", reveals="Explains equal groups with numbers. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we write the addition for 3 groups of 6.", steps=["Write a 6 for each group.", "6 + 6 + 6.", "18."],
        point="Groups to repeated addition.", reveals="6 + 6 + 6 = 18. Students who write 3 + 6 need more picture work.", ell="Read aloud.",
        tier2="Read aloud; allow counters.", watch="Writing 3 + 3 + 3 + 3 + 3 + 3. Note it for tomorrow."),
    _gd(intro="In this problem we write the addition for 3 groups of 5.", steps=["3 plates, 5 on each.", "5 + 5 + 5.", "15."],
        point="Picture to addition.", reveals="5 + 5 + 5 = 15.", ell="Read aloud.", tier2="Read aloud.", watch="Writing 3 + 3 + 3 + 3 + 3. Note it."),
])


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): support card on every problem, exit tools, warm-up guides ----------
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


def _eg(g, e, thing="counters"):
    t = g * e
    return dict(concrete=[f"Put out {g} plates.", f"Put {e} {thing} on each plate.", f"Count in {e}s, one plate at a time: {', '.join(str(e * i) for i in range(1, g + 1))}."],
                visual=[f"Draw {g} circles with {e} dots in each.", f"Write {e} under each circle: {' + '.join([str(e)] * g)}.", f"Jump {g} jumps of {e} on a number line to {t}."],
                say=f"“{g} equal groups with {e} in each. One {e} for each group.”",
                tools=[EG(g, e), {"k": "numberline", "from": 0, "to": t, "step": 1 if t <= 20 else (2 if t <= 30 else 5), "jumps": [[e * i, e * (i + 1), f"+{e}"] for i in range(g)]}])


_sup(L["prereq"][0], **_eg(4, 3))
_sup(L["prereq"][1], **_eg(3, 5) | dict(say="“5 + 5 + 5: count in 5s. 5, 10, 15.”"))
_sup(L["prereq"][2], concrete=["Make pairs of cubes.", "Count the pairs in 2s: 2, 4, 6, 8, 10."], visual=["Draw a number track 0 to 10.", "Jump 2 each time: 8, then 10."],
     say="“Each step is 2 more.”", tools=[{"k": "numbertrack", "from": 0, "to": 10, "hide": [8, 10]}, EG(5, 2)])
_sup(L["ido"][0], **_eg(3, 6, "cakes"))
_sup(L["ido"][1], **_eg(5, 3))
_sup(L["wedo"][0], **_eg(4, 5, "cubes") | dict(concrete=["Build 4 towers of 5 cubes.", "Touch each tower and say 5.", "Count in 5s: 5, 10, 15, 20."]))
_sup(L["wedo"][1], concrete=["3 students hold up 1 hand each.", "Count the fingers in 5s: 5, 10, 15."], visual=["Draw 3 hands, or 3 circles with 5 dots.", "Write 5 under each: 5 + 5 + 5."],
     say="“A hand is a group of 5.”", tools=[EG(3, 5), {"k": "fingers", "n": 5}])
_sup(L["wedo"][2], concrete=["Lay out 5 coin cards of 10 dh.", "Put a ten rod on each coin.", "Count the rods in 10s: 50."],
     visual=["Draw 5 circles, write 10 in each.", "Jump 5 jumps of 10 on a number line: 50."], say="“Each coin is worth 10. 5 groups of 10 is 50 dirhams.”",
     tools=[{"k": "coins", "coins": [10, 10, 10, 10, 10], "price": "50 dh"}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[10 * i, 10 * i + 10, "+10"] for i in range(5)]}])
_sup(L["wedo"][3], concrete=["Make 2 towers of 5 cubes.", "Break them into towers of 2: 5 towers.", "Count both ways: 10."],
     visual=["Draw 2 circles of 5 and 5 circles of 2.", "Count each picture: 10 and 10."], say="“Same cubes, new groups. Both make 10.”", tools=[EG(2, 5), EG(5, 2)])
_sup(L["youdo"][0], **_eg(4, 2))
_sup(L["youdo"][1], **_eg(2, 6))
_sup(L["youdo"][2], concrete=["Lay down 3 ten rods.", "Count in 10s: 10, 20, 30."], visual=["Draw 3 sticks.", "Jump 3 jumps of 10 on a number line: 30."],
     say="“3 groups of 10 is 30.”", tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 30, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}])
_sup(L["youdo"][3], **_eg(3, 4))
_sup(L["youdo"][4], **_eg(4, 3))
_sup(L["youdo"][5], concrete=["Use coin cards. Put down 10 dh coins until you have 20: 2 coins.", "Now 5 dh coins until 20: 4 coins."],
     visual=["Draw a bar of 20.", "Split it into 10 and 10, then into 5, 5, 5, 5."], say="“Smaller coins: more coins to make 20.”",
     tools=[{"k": "coins", "coins": [10, 10], "price": "20 dh"}, {"k": "coins", "coins": [5, 5, 5, 5], "price": "20 dh"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": 20}])
_settools(L["youdo"][6], [{"k": "counters", "n": 12, "rows": 6}, EG(2, 6), EG(3, 4), EG(4, 3)])
_sup(L["youdo"][6], concrete=["Take 12 counters.", "Make 2 groups of 6, then 3 groups of 4, then 4 groups of 3.", "Count 5 + 5: only 10."],
     visual=["Draw each addition as groups of dots.", "Count the dots in each: 12 or not?"], say="“12 can be made with different equal groups.”",
     tools=[EG(2, 6), EG(3, 4), EG(4, 3), EG(2, 5)])
_sup(L["youdo"][7], concrete=["Make towers of 2, 2, 2 and 3 cubes.", "Stand them side by side. Is one taller?"], visual=["Draw 4 circles with 2, 2, 2 and 3 dots.", "Circle the group that is different."],
     say="“Equal groups have the same number each time. One group has 3.”", tools=[EG(3, 2), {"k": "counters", "n": 9}])
_settools(L["exit"][0], [EG(3, 6)])
_sup(L["exit"][0], **_eg(3, 6))
_settools(L["exit"][1], [EG(3, 5)])
_sup(L["exit"][1], **_eg(3, 5))

from lessons import _gd as _gd1  # noqa: E402
L["warm4_guides"] = [
    _gd1(intro="In this box we add the double 6 + 6.", steps=["Show 6 on each hand (5 and 1).", "Make 10 and 2 more.", "Write 12."], point="Double 6: 6 + 4 fills 10, 2 more is 12.",
         ell="Frame: “6 + 6 = ___.”", tier2="Use two ten frames.", watch="Writing 66 or 11. Response: “6 and 6 more. Fill the frame first.”",
         tools=[{"k": "tenframe", "count": 6, "count2": 6}],
         support=dict(concrete=["Put 6 counters on a ten frame and 6 on another.", "Move 4 to fill the first frame.", "10 and 2 is 12."], visual=["Draw 2 ten frames with 6 dots each.", "Ring 10 dots. Count 2 more."],
                      say="“Double 6 is 12.”", tools=[{"k": "tenframe", "count": 6, "count2": 6}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[6, 10, "+4"], [10, 12, "+2"]]}])),
    _gd1(intro="In this box we add tens to make 100.", steps=["60 is 6 tens.", "6 tens and 4 tens is 10 tens.", "Write 40."], point="6 + 4 = 10, so 60 + 40 = 100.",
         ell="Frame: “60 + ___ = 100.”", tier2="Use 10 rods.", watch="Writing 4. Response: “4 tens is 40.”",
         tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 100, "+40"]]}],
         support=dict(concrete=["Lay down 6 rods.", "Add rods until there are 10 rods: 4 more.", "4 rods is 40."], visual=["Draw a number line 0 to 100 in 10s.", "Jump from 60 to 100: 4 jumps of 10."],
                      say="“6 tens and 4 tens is 10 tens: 100.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[60, 100, "+40"]]}])),
    _gd1(intro="In this box we find 1 more than 45.", steps=["Find 45.", "Step on 1.", "Write 46."], point="1 more is the next number.",
         ell="Frame: “1 more than 45 is ___.”", tier2="Use a number track.", watch="Writing 55. Response: “1 more, not 10 more.”",
         tools=[{"k": "numbertrack", "from": 40, "to": 50, "marker": 45, "hide": [46]}],
         support=dict(concrete=["Build 45 with 4 rods and 5 cubes.", "Add 1 cube: 46."], visual=["Find 45 on the hundred square.", "Move right 1: 46."],
                      say="“1 more is the next number.”", tools=[{"k": "bundles", "tens": 4, "ones": 5}, {"k": "hundred", "window": [41, 50], "hide": [46]}])),
    _gd1(intro="In this box we count the money.", steps=["Start with 10 dh.", "Count on 5: 15.", "Count on 1: 16."], point="Start with the coin worth the most.",
         ell="Frame: “There are ___ dirhams.”", tier2="Use coin cards.", watch="Writing 3 (coins). Response: “Read the number on each coin.”",
         tools=[{"k": "coins", "coins": [10, 5, 1], "price": "16 dh"}],
         support=dict(concrete=["Use coin cards 10 dh, 5 dh, 1 dh.", "Swap each for cubes: 1 rod, 5 cubes, 1 cube.", "Count: 16."], visual=["Draw a number line 0 to 20.", "Jump 10, then 5, then 1."],
                      say="“Count on from 10: 15, 16.”", tools=[{"k": "coins", "coins": [10, 5, 1], "price": "16 dh"}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[0, 10, "+10"], [10, 15, "+5"], [15, 16, "+1"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Repeated addition of equal groups is Grade 2 (2.OA.C.4)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 6, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46', tool={'k': 'numbertrack', 'from': 40, 'to': 50, 'marker': 45, 'hide': [46]}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['15 dh', '16 dh', '17 dh'], answer='16 dh', correct_when='Points to or taps 16 dh: 16 dirhams', tool={'k': 'coins', 'coins': [10, 5, 1], 'price': '16 dh'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 in each group', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': [0, 5, 10, 15, 20], 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 8 and 10 (or holds up the cards): 8, 10', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [8, 10]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ equal groups of ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 equal groups of ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + ___ + ... = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + 6 + ___ = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + 6 + 6 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 3 equal groups of 6 · 6 + 6 + 6 = 18 (or holds up the cards): 3 equal groups of 6 · 6 + 6 + 6 = 18', tool={'k': 'equalgroups', 'groups': 3, 'each': 6, 'total': 18}),
        dict(mode='build', prompt='Use counters in equal groups to show a picture for 3 + 3 + 3 + 3 + 3 = 15.', correct_when='Builds it: 5 circles with 3 in each · 5 equal groups of 3', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'total': 15}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + ___ + ... + ... = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + 5 + ___ + ... = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + 5 + 5 + ___ = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + 5 + 5 + 5 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 5, 5, 5, 5 and 20 (or holds up the cards): 5 + 5 + 5 + 5 = 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + ___ + ... = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + 5 + ___ = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + 5 + 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 5, 5, 5 and 15 (or holds up the cards): 5 + 5 + 5 = 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='10 + 10 + 10 + 10 + 10 = ___', correct_when='Says 10 + 10 + 10 + 10 + 10 = 50 · 50 dirhams (or holds up the cards): 10 + 10 + 10 + 10 + 10 = 50 · 50 ...', tool={'k': 'coins', 'coins': [10, 10, 10, 10, 10]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Both make 10.', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ equal groups of ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 equal groups of ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 + ___ + ... + ... = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 + 2 + ___ + ... = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 + 2 + 2 + ___ = ...', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 + 2 + 2 + 2 = ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 4 equal groups of 2 · 2 + 2 + 2 + 2 = 8 (or holds up the cards): 4 equal groups of 2 · 2 + 2 + 2 + 2 = 8', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + ___ = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + 6 = ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}], correct_when='Says 6, 6 and 12 (or holds up the cards): 6 + 6 = 12', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['4 + 4 + 4', '3 + 3 + 3', '3 + 4', '4 + 4'], answer='4 + 4 + 4', correct_when='Points to or taps 4 + 4 + 4: 4 + 4 + 4', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ equal groups of ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 equal groups of ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 4 and 3 (or holds up the cards): 4 equal groups of 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___. ___ coins', correct_when='Says 1. 2 coins (10 + 10 = 20) · 2. 4 coins (5 + 5 + 5 + 5 = 20) (or holds up the cards): 1. 2 coins (10 + 10 ...', tool={'k': 'coins', 'coins': [10, 10]}),
        dict(mode='point', prompt='Point to all the additions that make 12.', correct_when='Points to 6 + 6, 4 + 4 + 4 and 3 + 3 + 3 + 3', tool={'k': 'counters', 'n': 12, 'rows': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are 2, 2, 2 and 3 equal groups?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. One group has 3, not 2.', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + ___ + ... = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + 6 + ___ = ...', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 + 6 + 6 = ___.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 6, 6, 6 and 18 (or holds up the cards): 6 + 6 + 6 = 18', tool={'k': 'equalgroups', 'groups': 3, 'each': 6, 'total': 18}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + ___ + ... = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + 5 + ___ = ...', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 + 5 + 5 = ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 5, 5, 5 and 15 (or holds up the cards): 5 + 5 + 5 = 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
    ],
})
