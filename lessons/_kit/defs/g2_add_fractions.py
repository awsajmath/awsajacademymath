"""G2 · Add fractions (support block).
Sources: WRM Year 3 Summer Block 1 (Fractions B) Step 1 teaching slides, worksheet, answers, TA pre-teach, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_fractions.py and
defs/_g4_fractions.py): bars cut into equal parts shaded in two colors (the first fraction, then the one we add),
part-whole models, fraction number lines with jumps, and stacked-fraction number sentences with write-in boxes.
Same denominator, total 1 or less. Fractions are always stacked (never a slash).
Built by year batch yb30 in the new design (warm4, intros, tools, test formats: multiple choice, true or false,
explain why)."""
import svg
from lessons import BOX, choices, coins_svg, _gd
from defs._g3_fractions import cbar as _cbar, pwf
from defs._g4_fractions import eqm, says, col
from defs._yb20 import fnl, big, fr, NC, row, lab, xeq
from defs._yb23 import FBOX
from defs._w07_g3 import clock
from defs._cc_b2 import finish, sheet_guide, warm_guide
from defs._yb30 import calc
from defs.g2_understand_the_denominators_of_unit_fractions import BIG   # picture grows to fill its cell

YEL, BLU = "#f5c542", "#5b9bd5"
E = lambda *items, fs=32: eqm(list(items), fs=fs)
bar = lambda d, parts=(), w=300, h=54, write=False: _cbar(d, parts, w=w, h=h, write=write, cols=[YEL, BLU])
pic = lambda *s: col(*s, gap=16)
TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
FB = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k}
NL = lambda d, a, b: {"k": "numberline", "from": 0, "to": 1, "den": d, "jumps": [[0, round(a / d, 4), ""], [round(a / d, 4), round((a + b) / d, 4), ""]]}
PW = lambda d, a, b: {"k": "partwhole", "whole": "?", "parts": [f"{a}/{d}", f"{b}/{d}"]}


def choice_cards(fracs, fs=40):
    """a) b) c) d) answer choices drawn as stacked fractions (the sheet and the slides show the same picture)."""
    return NC(row(*[lab(xeq([f], fs=fs, write=False), f"{'abcd'[i]})", fs=26) for i, f in enumerate(fracs)], gap=34))


L = dict(
    id="G2_Add_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "partwhole", "barmodel"],
    grade="Grade 2",
    title="Add fractions",
    ican="I can add fractions with the same denominator.",
    ccss="3.NF.A.1, 4.NF.B.3.A",
    wrm="WRM Year 3 · Summer Block 1 · Step 1",
    student_intro="In this lesson we will add fractions with the same denominator. We add the numerators. The denominator stays the same.",
    warm4=[
        dict(q=f'Write the number.{big(f"6 hundreds, 3 tens, 2 ones = {BOX}")}', a="632", slide="6 hundreds, 3 tens and 2 ones = ___",
             strand="Place value", when="last month", calc=False),
        dict(q=calc("45 + 38 ="), a="83", slide="45 + 38 = ___", strand="Add", when="last week", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([50, 10, 10, 5, 1], grade="Grade 2")}</div>{big(f"{BOX} dirhams")}',
             a="76 dirhams", slide="Count the money: 50 dh, 10 dh, 10 dh, 5 dh, 1 dh.", strand="Money", when="last term", calc=False),
        dict(q=f'Write the time.<div class="vis">{clock(8, 45, r=84)}</div>{big(f"{BOX} : {BOX}")}', a="8:45",
             slide="What time does the clock show?", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'2 apples + 4 apples.<br>How many apples?{big(BOX)}', a="6 apples", slide="2 apples + 4 apples = ___ apples"),
        dict(q=f'What fraction is shaded?<div class="vis">{NC(bar(5, [4], w=230, h=44))}</div>{E((None, None), fs=28)}', a="4 fifths",
             slide="What fraction of the bar is shaded?"),
        dict(q=f'Shade the fraction.<div class="vis">{col(E((3, 7), fs=30), bar(7, [], w=230, h=44, write=True), gap=6)}</div>', a="Any 3 of the 7 parts shaded",
             slide="Shade 3 sevenths of the bar."),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: how many parts. Add these."), ("denominator", "the bottom number: the kind of part. It stays the same."),
               ("total", "the answer when we add")],
        svg=pic(NC(bar(7, [1, 2], w=380, h=60)), E((1, 7), "+", (2, 7), "=", (3, 7), fs=38)),
        rule="Same denominator: add the numerators. The denominator stays the same.",
        stem="___ sevenths and ___ more sevenths is ___ sevenths altogether.",
    ),
    ido=[
        dict(prompt="Add. Use the bar.", svg=pic(NC(bar(7, [1, 2])), E((1, 7), "+", (2, 7), "=", (None, 7))), work="", a="3 sevenths",
             notes="DO: Shade 1 seventh (yellow). Shade 2 more sevenths (blue). Count the shaded parts: 3. SAY: “1 seventh and 2 more sevenths is 3 sevenths altogether.” ASK: “Did the parts change size?” (No: still sevenths.)"),
        dict(prompt="Rashid adds. Do you agree? Circle.", svg=pic(NC(bar(7, [2, 4])), says("Rashid", [(2, 7), "+", (4, 7), "=", (6, 14)], w=330, fs=26)),
             work=choices(["Yes", "No"]), a="No. The total is 6 sevenths",
             notes="ASK: “Rashid added 7 + 7 = 14. Look at the bar: are there 14 parts?” (No, 7.) SAY: “2 coins and 4 coins is 6 coins, not 6 bags. 2 sevenths and 4 sevenths is 6 sevenths.”"),
    ],
    wedo=[
        dict(prompt="Add. Use the bar.", svg=pic(NC(bar(9, [2, 4])), E((2, 9), "+", (4, 9), "=", (None, None))), work="", a="6 ninths",
             notes="Partners: A shades 2 ninths yellow and 4 ninths blue, B counts and says the stem: “2 ninths and 4 more ninths is 6 ninths.”"),
        dict(prompt="Complete the part-whole model.", svg=pwf(None, [(2, 5), (1, 5)], r=52, fs=26), work="", a="3 fifths",
             notes="ASK: “The parts are 2 fifths and 1 fifth. What is the whole?” SAY: “Add the parts: 2 fifths and 1 more fifth is 3 fifths.”"),
        dict(wide=True, prompt="Add. Use the number line.", svg=pic(fnl(8, labels="ends", hops=[(0, 3), (3, 7)], grow=False), E((3, 8), "+", (4, 8), "=", (None, None))),
             work="", a="7 eighths",
             notes="DO: Jump 3 eighths from 0. Then jump 4 more eighths. ASK: “Where do we land?” Count the ticks: 7 eighths."),
        dict(prompt="Noor eats this much pizza. Sara eats this much. Find the fraction they eat altogether.",
             svg=pic(NC(bar(12, [5, 1], w=330, h=50)), E((5, 12), "+", (1, 12), "=", (None, None))), work="", a="6 twelfths",
             notes="SAY: “Noor: 5 twelfths. Sara: 1 twelfth. The ? is the whole: add.” Count the shaded parts: 6 twelfths. (Some notice it is half the pizza: a bonus, not needed.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Add. Use the bar.", svg=pic(NC(bar(3, [1, 1], w=240)), E((1, 3), "+", (1, 3), "=", (None, 3))), work="", a="2 thirds"),
        dict(stars=1, prompt="Add. Use the bar.", svg=pic(NC(bar(5, [1, 2], w=260)), E((1, 5), "+", (2, 5), "=", (None, None))), work="", a="3 fifths"),
        dict(stars=1, prompt="Shade the bar. Then add.", svg=pic(bar(6, [], w=260, write=True), E((1, 6), "+", (4, 6), "=", (None, None))), work="",
             a="5 sixths (5 parts shaded)"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=pwf(None, [(4, 9), (3, 9)], r=52, fs=26), work="", a="7 ninths"),
        dict(stars=2, prompt="Find the total. Circle the answer.", svg=BIG(pic(E((1, 4), "+", (2, 4), "=", "?", fs=34), choice_cards([(3, 8), (3, 4), (1, 4), (5, 4)])), 26),
             work=choices(["a", "b", "c", "d"]), a="b) 3 quarters"),
        dict(stars=2, wide=True, prompt="Add. Use the number line.", svg=BIG(pic(fnl(10, labels="ends", hops=[(0, 2), (2, 7)], grow=False), E((2, 10), "+", (5, 10), "=", (None, None))), 26),
             work="", a="7 tenths"),
        dict(stars=3, prompt="Find the missing numerator.", svg=E((None, 9), "+", (4, 9), "=", (7, 9), fs=36), work="", a="3"),
        dict(stars=3, prompt="Add the 3 fractions.", svg=pic(NC(bar(7, [2, 3, 1], w=300)), E((2, 7), "+", (3, 7), "+", (1, 7), "=", (None, None), fs=30)), work="",
             a="6 sevenths"),
    ],
    exit=[
        dict(wide=True, prompt="Add.", svg=E((5, 8), "+", (2, 8), "=", (None, None), fs=40), work="", a="7 eighths"),
        dict(wide=True, prompt="True or false? Circle. Explain why.", svg=E((2, 5), "+", (1, 5), "=", (3, 10), fs=40),
             work=TF + fr(f'The total is {FBOX}'), a="False. The total is 3 fifths: add the numerators, keep the denominator."),
    ],
)

# the last colors go: the 3-fraction bar uses a third color for the last part
L["youdo"][7]["svg"] = BIG(pic(NC(_cbar(7, [2, 3, 1], w=300, h=54, cols=[YEL, BLU, "#7fc97f"])), E((2, 7), "+", (3, 7), "+", (1, 7), "=", (None, None), fs=30)), 26)

# ---------- Guide D (Y3 Sum B1 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 1 · Step 1 · Add fractions"
L["guide_url"] = "https://drive.google.com/file/d/1xmaaeJLCAjJ5lbxdEoWHliFzgYwp1Mj-/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To add fractions with the same denominator, add the numerators and keep the denominator, because the parts stay the same size: “___ sevenths and ___ more sevenths is ___ sevenths altogether.”</p>
<div class="dnm"><b>Do not miss:</b> never add the denominators. The denominator is the kind of part (sevenths), like “apples” in 2 apples + 4 apples.</div>
<h4>Key model</h4><p>One bar cut into equal parts: shade the first fraction, shade more in a second color, count the shaded parts.</p>
<h4>Avoid</h4><p>Different denominators. Totals more than 1. Asking students to simplify.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: place value (last month), add 2-digit numbers (last week), money in dirhams (last term), time (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>2 apples + 4 apples = 6 apples.</li><li>Name a shaded fraction: 4 fifths.</li><li>Shade 3 sevenths.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say what the denominator means (the kind of part), they will add it. Fold a paper strip into equal parts and name them first (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many parts: add these</li><li><b>denominator</b> = the kind of part: it stays the same</li><li><b>total</b> = the answer when we add</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts is the whole split into?”</li><li>“How many parts are you adding?”</li><li>“Why do we add the numerators but not the denominators?”</li></ul>
<h4>Routine</h4><p>Read it, shade it, count the parts, say the stem, write it. Read fractions as words (“2 fifths”), not “2 over 5”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1 seventh and 2 more sevenths on one bar: 3 sevenths.</li><li>Rashid's mistake (6 fourteenths): the bar still has 7 parts.</li><li>Name the rule: add the numerators, keep the denominator.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds the denominators:</b> “Count the parts in the bar. Are there 14?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A shades on the bar or jumps on the line, B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Draws a new bar for each fraction:</b> “Add the second part onto the SAME bar.”</li><li><b>Number line: counts the ticks from 1:</b> “Start at 0. Count the jumps.”</li></ul>
<h4>If stuck</h4><p>Give a strip already cut into parts: “How many parts shaded? What kind of part?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and colored pencils on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add the numerators and keep the denominator on a bar. Leave the missing numerator and 3 fractions (★★★) until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 eighths + 2 eighths = 7 eighths. Shows: adds the numerators, keeps the denominator.</li><li>2 fifths + 1 fifth = 3 tenths? False: 3 fifths. Shows: catches the “add the denominators” error.</li></ul>
<h4>Show call</h4><p>Show Rashid's 2 sevenths + 4 sevenths = 6 fourteenths. “Do you agree? How do you know?” (No: 6 sevenths.)</p>""",
    "Sheet": sheet_guide("“___ sevenths and ___ more sevenths is ___ sevenths altogether.” “I add the numerators. The denominator stays the same.”",
                         "Fraction strips, a fraction number line, colored pencils."),
}
L["warm_guide"] = warm_guide(["place value (last month)", "add 2-digit numbers (last week)", "money in dirhams (last term)", "time (last term)"],
                             "Read the boxes aloud. Have base 10, grid paper, plain dirham coins and a real clock on the table.")
L["learn_guide"] = _gd(intro="In this lesson we will add fractions with the same denominator. We add the numerators. The denominator stays the same.",
    point="The denominator names the kind of part. When we add sevenths to sevenths the parts stay the same size, so we count more sevenths: only the numerator changes.",
    ell="Pre-teach 3 words. Point: top number “numerator”, bottom number “denominator”. Link: 2 apples + 4 apples = 6 apples; 2 sevenths + 4 sevenths = 6 sevenths.",
    student="“___ sevenths and ___ more sevenths is ___ sevenths altogether.” Choral, partner, alone.",
    tier2="Fold a paper strip into 7. Shade 1 part yellow, then 2 parts blue. Count all the shaded parts: 3 sevenths.",
    watch="Students who add the denominators. Response: “Count the parts in the bar. Did the bar change?”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we add apples.", point="2 apples and 4 apples is 6 apples: the word “apples” stays the same. Fractions work the same way.",
             say="“2 apples and 4 more apples?”", ell="Frame: “2 apples and 4 apples is ___ apples.”", tier2="Count real objects: 2, then 4 more.",
             watch="Writing 6 apples apples or 24. Response: “Count them all: 6. They are still apples.”"),
        dict(intro="In this problem we name the shaded fraction.", point="Denominator: all 5 equal parts. Numerator: 4 shaded parts. 4 fifths.",
             say="“How many parts? How many shaded?”", ell="Frame: “___ out of 5 equal parts are shaded.”", tier2="Touch and count each part.",
             watch="Writing 5 over 4. Response: “The bottom number is ALL the parts.”", tools=[FB(5, 4)],
             stuck="Gate: if naming fractions is not secure, run the instructional assistant pre-teach first."),
        dict(intro="In this problem we shade 3 sevenths.", point="The numerator 3 tells how many parts to shade; the denominator 7 is the parts in the bar.",
             say="“How many parts do we shade?”", ell="Frame: “I shade ___ parts.”", tier2="Count the 7 parts first, then shade 3.",
             watch="Shading 7. Response: “The top number tells how many to shade.”", tools=[FB(7, 3)]),
    ],
    "ido": [
        dict(intro="In this problem we add 1 seventh and 2 sevenths.",
             point="The parts stay sevenths, so we count sevenths: 1 + 2 = 3. The denominator stays 7.",
             steps=["Shade 1 seventh yellow.", "Shade 2 more sevenths blue.", "Count all the shaded parts: 3.", "Write 3 over 7."],
             say="“Did the parts change size?”", student="“1 seventh and 2 more sevenths is 3 sevenths altogether.”",
             ell="Point to the numerator and the denominator as you say them.", tier2="Fold a paper strip into 7; shade with 2 colors.",
             watch="Writing 3 over 14. Response: “Count the parts in the bar. Are there 14?”", tools=[FB(7, 3)]),
        dict(intro="In this problem we check Rashid's answer.",
             point="Rashid added the denominators. The bar has 7 parts, not 14: 2 sevenths and 4 sevenths is 6 sevenths.",
             steps=["Look at the bar: 7 equal parts.", "Count the shaded parts: 6.", "Circle No.", "Say: 6 sevenths."],
             say="“2 coins and 4 coins is 6 coins. Is it 6 bags?”", student="“No. 2 sevenths and 4 sevenths is 6 sevenths.”",
             ell="Frame: “No, because the parts are still ___.”", tier2="Lay 2 strips of 7 side by side: Rashid's answer needs 14 parts.",
             watch="Agreeing with Rashid. Response: “How many parts does the bar have?”", tools=[FB(7, 6)]),
    ],
    "wedo": [
        dict(intro="In this problem we add 2 ninths and 4 ninths.", point="Add the numerators: 2 + 4 = 6. Ninths stay ninths.",
             steps=["Partner A shades 2 ninths, then 4 more.", "Partner B counts: 6.", "Both write 6 over 9."],
             student="“2 ninths and 4 more ninths is 6 ninths.”", ell="Partners say the stem in turn.", tier2="Fold a strip into 9.",
             watch="Writing 6 over 18. Response: “Did the parts change size?”", tools=[FB(9, 6)]),
        dict(intro="In this problem we find the whole in a part-whole model.", point="The whole is the parts added: 2 fifths and 1 fifth is 3 fifths.",
             steps=["Read the parts: 2 fifths and 1 fifth.", "Add the numerators: 2 + 1 = 3.", "Keep fifths. Write 3 over 5 in the whole."],
             say="“What do the parts make?”", ell="Point to “part”, “part”, “whole”. Frame: “The whole is ___.”",
             tier2="Shade 2 parts, then 1 part, of a 5-part strip.", watch="Writing 3 over 10. Response: “The parts are fifths. The whole is fifths too.”",
             tools=[PW(5, 2, 1), FB(5, 3)]),
        dict(intro="In this problem we add on a number line.", point="Each jump is a number of eighths: 3 eighths, then 4 more, lands on 7 eighths.",
             steps=["Start at 0.", "Jump 3 eighths.", "Jump 4 more eighths.", "Land on 7 eighths. Write 7 over 8."],
             say="“How many eighths altogether?”", ell="Count the ticks aloud together: “1 eighth, 2 eighths ...”.",
             tier2="Put a finger on each tick as you jump.", watch="Counting the tick at 0 as 1. Response: “Count the jumps, not the start.”",
             tools=[NL(8, 3, 4)]),
        dict(intro="In this problem we find how much pizza Noor and Sara eat altogether.",
             point="Put together: 5 twelfths and 1 twelfth is 6 twelfths. The pizza is still cut into 12 equal parts.",
             steps=["Noor: 5 twelfths.", "Sara: 1 twelfth.", "Add the numerators: 5 + 1 = 6.", "Write 6 over 12."],
             say="“Put together or take away?”", ell="Pre-teach “altogether” with a big circle of both arms. Frame: “They eat ___ twelfths.”",
             tier2="A paper circle cut into 12; color 5, then 1.", watch="Writing 6 over 24. Response: “Is the pizza cut into 24 parts?”",
             tools=[FB(12, 6)]),
    ],
    "youdo": [
        dict(intro="In this problem we add 1 third and 1 third.", point="Same denominator: add the numerators. 1 + 1 = 2 thirds.",
             steps=["1. Count the yellow part: 1.", "2. Count the blue part: 1.", "3. Write 2 on top. Thirds stay thirds."],
             tell="“Add the top numbers only.”", ell="Frame: “1 third and 1 more third is ___ thirds.”",
             tier2="Fold a strip into 3.", watch="Writing 2 over 6. Response: “The bar has 3 parts.”", tools=[FB(3, 2)]),
        dict(intro="In this problem we add 1 fifth and 2 fifths.", point="1 + 2 = 3 fifths. The denominator stays 5.",
             steps=["1. Count the shaded parts: 3.", "2. Write 3 on top.", "3. Write 5 on the bottom."],
             tell="“The bottom number does not change.”", ell="Frame: “___ fifths and ___ more fifths is ___ fifths.”",
             tier2="Touch each shaded part.", watch="Writing 3 over 10. Response: “How many parts in the bar?”", tools=[FB(5, 3)]),
        dict(intro="In this problem we shade, then add.", point="Shade 1 sixth, then 4 more sixths: 5 sixths.",
             steps=["1. Shade 1 part one color.", "2. Shade 4 more parts another color.", "3. Count: 5.", "4. Write 5 over 6."],
             tell="“Shade on the SAME bar. Do not start a new bar.”", ell="Frame: “1 sixth and 4 more sixths is ___ sixths.”",
             tier2="Two colored pencils; shade one part at a time.", watch="Shading 6 parts. Response: “Shade 1, then 4.”", tools=[FB(6, 5)]),
        dict(intro="In this problem we find the whole.", point="The whole is the 2 parts added: 4 ninths and 3 ninths is 7 ninths.",
             steps=["1. Read the parts.", "2. Add the numerators: 4 + 3 = 7.", "3. Write 7 over 9 in the whole."],
             tell="“The whole is the biggest. Add the parts.”", ell="Frame: “The whole is ___ ninths.”",
             tier2="Shade 4, then 3 parts on a 9-part strip.", watch="Writing 7 over 18. Response: “The parts are ninths, so the whole is ninths.”",
             tools=[PW(9, 4, 3), FB(9, 7)]),
        dict(intro="In this problem we choose the right total.", point="Add the numerators, keep the denominator: 3 quarters. 3 eighths adds the denominators.",
             steps=["1. Add the numerators: 1 + 2 = 3.", "2. Keep the denominator: 4.", "3. Circle b."],
             tell="“Look for the answer that keeps quarters.”", ell="Read the 4 choices aloud as words: “3 eighths, 3 quarters ...”.",
             tier2="Shade 1, then 2 parts on a 4-part strip; compare with the choices.", watch="Circling a) 3 eighths. Response: “Is the bar cut into 8 parts?”",
             reveals="Avoids adding the denominators.", tools=[FB(4, 3)]),
        dict(intro="In this problem we add on a number line.", point="Jump 2 tenths, then 5 more tenths: 7 tenths.",
             steps=["1. Start at 0.", "2. Jump 2 tenths.", "3. Jump 5 more tenths.", "4. Write 7 over 10."],
             tell="“Count the jumps, not the ticks.”", ell="Count aloud: “1 tenth, 2 tenths ...”.",
             tier2="Finger on each tick while counting.", watch="Landing on 8 tenths. Response: “Start at 0. Count each jump.”", tools=[NL(10, 2, 5)]),
        dict(intro="In this problem we find the missing numerator.", point="Something + 4 ninths = 7 ninths. 7 − 4 = 3, so 3 ninths.",
             steps=["1. Look at the total: 7 ninths.", "2. 4 ninths are given.", "3. 7 − 4 = 3.", "4. Write 3."],
             tell="“How many more ninths make 7?”", ell="Frame: “___ ninths and 4 ninths is 7 ninths.”",
             tier2="Shade 7 parts of a 9-part strip; cover 4.", watch="Writing 11 (7 + 4). Response: “Check: does 11 ninths and 4 ninths make 7 ninths?”",
             reveals="Uses the numerators as a number fact.", tools=[FB(9, 7)]),
        dict(intro="In this problem we add 3 fractions.", point="Add all the numerators: 2 + 3 + 1 = 6. Sevenths stay sevenths.",
             steps=["1. Count each color: 2, 3, 1.", "2. Add: 6.", "3. Write 6 over 7."],
             tell="“Shade all the parts, then count once.”", ell="Frame: “2 sevenths, 3 sevenths and 1 seventh is ___ sevenths.”",
             tier2="Count every shaded part with a finger.", watch="Stopping after 2 fractions (5 sevenths). Response: “Add the last one too.”",
             reveals="Adds more than 2 fractions.", tools=[FB(7, 6)]),
    ],
    "exit": [
        dict(intro="In this problem we add 5 eighths and 2 eighths.", point="Eighths stay eighths, so we add the numerators: 5 + 2 = 7 eighths.",
             ell="Read the task aloud once.", tier2="No prompting. A strip may be used.", watch="Writing 7 over 16. Note it for tomorrow.",
             reveals="Adds the numerators, keeps the denominator.", tools=[FB(8, 7)]),
        dict(intro="In this problem we decide true or false and explain.", point="False: 2 fifths and 1 fifth is 3 fifths, not 3 tenths.",
             ell="Frame: “False, because ___.”", tier2="No prompting.", watch="Circling True. Note it for tomorrow.",
             reveals="Catches the “add the denominators” error.", tools=[FB(5, 3)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _fs(d, a, b, extra=None):
    """support card for a + b (same denominator d): strips, then a bar picture."""
    w = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths", 12: "twelfths"}[d]
    return _S([f"Take a fraction strip cut into {d} equal parts.", f"Cover {a} parts with yellow cubes.", f"Cover {b} more parts with blue cubes.",
               f"Count all the covered parts: {a + b} {w}."],
              [f"Draw a bar with {d} equal parts.", f"Shade {a}, then {b} more in a new color.", f"Write {a + b} over {d}."],
              f"“The parts are still {w}. We count {w}: {a} and {b} more is {a + b}.”", [FB(d, a + b), NL(d, a, b)], extra)


L["warm4_guides"] = [
    _G(intro="In this box we write a number from its parts.", steps=["6 hundreds: write 6 first.", "3 tens: write 3 next.", "2 ones: write 2 last."],
       point="Each digit shows how many of each place: 6 hundreds, 3 tens, 2 ones is 632.", ell="Frame: “6 hundreds, 3 tens and 2 ones is ___.”",
       tier2="A place value chart with counters.", watch="Writing 600302. Response: “One digit in each column.”", tools=[{"k": "pvchart", "digits": 632}],
       support=_S(["Put 6 hundred flats, 3 ten rods and 2 cubes on a chart.", "Read each column: 6, 3, 2."], ["Draw H | T | O.", "Write 6, 3, 2 in the columns."],
                  "“The 6 is in the hundreds column, so it means 6 hundreds.”", [{"k": "pvchart", "digits": 632}])),
    _G(intro="In this box we add 45 and 38.", steps=["Add the ones: 5 + 8 = 13.", "13 is 1 ten and 3 ones.", "Add the tens: 4 + 3 + 1 = 8.", "Write 83."],
       point="13 ones make 1 new ten and 3 ones, so the tens go up by 1.", ell="Frame: “45 + 38 = ___.”", tier2="Base 10 rods and cubes.",
       watch="Writing 713. Response: “13 ones: make a new ten.”", tools=[{"k": "column", "op": "+", "a": 45, "b": 38}, {"k": "bundles", "tens": 4, "ones": 5}],
       support=_S(["Show 45 and 38 with rods and cubes.", "Put the cubes together: 13.", "Swap 10 cubes for 1 rod.", "Count: 8 rods, 3 cubes is 83."],
                  ["Draw a line from 45.", "Jump +30 to 75.", "Jump +5 to 80, then +3 to 83."], "“10 ones make a new ten.”",
                  [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "numberline", "from": 45, "to": 85, "step": 5, "jumps": [[45, 75, "+30"], [75, 80, "+5"], [80, 83, "+3"]]}])),
    _G(intro="In this box we count the money.", steps=["Start with 50 dh.", "Count on 10, 10: 60, 70.", "Count on 5: 75. Then 1: 76."],
       point="We start with the biggest coin and count on: fewer steps.", ell="Frame: “The total is ___ dirhams.”", tier2="Coin circles to touch.",
       watch="Writing 5 (counts the coins). Response: “Count the dirhams.”", tools=[{"k": "coins", "coins": [50, 10, 10, 5, 1]}],
       support=_S(["Lay out the 5 coins, biggest first.", "Touch each one and count on: 50, 60, 70, 75, 76."], ["Draw a number line 50 to 80.", "Jump +10, +10, +5, +1."],
                  "“Each coin is worth its number of dirhams.”", [{"k": "coins", "coins": [50, 10, 10, 5, 1]}])),
    _G(intro="In this box we write the time.", steps=["The short hand is just before 9: the hour is 8.", "The long hand is on 9: 45 minutes.", "Write 8:45."],
       point="The minute hand counts 5 minutes for each number: 9 fives is 45.", ell="Frame: “It is ___ : ___.”", tier2="A real clock to move.",
       watch="Writing 9:45. Response: “The hour hand has not reached 9 yet.”", tools=[{"k": "clock", "time": "8:45"}],
       support=_S(["Set a real clock to 8:45.", "Move the long hand round in 5s: 5, 10 ... 45."], ["Draw a clock face.", "Write 5, 10, 15 ... by each number."],
                  "“The hour hand is between 8 and 9, so it is still 8.”", [{"k": "clock", "time": "8:45"}])),
]

_add_support(L, {
    "prereq": [
        _S(["Put 2 apples (or cubes), then 4 more.", "Count them all: 6 apples."], ["Draw 2 circles and 4 circles.", "Count all: 6."],
           "“Apples and apples make apples. The word stays the same.”", [{"k": "objects", "kind": "apple", "n": 6}]),
        _S(["Take a strip of 5 equal parts.", "Cover the shaded parts with cubes: 4."], ["Count all the parts: 5. Write 5 on the bottom.", "Count the shaded: 4. Write 4 on top."],
           "“The bottom number is all the parts. The top is the shaded parts.”", [FB(5, 4)]),
        _S(["Take a strip of 7 equal parts.", "Put a cube on 3 parts."], ["Count the 7 parts.", "Shade 3 of them."], "“7 parts in all. We shade 3.”", [FB(7, 3)]),
    ],
    "ido": [_fs(7, 1, 2),
            _S(["Lay one strip of 7 parts.", "Cover 2, then 4 more: 6 covered.", "Count the parts in the strip: still 7, not 14."],
               ["Draw one bar of 7 parts. Shade 2 and 4.", "Write 6 over 7. Compare with Rashid's 6 over 14."],
               "“We did not make new parts. The bar still has 7.”", [FB(7, 6)])],
    "wedo": [_fs(9, 2, 4),
             _S(["Take a strip of 5 parts.", "Cover 2 parts, then 1 more.", "The whole is the covered parts: 3 fifths."], ["Draw the part-whole model.", "Add the numerators of the parts: 2 + 1 = 3."],
                "“The parts make the whole. Fifths and fifths make fifths.”", [PW(5, 2, 1), FB(5, 3)]),
             _S(["Use a strip of 8 parts under a number line.", "Walk a counter 3 parts, then 4 more."], ["Draw a 0 to 1 line with 8 equal jumps.", "Jump 3, then 4: land on 7 eighths."],
                "“Each jump is 1 eighth. We count the jumps.”", [NL(8, 3, 4), FB(8, 7)]),
             _fs(12, 5, 1)],
    "youdo": [_fs(3, 1, 1), _fs(5, 1, 2), _fs(6, 1, 4),
              _S(["Take a strip of 9 parts.", "Cover 4 parts, then 3 more.", "The whole is 7 ninths."], ["Draw the part-whole model.", "4 + 3 = 7. Keep ninths."],
                 "“The parts make the whole.”", [PW(9, 4, 3), FB(9, 7)]),
              _fs(4, 1, 2, "Hold the strip by each choice: only 3 quarters matches."),
              _S(["Lay a strip of 10 parts under the line.", "Walk a counter 2 parts, then 5 more."], ["Draw 10 equal jumps 0 to 1.", "Jump 2, then 5: 7 tenths."],
                 "“We count tenths. 2 and 5 more is 7.”", [NL(10, 2, 5), FB(10, 7)]),
              _S(["Take a strip of 9 parts. Cover 7.", "Take away the 4 ninths given.", "Count what is left: 3."], ["Draw a 9-part bar. Shade 7.", "Mark 4 of them. The others are 3."],
                 "“4 and what make 7? 3 ninths.”", [FB(9, 7), {"k": "barmodel", "mode": "partwhole", "whole": 7, "parts": ["?", 4], "unit": "ninths"}]),
              _S(["Take a strip of 7 parts.", "Cover 2, then 3, then 1 with 3 colors.", "Count all: 6 sevenths."], ["Draw a 7-part bar. Shade 2, 3, 1 in 3 colors.", "Write 6 over 7."],
                 "“3 fractions: still count sevenths.”", [FB(7, 6)])],
    "exit": [_fs(8, 5, 2),
             _S(["Take a strip of 5 parts.", "Cover 2, then 1: 3 fifths.", "Is the strip now 10 parts? No."], ["Draw a 5-part bar. Shade 2 and 1.", "Write 3 over 5, not 3 over 10."],
                "“The parts are still fifths.”", [FB(5, 3)])],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Adding fractions is Grade 4 (4.NF.B.3a)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[631, 632, 633], answer=632, correct_when='Shows 632 (number cards, arrow cards or base ten): 632', tool={'k': 'pvchart', 'digits': 632}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 38 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['66 dirhams', '76 dirhams', '86 dirhams'], answer='76 dirhams', correct_when='Points to or taps 76 dirhams: 76 dirhams', tool={'k': 'coins', 'coins': [50, 10, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['8:40', '8:45', '8:50'], answer='8:45', correct_when='Points to or taps 8:45: 8:45', tool={'k': 'clock', 'time': '8:45'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 apples (fingers or the 6 card): 6 apples'),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 fifths', '4 fifths', '5 fifths'], answer='4 fifths', correct_when='Points to or taps 4 fifths: 4 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 4}),
        dict(mode='build', prompt='Use the fraction bars to show 3 sevenths of the bar.', correct_when='Builds it: Any 3 of the 7 parts shaded', tool={'k': 'fractionbar', 'den': 7, 'shaded': 3}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 sevenths', '3 sevenths', '4 sevenths'], answer='3 sevenths', correct_when='Points to or taps 3 sevenths: 3 sevenths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you agree?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The total is 6 sevenths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 6}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['5 ninths', '6 ninths', '7 ninths'], answer='6 ninths', correct_when='Points to or taps 6 ninths: 6 ninths', tool={'k': 'fractionbar', 'den': 9, 'shaded': 6}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 fifths', '3 fifths', '4 fifths'], answer='3 fifths', correct_when='Points to or taps 3 fifths: 3 fifths', tool={'k': 'partwhole', 'whole': '?', 'parts': ['2/5', '1/5']}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['6 eighths', '7 eighths', '8 eighths'], answer='7 eighths', correct_when='Points to or taps 7 eighths: 7 eighths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 8, 'jumps': [[0, 0.375, ''], [0.375, 0.875, '']]}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['5 twelfths', '6 twelfths', '7 twelfths'], answer='6 twelfths', correct_when='Points to or taps 6 twelfths: 6 twelfths', tool={'k': 'fractionbar', 'den': 12, 'shaded': 6}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '3 thirds'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 2 thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['2 fifths', '3 fifths', '4 fifths'], answer='3 fifths', correct_when='Points to or taps 3 fifths: 3 fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 3}),
        dict(mode='build', prompt='Use the fraction bars to show the bar.', correct_when='Builds it: 5 sixths (5 parts shaded)', tool={'k': 'fractionbar', 'den': 6, 'shaded': 5}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['6 ninths', '7 ninths', '8 ninths'], answer='7 ninths', correct_when='Points to or taps 7 ninths: 7 ninths', tool={'k': 'partwhole', 'whole': '?', 'parts': ['4/9', '3/9']}),
        dict(mode='point', prompt='Point to the right one.', correct_when='Points to b) 3 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['6 tenths', '7 tenths', '8 tenths'], answer='7 tenths', correct_when='Points to or taps 7 tenths: 7 tenths', tool={'k': 'numberline', 'from': 0, 'to': 1, 'den': 10, 'jumps': [[0, 0.2, ''], [0.2, 0.7, '']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 9, 'shaded': 7}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['5 sevenths', '6 sevenths', '7 sevenths'], answer='6 sevenths', correct_when='Points to or taps 6 sevenths: 6 sevenths', tool={'k': 'fractionbar', 'den': 7, 'shaded': 6}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['6 eighths', '7 eighths', '8 eighths'], answer='7 eighths', correct_when='Points to or taps 7 eighths: 7 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 7}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The total is 3 fifths: add the numerators, keep the denominator.', tool={'k': 'fractionbar', 'den': 5, 'shaded': 3}),
    ],
})
