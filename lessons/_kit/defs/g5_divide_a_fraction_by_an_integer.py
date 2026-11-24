"""G5 · Divide a fraction by an integer.
Sources: WRM Y6 Autumn Block 4 (Fractions B) Step 3 teaching slides, worksheet, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: big fraction bars, the shaded parts shared into dashed rings (the numerator
is shared, the denominator stays). The CCSS test type (unit fraction ÷ whole number, 1/9 ÷ 3, and its word problem)
is added: every part is split into equal smaller parts.
Built by year batch yb37 in the new design (warm4, intros, tools, test formats, work grids)."""
from defs._yb37 import (_gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, tf_rows, warm_guide, big_boxes, finish,
                        frac_bar)
from defs._yb37_g5 import share_bar, split_bar
import svg

L = dict(
    id="G5_Divide_a_fraction_by_an_integer", warm_h=30, check_h=46,
    tools=["fractionbar", "barmodel", "multchart", "grid"],
    grade="Grade 5",
    title="Divide a fraction by an integer",
    ican="I can divide a fraction by a whole number.",
    ccss="5.NF.B.7",
    wrm="WRM Year 6 · Autumn Block 4 · Step 3",
    student_intro="In this lesson we will share a fraction into equal parts and divide a fraction by a whole number.",
    warm4=[
        calc("56 ÷ 7 =", "8", "Divide", "fluency"),
        Wm(f'Find the answer.{big("2/5 × 3 = {F}")}', "6/5 = 1 1/5", "2/5 × 3 = ___", "Fractions", "last week"),
        Wm(f'Find 3n + 2<br>when n = 4.{big("{B}")}', "14", "Find 3n + 2 when n = 4.", "Algebra", "last month"),
        calc("4.7 × 100 =", "470", "Decimals", "last term"),
    ],
    prereq=[
        dict(q=big("6 ÷ 3 = {B}"), a="2", slide="6 ÷ 3 = ___", calc=False),
        dict(q=f'Share 6 sevenths<br>between 2.{big("{B} sevenths")}', a="3 sevenths", slide="Share 6 sevenths between 2. How many sevenths each?"),
        dict(q=f'What fraction is shaded?{vis(frac_bar(5, 3, w=220, h=40))}{big("{F}")}', a="3/5", slide="A bar has 5 equal parts. 3 are shaded. What fraction is shaded?"),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: how many parts"), ("denominator", "the bottom number: how many equal parts in the whole"),
               ("integer", "a whole number, like 2, 3 or 4")],
        svg=share_bar(7, 6, 2, ans=True),
        rule="Share the shaded parts. Divide the numerator. The denominator stays the same: 6/7 ÷ 2 = 3/7. If the numerator does not share, split every part: 1/9 ÷ 3 = 1/27.",
        stem="___ ___ths shared between ___ is ___ ___ths each.",
    ),
    ido=[
        dict(wide=True, prompt="Share 6/7 between 2. Look at the bar.", svg=share_bar(7, 6, 2, ans=True),
             work=fr("6/7 ÷ 2 = {F}"), a="3/7"),
        dict(wide=True, prompt="Share 8/9 between 4. Look at the bar.", svg=share_bar(9, 8, 4, ans=True),
             work=fr("8/9 ÷ 4 = {F}"), a="2/9"),
        dict(wide=True, prompt="1 ninth will not share into 3. Split every part into 3.", svg=split_bar(9, 1, 3, pick=1),
             work=fr("1/9 ÷ 3 = {F}"), a="1/27"),
    ],
    wedo=[
        dict(prompt="Share the shaded parts between 3.", svg=share_bar(10, 9, 3, w=440), work=fr("9/10 ÷ 3 = {F}"), a="3/10"),
        dict(prompt="Tiny says: “8/16 ÷ 4 = 2/4.” Is Tiny right? Explain.",
             work=yes_no() + lines(1), a="No. The denominator stays the same: 8/16 ÷ 4 = 2/16."),
        dict(prompt="Split every part into 2.", svg=split_bar(4, 1, 2, pick=1, w=440), work=fr("1/4 ÷ 2 = {F}"), a="1/8"),
        dict(prompt="A ribbon is 6/8 m long. Sara cuts it into 3 equal pieces. How long is each piece?",
             work=fr("6/8 ÷ 3 = {F} m"), a="2/8 m"),
    ],
    youdo=[
        dict(stars=1, prompt="Share the shaded parts between 2.", svg=share_bar(5, 4, 2, w=440), work=fr("4/5 ÷ 2 = {F}"), a="2/5"),
        dict(stars=1, prompt="Find the answer.", work=fr("6/11 ÷ 3 = {F}"), a="2/11"),
        dict(stars=1, prompt="Find the answers.", work=frs("12/13 ÷ 4 = {F}", "10/17 ÷ 5 = {F}"), a="3/13. 2/17."),
        dict(stars=2, prompt="Split every part. Find the answers.", svg=split_bar(5, 1, 2, pick=1, w=440),
             work=frs("1/5 ÷ 2 = {F}", "1/9 ÷ 3 = {F}"), a="1/10. 1/27."),
        dict(stars=2, prompt="Which is 8/9 ÷ 2? Circle one.", work=mc(["4/9", "4/18", "16/9", "6/9"]), a="a) 4/9"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("6/7 ÷ 3 = 2/7", "8/12 ÷ 4 = 2/3", "1/3 ÷ 2 = 1/6"), a="True. False (2/12). True."),
        dict(stars=3, prompt="Ali has 5/9 of a pizza. He cuts it into 3 equal pieces. What fraction of the whole pizza is each piece?",
             work=fr("{F} of the pizza"), a="5/27 (5/9 ÷ 3: split every ninth into 3)"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A jug has 8/10 of a liter of juice. Omar drinks 2/10 of a liter. He shares the rest equally into 3 cups. How much juice is in each cup?",
             a="8/10 − 2/10 = 6/10. 6/10 ÷ 3 = 2/10 of a liter in each cup."),
    ],
    exit=[
        dict(wide=True, prompt="Find the answer.", work=fr("6/7 ÷ 3 = {F}"), a="2/7"),
        dict(wide=True, prompt="Find the answer.", work=fr("1/9 ÷ 3 = {F}"), a="1/27"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 3 · Divide a fraction by an integer"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To divide a fraction by an integer, share the parts: “6 sevenths shared between 2 is 3 sevenths each”, so the numerator is divided and the denominator stays the same.</p>
<div class="dnm"><b>Do not miss:</b> the parts do not change size when we share them, so the denominator stays. When the numerator will not share (1/9 ÷ 3), split every part into 3: 1/27.</div>
<h4>Key model</h4><p>A fraction bar with the shaded parts shared into rings.</p>
<h4>Avoid</h4><p>Dividing the denominator too (8/16 ÷ 4 = 2/4). A rule with no bar.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), fraction × integer (last week), algebra (last month), × 100 with decimals (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>6 ÷ 3 = 2.</li><li>6 sevenths shared between 2 is 3 sevenths.</li><li>A bar with 3 of 5 parts shaded is 3/5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name a fraction on a bar, reteach numerator and denominator with fraction strips first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many parts</li><li><b>denominator</b> = how many equal parts in the whole</li><li><b>integer</b> = a whole number</li></ul>
<h4>Teacher words</h4><ul><li>“Share the shaded parts. How many in each ring?”</li><li>“Did the parts change size? So does the denominator change?”</li></ul>
<h4>Routine</h4><p>Read the fraction → shade it → share the shaded parts into rings → count one ring → write the fraction.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6/7 ÷ 2 = 3/7 with rings.</li><li>8/9 ÷ 4 = 2/9.</li><li>1/9 ÷ 3: 1 part will not share, so split every part into 3: 1/27.</li></ol>
<h4>Watch for</h4><ul><li><b>Dividing the denominator:</b> “Did the parts get bigger? Count the parts in the whole.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A shares the parts on the bar. B says the stem “___ ___ths shared between ___ is ___ ___ths each.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Tiny's 2/4:</b> “Draw 8/16. Share it into 4. Each ring has 2 sixteenths.”</li></ul>
<h4>If stuck</h4><p>Share real fraction strips or counters labeled “1/7”.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on every desk. The juice problem has grid paper: write both steps.</p>
<h4>Skip if overloaded</h4><p>Protect: share the numerator, keep the denominator. Leave Ali's pizza and the juice problem (★★★) until sharing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6/7 ÷ 3 = 2/7: divides the numerator, keeps the denominator.</li><li>1/9 ÷ 3 = 1/27: splits every part.</li></ul>
<h4>Show call</h4><p>Show Tiny's 8/16 ÷ 4 = 2/4. “Do you agree? Use the bar to prove it.” (2/16.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ ___ths shared between ___ is ___ ___ths each.” “The denominator stays the same because the parts are the same size.”</p><h4>Support</h4><p>Fraction strips, a bar drawn on grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction strips for box 2; grid paper for boxes 3 and 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: numerator, denominator and integer.",
                       point="Sharing a fraction shares its parts. The parts stay the same size, so the denominator stays the same.",
                       ell="Point to the top number: “numerator”. The bottom: “denominator”. Students echo. Frame: “___ sevenths shared between ___ is ___ sevenths.”",
                       student="“6 sevenths shared between 2 is 3 sevenths each.” Choral, partner, alone.",
                       tier2="Real fraction strips: 6 pieces labeled 1/7; deal them into 2 piles.",
                       watch="Students who divide both numbers. Response: “Did the parts change size? Count the parts in the whole.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we divide 6 by 3.", point="6 shared into 3 groups is 2 in each group.", say="“Share 6 into 3 groups.”",
        ell="Frame: “6 ÷ 3 = 2.”", tier2="6 counters in 3 groups.", watch="Writing 3. Response: “Count one group.”",
        tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}]),
    _gd(intro="In this problem we share 6 sevenths.", point="Sevenths share like any objects: 6 sevenths ÷ 2 = 3 sevenths.",
        say="“6 eggs shared between 2 is 3 eggs. 6 sevenths shared between 2 is?”", ell="Frame: “6 sevenths shared between 2 is ___ sevenths.”",
        tier2="6 strips labeled 1/7; deal into 2 piles.", watch="Writing 3 fourteenths. Response: “Each piece is still a seventh.”",
        tools=[{"k": "fractionbar", "den": 7, "shaded": 6}]),
    _gd(intro="In this problem we name the shaded fraction.", point="3 of 5 equal parts are shaded: 3/5.", say="“How many equal parts? How many shaded?”",
        ell="Frame: “___ out of ___ parts are shaded.”", tier2="Touch and count the parts.", watch="Writing 3/2 (shaded over not shaded). Response: “The denominator is all the parts.”",
        stuck="Gate: if naming fractions is not secure, reteach with fraction strips first.", tools=[{"k": "fractionbar", "den": 5, "shaded": 3}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we share 6 sevenths between 2.", point="Each ring holds 3 sevenths. The parts did not change size, so the denominator stays 7.",
        steps="1. Shade 6 of 7 parts. 2. Share them into 2 rings. 3. Count one ring: 3 sevenths. 4. 6/7 ÷ 2 = 3/7.",
        say="“Each ring has 3 parts. What is each part? A seventh.”", student="“6 sevenths shared between 2 is 3 sevenths each.”",
        ell="Point: numerator, denominator. Students echo.", tier2="Deal 6 strips labeled 1/7 into 2 piles.",
        watch="Writing 3/3.5. Response: “The whole still has 7 parts. Only the shaded parts are shared.”",
        tools=[{"k": "fractionbar", "den": 7, "shaded": 6}]),
    _gd(intro="In this problem we share 8 ninths between 4.", point="8 ninths ÷ 4 = 2 ninths: divide the numerator, keep the denominator.",
        steps="1. Shade 8 ninths. 2. Make 4 rings. 3. Each ring: 2 ninths. 4. 8/9 ÷ 4 = 2/9.",
        say="“What changes? The numerator. What stays? The denominator.”", student="“8 ninths shared between 4 is 2 ninths each.”",
        ell="Frame: “The numerator is divided. The denominator stays the same.”", tier2="Cover the bar; count one ring only.",
        watch="Writing 2/9 ÷ 4 = 2/2. Response: “The whole bar is still 9 parts.”", tools=[{"k": "fractionbar", "den": 9, "shaded": 8}]),
    _gd(intro="In this problem we divide 1 ninth by 3.", point="1 part cannot share into 3, so split every part into 3. Now the whole has 27 parts: 1/9 ÷ 3 = 1/27.",
        steps="1. 1 ninth will not share into 3. 2. Split every ninth into 3 smaller parts. 3. Count all the parts: 27. 4. One small part is 1/27.",
        say="“We split every part, so all the parts stay equal.”", student="“1 ninth divided by 3 is 1 twenty-seventh.”",
        ell="Teach “split” with a gesture: cut with your hand.", tier2="Fold a ninth strip into 3.",
        watch="Writing 1/3. Response: “How many small parts in the whole bar? 9 × 3.”", tools=[{"k": "fractionbar", "den": 27, "shaded": 1}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we share 9 tenths between 3.", point="9 tenths ÷ 3 = 3 tenths.", say="“How many tenths in each ring?”",
        ell="Frame: “9 tenths shared between 3 is ___ tenths.”", tier2="Draw the 3 rings with a finger first.",
        watch="Writing 3/3. Response: “Each part is still a tenth.”", tools=[{"k": "fractionbar", "den": 10, "shaded": 9}]),
    _gd(intro="In this problem we check Tiny's answer.", point="Tiny divided the denominator too. The parts stay sixteenths: 2/16.",
        say="“Draw 8 sixteenths. Share into 4. What is in each ring?”", student="“Tiny is not right because the parts are still sixteenths.”",
        ell="Frame: “Tiny is not right because ___.”", tier2="Fraction bar of 16; share 8 parts into 4 rings.",
        watch="Agreeing because 2/4 looks neat. Response: “2/4 is a half. Is a quarter of 8/16 a half?”", tools=[{"k": "fractionbar", "den": 16, "shaded": 8}]),
    _gd(intro="In this problem we divide 1 quarter by 2.", point="Split every quarter into 2: the whole has 8 parts, so 1/4 ÷ 2 = 1/8.",
        say="“Split every part, not only the shaded one.”", ell="Gesture: cut each part in half.", tier2="Fold a paper strip into 4, then fold again.",
        watch="Splitting only the shaded part and writing 1/5. Response: “The parts must be equal. Split them all.”", tools=[{"k": "fractionbar", "den": 8, "shaded": 1}]),
    _gd(intro="In this problem we cut a ribbon into equal pieces.", point="6 eighths shared into 3 pieces is 2 eighths each: 2/8 m.",
        say="“Cut into 3 equal pieces: share by 3.”", ell="Pre-teach “ribbon” and “pieces”. Frame: “Each piece is ___ m.”",
        tier2="Bar of 8 parts, 6 shaded; draw 3 rings.", watch="Writing 6/24 m. Response: “Is each piece smaller than an eighth? Look at the bar.”",
        tools=[{"k": "barmodel", "mode": "share", "total": "6/8", "groups": 3, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we share 4 fifths between 2.", point="★ 4 fifths ÷ 2 = 2 fifths.",
        steps="1. Draw 2 rings on the shaded parts. 2. Count one ring. 3. Keep the denominator: 2/5.",
        tell="“Share the shaded parts. The denominator stays.”", ell="Frame: “4 fifths shared between 2 is ___ fifths.”",
        tier2="Fraction strips: 4 fifths.", watch="Writing 2/2.5. Response: “The whole is still 5 parts.”", tools=[{"k": "fractionbar", "den": 5, "shaded": 4}]),
    _gd(intro="In this problem we divide 6 elevenths by 3.", point="★ 6 elevenths ÷ 3 = 2 elevenths.",
        steps="1. Divide the numerator: 6 ÷ 3 = 2. 2. Keep the denominator: 11. 3. Write 2/11.",
        tell="“Only the numerator is divided.”", ell="Frame: “6 elevenths shared between 3 is ___ elevenths.”",
        tier2="Draw a bar of 11 parts on the grid.", watch="Writing 2/33. Response: “Does 6 share into 3? Then keep the elevenths.”",
        tools=[{"k": "fractionbar", "den": 11, "shaded": 6}]),
    _gd(intro="In this problem we divide 2 fractions.", point="★ 12 thirteenths ÷ 4 = 3 thirteenths; 10 seventeenths ÷ 5 = 2 seventeenths.",
        steps="1. Divide the numerator. 2. Keep the denominator. 3. Check: 3 × 4 = 12.",
        tell="“Check by multiplying back.”", ell="Read each one aloud first.", tier2="Multiplication chart for the facts.",
        watch="Dividing the denominator. Response: “Did the parts change size?”", tools=[{"k": "multchart", "hit": [3, 4]}]),
    _gd(intro="In this problem we split every part to divide unit fractions.", point="★★ The numerator 1 will not share, so split every part: 1/5 ÷ 2 = 1/10; 1/9 ÷ 3 = 1/27.",
        steps="1. Split every part into the integer. 2. Count the small parts in the whole: 5 × 2 = 10. 3. One small part: 1/10.",
        tell="“1 will not share. Split every part.”", ell="Frame: “I split every part into ___. Now there are ___ parts.”",
        tier2="Fold a fifth strip in half.", watch="Writing 1/5 ÷ 2 = 1/3 or 2/5. Response: “Is the answer smaller than a fifth? It must be.”",
        tools=[{"k": "fractionbar", "den": 10, "shaded": 1}]),
    _gd(intro="In this problem we choose the right answer.", point="★★ 8 ninths ÷ 2 = 4 ninths. 4/18 divides the numerator and doubles the denominator.",
        steps="1. Divide the numerator: 8 ÷ 2 = 4. 2. Keep 9. 3. Circle a.",
        tell="“Look out: 16/9 is bigger. Dividing makes it smaller.”", ell="Read the 4 choices aloud.", tier2="Bar of 9 with 8 shaded; share into 2.",
        watch="Circling 16/9 (multiplied). Response: “Sharing makes each share smaller.”", tools=[{"k": "fractionbar", "den": 9, "shaded": 8}]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 6/7 ÷ 3 = 2/7 is true; 8/12 ÷ 4 is 2/12, not 2/3; 1/3 ÷ 2 = 1/6 is true.",
        steps="1. Divide the numerator. 2. Keep the denominator (or split every part). 3. Same: True. Not the same: False.",
        tell="“Watch for a denominator that was divided.”", ell="Teach True = right, False = not right.", tier2="Check one line at a time with a bar.",
        watch="Calling 8/12 ÷ 4 = 2/3 true. Response: “Are the parts still twelfths?”", tools=[{"k": "fractionbar", "den": 12, "shaded": 8}]),
    _gd(intro="In this problem we share a pizza fraction into 3 pieces.", point="★★★ 5 does not share into 3, so split every ninth into 3: 5/9 ÷ 3 = 5/27 of the whole pizza.",
        steps="1. Write 5/9 ÷ 3. 2. 5 will not share into 3: split every ninth into 3. 3. The whole has 27 parts. 4. Each piece is 5/27.",
        tell="“The question asks for a fraction of the whole pizza.”", ell="Pre-teach “pizza” and “pieces”. Frame: “Each piece is ___ of the pizza.”",
        tier2="Bar of 9; split every part into 3 on the grid.", watch="Writing 5/3. Response: “Is each piece bigger than the whole pizza? Split the parts.”",
        reveals="Divides any fraction by splitting every part.", tools=[{"k": "fractionbar", "den": 27, "shaded": 5}]),
    _gd(intro="In this problem we solve a 2-step juice problem.", point="★★★ Step 1: 8/10 − 2/10 = 6/10 left. Step 2: 6/10 ÷ 3 = 2/10 of a liter in each cup.",
        steps="1. Find what is left: subtract. 2. Share it into 3 cups: divide the numerator. 3. Write the unit: liter.",
        tell="“There are 2 steps. Write each step on the grid.”", ell="Pre-teach “jug”, “cup”, “the rest”. Frame: “First I ___. Then I ___.”",
        tier2="Bar of 10 on the grid: shade 8, cross out 2, ring the rest into 3.", watch="Dividing 8/10 by 3. Response: “Omar drank some first. What is left?”",
        reveals="Plans 2 steps. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": "6/10", "groups": 3, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we divide 6 sevenths by 3.", point="6 sevenths ÷ 3 = 2 sevenths.", reveals="Divides the numerator, keeps the denominator.",
        ell="Read it aloud.", tier2="Allow fraction strips.", watch="Writing 2/21 or 6/21. Note it; reteach sharing the parts."),
    _gd(intro="In this problem we divide 1 ninth by 3.", point="Split every ninth into 3: 1/27.", reveals="Divides a unit fraction by splitting every part.",
        ell="Read it aloud. Point to the box.", tier2="Allow fraction strips.", watch="Writing 1/3 or 3/9. Note it; reteach splitting every part."),
]): p["guide"] = g
L["ido"].pop(1)  # 8/9 ÷ 4 is the same move as 6/7 ÷ 2; the sharing is practised in We Do 1 and You Do 1 to 3 (5-page cap)
L["wedo"].pop(3)  # the ribbon story is the same move as Ali's pizza (You Do) and the juice problem
L["youdo"][6], L["youdo"][7] = L["youdo"][7], L["youdo"][6]   # the 2-step juice problem keeps its grid on the sheet
big_boxes(L)
finish(L)

# warm-up slide text and answers go to the player as raw text: fractions in words, never a slash (Tim, 24 Nov)
from defs._yb24 import fwords as _fw
for _w in L["warm4"]:
    _w["slide"], _w["a"] = _fw(_w["slide"]), _fw(_w["a"])
