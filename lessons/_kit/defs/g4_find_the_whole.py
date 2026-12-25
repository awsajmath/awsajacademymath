"""G4 · Find the whole.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 6 teaching slides, worksheet, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: one big bar model with the whole as an empty box on top, the known
parts labeled, and a stacked fraction under the known parts (never a slash).
Built by year batch yb37 in the new design (warm4, intros, tools, calc cells, test formats, work grids)."""
from defs._g4_pics import timeline  # picture fixes (G4)
from defs._yb37 import (_gd, fr, frs, big, calc, Wm, pick, lines, yes_no, mc, tf_rows, choices, warm_guide, big_boxes, finish)
from defs._yb37_frac import bar2

L = dict(
    id="G4_Find_the_whole", warm_h=30, check_h=46,
    tools=["barmodel", "fractionbar", "counters", "multchart", "grid"],
    grade="Grade 4",
    title="Find the whole",
    ican="I can find the whole when I know a fraction of it.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 6",
    student_intro="In this lesson we will find the whole when we know a fraction of it.",
    warm4=[
        calc("9 × 6 =", "54", "Multiply", "fluency"),
        Wm("Find the time from 3:15 to 3:45." + f'<div class="vis">{timeline("3:15", "3:45", labels=["3:30"])}</div>' + big("{B} minutes"), "30", "From 3:15 to 3:45 is ___ minutes.", "Time", "last term"),
        calc("347 + 286 =", "633", "Add", "last month"),
        Wm(f'Which number is a factor of 24? Circle.{choices(["5", "7", "8"])}', "8", "Which number is a factor of 24: 5, 7 or 8?",
           "Factors", "last term"),
    ],
    prereq=[
        dict(q=big("6 × 5 = {B}"), a="30", slide="6 × 5 = ___"),
        dict(q=big("20 ÷ 2 = {B}"), a="10", slide="20 ÷ 2 = ___"),
        dict(q=big("1/4 of 20 = {B}"), a="5", slide="1/4 of 20 = ___"),
    ],
    intro=dict(
        vocab=[("whole", "all of the amount: every part"), ("equal parts", "parts that are all the same size"),
               ("unit fraction", "1 part of the whole, like 1/4")],
        svg=bar2(4, ["5", "5", "5", "5"], total="?", shade=1, frac=(1, 4)),
        rule="If 1/4 is 5, every part is 5. The whole is 4 parts: 5 × 4 = 20. If 2/5 is 6, 1 part is 6 ÷ 2 = 3, and the whole is 3 × 5 = 15.",
        stem="If ___ is 1 part, the whole is ___ × ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="1/4 of a number is 5. Find the whole.", svg=bar2(4, ["5"], total="?", shade=1, frac=(1, 4)),
             work=fr("The whole is 5 × 4 = {B}"), a="20"),
        dict(wide=True, prompt="2/5 of a number is 6. Find the whole.", svg=bar2(5, ["?", "?"], total="?", shade=2, frac=(2, 5)),
             work=frs("1 part: 6 ÷ 2 = {B}", "The whole: {B} × 5 = {B}"), a="3. 3 × 5 = 15."),
    ],
    wedo=[
        dict(wide=True, prompt="1/3 of a number is 8. Complete the bar model. Find the whole.",
             svg=bar2(3, ["8", "?", "?"], total="?", shade=1, frac=(1, 3)), work=fr("The whole is {B}"), a="8, 8. The whole is 24."),
        dict(prompt="3/4 of a number is 30. Find the whole.", work=frs("1 part: 30 ÷ 3 = {B}", "The whole: {B}"), a="10. 40."),
        dict(prompt="Ali says: “2/7 of a number is 20, so the whole is 20 ÷ 7.” Is Ali right? Explain.", work=yes_no() + lines(1),
             a="No. 2 parts are 20, so 1 part is 20 ÷ 2 = 10. The whole is 10 × 7 = 70."),
        dict(prompt="Sara has run 2/3 of a race. She has run 3,000 m. How long is the race?", work=fr("{B} m"),
             a="4,500 m (3,000 ÷ 2 = 1,500, 1,500 × 3 = 4,500)"),
    ],
    youdo=[
        dict(stars=1, prompt="1/6 of a number is 5. Find the whole.", svg=bar2(6, ["5"], total="?", shade=1, frac=(1, 6)),
             work=fr("The whole is {B}"), a="30"),
        dict(stars=1, prompt="2/3 of a number is 30. Find the whole.", svg=bar2(3, ["?", "?"], total="?", shade=2, frac=(2, 3)),
             work=frs("1 part = {B}", "The whole is {B}"), a="15. 45."),
        dict(stars=1, prompt="1/8 of a number is 7. Find the whole.", work=fr("The whole is {B}"), a="56 (7 × 8)"),
        dict(stars=2, prompt="5/6 of a number is 45. What is the whole? Circle one.", work=mc(["9", "54", "37", "270"]),
             a="b) 54 (45 ÷ 5 = 9, 9 × 6 = 54)"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("If 1/5 is 4, the whole is 20.", "If 2/3 is 12, the whole is 36.", "If 3/4 is 9, the whole is 12."),
             a="True. False (18). True."),
        dict(stars=2, wide=True, work=True, multistep=True,
             prompt="Majid drinks 3/4 of a bottle of juice. There is 100 ml left. How much juice was in the full bottle?",
             a="100 ml is 1/4. Whole: 100 × 4 = 400 ml."),
        dict(stars=3, prompt="A: 3/4 of a number is 30. B: 5/6 of a number is 30. Which whole is greater? Explain.",
             work=f'<p class="frame">{pick("A", "B")}</p>' + lines(1),
             a="A: 1 part 10, whole 40. B: 1 part 6, whole 36. A is greater."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A school spends 2/5 of its money on books. It spends QR 600 on books. How much money does the school have? How much is left?",
             a="600 ÷ 2 = 300. Whole: 300 × 5 = QR 1,500. Left: 1,500 − 600 = QR 900."),
    ],
    exit=[
        dict(wide=True, prompt="1/5 of a number is 9. What is the whole?", work=fr("The whole is {B}"), a="45 (9 × 5)"),
        dict(wide=True, prompt="2/7 of a number is 8. What is the whole?", work=frs("1 part = {B}", "The whole is {B}"), a="4. 28 (4 × 7)."),
    ],
)

# ---------- Guide D (Y5 Spr B2 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 6 · Find the whole"
L["guide_url"] = "https://drive.google.com/file/d/13viHEdLM2h3jwHQx0zvibVoeTWu1i04e/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When we know a fraction of a number, we find 1 part, then all the parts: “If 2 parts are 6, 1 part is 3, so the whole is 3 × 5 = 15.”</p>
<div class="dnm"><b>Do not miss:</b> the number given is a part, not the whole. Divide by the numerator to find 1 part; multiply by the denominator to find the whole. The whole is always greater than the part.</div>
<h4>Key model</h4><p>A bar model with the whole as a “?” on top and the known parts labeled.</p>
<h4>Avoid</h4><p>Finding the fraction of the number given (6 ÷ 5 × 2). Ask: “Is 6 the whole or a part?”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), time (last term), column addition (last month), factors (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>6 × 5 = 30.</li><li>20 ÷ 2 = 10.</li><li>1/4 of 20 = 5.</li></ul>
<div class="dnm"><b>Gate:</b> if fraction of an amount is not secure, reteach it with a bar model first: today runs it backward.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of the amount</li><li><b>equal parts</b> = parts all the same size</li><li><b>unit fraction</b> = 1 part of the whole</li></ul>
<h4>Teacher words</h4><ul><li>“Is this number the whole or a part?”</li><li>“If 1 part is 5, what are all the other parts?”</li><li>“Will the whole be greater or less than 5?”</li></ul>
<h4>Routine</h4><p>Draw the bar → label the known parts → find 1 part (÷ numerator) → write it in every part → whole (× denominator) → check: is the whole greater?</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1/4 is 5: whole 20.</li><li>2/5 is 6: 1 part 3, whole 15.</li></ol>
<h4>Watch for</h4><ul><li><b>Divides by the denominator:</b> “6 is 2 parts. Share it into 2.”</li><li><b>Stops at 1 part:</b> “That is 1 part. How many parts in the whole?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says “1 part is ___”. B says “so the whole is ___ × ___ = ___”. Swap.</p>
<h4>Watch for</h4><ul><li><b>Ali's error (20 ÷ 7):</b> “20 is 2 parts. Find 1 part first.”</li></ul>
<h4>If stuck</h4><p>Put counters in the known part, copy them into every part, then count all.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Multiplication charts on every desk. The word problems have grid paper: draw the bar first.</p>
<h4>Skip if overloaded</h4><p>Protect: unit and non-unit fractions with a bar. Leave the compare and the school money (★★★) until both steps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/5 is 9: whole 45. Unit fraction.</li><li>2/7 is 8: 1 part 4, whole 28. Non-unit, 2 steps.</li></ul>
<h4>Show call</h4><p>Show “2/5 of a number is 10, so the whole is 4.” “What did they do?” (Found 2/5 of 10.) “What is the whole?” (25.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“If ___ is 1 part, the whole is ___ × ___ = ___.” “If ___ parts are ___, 1 part is ___.”</p><h4>Support</h4><p>Counters, fraction bars, a multiplication chart, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; a clock for box 2; grid paper for box 3; a multiplication chart for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: whole, equal parts and unit fraction.",
                       point="Equal parts are all the same size, so when we know 1 part we know them all. The whole is all the parts together.",
                       ell="Point: “part”, “whole”. Gesture: one hand for a part, two arms wide for the whole. Frame: “If ___ is 1 part, the whole is ___.”",
                       student="“If 1/4 is 5, the whole is 5 × 4 = 20.” Choral, partner, alone.",
                       tier2="5 counters in 1 part; copy 5 counters into every part; count all 20.",
                       watch="Students who give 5 ÷ 4. Response: “Is 5 the whole or a part? The whole is bigger.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we multiply 6 by 5.", point="6 × 5 = 30: 5 parts of 6.", say="“5 groups of 6.”", ell="Frame: “6 × 5 = 30.”",
        tier2="Count in 5s six times.", watch="Writing 11 (adding). Response: “Groups of: multiply.”", tools=[{"k": "multchart", "hit": [6, 5]}]),
    _gd(intro="In this problem we divide 20 by 2.", point="20 ÷ 2 = 10: 20 shared into 2 equal parts.", say="“Share 20 into 2.”",
        ell="Frame: “20 ÷ 2 = 10.”", tier2="20 counters into 2 groups.", watch="Writing 18. Response: “Share, do not take away.”",
        tools=[{"k": "counters", "n": 20, "rows": 10}]),
    _gd(intro="In this problem we find 1/4 of 20.", point="1/4 of 20 = 5: 20 split into 4 equal parts.", say="“How many equal parts?”",
        ell="Frame: “1/4 of 20 = 5.”", tier2="Fraction bar with 4 parts.", watch="Writing 80. Response: “A fraction of 20 is less than 20.”",
        stuck="Gate: if fraction of an amount is not secure, reteach it with a bar first.",
        tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the whole when 1/4 is 5.", point="Equal parts: if 1 part is 5, every part is 5. 4 parts: 5 × 4 = 20.",
        steps="1. 5 is 1 part, not the whole. 2. Write 5 in every part. 3. 4 parts: 5 × 4 = 20. 4. Check: 1/4 of 20 = 5.",
        say="“Is 5 the whole or a part? If 1 part is 5, what are the others?”", student="“If 1/4 is 5, the whole is 5 × 4 = 20.”",
        ell="Point to each part and say “5”. Students echo.", tier2="Put 5 counters in each part; count all.",
        watch="Writing 5 ÷ 4. Response: “The whole is bigger than a part.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?"}]),
    _gd(intro="In this problem we find the whole when 2/5 is 6.", point="2 parts are 6, so 1 part is 3. The whole is 5 parts: 3 × 5 = 15.",
        steps="1. 6 is 2 parts. 2. 1 part: 6 ÷ 2 = 3. 3. 5 parts: 3 × 5 = 15. 4. Check: 2/5 of 15 = 6.",
        say="“2 parts are 6. What is 1 part?”", student="“If 2 parts are 6, 1 part is 3. The whole is 15.”",
        ell="Frame: “If ___ parts are ___, 1 part is ___.”", tier2="6 counters shared into the 2 shaded parts.",
        watch="Dividing 6 by 5. Response: “6 is in the 2 shaded parts. Share it into 2.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": "?"}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we complete the bar and find the whole.", point="1/3 is 8, so each of the 3 parts is 8: 24.",
        say="“Write 8 in each part.”", ell="Frame: “If 8 is 1 part, the whole is ___.”", tier2="8 counters in each part.",
        watch="Writing 8 as the whole. Response: “8 is just the shaded part.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?"}]),
    _gd(intro="In this problem we find the whole when 3/4 is 30.", point="3 parts are 30, so 1 part is 10. 4 parts: 40.",
        say="“Draw the bar in the air: 4 parts, 3 shaded.”", ell="Frame: “If 3 parts are 30, 1 part is ___.”",
        tier2="Draw a 4-part bar on a whiteboard.", watch="Writing 10 as the whole. Response: “That is 1 part. How many parts in the whole?”",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
    _gd(intro="In this problem we check Ali's idea.", point="20 is 2 parts, so divide by 2 (the numerator), then multiply by 7: 70.",
        say="“Is 20 one part or 2 parts?”", student="“Ali is not right because 20 is 2 parts.”", ell="Frame: “Ali is not right because ___.”",
        tier2="Bar with 7 parts, 2 shaded, labeled 20.", watch="Agreeing with Ali. Response: “The whole must be greater than 20.”",
        tools=[{"k": "fractionbar", "den": 7, "shaded": 2}]),
    _gd(intro="In this problem we find how long the race is.", point="2/3 is 3,000 m, so 1/3 is 1,500 m. The race is 3 parts: 4,500 m.",
        say="“Is 3,000 m the whole race or a part?”", ell="Pre-teach “race” and “so far”. Frame: “The race is ___ m.”",
        tier2="Bar with 3 parts; write 3,000 under 2 of them.", watch="Writing 2,000 (2/3 of 3,000). Response: “3,000 is what she ran. The race is longer.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 1500, "total": "?"}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the whole when 1/6 is 5.", point="★ 1 part is 5; 6 parts: 30.",
        steps="1. Write 5 in every part. 2. 5 × 6 = 30.", tell="“The whole is greater than the part.”", ell="Frame: “The whole is 5 × 6 = ___.”",
        tier2="5 counters in each part.", watch="Writing 11 (5 + 6). Response: “6 parts of 5: multiply.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 6, "each": 5, "total": "?"}]),
    _gd(intro="In this problem we find the whole when 2/3 is 30.", point="★ 2 parts are 30, so 1 part is 15; 3 parts: 45.",
        steps="1. 30 ÷ 2 = 15. 2. Write 15 in each part. 3. 15 × 3 = 45.", tell="“Find 1 part first.”",
        ell="Frame: “If 2 parts are 30, 1 part is ___.”", tier2="Count in 15s: 15, 30, 45.", watch="Writing 20 (2/3 of 30). Response: “30 is a part, not the whole.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 15, "total": "?"}]),
    _gd(intro="In this problem we find the whole when 1/8 is 7.", point="★ 8 parts of 7: 56.",
        steps="1. 1 part is 7. 2. 8 parts: 7 × 8 = 56.", tell="“Multiply by the denominator.”", ell="Frame: “7 × 8 = ___.”",
        tier2="Multiplication chart.", watch="Writing 15. Response: “8 groups of 7.”", tools=[{"k": "multchart", "hit": [7, 8]}]),
    _gd(intro="In this problem we choose the whole.", point="★★ 45 ÷ 5 = 9, 9 × 6 = 54. 9 is only 1 part.",
        steps="1. 45 ÷ 5 = 9. 2. 9 × 6 = 54. 3. Circle b.", tell="“Look out: one answer is only 1 part.”",
        ell="Read the 4 choices aloud.", tier2="Draw a 6-part bar, 5 shaded.", watch="Circling 9. Response: “That is 1 part. The whole is 6 parts.”",
        tools=[{"k": "fractionbar", "den": 6, "shaded": 5}]),
    _gd(intro="In this problem we check if each sentence is true.", point="★★ 4 × 5 = 20 ✓. 12 ÷ 2 × 3 = 18, not 36. 9 ÷ 3 × 4 = 12 ✓.",
        steps="1. Find 1 part. 2. Multiply by the denominator. 3. Same: True. Not the same: False.", tell="“Find 1 part first in each one.”",
        ell="Teach True = right, False = not right.", tier2="One line at a time; draw each bar.",
        watch="Calling the second one true (12 × 3). Response: “12 is 2 parts. 1 part is 6.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 2}]),
    _gd(intro="In this problem we find how much juice was in the bottle.", point="★★ Majid drank 3/4, so 100 ml left is 1/4. Whole: 400 ml.",
        steps="1. Drank 3/4, so 1/4 is left. 2. 1/4 is 100 ml. 3. Whole: 100 × 4 = 400 ml.", tell="“Which part is the 100 ml?”",
        ell="Pre-teach “left” and “full”. Frame: “The full bottle had ___ ml.”", tier2="Draw a 4-part bar on the grid: 3 drunk, 1 left.",
        watch="Writing 75 (3/4 of 100). Response: “100 ml is the part left, not the whole.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 100, "total": "?"}]),
    _gd(intro="In this problem we compare 2 wholes.", point="★★★ 3/4 is 30 gives 40; 5/6 is 30 gives 36. More parts for 30 means smaller parts.",
        steps="1. A: 3 parts are 30, 1 part 10, whole 40. 2. B: 5 parts are 30, 1 part 6, whole 36. 3. Circle A.",
        tell="“Find both wholes before you choose.”", ell="Frame: “___ is greater because ___.”", tier2="Write the part in each box first.",
        watch="Choosing 5/6 because 5/6 is bigger. Response: “30 is split into more parts, so each part is smaller.”", reveals="Reasons about part size."),
    _gd(intro="In this problem we find the whole and what is left.", point="★★★ 2/5 is QR 600, so 1/5 is QR 300; whole QR 1,500; left QR 900.",
        steps="1. 600 ÷ 2 = 300. 2. Whole: 300 × 5 = 1,500. 3. Left: 1,500 − 600 = 900 (or 3 parts: 300 × 3).",
        tell="“There are 2 questions. Answer both.”", ell="Pre-teach “spends” and “left”. Frame: “The school has QR ___.”",
        tier2="Draw a 5-part bar on the grid, 2 parts shaded.", watch="Stopping at QR 1,500. Response: “Read the last question again.”",
        reveals="Uses the whole in a 2-step money problem. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "equal", "groups": 5, "each": 300, "total": "?"}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the whole when 1/5 is 9.", point="9 × 5 = 45.", reveals="Finds the whole from a unit fraction.",
        ell="Read it aloud.", tier2="Allow a fraction bar.", watch="Writing 9 ÷ 5. Note it; reteach part and whole."),
    _gd(intro="In this problem we find the whole when 2/7 is 8.", point="8 ÷ 2 = 4, 4 × 7 = 28.", reveals="Uses the 2-step method for a non-unit fraction.",
        ell="Read it aloud. Point to each box.", tier2="Allow a fraction bar.", watch="Writing 56 (8 × 7). Note it; reteach finding 1 part."),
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


BMW = lambda g, e: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", "answer": g * e}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s, "labelParts": True}
MC = lambda r, c: {"k": "multchart", "hit": [r, c]}


def _whole(n, d, part, one, whole):
    """support card for 'n/d of a number is part': cubes in the known parts, then copy 1 part into every part."""
    fw = f"{n} {'part' if n == 1 else 'parts'}"
    c = ([f"Make a strip of {d} equal paper parts. Put {part} cubes on the {fw} we know."] +
         ([f"Share the {part} cubes into the {n} parts: {one} in each."] if n > 1 else []) +
         [f"Put {one} cubes in every part.", f"Count all the cubes: {one} × {d} = {whole}."])
    v = [f"Draw a bar with {d} equal parts. Shade {n}. Write {part} under the shaded {fw}.",
         f"Write {one} in every part. The whole: {one} × {d} = {whole}."]
    return _sup(c, v, f"“{part} is {fw}, not the whole. 1 part is {one}. The whole is {d} parts.”", [BMW(d, one), FB(d, n)])


_add_support(L, {
    "prereq": [
        _sup(["Make 6 rows of 5 counters.", "Count in 5s: 5, 10, 15, 20, 25, 30."], ["Draw a 6 by 5 array. Count in 5s down the rows."],
             "“6 groups of 5 is 30.”", [{"k": "array", "rows": 6, "cols": 5, "showTotal": True}, MC(6, 5)]),
        _sup(["Take 20 counters.", "Share them into 2 groups, one at a time.", "Count one group: 10."], ["Draw a bar of 20 split into 2 equal parts. Each part is 10."],
             "“20 shared into 2 equal groups is 10 in each.”", [{"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}]),
        _sup(["Take 20 counters.", "Share them into 4 equal groups.", "1 group is 1 quarter: 5."], ["Draw a bar of 20 in 4 equal parts. Write 5 in each part."],
             "“1 quarter is 1 of 4 equal parts.”", [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, FB(4, 1)]),
    ],
    "ido": [_whole(1, 4, 5, 5, 20), _whole(2, 5, 6, 3, 15)],
    "wedo": [_whole(1, 3, 8, 8, 24), _whole(3, 4, 30, 10, 40),
             _sup(["Make 7 equal paper parts. Put 20 cubes on 2 parts: 10 on each.", "Put 10 cubes on every part.", "Count: 10 × 7 = 70. Ali's 20 ÷ 7 is less than 20."],
                  ["Draw a bar with 7 parts, 2 shaded. Write 20 under the 2 parts.", "1 part: 20 ÷ 2 = 10. Whole: 10 × 7 = 70."],
                  "“The whole is greater than the part. 20 is 2 parts, so share by 2.”", [BMW(7, 10), FB(7, 2)]),
             _sup(["Use 3 strips for the race: 3 parts.", "Put 3,000 on 2 strips: 1,500 on each.", "3 strips: 1,500 × 3 = 4,500 m."],
                  ["Draw a bar with 3 parts, 2 shaded. Write 3,000 m under the 2 parts.", "1 part: 1,500 m. Whole: 4,500 m."],
                  "“She ran 2 parts. The race is 3 parts.”", [BMW(3, 1500), FB(3, 2)])],
    "youdo": [_whole(1, 6, 5, 5, 30), _whole(2, 3, 30, 15, 45), _whole(1, 8, 7, 7, 56), _whole(5, 6, 45, 9, 54),
              _sup(["Do each row with cubes on a paper strip.", "1 fifth is 4: 5 parts of 4 is 20. True.", "2 thirds is 12: 1 part 6, 3 parts 18. False.", "3 quarters is 9: 1 part 3, 4 parts 12. True."],
                   ["Draw 3 bars: 5 parts, 3 parts, 4 parts.", "Write 1 part in every part. Multiply."],
                   "“Find 1 part first in each one.”", [BMW(5, 4), BMW(3, 6), BMW(4, 3)]),
              _sup(["Use a pitcher strip in 4 equal parts. 3 parts are drunk.", "1 part is left: 100 ml.", "4 parts: 100 × 4 = 400 ml."],
                   ["Draw a bar with 4 parts. Cross out 3. Write 100 ml in the last part.", "Write 100 in every part: 400 ml."],
                   "“The 100 ml is the 1 part left.”", [BMW(4, 100), FB(4, 3)]),
              _sup(["A: put 30 cubes on 3 parts: 10 each. 4 parts: 40.", "B: put 30 cubes on 5 parts: 6 each. 6 parts: 36.", "Compare 40 and 36."],
                   ["Draw 2 bars: 4 parts with 3 shaded, 6 parts with 5 shaded.", "Write 1 part in each. 40 is greater than 36."],
                   "“30 shared into more parts makes smaller parts.”", [BMW(4, 10), BMW(6, 6)]),
              _sup(["Use 5 equal strips. Put QR 600 on 2 strips: QR 300 each.", "5 strips: QR 1,500.", "3 strips are not books: QR 900 left."],
                   ["Draw a bar with 5 parts, 2 shaded, QR 600 under them.", "Write 300 in every part. Whole 1,500. Left: 3 parts, 900."],
                   "“Find 1 part. Then the whole. Then what is left.”", [BMW(5, 300), {"k": "coins", "bills": [100, 100, 100], "total": True}])],
    "exit": [_whole(1, 5, 9, 9, 45), _whole(2, 7, 8, 4, 28)],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 6.", steps=["Think 10 × 6 = 60.", "Take away 1 six: 60 − 6.", "Write 54."],
         point="9 × 6 is 9 groups of 6. 10 sixes are 60, so 9 sixes are 6 less: 54.", ell="Frame: “9 × 6 = 54.”",
         tier2="Count in 6s on a multiplication chart.", watch="Writing 56 or 45. Response: “Count 9 groups of 6.”",
         tools=[MC(9, 6), {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
         support=_sup(["Make 9 rows of 6 counters.", "Count 5 rows: 30. Then 4 rows: 24. 30 + 24 = 54."], ["Draw a 9 by 6 array. Split it after 5 rows."],
                      "“5 sixes and 4 sixes make 9 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we find the time from 3:15 to 3:45.", steps=["Start at 3:15.", "Count on in 5s or jump 30 minutes.", "Write 30."],
         point="The minute hand moves from 3 to 9: half way around, so 30 minutes.", ell="Frame: “From 3:15 to 3:45 is 30 minutes.”",
         tier2="Count the 5-minute jumps on a clock: 6 jumps.", watch="Writing 45 (read the end time). Response: “How long, not what time.”",
         tools=[{"k": "clock", "time": "3:15", "to": "3:45"}],
         support=_sup(["Set a clock to 3:15.", "Move the minute hand in 5-minute jumps to 3:45.", "Count the jumps: 6 fives = 30."],
                      ["Draw a time line from 3:15 to 3:45 in 5s. Count the jumps."], "“How many minutes pass?”",
                      [{"k": "clock", "time": "3:15", "to": "3:45"}, {"k": "numberline", "from": 15, "to": 45, "step": 5, "labels": "all", "jumps": [[15, 45, "30 min"]]}])),
    _gd0(intro="In this box we add 347 + 286.", steps=["Ones: 7 + 6 = 13. Exchange 10 ones.", "Tens: 4 + 8 + 1 = 13. Exchange 10 tens.", "Hundreds: 3 + 2 + 1 = 6. Write 633."],
         point="When a place has 10 or more, we exchange 10 for 1 in the next place.", ell="Frame: “347 + 286 = 633.”",
         tier2="Base 10 on a place value chart.", watch="Writing 523 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”",
         tools=[{"k": "column", "op": "+", "a": 347, "b": 286}],
         support=_sup(["Build 347 and 286 with base 10.", "Put the ones together: 13. Swap 10 ones for 1 ten.", "Tens: 13. Swap 10 tens for 1 hundred. Read 633."],
                      ["Number line: 347, jump 200 to 547, jump 80 to 627, jump 6 to 633."], "“10 ones make 1 ten. 10 tens make 1 hundred.”",
                      [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "347"}, {"k": "numberline", "from": 340, "to": 640, "step": 20, "labels": "ends", "open": True, "jumps": [[347, 547, "+200"], [547, 627, "+80"], [627, 633, "+6"]]}])),
    _gd0(intro="In this box we find a factor of 24.", steps=["Try each number: does it go into 24?", "3 × 8 = 24. 5 and 7 do not.", "Circle 8."],
         point="A factor divides the number with nothing left over. 8 × 3 = 24, so 8 is a factor.", ell="Frame: “8 is a factor of 24 because 8 × 3 = 24.”",
         tier2="Make arrays of 24 counters.", watch="Circling 7 or 5. Response: “Can you make equal rows of 7 with 24?”",
         tools=[{"k": "array", "rows": 3, "cols": 8, "showTotal": True}, MC(3, 8)],
         support=_sup(["Take 24 counters.", "Try rows of 5, 7 and 8.", "Only rows of 8 come out equal: 3 rows."], ["Draw a 3 by 8 array: 24."],
                      "“A factor makes equal rows with none left.”", [{"k": "array", "rows": 3, "cols": 8, "showTotal": True}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "6"}],
        [{"k": "clock", "time": "3:15", "to": "3:45"}, {"k": "timeline", "start": "3:15", "end": "3:45", "ticks": 5}, {"k": "numberline", "from": 15, "to": 45, "step": 5, "labels": "all", "jumps": [[15, 45, "30 min"]]}],
        [{"k": "column", "op": "+", "a": 347, "b": 286}, {"k": "base10", "a": 347, "b": 286, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "347"}],
        [{"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "multchart", "hit": [3, 8]}, {"k": "grid", "cols": 8, "rows": 3}],
    ],
    "prereq": [
        [{"k": "multchart", "hit": [6, 5]}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "5"}],
        [{"k": "counters", "n": 20, "rows": 10}, {"k": "sharemat", "total": 20, "groups": 2, "mode": "share", "answer": 10}, {"k": "barbuilder", "story": "20 ÷ 2 =", "target": {"mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?"}, {"k": "fractionofset", "total": 20, "num": 1, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?"}, {"k": "fractionofset", "total": 5, "num": 1, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": "?"}, {"k": "fractionofset", "total": 6, "num": 2, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 2, "labelParts": True}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?"}, {"k": "fractionofset", "total": 8, "num": 1, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 1, "labelParts": True}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionofset", "total": 30, "num": 3, "den": 4}, {"k": "barbuilder", "story": "3/4 of a number is 30. Find the whole.", "target": {"mode": "equal", "groups": 4, "each": 10, "total": "?", "answer": 40}}],
        [{"k": "fractionbar", "den": 7, "shaded": 2}, {"k": "fractionofset", "total": 20, "num": 2, "den": 7}, {"k": "sharemat", "total": 20, "groups": 7, "mode": "share", "answer": 2}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 1500, "total": "?"}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}, {"k": "barbuilder", "story": "Sara has run 2/3 of a race. She has run 3,000 m. How long is the race?", "target": {"mode": "equal", "groups": 3, "each": 1500, "total": "?"}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 5, "total": "?"}, {"k": "fractionofset", "total": 5, "num": 1, "den": 6}, {"k": "fractionbar", "den": 6, "shaded": 1, "labelParts": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 15, "total": "?"}, {"k": "fractionofset", "total": 30, "num": 2, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}],
        [{"k": "multchart", "hit": [7, 8]}, {"k": "fractionofset", "total": 7, "num": 1, "den": 8}, {"k": "fractionbar", "den": 8, "shaded": 1, "labelParts": True}],
        [{"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "fractionofset", "total": 45, "num": 5, "den": 6}, {"k": "barbuilder", "story": "5/6 of a number is 45. What is the whole? Circle one.", "target": {"mode": "equal", "groups": 6, "each": 9, "total": "?", "answer": 54}}],
        [{"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "barbuilder", "story": "Circle True or False for each one.", "target": {"mode": "equal", "groups": 5, "each": 4, "total": "?", "answer": 20}}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "2/3"}]}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 100, "total": "?"}, {"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}, {"k": "barbuilder", "story": "Majid drinks 3/4 of a bottle of juice. There is 100 ml left. How much juice was in the full bottle?", "target": {"mode": "equal", "groups": 4, "each": 100, "total": "?"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 10, "total": "?", "answer": 40}, {"k": "fractionofset", "total": 30, "num": 3, "den": 4}, {"k": "barbuilder", "story": "A: 3/4 of a number is 30. B: 5/6 of a number is 30. Which whole is greater? Explain.", "target": {"mode": "equal", "groups": 4, "each": 10, "total": "?", "answer": 40}}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 300, "total": "?"}, {"k": "barbuilder", "story": "A school spends 2/5 of its money on books. It spends QR 600 on books. How much money does the school have? How much is left?", "target": {"mode": "equal", "groups": 5, "each": 300, "total": "?"}}, {"k": "coins", "bills": [100, 100, 100], "total": True}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 9, "total": "?", "answer": 45}, {"k": "fractionofset", "total": 9, "num": 1, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 1, "labelParts": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "fractionofset", "total": 8, "num": 2, "den": 7}, {"k": "fractionbar", "den": 7, "shaded": 2, "labelParts": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "clock", "time": "3:15", "to": "3:45"}, [{"k": "timeline", "start": "3:15", "end": "3:45", "ticks": 5}, {"k": "clock", "time": "3:15", "to": "3:45"}]),
        ([{"k": "base10", "a": 347, "b": 286, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "347"}], {"k": "numberline", "from": 340, "to": 640, "step": 20, "labels": "ends", "open": True, "jumps": [[347, 547, "+200"], [547, 627, "+80"], [627, 633, "+6"]]}),
        ({"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ([{"k": "sharemat", "total": 20, "groups": 2, "mode": "share", "answer": 10}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}], {"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}),
        ([{"k": "fractionofset", "total": 20, "num": 1, "den": 4}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?"}], {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "fractionbar", "den": 4, "shaded": 1, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "fractionbar", "den": 5, "shaded": 2, "labelParts": True}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?", "answer": 24}, {"k": "fractionbar", "den": 3, "shaded": 1, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 10, "total": "?", "answer": 40}, {"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 7, "each": 10, "total": "?", "answer": 70}, {"k": "fractionbar", "den": 7, "shaded": 2, "labelParts": True}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 2}}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}], {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "equal", "groups": 6, "each": 5, "total": "?", "answer": 30}, {"k": "fractionbar", "den": 6, "shaded": 1, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 15, "total": "?", "answer": 45}, {"k": "fractionbar", "den": 3, "shaded": 2, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 8, "each": 7, "total": "?", "answer": 56}, {"k": "fractionbar", "den": 8, "shaded": 1, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 6, "each": 9, "total": "?", "answer": 54}, {"k": "fractionbar", "den": 6, "shaded": 5, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "fractionbar", "den": 3, "shaded": 2}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 100, "total": "?", "answer": 400}, {"k": "fractionbar", "den": 4, "shaded": 3, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 10, "total": "?", "answer": 40}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 10, "total": "?", "answer": 40}),
        ({"k": "coins", "bills": [100, 100, 100], "total": True}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 300, "total": "?", "answer": 1500}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 9, "total": "?", "answer": 45}, {"k": "fractionbar", "den": 5, "shaded": 1, "labelParts": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "fractionbar", "den": 7, "shaded": 2, "labelParts": True}),
    ],
})
# ---- end best tools ----
