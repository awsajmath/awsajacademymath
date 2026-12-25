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
        Wm(f'Find the answer.{big("3 × 2/5 = {F}")}', "6/5", "3 × 2/5 = ___", "Fractions", "last week"),
        Wm(f'Write the coordinates<br>of 3 right, 2 up.{big("( {B} , {B} )")}', "(3, 2)", "3 right, 2 up. Write the coordinates.", "Position", "last month"),
        Wm(f'Write as a decimal.{big("4 and 27 hundredths = {B}")}', "4.27", "Write 4 and 27 hundredths as a decimal.", "Decimals", "last term"),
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
        dict(prompt="3/8 ÷ 2 = 3/4. Circle True or False. Explain.", work=f'<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>' + lines(1),
             a="False. 3/4 is bigger than 3/8. 3/8 ÷ 2 = 3/16."),
        dict(prompt="Dana has 3/5 of a cake. She shares it equally between 4 children. Find the fraction of the cake each child gets.",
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
             prompt="Jassim has 1/3 of a liter of orange juice. He has 1/3 of a liter of lemonade. He mixes them. He pours the drink into 4 glasses equally. Find how much is in each glass.",
             a="1/3 + 1/3 = 2/3. 2/3 ÷ 4 = 2/12 = 1/6 of a liter in each glass."),
        dict(stars=3, prompt="Eman says: “3/7 ÷ 2 is bigger than 3/7 because 14 is bigger than 7.” Is Eman right? Circle Yes or No. Explain.",
             work=yes_no() + lines(1), a="No. 3/7 ÷ 2 = 3/14. The parts are smaller, so the answer is smaller."),
    ],
    exit=[
        dict(wide=True, prompt="Find the answer.", work=fr("4/5 ÷ 3 = {F}"), a="4/15"),
        dict(wide=True, prompt="2/3 of a pizza is shared equally by 3 children. Find the fraction of the pizza each child gets.",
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), whole number × fraction (last week), coordinates (last month), decimals (last term).</p>""",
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
<h4>Skip if overloaded</h4><p>Protect: split every part, multiply the denominator. Leave Jassim and Eman (★★★) until the bar is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4/5 ÷ 3 = 4/15: multiplies the denominator, keeps the numerator.</li><li>2/3 of a pizza shared by 3: 2/9, in a context.</li></ul>
<h4>Show call</h4><p>Show 3/8 ÷ 2 = 3/4. “True or false? Prove it with a bar.” (False: 3/16.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I split each part into ___ equal parts, so the whole has ___ parts.” “The answer is smaller because the parts are smaller.”</p><h4>Support</h4><p>Fraction strips, paper strips to fold, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction strips for box 2; a coordinate grid for box 3; a place value chart to hundredths for box 4.")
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
        say="“Shared equally between 4: divide by 4.”", ell="Pre-teach “shares equally”. Frame: “Each child gets ___ of the cake.”",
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
    _gd(intro="In this problem we check Eman's idea and explain.", point="★★★ A bigger denominator means smaller parts. 3/7 ÷ 2 = 3/14 is smaller than 3/7.",
        steps="1. Work out 3/7 ÷ 2 = 3/14. 2. Draw both on a bar. 3. Which is smaller? 4. Write why.",
        tell="“Think about the size of the parts.”", ell="Frame: “Eman is not right because ___.”", tier2="Fraction strips for sevenths and fourteenths.",
        watch="Agreeing with Eman. Response: “14 parts in a whole. Are they bigger or smaller parts?”", reveals="Reasons about the size of the parts."),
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


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _FB(den, sh):
    return {"k": "fractionbar", "den": den, "shaded": sh, "bars": 1, "labelParts": True}


def _div(n, d, k, ctx=""):
    return _S([f"Fold a paper strip into {d} equal parts. Shade {n}.", f"Fold every part again into {k} (all the parts, not only the shaded ones).",
               f"Now the whole has {d} × {k} = {d * k} parts. Color 1 small part in each shaded part: {n} of {d * k}."],
              [f"Draw a bar of {d} parts, shade {n}.", f"Draw dashed lines to split every part into {k}.", f"Each share is {n}/{d * k}{ctx}."],
              f"“I split each part into {k} equal parts, so the whole has {d * k} parts.”",
              [_FB(d, n), _FB(d * k, n), {"k": "fractionlines", "dens": [d, d * k], "marks": [f"{n}/{d}", f"{n}/{d * k}"]}])


SUP = {
    "prereq": [
        _S(["Lay 8 strips of 1/9.", "Share them into 4 piles: 2 in each.", "Each pile is 2/9."], ["Draw a bar of 9, shade 8.", "Ring the shaded parts in 4 groups of 2."],
           "“8 ninths shares into 4: 2 ninths each.”", [_FB(9, 8), {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2, "unit": "ninths"}]),
        _S(["Shade 2 fifths on a strip.", "Fold every fifth in half: tenths.", "Count the shaded tenths: 4."], ["Draw a bar of 5, shade 2. Split every part into 2.", "4 of 10."],
           "“Same amount, 2 times as many parts.”", [{"k": "fractionlines", "dens": [5, 10], "marks": ["2/5", "4/10"]}, _FB(5, 2)]),
        _S(["Fold one strip into 6 and one into 12.", "Lay 1 part of each side by side: the twelfth is shorter."], ["Draw 2 bars the same length: 6 parts and 12 parts.", "Shade 1 part on each."],
           "“More parts in the whole means smaller parts.”", [{"k": "fractionlines", "dens": [6, 12], "marks": ["1/6", "1/12"]}]),
    ],
    "ido": [_div(1, 4, 2), _div(3, 5, 2),
            _S(["Shade 2/3 on a strip. Fold every third into 4: 8/12.", "Now share the 8 twelfths into 4 piles: 2 in each.", "2/3 ÷ 4 = 2/12."],
               ["Draw a bar of 3, shade 2. Split every part into 4.", "Ring the 8 small parts in 4 groups of 2."], "“Make the numerator share, then share it.”",
               [{"k": "fractionlines", "dens": [3, 12], "marks": ["2/3", "8/12", "2/12"]}, _FB(12, 8)])],
    "wedo": [_div(1, 3, 4), _div(4, 5, 3),
             _S(["Fold a strip into 8. Shade 3.", "Fold every eighth in half: 16 parts. One small part of each shaded eighth: 3/16.", "Lay 3/4 next to it: much bigger, so False."],
                ["Draw a bar of 8 with 3 shaded. Split every part into 2.", "Draw 3/4 under it: bigger, not smaller."], "“Dividing makes the amount smaller.”",
                [{"k": "fractionlines", "dens": [4, 8, 16], "marks": ["3/8", "3/16", "3/4"]}, _FB(16, 3)]),
             _div(3, 5, 4, " of the cake")],
    "youdo": [_div(1, 2, 3), _div(2, 7, 3),
              _S(["Fold a 6ths strip; fold each part in 2: 1/12.", "Fold an 8ths strip, shade 5; fold each part in 2: 5/16."], ["Draw both bars. Split every part into 2.", "1/12 and 5/16."],
                 "“Keep the numerator. The whole has 2 times as many parts.”", [_FB(12, 1), _FB(16, 5), {"k": "fractionlines", "dens": [8, 16], "marks": ["5/8", "5/16"]}]),
              _S(["Shade 4/9. Share the 4 shaded ninths into 2 piles: 2/9.", "Or fold every ninth into 2: 4/18.", "Lay 2/9 and 4/18 together: the same length."],
                 ["Draw a bar of 9, shade 4. Split every part into 2.", "Ring 2 ninths = 4 eighteenths."], "“2 ways, the same amount.”",
                 [{"k": "fractionlines", "dens": [9, 18], "marks": ["2/9", "4/18"]}]),
              _S(["Check each line with strips: 2/5 split into 4: 2/20.", "3/4 shared into 3: 1/4.", "1/6 folded in 2: 1/12, not 1/3."], ["Draw a bar for each line. Is the answer smaller than the start?"],
                 "“Divide: the answer is smaller.”", [_FB(20, 2), _FB(4, 1), _FB(12, 1)]),
              _S(["Lay 3 strips of 1/12 (3 groups of 1/12): 3/12 = 1/4.", "2/5 folded into 15 parts: each fifth is folded into 3, so the integer is 3."], ["Draw 1/12 three times: 3/12.", "5 × ? = 15."],
                 "“Multiply to undo the divide.”", [{"k": "fractionlines", "dens": [4, 12], "marks": ["1/4", "3/12"]}, {"k": "multchart", "col": 5, "hit": [3, 5]}]),
              _S(["Pour 1/3 and 1/3 of a pitcher: 2/3 of a liter.", "Fold the 3rds strip into 12: 8/12. Share into 4 glasses: 2/12 each.", "2/12 = 1/6 of a liter."],
                 ["Draw a bar of 3, shade 2.", "Split every part into 4. Ring 4 equal shares: 2 small parts each."], "“First add. Then share.”",
                 [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["1/3", "1/3"], "answer": "2/3"}, _FB(12, 8), {"k": "jug", "value": 667, "max": 1000, "step": 100, "unit": "ml"}]),
              _S(["Shade 3/7 on a strip. Fold every seventh in 2: 3/14 is 1 small part of each.", "Lay 3/14 next to 3/7: shorter."], ["Draw a bar of 7 and a bar of 14. Shade 3 on each."],
                 "“14 parts in the whole: smaller parts, smaller answer.”", [{"k": "fractionlines", "dens": [7, 14], "marks": ["3/7", "3/14"]}])],
    "exit": [_div(4, 5, 3), _div(2, 3, 3, " of the pizza")],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=[_FB(15, 4)]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[_FB(9, 2)]) + L["exit"][1]["guide"]
L["youdo"][7]["guide"] = _gd(tools=[{"k": "fractionlines", "dens": [7, 14], "marks": ["3/7", "3/14"]}]) + L["youdo"][7]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 8 by 6.", steps=["Think 8 × 5 = 40.", "Add 1 more 8: 48."], point="8 × 6 is 8 × 5 and 1 more group of 8.", ell="Frame: “8 times 6 is ___.”",
        tier2="Read down the 8 column of the chart.", watch="Writing 46. Response: “40 and 8 more.”",
        tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
        support=_S(["Build 6 rows of 8 cubes.", "Count 5 rows: 40. One more row: 48."], ["Draw a 6 by 8 array. Split it into 5 rows and 1 row."], "“6 eights.”",
                   [{"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}])),
    _gd(intro="We multiply a fraction by a whole number.", steps=["3 groups of 2/5.", "2 + 2 + 2 = 6 fifths.", "Write 6/5."], point="3 × 2/5 is 3 groups of 2 fifths: the parts stay fifths.",
        ell="Frame: “3 times 2 fifths is ___ fifths.”", tier2="Shade 2 fifths on 3 bars.", watch="Writing 6/15. Response: “The parts are still fifths.”",
        tools=[{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}],
        support=_S(["Take 3 groups of 2 fifth strips.", "Count the fifths: 6."], ["Draw 3 bars of 5 parts. Shade 2 on each. Count: 6 fifths."], "“Count the fifths.”",
                   [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "mixedfrac", "num": 6, "den": 5}])),
    _gd(intro="We write coordinates.", steps=["Go across 3.", "Go up 2.", "Write (3, 2)."], point="The first number is across, the second is up, so the order matters.",
        ell="Frame: “Across ___, up ___.”", tier2="Walk a finger on the grid.", watch="Writing (2, 3). Response: “Across first.”",
        tools=[{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[3, 2, "A"]]}],
        support=_S(["Put a counter at 0 on a grid mat. Move it 3 right, then 2 up."], ["Draw the moves as arrows on grid paper. Write (3, 2)."], "“Across the hall, then up the stairs.”",
                   [{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[3, 2, "A"]], "plot": True}])),
    _gd(intro="We write a decimal.", steps=["4 ones.", "27 hundredths: 2 tenths and 7 hundredths.", "Write 4.27."], point="27 hundredths is 2 tenths and 7 hundredths, so they go in the tenths and hundredths columns.",
        ell="Frame: “4 and 27 hundredths is ___.”", tier2="Use the place value chart.", watch="Writing 4.027. Response: “27 hundredths fills 2 columns.”",
        tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.27"}],
        support=_S(["Put 4 ones counters, 2 tenths and 7 hundredths on a place value chart.", "Read 4.27."], ["Shade 4 hundred grids and 27 squares of another."],
                   "“After the point: tenths, then hundredths.”", [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.27"}, {"k": "decimalgrid", "shaded": 27}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionbar fractionlines paperfold barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 8, "split": [[6], [5, 3]]}],
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "mixedfrac", "num": 6, "den": 5}, {"k": "fractionstrips", "dens": [1, 5]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[3, 2, "A"]]}, {"k": "gridmap", "cols": 6, "rows": 6, "start": [0, 0], "goal": [3, 2], "mode": "arrows", "coords": True}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.27"}, {"k": "decimalgrid", "shaded": 27}, {"k": "numberline", "from": 4.2, "to": 4.3, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [4.27]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 9, "shaded": 8}, {"k": "paperfold", "shape": "strip", "parts": 9, "shade": 8}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2, "unit": "ninths"}],
        [{"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1, "labelParts": True}, {"k": "fractionlines", "dens": [5, 10]}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}],
        [{"k": "fractionbar", "den": 6, "shaded": 1, "bars": 1}, {"k": "fractionlines", "dens": [6, 12]}, {"k": "fractionstrips", "dens": [1, 6, 12]}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 8, "shaded": 1}, {"k": "fractionlines", "dens": [4, 8], "marks": ["1/4", "1/8"]}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 1}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "fractionlines", "dens": [5, 10], "marks": ["3/5", "3/10"]}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}],
        [{"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1, "labelParts": True}, {"k": "fractionlines", "dens": [3, 12]}, {"k": "paperfold", "shape": "strip", "parts": 12, "shade": 8}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 12, "shaded": 1}, {"k": "fractionlines", "dens": [3, 12], "marks": ["1/3", "1/12"]}, {"k": "paperfold", "shape": "strip", "parts": 12, "shade": 1}],
        [{"k": "fractionbar", "den": 15, "shaded": 4}, {"k": "fractionlines", "dens": [5, 15], "marks": ["4/5", "4/15"]}, {"k": "fractionstrips", "dens": [1, 5, 15], "line": "4/5"}],
        [{"k": "fractionbar", "den": 16, "shaded": 3}, {"k": "fractionlines", "dens": [4, 8, 16], "marks": ["3/8", "3/16", "3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 8, 16], "line": "3/8"}],
        [{"k": "barbuilder", "target": {"mode": "share", "total": "3/5", "groups": 4, "each": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": "3/5", "groups": 4, "each": "?"}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1, "labelParts": True}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 6, "shaded": 1}, {"k": "fractionlines", "dens": [2, 6], "marks": ["1/2", "1/6"]}, {"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}],
        [{"k": "fractionbar", "den": 21, "shaded": 2}, {"k": "fractionlines", "dens": [7, 21], "marks": ["2/7", "2/21"]}, {"k": "fractionstrips", "dens": [1, 7, 21], "line": "2/7"}],
        [{"k": "fractionbar", "den": 16, "shaded": 5}, {"k": "fractionlines", "dens": [8, 16], "marks": ["5/8", "5/16"]}, {"k": "fractionstrips", "dens": [1, 8, 16], "line": "5/8"}],
        [{"k": "fractionbar", "den": 9, "shaded": 4, "bars": 1}, {"k": "fractionlines", "dens": [9, 18]}, {"k": "fractionstrips", "dens": [1, 9, 18]}],
        [{"k": "fractionbar", "den": 12, "shaded": 1}, {"k": "fractionlines", "dens": [4, 12, 20]}, {"k": "paperfold", "shape": "strip", "parts": 12, "shade": 1}],
        [{"k": "fractionbar", "den": 12, "shaded": 1, "bars": 1}, {"k": "fractionlines", "dens": [4, 12], "marks": ["1/4", "3/12"]}, {"k": "fractionstrips", "dens": [1, 4, 12], "line": "1/4"}],
        [{"k": "barbuilder", "target": {"mode": "share", "total": "2/3", "groups": 4, "each": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": "2/3", "groups": 4, "each": "?"}, {"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1, "labelParts": True}],
        [{"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1}, {"k": "fractionlines", "dens": [7, 14], "marks": ["3/7", "3/14"]}, {"k": "fractionstrips", "dens": [1, 7, 14], "line": "3/7"}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 15, "shaded": 4, "bars": 1, "labelParts": True}, {"k": "fractionlines", "dens": [5, 15], "marks": ["4/5", "4/15"]}, {"k": "fractionstrips", "dens": [1, 5, 15], "line": "4/5"}],
        [{"k": "fractionbar", "den": 9, "shaded": 2, "bars": 1, "labelParts": True}, {"k": "fractionlines", "dens": [3, 9], "marks": ["2/3", "2/9"]}, {"k": "paperfold", "shape": "strip", "parts": 9, "shade": 2}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 8}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[3, 2, "A"]], "plot": True}, {"k": "gridmap", "cols": 6, "rows": 6, "start": [0, 0], "goal": [3, 2], "mode": "arrows", "coords": True}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.27"}, {"k": "decimalgrid", "shaded": 27}),
    ],
    "prereq": [
        ({"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 8}}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2, "unit": "ninths"}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 2}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 6, 12], "line": "1/6"}, {"k": "fractionbar", "den": 6, "shaded": 1, "bars": 1}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 12, "shade": 8}, {"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1, "labelParts": True}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 4}, {"k": "fractionbar", "den": 5, "shaded": 4, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 4, 8, 16], "line": "3/8"}, {"k": "fractionbar", "den": 16, "shaded": 3, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "barmodel", "mode": "share", "total": "3/5", "groups": 4, "each": "?"}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 2}, {"k": "fractionbar", "den": 7, "shaded": 2, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 12, "shade": 1}, {"k": "fractionbar", "den": 12, "shaded": 1, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 9, 18], "line": "2/9"}, {"k": "fractionbar", "den": 9, "shaded": 4, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 12, 20], "shade": {"20": 2, "4": 1, "12": 1}}, {"k": "fractionbar", "den": 20, "shaded": 2, "bars": 1, "labelParts": True}),
        ({"k": "fractionstrips", "dens": [1, 4, 12], "line": "1/4"}, {"k": "fractionlines", "dens": [4, 12], "marks": ["1/4", "3/12"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 12, "shade": 8}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["1/3", "1/3"], "answer": "2/3"}),
        ({"k": "fractionstrips", "dens": [1, 7, 14], "line": "3/7"}, {"k": "fractionbar", "den": 7, "shaded": 3, "bars": 1}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 4}, {"k": "fractionbar", "den": 5, "shaded": 4, "bars": 1, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 2}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1, "labelParts": True}),
    ],
})
