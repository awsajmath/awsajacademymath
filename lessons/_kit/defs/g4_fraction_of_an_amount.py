"""G4 · Fraction of an amount.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 5 teaching slides, worksheet, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: one big bar model, the amount over the whole bar, split into
denominator equal parts, the parts we want shaded and labeled with a stacked fraction (never a slash).
Built by year batch yb37 in the new design (warm4, intros, tools, calc cells, test formats, work grids)."""
from defs._yb37 import (_gd, fr, frs, big, calc, Wm, vis, pick, lines, yes_no, mc, tf_rows, choices, bar_model,
                        warm_guide, big_boxes, finish)

BM = lambda *a, **k: bar_model(*a, **dict(dict(w=520, h=54, fs=28), **k))

L = dict(
    id="G4_Fraction_of_an_amount", warm_h=30, check_h=46,
    tools=["barmodel", "fractionbar", "counters", "multchart", "grid"],
    grade="Grade 4",
    title="Fraction of an amount",
    ican="I can find a fraction of an amount: divide by the denominator, then multiply by the numerator.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 5",
    student_intro="In this lesson we will find a fraction of an amount with a bar model.",
    warm4=[
        calc("8 × 7 =", "56", "Multiply", "fluency"),
        Wm("A square has sides of 5 cm. Find the perimeter." + big("{B} cm"), "20", "A square has sides of 5 cm. Perimeter = ___ cm", "Measurement", "last term"),
        calc("526 − 318 =", "208", "Subtract", "last month"),
        Wm(f'Which number is a multiple of 6? Circle.{choices(["26", "36", "46"])}', "36", "Which number is a multiple of 6: 26, 36 or 46?",
           "Multiples", "last term"),
    ],
    prereq=[
        dict(q=big("35 ÷ 5 = {B}"), a="7", slide="35 ÷ 5 = ___"),
        dict(q=big("7 × 3 = {B}"), a="21", slide="7 × 3 = ___"),
        dict(q=f'3/4: which number is<br>the denominator? Circle.{choices(["3", "4"])}', a="4",
             slide="3/4: which number is the denominator: 3 or 4?"),
    ],
    intro=dict(
        vocab=[("unit fraction", "1 part of the whole, like 1/5"), ("non-unit fraction", "more than 1 part, like 3/5"),
               ("bar model", "a bar that shows the whole split into equal parts")],
        svg=BM(5, total="45", part_lab="9", shade=3, top_frac=(3, 5)),
        rule="To find 3/5 of 45: divide by the denominator to find 1 part (45 ÷ 5 = 9). Multiply by the numerator (9 × 3 = 27).",
        stem="To find ___ of ___, I divide by ___ and multiply by ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 1/5 of 35. Use the bar model.", svg=BM(5, total="35", ask_part=0, shade=1, top_frac=(1, 5)),
             work=frs("35 ÷ 5 = {B}", "1/5 of 35 = {B}"), a="7. 7."),
        dict(wide=True, prompt="Find 3/5 of 35. Use the bar model.", svg=BM(5, total="35", part_lab="7", shade=3, top_frac=(3, 5)),
             work=frs("7 × 3 = {B}", "3/5 of 35 = {B}"), a="21. 21."),
    ],
    wedo=[
        dict(wide=True, prompt="Find 2/3 of 27. Draw the parts on the bar model.", svg=BM(3, total="27", shade=2, top_frac=(2, 3), write=True),
             work=frs("27 ÷ 3 = {B}", "2/3 of 27 = {B}"), a="9. 18."),
        dict(prompt="Find 3/4 of 48.", work=frs("48 ÷ 4 = {B}", "3/4 of 48 = {B}"), a="12. 36."),
        dict(prompt="Huda says: “To find 2/5 of 20, I divide by 2.” Is Huda right? Explain.", work=yes_no() + lines(1),
             a="No. Divide by the denominator 5: 20 ÷ 5 = 4. Then × 2: 8."),
        dict(prompt="A class has 24 students. 5/6 of them walk to school. How many walk?", work=fr("{B} students"),
             a="20 students (24 ÷ 6 = 4, 4 × 5 = 20)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/4 of 28. Use the bar model.", svg=BM(4, total="28", ask_part=0, shade=1), work=fr("1/4 of 28 = {B}"), a="7"),
        dict(stars=1, prompt="Find 2/3 of 18. Use the bar model.", svg=BM(3, total="18", part_lab="?", shade=2), work=fr("2/3 of 18 = {B}"),
             a="12 (18 ÷ 3 = 6, 6 × 2 = 12)"),
        dict(stars=1, prompt="3/8 of 40 =", work="", calc=True, a="15 (40 ÷ 8 = 5, 5 × 3 = 15)"),
        dict(stars=2, prompt="What is 5/6 of 48? Circle one.", work=mc(["8", "40", "30", "288"]), a="b) 40 (48 ÷ 6 = 8, 8 × 5 = 40)"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("1/3 of 33 = 11", "2/5 of 25 = 5", "3/4 of 76 = 57"), a="True. False (10). True."),
        dict(stars=2, wide=True, work=True, multistep=True,
             prompt="165 people go on a school trip. 2/3 of the people are students. The rest are adults. How many adults go on the trip?",
             a="165 ÷ 3 = 55. Students: 55 × 2 = 110. Adults: 165 − 110 = 55."),
        dict(stars=3, prompt="Which is greater: 2/3 of 30 or 4/5 of 20? Explain.",
             work=f'<p class="frame">{pick("2/3 of 30", "4/5 of 20", "the same")}</p>' + lines(1),
             a="2/3 of 30 = 20 and 4/5 of 20 = 16, so 2/3 of 30 is greater."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Omar has QR 240. He spends 3/8 of it on books. How much money does he have left?",
             a="240 ÷ 8 = 30. Books: 30 × 3 = QR 90. Left: 240 − 90 = QR 150."),
    ],
    exit=[
        dict(wide=True, prompt="Find 4/5 of 40.", work=frs("40 ÷ 5 = {B}", "4/5 of 40 = {B}"), a="8. 32."),
        dict(wide=True, prompt="True or false? 2/3 of 60 = 1/3 of 120. Circle. Explain.",
             work=f'<p class="frame">{pick("True", "False")}</p>' + lines(1), a="True: both are 40."),
    ],
)

# ---------- Guide D (Y5 Spr B2 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 5 · Fraction of an amount"
L["guide_url"] = "https://drive.google.com/file/d/1a2o-fDYyTQxy_jWEQGTmjpshbnM-kIMa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To find a fraction of an amount, split the amount into denominator equal parts, find 1 part, then take the numerator's number of parts: “To find 3/5 of 45, I divide by 5 and multiply by 3.”</p>
<div class="dnm"><b>Do not miss:</b> divide by the denominator (the number of equal parts), never by the numerator. A non-unit fraction is 2 steps: 1 part first, then the parts we want.</div>
<h4>Key model</h4><p>One bar model: the amount over the whole bar, denominator equal parts, the parts we want shaded.</p>
<h4>Avoid</h4><p>“Divide by the bottom, times by the top” as a rule with no bar. Always say what 1 part is.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), perimeter (last term), column subtraction (last month), multiples (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>35 ÷ 5 = 7.</li><li>7 × 3 = 21.</li><li>The denominator of 3/4 is 4.</li></ul>
<div class="dnm"><b>Gate:</b> if division facts are not secure, give a multiplication chart for the whole lesson; the idea, not the fact, is today's goal.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>unit fraction</b> = 1 part of the whole</li><li><b>non-unit fraction</b> = more than 1 part</li><li><b>bar model</b> = a bar split into equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts? That is the denominator.”</li><li>“What is 1 part worth?”</li><li>“How many parts do we want? That is the numerator.”</li></ul>
<h4>Routine</h4><p>Draw the bar → write the amount on top → split into denominator parts → find 1 part (÷) → take the numerator's parts (×) → check with the bar.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1/5 of 35: 1 part = 7.</li><li>3/5 of 35: 1 part = 7, 3 parts = 21.</li></ol>
<h4>Watch for</h4><ul><li><b>Divides by the numerator:</b> “How many equal parts is the bar split into?”</li><li><b>Stops at 1 part:</b> “We want 3 parts, not 1.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says “1 part is ___”. B says “3 parts are ___”. Swap.</p>
<h4>Watch for</h4><ul><li><b>Huda's error (÷ 2 for 2/5):</b> “The bar has 5 parts. Divide by 5.”</li></ul>
<h4>If stuck</h4><p>Share real counters into the parts of a drawn bar.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Multiplication charts on every desk. The word problems have grid paper: draw the bar model and write each step.</p>
<h4>Skip if overloaded</h4><p>Protect: unit and non-unit fractions with a bar. Leave the compare and the QR 240 problem (★★★) until both steps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4/5 of 40 = 32: ÷ denominator, then × numerator.</li><li>2/3 of 60 = 1/3 of 120: both 40. Reasons about the amount.</li></ul>
<h4>Show call</h4><p>Show 2/5 of 20 = 10. “What did they do?” (Divided by 2.) “What is the right answer?” (8.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“To find ___ of ___, I divide by ___ and multiply by ___.” “1 part is ___, so ___ parts are ___.”</p><h4>Support</h4><p>Counters, fraction bars, a multiplication chart, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; a square drawn on grid paper for box 2; grid paper for box 3; a hundred square for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: unit fraction, non-unit fraction and bar model.",
                       point="The denominator tells how many equal parts the amount is split into; the numerator tells how many parts we take. So we divide, then multiply.",
                       ell="Point to the bar: “whole”, “equal parts”, “1 part”. Students echo. Frame: “To find ___ of ___, I divide by ___ and multiply by ___.”",
                       student="“45 ÷ 5 = 9. 1 part is 9. 3 parts are 27.” Choral, partner, alone.",
                       tier2="Share 45 counters into 5 drawn parts; count 1 part, then 3 parts.",
                       watch="Students who divide by 3. Response: “How many parts is the bar split into? 5. Divide by 5.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we divide 35 by 5.", point="35 ÷ 5 = 7: 35 shared into 5 equal parts.", say="“5 times what is 35?”",
        ell="Frame: “35 ÷ 5 = 7.”", tier2="Multiplication chart: find 35 in the 5 column.", watch="Writing 30. Response: “Check: 5 × 7 = 35.”",
        tools=[{"k": "multchart", "col": 5}]),
    _gd(intro="In this problem we multiply 7 by 3.", point="7 × 3 = 21: 3 parts of 7.", say="“3 groups of 7.”", ell="Frame: “7 × 3 = 21.”",
        tier2="Count in 7s: 7, 14, 21.", watch="Writing 10 (adding). Response: “3 groups of 7, not 7 add 3.”", tools=[{"k": "multchart", "hit": [7, 3]}]),
    _gd(intro="In this problem we find the denominator.", point="The denominator is the bottom number: the number of equal parts.",
        say="“The denominator tells how many equal parts.”", ell="Gesture: point down for the denominator. Frame: “The denominator is 4.”",
        tier2="Fraction bar split into 4 parts.", watch="Circling 3. Response: “3 is the numerator: the parts we take.”",
        stuck="Gate: if division facts are not secure, give a multiplication chart for the whole lesson.",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 1/5 of 35.", point="1/5 is 1 of 5 equal parts. 35 ÷ 5 = 7, so 1 part is 7.",
        steps="1. Write 35 over the whole bar. 2. The bar has 5 equal parts. 3. 35 ÷ 5 = 7. 4. 1 part is 7.",
        say="“The whole is 35. It is split into 5 equal parts. What is 1 part worth?”", student="“35 ÷ 5 = 7, so 1/5 of 35 = 7.”",
        ell="Point and say: “whole”, “equal parts”, “1 part”. Students echo.", tier2="Share 35 counters into the 5 parts.",
        watch="Writing 30 (35 − 5). Response: “Split means share: divide.”", tools=[{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?"}]),
    _gd(intro="In this problem we find 3/5 of 35.", point="3/5 is 3 of the 5 parts. 1 part is 7, so 3 parts are 7 × 3 = 21.",
        steps="1. 1 part: 35 ÷ 5 = 7. 2. We want 3 parts. 3. 7 × 3 = 21. 4. Check on the bar: 7, 14, 21.",
        say="“We know 1 part. How many parts do we want?”", student="“1 part is 7, so 3 parts are 21.”",
        ell="Frame: “1 part is ___, so 3 parts are ___.”", tier2="Count along the shaded parts: 7, 14, 21.",
        watch="Writing 7 (stops at 1 part). Response: “We want 3 parts, not 1.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 5, "each": 7, "total": 35}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find 2/3 of 27.", point="27 ÷ 3 = 9 in each part; 2 parts are 18.", say="“How many equal parts? What is 1 part?”",
        ell="Frame: “1 part is ___, so 2 parts are ___.”", tier2="Write 9 in each part of the bar, then add the 2 shaded parts.",
        watch="Writing 9. Response: “That is 1 part. We want 2.”", tools=[{"k": "barmodel", "mode": "share", "total": 27, "groups": 3, "each": "?"}]),
    _gd(intro="In this problem we find 3/4 of 48 with no bar.", point="48 ÷ 4 = 12, then 12 × 3 = 36. Picture the bar in your head.",
        say="“Draw the bar in the air: 4 parts.”", ell="Frame: “To find 3/4 of 48, I divide by 4 and multiply by 3.”",
        tier2="Draw a quick bar with 4 parts on a whiteboard.", watch="Writing 16 (48 ÷ 3). Response: “Divide by the parts: 4.”",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
    _gd(intro="In this problem we check Huda's idea.", point="We divide by the denominator (5 parts), not the numerator. 2/5 of 20 = 8.",
        say="“How many equal parts does 2/5 have?”", student="“Huda is not right because the bar has 5 parts.”",
        ell="Frame: “Huda is not right because ___.”", tier2="Draw 20 split into 5 parts of 4.",
        watch="Agreeing with Huda. Response: “20 ÷ 2 = 10. Is 10 two of five parts?”", tools=[{"k": "fractionbar", "den": 5, "shaded": 2}]),
    _gd(intro="In this problem we find how many students walk.", point="5/6 of 24: 24 ÷ 6 = 4, 4 × 5 = 20 students.",
        say="“What is the whole? 24 students.”", ell="Pre-teach “walk to school”. Frame: “___ students walk.”",
        tier2="24 counters shared into 6 groups.", watch="Writing 4. Response: “That is 1 group. 5 groups walk.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 6, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find 1/4 of 28.", point="★ 28 ÷ 4 = 7. 1 part is 7.",
        steps="1. 28 is the whole. 2. 4 equal parts. 3. 28 ÷ 4 = 7.", tell="“The denominator tells how many parts.”",
        ell="Frame: “1/4 of 28 = ___.”", tier2="Share 28 counters into 4 parts.", watch="Writing 24. Response: “Share, do not take away.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?"}]),
    _gd(intro="In this problem we find 2/3 of 18.", point="★ 18 ÷ 3 = 6 in each part; 2 parts = 12.",
        steps="1. 18 ÷ 3 = 6. 2. Write 6 in each part. 3. 2 parts: 6 × 2 = 12.", tell="“Find 1 part first.”",
        ell="Frame: “1 part is 6, so 2 parts are ___.”", tier2="Count the shaded parts: 6, 12.", watch="Writing 6. Response: “We want 2 parts.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?"}]),
    _gd(intro="In this problem we find 3/8 of 40.", point="★ 40 ÷ 8 = 5, 5 × 3 = 15.",
        steps="1. Divide by the denominator: 40 ÷ 8 = 5. 2. Multiply by the numerator: 5 × 3 = 15.", tell="“2 steps: divide, then multiply.”",
        ell="Frame: “I divide by 8 and multiply by 3.”", tier2="Draw a bar with 8 parts on the grid.", watch="Writing 5. Response: “That is 1 part.”",
        tools=[{"k": "fractionbar", "den": 8, "shaded": 3}]),
    _gd(intro="In this problem we choose the right answer.", point="★★ 48 ÷ 6 = 8, 8 × 5 = 40. 8 is only 1 part; 288 multiplied instead of divided.",
        steps="1. 48 ÷ 6 = 8. 2. 8 × 5 = 40. 3. Circle b.", tell="“Look out: one answer is only 1 part.”",
        ell="Read the 4 choices aloud.", tier2="Draw a 6-part bar to check.", watch="Circling 8. Response: “That is 1/6. We want 5/6.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 48, "groups": 6, "each": "?"}]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 33 ÷ 3 = 11 ✓. 25 ÷ 5 × 2 = 10, not 5. 76 ÷ 4 × 3 = 57 ✓.",
        steps="1. Find 1 part. 2. Multiply by the numerator. 3. Same: True. Not the same: False.", tell="“Work out each one. Then compare.”",
        ell="Teach True = right, False = not right.", tier2="Check one line at a time; cover the others.",
        watch="Calling 2/5 of 25 = 5 true. Response: “5 is 1 part. 2 parts are 10.”", tools=[{"k": "barmodel", "mode": "share", "total": 33, "groups": 3, "each": "?", "answer": 11}, {"k": "barmodel", "mode": "share", "total": 25, "groups": 5, "each": "?", "answer": 5}, {"k": "barmodel", "mode": "share", "total": 76, "groups": 4, "each": "?", "answer": 19}]),
    _gd(intro="In this problem we solve a 2-step word problem.", point="★★ 165 ÷ 3 = 55; students 110; adults 165 − 110 = 55. The adults are 1/3.",
        steps="1. 165 ÷ 3 = 55 (1 part). 2. Students: 55 × 2 = 110. 3. Adults: 165 − 110 = 55.", tell="“Draw the bar first. Which part are the adults?”",
        ell="Pre-teach “the rest”. Frame: “The adults are ___ part.”", tier2="Bar with 3 parts: label 2 parts students, 1 part adults.",
        watch="Answering 110 (the students). Response: “Read the question again: adults.”", tools=[{"k": "barmodel", "mode": "share", "total": 165, "groups": 3, "each": "?"}]),
    _gd(intro="In this problem we compare 2 fractions of amounts.", point="★★★ 2/3 of 30 = 20, 4/5 of 20 = 16. A bigger fraction does not mean a bigger amount.",
        steps="1. Find 2/3 of 30. 2. Find 4/5 of 20. 3. Compare. 4. Explain with both answers.", tell="“Work out both before you choose.”",
        ell="Frame: “___ is greater because ___.”", tier2="Draw both bars on whiteboards.",
        watch="Choosing 4/5 because 4/5 is bigger. Response: “The wholes are different. Find both amounts.”", reveals="Reasons with the amounts, not the fractions."),
    _gd(intro="In this problem we find how much money is left.", point="★★★ 240 ÷ 8 = 30; books 3 parts = QR 90; left 5 parts = QR 150.",
        steps="1. 1 part: 240 ÷ 8 = 30. 2. Books: 30 × 3 = 90. 3. Left: 240 − 90 = 150. Or 5 parts: 30 × 5 = 150.",
        tell="“The question asks what is left.”", ell="Pre-teach “spends” and “left”. Frame: “Omar has QR ___ left.”",
        tier2="Bar with 8 parts on the grid: shade 3 for books.", watch="Answering QR 90. Response: “That is what he spent. What is left?”",
        reveals="Uses the bar for a 2-step money problem. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "share", "total": 240, "groups": 8, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find 4/5 of 40.", point="40 ÷ 5 = 8, 8 × 4 = 32.", reveals="Divides by the denominator, then multiplies by the numerator.",
        ell="Read it aloud.", tier2="Allow a fraction bar.", watch="Writing 8. Note it; reteach the second step."),
    _gd(intro="In this problem we decide true or false.", point="2/3 of 60 = 40 and 1/3 of 120 = 40: true.", reveals="Reasons about the amount, not only the fraction.",
        ell="Read it aloud. Frame: “It is true because ___.”", tier2="Allow a fraction bar.", watch="Saying false because the fractions are different. Note it."),
]): p["guide"] = g
big_boxes(L)
finish(L)

# warm-up slide text and answers go to the player as raw text: fractions in words, never a slash (Tim, 24 Nov)
from defs._yb24 import fwords as _fw
for _w in L["warm4"]:
    _w["slide"], _w["a"] = _fw(_w["slide"]), _fw(_w["a"])


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "answer": t // g}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s, "labelParts": True}
MC = lambda r, c: {"k": "multchart", "hit": [r, c]}


def _of(n, d, t, name=None):
    """support card for n/d of t: share t counters into d parts, then take n parts."""
    one = t // d; ans = one * n
    c = [f"Take {t} counters. Draw a bar with {d} equal parts.", f"Share the counters into the {d} parts, one at a time: {one} in each."]
    c += [f"Count the counters in {n} parts: {ans}."] if n > 1 else ["Count 1 part."]
    v = [f"Draw a bar. Write {t} over it. Split it into {d} equal parts.", f"Write {one} in each part ({t} ÷ {d})."]
    if n > 1: v.append(f"Shade {n} parts: {one} × {n} = {ans}.")
    return _sup(c, v, f"“The denominator {d} tells the equal parts. 1 part is {one}. We take {n}.”", [SH(t, d), FB(d, n)])


_add_support(L, {
    "prereq": [
        _sup(["Take 35 counters.", "Share them into 5 groups: 7 in each."], ["Draw a bar of 35 in 5 equal parts. Count in 5s to 35: 7 jumps."],
             "“5 times what is 35?”", [SH(35, 5), {"k": "multchart", "col": 5}]),
        _sup(["Make 3 groups of 7 cubes.", "Count in 7s: 7, 14, 21."], ["Draw a 3 by 7 array."], "“3 groups of 7 is 21.”",
             [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, MC(7, 3)]),
        _sup(["Fold a paper strip into 4 equal parts.", "Color 3 parts.", "4 parts in all: the denominator is 4."],
             ["Draw a bar with 4 parts, 3 shaded. Write the fraction: 3 on top, 4 under."], "“The number under the line counts the equal parts.”", [FB(4, 3)]),
    ],
    "ido": [_of(1, 5, 35), _of(3, 5, 35)],
    "wedo": [_of(2, 3, 27), _of(3, 4, 48),
             _sup(["Take 20 counters. Share into 5 parts: 4 in each.", "2 parts: 8.", "Share into 2 parts instead: 10. That is half, not 2 fifths."],
                  ["Draw a bar of 20 in 5 parts. Write 4 in each. Shade 2: 8."], "“Fifths: 5 equal parts. Divide by 5.”", [SH(20, 5), FB(5, 2)]),
             _of(5, 6, 24)],
    "youdo": [_of(1, 4, 28), _of(2, 3, 18), _of(3, 8, 40), _of(5, 6, 48),
              _sup(["Do each row with counters in a drawn bar.", "33 into 3 parts: 11. True.", "25 into 5 parts: 5. 2 parts: 10. False.", "76 into 4 parts: 19. 3 parts: 57. True."],
                   ["Draw 3 bars: 3 parts, 5 parts, 4 parts.", "Write 1 part in each. Shade the parts we take."], "“Find 1 part. Then the parts we take.”",
                   [SH(33, 3), SH(25, 5), SH(76, 4)]),
              _sup(["Use base 10 to make 165.", "Share it into 3 groups: 55 each.", "2 groups are students: 110. 1 group is adults: 55."],
                   ["Draw a bar of 165 in 3 parts. Write 55 in each.", "Label 2 parts students, 1 part adults."], "“The rest is the part that is left: 1 third.”",
                   [SH(165, 3), FB(3, 2)]),
              _sup(["Share 30 counters into 3 parts: 10 each. 2 parts: 20.", "Share 20 counters into 5 parts: 4 each. 4 parts: 16.", "Compare 20 and 16."],
                   ["Draw both bars, one under the other. Write 1 part in each.", "20 is greater than 16."], "“Find both amounts. The wholes are different.”",
                   [SH(30, 3), SH(20, 5)]),
              _sup(["Use 24 QR 10 notes for QR 240.", "Share them into 8 groups: 3 notes, QR 30 each.", "3 groups for books: QR 90. 5 groups left: QR 150."],
                   ["Draw a bar of 240 in 8 parts. Write 30 in each.", "Shade 3 for books. Count the 5 parts left: 150."], "“Left is the parts he did not spend.”",
                   [SH(240, 8), {"k": "coins", "bills": [100, 100, 10, 10, 10, 10], "total": True}])],
    "exit": [_of(4, 5, 40),
             _sup(["Share 60 counters into 3 parts: 20 each. 2 parts: 40.", "Share 120 counters into 3 parts: 40. 1 part: 40.", "Both are 40."],
                  ["Draw a bar of 60 and a bar of 120, each in 3 parts.", "Write 1 part in each. Compare."], "“Work out both sides. Same amount: true.”",
                  [SH(60, 3), SH(120, 3)])],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 8 × 7.", steps=["Think 8 × 5 = 40.", "Add 8 × 2 = 16.", "Write 56."],
         point="8 × 7 is 8 groups of 7. Split 7 into 5 and 2: 40 + 16 = 56.", ell="Frame: “8 × 7 = 56.”",
         tier2="Count in 8s on a multiplication chart.", watch="Writing 54 or 48. Response: “Count 7 groups of 8.”",
         tools=[MC(8, 7), {"k": "array", "rows": 8, "cols": 7, "showTotal": True}],
         support=_sup(["Make 8 rows of 7 counters.", "Split after 5 columns: 40 and 16. Total 56."], ["Draw an 8 by 7 array split into 8 by 5 and 8 by 2."],
                      "“8 fives and 8 twos make 8 sevens.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "Add the sides: 5 + 5 + 5 + 5.", "Write 20 cm."],
         point="Perimeter is the distance all the way around. A square has 4 sides of 5 cm: 20 cm.", ell="Frame: “The perimeter is 20 cm.”",
         tier2="Trace around a square on grid paper and count.", watch="Writing 25 (area). Response: “Go around the edge, not inside.”",
         tools=[{"k": "grid", "cols": 7, "rows": 7}],
         support=_sup(["Make a square with 4 straws of 5 cm.", "Lay the straws in a line and measure: 20 cm."], ["Draw a 5 by 5 square on grid paper. Count the edges around it."],
                      "“Perimeter: all the way around.”", [{"k": "grid", "cols": 7, "rows": 7}, {"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 20}])),
    _gd0(intro="In this box we subtract 526 − 318.", steps=["Ones: 6 − 8 cannot. Exchange 1 ten for 10 ones: 16 − 8 = 8.", "Tens: 1 − 1 = 0.", "Hundreds: 5 − 3 = 2. Write 208."],
         point="When the top digit is too small, we exchange 1 from the next place.", ell="Frame: “526 − 318 = 208.”",
         tier2="Base 10 on a place value chart.", watch="Writing 212 (8 − 6). Response: “Top take away bottom: exchange first.”",
         tools=[{"k": "column", "op": "-", "a": 526, "b": 318}],
         support=_sup(["Build 526 with base 10.", "Swap 1 ten for 10 ones: 16 ones. Take 8.", "Take 1 ten and 3 hundreds. Read 208."],
                      ["Number line: start at 318, jump to 326 (8), then to 526 (200). 208."], "“We exchange 1 ten for 10 ones.”",
                      [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "526"}, {"k": "numberline", "from": 310, "to": 530, "step": 10, "labels": "ends", "open": True, "jumps": [[318, 326, "+8"], [326, 526, "+200"]]}])),
    _gd0(intro="In this box we find a multiple of 6.", steps=["Count in 6s: 6, 12, 18, 24, 30, 36.", "36 is there. 26 and 46 are not.", "Circle 36."],
         point="A multiple of 6 is in the 6 times table: 6 × 6 = 36.", ell="Frame: “36 is a multiple of 6 because 6 × 6 = 36.”",
         tier2="Read down the 6 column of a multiplication chart.", watch="Circling 26 or 46 (ends in 6). Response: “Count in 6s. Do we land on it?”",
         tools=[{"k": "multchart", "col": 6}, {"k": "hundred", "multiples": 6}],
         support=_sup(["Make groups of 6 cubes.", "Count the cubes group by group: 36 after 6 groups."], ["Hundred square: shade every 6th number. 36 is shaded."],
                      "“Multiples of 6 come when we count in 6s.”", [{"k": "hundred", "multiples": 6}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "column", "op": "x", "a": "8", "b": "7"}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "array", "rows": 7, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 7, "rows": 7}],
        [{"k": "column", "op": "-", "a": 526, "b": 318}, {"k": "base10", "a": 526, "b": 318, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "526"}],
        [{"k": "multchart", "col": 6}, {"k": "countingstick", "step": 6}, {"k": "hundred", "multiples": 6}],
    ],
    "prereq": [
        [{"k": "sharemat", "total": 35, "groups": 5, "mode": "share", "answer": 7}, {"k": "barbuilder", "story": "35 ÷ 5 =", "target": {"mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}}, {"k": "multchart", "col": 5}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "column", "op": "x", "a": "7", "b": "3"}, {"k": "multchart", "hit": [7, 3]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?"}, {"k": "fractionofset", "total": 35, "num": 1, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 1, "labelParts": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 7, "total": 35}, {"k": "fractionofset", "total": 35, "num": 3, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 3, "labelParts": True}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 27, "groups": 3, "each": "?"}, {"k": "fractionofset", "total": 27, "num": 2, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionofset", "total": 48, "num": 3, "den": 4}, {"k": "barbuilder", "story": "Find 3/4 of 48.", "target": {"mode": "share", "total": 48, "groups": 4, "each": "?", "answer": 12}}],
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "fractionofset", "total": 20, "num": 2, "den": 5}, {"k": "barbuilder", "story": "Huda says: “To find 2/5 of 20, I divide by 2.” Is Huda right? Explain.", "target": {"mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 6, "each": "?"}, {"k": "fractionbar", "den": 6, "shaded": 5, "labelParts": True}, {"k": "barbuilder", "story": "A class has 24 students. 5/6 of them walk to school. How many walk?", "target": {"mode": "share", "total": 24, "groups": 6, "each": "?"}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?"}, {"k": "fractionofset", "total": 28, "num": 1, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?"}, {"k": "fractionofset", "total": 18, "num": 2, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionofset", "total": 40, "num": 3, "den": 8}, {"k": "barbuilder", "story": "3/8 of 40 =", "target": {"mode": "share", "total": 40, "groups": 8, "each": "?", "answer": 5}}],
        [{"k": "barmodel", "mode": "share", "total": 48, "groups": 6, "each": "?"}, {"k": "fractionofset", "total": 48, "num": 5, "den": 6}, {"k": "fractionbar", "den": 6, "shaded": 5, "labelParts": True}],
        [{"k": "barmodel", "mode": "share", "total": 33, "groups": 3, "each": "?", "answer": 11}, {"k": "barbuilder", "story": "Circle True or False for each one.", "target": {"mode": "share", "total": 33, "groups": 3, "each": "?", "answer": 11}}],
        [{"k": "barmodel", "mode": "share", "total": 165, "groups": 3, "each": "?"}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}, {"k": "barbuilder", "story": "165 people go on a school trip. 2/3 of the people are students. The rest are adults. How many adults go on the trip?", "target": {"mode": "share", "total": 165, "groups": 3, "each": "?"}}],
        [{"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "answer": 10}, {"k": "fractionofset", "total": 30, "num": 2, "den": 3}, {"k": "barbuilder", "story": "Which is greater: 2/3 of 30 or 4/5 of 20? Explain.", "target": {"mode": "share", "total": 30, "groups": 3, "each": "?", "answer": 10}}],
        [{"k": "barmodel", "mode": "share", "total": 240, "groups": 8, "each": "?"}, {"k": "barbuilder", "story": "Omar has QR 240. He spends 3/8 of it on books. How much money does he have left?", "target": {"mode": "share", "total": 240, "groups": 8, "each": "?"}}, {"k": "coins", "bills": [100, 100, 10, 10, 10, 10], "total": True}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "share", "total": 40, "groups": 5, "each": "?", "answer": 8}, {"k": "fractionofset", "total": 40, "num": 4, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 4, "labelParts": True}],
        [{"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?", "answer": 20}, {"k": "fractionofset", "total": 60, "num": 2, "den": 3}, {"k": "barbuilder", "story": "True or false? 2/3 of 60 = 1/3 of 120. Circle. Explain.", "target": {"mode": "share", "total": 60, "groups": 3, "each": "?", "answer": 20}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 20}, {"k": "grid", "cols": 7, "rows": 7}),
        ([{"k": "base10", "a": 526, "b": 318, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "526"}], {"k": "numberline", "from": 310, "to": 530, "step": 10, "labels": "ends", "open": True, "jumps": [[318, 326, "+8"], [326, 526, "+200"]]}),
        ({"k": "hundred", "multiples": 6}, {"k": "hundred", "multiples": 6}),
    ],
    "prereq": [
        ([{"k": "sharemat", "total": 35, "groups": 5, "mode": "share", "answer": 7}, {"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}], {"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}),
        ({"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}),
    ],
    "ido": [
        ([{"k": "fractionofset", "total": 35, "num": 1, "den": 5}, {"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?"}], {"k": "fractionbar", "den": 5, "shaded": 1, "labelParts": True}),
        ([{"k": "fractionofset", "total": 35, "num": 3, "den": 5}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 7, "total": 35}], {"k": "fractionbar", "den": 5, "shaded": 3, "labelParts": True}),
    ],
    "wedo": [
        ([{"k": "fractionofset", "total": 27, "num": 2, "den": 3}, {"k": "barmodel", "mode": "share", "total": 27, "groups": 3, "each": "?"}], {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}),
        ([{"k": "fractionofset", "total": 48, "num": 3, "den": 4}, {"k": "barmodel", "mode": "share", "total": 48, "groups": 4, "each": "?", "answer": 12}], {"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}),
        ([{"k": "fractionofset", "total": 20, "num": 2, "den": 5}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}], {"k": "fractionbar", "den": 5, "shaded": 2, "labelParts": True}),
        ({"k": "barmodel", "mode": "share", "total": 24, "groups": 6, "each": "?", "answer": 4}, {"k": "fractionbar", "den": 6, "shaded": 5, "labelParts": True}),
    ],
    "youdo": [
        ([{"k": "fractionofset", "total": 28, "num": 1, "den": 4}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?"}], {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}),
        ([{"k": "fractionofset", "total": 18, "num": 2, "den": 3}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?"}], {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}),
        ([{"k": "fractionofset", "total": 40, "num": 3, "den": 8}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 8, "each": "?", "answer": 5}], {"k": "fractionbar", "den": 8, "shaded": 3, "labelParts": True}),
        ([{"k": "fractionofset", "total": 48, "num": 5, "den": 6}, {"k": "barmodel", "mode": "share", "total": 48, "groups": 6, "each": "?"}], {"k": "fractionbar", "den": 6, "shaded": 5, "labelParts": True}),
        ({"k": "barmodel", "mode": "share", "total": 33, "groups": 3, "each": "?", "answer": 11}, {"k": "barmodel", "mode": "share", "total": 33, "groups": 3, "each": "?", "answer": 11}),
        ({"k": "barmodel", "mode": "share", "total": 165, "groups": 3, "each": "?", "answer": 55}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}),
        ([{"k": "fractionofset", "total": 30, "num": 2, "den": 3}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "answer": 10}], {"k": "barmodel", "mode": "share", "total": 30, "groups": 3, "each": "?", "answer": 10}),
        ({"k": "coins", "bills": [100, 100, 10, 10, 10, 10], "total": True}, {"k": "barmodel", "mode": "share", "total": 240, "groups": 8, "each": "?", "answer": 30}),
    ],
    "exit": [
        ([{"k": "fractionofset", "total": 40, "num": 4, "den": 5}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 5, "each": "?", "answer": 8}], {"k": "fractionbar", "den": 5, "shaded": 4, "labelParts": True}),
        ([{"k": "fractionofset", "total": 60, "num": 2, "den": 3}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?", "answer": 20}], {"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?", "answer": 20}),
    ],
})
# ---- end best tools ----
