"""G3 · Convert improper fractions to mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: fraction
counters grouped into wholes (a ring round each full group), bars (one bar for each whole), a number line in fourths,
division with a remainder, and stacked-fraction sentences with write-in boxes (FR toolkit in
defs/g3_add_fractions_and_mixed_numbers.py). Built new by year batch yb30 in the new design. The G4 lesson with the
same title (WRM Y5) has its own numbers; this one follows WRM Y4."""
import svg
from lessons import BOX, lines, yes_no, _gd
from defs._g4_fractions import row
from defs.g3_add_fractions_and_mixed_numbers import (EQ, TF, MC, STORY, SAYS, NL, BARS, M, pic, _frac, _wr, ntool, fbar,
                                                     INK, BLUE)
from defs._g4_fractions import row
side = lambda *s: row(*s, gap=44)
from defs._yb30 import add_intros, add_tools, calc, big_boxes, warm_text, warm_guide, fix_prompts, fr

PURPLE = "#7b4fa8"
CNT = {3: "#F6C445", 4: "#7FB3E0", 5: "#E9A6C8", 6: "#8BC98A"}


def GROUPS(d, n, ring=True, r=30, gap=8, sep=34, per=None):
    """n fraction counters, each labeled 1 over d, in groups of d (one group = 1 whole). ring=True draws a ring round
    each full group (the model); ring=False leaves the grouping for students to circle."""
    ng = -(-n // d)
    per = per or max(1, min(ng, 12 // d if d <= 6 else 1))
    gw = d * 2 * r + (d - 1) * gap
    body = ""
    for g in range(ng):
        gx = 14 + (g % per) * (gw + sep)
        gy = 14 + (g // per) * (2 * r + 34)
        k = min(d, n - g * d)
        if ring and k == d:
            body += (f'<rect x="{gx - 9}" y="{gy - 9}" width="{gw + 18}" height="{2 * r + 18}" rx="{r + 9}" fill="none" '
                     f'stroke="{PURPLE}" stroke-width="3.4" data-cell="0"/>')
        for i in range(k):
            cx, cy = gx + r + i * (2 * r + gap), gy + r
            body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CNT.get(d, "#F6C445")}" stroke="{INK}" stroke-width="2.2" data-cell="0"/>'
            body += _frac(cx, cy, 1, d, r * 0.62)
    rows = -(-ng // per)
    s = svg._svg(round(28 + min(ng, per) * (gw + sep) - sep), round(28 + rows * (2 * r + 34) - 34), body)
    return s if ring else _wr(s)


def DIV(a, b):
    """a ÷ b = [ ] r [ ]"""
    return EQ(a, "÷", b, "=", None, "r", None)


L = dict(
    id="G3_Convert_improper_fractions_to_mixed_numbers", warm_h=30, check_h=48,
    tools=["fractionbar", "counters", "numberline", "grid"],
    grade="Grade 3",
    title="Convert improper fractions to mixed numbers",
    ican="I can change an improper fraction into a mixed number.",
    ccss="3.NF.A.1, 4.NF.B.3.B",
    wrm="WRM Year 4 · Spring Block 3 · Step 8",
    student_intro="In this lesson we will group the parts into wholes to change an improper fraction into a mixed number.",
    warm4=[
        dict(q=f'Find the total.<div class="vis">{__import__("lessons").notes_svg([10, 5, 5], w=150, h=78)}</div><p class="frame">QR {BOX}</p>', a="QR 20",
             slide="QR 10 + QR 5 + QR 5 = QR ___", strand="Money", when="last term", calc=False),
        dict(q=calc("6 × 8 ="), a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=calc("503 − 278 ="), a="225", slide="503 − 278 = ___", strand="Subtract", when="last term", calc=True),
        dict(q=f'A box has 4 rows of 6 cakes. 5 cakes are sold. How many cakes are left?<p class="frame">{BOX} cakes</p>',
             a="19 cakes (4 × 6 = 24, 24 − 5 = 19)", slide="A box has 4 rows of 6 cakes. 5 cakes are sold. How many cakes are left?",
             strand="Two-step problems", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Circle the mixed number.<div class="vis">{MC([(11, 4), M(2, 3, 4), "7"], fs=44, per=1)}</div>', a="b) 2 and 3 fourths",
             slide="Circle the mixed number: a, b or c?"),
        dict(q=f'Divide. Write the remainder.<div class="vis">{pic(EQ(23, "÷", 5, "=", fs=44), EQ(None, "r", None, fs=44))}</div>', a="4 r 3", slide="23 ÷ 5 = ___ r ___"),
        dict(q=f'How many fifths make 1 whole?<div class="vis">{pic(BARS(5, [5], w=300, h=44), EQ((None, 5), "=", "1", fs=40))}</div>',
             a="5 fifths", slide="How many fifths make 1 whole?"),
    ],
    intro=dict(
        vocab=[("improper fraction", "the numerator is equal to or greater than the denominator"),
               ("mixed number", "a whole number and a fraction"), ("remainder", "what is left over")],
        svg=pic(GROUPS(6, 8, r=26), EQ((8, 6), "=", M(1, 2, 6), fs=40)),
        rule="Find how many parts make 1 whole. Group the parts into wholes. The parts left over make the fraction. The denominator stays the same.",
        stem="There are ___ groups, so ___ wholes, and ___ remaining.",
    ),
    ido=[
        dict(wide=True, prompt="Each counter is 1 third. Count the groups of 3 thirds.", svg=pic(GROUPS(3, 10, per=2), EQ((10, 3), "=", M(None, None, 3))),
             work=fr(f"There are {BOX} groups of 3 thirds.") + fr(f"There is {BOX} third remaining."),
             a="3 groups, 1 third remaining: 3 and 1 third"),
        dict(wide=True, prompt="Each bar is 1 whole. Write the mixed number.", svg=side(BARS(4, [15], w=320, h=40), EQ((15, 4), "=", M(None, None, 4))), work="",
             a="3 and 3 fourths"),
        dict(prompt="Divide. Then write the mixed number.", wide=True, svg=row(BARS(5, [17], w=300, h=44), pic(DIV(17, 5), EQ((17, 5), "=", M(None, None, 5))), gap=50), work="",
             a="17 ÷ 5 = 3 r 2, so 3 and 2 fifths"),
    ],
    wedo=[
        dict(wide=True, prompt="Each counter is 1 fifth. Count the groups of 5 fifths.", svg=pic(GROUPS(5, 12, r=28, per=1), EQ((12, 5), "=", M(None, None, 5))),
             work=fr(f"There are {BOX} groups of 5 fifths.") + fr(f"There are {BOX} fifths remaining."),
             a="2 groups, 2 fifths remaining: 2 and 2 fifths"),
        dict(wide=True, prompt="Each bar is 1 whole. Write the mixed number.", svg=side(BARS(6, [13], w=330, h=40), EQ((13, 6), "=", M(None, None, 6))), work="",
             a="2 and 1 sixth"),
        dict(wide=True, prompt="Find the point on the number line. Write the mixed number.",
             svg=side(NL(4, 0, 3, marks={10: (10, 4)}, w=640), EQ((10, 4), "=", M(None, None, 4))), work="", a="2 and 2 fourths"),
        dict(prompt="Amir divides. Is Amir right? Explain why.",
             svg=pic(SAYS("Amir", [(32, 6), "=", M(4, 8, 6)]), EQ((32, 6), "=", M(None, None, 6), fs=40)),
             work=yes_no() + fr("Amir is not right because") + lines(1),
             a="No. 8 sixths is more than 1 whole, so Amir can make 1 more whole. 32 ÷ 6 = 5 r 2, so 5 and 2 sixths."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Circle groups of 3 thirds. Write the mixed number.", svg=pic(GROUPS(3, 7, ring=False), EQ((7, 3), "=", M(None, None, 3))),
             work="", a="2 and 1 third"),
        dict(stars=1, prompt="Circle True or False for each one.",
             svg=TF([(7, 5), "=", M(1, 2, 5)], [(9, 4), "=", M(1, 5, 4)], [(10, 3), "=", M(3, 1, 3)]), work="",
             a="True. False (9 fourths = 2 and 1 fourth). True."),
        dict(stars=1, prompt="Each bar is 1 whole. Write the mixed number.", svg=pic(BARS(3, [11], w=320, h=36), EQ((11, 3), "=", M(None, None, 3))), work="",
             a="3 and 2 thirds"),
        dict(stars=2, prompt="Khadija converts. Is Khadija right? Explain why.",
             svg=pic(SAYS("Khadija", [(22, 5), "=", M(3, 7, 5)]), EQ((22, 5), "=", M(None, None, 5), fs=40)),
             work=yes_no() + fr("Khadija is not right because") + lines(1),
             a="No. 7 fifths is more than 1 whole. 22 ÷ 5 = 4 r 2, so 4 and 2 fifths."),
        dict(stars=2, prompt="Divide. Then write the mixed number.", svg=pic(DIV(23, 6), EQ((23, 6), "=", M(None, None, 6))), work="",
             a="23 ÷ 6 = 3 r 5, so 3 and 5 sixths"),
        dict(stars=2, prompt="Which is equal? Circle the answer.", svg=pic(EQ((19, 8), "=", "?"), MC([M(2, 3, 8), M(3, 2, 8), M(1, 11, 8), M(2, 3, 19)], per=2)),
             work="", a="a) 2 and 3 eighths (19 ÷ 8 = 2 r 3)"),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="Omar cuts each cake into 4 equal parts. Find how many whole cakes he has.",
             svg=STORY(["Omar has", (18, 4)], ["Cakes:", None], ["Left:", (None, 4)]),
             a="4 whole cakes and 2 fourths of a cake (18 ÷ 4 = 4 r 2)"),
        dict(stars=3, prompt="Circle all the fractions that are equal to a whole number.", svg=MC([(12, 4), (13, 4), (15, 5), (20, 6)], per=2), work="",
             a="a) 12 fourths = 3 and c) 15 fifths = 3 (no remainder)"),
    ],
    exit=[
        dict(prompt="Write as a mixed number.", svg=EQ((11, 4), "=", M(None, None, 4)), work="", a="2 and 3 fourths (11 ÷ 4 = 2 r 3)"),
        dict(prompt="Is it equal to a whole number? Circle. Then write it.", svg=EQ((24, 6), "=", None), work=yes_no(),
             a="Yes. 24 ÷ 6 = 4 with no remainder, so 4"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 8 · Convert improper fractions to mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/18R3mNZeMPled_F36nqNSJuDQGY6_AlXu/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An improper fraction can be regrouped into wholes and a fraction left over: every group of a denominator's worth of parts makes 1 whole: “There are ___ groups, so ___ wholes, and ___ remaining.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator never changes; it names the size of the parts. The remainder must be smaller than the denominator (32 sixths is not 4 and 8 sixths: 8 sixths makes 1 more whole).</div>
<h4>Key model</h4><p>Fraction counters and bars grouped into wholes; then a number line past 1; then numerator ÷ denominator = wholes r remainder.</p>
<h4>Avoid</h4><p>Teaching the ÷ rule before the grouping model. Simplifying, adding and subtracting come later.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A mixed number is a whole number and a fraction.</li><li>Divide with a remainder: 23 ÷ 5 = 4 r 3.</li><li>5 fifths make 1 whole.</li></ul>
<div class="dnm"><b>Gate:</b> if division with a remainder is shaky, stay with the grouping model (counters and fraction strips). The division method fails without it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>improper fraction</b> = the numerator is equal to or greater than the denominator</li><li><b>mixed number</b> = a whole number and a fraction</li><li><b>remainder</b> = what is left over</li></ul>
<h4>Teacher words</h4><ul><li>“How many parts make 1 whole?”</li><li>“Ring each full group. How many wholes?”</li><li>“How many parts are left over?”</li><li>“Now divide: numerator ÷ denominator. Does it match the picture?”</li><li>“Can the remainder be bigger than the denominator?”</li></ul>
<h4>Routine</h4><p>Read it, group it into wholes, say the stem, write it, check. Say “groups of 3 thirds”, not “groups of 3”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Counters: 10 thirds, ring groups of 3 thirds: 3 and 1 third.</li><li>Bars: 15 fourths, one bar for each whole: 3 and 3 fourths.</li><li>Link to division: 17 ÷ 5 = 3 r 2, so 3 and 2 fifths. Show it matches the bars.</li></ol>
<h4>Watch for</h4><ul><li><b>Changing the denominator:</b> “The parts are still fifths.”</li><li><b>Swapping wholes and remainder:</b> “How many full groups? That is the whole number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A rings the groups; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>A remainder that is too big:</b> “Can you make another whole? Regroup.”</li><li><b>Counting wholes but forgetting the parts left over:</b> “Any parts left over? Write them as the fraction.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is this 1 whole yet: yes or no?” Then smaller numerators (8 sixths).</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips, counters and a number line in fourths on the tables.</p>
<h4>Assessment formats practiced</h4><p>True or false equations (★ 2), “Explain why” (★★ 4 and We Do 4), multiple choice (★★ 6), “circle all” (★★★ 8), a word problem with a working grid (★★★ 7).</p>
<h4>Skip if overloaded</h4><p>Protect: group the parts into wholes, name the parts left over, write the mixed number. Leave the division method and ★★★ until the model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>11 fourths = 2 and 3 fourths. Shows: converts and keeps the denominator.</li><li>24 sixths = 4. Shows: no remainder means a whole number (24 ÷ 6 = 4).</li></ul>
<h4>Show call</h4><p>Display “32 sixths = 4 and 8 sixths”. “Is this finished? What has gone wrong?” (8 sixths is more than 1 whole: 5 and 2 sixths.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ parts make 1 whole.” · “There are ___ groups, so ___ wholes, and ___ remaining.” · “The denominator stays the same.”</p><h4>Support</h4><p>Fraction strips, counters and a number line from 0 to 3.</p>""",
}
warm_text(L, "money (last term), multiply facts (fluency), column subtraction (last term), a 2-step problem (last month)")
L["warm_guide"] = warm_guide("Play QR notes for box 1; a multiplication chart for box 2; grid paper for box 3; 4 rows of 6 counters for box 4.")
L["learn_guide"] = _gd(intro="In this lesson we will group the parts into wholes to change an improper fraction into a mixed number.",
                       point="Every group of a denominator's worth of parts is 1 whole. The wholes are the whole number; the parts left over are the fraction. The denominator stays the same because the parts do not change size.",
                       ell="Pre-teach 3 words only: improper fraction, mixed number, remainder. Gesture: ring a group with your hands for “1 whole”; point to the extra parts for “remaining”.",
                       student="“There are ___ groups, so ___ wholes, and ___ remaining.” Choral, partner, alone.",
                       tier2="Model before procedure: students group real fraction counters into wholes before any division.")

for p, g in zip(L["prereq"], [
    _gd(point="A mixed number is a whole number and a fraction: 2 and 3 fourths.", say="“Which one has a whole number and a fraction?”",
        ell="Point to the whole number, then the fraction. Frame: “The mixed number is ___.”",
        tier2="Forced choice between b and a first: “Which one has 2 parts?”",
        watch="Circling the improper fraction. Response: “Is there a whole number next to the fraction?”"),
    _gd(point="Divide with a remainder: 4 groups of 5 is 20, 3 left over.", say="“How many 5s in 23? What is left over?”",
        ell="Frame: “23 ÷ 5 = ___ remainder ___.”", tier2="Group 23 counters into 5s; count the groups and the ones left.",
        watch="Writing 4 r 8 or 3 r 8. Response: “Can the 8 make another group of 5?”",
        stuck="Gate: if ÷ with a remainder is shaky, use counters all lesson."),
    _gd(point="5 fifths make 1 whole: the denominator tells how many parts make 1 whole.", say="“Count the parts in the whole bar.”",
        ell="Frame: “___ fifths make 1 whole.”", tier2="Count the 5 parts of the bar with a finger.",
        watch="Writing 1. Response: “How many fifths? Count the parts.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="3 thirds make 1 whole. 10 thirds is 3 groups of 3 thirds and 1 third left: 3 and 1 third.",
        say="“Ring each group of 3 thirds. Each ring is 1 whole.”", student="“There are 3 groups, so 3 wholes, and 1 third remaining.”",
        steps="1. 3 thirds make 1 whole. 2. Ring groups of 3. 3. Count the rings: 3. 4. Count the counters left: 1. 5. Write 3 and 1 third.",
        ell="Gesture a ring for “group”. Students repeat the stem after you.", tier2="Real counters labeled 1 third; students move them into groups of 3.",
        watch="Writing 3 and 1 tenth (changing the denominator). Response: “Each counter is still 1 third.”"),
    _gd(point="Each full bar is 4 fourths = 1 whole. 15 fourths fills 3 bars and 3 fourths more: 3 and 3 fourths.",
        say="“How many full bars? How many fourths on the last bar?”",
        steps="1. Count the full bars: 3. 2. Count the shaded fourths on the last bar: 3. 3. Write 3 and 3 fourths.",
        ell="Frame: “There are ___ full bars and ___ fourths.”", tier2="Count each fourth aloud to 15, stopping at 4, 8, 12 to say “1 whole, 2 wholes, 3 wholes”.",
        watch="Writing 3 and 3 fifteenths. Response: “The parts are fourths. The denominator stays 4.”"),
    _gd(point="Division does the grouping: 17 ÷ 5 = 3 r 2. 3 groups of 5 fifths is 3 wholes; the remainder 2 is 2 fifths.",
        say="“How many groups of 5 fifths can I make from 17 fifths?”", student="“17 ÷ 5 = 3 r 2, so 17 fifths is 3 and 2 fifths.”",
        steps="1. Divide the numerator by the denominator: 17 ÷ 5. 2. 3 r 2. 3. The 3 is the wholes. 4. The remainder 2 is the numerator. 5. Keep fifths.",
        ell="Point: quotient = wholes, remainder = parts left. Frame: “___ ÷ ___ = ___ r ___, so ___.”",
        tier2="Show the bars next to the division: 3 full bars, 2 fifths on the last bar.",
        watch="Writing 2 and 3 fifths (swapping). Response: “How many full groups? That is the whole number.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="5 fifths make 1 whole: 12 fifths is 2 groups and 2 fifths left: 2 and 2 fifths.", say="“How many fifths in each ring?”",
        ell="Partners say the stem: “There are ___ groups, so ___ wholes, and ___ remaining.”", tier2="Move real fifth counters into rings of 5.",
        watch="Counting the rings as 12. Response: “A ring is 1 whole. Count the rings.”"),
    _gd(point="6 sixths fill a bar: 13 sixths is 2 bars and 1 sixth: 2 and 1 sixth.", say="“How many full bars?”",
        ell="Frame: “There are ___ full bars and ___ sixth.”", tier2="Cover the full bars one at a time while counting “1 whole, 2 wholes”.",
        watch="Writing 2 and 1 thirteenth. Response: “What size are the parts? Sixths.”"),
    _gd(point="Count in fourths past 1 and 2: 10 fourths is at 2 and 2 fourths, because 8 fourths is 2.", say="“Where is 4 fourths? 8 fourths?”",
        steps="1. Find 1 (4 fourths) and 2 (8 fourths). 2. 2 more fourths. 3. Write 2 and 2 fourths.",
        ell="Count in fourths together, saying “1 whole” at 4 and “2 wholes” at 8.", tier2="Finger on the line; jump one fourth at a time.",
        watch="Writing 10 and 2 fourths. Response: “Which whole number is just before the point?”"),
    _gd(point="Explain why: 8 sixths is more than 1 whole, so Amir did not finish. 32 ÷ 6 = 5 r 2: 5 and 2 sixths.",
        student="“Amir is not right because 8 sixths makes 1 more whole.”",
        ell="Frame: “Amir is not right because ___.” Thumbs up / down first.",
        tier2="Lay out 8 sixth pieces: build 1 whole from 6 and show 2 left.",
        watch="Agreeing with Amir. Response: “Can the remainder be bigger than the denominator? Can you make another whole?”",
        reveals="Knows the remainder must be smaller than the denominator."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ Ring groups of 3 thirds: 7 thirds is 2 groups and 1 third: 2 and 1 third.",
        steps="1. Circle 3 counters. 2. Circle 3 more. 3. Count the circles: 2 wholes. 4. 1 counter left: 1 third. 5. Write 2 and 1 third.",
        tell="“Each circle needs 3 thirds. Count what is not in a circle.”", ell="Frame: “There are ___ groups and ___ third remaining.”",
        tier2="Real counters; move them into groups of 3.", watch="Circling groups of 2 or 4. Response: “How many thirds make 1 whole?”"),
    _gd(point="★ True or false: row 2 is false because 5 fourths is more than 1 whole: 9 fourths = 2 and 1 fourth.",
        steps="1. Read one row. 2. Divide the numerator by the denominator. 3. Same as the right side: True. 4. Not the same: False.",
        tell="“Check the fraction part: is it smaller than 1 whole?”", ell="Teach True = right, False = not right. Frame: “It is false because ___.”",
        tier2="Check one row at a time with fraction strips.", watch="Circling True for row 2. Response: “Can 5 fourths make another whole?”"),
    _gd(point="★ 3 thirds fill a bar: 11 thirds is 3 bars and 2 thirds: 3 and 2 thirds.",
        steps="1. Count the full bars: 3. 2. Count the thirds on the last bar: 2. 3. Write 3 and 2 thirds.",
        tell="“Count full bars first. The last bar is the fraction.”", ell="Frame: “There are ___ full bars and ___ thirds.”",
        tier2="Count each third aloud; say “1 whole” at 3, “2 wholes” at 6 and “3 wholes” at 9.", watch="Writing 3 and 2 elevenths. Response: “The parts are thirds.”"),
    _gd(point="★★ Explain why: 7 fifths is more than 1 whole. 22 ÷ 5 = 4 r 2, so 4 and 2 fifths.",
        steps="1. Look at the fraction part: 7 fifths. 2. Is it more than 1 whole? Yes. 3. Divide 22 ÷ 5 = 4 r 2. 4. Write 4 and 2 fifths. 5. Write why.",
        tell="“The remainder must be smaller than the denominator.”", ell="Frame: “Khadija is not right because ___.”",
        tier2="Build 7 fifths with strips: make 1 whole and see 2 fifths left.", watch="Saying Khadija is right. Response: “Can 7 fifths make another whole?”",
        reveals="Checks the remainder against the denominator."),
    _gd(point="★★ 23 ÷ 6 = 3 r 5: 3 wholes and 5 sixths left: 3 and 5 sixths.",
        steps="1. Divide 23 by 6: 3 r 5. 2. The 3 is the wholes. 3. The remainder 5 is the numerator. 4. Keep sixths.",
        tell="“The answer to the division is the whole number. The remainder goes on top.”", ell="Frame: “23 ÷ 6 = ___ r ___, so ___.”",
        tier2="Count in 6s on a multiplication chart: 6, 12, 18; 5 more is 23.", watch="Writing 5 and 3 sixths (swapping). Response: “How many full groups of 6?”"),
    _gd(point="★★ Multiple choice: 19 ÷ 8 = 2 r 3, so 2 and 3 eighths (a). The denominator stays 8.",
        steps="1. Divide 19 by 8: 2 r 3. 2. Find 2 and 3 eighths. 3. Circle a.",
        tell="“Look out: c has 11 eighths. That is more than 1 whole.”", ell="Read the 4 choices aloud.",
        tier2="Cross out the choices with a fraction part that is not eighths or is more than 1 whole.",
        watch="Circling b (swapping) or c (not regrouped). Response: “How many full groups of 8 eighths?”"),
    _gd(point="★★★ Word problem: 4 fourths make 1 cake. 18 ÷ 4 = 4 r 2: 4 whole cakes and 2 fourths of a cake.",
        steps="1. 4 fourths make 1 whole cake. 2. Divide 18 by 4 on the grid: 4 r 2. 3. 4 whole cakes. 4. 2 fourths left. 5. Write both.",
        tell="“Use the grid. Draw the cakes or divide. Check: is the fraction smaller than 1 whole?”",
        ell="Pre-teach “cake” and “equal parts” with a drawing. Frame: “Omar has ___ whole cakes and ___ of a cake.”",
        tier2="Draw circles cut into 4 parts and shade 18 parts.", watch="Writing 18 cakes. Response: “Each cake has 4 parts. How many groups of 4?”",
        reveals="Converts in a story. Skip if overloaded."),
    _gd(point="★★★ Circle all: a fraction is a whole number when the division has no remainder: 12 fourths = 3 and 15 fifths = 3.",
        steps="1. Divide each numerator by its denominator. 2. No remainder: circle it. 3. A remainder: do not circle it.",
        tell="“More than one can be right. Check every one.”", ell="Teach “whole number” = no fraction part.",
        tier2="Use a multiplication chart: is the numerator in the denominator's column?",
        watch="Circling only one, or circling 13 fourths. Response: “Check each one. 13 ÷ 4 has a remainder.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="11 ÷ 4 = 2 r 3: 2 and 3 fourths.", ell="Read it aloud once.", tier2="Fraction strips stay on the table; no prompting.",
        watch="Writing 3 and 2 fourths or 2 and 3 elevenths. Note who swaps or changes the denominator.", reveals="Converts and keeps the denominator."),
    _gd(point="24 ÷ 6 = 4 with no remainder, so 24 sixths is the whole number 4: 4 groups of 6 sixths, nothing left.", ell="Read it aloud. Point to “whole number”.",
        tier2="Allow a multiplication chart.", watch="Circling No. Note it; reteach “no remainder means a whole number”.",
        reveals="Knows an improper fraction can equal a whole number."),
]): p["guide"] = g

add_intros(L,
    prereq=["In this problem we find the mixed number.", "In this problem we divide with a remainder.", "In this problem we count the fifths in 1 whole."],
    ido=["In this problem we group thirds into wholes.", "In this problem we count full bars.", "In this problem we divide to find the mixed number."],
    wedo=["In this problem we group fifths into wholes.", "In this problem we count full bars of sixths.",
          "In this problem we find a point on the number line.", "In this problem we check Amir's answer and explain why."],
    youdo=["In this problem we circle groups of thirds.", "In this problem we check if each equation is true.", "In this problem we count full bars of thirds.",
           "In this problem we check Khadija's answer and explain why.", "In this problem we divide to find the mixed number.",
           "In this problem we choose the equal mixed number.", "In this problem we find how many whole cakes Omar has.",
           "In this problem we find fractions equal to a whole number."],
    exit=["In this problem we write a mixed number.", "In this problem we check for a whole number."])
CN = lambda n: {"k": "counters", "n": n, "rows": 6}
add_tools(L, "prereq", [[fbar(4, 11, 3)], [CN(23)], [fbar(5, 5, 1)]])
add_tools(L, "ido", [[fbar(3, 10, 4), CN(10)], [fbar(4, 15, 4)], [fbar(5, 17, 4)]])
add_tools(L, "wedo", [[fbar(5, 12, 3), CN(12)], [fbar(6, 13, 3)], [ntool(4, 0, 3, 10)], [fbar(6, 32, 6)]])
add_tools(L, "youdo", [[fbar(3, 7, 3), CN(7)], [fbar(4, 9, 3)], [fbar(3, 11, 4)], [fbar(5, 22, 5)], [fbar(6, 23, 4)], [fbar(8, 19, 3)],
                       [fbar(4, 18, 5), {"k": "grid", "cols": 16, "rows": 10}], [{"k": "multchart", "upTo": 12}]])
add_tools(L, "exit", [[fbar(4, 11, 3)], [fbar(6, 24, 4), {"k": "multchart", "col": 6}]])
big_boxes(L)
fix_prompts(L)

# Visual / concrete support card for every problem (27 Nov), appended to each problem's note.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_FS = lambda n, d, w, r, ideas: S([f"Take {n} fraction pieces, each 1 out of {d} equal parts.", f"Put {d} pieces together to make 1 whole. Do it again.",
                                   f"Count the wholes: {w}. Count the pieces left: {r}."],
                                  [f"Draw bars cut into {d} equal parts.", f"Shade {n} parts, one bar at a time.", f"Count full bars: {w}. Parts on the last bar: {r}."],
                                  f"“{d} parts make 1 whole. The parts left over are the fraction. The denominator stays {d}.”", ideas,
                                  [fbar(d, n, w + (1 if r else 0))])
_SUP = {
    "prereq": [
        S(["Show 2 whole paper circles and 3 fourth pieces.", "Say: “2 wholes and 3 fourths: a mixed number.”"], ["Point to the whole number, then the fraction.", "A mixed number has both."],
          "“A mixed number is a whole number and a fraction.”", "Cover the whole number: is a fraction left? Then it is mixed.", [fbar(4, 11, 3)]),
        S(["Take 23 counters.", "Make groups of 5.", "Count the groups: 4. Count the counters left: 3."], ["Draw 23 dots.", "Ring groups of 5.", "Count the rings and the dots left."],
          "“The remainder is what is left over. It is smaller than 5.”", "Count in 5s: 5, 10, 15, 20. 3 more makes 23.", [CN(23)]),
        S(["Take a strip cut into 5 equal parts.", "Count the parts: 5 fifths.", "Put them together: 1 whole."], ["Draw a bar cut into 5 parts.", "Count the parts."],
          "“The denominator tells how many parts make 1 whole.”", "Try halves and fourths first: 2 halves, 4 fourths.", [fbar(5, 5, 1)]),
    ],
    "ido": [
        _FS(10, 3, 3, 1, "Ring the groups with a finger before writing."),
        _FS(15, 4, 3, 3, "Say “1 whole” at 4, “2 wholes” at 8, “3 wholes” at 12."),
        _FS(17, 5, 3, 2, "Line up the bars beside 17 ÷ 5: 3 full bars, 2 fifths left."),
    ],
    "wedo": [
        _FS(12, 5, 2, 2, "Move the counters into rings of 5 with real counters."),
        _FS(13, 6, 2, 1, "Cover each full bar as you say “1 whole, 2 wholes”."),
        S(["Make a floor number line 0 to 3 with 4 steps in each whole.", "Step 10 fourths from 0.", "Say where you stop: 2 and 2 fourths."],
          ["Count in fourths along the line.", "Write 4 fourths under 1 and 8 fourths under 2.", "2 more fourths: 2 and 2 fourths."],
          "“8 fourths is 2 wholes. 2 more fourths.”", "Count back from 3: is the point before or after 2?", [ntool(4, 0, 3, 10)]),
        S(["Take 32 sixth pieces.", "Make wholes of 6 sixths: 5 wholes.", "2 sixths are left. Amir's 8 sixths makes 1 more whole."],
          ["Draw 6 bars cut into sixths.", "Shade 32 parts.", "Count full bars: 5. Parts left: 2."],
          "“The remainder must be smaller than the denominator.”", "Show 8 sixth pieces: make 1 whole and see 2 left.", [fbar(6, 32, 6)]),
    ],
    "youdo": [
        _FS(7, 3, 2, 1, "Move the counters into groups of 3 first, then circle."),
        S(["Make each fraction with fraction pieces.", "Make the wholes. Count what is left.", "Same as the mixed number: True."],
          ["Draw bars for 9 fourths.", "2 full bars and 1 fourth: so 1 and 5 fourths is False."],
          "“Check the fraction part: is it smaller than 1 whole?”", "Check one row at a time.", [fbar(4, 9, 3), fbar(5, 7, 2)]),
        _FS(11, 3, 3, 2, "Say “1 whole” at 3, “2 wholes” at 6, “3 wholes” at 9."),
        _FS(22, 5, 4, 2, "Build Khadija's 7 fifths: 1 whole and 2 fifths. So 1 more whole."),
        _FS(23, 6, 3, 5, "Count in 6s on a multiplication chart: 6, 12, 18. 5 more is 23."),
        _FS(19, 8, 2, 3, "Cross out the choices that are not eighths or have more than 8 eighths."),
        S(["Draw 5 circles. Cut each into 4 parts.", "Shade 18 parts, 1 cake at a time.", "Count the full cakes: 4. Parts left: 2 fourths."],
          ["Draw a bar model: 18 split into groups of 4.", "Count the groups: 4. Left over: 2."],
          "“4 fourths make 1 whole cake.”", "Use real paper circles cut into 4.", [fbar(4, 18, 5)]),
        S(["Make each fraction with fraction pieces.", "Make the wholes.", "No pieces left: a whole number."],
          ["Use the multiplication chart.", "Is the numerator in the denominator's column?", "Yes: no remainder."],
          "“No remainder means a whole number.”", "Try 12 fourths with pieces first: 3 wholes, none left.", [fbar(4, 12, 3), fbar(6, 20, 4)]),
    ],
    "exit": [
        _FS(11, 4, 2, 3, "Exit ticket: support only after the student tries alone."),
        _FS(24, 6, 4, 0, "Exit ticket: support only after the student tries alone."),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we find the total money.", steps=["Read each note: QR 10, QR 5, QR 5.", "Start with QR 10.", "Count on 5 and 5: 15, 20.", "Write QR 20."],
        point="We add the notes. Start with the biggest note, then count on.", ell="Frame: “The total is QR ___.”", tier2="Give play QR notes.",
        watch="Writing QR 3 (counting the notes). Response: “Add the value on each note.”", tools=[{"k": "coins", "bills": [10, 5, 5], "grade": "Grade 3"}],
        support=S(["Use play notes: QR 10, QR 5, QR 5.", "Count on from 10: 15, 20."], ["Draw the 3 notes.", "Write 10 + 5 + 5."], "“Start with the biggest note.”",
                  "QR 5 + QR 5 is QR 10.", [{"k": "coins", "bills": [10, 5, 5], "grade": "Grade 3"}])),
    _gd(intro="In this box we multiply.", steps=["Read 6 × 8.", "Think 5 × 8 = 40.", "1 more 8: 48.", "Write 48."],
        point="6 × 8 is 6 groups of 8: 5 groups of 8 and 1 more 8.", ell="Frame: “6 × 8 = ___.”", tier2="Give a multiplication chart.",
        watch="Writing 14 (6 + 8). Response: “6 groups of 8, not 6 + 8.”", tools=[{"k": "multchart", "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
        support=S(["Make 6 rows of 8 counters.", "Count 5 rows: 40. 1 more row: 48."], ["Draw an array: 6 rows of 8.", "Ring 5 rows."], "“5 groups of 8 and 1 more group.”",
                  "Double 3 × 8 = 24.", [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}])),
    _gd(intro="In this box we subtract.", steps=["Write 503 − 278 in columns.", "Ones: 3 − 8? No tens: exchange 1 hundred for 10 tens.", "Exchange 1 ten for 10 ones: 13 − 8 = 5.", "9 tens − 7 tens = 2. 4 hundreds − 2 = 2: 225."],
        point="When there are 0 tens, we exchange 1 hundred for 10 tens first.", ell="Frame: “503 − 278 = ___.”", tier2="Give base 10 blocks to make 503.",
        watch="Writing 375 (smaller from bigger). Response: “Top number first: 3 − 8. Exchange.”", tools=[{"k": "column", "op": "-", "a": 503, "b": 278}],
        support=S(["Make 503 with base 10.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 278. Count: 225."],
                  ["Draw a number line.", "Count on from 278 to 300 (22), then to 503 (203).", "22 + 203 = 225."],
                  "“Exchange so we have enough ones.”", "Count on from 278 instead.", [{"k": "numberline", "from": 270, "to": 510, "step": 10, "labels": [300, 400, 500], "jumps": [[278, 300, "+22"], [300, 503, "+203"]]}])),
    _gd(intro="In this box we solve a 2-step problem.", steps=["Find all the cakes: 4 × 6 = 24.", "5 are sold: 24 − 5.", "Write 19 cakes."],
        point="2 steps: multiply to find all the cakes, then subtract the cakes sold.", ell="Point to “rows” and “sold”. Frame: “There are ___ cakes left.”",
        tier2="Give 4 rows of 6 counters.", watch="Writing 24 (stopping after step 1). Response: “5 are sold. Take them away.”",
        tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "barmodel", "mode": "partwhole", "whole": 24, "parts": [5, "?"], "answer": 19}],
        support=S(["Make 4 rows of 6 counters: 24.", "Take away 5.", "Count: 19."], ["Draw 4 rows of 6 dots.", "Cross out 5.", "Count the rest."],
                  "“First all the cakes, then take away.”", "Do step 1 and check it before step 2.", [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Converting improper fractions to mixed numbers is Grade 4 (4.NF.B.3b-c)."
