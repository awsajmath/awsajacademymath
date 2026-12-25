"""G3 · Properties of multiplication: commutative, identity and distributive. Custom CCSS lesson #22 (3.OA.B.5).
No White Rose step. Sources: the CCSS standard (apply properties of operations as strategies to multiply: if 6 × 4 = 24
is known, then 4 × 6 = 24; 8 × 7 = 8 × 5 + 8 × 2). The site data has no Essential Element for 3.OA.B.5, so the SPED access
notes use the site's approaching-level band for 3.OA.B.5 (switching the order of the factors with guidance) and arrays
of counters. MW4K "Multiplication · 04 Commutative Property of Multiplication", "Multiplication · 07 Identity
Property", "Multiplication · 06 Distributive Property of Multiplication" and "Multiplication · 01 Identifying the
Property" (ideas only, all redrawn). Pictures: arrays (rows go across) and arrays split by a red dashed line."""
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b2 import (arr, side, frac_rect, frame, vis, finish, sheet_guide, warm_guide)

AR = lambda r, c, split=None: [dict({"k": "array", "rows": c, "cols": r}, **({"split": split} if split else {})), {"k": "multchart", "col": c, "hit": [r, c]}]
SPLIT3 = lambda a, b, c, n: frame(f'{a} × {n} = {SBOX} &nbsp; {b} × {n} = {SBOX}') + frame(f'{c} × {n} = {BOX}')
PROPS = ["commutative", "identity", "distributive"]

L = dict(
    id="G3_Properties_of_multiplication", warm_h=30, check_h=46,
    tools=["multchart", "counters", "grid", "numberline"],
    grade="Grade 3",
    title="Properties of multiplication: commutative, identity and distributive",
    ican="I can use the commutative, identity and distributive properties to multiply.",
    ccss="3.OA.B.5",
    wrm="Custom CCSS lesson · #22",
    student_intro="In this lesson we will use 3 properties of multiplication to find facts we do not know.",
    warm4=[
        dict(q=f'Round 74 to the nearest 10.<p class="big">{SBOX}</p>', a="70", slide="Round 74 to the nearest 10: ___", strand="Place value", when="last month"),
        dict(q=f'<p class="big">24 ÷ 3 = {SBOX}</p>', a="8", slide="24 ÷ 3 = ___", strand="Divide", when="last month", calc=True),
        dict(q=f'What fraction is shaded?<div class="vis">{frac_rect(4, 1)}</div><p class="big">{SBOX}</p>', a="1/4", slide="What fraction is shaded?", strand="Fractions", when="last term"),
        dict(q=f'<p class="big">352 − 27 = {SBOX}</p>', a="325", slide="352 − 27 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'<p class="big">6 × 4 = {SBOX}</p>', a="24", slide="6 × 4 = ___", calc=False),
        dict(q=f'Write the multiplication.<div class="vis">{arr(3, 5, r=10, gap=26)}</div><p class="big">3 × 5 = {SBOX}</p>', a="15", slide="3 rows of 5. 3 × 5 = ___"),
        dict(q=f'Split 7.<p class="frame">5 + {SBOX} = 7</p>', a="2", slide="Split 7: 5 + ___ = 7"),
    ],
    intro=dict(
        vocab=[("commutative", "switch the factors: the product stays the same"), ("identity", "a number × 1 is the same number"),
               ("distributive", "split a factor, multiply each part, add")],
        svg=arr(6, 4, split=5),
        rule="Commutative: 4 × 6 = 6 × 4. Identity: 9 × 1 = 9. Distributive: 6 × 4 = (5 × 4) + (1 × 4).",
        stem="I know ___ × ___ = ___, so ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Turn the array. Find both products.", svg=side(arr(4, 6, r=10, gap=26), arr(6, 4, r=10, gap=26), words=["4 × 6", "6 × 4"]),
             work=frame(f'4 × 6 = {SBOX}') + frame(f'6 × 4 = {SBOX}'), a="24 · 24 (commutative)"),
        dict(prompt="1 row of 9. Find the product.", svg=arr(1, 9, r=12, gap=32), work=frame(f'1 × 9 = {SBOX}') + frame(f'9 × 1 = {SBOX}'), a="9 · 9 (identity)"),
        dict(prompt="Split 7 rows of 6 into 5 rows and 2 rows. Find 7 × 6.", svg=arr(7, 6, split=5, r=10, gap=26), work=SPLIT3(5, 2, 7, 6), a="30 · 12 · 42"),
    ],
    wedo=[
        dict(prompt="3 × 8 = 24. Complete.", work=f'<p class="big">8 × 3 = {SBOX}</p>', a="24 (commutative)", calc=False),
        dict(prompt="Complete.", work=f'<p class="big">{SBOX} × 1 = 12</p>', a="12 (identity)", calc=False),
        dict(prompt="Split 8 rows of 4 into 5 rows and 3 rows. Find 8 × 4.", svg=arr(8, 4, split=5, r=10, gap=26), work=SPLIT3(5, 3, 8, 4), a="20 · 12 · 32"),
        dict(prompt="Circle the property: 6 × 9 = 9 × 6", work=choices(PROPS), a="commutative"),
    ],
    youdo=[
        dict(stars=1, prompt="Find both products.", svg=side(arr(2, 5, r=10, gap=26), arr(5, 2, r=10, gap=26), words=["2 × 5", "5 × 2"], gap=30),
             work=frame(f'2 × 5 = {SBOX}') + frame(f'5 × 2 = {SBOX}'), a="10 · 10"),
        dict(stars=1, prompt="Complete.", work=f'<p class="big">65 × 1 = {SBOX}</p>', a="65", calc=False),
        dict(stars=1, prompt="4 × 9 = 36. Complete.", work=f'<p class="big">9 × 4 = {SBOX}</p>', a="36", calc=False),
        dict(stars=2, prompt="Split 6 rows of 6 into 5 rows and 1 row. Find 6 × 6.", svg=arr(6, 6, split=5, r=10, gap=26), work=SPLIT3(5, 1, 6, 6), a="30 · 6 · 36"),
        dict(stars=2, wide=True, prompt="3 × (4 + 5) = 27. Complete. Do not multiply.", work=f'<p class="big">(3 × 4) + (3 × 5) = {SBOX}</p>', a="27 (distributive)", calc=False, multistep=False),
        dict(stars=2, prompt="Circle the property: 9 × 1 = 9", work=choices(PROPS), a="identity"),
        dict(stars=3, prompt="5 × 8 = 40. 2 × 8 = 16. Find 7 × 8.", work=f'<p class="big">7 × 8 = (5 × 8) + (2 × 8)</p><p class="big">7 × 8 = {SBOX}</p>', a="56 (40 + 16)", calc=False, multistep=True),
        dict(stars=3, prompt="Split 9 rows into 5 and 4 rows. Find 9 × 6.", svg=arr(9, 6, split=5, r=12, gap=28), work=SPLIT3(5, 4, 9, 6), a="30 · 24 · 54", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Split 7 rows of 4. Find 7 × 4.", svg=arr(7, 4, split=5, r=16, gap=40),
             work=frame(f'7 × 4 = (5 × 4) + (2 × 4) = {BOX}'), a="(5 × 4) + (2 × 4) = 20 + 8 = 28", multistep=False),
        dict(wide=True, prompt="5 × 7 = 35. Complete.", work=f'<p class="big">7 × 5 = {SBOX}</p>', a="35", calc=False),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 3.OA.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Use what you know to find what you do not know: switch the factors (commutative), × 1 keeps the number (identity), split a factor and add the parts (distributive): “I know ___ × ___ = ___, so ___ × ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> every property is shown with an array; the distributive property splits the array into two known facts (5 rows and the rest) and adds the products.</div>
<h4>Key model</h4><p>Arrays of counters (rows go across); a red dashed line splits an array into 5 rows and the rest.</p>
<h4>Avoid</h4><p>The property names before the pictures. “Turnaround facts” (say commutative). The associative property (not in this lesson).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: rounding, divide, fractions, subtract.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Recall 6 × 4.</li><li>Read an array as rows × columns.</li><li>Split 7 into 5 and 2.</li></ul>
<div class="dnm"><b>Gate:</b> if arrays are not secure, build 3 rows of 5 with counters before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>commutative</b> = switch the factors: the product stays the same</li><li><b>identity</b> = a number × 1 is the same number</li><li><b>distributive</b> = split a factor, multiply each part, add</li></ul>
<h4>Teacher words</h4><ul><li>“Turn the array. Did the number of counters change?”</li><li>“5 rows I know, 2 rows I know. Add them.”</li></ul>
<h4>Routine</h4><p>Show the array, say the fact, use the property, check on the multiplication chart (read down the columns).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Commutative: turn 4 × 6 into 6 × 4.</li><li>Identity: 1 row of 9.</li><li>Distributive: 7 × 6 = 5 × 6 + 2 × 6.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the factors</b> (7 × 6 = 13): “× means rows of. Count the rows.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says a fact, B says the property and shows it with counters.</p>
<h4>Watch for</h4><ul><li><b>Forgets to add the two parts</b>: “You have 5 rows and 2 rows. Put them back together.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and the multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: commutative and identity, and one split array. Leave the ★★★ 7 × 8 and 9 × 6 for later. Keep the 3 × (4 + 5) problem: the assessment writes the distributive property with parentheses.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 × 4 = (5 × 4) + (2 × 4) = 20 + 8 = 28. Shows: uses the distributive property, written with parentheses.</li><li>7 × 6 = 42. Shows: uses the commutative property.</li></ul>
<h4>Show call</h4><p>Show 8 × 6 split two ways: 5 × 6 + 3 × 6 and 4 × 6 + 4 × 6. “Do both give 48?”</p>""",
    "Sheet": sheet_guide("“I know ___ × ___ = ___, so ___ × ___ = ___.” “___ × 1 = ___.” “5 rows and ___ rows.”", "Counters, grid paper, the multiplication chart."),
}
L["warm_guide"] = warm_guide(["rounding", "divide", "fractions", "subtract"], "Give a number line 70 to 80 for box 1, base ten for box 4, counters for box 2 and a fraction strip for box 3.")
L["learn_guide"] = _gd(
    intro="In this lesson we will use 3 properties of multiplication to find facts.",
    point="Properties let us use facts we know: switch, × 1, split and add.",
    ell="Pre-teach commutative, identity, distributive, each with its array. Point to the picture as you say the word. Frame: “I know ___, so ___.”",
    student="“I know ___ × ___ = ___, so ___ × ___ = ___.” Choral, partner, alone.",
    tier2="No EE for 3.OA.B.5 in the site data. Access: build every array with counters on a mat, turn the mat to show commutative, and slide a ruler across to split rows.",
    watch="Students who treat the property names as new facts to memorize. Response: “Show me with the array.”")

# Visual / concrete support card for every problem (26 Nov).
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
CM = lambda a, b, p: S([f"Build {a} rows of {b} counters on a mat: {p}.", f"Turn the mat: {b} rows of {a}.", "Count again: the same."],
                       [f"Draw {a} rows of {b} dots.", "Turn the paper a quarter turn.", f"Read it as {b} × {a}."],
                       f"“Turning the array does not change the counters. {a} × {b} = {b} × {a} = {p}.”", "Check both on the multiplication chart.", AR(a, b))
ID = lambda n: S([f"Put {n} counters in 1 row." if n < 20 else f"Make 1 group of {n}.", "Count: the same number."], [f"Draw 1 group with {n} in it." if n >= 20 else f"Draw 1 row of {n} dots."],
                 f"“1 group of {n} is {n}. × 1 keeps the number.”", "Try 3 × 1 and 5 × 1 with counters first.", AR(n, 1) if n < 20 else [{"k": "equalgroups", "groups": 1, "each": n, "total": n}])
DS = lambda r, c, top: S([f"Build {r} rows of {c} counters.", f"Lay a ruler under row {top}.", f"Count the top part ({top} × {c} = {top * c}) and the bottom part ({r - top} × {c} = {(r - top) * c}).", f"Add: {r * c}."],
                         [f"Draw {r} rows of {c} dots.", f"Draw a red line after row {top}.", f"Write {top * c} + {(r - top) * c} = {r * c}."],
                         f"“Split into facts we know, then add. No counters are lost: {r} × {c} = {r * c}.”", "Use 5 rows: the 5s are easy.", AR(r, c, top))
BR = lambda a, b, c: S([f"Build {a} rows of {b + c} counters.", f"Lay a ruler after {b} counters in each row.", f"The 2 parts are {a} × {b} and {a} × {c}: the same counters."],
                       [f"Draw {a} rows of {b + c} dots.", f"Draw a line after {b} dots.", "Write the 2 parts with parentheses."],
                       f"“Same rows, same dots, just split: the answer is {a * (b + c)}.”", "Point to each part as you read the parentheses.", [{"k": "array", "rows": a, "cols": b + c, "split": b, "showTotal": True}])
SUP = {
    "prereq": [S(["Make 6 groups of 4 counters.", "Count in 4s: 24."], ["Draw 6 rows of 4 dots."], "“6 groups of 4 is 24.”", "Double 3 × 4 = 12.", AR(6, 4)),
               S(["Build 3 rows of 5 counters.", "Count in 5s: 15."], ["Ring each row of 5."], "“3 rows of 5 is 3 × 5.”", "Count 1 by 1 to check.", AR(3, 5)),
               S(["Take 7 counters.", "Move 5 to one side: 2 are left."], ["Draw 7 dots. Ring 5.", "Count the rest: 2."], "“7 is 5 and 2.”", "Use fingers: 5 on one hand, 2 on the other.",
                 [{"k": "partwhole", "whole": 7, "parts": [5, 2]}])],
    "ido": [CM(4, 6, 24), ID(9), DS(7, 6, 5)],
    "wedo": [CM(3, 8, 24), ID(12), DS(8, 4, 5),
             S(["Build 6 rows of 9 and turn it: 9 rows of 6.", "Nothing was split, nothing × 1."], ["Draw both arrays.", "Match each to a property card."], "“Same factors, switched: commutative.”",
               "Keep the 3 property cards with their pictures on the desk.", AR(6, 9))],
    "youdo": [CM(2, 5, 10), ID(65), CM(4, 9, 36), BR(3, 5, 2), DS(6, 6, 5), BR(3, 4, 5),
              S(["Put 9 counters in 1 row.", "× 1: nothing changes."], ["Draw 1 row of 9.", "Match it to the identity card."], "“× 1 keeps the number: identity.”",
                "Compare with a commutative picture.", AR(9, 1)),
              DS(7, 8, 5), DS(9, 6, 5)],
    "exit": [DS(7, 4, 5), BR(4, 7, 5)],
}

_NOTES = {
    "prereq": [
        dict(intro="We recall a fact.", point="6 × 4 is 6 groups of 4: 24.",
             steps=["Count in 4s 6 times.", "4, 8, 12, 16, 20, 24."],
             ell="Frame: “6 × 4 = ___.”", tier2="Multiplication chart: column 4, down to row 6.",
             watch="Writing 10 (adding). Response: “× means groups of.”", tools=[{"k": "multchart", "col": 4, "hit": [6, 4]}],
             stuck="Gate: if facts are slow, keep the multiplication chart out all lesson."),
        dict(intro="We read an array.", point="3 rows of 5 is 3 equal groups of 5, so 3 × 5 = 15.",
             steps=["Count the rows: 3.", "Count one row: 5.", "3 × 5 = 15."],
             ell="Sweep across for “row”. Frame: “___ rows of ___.”", tier2="Build it with counters.",
             watch="Writing 8 (3 + 5). Response: “3 rows of 5: 5 + 5 + 5.”", tools=AR(3, 5)),
        dict(intro="We split 7.", point="7 = 5 + 2. We split 7 rows into 5 rows and 2 rows later.",
             steps=["Start at 5.", "Count on to 7: 2."],
             ell="Frame: “7 is 5 and ___.”", tier2="7 counters: move 5 to one side.",
             watch="Writing 12. Response: “The parts make 7.”", tools=[{"k": "partwhole", "whole": 7, "parts": [5, "?"]}]),
    ],
    "ido": [
        dict(intro="We turn the array.", point="Commutative: turning the array does not add or take away counters, so 4 × 6 = 6 × 4 = 24.",
             steps=["4 rows of 6: 24.", "Turn it: 6 rows of 4.", "Still 24 counters."],
             say="“Did we add or take away any counters?”", student="“4 × 6 = 24, so 6 × 4 = 24.”",
             ell="Turn a paper array as you say “switch”. Frame: “I know ___, so ___.”", tier2="Build 4 rows of 6 on a mat; turn the mat.",
             watch="Thinking 6 × 4 is a new fact to count. Response: “Same counters, turned.”", tools=AR(4, 6)),
        dict(intro="We multiply by 1.", point="Identity: 1 row of 9 is 9, and 9 rows of 1 is 9. One group keeps the number.",
             steps=["1 row of 9 is 9.", "9 rows of 1 is 9.", "× 1 keeps the number."],
             say="“How many in 1 row?”", student="“9 × 1 = 9. The number stays the same.”",
             ell="Frame: “___ × 1 = ___.”", tier2="9 counters in one row.",
             watch="Writing 10 (9 + 1). Response: “1 group of 9, not 9 and 1 more.”", tools=AR(1, 9)),
        dict(intro="We split an array.", point="Distributive: the red line splits 7 rows into 5 rows and 2 rows. No counters are lost, so 7 × 6 = (5 × 6) + (2 × 6) = 30 + 12 = 42.",
             steps=["Split at the red line: 5 rows and 2 rows.", "5 × 6 = 30.", "2 × 6 = 12.", "Add: 30 + 12 = 42."],
             say="“Which part do you know? Which part is left?”", student="“5 × 6 is 30. 2 × 6 is 12. 7 × 6 is 42.”",
             ell="Frame: “5 rows of ___ and 2 rows of ___.”", tier2="Lay a ruler on the counters at the red line.",
             watch="Writing 30 + 2 (adding the rows, not the products). Response: “Multiply each part first.”", tools=AR(7, 6, 5)),
    ],
    "wedo": [
        dict(intro="We use a fact we know.", point="Commutative: 3 rows of 8 turned is 8 rows of 3. Same counters, so 8 × 3 = 24.",
             steps=["3 × 8 = 24.", "Switch the factors.", "8 × 3 = 24."],
             ell="Frame: “I know 3 × 8 = 24, so 8 × 3 = ___.”", tier2="Build 3 rows of 8; turn it.",
             watch="Counting in 3s from 0 again. Response: “You already know it. Switch.”", tools=AR(3, 8)),
        dict(intro="We find the missing factor.", point="Identity: 12 groups of 1 is 12, so the missing factor is 12.",
             steps=["× 1 keeps the number.", "The product is 12.", "Write 12."],
             ell="Frame: “___ × 1 = ___.”", tier2="12 counters in 12 rows of 1.",
             watch="Writing 11 or 1. Response: “Which number times 1 gives 12?”", tools=AR(12, 1)),
        dict(intro="We split 8 rows of 4.", point="8 rows are 5 rows and 3 rows, so 8 × 4 = (5 × 4) + (3 × 4) = 20 + 12 = 32.",
             steps=["5 × 4 = 20.", "3 × 4 = 12.", "20 + 12 = 32."],
             ell="Partners: A says the top part, B the bottom part.", tier2="Cover the bottom part; then the top part.",
             watch="Forgetting to add. Response: “Put the two parts back together.”", tools=AR(8, 4, 5)),
        dict(intro="We name the property.", point="The same factors in a new order give the same product: commutative.",
             steps=["Look at both sides.", "Same factors, switched.", "Circle commutative."],
             ell="Point to the word and its picture on the Learn slide.", tier2="Forced choice: commutative or identity?",
             watch="Circling distributive. Response: “Was anything split?”", tools=AR(6, 9)),
    ],
    "youdo": [
        dict(intro="Find both products.", point="The second array is the first one turned. Same counters, so 2 × 5 = 5 × 2 = 10.",
             steps=["Count 2 rows of 5.", "Count 5 rows of 2.", "Compare."],
             tell="“Same counters, turned.”", ell="Frame: “2 × 5 = ___. 5 × 2 = ___.”",
             tier2="Counters on a mat.", watch="Different answers. Response: “Count again: same counters.”", tools=AR(2, 5)),
        dict(intro="Multiply by 1.", point="Identity: 65 × 1 is 65 groups of 1, so it is 65. We do not need to count.",
             steps=["× 1 keeps the number.", "Write 65."],
             tell="“65 groups of 1 is 65.”", ell="Frame: “65 × 1 = ___.”",
             tier2="Show 6 × 1 with 6 counters first, then 65 × 1.", watch="Writing 66. Response: “× 1, not + 1.”", tools=[{"k": "equalgroups", "groups": 1, "each": 65, "total": 65}]),
        dict(intro="Use 4 × 9 = 36.", point="Commutative: 9 × 4 has the same factors as 4 × 9, so the product is the same: 36.",
             steps=["Read 4 × 9 = 36.", "Switch the factors.", "Write 36."],
             tell="“Same factors, same product.”", ell="Frame: “I know 4 × 9 = 36, so 9 × 4 = ___.”",
             tier2="Multiplication chart: column 4, row 9.", watch="Counting in 9s and making a mistake. Response: “Use the fact you have.”", tools=AR(4, 9)),
        dict(intro="Split 6 rows of 6.", point="6 rows are 5 rows and 1 row, so 6 × 6 = (5 × 6) + (1 × 6) = 30 + 6 = 36.",
             steps=["Top part: 5 × 6.", "Bottom part: 1 × 6.", "Add."],
             tell="“Multiply each part, then add.”", ell="Frame: “5 rows of 6 and 1 row of 6.”",
             tier2="Cover one part at a time.", watch="Writing 30 + 1. Response: “1 row of 6 is 6.”", tools=AR(6, 6, 5)),
        dict(intro="Use 3 × (4 + 5) = 27. Do not multiply.", point="Distributive: 3 × (4 + 5) splits 9 into 4 and 5. (3 × 4) + (3 × 5) is the same 3 rows, split. So it is 27 too.",
             steps=["Read 3 × (4 + 5) = 27.", "See the same 3, 4 and 5.", "Same array, split: write 27."],
             tell="“Same numbers, split into 2 parts. The total stays the same.”", ell="Frame: “It is the same as ___, so it is ___.”",
             tier2="Draw 3 rows of 9 dots. Draw a line after 4 dots in each row.", watch="Working it out and making a mistake. Response: “Look: it is the same array. Use 27.”",
             tools=[{"k": "array", "rows": 3, "cols": 9, "split": 4}]),
        dict(intro="Name the property.", point="1 group of 9 is 9, so × 1 keeps the number: identity.",
             steps=["Look for × 1.", "The number stayed 9.", "Circle identity."],
             tell="“Which property has × 1?”", ell="Point to the word and its picture.",
             tier2="Forced choice: identity or commutative?", watch="Circling commutative. Response: “Were factors switched?”", tools=AR(9, 1)),
        dict(intro="Use two facts to find 7 × 8.", point="7 rows of 8 is 5 rows and 2 more rows, so 7 × 8 = (5 × 8) + (2 × 8) = 40 + 16 = 56.",
             steps=["5 × 8 = 40.", "2 × 8 = 16.", "5 + 2 = 7, so add: 40 + 16 = 56."],
             tell="“5 rows and 2 rows make 7 rows.”", ell="Frame: “7 × 8 = ___ + ___ = ___.”",
             tier2="Draw 7 rows of 8 dots and a line after row 5.", watch="Writing 40 × 16 or 15. Response: “Add the two products.”",
             tools=AR(7, 8, 5), reveals="Uses the distributive property with no picture."),
        dict(intro="Split 9 rows of 6.", point="9 rows are 5 rows and 4 rows, so 9 × 6 = (5 × 6) + (4 × 6) = 30 + 24 = 54.",
             steps=["5 × 6 = 30.", "4 × 6 = 24.", "Add: 30 + 24."],
             tell="“Multiply each part, then add.”", ell="Frame: “5 rows of 6 and 4 rows of 6.”",
             tier2="Cover one part at a time.", watch="Writing 50 (adding 30 + 20). Response: “4 × 6 is 24. Check on the chart.”",
             tools=AR(9, 6, 5), reveals="Splits a bigger fact into known facts."),
    ],
    "exit": [
        dict(intro="Split 7 rows of 4.", point="The 7 rows are 5 rows and 2 rows, so 7 × 4 = (5 × 4) + (2 × 4) = 20 + 8 = 28.",
             steps=["5 × 4 = 20.", "2 × 4 = 8.", "Add: 28."],
             ell="Read aloud. Frame: “5 rows of 4 and 2 rows of 4.”", tier2="Allow counters.",
             watch="Not adding. Response: “Put the parts together.”", reveals="Uses the distributive property.", tools=AR(7, 4, 5)),
        dict(intro="Use 5 × 7 = 35.", point="Commutative: 7 × 5 is 5 rows of 7 turned, the same counters, so it is 35.",
             ell="Frame: “I know 5 × 7 = 35, so 7 × 5 = ___.”", tier2="Allow the multiplication chart.",
             watch="Counting in 5s and making a mistake. Response: “Switch the factors.”", reveals="Uses the commutative property.", tools=AR(5, 7)),
    ],
}
for _sec, _ss in SUP.items():
    if _sec in ("youdo", "exit"): continue
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)

# ---------- CCSS test gap (G3 OA test Q7): distributive property written with parentheses, no calculating (branch tgaps) ----------
from defs._tgaps import exit_swap
L["youdo"].insert(3, dict(stars=2, wide=True, prompt="3 × (5 + 2) = 21. Do not work it out. Complete.",
    work=f'<p class="big">(3 × 5) + (3 × 2) = {SBOX}</p>', a="21 (the same: 3 rows of 7 split into 5 and 2)", calc=False,
    guide=_gd(intro="In this problem the parentheses show a split array: 3 rows of (5 + 2).",
        point="★★ Distributive property: 3 × (5 + 2) is 3 rows of 7. Splitting each row into 5 and 2 gives (3 × 5) + (3 × 2). "
              "The dots do not change, only how we group them, so the answer is the same: 21.",
        steps=["Read the parentheses first: 5 + 2 is one group of 7.", "3 × (5 + 2) means 3 rows of 7.",
               "(3 × 5) + (3 × 2) is the same array, split into 5 and 2.", "Same array, same answer: write 21."],
        tools=[{"k": "grid", "rows": 3, "cols": 7, "split": 5}, {"k": "counters", "n": 21}],
        tell="“Same rows, same dots. The answer does not change.”",
        ell="Teach “parentheses”: do this part together. Frame: “3 × (5 + 2) is the same as (3 × 5) + (3 × 2).”",
        tier2="Draw a 3 by 7 array. Draw a line after 5 columns. Point to each part as you read the parentheses.",
        watch="Working it out (15 + 6) and making an error. Response: “Look at the first line. It is the same array. What is the answer?”")))
exit_swap(L, dict(wide=True, prompt="4 × (7 + 5) = 48. Do not work it out. Complete.",
    work=f'<p class="big">(4 × 7) + (4 × 5) = {SBOX}</p>', a="48", calc=False,
    guide=_gd(intro="In this problem we use the distributive property without working it out.",
        steps=["4 × (7 + 5) is 4 rows of 12.", "(4 × 7) + (4 × 5) splits the 12 into 7 and 5.", "Same array, same answer: 48."],
        tools=[{"k": "grid", "rows": 4, "cols": 12, "split": 7}],
        point="Splitting a factor does not change the product.",
        reveals="48. Students who calculate (28 + 20) are correct but do not yet trust the property.",
        ell="Read the parentheses aloud: “4 times 7 plus 5.”", tier2="Read aloud; give a 4 by 12 grid to split.",
        watch="Writing a different number. Note it for tomorrow.")), steps=["Read the fact: 5 × 7 = 35.", "Switch the factors: 7 × 5.", "Same array turned, same product: 35."])

# support cards for You Do and exit after the test-gap insert / exit swap (order: final You Do, final exit)
_yd_sup = SUP["youdo"]
_order = [_yd_sup[0], _yd_sup[1], _yd_sup[2], _yd_sup[3], _yd_sup[4], _yd_sup[5], _yd_sup[6],
          CM(5, 7, 35), _yd_sup[7], _yd_sup[8]]
assert len(_order) == len(L["youdo"]), len(L["youdo"])
for _p, _s in zip(L["youdo"], _order):
    _p["guide"] = _p["guide"] + _gd(support=_s)
for _p, _s in zip(L["exit"], SUP["exit"]):
    _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we round to the nearest 10.", steps=["74 is between 70 and 80.", "The ones digit is 4: less than 5.", "Round down: 70."],
        point="74 is closer to 70 than to 80, so it rounds to 70.", ell="Frame: “74 rounds to ___.”", tier2="Give a number line from 70 to 80.",
        watch="Writing 80. Response: “Is 74 closer to 70 or 80?”", tools=[{"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}],
        support=S(["Walk on a floor number line from 70 to 80.", "Stand on 74. Count steps to each end."], ["Draw a number line 70 to 80. Mark 74.", "Draw the shorter jump."],
                  "“The closer ten is 70.”", "Try 76 next: it rounds to 80.", [{"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}])),
    _gd(intro="In this box we divide.", steps=["Read 24 ÷ 3.", "Think: 3 × what is 24?", "3 × 8 = 24.", "Write 8."], point="Division undoes ×: 3 × 8 = 24, so 24 ÷ 3 = 8.",
        ell="Frame: “24 ÷ 3 = ___.”", tier2="Give 24 counters and 3 cups.", watch="Writing 21 (24 − 3). Response: “Share 24 into 3 equal groups.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8}, {"k": "multchart", "col": 3, "hit": [8, 3]}],
        support=S(["Share 24 counters into 3 cups, 1 at a time.", "Count 1 cup: 8."], ["Draw 3 circles. Share 24 dots."], "“24 shared into 3 equal groups is 8 each.”",
                  "Count in 3s to 24 on fingers.", [{"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8}])),
    _gd(intro="In this box we name the shaded fraction.", steps=["Count all the equal parts: 4.", "Count the shaded parts: 1.", "Write 1 over 4."],
        point="1 of 4 equal parts is shaded: 1 fourth.", ell="Frame: “1 out of 4 parts is shaded.”", tier2="Give a fraction bar of 4 parts.",
        watch="Writing 1 over 3 (shaded over not shaded). Response: “Count ALL the parts for the bottom.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 1}],
        support=S(["Fold a strip into 4 equal parts.", "Color 1."], ["Draw a bar of 4 parts. Shade 1."], "“All the parts below, the shaded part on top.”", "Count the parts with a finger.",
                  [{"k": "fractionbar", "den": 4, "shaded": 1}])),
    _gd(intro="In this box we subtract.", steps=["Ones: 2 − 7? Exchange 1 ten for 10 ones.", "12 − 7 = 5.", "4 tens − 2 tens = 2 tens.", "3 hundreds: 325."],
        point="There are not enough ones, so we exchange 1 ten for 10 ones.", ell="Frame: “352 − 27 = ___.”", tier2="Give base 10 to make 352.",
        watch="Writing 335 (7 − 2 in the ones). Response: “Top number first: 2 − 7. Exchange a ten.”",
        tools=[{"k": "column", "op": "-", "a": 352, "b": 27}, {"k": "numberline", "from": 320, "to": 355, "step": 5, "jumps": [[352, 332, "−20"], [332, 325, "−7"]]}],
        support=S(["Make 352 with base 10.", "Exchange 1 ten for 10 ones.", "Take away 2 tens and 7 ones.", "Count: 325."], ["Jump back 20 from 352 to 332.", "Jump back 7 to 325."],
                  "“We need 7 ones but have 2, so we exchange a ten.”", "Do 352 − 20 first.", [{"k": "column", "op": "-", "a": 352, "b": 27}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}, {"k": "zoomline", "n": 74, "from": 70, "to": 80, "showHalf": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": 74}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 3, "each": "?", "answer": 8}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "sharemat", "total": 24, "groups": 3, "mode": "share", "answer": 8}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 1}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4", "show": "?"}]}],
        [{"k": "base10", "a": 352, "b": 27, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 352, "b": 27}, {"k": "numberline", "from": 320, "to": 355, "step": 5, "jumps": [[352, 332, "−20"], [332, 325, "−7"]]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 4, "cols": 6}, {"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}, {"k": "multchart", "col": 4, "hit": [6, 4]}],
        [{"k": "array", "rows": 5, "cols": 3}, {"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "partwhole", "whole": 7, "parts": [5, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [5, "?"]}],
    ],
    "ido": [
        [{"k": "array", "rows": 6, "cols": 4}, {"k": "equalgroups", "groups": 6, "each": 4, "total": "?", "answer": 24}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "array", "rows": 9, "cols": 1}, {"k": "equalgroups", "groups": 9, "each": 1, "total": "?", "answer": 9}, {"k": "multchart", "col": 9, "hit": [1, 9]}],
        [{"k": "array", "rows": 6, "cols": 7, "split": 5}, {"k": "areamodel", "a": 6, "b": 7, "units": True, "split": [[6], [5, 2]]}, {"k": "multchart", "col": 6, "hit": [7, 6]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 8, "cols": 3}, {"k": "equalgroups", "groups": 8, "each": 3, "total": "?", "answer": 24}, {"k": "multchart", "col": 8, "hit": [3, 8]}],
        [{"k": "array", "rows": 1, "cols": 12}, {"k": "equalgroups", "groups": 1, "each": 12, "total": "?", "answer": 12}, {"k": "multchart", "col": 1, "hit": [12, 1]}],
        [{"k": "array", "rows": 4, "cols": 8, "split": 5}, {"k": "areamodel", "a": 4, "b": 8, "units": True, "split": [[4], [5, 3]]}, {"k": "multchart", "col": 4, "hit": [8, 4]}],
        [{"k": "array", "rows": 9, "cols": 6}, {"k": "equalgroups", "groups": 9, "each": 6, "total": "?", "answer": 54}, {"k": "multchart", "col": 9, "hit": [6, 9]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 5, "cols": 2}, {"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10}, {"k": "multchart", "col": 5, "hit": [2, 5]}],
        [{"k": "equalgroups", "groups": 1, "each": 65, "total": 65}, {"k": "barmodel", "mode": "group", "total": 65, "groups": 1, "each": 65}],
        [{"k": "array", "rows": 9, "cols": 4}, {"k": "equalgroups", "groups": 9, "each": 4, "total": "?", "answer": 36}, {"k": "multchart", "col": 9, "hit": [4, 9]}],
        [{"k": "array", "rows": 3, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [3]}, {"k": "multchart", "col": 7, "hit": [3, 7]}],
        [{"k": "array", "rows": 6, "cols": 6, "split": 5}, {"k": "areamodel", "a": 6, "b": 6, "units": True, "split": [[6], [5, 1]]}, {"k": "multchart", "col": 6, "hit": [6, 6]}],
        [{"k": "array", "rows": 3, "cols": 9, "split": 4}, {"k": "areamodel", "a": 3, "b": 9, "units": True, "split": [[3], [4, 5]]}, {"k": "multchart", "col": 9, "hit": [3, 9]}],
        [{"k": "array", "rows": 1, "cols": 9}, {"k": "equalgroups", "groups": 1, "each": 9, "total": "?", "answer": 9}, {"k": "multchart", "col": 1, "hit": [9, 1]}],
        [{"k": "array", "rows": 7, "cols": 5}, {"k": "equalgroups", "groups": 7, "each": 5, "total": "?", "answer": 35}, {"k": "multchart", "col": 7, "hit": [5, 7]}],
        [{"k": "array", "rows": 8, "cols": 7, "split": 5}, {"k": "areamodel", "a": 8, "b": 7, "units": True, "split": [[8], [5, 2]]}, {"k": "multchart", "col": 8, "hit": [7, 8]}],
        [{"k": "array", "rows": 6, "cols": 9, "split": 5}, {"k": "areamodel", "a": 6, "b": 9, "units": True, "split": [[6], [5, 4]]}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 7, "split": 5}, {"k": "areamodel", "a": 4, "b": 7, "units": True, "split": [[4], [5, 2]]}, {"k": "multchart", "col": 4, "hit": [7, 4]}],
        [{"k": "array", "rows": 4, "cols": 12, "split": 7, "showTotal": True}, {"k": "countingstick", "step": 12, "ask": [4]}, {"k": "multchart", "col": 12, "hit": [4, 12]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "marks": [74]}),
        ({"k": "sharemat", "total": 24, "groups": 3, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 3, "each": "?", "total": 24, "answer": 8}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "column", "op": "-", "a": 352, "b": 27}, {"k": "base10", "a": 352, "b": 27, "op": "-", "cols": ["H", "T", "O"]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}, {"k": "array", "rows": 4, "cols": 6}),
        ({"k": "array", "rows": 5, "cols": 3}, {"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}),
        ({"k": "partwhole", "whole": 7, "parts": [5, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": [5, "?"]}),
    ],
    "ido": [
        ({"k": "array", "rows": 6, "cols": 4}, {"k": "array", "rows": 6, "cols": 4}),
        ({"k": "array", "rows": 1, "cols": 9}, {"k": "array", "rows": 9, "cols": 1}),
        ({"k": "array", "rows": 6, "cols": 7, "split": 5}, {"k": "array", "rows": 6, "cols": 7, "split": 5}),
    ],
    "wedo": [
        ({"k": "array", "rows": 8, "cols": 3}, {"k": "array", "rows": 8, "cols": 3}),
        ({"k": "array", "rows": 1, "cols": 12}, {"k": "array", "rows": 1, "cols": 12}),
        ({"k": "array", "rows": 4, "cols": 8, "split": 5}, {"k": "array", "rows": 4, "cols": 8, "split": 5}),
        ({"k": "array", "rows": 9, "cols": 6}, {"k": "array", "rows": 9, "cols": 6}),
    ],
    "youdo": [
        ({"k": "array", "rows": 5, "cols": 2}, {"k": "array", "rows": 5, "cols": 2}),
        ({"k": "equalgroups", "groups": 1, "each": 65, "total": 65}, {"k": "barmodel", "mode": "group", "total": 65, "groups": 1, "each": 65}),
        ({"k": "array", "rows": 9, "cols": 4}, {"k": "array", "rows": 9, "cols": 4}),
        ({"k": "array", "rows": 3, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 6, "split": 5}, {"k": "array", "rows": 6, "cols": 6, "split": 5}),
        ({"k": "array", "rows": 3, "cols": 9, "split": 4}, {"k": "array", "rows": 3, "cols": 9, "split": 4}),
        ({"k": "array", "rows": 1, "cols": 9}, {"k": "equalgroups", "groups": 1, "each": 9, "total": "?", "answer": 9}),
        ({"k": "array", "rows": 7, "cols": 5}, {"k": "array", "rows": 7, "cols": 5}),
        ({"k": "array", "rows": 8, "cols": 7, "split": 5}, {"k": "array", "rows": 8, "cols": 7, "split": 5}),
        ({"k": "array", "rows": 6, "cols": 9, "split": 5}, {"k": "array", "rows": 6, "cols": 9, "split": 5}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 7, "split": 5}, {"k": "array", "rows": 4, "cols": 7, "split": 5}),
        ({"k": "array", "rows": 4, "cols": 12, "split": 7, "showTotal": True}, {"k": "array", "rows": 4, "cols": 12, "split": 7, "showTotal": True}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('wedo', 2), ('youdo', 9)], 46, 150)
