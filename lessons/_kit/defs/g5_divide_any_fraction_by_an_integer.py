"""G5 · Divide any fraction by an integer.
Sources: WRM Y6 Autumn Block 4 (Fractions B) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: big fraction bars with every part split into equal smaller parts (dashed),
one small part of each shaded part in the answer color, so the denominator is multiplied by the integer.
Built by year batch yb37 in the new design (warm4, intros, tools, test formats, work grids)."""
from defs._yb37 import (BOX, sf, _gd, fr, frs, big, calc, Wm, lines, yes_no, mc, tf_rows, choices, warm_guide, big_boxes, finish)
from defs._yb37_g5 import split_bar, share_bar

L = dict(
    id="G5_Divide_any_fraction_by_an_integer", warm_h=30, check_h=46,
    tools=["fractionbar", "barmodel", "multchart", "grid"],
    grade="Grade 5",
    title="Divide any fraction by an integer",
    ican="I can divide any fraction by a whole number by splitting every part.",
    ccss="5.NF.B.7",
    wrm="WRM Year 6 · Autumn Block 4 · Step 4",
    student_intro="In this lesson we will split every part of a fraction bar to divide any fraction by a whole number.",
    warm4=[
        calc("8 × 6 =", "48", "Multiply", "fluency"),
        Wm(f'Find the answer.{big("1/2 × 3/4 = {F}")}', "3/8", "1/2 × 3/4 = ___", "Fractions", "last week"),
        Wm(f'Write the coordinates<br>of 3 right, 2 up.{big("( {B} , {B} )")}', "(3, 2)", "3 right, 2 up. Write the coordinates.", "Position", "last month"),
        calc("3.6 + 2.75 =", "6.35", "Decimals", "last term"),
    ],
    prereq=[
        dict(q=big("8/9 ÷ 4 = {F}"), a="2/9", slide="8/9 ÷ 4 = ___"),
        dict(q=big("2/5 = " + sf(BOX, 10)), a="4", slide="2/5 = ___/10"),
        dict(q=f'Circle the smaller fraction.{choices(["1/6", "1/12"])}', a="1/12", slide="Which is smaller: 1/6 or 1/12?"),
    ],
    intro=dict(
        vocab=[("denominator", "how many equal parts in the whole"), ("equal parts", "parts that are all the same size"),
               ("integer", "a whole number, like 2, 3 or 4")],
        svg=split_bar(4, 1, 2, pick=1),
        rule="The numerator will not share? Split every part into equal parts. Multiply the denominator by the integer: 1/4 ÷ 2 = 1/8. The numerator stays the same.",
        stem="I split each part into ___ equal parts, so the whole has ___ parts.",
    ),
    ido=[
        dict(wide=True, prompt="1 quarter will not share into 2. Split every part into 2.", svg=split_bar(4, 1, 2, pick=1),
             work=fr("1/4 ÷ 2 = {F}"), a="1/8"),
        dict(wide=True, prompt="Split every fifth into 2. Find 3/5 ÷ 2.", svg=split_bar(5, 3, 2, pick=1),
             work=fr("3/5 ÷ 2 = {F}"), a="3/10"),
        dict(wide=True, prompt="Make an equivalent fraction first. Then divide.",
             work=frs("2/3 = {F}", "8/12 ÷ 4 = {F}", "2/3 ÷ 4 = {F}"), a="8/12. 2/12. 2/12."),
    ],
    wedo=[
        dict(prompt="Split every part into 4.", svg=split_bar(3, 1, 4, pick=1, w=440), work=fr("1/3 ÷ 4 = {F}"), a="1/12"),
        dict(prompt="Split every part into 3.", svg=split_bar(5, 4, 3, pick=1, w=440), work=fr("4/5 ÷ 3 = {F}"), a="4/15"),
        dict(prompt="Is 3/8 ÷ 2 = 3/4 true? Explain.", work=f'<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>' + lines(1),
             a="False. 3/4 is bigger than 3/8. 3/8 ÷ 2 = 3/16."),
        dict(prompt="Dora has 3/5 of a cake. She shares it equally with 4 children. What fraction of the cake does each child get?",
             work=fr("{F} of the cake"), a="3/20"),
    ],
    youdo=[
        dict(stars=1, prompt="Split every part into 3.", svg=split_bar(2, 1, 3, pick=1, w=440), work=fr("1/2 ÷ 3 = {F}"), a="1/6"),
        dict(stars=1, prompt="Find the answer.", work=fr("2/7 ÷ 3 = {F}"), a="2/21"),
        dict(stars=1, prompt="Find the answers.", work=frs("1/6 ÷ 2 = {F}", "5/8 ÷ 2 = {F}"), a="1/12. 5/16."),
        dict(stars=2, prompt="Which are equal to 4/9 ÷ 2? Circle all that apply.", work=choices(["2/9", "4/18", "2/18", "8/9"]),
             a="2/9 and 4/18 (they are equivalent)."),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("2/5 ÷ 4 = 2/20", "3/4 ÷ 3 = 1/4", "1/6 ÷ 2 = 1/3"), a="True. True. False (1/12)."),
        dict(stars=2, prompt="Find the missing numbers.", work=frs("{F} ÷ 3 = 1/12", "2/5 ÷ {B} = 2/15"), a="1/4 (or 3/12). 3."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Jack has 1/3 of a liter of orange juice. He has 1/3 of a liter of lemonade. He mixes them. He pours the drink into 4 glasses equally. How much is in each glass?",
             a="1/3 + 1/3 = 2/3. 2/3 ÷ 4 = 2/12 = 1/6 of a liter in each glass."),
        dict(stars=3, prompt="Eva says: “3/7 ÷ 2 is bigger than 3/7 because 14 is bigger than 7.” Is Eva right? Explain.",
             work=yes_no() + lines(1), a="No. 3/7 ÷ 2 = 3/14. The parts are smaller, so the answer is smaller."),
    ],
    exit=[
        dict(wide=True, prompt="Find the answer.", work=fr("4/5 ÷ 3 = {F}"), a="4/15"),
        dict(wide=True, prompt="2/3 of a pizza is shared equally by 3 children. What fraction of the pizza does each child get?",
             work=fr("{F} of the pizza"), a="2/9"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 4 · Divide any fraction by an integer"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To divide any fraction by an integer, split every part of the whole into that many equal parts, so the denominator is multiplied and the numerator stays: “I am dividing by ___, so I split each part into ___ equal parts.”</p>
<div class="dnm"><b>Do not miss:</b> split EVERY part, not only the shaded ones, or the parts are not equal. Dividing makes the answer smaller.</div>
<h4>Key model</h4><p>A fraction bar with every part split (dashed lines); one small part of each shaded part is the answer.</p>
<h4>Avoid</h4><p>Dividing the denominator (3/8 ÷ 2 = 3/4). Splitting only the shaded part.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), fraction × fraction (last week), coordinates (last month), add decimals (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>8/9 ÷ 4 = 2/9 (share the numerator).</li><li>2/5 = 4/10.</li><li>1/12 is smaller than 1/6.</li></ul>
<div class="dnm"><b>Gate:</b> if equivalent fractions are not secure, reteach them with fraction strips first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>denominator</b> = how many equal parts in the whole</li><li><b>equal parts</b> = parts that are all the same size</li><li><b>integer</b> = a whole number</li></ul>
<h4>Teacher words</h4><ul><li>“Can the numerator share into ___? No? Split every part.”</li><li>“How many parts are in the whole now?”</li><li>“Is the answer bigger or smaller?”</li></ul>
<h4>Routine</h4><p>Draw the fraction → split every part into the integer → count the parts in the whole → take one small part from each shaded part → write the fraction.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1/4 ÷ 2 = 1/8.</li><li>3/5 ÷ 2 = 3/10: one small part from each shaded fifth.</li><li>2/3 ÷ 4: make 8/12, then share the numerator: 2/12.</li></ol>
<h4>Watch for</h4><ul><li><b>Splitting only the shaded part:</b> “Are all the parts the same size now?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A splits every part on the bar. B says “I split each part into ___ equal parts, so the whole has ___ parts.” Swap.</p>
<h4>Watch for</h4><ul><li><b>3/8 ÷ 2 = 3/4:</b> “3/4 is bigger than 3/8. Can dividing make it bigger?”</li></ul>
<h4>If stuck</h4><p>Fold a paper strip: fold into the denominator, then fold each part again.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on every desk. The juice problem has grid paper: write both steps.</p>
<h4>Skip if overloaded</h4><p>Protect: split every part, multiply the denominator. Leave Jack and Eva (★★★) until the bar is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4/5 ÷ 3 = 4/15: multiplies the denominator, keeps the numerator.</li><li>2/3 of a pizza shared by 3: 2/9, in a context.</li></ul>
<h4>Show call</h4><p>Show 3/8 ÷ 2 = 3/4. “True or false? Prove it with a bar.” (False: 3/16.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I split each part into ___ equal parts, so the whole has ___ parts.” “The answer is smaller because the parts are smaller.”</p><h4>Support</h4><p>Fraction strips, paper strips to fold, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction strips for box 2; a coordinate grid for box 3; place value chart for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: denominator, equal parts and integer.",
                       point="When the numerator will not share, split every part. The whole now has more, smaller parts, so the denominator is multiplied by the integer.",
                       ell="Teach “split” with a gesture: cut with your hand. Frame: “I split each part into ___ equal parts.”",
                       student="“1 quarter divided by 2 is 1 eighth because every quarter is split into 2.” Choral, partner, alone.",
                       tier2="Fold a paper strip into 4, then fold it again. Count the parts: 8.",
                       watch="Students who split only the shaded part. Response: “Are all the parts the same size? Split them all.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we divide 8 ninths by 4.", point="The numerator shares: 8 ninths ÷ 4 = 2 ninths.", say="“Share 8 ninths into 4.”",
        ell="Frame: “8 ninths shared between 4 is ___ ninths.”", tier2="8 strips labeled 1/9 in 4 piles.",
        watch="Writing 2/36. Response: “8 shares into 4. Keep the ninths.”", tools=[{"k": "fractionbar", "den": 9, "shaded": 8}]),
    _gd(intro="In this problem we find an equivalent fraction.", point="Split each fifth into 2: 2 fifths = 4 tenths.", say="“5 times 2 is 10, so 2 times 2 is?”",
        ell="Frame: “2 fifths is the same as ___ tenths.”", tier2="Fraction strips: 2 fifths next to tenths.",
        watch="Writing 7 (adding 5). Response: “Multiply the top and the bottom by the same number.”", tools=[{"k": "fractionlines", "dens": [5, 10]}]),
    _gd(intro="In this problem we find the smaller fraction.", point="Twelfths are smaller parts than sixths, so 1/12 is smaller.",
        say="“Cut a bar into 12. Are the parts bigger or smaller than sixths?”", ell="Frame: “1/12 is smaller because the parts are smaller.”",
        tier2="Fraction strips for sixths and twelfths side by side.", watch="Circling 1/6 because 6 is smaller. Response: “More parts means smaller parts.”",
        stuck="Gate: if equivalent fractions are not secure, reteach with strips first.", tools=[{"k": "fractionlines", "dens": [6, 12]}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we divide 1 quarter by 2.", point="1 part will not share into 2, so split every quarter into 2. The whole has 8 parts: 1/8.",
        steps="1. Can 1 share into 2? No. 2. Split every part into 2. 3. Count the parts in the whole: 4 × 2 = 8. 4. One small part: 1/8.",
        say="“I split each part into 2 equal parts, so the whole has 8 parts.”", student="“1 quarter divided by 2 is 1 eighth.”",
        ell="Gesture: cut each part. Students echo the stem.", tier2="Fold a paper strip in 4, then in half again.",
        watch="Splitting only the shaded part and writing 1/5. Response: “The parts must be equal. Split every part.”",
        tools=[{"k": "fractionbar", "den": 8, "shaded": 1}]),
    _gd(intro="In this problem we divide 3 fifths by 2.", point="3 will not share into 2. Split every fifth into 2: tenths. Half of each shaded fifth is 1 tenth, so 3/5 ÷ 2 = 3/10.",
        steps="1. Split every fifth into 2. 2. The whole has 10 parts. 3. Take 1 small part from each shaded fifth: 3 tenths.",
        say="“The numerator stays 3. The denominator is 5 × 2.”", student="“3 fifths divided by 2 is 3 tenths.”",
        ell="Frame: “Each part is split into ___. Now there are ___ parts.”", tier2="Color one half of each shaded fifth.",
        watch="Writing 3/2.5 or 1.5/5. Response: “Split every part. Count the small parts.”", tools=[{"k": "fractionbar", "den": 10, "shaded": 3}]),
    _gd(intro="In this problem we use an equivalent fraction to divide.", point="2/3 = 8/12. Now the numerator shares: 8 twelfths ÷ 4 = 2 twelfths. Same as 3 × 4 = 12 in the denominator.",
        steps="1. Make the numerator a multiple of 4: 2/3 = 8/12. 2. Share the numerator: 8 ÷ 4 = 2. 3. 2/12. 4. Check: 3 × 4 = 12 in the denominator.",
        say="“Both ways give 2/12. Splitting every part is the same as making an equivalent fraction.”", student="“2 thirds divided by 4 is 2 twelfths.”",
        ell="Frame: “2/3 is the same as ___.”", tier2="Fraction strips: thirds next to twelfths.",
        watch="Writing 2/3 = 8/3. Response: “Multiply the numerator and the denominator by the same number.”", tools=[{"k": "fractionlines", "dens": [3, 12]}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we divide 1 third by 4.", point="Split every third into 4: the whole has 12 parts, so 1/12.", say="“How many parts in the whole now?”",
        ell="Frame: “I split each part into 4 equal parts, so the whole has ___ parts.”", tier2="Count the small parts with a finger.",
        watch="Writing 1/7 (3 + 4). Response: “3 parts, each split into 4: 3 × 4.”", tools=[{"k": "fractionbar", "den": 12, "shaded": 1}]),
    _gd(intro="In this problem we divide 4 fifths by 3.", point="Split every fifth into 3: fifteenths. One small part from each shaded fifth: 4/15.",
        say="“The numerator stays 4. Multiply the denominator: 5 × 3.”", ell="Frame: “4 fifths divided by 3 is ___ fifteenths.”",
        tier2="Partners color 1 small part in each shaded fifth.", watch="Writing 4/8 (adding). Response: “Count the small parts: 5 × 3.”",
        tools=[{"k": "fractionbar", "den": 15, "shaded": 4}]),
    _gd(intro="In this problem we check if an equation is true.", point="Dividing makes it smaller, so 3/4 cannot be right. 3/8 ÷ 2 = 3/16.",
        say="“Is 3/4 bigger or smaller than 3/8?”", student="“It is false because 3/4 is bigger than 3/8.”",
        ell="Frame: “It is false because ___.”", tier2="Bar of 8 with 3 shaded; split every part into 2.",
        watch="Agreeing because 8 ÷ 2 = 4. Response: “Dividing the denominator makes the parts bigger. Check with the bar.”",
        tools=[{"k": "fractionbar", "den": 16, "shaded": 3}]),
    _gd(intro="In this problem we share a cake fraction.", point="3 does not share into 4, so split every fifth into 4: 3/5 ÷ 4 = 3/20 of the whole cake.",
        say="“Shared equally with 4: divide by 4.”", ell="Pre-teach “shares equally”. Frame: “Each child gets ___ of the cake.”",
        tier2="Draw a bar of 5 parts, 3 shaded; split every part into 4.", watch="Writing 3/9 (adding). Response: “5 parts, each split into 4.”",
        tools=[{"k": "barmodel", "mode": "share", "total": "3/5", "groups": 4, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we divide 1 half by 3.", point="★ Split every half into 3: sixths. 1/2 ÷ 3 = 1/6.",
        steps="1. Split every part into 3. 2. Count the parts: 6. 3. One small part: 1/6.",
        tell="“Split every part, not only the shaded one.”", ell="Frame: “I split each part into 3 equal parts.”",
        tier2="Fold a strip in 2, then in 3.", watch="Writing 1/5. Response: “2 parts, each split into 3: 2 × 3.”", tools=[{"k": "fractionbar", "den": 6, "shaded": 1}]),
    _gd(intro="In this problem we divide 2 sevenths by 3.", point="★ 2 will not share into 3: multiply the denominator. 2/7 ÷ 3 = 2/21.",
        steps="1. Can 2 share into 3? No. 2. Keep the numerator: 2. 3. Multiply the denominator: 7 × 3 = 21.",
        tell="“The answer must be smaller than 2/7.”", ell="Frame: “2 sevenths divided by 3 is ___.”", tier2="Draw a bar of 7 on the grid; split every part into 3.",
        watch="Writing 2/10 (adding). Response: “Multiply: 7 × 3.”", tools=[{"k": "fractionbar", "den": 21, "shaded": 2}]),
    _gd(intro="In this problem we divide 2 fractions.", point="★ 1/6 ÷ 2 = 1/12; 5/8 ÷ 2 = 5/16.",
        steps="1. Keep the numerator. 2. Multiply the denominator by the integer. 3. Check: is it smaller?",
        tell="“5 will not share into 2. Split every part.”", ell="Read each one aloud.", tier2="Fraction strips for eighths and sixteenths.",
        watch="Writing 5/4 for 5/8 ÷ 2. Response: “Is 5/4 smaller than 5/8? No. Multiply the denominator.”", tools=[{"k": "fractionbar", "den": 16, "shaded": 5}]),
    _gd(intro="In this problem we circle all the right answers.", point="★★ 4/9 ÷ 2 = 2/9 (share the numerator) and 4/18 (split every part). They are equivalent.",
        steps="1. Share the numerator: 2/9. 2. Split every part: 4/18. 3. Are they equal? Yes. 4. Circle both.",
        tell="“There is more than one answer.”", ell="Teach “circle all”. Read each card aloud.", tier2="Fraction strips: 2 ninths next to 4 eighteenths.",
        watch="Circling only one. Response: “Is 4/18 the same as 2/9? Check with the strips.”", tools=[{"k": "fractionlines", "dens": [9, 18]}]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 2/5 ÷ 4 = 2/20 and 3/4 ÷ 3 = 1/4 are true; 1/6 ÷ 2 is 1/12, not 1/3.",
        steps="1. Work out each side. 2. Is it smaller than the start? 3. Same: True. Not the same: False.",
        tell="“Look out for a denominator that got smaller.”", ell="Teach True = right, False = not right.", tier2="Check one line at a time with a bar.",
        watch="Calling 1/6 ÷ 2 = 1/3 true. Response: “Is 1/3 smaller than 1/6?”", tools=[{"k": "fractionbar", "den": 12, "shaded": 1}]),
    _gd(intro="In this problem we find missing numbers.", point="★★ Work back: 1/12 × 3 = 3/12 = 1/4. And 5 × 3 = 15, so the integer is 3.",
        steps="1. Line 1: multiply back: 1/12 × 3 = 3/12. 2. Line 2: 5 × ? = 15, so ? = 3.",
        tell="“Use the inverse: multiply to check.”", ell="Frame: “___ × 3 = ___.”", tier2="Multiplication chart for 5 × 3.",
        watch="Writing 1/36. Response: “Check: is 1/36 ÷ 3 equal to 1/12?”", tools=[{"k": "multchart", "hit": [5, 3]}]),
    _gd(intro="In this problem we solve a 2-step juice problem.", point="★★★ Step 1: 1/3 + 1/3 = 2/3 of a liter. Step 2: 2/3 ÷ 4 = 2/12 = 1/6 of a liter.",
        steps="1. Add the 2 drinks. 2. Share into 4 glasses: multiply the denominator. 3. Simplify: 2/12 = 1/6. 4. Write the unit.",
        tell="“There are 2 steps. Write each step on the grid.”", ell="Pre-teach “mixes” and “pours”. Frame: “First I ___. Then I ___.”",
        tier2="Draw a bar of 3 parts on the grid; shade 2, split every part into 4.", watch="Dividing 1/3 by 4 only. Response: “He mixed both drinks first.”",
        reveals="Plans 2 steps. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": "2/3", "groups": 4, "each": "?"}]),
    _gd(intro="In this problem we check Eva's idea and explain.", point="★★★ A bigger denominator means smaller parts. 3/7 ÷ 2 = 3/14 is smaller than 3/7.",
        steps="1. Work out 3/7 ÷ 2 = 3/14. 2. Draw both on a bar. 3. Which is smaller? 4. Write why.",
        tell="“Think about the size of the parts.”", ell="Frame: “Eva is not right because ___.”", tier2="Fraction strips for sevenths and fourteenths.",
        watch="Agreeing with Eva. Response: “14 parts in a whole. Are they bigger or smaller parts?”", reveals="Reasons about the size of the parts."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we divide 4 fifths by 3.", point="4/5 ÷ 3 = 4/15.", reveals="Multiplies the denominator, keeps the numerator.",
        ell="Read it aloud.", tier2="Allow fraction strips.", watch="Writing 4/8 (adding). Note it; reteach splitting every part."),
    _gd(intro="In this problem we share a pizza fraction.", point="2/3 ÷ 3 = 2/9 of the pizza.", reveals="Divides a fraction by an integer in a story.",
        ell="Read it aloud. Point to the box.", tier2="Allow fraction strips.", watch="Writing 2/1 (dividing the denominator). Note it; reteach with a bar."),
]): p["guide"] = g
big_boxes(L)
finish(L)

# warm-up slide text and answers go to the player as raw text: fractions in words, never a slash (Tim, 24 Nov)
from defs._yb24 import fwords as _fw
for _w in L["warm4"]:
    _w["slide"], _w["a"] = _fw(_w["slide"]), _fw(_w["a"])
