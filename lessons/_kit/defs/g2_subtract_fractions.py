"""G2 · Subtract fractions (support block).
Sources: WRM Y3 Summer Block 1 Step 2 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py): bars with parts
crossed out (take away), two bars compared (difference), part-whole models, and stacked-fraction number sentences with
write-in boxes. Fractions are always stacked. Within one whole, same denominator."""
import svg
from lessons import _gd, coins_svg
from defs._g3_fractions import cbar as _cbar, pwf, eqm, col, says, diffbar as _diffbar


def cbar(d, parts=(), **k):
    k.setdefault('w', 260); k.setdefault('h', 46)
    return shown(_cbar(d, parts, **k))


def diffbar(d, a, b, **k):
    k.setdefault('w', 260); k.setdefault('h', 40); k.setdefault('gap', 34)
    return shown(_diffbar(d, a, b, **k))

from defs._yb03 import eq, calc, W, pv3, shown, picks

E = lambda *items, fs=30: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=14)
MINUS = "−"

L = dict(
    id="G2_Subtract_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "partwhole", "barmodel"],
    grade="Grade 2",
    title="Subtract fractions",
    ican="I can subtract fractions with the same denominator.",
    ccss="4.NF.B.3",
    wrm="WRM Year 3 · Summer Block 1 · Step 2",
    warm_domains=["Multiply", "Place value", "Money", "Time"],
    prereq=[
        dict(q=f'Complete.{E((3, 7), "+", (2, 7), "=", (None, 7), fs=28)}', a="5/7", slide="3/7 + 2/7 = ___"),
        dict(q="Find the difference between 9 and 3." + eq("{B}"), a="6", slide="What is the difference between 9 and 3? ___"),
        dict(q=f'Find the fraction shaded.{cbar(6, [4], w=230, h=40)}{E((None, None), fs=28)}', a="4/6", slide="4 of 6 equal parts are shaded. What fraction is shaded?"),
    ],
    intro=dict(
        vocab=[("numerator", "how many parts: subtract these"), ("denominator", "how many equal parts in 1 whole: it stays the same"), ("difference", "how much more one is than the other")],
        svg=pic(cbar(7, [5], cross=3), E((5, 7), MINUS, (3, 7), "=", (2, 7))),
        rule="Same denominator: subtract the numerators. The denominator stays the same.",
        stem="___ sevenths subtract ___ sevenths is ___ sevenths.",
    ),
    ido=[
        dict(prompt="Take away. Use the bar.", svg=pic(cbar(7, [5], cross=3), E((5, 7), MINUS, (3, 7), "=", (None, 7))), work="", a="2/7",
             notes="DO: Shade 5 sevenths. Cross out 3. SAY: '5 sevenths subtract 3 sevenths is 2 sevenths.' ASK: 'Did the parts change size?' (No. They are still sevenths.)"),
        dict(prompt="Amir did 9/10 of his homework. Mo did 3/10. Find how much more Amir did.",
             svg=pic(diffbar(10, 9, 3), E((9, 10), MINUS, (3, 10), "=", (None, 10))), work="", a="6/10",
             notes="SAY: 'Compare the two bars. Amir has 9 tenths, Mo has 3 tenths. The difference is the gap: 6 tenths.' ASK: 'Is it the same as taking away?' (Yes: 9/10 − 3/10 = 6/10.)"),
    ],
    wedo=[
        dict(prompt="Take away. Use the bar.", svg=pic(cbar(9, [8], cross=5), E((8, 9), MINUS, (5, 9), "=", (None, None))), work="", a="3/9",
             notes="Partners: A crosses out 5 parts, B says the stem: '8 ninths subtract 5 ninths is 3 ninths.'"),
        dict(prompt="Khadija read 5/6 of a book. Tariq read 2/6. Find how much more Khadija read.",
             svg=pic(diffbar(6, 5, 2), E((5, 6), MINUS, (2, 6), "=", (None, None))), work="", a="3/6",
             notes="ASK: 'How many more sixths does the top bar have?' Count the gap together: 3 sixths."),
        dict(prompt="Complete the part-whole model.", svg=pic(pwf((7, 11), [(2, 11), None]), E((7, 11), MINUS, (2, 11), "=", (None, None))), work="", a="5/11",
             notes="ASK: 'The whole is 7 elevenths. One part is 2 elevenths. What is the other part?' SAY: 'A part-whole model shows a subtraction.'"),
        dict(prompt="Find the missing numerator.", svg=E((None, 10), MINUS, (4, 10), "=", (5, 10)), work="", a="9",
             notes="THINK ALOUD: 'Something subtract 4 tenths is 5 tenths. I add back: 5 + 4 = 9. So 9 tenths.' Check with a bar."),
    ],
    youdo=[
        dict(stars=1, prompt="Take away. Use the bar.", svg=pic(cbar(5, [3], cross=1), E((3, 5), MINUS, (1, 5), "=", (None, 5))), work="", a="2/5"),
        dict(stars=1, prompt="Take away. Use the bar.", svg=pic(cbar(8, [6], cross=1), E((6, 8), MINUS, (1, 8), "=", (None, None))), work="", a="5/8"),
        dict(stars=1, prompt="Find the difference. Use the bars.", svg=pic(diffbar(7, 6, 2), E((6, 7), MINUS, (2, 7), "=", (None, None))), work="", a="4/7"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pwf((4, 5), [(3, 5), None]), work="", a="1/5"),
        dict(stars=2, prompt="Complete.", svg=E((8, 11), MINUS, (3, 11), "=", (None, None)), work="", a="5/11"),
        dict(stars=2, prompt="Jassim has 7/8 of a bar. Jassim eats 4/8. Find the fraction left.",
             svg=pic(cbar(8, [7]), E((7, 8), MINUS, (4, 8), "=", (None, None))), work="", a="3/8"),
        dict(stars=3, prompt="Find the missing numerator.", svg=E((8, 9), MINUS, (None, 9), "=", (3, 9), "+", (2, 9), fs=30), work="", a="3"),
        dict(stars=3, prompt="Take away from 1 whole.", svg=pic(cbar(8, [8], cross=3), E("1", MINUS, (3, 8), "=", (None, None))), work="", a="5/8"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=pic(cbar(8, [6], w=340), E((6, 8), MINUS, (2, 8), "=", (None, None))), work="", a="4/8"),
        dict(wide=True, prompt="True or false? Circle one.", svg=E("1", MINUS, (1, 5), "=", (4, 5)), work=picks("True", "False"), a="True (5/5 − 1/5 = 4/5)"),
    ],
)

L["warm4"] = [
    W(calc("6 × 5"), "30", "6 × 5 = ___", "Multiply", "fluency", calc=True),
    W(f'Write the number.<div class="vis">{shown(pv3(3, 2, 0, r=15))}</div>' + eq("{B}"), "320", "Write the number: 3 hundreds, 2 tens, 0 ones. ___", "Place value", "last month"),
    W(f'Count the money.<div class="vis">{coins_svg([25, 25, 25], grade="Grade 2")}</div>' + eq("{B} dirhams"), "75 dirhams",
      "Count the money: 25 dh, 25 dh, 25 dh. ___ dirhams", "Money", "last term"),
    W("Complete." + eq("1 hour = {B} minutes"), "60", "1 hour = ___ minutes", "Time", "last week"),
]
L["student_intro"] = "In this lesson we will subtract fractions with the same denominator."

# ---------- Guide D (Y3 Sum B1 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 1 · Step 2 · Subtract fractions"
L["guide_url"] = "https://drive.google.com/file/d/1TBFQ3Op6mpn4tUy1joJosFJv8eYAhS0m/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When the denominators are the same, subtract the numerators and keep the denominator, because the parts stay the same size: “___ sevenths subtract ___ sevenths is ___ sevenths.”</p>
<div class="dnm"><b>Do not miss:</b> never subtract the denominators. Take away and difference give the same answer.</div>
<h4>Key model</h4><p>A bar cut into equal parts: cross out to take away; two bars to find the difference.</p>
<h4>Avoid</h4><p>Different denominators. Fractions bigger than 1.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, place value, money, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add fractions with the same denominator.</li><li>Difference between 9 and 3.</li><li>Name a shaded fraction.</li></ul>
<div class="dnm"><b>Gate:</b> students must name a fraction from a bar (numerator and denominator). If not, run the instructional assistant pre-teach first: shade and name parts of a bar.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many parts: subtract these</li><li><b>denominator</b> = how many equal parts in 1 whole: it stays the same</li><li><b>difference</b> = how much more one is than the other</li></ul>
<h4>Teacher words</h4><ul><li>“Did the parts change size?”</li><li>“Which number changes? Which stays the same?”</li><li>“Is taking away the same as finding the difference?”</li></ul>
<h4>Routine</h4><p>Shade, cross out, count what is left, say the stem, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Take away: shade, then cross out on one bar.</li><li>Difference: compare two bars, count the gap.</li><li>Link both to the number sentence.</li></ol>
<h4>Watch for</h4><ul><li><b>Subtracting the denominators (2/0):</b> “Did the parts change size?”</li><li><b>Counting crossed-out parts as the answer:</b> “What is left?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A crosses out, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Part-whole: adding instead:</b> “The whole is the biggest. Is the part bigger?”</li><li><b>Missing numerator:</b> “Add back what was taken.”</li></ul>
<h4>If stuck</h4><p>Use a paper strip folded into the parts.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction bars on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: take away with a bar, the difference, and Jassim's bar. Leave the missing numerator and 1 whole until the bar is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 eighths − 2 eighths = 4 eighths. Shows: subtracts the numerators only.</li><li>1 − 1 fifth = 4 fifths: True. Shows: 1 whole is 5 fifths.</li></ul>
<h4>Show call</h4><p>Show 5 sixths − 5 sixths. “What is left? How do you know?” (0.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ sevenths subtract ___ sevenths is ___ sevenths.” “The denominator stays the same because the parts are the same size.”</p><h4>Support</h4><p>Fraction bars and paper strips on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a multiplication chart, base 10, play dirham coins and a clock on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: numerator, denominator, difference.",
    point="The parts stay the same size when we take some away, so the denominator stays the same and only the numerator changes.",
    ell="Pre-teach 3 words only. Point to the top number: “numerator”. Bottom: “denominator”. Students point and say.",
    student="“5 sevenths subtract 3 sevenths is 2 sevenths.” Rehearse: choral, partner, on your own.",
    tier2="Model first: fold a paper strip into 7 parts, shade 5, cross out 3.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 3 sevenths and 2 sevenths.", steps=["Add the numerators: 3 + 2 = 5.", "Keep the denominator: 7.", "Write 5 sevenths."],
        tools=[{"k": "fractionbar", "den": 7, "shaded": 5}], point="Same denominator: add the numerators.", say="“3 sevenths and 2 sevenths?”",
        ell="Frame: “3 sevenths and 2 sevenths is ___ sevenths.”", tier2="Shade a 7-part bar.",
        watch="Writing 5 over 14. Response: “Did the parts change size?”", stuck="Gate: if naming fractions is not secure, run the instructional assistant pre-teach."),
    _gd(intro="In this problem we find the difference between 9 and 3.", steps=["Count on from 3 to 9.", "4, 5, 6, 7, 8, 9: 6 steps.", "Write 6."],
        tools=[{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[3, 9, "?"]]}], point="Difference: how much more 9 is than 3.",
        say="“How much more is 9 than 3?”", ell="Frame: “The difference is ___.”", tier2="Two towers of cubes.",
        watch="Writing 12. Response: “Difference is how much more, not the total.”"),
    _gd(intro="In this problem we name the shaded fraction.", steps=["Count all the parts: 6.", "Count the shaded parts: 4.", "Write 4 over 6."],
        tools=[{"k": "fractionbar", "den": 6, "shaded": 4}], point="Numerator: shaded parts. Denominator: all equal parts.", say="“How many parts? How many shaded?”",
        ell="Frame: “___ out of 6 equal parts are shaded.”", tier2="Touch and count each part.",
        watch="Writing 6 over 4. Response: “The bottom number is all the parts.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we take away 3 sevenths from 5 sevenths.",
        steps=["Shade 5 sevenths.", "Cross out 3 sevenths.", "Count what is left: 2 sevenths.", "Write 2 over 7."],
        tools=[{"k": "fractionbar", "den": 7, "shaded": 5}],
        point="The parts stay sevenths, so only the count of parts changes: 5 − 3 = 2.", say="“Did the parts change size?”",
        student="“5 sevenths subtract 3 sevenths is 2 sevenths.”",
        ell="Point to the numerator and the denominator as you say them.", tier2="Fold a paper strip into 7 and cross out parts.",
        watch="Writing 2 over 0. Response: “The parts are still sevenths. Keep the 7.”"),
    _gd(intro="In this problem we find how much more Amir did than Mo.",
        steps=["Amir: 9 tenths. Mo: 3 tenths.", "Look at the gap between the bars.", "Count the gap: 6 tenths.", "Write 6 over 10."],
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Amir", "value": 9}, {"label": "Mo", "value": 3}], "diff": "?", "unit": "tenths", "answer": 6}],
        point="The difference is the gap between the two amounts; it is the same as 9 tenths take away 3 tenths.", say="“How many more tenths?”",
        student="“Amir did 6 tenths more.”",
        ell="Pre-teach “more than”. Frame: “Amir did ___ tenths more.”", tier2="Two strips side by side; count the gap.",
        watch="Adding (12 tenths). Response: “How much MORE? Look at the gap.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we take away 5 ninths from 8 ninths.", steps=["Shade 8 ninths.", "Cross out 5.", "3 ninths are left.", "Write 3 over 9."],
        tools=[{"k": "fractionbar", "den": 9, "shaded": 8}], point="Subtract the numerators; ninths stay ninths.", say="“Which number changes?”",
        student="“8 ninths subtract 5 ninths is 3 ninths.”", ell="Partners say the stem.", tier2="Fold a strip into 9.",
        watch="Writing 3 over 0. Response: “Did the parts change size?”"),
    _gd(intro="In this problem we find how much more Khadija read than Tariq.", steps=["Khadija: 5 sixths. Tariq: 2 sixths.", "Count the gap: 3 sixths.", "Write 3 over 6."],
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Khadija", "value": 5}, {"label": "Tariq", "value": 2}], "diff": "?", "unit": "sixths", "answer": 3}],
        point="Difference: compare two bars.", say="“How many more sixths?”", student="“Khadija read 3 sixths more.”",
        ell="Frame: “Khadija read ___ sixths more.”", tier2="Two strips side by side.", watch="Writing 7 sixths. Response: “How much MORE?”"),
    _gd(intro="In this problem we find the missing part.", steps=["The whole is 7 elevenths.", "One part is 2 elevenths.", "7 − 2 = 5.", "Write 5 over 11."],
        tools=[{"k": "partwhole", "whole": "7/11", "parts": ["2/11", "?"]}], point="A part-whole model shows a subtraction: whole − part = part.", say="“What is the other part?”",
        student="“7 elevenths subtract 2 elevenths is 5 elevenths.”", ell="Point to “whole” and “part”.", tier2="Shade 7 of 11 parts, cover 2.",
        watch="Writing 9 elevenths (adding). Response: “Can a part be bigger than the whole?”"),
    _gd(intro="In this problem we find the missing numerator.", steps=["? − 4 tenths = 5 tenths.", "Add back: 5 + 4 = 9.", "Write 9."],
        tools=[{"k": "fractionbar", "den": 10, "shaded": 9}], point="Addition undoes subtraction: 5 tenths + 4 tenths = 9 tenths.", say="“What did we start with?”",
        student="“9 tenths subtract 4 tenths is 5 tenths.”", ell="Frame: “___ tenths subtract 4 tenths is 5 tenths.”", tier2="Shade 5, then add 4 more.",
        watch="Writing 1. Response: “Check: 1 tenth subtract 4 tenths?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we take away 1 fifth from 3 fifths.", steps=["Shade 3 fifths.", "Cross out 1.", "Count what is left: 2.", "Write 2 over 5."],
        tools=[{"k": "fractionbar", "den": 5, "shaded": 3}], point="Subtract the numerators.", tell="“Count the parts that are left, not the crossed-out ones.”",
        ell="Frame: “3 fifths subtract 1 fifth is ___ fifths.”", tier2="Fold a strip.", watch="Writing 1 fifth. Response: “What is left?”"),
    _gd(intro="In this problem we take away 1 eighth from 6 eighths.", steps=["Cross out 1.", "5 eighths are left.", "Write 5 over 8."],
        tools=[{"k": "fractionbar", "den": 8, "shaded": 6}], point="The denominator stays 8.", tell="“Write the denominator too.”",
        ell="Frame: “6 eighths subtract 1 eighth is ___ eighths.”", tier2="Fold a strip.", watch="Writing 5 over 0. Response: “Keep the 8.”"),
    _gd(intro="In this problem we find the difference between 6 sevenths and 2 sevenths.", steps=["Count the gap between the bars.", "4 sevenths.", "Write 4 over 7."],
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 6}, {"label": "B", "value": 2}], "diff": "?", "unit": "sevenths", "answer": 4}],
        point="Difference: compare.", tell="“Look at the gap between the bars.”",
        ell="Frame: “The difference is ___ sevenths.”", tier2="Two strips side by side.", watch="Writing 8 sevenths. Response: “How much more?”"),
    _gd(intro="In this problem we find the missing part.", steps=["Whole: 4 fifths.", "Part: 3 fifths.", "4 − 3 = 1.", "Write 1 over 5."],
        tools=[{"k": "partwhole", "whole": "4/5", "parts": ["3/5", "?"]}], point="★★ Whole − part = part.", tell="“The whole is at the top.”",
        ell="Frame: “The other part is ___.”", tier2="Shade 4 of 5 parts, cover 3.", watch="Writing 7 fifths. Response: “Is a part bigger than the whole?”"),
    _gd(intro="In this problem we subtract 3 elevenths from 8 elevenths.", steps=["Subtract the numerators: 8 − 3 = 5.", "Keep the denominator: 11.", "Write 5 over 11."],
        tools=[{"k": "fractionbar", "den": 11, "shaded": 8}], point="★★ No picture: use the rule and check with a bar.", tell="“Only the numerator changes.”",
        ell="Frame: “8 elevenths subtract 3 elevenths is ___.”", tier2="Draw a bar first.", watch="Writing 5 over 0. Response: “Keep the 11.”"),
    _gd(intro="In this problem Jassim eats some of his bar.", steps=["Jassim has 7 eighths.", "Jassim eats 4 eighths: take away.", "7 − 4 = 3.", "Write 3 over 8."],
        tools=[{"k": "fractionbar", "den": 8, "shaded": 7}], point="★★ “Eats” means take away.", tell="“Cross out the parts Jassim eats.”",
        ell="Pre-teach “eats” and “left”. Frame: “Jassim has ___ left.”", tier2="Cross out 4 parts on the bar.", watch="Writing 11 eighths. Response: “Eating makes it less.”"),
    _gd(intro="In this problem we find the missing numerator.", steps=["The right side: 3 ninths + 2 ninths = 5 ninths.", "8 ninths − ? = 5 ninths.", "8 − 3 = 5. Write 3."],
        tools=[{"k": "fractionbar", "den": 9, "shaded": 8}], point="★★★ Both sides are equal.", tell="“Work out the right side first.”",
        ell="Frame: “Both sides are ___.”", tier2="Shade 8, cross out until 5 are left.", watch="Writing 5. Response: “Check: 8 − 5 = 3, not 5.”",
        reveals="Uses = as balance. Skip if overloaded."),
    _gd(intro="In this problem we take away from 1 whole.", steps=["1 whole = 8 eighths.", "Cross out 3 eighths.", "5 eighths are left.", "Write 5 over 8."],
        tools=[{"k": "fractionbar", "den": 8, "shaded": 8}], point="★★★ 1 whole is 8 eighths.", tell="“Write 1 as eighths first.”",
        ell="Frame: “1 whole is ___ eighths.”", tier2="Use a full bar of 8.", watch="Writing 2 eighths (1 − 3?). Response: “How many eighths in 1 whole?”",
        reveals="Sees 1 as 8 eighths. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we subtract 2 eighths from 6 eighths.", steps=["6 − 2 = 4.", "Keep 8.", "Write 4 over 8."],
        tools=[{"k": "fractionbar", "den": 8, "shaded": 6}], point="Subtract the numerators only.", ell="Read the prompt aloud.", tier2="Allow a bar.",
        watch="Writing 4 over 0. Response: “Keep the denominator.”", reveals="Subtracts the numerators and keeps the denominator."),
    _gd(intro="In this problem we check 1 − 1 fifth = 4 fifths.", steps=["1 whole = 5 fifths.", "5 fifths − 1 fifth = 4 fifths.", "Circle True."],
        tools=[{"k": "fractionbar", "den": 5, "shaded": 5}], point="1 whole is 5 fifths.", ell="Pre-teach “true” and “false”.", tier2="Allow a 5-part bar.",
        watch="Circling False because 1 − 1 = 0. Response: “1 whole is 5 fifths.”", reveals="Sees 1 whole as fifths."),
]): p["guide"] = g


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


NAMES = {5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths", 11: "elevenths"}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}


def _take(a, b, d, whole=False):
    n = NAMES[d]
    start = f"1 whole ({d} {n})" if whole else f"{a} {n}"
    return S([f"Fold a paper strip into {d} equal parts (or use {d} fraction bar pieces of 1 {n[:-1]}).", f"Color {start}.", f"Take away {b} pieces. Count what is left: {a - b} {n}."],
             [f"Draw a bar with {d} equal parts. Shade {a}.", f"Cross out {b}. Count the shaded parts left: {a - b}.", f"Write {a - b} over {d}."],
             f"“The pieces are still {n}, so the denominator stays {d}. Only the number of pieces changes: {a} − {b} = {a - b}.”",
             [FB(d, a), {"k": "fractionlines", "dens": [d], "marks": [f"{a}/{d}", f"{a - b}/{d}"]}])


def _diff(a, b, d, x="A", y="B"):
    n = NAMES[d]
    return S([f"Make 2 strips of {d} equal parts. Color {a} on one and {b} on the other.", "Line them up at the left end.", f"Count the extra colored parts on the top strip: {a - b} {n}."],
             [f"Draw the 2 bars, one under the other. Mark the gap.", f"Count the gap: {a - b} {n}."],
             f"“The difference is the gap. It is the same as {a} {n} take away {b} {n}.”",
             [{"k": "barmodel", "mode": "compare", "bars": [{"label": x, "value": a}, {"label": y, "value": b}], "diff": "?", "unit": n, "answer": a - b}, FB(d, a)])


_add_support(L, {
    "prereq": [S(["Fold a strip into 7 parts. Color 3, then 2 more.", "Count the colored parts: 5 sevenths."], ["Draw a 7-part bar. Shade 3 red and 2 blue."],
                 "“The parts are sevenths, so we add the parts: 5 sevenths.”", [FB(7, 5)]),
               S(["Make towers of 9 and 3 cubes. Stand them side by side.", "Count the extra cubes on the tall tower: 6."], ["Number line: count on from 3 to 9: 6 jumps."],
                 "“The difference is how many more.”", [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[3, 9, "6"]]}]),
               S(["Fold a strip into 6 parts. Color 4.", "Count all the parts (6) and the colored parts (4)."], ["Draw 6 equal parts. Shade 4. Write 4 over 6."],
                 "“The bottom number counts all the equal parts.”", [FB(6, 4)])],
    "ido": [_take(5, 3, 7), _diff(9, 3, 10, "Amir", "Mo")],
    "wedo": [_take(8, 5, 9), _diff(5, 2, 6, "Khadija", "Tariq"),
             S(["Fold a strip into 11 parts. Color 7: the whole.", "Cover 2 parts with your hand: 1 part.", "Count the colored parts you can see: 5 elevenths."],
               ["Bar: 7 elevenths. Split it into 2 elevenths and ?.", "Count the rest: 5."], "“Whole take away a part leaves the other part.”", [FB(11, 7)]),
             S(["Color 5 tenths on a strip. Add 4 more tenths: 9.", "So 9 tenths − 4 tenths = 5 tenths."], ["Draw a 10-part bar. Shade 5, then 4 more in a new color."],
               "“Adding back undoes taking away.”", [FB(10, 9)])],
    "youdo": [_take(3, 1, 5), _take(6, 1, 8), _diff(6, 2, 7),
              S(["Fold a strip into 5. Color 4: the whole.", "Cover 3 parts. 1 part is left."], ["Part-whole: 4 fifths at the top, 3 fifths and ? below."], "“4 − 3 = 1, so 1 fifth.”", [FB(5, 4)]),
              _take(8, 3, 11), _take(7, 4, 8), 
              S(["Color 3 ninths and 2 ninths: 5 ninths.", "Color 8 ninths on a new strip. Take parts away until 5 are left: 3 taken."],
                ["Draw 2 bars of 9. Make both show 5 ninths."], "“Both sides of = must be the same amount.”", [FB(9, 8), FB(9, 5)]),
              _take(8, 3, 8, whole=True)],
    "exit": [_take(6, 2, 8),
             S(["Fold a strip into 5. Color all 5: 1 whole.", "Take 1 away: 4 fifths are left."], ["Draw a 5-part bar, all shaded. Cross out 1."], "“1 whole is 5 fifths.”", [FB(5, 5)])],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply: 6 groups of 5.", steps=["Count in 5s 6 times.", "5, 10, 15, 20, 25, 30.", "Write 30."],
          point="6 × 5 is 6 equal groups of 5.", ell="Frame: “6 groups of 5 is ___.”", tier2="Show hands of 5 fingers.", watch="Writing 11. Response: “× means groups of.”",
          tools=[{"k": "equalgroups", "groups": 6, "each": 5, "total": 30}],
          support=S(["Make 6 towers of 5 cubes. Count in 5s."], ["Draw 6 rows of 5 dots."], "“6 fives is 30.”", [{"k": "array", "rows": 6, "cols": 5}])),
    _gd_s(intro="In this box we write the number.", steps=["Count the hundreds: 3.", "Count the tens: 2.", "No ones: 0. Write 320."],
          point="0 ones still has a place, so 320 has 3 digits.", ell="Point and say “hundreds, tens, ones”.", tier2="Build it with counters.",
          watch="Writing 32. Response: “There are 0 ones. Write 0.”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 320}],
          support=S(["Put 3 hundreds and 2 tens counters on a chart.", "The ones are empty: 0."], ["Draw the chart. Write 3, 2, 0."], "“0 holds the ones place.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 320}])),
    _gd_s(intro="In this box we count money.", steps=["25.", "50.", "75 dirhams."], point="Three 25 dh coins: count on in 25s.", ell="Frame: “There are ___ dirhams.”",
          tier2="Use play coins.", watch="Writing 3. Response: “Count what each coin is worth.”", tools=[{"k": "coins", "coins": [25, 25, 25]}],
          support=S(["Lay 3 coins of 25 dh. Count on: 25, 50, 75."], ["Number line: 3 jumps of 25 from 0."], "“We count the value of each coin.”",
                    [{"k": "numberline", "from": 0, "to": 100, "step": 25, "labels": "all", "jumps": [[0, 25, "25"], [25, 50, "25"], [50, 75, "25"]]}])),
    _gd_s(intro="In this box we say the minutes in 1 hour.", steps=["The minute hand goes around once.", "Count in 5s to 60.", "Write 60."],
          point="Once around the clock is 12 jumps of 5 minutes: 60.", ell="Frame: “1 hour is ___ minutes.”", tier2="Use a clock.", watch="Writing 100. Response: “Count in 5s around.”",
          tools=[{"k": "clock", "time": "3:00", "to": "4:00"}],
          support=S(["Turn the minute hand once around. Count in 5s."], ["Write 5, 10 … 60 by the numbers on a clock drawing."], "“Once around is 60 minutes.”", [{"k": "convert", "pair": "h-min", "rows": [1]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Subtracting fractions is Grade 4 (4.NF.B.3a)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 5 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 6, 'each': 5, 'total': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[310, 320, 330], answer=320, correct_when='Shows 320 (number cards, arrow cards or base ten): 320', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 320}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['65 dirhams', '75 dirhams', '85 dirhams'], answer='75 dirhams', correct_when='Points to or taps 75 dirhams: 75 dirhams', tool={'k': 'coins', 'coins': [25, 25, 25]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '3:00', 'to': '4:00'}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 sevenths', '5 sevenths', '6 sevenths'], answer='5 sevenths', correct_when='Points to or taps 5 sevenths: 5 sevenths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'jumps': [[3, 9, '?']]}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 sixths', '4 sixths', '5 sixths'], answer='4 sixths', correct_when='Points to or taps 4 sixths: 4 sixths', tool={'k': 'fractionbar', 'den': 6, 'shaded': 4}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 seventh', '2 sevenths', '3 sevenths'], answer='2 sevenths', correct_when='Points to or taps 2 sevenths: 2 sevenths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 5}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['5 tenths', '6 tenths', '7 tenths'], answer='6 tenths', correct_when='Points to or taps 6 tenths: 6 tenths', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Amir', 'value': 9}, {'label': 'Mo', 'value': 3}], 'diff': '?', 'unit': 'tenths', 'answer': 6}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 ninths', '3 ninths', '4 ninths'], answer='3 ninths', correct_when='Points to or taps 3 ninths: 3 ninths', tool={'k': 'fractionbar', 'den': 9, 'shaded': 8}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 sixths', '3 sixths', '4 sixths'], answer='3 sixths', correct_when='Points to or taps 3 sixths: 3 sixths', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Khadija', 'value': 5}, {'label': 'Tariq', 'value': 2}], 'diff': '?', 'unit': 'sixths', 'answer': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 out of 11', '5 out of 11', '6 out of 11'], answer='5 out of 11', correct_when='Points to or taps 5 out of 11: 5 out of 11', tool={'k': 'partwhole', 'whole': '7/11', 'parts': ['2/11', '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'fractionbar', 'den': 10, 'shaded': 9}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 fifth', '2 fifths', '3 fifths'], answer='2 fifths', correct_when='Points to or taps 2 fifths: 2 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 eighths', '5 eighths', '6 eighths'], answer='5 eighths', correct_when='Points to or taps 5 eighths: 5 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 6}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 sevenths', '4 sevenths', '5 sevenths'], answer='4 sevenths', correct_when='Points to or taps 4 sevenths: 4 sevenths', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'A', 'value': 6}, {'label': 'B', 'value': 2}], 'diff': '?', 'unit': 'sevenths', 'answer': 4}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 fifth', '2 fifths', '3 fifths'], answer='1 fifth', correct_when='Points to or taps 1 fifth: 1 fifth', tool={'k': 'partwhole', 'whole': '4/5', 'parts': ['3/5', '?']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 out of 11', '5 out of 11', '6 out of 11'], answer='5 out of 11', correct_when='Points to or taps 5 out of 11: 5 out of 11', tool={'k': 'fractionbar', 'den': 11, 'shaded': 8}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 eighths', '3 eighths', '4 eighths'], answer='3 eighths', correct_when='Points to or taps 3 eighths: 3 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 9, 'shaded': 8}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['4 eighths', '5 eighths', '6 eighths'], answer='5 eighths', correct_when='Points to or taps 5 eighths: 5 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 8}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 eighths', '4 eighths', '5 eighths'], answer='4 eighths', correct_when='Points to or taps 4 eighths: 4 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 6}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True (5 fifths − 1 fifth = 4 fifths)', tool={'k': 'fractionbar', 'den': 5, 'shaded': 5}),
    ],
})
