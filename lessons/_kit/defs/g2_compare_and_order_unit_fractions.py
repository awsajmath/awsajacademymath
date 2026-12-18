"""G2 · Compare and order unit fractions (support block, G2 W08).
Sources: WRM Y3 Spring Block 3 (Fractions A) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub;
site Grade 2 resources, block 6 step 2). Pictures are redrawn (defs/_yb24.py): bars of the same length stacked and
lined up, each split into equal parts with 1 part shaded, < > circles, fraction cards and write-in order rows.
Only unit fractions (numerator 1). Fractions are always stacked."""
from lessons import _gd, coins_svg, lines
from defs._yb24 import (vstack, cmpc, bars, pair, ordr, fcmp, xeq, col, cards2, choices, fr, pick, finish, calc, Wm, wq, W,
                        FBT, FLT, CMPT, BOX)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'

L = dict(
    id="G2_Compare_and_order_unit_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "compare", "numberline"],
    grade="Grade 2",
    title="Compare and order unit fractions",
    ican="I can compare and order unit fractions.",
    ccss="3.NF.A.1, 3.NF.A.3.D",
    wrm="WRM Year 3 · Spring Block 3 · Step 2",
    warm_domains=["Addition facts", "Money", "Place value", "Subtraction"],
    prereq=[
        dict(q=f'Find the fraction shaded.<div class="vis">{bars([(1, 4)], unit=300, label=False)}</div>' + xeq([(None, None)], fs=30, write=True), a="1/4",
             slide="1 of 4 equal parts is shaded. What fraction is shaded?"),
        dict(q='Write &lt;, &gt; or =.' + xeq(["5 kg", "o", "2 kg"], fs=36, write=True), a="5 kg > 2 kg", slide="5 kg ○ 2 kg. Write <, > or =."),
        dict(q=f'How many equal parts?<div class="vis">{bars([(0, 6)], unit=300, label=False)}</div>' + fr("{B} equal parts"), a="6", slide="How many equal parts is the bar split into?"),
    ],
    intro=dict(
        vocab=[("unit fraction", "1 equal part of a whole: the numerator is 1"), ("denominator", "how many equal parts in 1 whole"),
               ("compare", "find which is greater or smaller")],
        svg=bars([(1, 5), (1, 7)], unit=340),
        rule="Same whole: more equal parts make smaller parts. The greater the denominator, the smaller the unit fraction.",
        stem="___ is smaller than ___ because the whole is split into more parts.",
    ),
    ido=[
        dict(prompt="Compare 1/6 and 1/5. Write &lt; or &gt;.", svg=pair((1, 6), (1, 5)), work="", a="1/6 < 1/5",
             notes="SAY: 'Same whole: the bars are the same length.' Point to the 6 parts and the 5 parts. 'More parts, so each part is smaller.' Line up the shaded parts. '1 sixth is smaller than 1 fifth.' Write <."),
        dict(prompt="Compare 1/4 and 1/3. Write &lt; or &gt;.", svg=pair((1, 4), (1, 3)), work="", a="1/4 < 1/3",
             notes="ASK: 'Which shaded part is smaller?' (1 quarter.) 'Which bar has more parts?' (Quarters.) Build the rule together: 'The greater the denominator, the smaller the fraction.'"),
        dict(prompt="Order from smallest to greatest.", svg=vstack(bars([(1, 3), (1, 8), (1, 5)], unit=260, h=36), ordr([(1, 3), (1, 8), (1, 5)]), gap=10), work="", a="1/8, 1/5, 1/3",
             notes="THINK ALOUD: 'Smallest first. The smallest part is in the bar with the most parts: eighths.' Point to each shaded part. '1 eighth, 1 fifth, 1 third.'"),
    ],
    wedo=[
        dict(prompt="Use the bars. Write &lt; or &gt;.", svg=pair((1, 7), (1, 5)), work="", a="1/7 < 1/5",
             notes="Partner A points to the smaller shaded part; partner B writes the sign. Both say: '1 seventh is smaller than 1 fifth.'"),
        dict(prompt="Shade 1 part of each bar. Write &lt; or &gt;.", svg=pair((1, 2), (1, 4), write=True), work="", a="1/2 > 1/4",
             notes="Partners shade 1 part of each bar, then compare. ASK: 'Which part is bigger?' (1 half.) '1 half is greater than 1 quarter.'"),
        dict(prompt="Esraa says 1/8 is greater than 1/3 because 8 is greater than 3. True or false?", svg=bars([(1, 8), (1, 3)], unit=300, h=48, big=True), work=TF,
             a="False. 1/8 < 1/3: eighths are smaller parts than thirds.",
             notes="ASK: 'Look at the bars. Which shaded part is bigger?' (1 third.) SAY: 'Esraa looked at 8 and 3 like whole numbers. More parts make smaller parts.'"),
        dict(prompt="Order from greatest to smallest.", svg=ordr([(1, 6), (1, 2), (1, 10), (1, 4)], asc=False), work="", a="1/2, 1/4, 1/6, 1/10",
             notes="ASK: 'Greatest first. Which unit fraction has the fewest parts?' (Halves.) Partners picture each bar, then write 1/2 > 1/4 > 1/6 > 1/10."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=pair((1, 3), (1, 6)), work="", a="1/3 > 1/6"),
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=pair((1, 9), (1, 4)), work="", a="1/9 < 1/4"),
        dict(stars=1, prompt="Write &lt; or &gt;.", svg=vstack(cmpc((1, 5), (1, 8), fs=46), cmpc((1, 10), (1, 7), fs=46), gap=16), work="", a="1/5 > 1/8 and 1/10 < 1/7"),
        dict(stars=2, prompt="Circle the greater fraction.", svg="", work=choices(["1/12", "1/11"]), a="1/11"),
        dict(stars=2, prompt="Order from smallest to greatest.", svg=ordr([(1, 7), (1, 2), (1, 9), (1, 5)]), work="", a="1/9, 1/7, 1/5, 1/2"),
        dict(stars=2, prompt="Circle all the fractions that are less than 1/4.", svg="", work=choices(["1/3", "1/6", "1/2", "1/10"]), a="1/6 and 1/10"),
        dict(stars=3, prompt="Find a missing denominator.", svg=xeq([(1, 5), "&gt;", (1, None), "&gt;", (1, 8)], fs=44, write=True), work="", a="6 or 7"),
        dict(stars=3, prompt="Mo says 1/10 is greater than 1/6. Explain why Mo is wrong.", svg=bars([(1, 10), (1, 6)], unit=300, h=46, big=True),
             work=fr("1/10 is {B} than 1/6") + '<p class="frame">because</p>' + lines(1), a="1/10 is smaller than 1/6 because tenths are smaller parts than sixths."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt; or &gt;.", svg=vstack(cmpc((1, 7), (1, 8), fs=44), cmpc((1, 10), (1, 8), fs=44), gap=14), work="", a="1/7 > 1/8 and 1/10 < 1/8"),
        dict(wide=True, prompt="Order from smallest to greatest.", svg=ordr([(1, 9), (1, 3), (1, 7), (1, 2)]), work="", a="1/9, 1/7, 1/3, 1/2"),
    ],
)

L["warm4"] = [
    calc("9 + 7 =", "16", "Addition facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([50, 10, 10, 5], grade="Grade 2"), "{B} dirhams"), "75 dirhams",
       "Count the money: 50 dh, 10 dh, 10 dh, 5 dh. ___ dirhams", "Money", "last term"),
    Wm(wq("Write the number.<br>3 hundreds, 5 tens, 2 ones.", None, "{B}"), "352", "3 hundreds, 5 tens, 2 ones = ___", "Place value", "last month"),
    calc("63 − 28 =", "35", "Subtraction", "last week"),
]
L["student_intro"] = "In this lesson we will compare and order unit fractions. We use bars of the same length to see which part is smaller."

# ---------- Guide D (Y3 Spr B3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 2 · Compare and order unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1FccZxWuYLp2Jxo86P51YkHHxOox7KkkR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When the numerator is 1, the greater the denominator, the smaller the fraction, because the same whole is split into more, smaller parts: “When the numerators are the same, the greater the denominator, the smaller the fraction.”</p>
<div class="dnm"><b>Do not miss:</b> the bars must be the same whole (the same length). A bigger denominator means smaller parts.</div>
<h4>Key model</h4><p>Two fraction strips of the same length, stacked and lined up, 1 part shaded in each.</p>
<h4>Avoid</h4><p>Non-unit fractions (that is Step 5). Bars of different lengths. Stating the rule before the strips show it.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: addition facts (fluency), money (last term), place value (last month), subtraction (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a unit fraction from a bar: 1 quarter.</li><li>Compare whole numbers with &gt;: 5 kg &gt; 2 kg.</li><li>Count the equal parts: 6.</li></ul>
<div class="dnm"><b>Gate:</b> if students think the whole changes size, stop. Fold two paper strips of the same length, one into 2 and one into 4, before any comparing.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>unit fraction</b> = 1 equal part of a whole: the numerator is 1</li><li><b>denominator</b> = how many equal parts in 1 whole</li><li><b>compare</b> = find which is greater or smaller</li></ul>
<h4>Teacher words</h4><ul><li>“Are the wholes the same size?”</li><li>“More equal parts: is each part bigger or smaller?”</li><li>“Line the bars up. Which shaded part is smaller?”</li></ul>
<h4>Routine</h4><p>See it (same bars), touch it (point to the shaded parts), say it (the stem), write it (&lt; or &gt;).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1 sixth and 1 fifth: same whole, more parts, smaller part.</li><li>1 quarter and 1 third: build the rule together.</li><li>Order 3 unit fractions with the bars.</li></ol>
<h4>Watch for</h4><ul><li><b>“1 sixth is bigger because 6 is bigger”:</b> “Line up the bars. Which shaded part is bigger?”</li><li><b>&lt; and &gt; mixed up:</b> “The open side faces the greater fraction.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the smaller shaded part, partner B writes the sign; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Esraa (1 eighth &gt; 1 third):</b> “Which shaded part is bigger?”</li><li><b>Ordering by the denominator:</b> “The greatest denominator is the smallest fraction.”</li></ul>
<h4>If stuck</h4><p>Compare 1 half and 1 quarter first with folded strips, then come back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips of the same length on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: compare two unit fractions with bars and say the rule. Leave the missing denominator and the explain item (★★★) until comparing two is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/7 &gt; 1/8 and 1/10 &lt; 1/8. Shows: compares unit fractions.</li><li>1/9, 1/7, 1/3, 1/2. Shows: orders with the rule.</li></ul>
<h4>Show call</h4><p>Show 1/8 and 1/3 as lined-up bars. “Esraa says 1/8 is greater. Prove Esraa wrong.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is smaller than ___.” “The whole is split into more parts, so each part is smaller.”</p><h4>Support</h4><p>Paper strips of the same length to fold.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Cubes for 9 + 7, play dirham coins, base 10 for 352 and 63.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: unit fraction, denominator, compare.",
    point="The same whole split into more equal parts gives smaller parts, so a greater denominator means a smaller unit fraction.",
    ell="Point to the 1 on top: “unit fraction”. Point to the bottom number: “denominator”. Students point and say.",
    student="“1/7 is smaller than 1/5 because the whole is split into more parts.” Choral, partner, alone.",
    tier2="Fold two paper strips of the same length: one into 5, one into 7. Shade 1 part of each and lay them together.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name the shaded part.", steps=["Count all the equal parts: 4.", "1 part is shaded.", "Write 1 over 4."], tools=[FBT(4)],
        point="The denominator counts the equal parts in the whole; the numerator counts the shaded parts.",
        ell="Frame: “1 out of 4 equal parts is shaded.”", tier2="Touch and count each part.",
        watch="Writing 1 over 3 (counts the parts not shaded). Response: “Count all the parts.”"),
    _gd(intro="In this problem we compare 5 kg and 2 kg.", steps=["5 is greater than 2.", "The open side faces 5.", "Write &gt;."], tools=[CMPT(5, 2)],
        point="The open side of &gt; or &lt; faces the greater amount.", ell="Frame: “5 kg is greater than 2 kg.”", tier2="Draw an open mouth on the symbol card.",
        watch="Writing &lt;. Response: “Which is greater? The open side faces it.”"),
    _gd(intro="In this problem we count the equal parts.", steps=["Touch each part.", "Count: 1, 2, 3, 4, 5, 6.", "Write 6."], tools=[FBT(6, 0)],
        point="The number of equal parts in 1 whole is the denominator.", ell="Frame: “The bar has ___ equal parts.”", tier2="Count with a finger on each part.",
        watch="Counting the lines (5). Response: “Count the spaces, not the lines.”",
        stuck="Gate: if equal parts are not secure, fold paper strips into equal parts first."),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare 1 sixth and 1 fifth.", steps=["Check: the bars are the same length.", "Point to the shaded parts.", "1 sixth is smaller.", "Write &lt;."],
        tools=[FBT(6), FBT(5), FLT(5, 6)], point="Same whole: 6 parts must be smaller than 5 parts, so 1 sixth is less than 1 fifth.",
        say="“Same whole. More parts. Is each part bigger or smaller?”", student="“1/6 is smaller than 1/5.”",
        ell="Gesture: hands wide for the whole, then cut it into more and more pieces.", tier2="Lay a folded strip of 6 under a strip of 5.",
        watch="Writing &gt; because 6 &gt; 5. Response: “Look at the shaded parts, not the numbers.”"),
    _gd(intro="In this problem we compare 1 quarter and 1 third.", steps=["Same whole: check.", "Quarters: 4 parts. Thirds: 3 parts.", "1 quarter is smaller.", "Write &lt;. Say the rule."],
        tools=[FLT(3, 4)], point="The rule comes from the bars: the greater the denominator, the smaller the fraction.",
        say="“When the numerators are the same, the greater the denominator, the smaller the fraction.”", student="“1/4 is smaller than 1/3.”",
        ell="Choral, then partner: say the rule twice.", tier2="Strips of 3 and 4 side by side.",
        watch="Students saying the rule backward. Response: “Go back to the bars. Which part is smaller?”"),
    _gd(intro="In this problem we order 3 unit fractions.", steps=["Find the smallest part: 1 eighth.", "Then 1 fifth.", "Then 1 third.", "Write them smallest to greatest."],
        tools=[FLT(3, 5, 8)], point="The most parts give the smallest part, so the greatest denominator goes first.",
        say="“Which bar has the most parts?”", student="“1/8 is the smallest.”",
        ell="Frame: “___ is the smallest. ___ is the greatest.”", tier2="Three strips: lay the shaded parts in a line.",
        watch="Writing 1/3, 1/5, 1/8 (order of denominators). Response: “Point to the smallest shaded part.”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we compare 1 seventh and 1 fifth.", steps=["Point to the smaller shaded part.", "1 seventh is smaller.", "Write &lt;."], tools=[FLT(5, 7)],
        point="Sevenths are smaller parts than fifths because the same whole is cut into more parts.", student="“1/7 is smaller than 1/5.”",
        ell="Partners say the stem together, then alone.", tier2="Strips of 5 and 7 on the table.",
        watch="Writing &gt;. Response: “Which shaded part is smaller?”"),
    _gd(intro="In this problem we shade 1 part of each bar.", steps=["Shade 1 part of the halves bar.", "Shade 1 part of the quarters bar.", "1 half is bigger.", "Write &gt;."], tools=[FBT(2), FBT(4)],
        point="1 half is 2 quarters long, so 1 half is greater than 1 quarter.", student="“1/2 is greater than 1/4.”",
        ell="Frame: “1/2 is greater than 1/4.”", tier2="Fold one strip in half and one in quarters.",
        watch="Shading the whole bar. Response: “Shade 1 part only.”"),
    _gd(intro="In this problem we check Esraa's idea.", steps=["Look at the shaded parts.", "1 third is bigger.", "Esraa is wrong: circle False."], tools=[FLT(3, 8)],
        point="Esraa read 8 and 3 as whole numbers. The denominator tells the size of the parts, not how much we have.",
        student="“False. 1/8 is smaller because eighths are smaller parts.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down. Frame: “Esraa is wrong because ___.”", tier2="Lay the 8 strip under the 3 strip.",
        watch="Agreeing with Esraa. Response: “Which shaded part is bigger?”"),
    _gd(intro="In this problem we order 4 unit fractions, greatest first.", steps=["Greatest: the fewest parts, 1 half.", "Then 1 quarter, 1 sixth.", "Smallest: 1 tenth.", "Write them with &gt;."],
        tools=[FLT(2, 4, 6, 10)], point="Fewer parts make bigger parts, so the smallest denominator is the greatest fraction.",
        student="“1/2 is the greatest.”", ell="Frame: “The greatest is ___.”", tier2="Picture strips; draw quick bars of the same length.",
        watch="Starting with 1 tenth. Response: “Greatest first. Which part is the biggest?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we compare 1 third and 1 sixth.", tools=[FLT(3, 6)], point="Thirds are bigger parts than sixths.",
        steps="1. Look at the shaded parts. 2. 1 third is bigger. 3. Write &gt;.", tell="“Look at the shaded parts, not the numbers.”",
        ell="Frame: “1/3 is greater than 1/6.”", tier2="Strips of 3 and 6.", watch="Writing &lt;. Response: “Which shaded part is bigger?”"),
    _gd(intro="In this problem we compare 1 ninth and 1 quarter.", tools=[FLT(4, 9)], point="Ninths are smaller parts than quarters.",
        steps="1. Look at the shaded parts. 2. 1 ninth is smaller. 3. Write &lt;.", tell="“The open side faces the greater fraction.”",
        ell="Frame: “1/9 is smaller than 1/4.”", tier2="Strips of 4 and 9.", watch="Writing &gt; because 9 &gt; 4. Response: “More parts: smaller parts.”"),
    _gd(intro="In this problem we compare without bars.", tools=[FLT(5, 8), FLT(7, 10)], point="Use the rule: the greater the denominator, the smaller the fraction.",
        steps="1. Picture the two bars. 2. More parts: smaller part. 3. Write the sign. 4. Do the second one.",
        tell="“Picture the bars before you write.”", ell="Frame: “___ is smaller because it has more parts.”", tier2="Draw two quick bars of the same length.",
        watch="Writing 1/5 &lt; 1/8. Response: “Which bar has more parts? Its part is smaller.”"),
    _gd(intro="In this problem we circle the greater fraction.", tools=[FLT(11, 12)], point="11 parts are bigger than 12 parts of the same whole.",
        steps="1. Compare the denominators: 11 and 12. 2. 12 parts are smaller. 3. Circle 1 eleventh.",
        tell="“Greater fraction: the fewer parts.”", ell="Frame: “1/11 is greater than 1/12.”", tier2="Two strips: fold 11 is hard, so draw it.",
        watch="Circling 1 twelfth. Response: “Which has more parts? Each part is smaller.”"),
    _gd(intro="In this problem we order 4 unit fractions, smallest first.", tools=[FLT(2, 5, 7, 9)], point="The greatest denominator is the smallest unit fraction.",
        steps="1. Smallest: the most parts, 1 ninth. 2. Then 1 seventh, 1 fifth. 3. Greatest: 1 half. 4. Write them with &lt;.",
        tell="“Smallest first. Look for the most parts.”", ell="Frame: “___ is the smallest.”", tier2="Cut cards and lay them in order.",
        watch="Writing 1/2 first. Response: “Is 1 half small or big?”"),
    _gd(intro="In this problem we circle all the fractions less than 1 quarter.", tools=[FLT(2, 3, 4, 6, 10)], point="Less than 1 quarter means more than 4 parts in the whole.",
        steps="1. Look at each fraction. 2. Is the denominator greater than 4? 3. Then it is less than 1 quarter: circle it. 4. Check all 4.",
        tell="“Circle ALL the right ones. There is more than one.”", ell="Frame: “___ is less than 1/4.”", tier2="Strips of 4, 6 and 10.",
        watch="Circling 1 third. Response: “Thirds are bigger than quarters.”"),
    _gd(intro="In this problem we find a missing denominator.", tools=[FLT(5, 6, 7, 8)], point="Between 1 fifth and 1 eighth: the denominator is between 5 and 8.",
        steps="1. 1 fifth is greater, 1 eighth is smaller. 2. The missing part is in between. 3. Try 6 or 7. 4. Write one.",
        tell="“There is more than one answer.”", ell="Frame: “The denominator could be ___.”", tier2="Strips 5, 6, 7, 8 in a row.",
        watch="Writing 4 or 9. Response: “Is 1 quarter smaller than 1 fifth?”", reveals="Uses the rule in both directions. Skip if overloaded."),
    _gd(intro="In this problem we explain why Mo is wrong.", tools=[FLT(6, 10)], point="Explain with the parts: tenths are smaller than sixths.",
        steps="1. Look at the bars. 2. 1 tenth is smaller. 3. Write “smaller”. 4. Write why: tenths are smaller parts.",
        tell="“Use the frame. Say it to a partner first.”", ell="Frame: “1/10 is smaller than 1/6 because tenths are smaller parts.”", tier2="Point to each shaded part, then say the frame.",
        watch="Writing “because 10 is bigger”. Response: “Talk about the size of the parts.”", reveals="Can explain, not only compare. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we compare 2 pairs of unit fractions.", steps=["Picture the bars.", "1 seventh &gt; 1 eighth.", "1 tenth &lt; 1 eighth."], tools=[FLT(7, 8, 10)],
        point="The same whole cut into more equal parts gives smaller parts, so 1/7 &gt; 1/8 and 1/10 &lt; 1/8.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Two wrong signs. Note it for the warm-up tomorrow.", reveals="Compares unit fractions correctly."),
    _gd(intro="In this problem we order 4 unit fractions.", steps=["Smallest: most parts.", "1 ninth, 1 seventh, 1 third, 1 half."], tools=[FLT(2, 3, 7, 9)],
        point="The most equal parts make the smallest part, so the greatest denominator goes first: 1/9 is the smallest, 1/2 the greatest.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Ordered by the denominators. Note who for tomorrow.", reveals="Orders using the rule."),
]): p["guide"] = g
# page cap (5 + 2 Extra Practice, nothing left out): ordering is modelled in the We Do (greatest first) with the
# same think-aloud, so the third I Do (order 1/3, 1/8, 1/5) is not printed.
L["ido"].pop(2)
L["guide"]["I Do"] = L["guide"]["I Do"].replace("<li>Order 3 unit fractions with the bars.</li>", "")
# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


def _two(a, b):
    """support card for comparing 1/a and 1/b with same-length strips."""
    sm, bg = (a, b) if a > b else (b, a)
    return _S([f"Take 2 paper strips the same length.", f"Fold one into {a} equal parts and one into {b}.", "Shade 1 part of each. Lay the strips together.",
               f"The part from the {sm} strip is smaller."],
              [f"Draw 2 bars the same length.", f"Split one into {a} parts, one into {b}.", "Shade 1 part of each and compare."],
              f"“Same whole. {sm} parts are smaller than {bg} parts.”", [FBT(a), FBT(b), FLT(*sorted({a, b}))])


def _ord(dens, big_first=False):
    ds = sorted(dens, reverse=not big_first)
    return _S(["Take a fraction strip set: one strip for each denominator.", "Shade 1 part of each strip.", "Line the shaded parts up by size.",
               "Read them in order."],
              ["Draw bars the same length, one under the other.", "Shade 1 part of each.", "The bar with the most parts has the smallest part."],
              "“More parts in the whole make each part smaller.”", [FLT(*sorted(dens))] + [FBT(d) for d in ds[:2]])


_add_support(L, {
    "prereq": [
        _S(["Fold a paper strip into 4 equal parts.", "Color 1 part.", "Count all the parts: 4. 1 part is shaded."], ["Draw a bar with 4 equal parts.", "Shade 1.", "Write 1 on top, 4 below."],
           "“1 out of 4 equal parts: 1 quarter.”", [FBT(4)]),
        _S(["Put 5 cubes and 2 cubes on a balance (1 cube = 1 kg).", "The 5 side goes down: it is heavier.", "The open side faces 5."], ["Draw a tower of 5 and a tower of 2.", "Draw the sign: open side to the tall tower."],
           "“5 is greater than 2. The open side faces the greater amount.”", [CMPT(5, 2), {"k": "scale", "mode": "balance", "left": ["cube"] * 5, "right": ["cube"] * 2}]),
        _S(["Fold a strip into 6 equal parts.", "Open it. Touch each part and count."], ["Draw a bar. Dot each part as you count: 6."],
           "“Count the spaces, not the lines.”", [FBT(6, 0)]),
    ],
    "ido": [_two(6, 5), _two(4, 3)],
    "wedo": [_two(7, 5), _two(2, 4),
             _S(["Fold one strip into 8 parts, one into 3.", "Shade 1 part of each.", "Lay them together: 1 third is longer.", "Esraa is wrong."],
                ["Draw 2 bars the same length: 8 parts and 3 parts.", "Shade 1 part each.", "The third is bigger."],
                "“8 parts are smaller than 3 parts of the same whole.”", [FBT(8), FBT(3), FLT(3, 8)]),
             _ord([6, 2, 10, 4], big_first=False)],
    "youdo": [_two(3, 6), _two(9, 4),
              _S(["Fold strips into 5 and 8. Compare 1 part.", "Fold strips into 10 and 7. Compare 1 part."], ["Draw 2 bars for 5 and 8; then 2 bars for 10 and 7.", "Shade 1 part of each."],
                 "“More parts: smaller part.”", [FLT(5, 8), FLT(7, 10)]),
              _S(["Use strips of 11 and 12 from a fraction strip set.", "Shade 1 part of each.", "The 11 part is a little longer."], ["Draw 2 long bars the same length.", "11 parts and 12 parts: the 11 part is bigger."],
                 "“Fewer parts make bigger parts.”", [FBT(11), FBT(12), FLT(11, 12)]),
              _ord([7, 2, 9, 5], big_first=True),
              _S(["Lay out strips for 4, 3, 6, 2 and 10.", "Shade 1 part of each.", "Put each next to the quarter strip.", "Shorter than 1 quarter: circle it."],
                 ["Draw a bar in 4 parts. Shade 1.", "Draw bars for 3, 6, 2, 10 under it.", "Which shaded parts are shorter?"],
                 "“Less than 1 quarter means more than 4 parts.”", [FLT(2, 3, 4, 6, 10)]),
              _S(["Lay out strips for 5, 6, 7 and 8.", "Shade 1 part of each.", "Find a part between the fifth and the eighth."], ["Draw bars for 5, 6, 7, 8 under each other.", "The sixth and seventh parts are in between."],
                 "“It must be smaller than 1 fifth and bigger than 1 eighth.”", [FLT(5, 6, 7, 8)]),
              _S(["Fold strips into 10 and 6.", "Shade 1 part of each.", "Lay them together: the tenth is shorter."], ["Draw 2 bars the same length: 10 parts and 6 parts.", "Shade 1 part each."],
                 "“Tenths are smaller parts than sixths.”", [FBT(10), FBT(6), FLT(6, 10)])],
    "exit": [_S(["Strips for 7 and 8: compare 1 part.", "Strips for 10 and 8: compare 1 part."], ["Draw bars for 7, 8 and 10 the same length.", "Shade 1 part of each."],
                "“More parts: smaller part.”", [FLT(7, 8, 10)]),
             _ord([9, 3, 7, 2], big_first=True)],
})

NLW = lambda a, b, s, j: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all", "jumps": j}
L["warm4_guides"] = [
    _gd(intro="Box 1: we add 9 and 7.", steps=["Start at 9.", "Make 10: 9 + 1.", "6 more: 16."], point="Making 10 first is easier, because 10 + 6 is easy to see.",
        ell="Frame: “9 + 7 = ___.”", tier2="Use a double ten frame.", watch="Writing 15 (counts 9 again). Response: “Start at 9, count on 7.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 7, "frames": 2}, NLW(0, 20, 1, [[9, 10, "+1"], [10, 16, "+6"]])],
        support=_S(["Put 9 counters in a ten frame.", "Add 7: 1 fills the frame, 6 go in the next.", "10 and 6 make 16."], ["Draw a number line 0 to 20.", "Jump 9 to 10, then 10 to 16."],
                   "“Make 10 first.”", [{"k": "tenframe", "count": 9, "count2": 7, "frames": 2}])),
    _gd(intro="Box 2: we count dirhams.", steps=["Start with the biggest coin: 50.", "Count on 10, 10: 60, 70.", "Then 5: 75."], point="Start with the coin worth the most, then count on.",
        ell="Frame: “There are ___ dirhams.”", tier2="Give play coins.", watch="Counting 4 coins as 4. Response: “What is each coin worth?”",
        tools=[{"k": "coins", "coins": [50, 10, 10, 5]}],
        support=_S(["Lay out play coins 50, 10, 10, 5.", "Touch each coin and count on: 50, 60, 70, 75."], ["Draw the coins in a row.", "Write the count under each: 50, 60, 70, 75."],
                   "“Start with the biggest coin.”", [{"k": "coins", "coins": [50, 10, 10, 5]}])),
    _gd(intro="Box 3: we build a number.", steps=["3 hundreds: 300.", "5 tens: 50.", "2 ones: 2.", "352."], point="Each digit tells how many hundreds, tens or ones.",
        ell="Frame: “3 hundreds, 5 tens, 2 ones is ___.”", tier2="Use base 10.", watch="Writing 30052. Response: “One digit in each column.”",
        tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 352}],
        support=_S(["Lay out 3 flats, 5 rods, 2 cubes.", "Count: 300, 350, 352."], ["Draw a place value chart.", "Write 3, 5, 2 in H, T, O."],
                   "“3 hundreds, 5 tens, 2 ones.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 352}])),
    _gd(intro="Box 4: we subtract 28 from 63.", steps=["Take away 20: 43.", "Take away 3: 40.", "Take away 5: 35."], point="Taking away in parts keeps each step easy.",
        ell="Frame: “63 − 28 = ___.”", tier2="Use base 10.", watch="Writing 45 (8 − 3). Response: “3 ones: is there enough to take 8?”",
        tools=[NLW(30, 70, 5, [[63, 43, "−20"], [43, 40, "−3"], [40, 35, "−5"]]), {"k": "column", "op": "-", "a": 63, "b": 28}],
        support=_S(["Make 63 with 6 rods and 3 cubes.", "Swap 1 rod for 10 cubes.", "Take away 2 rods and 8 cubes: 35."], ["Draw a number line 30 to 70.", "Jump back 20, then 3, then 5."],
                   "“Not enough ones: exchange a ten.”", [NLW(30, 70, 5, [[63, 43, "−20"], [43, 40, "−3"], [40, 35, "−5"]])])),
]

finish(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Comparing fractions is Grade 3 (3.NF.A.3d)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 7 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'tenframe', 'count': 9, 'count2': 7, 'frames': 2}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['65 dirhams', '75 dirhams', '85 dirhams'], answer='75 dirhams', correct_when='Points to or taps 75 dirhams: 75 dirhams', tool={'k': 'coins', 'coins': [50, 10, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[351, 352, 353], answer=352, correct_when='Shows 352 (number cards, arrow cards or base ten): 352', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 352}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 − 28 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'numberline', 'from': 30, 'to': 70, 'step': 5, 'labels': 'all', 'jumps': [[63, 43, '−20'], [43, 40, '−3'], [40, 35, '−5']]}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 5 kg > 2 kg', tool={'k': 'compare', 'a': 5, 'b': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'fractionbar', 'den': 6, 'shaded': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 1 sixth < 1 fifth', tool={'k': 'fractionbar', 'den': 6, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 1 quarter < 1 third', tool={'k': 'fractionlines', 'dens': [3, 4]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 1 seventh < 1 fifth', tool={'k': 'fractionlines', 'dens': [5, 7]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 1 half > 1 quarter', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 1 eighth < 1 third: eighths are smaller parts than thirds.', tool={'k': 'fractionlines', 'dens': [3, 8]}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 1 half, 1 quarter, 1 sixth, 1 tenth', tool={'k': 'fractionlines', 'dens': [2, 4, 6, 10]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): 1 third > 1 sixth', tool={'k': 'fractionlines', 'dens': [3, 6]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 1 ninth < 1 quarter', tool={'k': 'fractionlines', 'dens': [4, 9]}),
        dict(mode='say', prompt='Tell me each sign: 1/5 ___ 1/8 and 1/10 ___ 1/7.', frame='The signs are ___ and ___.', correct_when='Says them (or holds up the sign cards): 1 fifth > 1 eighth and 1 tenth < 1 seventh', tool={'k': 'fractionlines', 'dens': [5, 8]}),
        dict(mode='tap', card='word', prompt='Point to the greater fraction: 1/12 or 1/11.', choices=['1/12', '1/11'], answer='1/11', correct_when='Points to or taps 1/11: 1/11', tool={'k': 'fractionlines', 'dens': [11, 12]}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 1 ninth, 1 seventh, 1 fifth, 1 half', tool={'k': 'fractionlines', 'dens': [2, 5, 7, 9]}),
        dict(mode='tap', card='word', prompt='Point to all the fractions that are less than 1/4.', choices=['1/3', '1/6', '1/2', '1/10'], answers=['1/6', '1/10'], correct_when='Points to 1/6 and 1/10', tool={'k': 'fractionlines', 'dens': [2, 3, 4, 6, 10]}),
        dict(mode='tap', card='number', prompt='Point to the missing denominators that work: 1/5 > 1/___ > 1/8.', choices=[4, 6, 7, 9], answers=[6, 7], correct_when='Points to 6 and 7 (1/5 > 1/6 > 1/8 and 1/5 > 1/7 > 1/8)', tool={'k': 'fractionlines', 'dens': [5, 6, 7, 8]}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 1 tenth is smaller than 1 sixth because tenths are smaller parts than sixths.', tool={'k': 'fractionlines', 'dens': [6, 10]}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me each sign: 1/7 ___ 1/8 and 1/10 ___ 1/8.', frame='The signs are ___ and ___.', correct_when='Says them (or holds up the sign cards): 1 seventh > 1 eighth and 1 tenth < 1 eighth', tool={'k': 'fractionlines', 'dens': [7, 8, 10]}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 1 ninth, 1 seventh, 1 third, 1 half', tool={'k': 'fractionlines', 'dens': [2, 3, 7, 9]}),
    ],
})
