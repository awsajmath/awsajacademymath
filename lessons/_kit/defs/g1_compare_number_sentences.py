"""G1 · Compare number sentences (support block).
Sources: WRM Y2 Autumn Block 2 Step 20 teaching slides, worksheet, answers, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: two bar models on one scale (the longer bar is the
greater side), rows of counters to cross out, and Tiny's speech bubble."""
import svg
from lessons import BOX, yes_no, _gd
from defs._yb02 import say, eq, eqs, calc, picks, W, bars, guides, _w

CMP = "{B}"     # the box between two sides: write <, > or =


def cmp(a, b):
    return eq(f"{a} {CMP} {b}")


def two_bars(r1, r2, n1, n2, unit=None):
    """two bars on one scale; the longer bar is about 420 wide whatever the numbers."""
    u = 420 / max(sum(r1), sum(r2))
    return bars([r1, r2], unit=u, names=[n1, n2], nw=150, h=66, fs=30)


def cross_rows(a, b, n1, n2):
    """two rows of counters to cross out (students write on them)."""
    def row(n):
        b = "".join(f'<circle cx="{26 + i*52}" cy="26" r="20" fill="#ffd966" stroke="#222" stroke-width="2.6"/>' for i in range(n))
        return svg._svg(52 * n + 4, 52, b)
    # light counters with a dark edge, so a pencil cross shows (black dots hid the crosses)
    return _w(svg.stack(row(a), row(b), gap=30))


L = dict(
    id="G1_Compare_number_sentences", warm_h=30, check_h=46,
    tools=["barmodel", "compare", "counters", "tenframe"],
    grade="Grade 1",
    title="Compare number sentences",
    ican="I can compare two number sentences with <, > or =.",
    ccss="1.OA.D.7",
    wrm="WRM Year 2 · Autumn Block 2 · Step 20",
    warm_domains=["Add", "Place value", "Place value", "Shapes"],
    warm=[],
    prereq=[
        dict(q=f'Circle the <b>greater</b> number.{picks(26, 28)}', a="28", slide="Circle the greater number: 26 or 28."),
        dict(q=calc("14 + 25"), a="39", slide="14 + 25 = ___", calc=True),
        dict(q=f'Is 40 + 5 <b>equal to</b> 45?{yes_no()}', a="Yes", slide="Is 40 + 5 equal to 45?"),
    ],
    intro=dict(
        vocab=[("greater than", "> more"), ("less than", "< fewer, smaller"), ("equal to", "= the same")],
        svg=two_bars([3, 6], [7, 1], "3 + 6", "7 + 1", unit=16),
        rule="Compare the whole side, not one number. The open side of < or > faces the greater side.",
        stem="___ is greater than / less than / equal to ___.",
    ),
    ido=[
        dict(prompt="Compare. Use the bar models.", svg=two_bars([3, 6], [7, 1], "3 + 6", "7 + 1", unit=14),
             work=cmp("3 + 6", "7 + 1"), a="3 + 6 > 7 + 1 (9 > 8)",
             notes="DO: Point to each bar. SAY: '3 + 6 is 9. 7 + 1 is 8. The top bar is longer.' Write >. SAY: '3 + 6 is greater than 7 + 1.'"),
        dict(prompt="Compare. Do not work it out.", svg=two_bars([14, 7], [14, 9], "14 + 7", "14 + 9", unit=8),
             work=cmp("14 + 7", "14 + 9"), a="14 + 7 < 14 + 9",
             notes="SAY: 'Both sides start with 14. What is different? 7 and 9. 9 is more, so 14 + 9 is greater.' Point to the extra part of the bottom bar."),
    ],
    wedo=[
        dict(prompt="Compare. Use the bar models.", svg=two_bars([5, 4], [6, 3], "5 + 4", "6 + 3", unit=14),
             work=cmp("5 + 4", "6 + 3"), a="5 + 4 = 6 + 3 (9 = 9)",
             notes="ASK: 'Which bar is longer?' (Same length.) 'Both are 9, so we write =.' Partners say the stem."),
        dict(prompt="1. Cross out 3 on the top row. 2. Cross out 4 on the bottom row. 3. Compare.", svg=cross_rows(9, 9, "9 − 3", "9 − 4"),
             work=cmp("9 − 3", "9 − 4"), a="9 − 3 > 9 − 4 (6 > 5)",
             notes="DO: Cross out together. ASK: 'Which row has more left?' SAY: 'We took away more on the bottom, so less is left.'"),
        dict(prompt="Tiny compares 45 − 11 and 45 − 24. Is Tiny right? Circle Yes or No.",
             svg=say("Tiny", "45 − 24 is greater.|24 is greater than 11."),
             work=yes_no() + cmp("45 − 11", "45 − 24"), a="No. 45 − 11 > 45 − 24",
             notes="ASK: 'Which side takes away more?' (45 − 24.) 'Take away more, less is left.' So 45 − 11 is greater. Check: 34 and 21."),
        dict(prompt="Tommy says 14 − 5 = 14 + 5. Is Tommy right? Circle Yes or No.",
             work=yes_no() + cmp("14 − 5", "14 + 5"), a="No. 14 − 5 < 14 + 5 (9 < 19)",
             notes="ASK: 'Is each side add or subtract?' One adds, one subtracts. SAY: 'Same numbers, but not the same total.' 9 < 19."),
    ],
    youdo=[
        dict(stars=1, prompt="Compare. Use the bar models.", svg=two_bars([4, 3], [4, 5], "4 + 3", "4 + 5", unit=14),
             work=cmp("4 + 3", "4 + 5"), a="4 + 3 < 4 + 5"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=cmp("7 + 22", "4 + 22"), a="7 + 22 > 4 + 22"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=cmp("30 + 4", "29 + 5"), a="30 + 4 = 29 + 5 (34 = 34)"),
        dict(stars=2, prompt="1. Cross out 5 on the top row. 2. Cross out 4 on the bottom row. 3. Compare.", svg=cross_rows(10, 9, "10 − 5", "9 − 4"),
             work=cmp("10 − 5", "9 − 4"), a="10 − 5 = 9 − 4 (5 = 5)"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=cmp("20 − 5", "20 − 6"), a="20 − 5 > 20 − 6"),
        dict(stars=2, prompt="Circle True or False.", work='<p class="big">16 = 10 + 5</p>' + picks("True", "False"), a="False. 10 + 5 = 15, not 16."),
        dict(stars=3, multistep=True, prompt="Complete. Then compare.", work=eqs("38 + 12 = {B}", "38 − 12 = {B}") + cmp("38 + 12", "38 − 12"),
             a="50 · 26 · 38 + 12 > 38 − 12"),
        dict(stars=3, prompt="Sam has 65 stickers. Mo has 65 stickers. Sam gets 17 more. Mo gets 16 more. Circle who has more stickers.",
             work=picks("Sam", "Mo") + cmp("65 + 17", "65 + 16"), a="Sam. 65 + 17 > 65 + 16"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=cmp("13 + 5", "13 + 9"), a="13 + 5 < 13 + 9"),
        dict(wide=True, prompt="Circle True or False.", work='<p class="big">20 − 7 = 8 + 5</p>' + picks("True", "False"), a="True. 20 − 7 = 13 and 8 + 5 = 13."),
    ],
)

for _k in ("ido", "wedo", "youdo"):
    for _p in L[_k]:
        _p["wide"] = True

L["student_intro"] = "In this lesson we will compare two number sentences. We will write <, > or =."

L["warm4"] = [
    W(calc("8 + 7"), "15", "8 + 7 = ___", "Add", "fluency", calc=True),
    W(f'Count the tens and ones.<div class="vis">{svg.base10(3, 6)}</div>' + eqs("{B} tens", "{B} ones"), "3 tens 6 ones (36)",
      "Count the tens and ones. ___ tens ___ ones", "Place value", "last month"),
    W('Find 10 more.' + eq("47 + 10 = {B}"), "57", "Find 10 more: 47 + 10 = ___", "Place value", "last week"),
    W(f'Circle the shape with 4 sides.<div class="vis">{svg.shapes_row()}</div>', "the square", "Circle the shape with 4 sides.", "Shapes", "last term"),
]

# ---------- Guide D (Y2 Aut B2 Step 20), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 20 · Compare number sentences"
L["guide_url"] = "https://drive.google.com/file/d/1WQmu-gyKOeQqGJPGxFs0Fh4WpiQt1WM-/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We compare the value of two whole number sentences with <, > or =: “___ is greater than / less than / equal to ___.”</p>
<div class="dnm"><b>Do not miss:</b> compare the totals of the two sides, not one number from each side. Take away more, and less is left.</div>
<h4>Key model</h4><p>Two bar models on one scale: the longer bar is the greater side. Counters to cross out for subtraction.</p>
<h4>Avoid</h4><p>Comparing one number only. Thinking the same digits always mean equal. Working out every side when the parts show the answer.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), place value, 10 more, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find the greater number: 28.</li><li>Add within 100: 14 + 25 = 39.</li><li>A sentence has a value: 40 + 5 is equal to 45.</li></ul>
<div class="dnm"><b>Gate:</b> if < > = are not secure, stay there: build 26 and 28 with base 10 and say “28 is greater than 26.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>greater than</b> (>)</li><li><b>less than</b> (<)</li><li><b>equal to</b> (=)</li></ul>
<h4>Teacher words</h4><ul><li>“Which whole side is greater? How do you know?”</li><li>“Is this side add or subtract?”</li><li>“Can you tell without working it out?”</li></ul>
<h4>Routine</h4><p>Build both sides, compare the bars, choose the symbol, say the stem. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Bars: 3 + 6 and 7 + 1.</li><li>Same first part: look only at what is different.</li></ol>
<h4>Watch for</h4><ul><li><b>Symbol the wrong way:</b> “The open side faces the greater side.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the left side, B reads the right side, both choose the symbol and say the stem.</p>
<h4>Watch for</h4><ul><li><b>“24 > 11, so 45 − 24 is greater” (Tiny):</b> “You took away more. Is what is left more or less?”</li><li><b>Same numbers means = (Tommy):</b> “One adds, one subtracts.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and bar strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: build both sides, choose < > =, say the stem. Leave the ★★★ problems until the symbol is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>13 + 5 < 13 + 9. Shows: compares by the part that is different.</li><li>20 − 7 = 8 + 5: True. Shows: reads = as “the same value as”.</li></ul>
<h4>Show call</h4><p>Show 50 − 12 and 50 − 20. “Which is greater, without working out? How do you know?” (50 − 12: it takes away less.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is greater than / less than / equal to ___.”</p><h4>Support</h4><p>Counters, ten frames and bar strips.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, a ten frame and a hundred square.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: greater than, less than, equal to.",
    point="A number sentence has a value. We compare the values: the longer bar shows the greater side.",
    ell="Pre-teach 3 words with gestures: arms wide for greater, close for less, flat hands for equal.",
    student="“___ is greater than / less than / equal to ___.” Rehearse: choral, partner, on your own.",
    tier2="Build both sides with cubes in two towers. The taller tower is the greater side.")

BARS = lambda a, b: {"k": "barmodel", "mode": "compare", "bars": [{"label": a[0], "value": a[1]}, {"label": b[0], "value": b[1]}]}
guides(L, "prereq", [
    _gd(intro="In this problem we find the greater number.", steps=["Look at the tens: both 2.", "Look at the ones: 6 and 8.", "Circle 28."],
        tools=[{"k": "compare", "a": 26, "b": 28}],
        point="< and > point the right way.", say="“The open side faces the greater number.”", ell="Frame: “28 is greater than 26.”",
        tier2="Build both with base 10.", watch="Circling 26. Response: “Same tens. Which has more ones?”",
        stuck="Gate: if the symbols are not secure, rehearse with base 10 before the lesson."),
    _gd(intro="In this problem we add 14 and 25.", steps=["Add the ones: 4 + 5 = 9.", "Add the tens: 1 + 2 = 3 tens.", "Write 39."],
        tools=[{"k": "bundles", "tens": 3, "ones": 9}],
        point="Add 2-digit numbers.", say="“Ones first, then tens.”", ell="Frame: “4 ones and 5 ones make 9 ones.”",
        tier2="Build with base 10.", watch="Writing 3 9 as 12. Response: “Ones with ones, tens with tens.”"),
    _gd(intro="In this problem we check if 40 + 5 is equal to 45.", steps=["Work out 40 + 5.", "It is 45.", "Circle Yes."],
        tools=[{"k": "compare", "a": 45, "b": 45}],
        point="A number sentence has a value.", say="“40 + 5 has the value 45.”", ell="Frame: “40 + 5 is equal to 45.”",
        tier2="Show 4 tens and 5 ones.", watch="Circling No because 5 is not 45. Response: “Look at the whole side: 40 + 5.”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we compare 3 + 6 and 7 + 1 with bars.",
        steps=["Read each bar: 3 + 6, 7 + 1.", "Which bar is longer? The top.", "Write >.", "Say: “3 + 6 is greater than 7 + 1.”"],
        tools=[BARS(("3 + 6", 9), ("7 + 1", 8))],
        point="The bar shows the value of the whole side: 9 is longer than 8.", say="“Look at the whole bar, not one part.”",
        student="“3 + 6 is greater than 7 + 1.”", ell="Point to each bar and say its value.", tier2="Build 2 towers: 3 + 6 cubes and 7 + 1 cubes.",
        watch="Choosing < because 7 > 3. Response: “Compare the whole bars.”"),
    _gd(intro="In this problem we compare without working it out.",
        steps=["What is the same? 14.", "What is different? 7 and 9.", "9 is more, so 14 + 9 is greater.", "Write <."],
        tools=[BARS(("14 + 7", 21), ("14 + 9", 23))],
        point="Same first part, so only the other part decides.", say="“Same 14. Then 7 or 9? 9 makes more.”",
        student="“The parts are the same, but this side has more.”", ell="Gesture: cover the 14s with your hands.", tier2="Cover the 14s; compare 7 and 9 only.",
        watch="Working out both sides every time. Response: “What is the same? Look only at what is different.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we compare 5 + 4 and 6 + 3.", steps=["Read the bars.", "Both bars end at 9.", "Write =."],
        tools=[BARS(("5 + 4", 9), ("6 + 3", 9))],
        point="Different parts can make the same whole: 9 = 9.", say="“Same length, so equal.”", student="“5 + 4 is equal to 6 + 3.”",
        ell="Flat hands for “equal”.", tier2="Build both with cubes; stand the towers side by side.",
        watch="Thinking different numbers can't be equal. Response: “Look at the bar ends.”"),
    _gd(intro="In this problem we cross out counters, then compare.",
        steps=["Cross out 3 on the top row.", "Cross out 4 on the bottom row.", "Count what is left: 6 and 5.", "Write >."],
        tools=[{"k": "counters", "n": 9, "rows": 9}],
        point="Take away more, less is left.", say="“The bottom row lost more.”", student="“9 − 3 is greater than 9 − 4.”",
        ell="Teach “cross out” and “left”.", tier2="Use real counters and take them away.",
        watch="Writing < because 4 > 3. Response: “Count what is left.”"),
    _gd(intro="In this problem we check what Tiny says.",
        steps=["Both start at 45.", "45 − 24 takes away more.", "So less is left.", "45 − 11 is greater: No."],
        tools=[BARS(("45 − 11", 34), ("45 − 24", 21))],
        point="With subtraction, the side that takes away more is less.", say="“You took away MORE. Is what is left more or less?”",
        student="“I take away more, so what is left is less.”", ell="Frame: “Tiny is wrong because ___.”", tier2="Check with smaller numbers: 10 − 2 and 10 − 7.",
        watch="Agreeing with Tiny. Response: “Work it out to check: 34 and 21.”"),
    _gd(intro="In this problem we check what Tommy says.",
        steps=["Read each sign: − and +.", "14 − 5 = 9.", "14 + 5 = 19.", "Write <: No."],
        tools=[{"k": "compare", "a": 9, "b": 19}],
        point="The sign matters: add makes more, subtract makes less.", say="“Same numbers, different sign.”",
        student="“One is add, one is subtract, so they are not equal.”", ell="Point to + and − and say each word.", tier2="Circle the signs first.",
        watch="Saying =. Response: “Is each side add or subtract?”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we compare 4 + 3 and 4 + 5.", steps=["1. Look at the bars.", "2. Which bar is longer?", "3. Write <, > or =."],
        tools=[BARS(("4 + 3", 7), ("4 + 5", 9))],
        point="The bar shows the value of each side: 4 + 5 is longer, so 4 + 3 is less.", tell="“The open side faces the longer bar.”", ell="Frame: “4 + 3 is less than 4 + 5.”",
        tier2="Build with cubes.", watch="Writing >. Response: “Which bar is longer?”"),
    _gd(intro="In this problem we compare 7 + 22 and 4 + 22.", steps=["1. What is the same? 22.", "2. Compare 7 and 4.", "3. Write >."],
        tools=[{"k": "compare", "a": 29, "b": 26}],
        point="Same part (22), so compare the other parts.", tell="“Find the number that is the same first.”", ell="Frame: “The parts are the same, but ___.”",
        tier2="Cover the 22s.", watch="Writing < because 4 comes first. Response: “7 is more than 4.”"),
    _gd(intro="In this problem we compare 30 + 4 and 29 + 5.", steps=["1. Work out 30 + 4 = 34.", "2. Work out 29 + 5 = 34.", "3. Write =."],
        tools=[{"k": "compare", "a": 34, "b": 34}],
        point="One part is 1 less, the other is 1 more, so the totals are equal.", tell="“Different numbers can still be equal.”", ell="Flat hands for “equal”.",
        tier2="Use a hundred square to add.", watch="Writing > because 30 > 29. Response: “Compare the whole side.”"),
    _gd(intro="In this problem we cross out counters, then compare.", steps=["1. Cross out 5 on the top row.", "2. Cross out 4 on the bottom row.", "3. Count what is left.", "4. Write the symbol."],
        tools=[{"k": "counters", "n": 10, "rows": 10}],
        point="★★ After crossing out, both rows have 5 left, so the 2 sides have the same value: =.", tell="“Count what is left, not what you crossed out.”", ell="Frame: “10 − 5 is equal to 9 − 4.”",
        tier2="Use real counters.", watch="Writing >. Response: “Count what is left on each row.”"),
    _gd(intro="In this problem we compare 20 − 5 and 20 − 6.", steps=["1. Both start at 20.", "2. 20 − 6 takes away more.", "3. So 20 − 5 is greater: >."],
        tools=[{"k": "compare", "a": 15, "b": 14}],
        point="★★ Both start at 20; taking away 5 is less than taking away 6, so more is left: >.", tell="“Who takes away more?”", ell="Frame: “I take away more, so ___ is less.”",
        tier2="Check: 15 and 14.", watch="Writing < because 6 > 5. Response: “6 is taken away. Less is left.”"),
    _gd(intro="In this problem we check if 16 = 10 + 5 is true.", steps=["1. Read the = sign: both sides must have the same value.", "2. Work out 10 + 5 = 15.", "3. 16 and 15 are not the same.", "4. Circle False."],
        tools=[{"k": "compare", "a": 16, "b": 15}],
        point="★★ = means both sides have the same value. The total can be on the left: 16 is not 10 + 5, because 10 + 5 is 15.", tell="“Work out the side with + first. Then compare.”",
        ell="Frame: “16 is not equal to 15, so it is false.”", tier2="Build 16 cubes and 10 + 5 cubes; stand the towers side by side.",
        watch="Circling True because the answer is usually on the right. Response: “= means the same value. Is 15 the same as 16?”"),
    _gd(intro="In this problem we add and subtract the same numbers.", steps=["1. 38 + 12 = 50.", "2. 38 − 12 = 26.", "3. Compare: 50 > 26."],
        tools=[{"k": "compare", "a": 50, "b": 26}],
        point="★★★ The sum is greater than the difference.", tell="“Read the sign before you work it out.”", ell="Frame: “Add makes more. Subtract makes less.”",
        tier2="Use base 10.", watch="Writing 40 for 38 + 12. Response: “8 ones and 2 ones make 1 ten.”", reveals="Sees add vs subtract. Skip if overloaded."),
    _gd(intro="In this problem we compare stickers.", steps=["1. Both start with 65.", "2. Sam gets 17, Mo gets 16.", "3. 17 is more: Sam.", "4. Write >."],
        tools=[BARS(("Sam", 82), ("Mo", 81))],
        point="★★★ Same start, so compare what each gets.", tell="“Who gets more?”", ell="Frame: “Sam has more because ___.”",
        tier2="Draw two bars with the same start.", watch="Working out 82 and 81 slowly. Response: “The 65s are the same. Just compare 17 and 16.”",
        reveals="Reasons without working out. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we compare 13 + 5 and 13 + 9.", steps=["Same 13.", "5 or 9: 9 is more.", "Write <."],
        point="Both sides start with 13, so only 5 and 9 decide: 13 + 9 is greater.", reveals="<. Students who work out both sides can compare, but not yet reason.", ell="Read aloud.",
        tier2="Read aloud; allow bars.", watch="Writing >. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check if 20 − 7 = 8 + 5 is true.", steps=["Work out 20 − 7 = 13.", "Work out 8 + 5 = 13.", "Same value: circle True."],
        tools=[{"k": "compare", "a": 13, "b": 13}],
        point="= means both sides have the same value, even when both sides have a calculation.", reveals="True. Shows: reads = as “the same value as”.", ell="Read aloud; point to the = sign.",
        tier2="Read aloud.", watch="Circling False because the numbers are different. Note it for tomorrow's warm-up."),
])

# ---------- CCSS test gap (G1 OA test Q11): True or False equations, total alone on the left (branch tgaps) ----------
from defs._tgaps import exit_swap
_TF = picks("True", "False")
L["youdo"].insert(3, dict(stars=2, prompt="Circle True or False.", work=eq("17 = 12 + 6") + _TF,
    a="False. 12 + 6 = 18, and 17 is not 18.",
    guide=_gd(intro="In this problem the total is on the left: 17 = 12 + 6. We decide True or False.",
        point="★★ = means “is the same as”. It does not mean “the answer comes next”. Work out each side. "
              "If both sides are the same number, it is true. 12 + 6 = 18, and 18 is not 17, so it is false.",
        steps=["Read it: “17 is the same as 12 + 6.”", "Work out the right side: 12 + 6 = 18.",
               "Compare the 2 sides: 17 and 18.", "They are not the same. Circle False."],
        tools=[{"k": "barmodel", "whole": 18, "parts": [12, 6]}, {"k": "compare", "a": 17, "b": 18}],
        tell="“Find the number on each side. Same number? True.”",
        ell="Frame: “17 is ___ the same as 18. It is ___.” Teach “the same as” for =.",
        tier2="Build 17 cubes and 12 + 6 cubes. Put the towers side by side. Same height?",
        watch="Circling True because 17 comes first like an answer. Response: “= means the same as. Is 17 the same as 18?”")))
exit_swap(L, dict(wide=True, prompt="Circle True or False.", work=eq("20 − 7 = 8 + 5") + _TF,
    a="True. 20 − 7 = 13 and 8 + 5 = 13.",
    guide=_gd(intro="In this problem we check if both sides are the same: 20 − 7 and 8 + 5.",
        steps=["Work out the left side: 20 − 7 = 13.", "Work out the right side: 8 + 5 = 13.", "13 and 13 are the same. Circle True."],
        tools=[{"k": "compare", "a": 13, "b": 13}],
        point="= means “is the same as”: both sides make 13, so it is true.",
        reveals="True. Students who circle False because there is “no answer after =” still read = as “makes”.",
        ell="Read the equation aloud: “20 take away 7 is the same as 8 add 5.”", tier2="Read aloud; allow cubes.",
        watch="Working only one side. Note it for tomorrow.")))
