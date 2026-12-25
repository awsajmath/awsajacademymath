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
        Wm(f'Find 3 × 4 + 2.{big("{B}")}', "14", "Find 3 × 4 + 2.", "Order of operations", "last month"),   # off-grade audit 27 Nov: was 3n + 2 when n = 4 (letters are 6.EE.A.2)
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
        dict(prompt="Asma says: “8/16 ÷ 4 = 2/4.” Is Asma right? Explain.",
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
             prompt="A pitcher has 8/10 of a liter of juice. Omar drinks 2/10 of a liter. He shares the rest equally into 3 cups. How much juice is in each cup?",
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
<h4>Watch for</h4><ul><li><b>Asma's 2/4:</b> “Draw 8/16. Share it into 4. Each ring has 2 sixteenths.”</li></ul>
<h4>If stuck</h4><p>Share real fraction strips or counters labeled “1/7”.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on every desk. The juice problem has grid paper: write both steps.</p>
<h4>Skip if overloaded</h4><p>Protect: share the numerator, keep the denominator. Leave Ali's pizza and the juice problem (★★★) until sharing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6/7 ÷ 3 = 2/7: divides the numerator, keeps the denominator.</li><li>1/9 ÷ 3 = 1/27: splits every part.</li></ul>
<h4>Show call</h4><p>Show Asma's 8/16 ÷ 4 = 2/4. “Do you agree? Use the bar to prove it.” (2/16.)</p>""",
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
    _gd(intro="In this problem we check Asma's answer.", point="Asma divided the denominator too. The parts stay sixteenths: 2/16.",
        say="“Draw 8 sixteenths. Share into 4. What is in each ring?”", student="“Asma is not right because the parts are still sixteenths.”",
        ell="Frame: “Asma is not right because ___.”", tier2="Fraction bar of 16; share 8 parts into 4 rings.",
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
        tell="“There are 2 steps. Write each step on the grid.”", ell="Pre-teach “pitcher”, “cup”, “the rest”. Frame: “First I ___. Then I ___.”",
        tier2="Bar of 10 on the grid: shade 8, cross out 2, ring the rest into 3.", watch="Dividing 8/10 by 3. Response: “Omar drank some first. What is left?”",
        reveals="Plans 2 steps. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": "6/10", "groups": 3, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we divide 6 sevenths by 3.", point="6 sevenths ÷ 3 = 2 sevenths.", reveals="Divides the numerator, keeps the denominator.",
        ell="Read it aloud.", tier2="Allow fraction strips.", watch="Writing 2/21 or 6/21. Note it; reteach sharing the parts.", tools=[{"k": "fractionbar", "den": 7, "shaded": 6}]),
    _gd(intro="In this problem we divide 1 ninth by 3.", point="Split every ninth into 3: 1/27.", reveals="Divides a unit fraction by splitting every part.",
        ell="Read it aloud. Point to the box.", tier2="Allow fraction strips.", watch="Writing 1/3 or 3/9. Note it; reteach splitting every part.", tools=[{"k": "fractionbar", "den": 27, "shaded": 1}]),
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


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


FB = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k, "bars": 1}


def SH(n, d, k):
    """support: n/d ÷ k where k divides n (share the parts)."""
    return _sup([f"Lay out {n} fraction strip pieces labeled 1/{d}.", f"Deal them into {k} equal piles.", f"Each pile: {n // k} pieces of 1/{d}, so {n // k}/{d}."],
                [f"Bar of {d} parts, {n} shaded.", f"Ring the shaded parts into {k} equal groups. Count one ring."],
                f"“We share the parts. Each part is still 1/{d}, so the denominator stays {d}.”", [FB(d, n), {"k": "equalgroups", "groups": k, "each": n // k, "total": n, "item": f"{d}ths"}])


def SP(n, d, k):
    """support: n/d ÷ k where k does not divide n (split every part)."""
    return _sup([f"Fold a paper strip into {d} equal parts. Shade {n}.", f"Fold again so every part is split into {k}.", f"Count all the small parts: {d * k}. Our share is {n} of them."],
                [f"Bar of {d}; draw dashed lines to split every part into {k}.", f"Each share is {n} small parts out of {d * k}."],
                f"“We split every part, so all the parts stay equal. The whole has {d} × {k} = {d * k} parts.”", [FB(d, n), FB(d * k, n)])


_cards("prereq", [
    _sup(["Take 6 counters.", "Share them into 3 groups.", "2 in each group."], ["Bar of 6 in 3 equal parts."], "“Sharing makes equal groups.”",
         [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}]),
    SH(6, 7, 2),
    _sup(["Use a fraction strip of 5 parts.", "Shade 3 parts.", "3 parts out of 5: 3/5."], ["Count the shaded parts (top) and all the parts (bottom)."],
         "“The denominator counts all the equal parts. The numerator counts the shaded ones.”", [FB(5, 3)]),
])
_cards("ido", [SH(6, 7, 2), SP(1, 9, 3)])
_cards("wedo", [SH(9, 10, 3),
                _sup(["Lay out 8 pieces labeled 1/16.", "Deal them into 4 piles: 2 each.", "Each pile is 2 sixteenths, not 2 quarters."],
                     ["Bar of 16, 8 shaded, ringed into 4 groups of 2."], "“The parts did not change size. They are still sixteenths.”", [FB(16, 8), FB(4, 2)]),
                SP(1, 4, 2)])
_cards("youdo", [SH(4, 5, 2), SH(6, 11, 3),
                 _sup(["12 pieces of 1/13 into 4 piles: 3 each.", "10 pieces of 1/17 into 5 piles: 2 each."], ["Bar of 13 with 12 shaded in 4 rings; bar of 17 with 10 shaded in 5 rings."],
                      "“Divide the number of parts. The size of the parts stays.”", [FB(13, 12), FB(17, 10)]),
                 _sup(["Fold a fifth strip in half: 1/5 ÷ 2. The whole now has 10 parts: 1/10.", "Fold a ninth strip in 3: the whole has 27 parts: 1/27."],
                      ["Bar of 5 split into 2s; bar of 9 split into 3s."], "“1 part will not share. Split every part.”", [FB(10, 1), FB(27, 1)]),
                 SH(8, 9, 2),
                 _sup(["Check each line with fraction strips.", "6/7 ÷ 3: 6 pieces into 3 piles: 2/7.", "8/12 ÷ 4: 8 pieces into 4 piles: 2/12, not 2/3.", "1/3 ÷ 2: split every third: 1/6."],
                      ["Draw a bar for each line and ring the shares."], "“Look at the parts: did they change size?”", [FB(7, 6), FB(12, 8), FB(6, 1)]),
                 SP(5, 9, 3),
                 _sup(["Pour 8 tenths: 8 pieces labeled 1/10.", "Take away 2 for Omar: 6 left.", "Deal the 6 into 3 cups: 2/10 each."],
                      ["Bar of 10: shade 8, cross out 2, ring the 6 into 3 groups."], "“First find what is left. Then share it.”",
                      [FB(10, 8), {"k": "barmodel", "mode": "share", "total": "6/10", "groups": 3, "each": "?", "answer": "2/10"}])])
_cards("exit", [SH(6, 7, 3), SP(1, 9, 3)])

L["warm4_guides"] = [
    _gd(intro="In this box we use a division fact.", steps=["Think: 7 × ? = 56.", "7 × 8 = 56.", "So 56 ÷ 7 = 8."], point="Division undoes multiplication: 56 shared into 7 groups.",
        ell="Frame: “56 divided by 7 is ___.”", tier2="Multiplication chart: column 7, find 56.", watch="Writing 9 or 7.", tools=[{"k": "multchart", "col": 7}],
        support=dict(concrete=["Take 56 counters.", "Make rows of 7.", "Count the rows: 8."], visual=["Array 8 rows of 7."], say="“How many 7s make 56?”",
                     tools=[{"k": "array", "rows": 8, "cols": 7, "showTotal": True}])),
    _gd(intro="In this box we multiply a fraction by 3.", steps=["2 fifths × 3 is 2 fifths + 2 fifths + 2 fifths.", "6 fifths.", "5 fifths make 1 whole: 1 and 1 fifth."],
        point="Multiplying a fraction by a whole number is repeated adding of the same parts.", ell="Frame: “3 groups of 2 fifths is ___ fifths.”",
        tier2="3 bars of fifths, 2 shaded on each.", watch="Writing 6/15 (multiplying the denominator).", tools=[FB(5, 2), {"k": "mixedfrac", "num": 6, "den": 5}],
        support=dict(concrete=["Make 3 groups of 2 fifth pieces.", "Count: 6 fifths.", "Fill 1 whole bar with 5 of them: 1 and 1 fifth."],
                     visual=["Number line 0 to 2 in fifths: 3 jumps of 2 fifths."], say="“The parts are still fifths. We have 6 of them.”",
                     tools=[{"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0, 0.4, ""], [0.4, 0.8, ""], [0.8, 1.2, ""]]}, {"k": "mixedfrac", "num": 6, "den": 5}])),
    _gd(intro="In this box we work out 3 × 4 + 2.", steps=["Multiply first: 3 × 4 = 12.", "Then add: 12 + 2 = 14.", "Write 14."], point="Multiply before you add (order of operations).",
        ell="Frame: “3 times 4, plus 2, is ___.”", tier2="Draw 3 groups of 4 and 2 more.", watch="Writing 18 (3 × 6: added first). Response: “Multiply first.”",
        tools=[{"k": "functionmachine", "input": 4, "rules": ["× 3", "+ 2"], "output": "?", "answer": 14}],
        support=dict(concrete=["Make 3 bags of 4 cubes.", "Add 2 loose cubes.", "Count: 14."], visual=["Bar model: 4 | 4 | 4 | 2."],
                     say="“3 groups of 4 is 12. 2 more is 14.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 4, 4, 2], "answer": 14}])),
    _gd(intro="In this box we multiply a decimal by 100.", steps=["× 100 makes every digit 100 times bigger.", "4 ones become 4 hundreds; 7 tenths become 7 tens.", "470."],
        point="Each digit moves 2 places to the left on the place value chart because it is worth 100 times as much.", ell="Frame: “4.7 times 100 is ___.”",
        tier2="Place value chart with arrows.", watch="Writing 4.700 or 47.", tools=[{"k": "pvchart", "cols": ["H", "T", "O", "t"], "digits": 4.7}],
        support=dict(concrete=["Show 4.7 with counters: 4 ones, 7 tenths.", "× 10: swap each counter for one in the next column left (47).", "× 10 again: 470."],
                     visual=["Place value chart: arrows 2 columns left for each digit."], say="“Every digit is worth 100 times as much. The ones place is empty, so we write 0 there.”",
                     tools=[{"k": "pvchart", "cols": ["H", "T", "O", "t"], "digits": 4.7}, {"k": "pvchart", "cols": ["H", "T", "O", "t"], "digits": 470}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionbar paperfold equalgroups barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 7, "area": 56, "answer": 8}],
        [{"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1}, {"k": "mixedfrac", "num": 6, "den": 5}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 2}}],
        [{"k": "functionmachine", "input": 4, "rules": ["× 3", "+ 2"], "output": "?", "answer": 14}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 4, 4, 2], "answer": 14}, {"k": "ruletable", "rule": "× 3 + 2", "inputs": [4, 5, 6, 7]}],
        [{"k": "pvchart", "cols": ["H", "T", "O", "t"], "digits": 4.7}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.7]}, {"k": "base10", "a": "4.7", "op": "show", "whole": "flat"}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}],
        [{"k": "fractionbar", "den": 7, "shaded": 6}, {"k": "paperfold", "shape": "strip", "parts": 7, "shade": 6}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "7ths"}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 7, "shaded": 6}, {"k": "paperfold", "shape": "strip", "parts": 7, "shade": 6}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "7ths"}],
        [{"k": "fractionbar", "den": 27, "shaded": 1}, {"k": "fractionstrips", "dens": [1, 9, 27], "shade": {"27": 1, "9": 1}}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 10, "shaded": 9}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 9}, {"k": "equalgroups", "groups": 3, "each": 3, "total": 9, "item": "10ths"}],
        [{"k": "fractionbar", "den": 16, "shaded": 8}, {"k": "fractionstrips", "dens": [1, 4, 16], "shade": {"16": 8, "4": 2}}],
        [{"k": "fractionbar", "den": 8, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 8, "shade": 1}, {"k": "fractionstrips", "dens": [1, 4, 8], "shade": {"8": 1, "4": 1}}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 4}, {"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "5ths"}],
        [{"k": "fractionbar", "den": 11, "shaded": 6}, {"k": "paperfold", "shape": "strip", "parts": 11, "shade": 6}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "11ths"}],
        [{"k": "fractionbar", "den": 13, "shaded": 12, "bars": 1}, {"k": "multchart", "hit": [3, 4]}, {"k": "fractionstrips", "dens": [1, 13, 17], "shade": {"13": 12, "17": 10}}],
        [{"k": "fractionbar", "den": 10, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "fractionstrips", "dens": [1, 10, 27], "shade": {"10": 1, "27": 1}}],
        [{"k": "fractionbar", "den": 9, "shaded": 8}, {"k": "paperfold", "shape": "strip", "parts": 9, "shade": 8}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8, "item": "9ths"}],
        [{"k": "fractionbar", "den": 12, "shaded": 8}, {"k": "paperfold", "shape": "strip", "parts": 12, "shade": 8}, {"k": "fractionstrips", "dens": [1, 6, 7, 12], "shade": {"12": 8, "7": 6, "6": 1}}],
        [{"k": "barbuilder", "target": {"mode": "share", "total": "6/10", "groups": 3, "each": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": "6/10", "groups": 3, "each": "?"}, {"k": "fractionbar", "den": 9, "shaded": 5, "bars": 1}],
        [{"k": "barbuilder", "target": {"mode": "share", "total": "6/10", "groups": 3, "each": "?", "answer": "2/10", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": "6/10", "groups": 3, "each": "?", "answer": "2/10"}, {"k": "fractionbar", "den": 27, "shaded": 5}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 7, "shaded": 6}, {"k": "paperfold", "shape": "strip", "parts": 7, "shade": 6}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "7ths"}],
        [{"k": "fractionbar", "den": 27, "shaded": 1}, {"k": "fractionstrips", "dens": [1, 9, 27], "shade": {"27": 1, "9": 1}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 7}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "digits": "5", "cols": ["O"]}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "jumps": [[0, 0.4, ""], [0.4, 0.8, ""], [0.8, 1.2, ""]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 4, 4, 2], "answer": 14}, {"k": "functionmachine", "input": 4, "rules": ["× 3", "+ 2"], "output": "?", "answer": 14}),
        ({"k": "pvchart", "cols": ["H", "T", "O", "t"], "digits": 4.7}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.7]}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}),
        ({"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 9, "shade": 1}, {"k": "fractionbar", "den": 9, "shaded": 1, "bars": 1}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 9}}, {"k": "fractionbar", "den": 10, "shaded": 9, "bars": 1}),
        ({"k": "pvchart", "digits": "16", "cols": ["T", "O"]}, {"k": "fractionbar", "den": 16, "shaded": 8, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 4}}, {"k": "fractionbar", "den": 5, "shaded": 4, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 11], "shade": {"11": 6}}, {"k": "fractionbar", "den": 11, "shaded": 6, "bars": 1}),
        ({"k": "pvchart", "digits": "13", "cols": ["T", "O"]}, {"k": "fractionbar", "den": 13, "shaded": 12, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 8}}, {"k": "fractionbar", "den": 9, "shaded": 8, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 6, 7, 12], "shade": {"7": 6, "12": 8, "6": 1}}, {"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 9, "shade": 5}, {"k": "barmodel", "mode": "share", "total": "6/10", "groups": 3, "each": "?"}),
        ({"k": "barmodel", "mode": "share", "total": "6/10", "groups": 3, "each": "?", "answer": "2/10"}, {"k": "fractionbar", "den": 10, "shaded": 8, "bars": 1}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 6}}, {"k": "fractionbar", "den": 7, "shaded": 6, "bars": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 9, "shade": 1}, {"k": "fractionbar", "den": 9, "shaded": 1, "bars": 1}),
    ],
})
