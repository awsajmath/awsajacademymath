"""G3 · Patterns on the multiplication table. Custom CCSS lesson #23 · 3.OA.D.9 (with 3.OA.C.7).
No White Rose step exists. Sources: the CCSS standard 3.OA.D.9 (identify arithmetic patterns, including patterns in the
multiplication table, and explain them using properties of operations) and 3.OA.C.7 (fluently multiply within 100);
their Essential Elements EE.3.OA.8 (identify arithmetic patterns) and EE.3.OA.6 for the SPED access notes; our own
problems. Pictures: a multiplication chart drawn with svg (read down the columns: column 3, row 4 is 3 × 4), parts of it
shaded, ringed or left blank."""
from lessons import SBOX, BOX, choices, _gd, coins_svg
from defs._cc_b3 import mchart, C1, C2, C3, C5
from defs._g2_mult import groups
from defs._w07_g3 import rparts

R10 = range(1, 11)
col_shade = lambda c, rows=R10, f=C5: {(r, c): f for r in rows}
ODD = {(r, c): C2 for r in range(1, 5) for c in range(1, 9) if (r * c) % 2}
EO = lambda t: f'<p class="frame">{t}</p>' + choices(["even", "odd"])

L = dict(
    id="G3_Patterns_on_the_multiplication_table", warm_h=30, check_h=48,
    tools=["multchart", "hundred", "array", "counters"],
    grade="Grade 3",
    title="Patterns on the multiplication table",
    ican="I can find and explain patterns on the multiplication chart.",
    ccss="3.OA.D.9, 3.OA.C.7",
    wrm="Custom CCSS lesson · #23",
    student_intro="In this lesson we will find patterns on the multiplication chart and explain them.",
    warm4=[
        dict(q=f'<p class="big">7 × 0 = {SBOX}</p>', a="0", slide="7 × 0 = ___", strand="Multiplication", when="last week", calc=True),
        dict(q=f'Count the dots. 3 groups of 6.{groups(3, 6)}<p class="big">{SBOX}</p>', a="18", slide="3 groups of 6. How many dots?",
             strand="Multiplication", when="last month"),
        dict(q=f'Write the fraction that is shaded.{rparts([0.25, 0.5, 0.75], w=220, h=64, shade={0})}<p class="big">{SBOX}</p>', a="1/4",
             slide="Write the fraction that is shaded.", strand="Fractions", when="earlier grade"),
        dict(q=f'<p class="big">46 + 37 = {SBOX}</p>', a="83", slide="46 + 37 = ___", strand="Add and subtract", when="fluency", calc=True),
    ],
    warm_domains=["Multiplication", "Fractions"],
    prereq=[
        dict(q=f'Find 4 more than 12.<p class="big">{SBOX}</p>', a="16", slide="Find 4 more than 12."),
        dict(q=f'Circle even or odd.<p class="big">14</p>{choices(["even", "odd"])}', a="even", slide="Is 14 even or odd?"),
        dict(q=f'<p class="big">3 × 5 = {SBOX}</p>', a="15", slide="3 × 5 = ___"),
    ],
    intro=dict(
        vocab=[("pattern", "a change that happens the same way every time"), ("even number", "ends in 0, 2, 4, 6 or 8"),
               ("odd number", "ends in 1, 3, 5, 7 or 9")],
        svg=mchart(rows=range(1, 5), cols=range(1, 9), cell=44, shade=col_shade(5, range(1, 5))),
        rule="Read down a column: the numbers go up by the same amount each time. Odd × odd = odd. If one factor is even, the product is even.",
        stem="Down the ___ column, the numbers go up by ___ each time.",
    ),
    ido=[
        dict(prompt="Look down the 5 column. Find the pattern.", svg=mchart(rows=range(1, 5), cols=range(1, 9), shade=col_shade(5, range(1, 5)), cell=44),
             work=f'<p class="frame">The numbers go up by {BOX}. They end in {BOX} or {BOX}.</p>',
             a="They go up by 5. They end in 5 or 0.",
             notes="DO: Run a finger down the 5 column: 5, 10, 15, 20. SAY: 'Down the 5 column, the numbers go up by 5 each time.' ASK: 'What digit is at the end?' (5, 0, 5, 0.)"),
        dict(prompt="Compare the 2 column and the 4 column.", svg=mchart(rows=range(1, 5), cols=range(1, 9), cell=44, shade={**col_shade(2, range(1, 5), C1), **col_shade(4, range(1, 5), C3)}),
             work=f'<p class="frame">2 × 3 = 6. 4 × 3 = {BOX}. That is double.</p>',
             a="4 × 3 = 12. Each number in the 4 column is double the number in the 2 column.",
             notes="Point to 2 × 3 = 6, then across to 4 × 3 = 12. SAY: '6 doubled is 12.' Check 2 more rows. SAY: 'The 4 column is double the 2 column, because 4 is double 2.'"),
        dict(prompt="The odd products are orange. Find the pattern.", svg=mchart(rows=range(1, 5), cols=range(1, 9), cell=44, shade=ODD),
             work=f'<p class="frame">odd × odd = {BOX}</p><p class="frame">even × odd = {BOX}</p>', a="odd × odd = odd. even × odd = even.",
             notes="ASK: 'Which columns have orange?' (1, 3, 5, 7: odd.) 'Which rows?' (odd.) SAY: 'Odd × odd = odd. If one factor is even, the product is even.'"),
    ],
    wedo=[
        dict(prompt="Write the missing numbers in the 3 column.", svg=mchart(rows=range(5, 9), cols=range(1, 7), cell=44, blanks={(6, 3), (7, 3), (8, 3)}, shade=col_shade(3, range(5, 9), "#fff6c9")),
             a="18, 21, 24",
             notes="Partners count on in 3s from 15: 18, 21, 24. Check: 3 × 8 = 24. SAY: 'Down the 3 column, the numbers go up by 3.'"),
        dict(prompt="Circle even or odd.", svg=None, work=f'<p class="big">6 × 7</p>' + EO(f'6 is {BOX}, so the product is'),
             a="even (6 is even, so 6 × 7 = 42 is even)",
             notes="ASK: 'Is 6 even or odd?' (even.) SAY: 'One factor is even, so the product is even.' Check: 6 × 7 = 42, it ends in 2."),
        dict(prompt="Circle every 12 on the chart.", svg=mchart(rows=range(1, 5), cols=range(1, 9), cell=58),
             work=f'<p class="frame">I found {BOX} twelves.</p>', a="3: 6 × 2, 4 × 3, 3 × 4",
             notes="Partners hunt for 12. ASK: 'Where is 3 × 4? Where is 4 × 3?' SAY: '3 × 4 = 4 × 3. Turned-around facts have the same product.'"),
        dict(prompt="Khawla says, “The 10 column is double the 5 column.” Circle Yes or No.", svg=mchart(rows=range(1, 5), cols=range(1, 11), cell=44, shade={**col_shade(5, range(1, 5), C1), **col_shade(10, range(1, 5), C3)}),
             work=choices(["Yes", "No"]) + f'<p class="frame">5 × 4 = 20. 10 × 4 = {BOX}.</p>', a="Yes. 5 × 4 = 20, 10 × 4 = 40: double.",
             notes="Check one row together: 5 × 4 = 20, 10 × 4 = 40. ASK: 'Is 40 double 20?' (Yes.) SAY: '10 is double 5, so the 10 column is double the 5 column.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the missing numbers in the 2 column.", svg=mchart(rows=range(1, 5), cols=range(1, 9), cell=44, blanks={(3, 2), (4, 2)}), a="6, 8"),
        dict(stars=1, prompt="Look at the 10 column. Write the last digit of every product.", svg=mchart(rows=range(1, 5), cols=range(1, 11), cell=44, shade=col_shade(10, range(1, 5))),
             work=f'<p class="frame">Every product ends in {BOX}.</p>', a="0"),
        dict(stars=1, prompt="Circle even or odd.", work=EO("3 × 7 is") + EO("4 × 7 is") + EO("2 × 9 is"), a="odd, even, even"),
        dict(stars=2, prompt="Write the missing numbers in the 9 column.", svg=mchart(rows=range(4, 8), cols=range(6, 11), cell=64, blanks={(5, 9), (6, 9), (7, 9)}, shade=col_shade(9, range(4, 8), "#fff6c9")),
             work=f'<p class="frame">The ones go {BOX} by 1.</p>', a="45, 54, 63. down"),
        dict(stars=2, prompt="Circle every 24 on the chart.", svg=mchart(rows=range(3, 7), cols=range(1, 9), cell=58),
             work=f'<p class="frame">I found {BOX} twenty-fours.</p>', a="3: 8 × 3, 6 × 4, 4 × 6"),
        dict(stars=2, prompt="Circle even or odd.", work=f'<p class="big">7 × 9</p><p class="frame">7 is {BOX}. 9 is {BOX}.</p>' + EO("So the product is"),
             a="odd, odd: so the product is odd (63)"),
        dict(stars=3, prompt="Amira says, “The 6 column is double the 3 column.” 1. Circle Yes or No. 2. Write 1 example.",
             svg=mchart(rows=range(1, 5), cols=range(1, 9), cell=44, shade={**col_shade(3, range(1, 5), C1), **col_shade(6, range(1, 5), C3)}),
             work=choices(["Yes", "No"]) + f'<p class="frame">3 × {BOX} = {BOX}</p><p class="frame">6 × {BOX} = {BOX}</p>', a="Yes. e.g. 3 × 4 = 12, 6 × 4 = 24: double."),
        dict(stars=3, prompt="A product in the 5 column is even. Write the digit it ends in.", svg=mchart(rows=range(1, 5), cols=range(1, 9), cell=44, shade=col_shade(5, range(1, 5))),
             work=f'<p class="frame">It ends in {BOX}.</p>', a="0 (5 × an even number ends in 0: 10, 20, 30, 40)"),
    ],
    exit=[
        dict(prompt="Write the missing numbers in the 4 column.", svg=mchart(rows=range(2, 6), cols=range(2, 7), cell=44, blanks={(4, 4), (5, 4)}), work="", a="16, 20"),
        dict(prompt="Circle even or odd.", work=f'<p class="big">5 × 8</p>' + choices(["even", "odd"]), a="even (8 is even; 40)"),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.OA.D.9 / EE.3.OA.8, keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.OA.D.9"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The multiplication chart has patterns we can see and explain: “Down the ___ column, the numbers go up by ___ each time.”</p>
<div class="dnm"><b>Do not miss:</b> read the chart down the columns (3 × 4: column 3, down to row 4). Explain each pattern with a fact: “4 is double 2, so the 4 column is double the 2 column.”</div>
<h4>Key model</h4><p>The multiplication chart, one column shaded at a time.</p>
<h4>Avoid</h4><p>Long rule lists. One pattern at a time, always checked with a fact.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. Multiply by 0 (last week), equal groups (last month), fractions (earlier), add (fluency).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 more than 12: 16.</li><li>14 is even.</li><li>3 × 5 = 15.</li></ul>
<div class="dnm"><b>Gate:</b> if even and odd are not secure, sort number cards 1 to 20 into even and odd (ends in 0, 2, 4, 6, 8) before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>pattern</b> = a change that happens the same way every time</li><li><b>even number</b> = ends in 0, 2, 4, 6 or 8</li><li><b>odd number</b> = ends in 1, 3, 5, 7 or 9</li></ul>
<h4>Teacher words</h4><ul><li>“Run your finger down the column.”</li><li>“What do you notice? What is the same each time?”</li><li>“Prove it with one fact.”</li></ul>
<h4>Routine</h4><p>Shade it, say the pattern with the stem, prove it with one fact.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>The 5 column: up by 5, ends in 5 or 0.</li><li>The 4 column is double the 2 column.</li><li>Odd × odd = odd; an even factor makes an even product.</li></ol>
<h4>Watch for</h4><ul><li><b>Reading along a row:</b> “Columns go down. Finger on the top number, then down.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the pattern, partner B proves it with one fact.</p>
<h4>Watch for</h4><ul><li><b>Counting on by 1:</b> “Down the 3 column we count in 3s.”</li><li><b>Missing turned-around facts:</b> “3 × 4 and 4 × 3: both are 12.”</li></ul>
<h4>If stuck</h4><p>Use the 2, 5 and 10 columns only. Build each step with cubes.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. A multiplication chart and a hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: missing numbers in a column, even or odd. Leave the ★★★ problems until the column patterns are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The 4 column: 16, 20. Shows: counts down a column in equal steps.</li><li>5 × 8 is even. Shows: uses the even factor.</li></ul>
<h4>Show call</h4><p>“Is 9 × 3 even or odd? How do you know without working it out?” (Odd × odd = odd.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Down the ___ column, the numbers go up by ___ each time.” “The product is even because ___.”</p><h4>Support</h4><p>A multiplication chart 1 to 10, colored pencils, cubes.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. Give counters for box 2 and fraction strips for box 3.")
L["learn_guide"] = _gd(intro="In this lesson we will find patterns on the multiplication chart and explain them.",
                       point="Each step down a column adds 1 more group of that number, so the column grows by the same amount. Even or odd depends on the factors: equal pairs or 1 left over.",
                       ell="Pre-teach 3 words: pattern, even number, odd number. Point to the last digit for even and odd.",
                       student="“Down the ___ column, the numbers go up by ___ each time.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.OA.8 (identify arithmetic patterns): build the 5 column with cubes in towers of 5, 10, 15.")
MC = lambda **k: {"k": "multchart", **k}
for p, g in zip(L["prereq"], [
    _gd(intro="We find 4 more than 12.", steps=["Start at 12.", "Count on 4: 13, 14, 15, 16.", "Write 16."],
        tools=[{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 4, 8, 12, 16, 20, 24], "jumps": [[12, 16, "+4"]]}, MC(col=4)],
        point="4 more than 12: count on 4 from 12.", ell="Choral count with a clap on each 4.", tier2="Count on the hundred square in 4s.",
        watch="Writing 13, 14 (counting in 1s). Response: “We count in 4s: 12 and 4 more.”"),
    _gd(intro="We decide if 14 is even or odd.", steps=["Look at the last digit: 4.", "0, 2, 4, 6, 8 are even.", "Circle even."],
        tools=[{"k": "counters", "n": 14, "rows": 2}], point="Even numbers make equal pairs with none left, so they end in 0, 2, 4, 6 or 8.",
        ell="Forced choice: “even or odd?”", tier2="Pair 14 counters: no counter left alone, so even.",
        watch="Looking at the 1. Response: “Look at the ones digit only.”",
        stuck="Gate: if even and odd are not secure, sort cards 1 to 20 before the lesson."),
    _gd(intro="We multiply 3 by 5.", steps=["3 × 5 is 3 groups of 5.", "Count in 5s: 5, 10, 15."],
        tools=[MC(col=3, row=5, hit=[5, 3]), {"k": "array", "rows": 5, "cols": 3, "showTotal": True}],
        point="3 groups of 5.", ell="Frame: “3 times 5 is 15.”", tier2="Count in 5s on fingers.",
        watch="Writing 8 (added). Response: “× means groups of. 3 groups of 5.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="We look down the 5 column.", steps=["Put a finger on 5 at the top.", "Go down: 5, 10, 15, 20.", "Say: “Down the 5 column, the numbers go up by 5 each time.”", "Look at the last digit: 5 or 0."],
        tools=[MC(col=5), {"k": "hundred", "multiples": 5}], point="Each row down is 1 more group of 5, so the 5 column goes up by 5; 2 fives make a ten, so the ones digit goes 5, 0, 5, 0.",
        say="“What is the same each time?”", student="“The numbers go up by 5. They end in 5 or 0.”",
        ell="Point to each step as you say “+5”.", tier2="Towers of cubes: add 5 each time.",
        watch="Reading along the row. Response: “The 5 column goes down from the 5 at the top.”"),
    _gd(intro="We compare the 2 column and the 4 column.", steps=["Find 2 × 3 = 6.", "Go across to 4 × 3 = 12.", "6 doubled is 12.", "Check 2 more rows."],
        tools=[MC(col=4), MC(col=2), {"k": "array", "rows": 3, "cols": 4, "split": 2, "showTotal": True}],
        point="4 is 2 twos, so 4 groups of 3 is double 2 groups of 3.", say="“Is 12 double 6?”",
        student="“The 4 column is double the 2 column.”", ell="Frame: “___ is double ___.”",
        tier2="Build 2 × 3 with cubes, then build it again: 4 × 3.", watch="Adding 2 instead of doubling. Response: “6 + 6, not 6 + 2.”"),
    _gd(intro="We look at the odd products.", steps=["Look at the orange cells.", "Find their column: 1, 3, 5 or 7: odd.", "Find their row: odd too.", "Say: “Odd × odd = odd.”"],
        tools=[MC(), {"k": "counters", "n": 15, "rows": 3}], point="Odd groups of odd numbers always leave 1 over; any even factor makes equal pairs, so the product is even.",
        say="“Which columns have orange? Which rows?”", student="“Odd times odd is odd.”",
        ell="Gesture: thumbs up for even, thumbs down for odd.", tier2="Arrays of counters: 3 × 5 has one counter left when paired.",
        watch="Saying 2 × 3 is odd (3 is odd). Response: “One factor is even, so the product is even.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We fill the missing numbers in the 3 column.", steps=["Find the last number: 15.", "Add 3: 18.", "Keep adding 3: 21, 24.", "Check: 3 × 8 = 24."],
        tools=[MC(col=3), {"k": "numberline", "from": 15, "to": 30, "jumps": [[15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"]]}],
        point="Each row down adds 1 more group of 3, so count on in 3s.", student="“Down the 3 column, the numbers go up by 3.”",
        ell="Partners say each step: “15 and 3 more is 18.”", tier2="Count on in 3s on fingers from 15.",
        watch="Writing 16, 17. Response: “Count in 3s, not 1s.”"),
    _gd(intro="We decide if 6 × 7 is even or odd.", steps=["Is 6 even or odd? Even.", "One even factor: the product is even.", "Check: 6 × 7 = 42."],
        tools=[MC(col=6, row=7, hit=[7, 6]), {"k": "array", "rows": 7, "cols": 6, "showTotal": True}],
        point="6 is even: 6 groups of 7 make equal pairs, so the product is even.", student="“6 is even, so the product is even.”",
        ell="Frame: “___ is even, so the product is ___.”", tier2="Forced choice first: “even or odd?”",
        watch="Choosing odd because 7 is odd. Response: “Is one factor even?”"),
    _gd(intro="We find every 12 on the chart.", steps=["Look down each column for 12.", "Circle it.", "Say the fact: 6 × 2, 4 × 3, 3 × 4.", "See: 4 × 3 and 3 × 4 are turned around."],
        tools=[MC(hit=[4, 3]), {"k": "array", "rows": 4, "cols": 3, "showTotal": True}],
        point="3 rows of 4 and 4 rows of 3 are the same array turned around, so 3 × 4 = 4 × 3.", student="“3 × 4 and 4 × 3 are both 12.”",
        ell="Frame: “I found 12 at ___ × ___.”", tier2="Cover the chart with a ruler; slide down one column at a time.",
        watch="Stopping after 1. Response: “Is there a 12 in the 4 column? The 6 column?”"),
    _gd(intro="Khawla says the 10 column is double the 5 column.", steps=["Find 5 × 4 = 20.", "Find 10 × 4 = 40.", "40 is double 20.", "Circle Yes."],
        tools=[MC(col=10), MC(col=5)], point="10 is 2 fives, so 10 groups is double 5 groups.", student="“Yes. 40 is double 20.”",
        ell="Thumbs up or down, then the frame.", tier2="Check one row only.",
        watch="Saying no because the numbers look different. Response: “Is 40 two 20s?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="We fill the 2 column.", steps=["Find 4 in the 2 column.", "Count on in 2s: 6, 8."],
        tools=[MC(col=2), {"k": "hundred", "multiples": 2}], point="Each row down adds 1 more group of 2: count on in 2s.",
        tell="“Count in 2s, not 1s.”", ell="Frame: “4 and 2 more is ___.”", tier2="Count on fingers in 2s.",
        watch="Writing 7, 8. Response: “Down the 2 column we add 2.”"),
    _gd(intro="We look at the 10 column.", steps=["Run a finger down the 10 column.", "Look at the last digit.", "Write 0."],
        tools=[MC(col=10), {"k": "hundred", "multiples": 10}], point="10 groups of a number make whole tens, so every product ends in 0.",
        tell="“Look at the ones digit only.”", ell="Frame: “Every product ends in ___.”", tier2="Point to each 0.",
        watch="Writing 10. Response: “The last digit only.”"),
    _gd(intro="We decide even or odd for 3 facts.", steps=["Look at both factors.", "Both odd: the product is odd.", "One even: the product is even."],
        tools=[MC(), {"k": "counters", "n": 15, "rows": 3}], point="Look at the factors: an even factor makes equal pairs, so an even product.",
        tell="“Is one factor even? Then the product is even.”", ell="Forced choice: “even or odd?”",
        tier2="Work it out on the chart, then look at the last digit.", watch="Choosing odd for 4 × 7. Response: “4 is even.”"),
    _gd(intro="We fill the 9 column.", steps=["Count on 9 from 36: 45.", "Keep adding 9: 54, 63.", "Look: tens go up 1, ones go down 1."],
        tools=[MC(col=9), {"k": "hundred", "multiples": 9}], point="★★ Each step adds 9 = 10 − 1, so the tens go up 1 and the ones go down 1.",
        tell="“Add 10, then take away 1.”", ell="Frame: “The ones digit goes ___ by 1.”",
        tier2="Use fingers for the 9s (fold down one finger).", watch="Writing 46 (added 10). Response: “Add 9: 10 then back 1.”"),
    _gd(intro="We find every 24 on the chart.", steps=["Look down each column for 24.", "Circle each one.", "Say the facts: 8 × 3, 6 × 4, 4 × 6."],
        tools=[MC(hit=[3, 8], upTo=10), {"k": "array", "rows": 6, "cols": 4, "showTotal": True}], point="★★ Turned-around facts are the same array, so 24 shows up in pairs.",
        tell="“Find one 24, then look for its turned-around fact.”", ell="Frame: “I found 24 at ___ × ___.”",
        tier2="Slide a ruler down one column at a time.", watch="Missing 4 × 6. Response: “6 × 4 has a turned-around partner.”"),
    _gd(intro="We decide if 7 × 9 is even or odd.", steps=["7 is odd.", "9 is odd.", "Odd × odd = odd: circle odd."],
        tools=[MC(col=7, row=9, hit=[9, 7])], point="★★ 7 groups of an odd number: each odd group leaves 1 over, and 7 leftovers do not pair up.", tell="“Check both factors.”",
        ell="Frame: “7 is ___. 9 is ___.”", tier2="Check on the chart: 63 ends in 3.",
        watch="Choosing even. Response: “Is either factor even?”"),
    _gd(intro="Amira says the 6 column is double the 3 column.", steps=["Pick a row: 4.", "3 × 4 = 12.", "6 × 4 = 24.", "24 is double 12: circle Yes."],
        tools=[MC(col=6), MC(col=3)], point="★★★ 6 is 2 threes, so 6 groups is double 3 groups.", student="“Yes. 3 × 4 = 12 and 6 × 4 = 24.”",
        tell="“Use one row as your example.”", ell="Frame: “___ is double ___.”", tier2="Build 3 × 4 with cubes, then double it.",
        watch="Writing an example from different rows. Response: “Use the same row in both columns.”", reveals="Explains a pattern with a fact."),
    _gd(intro="We find the last digit of an even product in the 5 column.", steps=["List the 5 column: 5, 10, 15, 20.", "Find the even ones: 10, 20.", "They end in 0."],
        tools=[MC(col=5), {"k": "hundred", "multiples": 5}], point="★★★ An even number of fives pairs up into tens, so it ends in 0.",
        tell="“Even numbers end in 0, 2, 4, 6 or 8.”", ell="Frame: “It ends in ___.”", tier2="Circle the even numbers in the 5 column.",
        watch="Writing 5. Response: “Numbers ending in 5 are odd.”", reveals="Joins two patterns."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="We fill the 4 column.", steps=["Find 12 in the 4 column.", "Add 4: 16, 20."],
        tools=[MC(col=4)], point="Each row down adds 1 more group of 4: count on in 4s.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 13, 14. Note who counts in 1s.", reveals="Counts down a column."),
    _gd(intro="We decide if 5 × 8 is even or odd.", steps=["Look at the factors.", "8 is even: circle even."],
        tools=[MC(col=5, row=8, hit=[8, 5])], point="8 is even, so 5 × 8 makes equal pairs: even.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Choosing odd (5 is odd). Note it for tomorrow.", reveals="Uses the even factor rule."),
]): p["guide"] = g

# Visual / concrete support card for every problem (27 Nov): appended to each problem's note.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
COLS = lambda n, a, b: S([f"Build towers of {n} cubes: 1 tower, 2 towers, 3 towers ...", f"Count each new total: it goes up by {n}."],
                         [f"Draw a number line from {a} to {b}.", f"Draw jumps of {n}.", "Write the numbers you land on."],
                         f"“Down the {n} column, the numbers go up by {n} each time: 1 more group of {n}.”", f"Count in {n}s aloud with a partner.",
                         [MC(col=n), {"k": "numberline", "from": a, "to": b, "step": n}])
EOS = lambda a, b: S([f"Make {a} rows of {b} counters.", "Pair up the counters 2 by 2.", "None left over: even. 1 left over: odd."],
                     [f"Draw the {a} by {b} array.", "Ring pairs of dots.", "Is 1 dot left alone?"],
                     "“If one factor is even, the product is even. Odd × odd is odd.”", "Look at the factors before you multiply.",
                     [{"k": "array", "rows": a, "cols": b, "showTotal": True}])
DBL = lambda small, big, row: S([f"Build {small} × {row} with cubes: {small * row}.", f"Build it again beside it: {big} × {row} = {big * row}."],
                                [f"Shade the {small} column and the {big} column.", "Draw an arrow across each row: × 2."],
                                f"“{big} is double {small}, so the {big} column is double the {small} column.”", "Check 1 row, then 1 more row.",
                                [MC(col=big), {"k": "array", "rows": row, "cols": big, "split": small, "showTotal": True}])
_SUP = {
    "prereq": [
        S(["Make 12 with cubes.", "Add 4 cubes. Count: 16."], ["Draw a number line.", "Jump 4 from 12."], "“4 more: count on 4.”", "Count on with fingers: 13, 14, 15, 16.",
          [{"k": "numberline", "from": 10, "to": 20, "step": 1, "jumps": [[12, 16, "+4"]]}]),
        S(["Take 14 counters.", "Make pairs.", "No counter is left alone: even."], ["Draw 14 dots in 2 rows.", "Are the rows the same length?"], "“Even numbers make pairs with none left.”", "Look at the ones digit: 4.",
          [{"k": "counters", "n": 14, "rows": 2}]),
        S(["Make 3 groups of 5 cubes.", "Count in 5s: 15."], ["Draw 3 rows of 5 dots.", "Count in 5s."], "“3 groups of 5 = 15.”", "Use fingers: 3 hands of 5.", [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}]),
    ],
    "ido": [COLS(5, 0, 20), DBL(2, 4, 3),
            S(["Make 3 rows of 5 counters (odd × odd).", "Pair them: 1 left over.", "Make 2 rows of 5 (even × odd): no counter left."], ["Shade the odd columns and odd rows on a chart.", "Where they meet: odd products."],
              "“Odd × odd = odd. An even factor makes the product even.”", "Try 1 × 1, 1 × 3, 3 × 3 first.", [{"k": "counters", "n": 15, "rows": 3}, MC()])],
    "wedo": [COLS(3, 15, 24), EOS(6, 7),
             S(["Make 3 rows of 4 counters: 12.", "Turn it: 4 rows of 3: 12.", "Make 2 rows of 6: 12."], ["Run a finger down each column on the chart.", "Circle each 12."],
               "“Turned-around facts have the same product.”", "Look in the 3, 4 and 6 columns.", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, MC(hit=[4, 3])]),
             DBL(5, 10, 4)],
    "youdo": [COLS(2, 0, 8),
              S(["Make 4 bundles of 10 sticks.", "Count: 10, 20, 30, 40.", "Each total ends in 0."], ["Circle the ones digit of each number in the 10 column."], "“10 groups make whole tens: the ones digit is 0.”", "Count in 10s.", [MC(col=10)]),
              EOS(3, 7), COLS(9, 36, 63),
              S(["Make 4 rows of 6 counters: 24.", "Turn it: 6 rows of 4.", "Make 3 rows of 8: 24."], ["Run a finger down each column.", "Circle each 24."], "“Find one 24, then its turned-around fact.”", "Look in the 3, 4, 6 and 8 columns.",
                [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}]),
              EOS(7, 9), DBL(3, 6, 4),
              S(["Make towers of 5 cubes.", "2 towers: 10. 4 towers: 20.", "Even numbers of towers make tens."], ["Circle the even numbers in the 5 column.", "Look at the last digit."], "“2 fives make 10, so an even number of fives ends in 0.”", "List 5, 10, 15, 20 first.",
                [MC(col=5)])],
    "exit": [S(["Use cube towers of 4."], ["Count on in 4s from 12."], "“Down the 4 column: + 4.”", "Exit ticket: support only after the student tries alone.", [MC(col=4)]),
             S(["Make 5 rows of 8 counters. Pair them."], ["Draw the array. Ring pairs."], "“8 is even, so the product is even.”", "Exit ticket: support only after the student tries alone.", [{"k": "array", "rows": 5, "cols": 8, "showTotal": True}])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply by 0.", steps=["Read 7 × 0.", "7 groups of 0.", "Write 0."],
        point="7 groups with nothing in each is nothing: 0.", ell="Frame: “7 × 0 = ___.”", tier2="Give 7 empty cups.",
        watch="Writing 7. Response: “7 lots of 0. How many in all?”", tools=[{"k": "equalgroups", "groups": 7, "each": 0, "total": 0}],
        support=S(["Put out 7 empty cups.", "Count the counters: 0."], ["Draw 7 empty circles."], "“Any number × 0 = 0.”", "Compare with 7 × 1 = 7.", [{"k": "equalgroups", "groups": 7, "each": 0, "total": 0}])),
    _gd(intro="In this box we count equal groups.", steps=["3 groups.", "6 in each group.", "Count in 6s: 6, 12, 18."],
        point="3 groups of 6 is 3 × 6 = 18.", ell="Frame: “3 groups of 6 = ___.”", tier2="Give 18 counters.",
        watch="Writing 9 (3 + 6). Response: “Count all the dots.”", tools=[{"k": "equalgroups", "groups": 3, "each": 6, "total": 18}],
        support=S(["Make 3 groups of 6 counters.", "Count in 6s."], ["Ring each group.", "Write 6 under each. Add: 6 + 6 + 6."], "“3 groups of 6.”", "Double 6 is 12, then 6 more.", [{"k": "equalgroups", "groups": 3, "each": 6, "total": 18}])),
    _gd(intro="In this box we name the shaded fraction.", steps=["Count the equal parts: 4.", "Count the shaded parts: 1.", "Write 1 on top, 4 on the bottom."],
        point="1 of 4 equal parts is shaded: 1 fourth.", ell="Frame: “1 out of 4 equal parts.”", tier2="Give fraction strips.",
        watch="Writing 1 over 3 (shaded over unshaded). Response: “Count all the parts for the bottom.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}],
        support=S(["Fold a paper strip into 4 equal parts.", "Color 1 part."], ["Draw a bar with 4 parts.", "Shade 1."], "“The bottom number is how many equal parts.”", "Count all the parts first.", [{"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}])),
    _gd(intro="In this box we add.", steps=["Write 46 + 37 in columns.", "Ones: 6 + 7 = 13. Write 3, exchange 10 ones for 1 ten.", "Tens: 4 + 3 + 1 = 8.", "Write 83."],
        point="13 ones is 1 ten and 3 ones, so we exchange.", ell="Frame: “46 + 37 = ___.”", tier2="Give base 10 blocks.",
        watch="Writing 713. Response: “13 ones: make a ten.”", tools=[{"k": "column", "op": "+", "a": 46, "b": 37, "mode": "steps"}],
        support=S(["Make 46 and 37 with tens and ones.", "Swap 10 ones for 1 ten.", "Count: 83."], ["Draw a number line.", "Jump 30 from 46 to 76, then 7 to 83."], "“10 ones make 1 ten.”", "Add 46 + 30 first.",
                  [{"k": "numberline", "from": 40, "to": 90, "step": 5, "marks": [46], "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 7, "each": 0, "total": 0}, {"k": "array", "rows": 7, "cols": 0, "showTotal": True}, {"k": "countingstick", "step": 0}],
        [{"k": "equalgroups", "groups": 3, "each": 6, "total": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 1}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4", "show": "?"}]}],
        [{"k": "base10", "a": 46, "b": 37, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 46, "b": 37, "mode": "steps"}, {"k": "numberline", "from": 40, "to": 90, "step": 5, "marks": [46], "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}],
    ],
    "prereq": [
        [{"k": "countingstick", "step": 4}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 4, 8, 12, 16, 20, 24], "jumps": [[12, 16, "+4"]]}, {"k": "hundred", "end": 100, "multiples": 4}],
        [{"k": "counters", "n": 14, "rows": 2}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}],
        [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [5]}, {"k": "multchart", "col": 3, "row": 5, "hit": [5, 3]}],
    ],
    "ido": [
        [{"k": "countingstick", "step": 5}, {"k": "multchart", "col": 5}, {"k": "hundred", "multiples": 5}],
        [{"k": "array", "rows": 3, "cols": 4, "split": 2, "showTotal": True}, {"k": "countingstick", "step": 4}, {"k": "multchart", "col": 4}],
        [{"k": "multchart"}, {"k": "counters", "n": 15, "rows": 3}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "countingstick", "step": 3}, {"k": "multchart", "col": 3}, {"k": "hundred", "end": 100, "multiples": 3}],
        [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [7]}, {"k": "multchart", "col": 6, "row": 7, "hit": [7, 6]}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [4]}, {"k": "multchart", "hit": [4, 3]}],
        [{"k": "array", "rows": 4, "cols": 10, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}],
    ],
    "youdo": [
        [{"k": "countingstick", "step": 2}, {"k": "multchart", "col": 2}, {"k": "hundred", "multiples": 2}],
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "multiples": 10}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [3]}, {"k": "multchart"}],
        [{"k": "countingstick", "step": 9}, {"k": "multchart", "col": 9}, {"k": "hundred", "multiples": 9}],
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [6]}, {"k": "multchart", "hit": [3, 8], "upTo": 10}],
        [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [9]}, {"k": "multchart", "col": 7, "row": 9, "hit": [9, 7]}],
        [{"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "countingstick", "step": 5}, {"k": "multchart", "col": 5}, {"k": "hundred", "multiples": 5}],
    ],
    "exit": [
        [{"k": "countingstick", "step": 4}, {"k": "multchart", "col": 4}, {"k": "hundred", "end": 100, "multiples": 4}],
        [{"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 5, "ask": [8]}, {"k": "multchart", "col": 5, "row": 8, "hit": [8, 5]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": 0, "total": 0}, {"k": "equalgroups", "groups": 7, "each": 0, "total": 0}),
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}),
        ({"k": "numberline", "from": 40, "to": 90, "step": 5, "marks": [46], "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}, {"k": "numberline", "from": 40, "to": 90, "step": 5, "marks": [46], "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 10, "to": 20, "step": 1, "jumps": [[12, 16, "+4"]]}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 4, 8, 12, 16, 20, 24], "jumps": [[12, 16, "+4"]]}),
        ({"k": "counters", "n": 14, "rows": 2}, {"k": "array", "rows": 2, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "array", "rows": 5, "cols": 3, "showTotal": True}),
    ],
    "ido": [
        ({"k": "multchart", "col": 5}, {"k": "numberline", "from": 0, "to": 20, "step": 5}),
        ({"k": "multchart", "col": 4}, {"k": "array", "rows": 3, "cols": 4, "split": 2, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart"}),
    ],
    "wedo": [
        ({"k": "multchart", "col": 3}, {"k": "numberline", "from": 15, "to": 30, "jumps": [[15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"]]}),
        ({"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [4]}),
        ({"k": "multchart", "col": 10}, {"k": "array", "rows": 4, "cols": 10, "split": 5, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "multchart", "col": 2}, {"k": "numberline", "from": 0, "to": 8, "step": 2}),
        ({"k": "multchart", "col": 10}, {"k": "countingstick", "step": 10}),
        ({"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}),
        ({"k": "multchart", "col": 9}, {"k": "numberline", "from": 36, "to": 63, "step": 9}),
        ({"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [6]}),
        ({"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ({"k": "multchart", "col": 6}, {"k": "array", "rows": 4, "cols": 6, "split": 3, "showTotal": True}),
        ({"k": "multchart", "col": 5}, {"k": "countingstick", "step": 5}),
    ],
    "exit": [
        ({"k": "multchart", "col": 4}, {"k": "countingstick", "step": 4}),
        ({"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('exit', 0), ('wedo', 2), ('wedo', 3), ('youdo', 0), ('youdo', 1), ('youdo', 3)], 46, 150)
