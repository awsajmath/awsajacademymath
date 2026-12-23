"""G5 · Fractions as division.
Sources: WRM Y6 Spring Block 4 (Fractions, decimals and percentages) Step 2 teaching slides, worksheet, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: pizzas shared into equal slices, short division
(bus stop) on squared paper with the decimal point and exchanged digits, dates shared onto plates.
CCSS test type added (NF test Q6): 4 children share 22 dates, the answer as a mixed number, and between which two
whole numbers it lies.
Built by year batch yb42 in the new design (warm4, intros, tools, calc cells, test formats, work grids)."""
from defs._yb42 import (_gd, fr, frs, big, calc, Wm, lines, yes_no, mc, tf_rows, sf, warm_guide, big_boxes, finish)
from defs._yb42_g5 import sdiv, pizzas, share_items

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}
SHARE = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?"}
FB = lambda d, n: {"k": "fractionbar", "den": d, "shaded": n}
MIX = lambda n, d: {"k": "mixedfrac", "num": n, "den": d, "shape": "circle"}

L = dict(
    id="G5_Fractions_as_division", warm_h=30, check_h=46,
    tools=["pvchart", "fractionbar", "barmodel", "mixedfrac", "grid"],
    grade="Grade 5",
    title="Fractions as division",
    ican="I can write a fraction as a division and find its decimal.",
    ccss="5.NF.B.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 2",
    student_intro="In this lesson we will see that a fraction is a division and find the decimal.",
    warm4=[
        calc("63 ÷ 9 =", "7", "Divide", "fluency"),
        Wm(f'Find the answer.{big("2/9 + 5/9 = {F}")}', "7 ninths", "2 ninths + 5 ninths = ___", "Add fractions", "last week"),
        dict(calc("3/4 of 12 =", "9", "Fractions", "last month"), slide="3 quarters of 12 = ___"),
        calc("1,476 ÷ 4 =", "369", "Divide", "last term"),
    ],
    prereq=[
        dict(q=big("12 ÷ 4 = {B}"), a="3", slide="12 ÷ 4 = ___"),
        dict(q=big("1 one = {B} tenths"), a="10", slide="1 one = ___ tenths"),
        dict(q=f'Write {sf(3, 4)}<br>as a decimal.{big("{B}")}', a="0.75", slide="Write 3/4 as a decimal."),
    ],
    intro=dict(
        vocab=[("divide", "share into equal groups"), ("exchange", "swap 1 one for 10 tenths"),
               ("numerator", "the top number: the amount we share")],
        svg=pizzas(3, 4, give=1, r=62),
        rule="A fraction is a division: the numerator ÷ the denominator. So 3/4 = 3 ÷ 4. Share 3 pizzas between 4 children: each child gets 3/4 of a pizza.",
        stem="The fraction ___ is ___ ÷ ___.",
    ),
    ido=[
        dict(wide=True, prompt="Share 3 pizzas between 4 children. Each child gets 1 slice of each pizza.",
             svg=pizzas(3, 4, give=1, r=62), work=fr("3 ÷ 4 = {F} of a pizza"), a="3/4 of a pizza"),
        dict(prompt="Find 1 ÷ 2. Exchange 1 one for 10 tenths.", svg=sdiv("2", "1.0", "0.5", ex={1: "1"}),
             work=fr('<span class="nw">' + sf(1, 2) + " = 1 ÷ 2 = {B}</span>"), a="0.5"),  # picture fixes (G5): one line
        dict(prompt="Find 3 ÷ 4. Exchange. Then keep dividing.", svg=sdiv("4", "3.00", "0.75", ex={1: "3", 2: "2"}),
             work=fr('<span class="nw">' + sf(3, 4) + " = 3 ÷ 4 = {B}</span>"), a="0.75"),
    ],
    wedo=[
        dict(prompt="Complete.", work=frs(sf(2, 3) + " = {B} ÷ {B}", sf(4, 7) + " = {B} ÷ {B}", "3 ÷ 5 = {F}"),
             a="2 ÷ 3. 4 ÷ 7. 3/5."),
        dict(prompt="Use short division. Find the decimal.", svg=sdiv("5", "4.0", boxes=True), work=fr(sf(4, 5) + " = {B}"),
             a="0.8"),
        dict(wide=True, multistep=True, prompt="4 children share 22 dates equally. 1. How many dates does each child get? 2. Between which 2 whole numbers is the answer?",
             svg=share_items(22, 4), work=frs("Each child gets {B} {F} dates.", "Between {B} and {B}"),
             a="5 2/4 = 5 1/2 dates. Between 5 and 6."),
        dict(prompt="Amna says: “3/5 = 5 ÷ 3.” Is Amna right? Explain.", work=yes_no() + lines(1),
             a="No. The numerator is divided by the denominator: 3/5 = 3 ÷ 5."),
    ],
    youdo=[
        dict(stars=1, prompt="Write each fraction as a division.", work=frs(sf(1, 3) + " = {B} ÷ {B}", sf(5, 8) + " = {B} ÷ {B}"),
             a="1 ÷ 3. 5 ÷ 8."),
        dict(stars=1, prompt="Write each division as a fraction.", work=frs("2 ÷ 9 = {F}", "7 ÷ 10 = {F}"), a="2/9. 7/10."),
        dict(stars=1, prompt="Use short division. Find the decimal.", svg=sdiv("4", "1.00", boxes=True), work=fr(sf(1, 4) + " = {B}"),
             a="0.25"),
        dict(stars=2, prompt="Use short division. Find the decimal.", svg=sdiv("8", "3.000", boxes=True), work=fr(sf(3, 8) + " = {B}"),
             a="0.375"),
        dict(stars=2, prompt="Which is the same as 7 ÷ 8? Circle one.", work=mc([sf(8, 7), sf(7, 8), "0.78", "1.14"]), a="b) 7/8"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows(sf(1, 2) + " = 1 ÷ 2 = 0.5", sf(5, 8) + " = 1.6", sf(2, 5) + " = 0.4"),
             a="True. False (5 ÷ 8 = 0.625). True."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="5 children share 12 cakes equally. 1. How many cakes does each child get? 2. Between which 2 whole numbers is the answer?",
             a="12 ÷ 5 = 12/5 = 2 2/5 cakes. Between 2 and 3."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="4 friends share 3 pizzas. 5 friends share 4 pizzas. Who gets more pizza each? Explain.",
             a="3 ÷ 4 = 0.75. 4 ÷ 5 = 0.8. The 5 friends each get more (0.8 > 0.75)."),
    ],
    exit=[
        dict(wide=True, prompt="Write 1/8 as a division. Then find the decimal.", work=fr(sf(1, 8) + " = {B} ÷ {B} = {B}"),
             a="1 ÷ 8 = 0.125"),
        dict(wide=True, prompt="3 children share 7 dates equally. How many dates does each child get?",
             work=fr("{B} {F} dates"), a="7 ÷ 3 = 2 1/3 dates"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 2 · Fractions as division"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fraction is a division: the numerator ÷ the denominator. “The fraction 3/4 is 3 ÷ 4.” Share by exchanging, or use short division, to find the decimal.</p>
<div class="dnm"><b>Do not miss:</b> the order: top ÷ bottom (3/5 = 3 ÷ 5, not 5 ÷ 3). Keep dividing with zero placeholders (3.00), never “remainder 2”.</div>
<h4>Key model</h4><p>Pizzas shared into equal slices, then place value counters (exchange 1 one for 10 tenths), then short division.</p>
<h4>Avoid</h4><p>Short division before the sharing model. Accepting a decimal more than 1 for a proper fraction.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), add fractions (last week), fraction of an amount (last month), short division (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>12 ÷ 4 = 3.</li><li>1 one = 10 tenths.</li><li>3/4 = 0.75.</li></ul>
<div class="dnm"><b>Gate:</b> if “1 one = 10 tenths” is not secure, exchange real place value counters before any short division.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divide</b> = share into equal groups</li><li><b>exchange</b> = swap 1 one for 10 tenths</li><li><b>numerator</b> = the top number: the amount we share</li></ul>
<h4>Teacher words</h4><ul><li>“Which number is shared? The top. Into how many parts? The bottom.”</li><li>“Can you share 1 one into 4 equal parts? What do you exchange it for?”</li></ul>
<h4>Routine</h4><p>Say the fraction as a division → set out short division → exchange what is left for the next smaller place (tenths, hundredths) and keep sharing → read the decimal → check: less than 1?</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 pizzas between 4: each child gets 3 slices of 1/4: 3/4. So 3 ÷ 4 = 3/4.</li><li>1 ÷ 2: exchange 1 one for 10 tenths, share: 0.5.</li><li>3 ÷ 4: exchange 3 ones for 30 tenths, then the 2 tenths left for 20 hundredths: 0.75.</li></ol>
<h4>Watch for</h4><ul><li><b>3 ÷ 4 = 0.7 r 2:</b> “2 tenths are left. Exchange them for 20 hundredths and keep sharing.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the fraction. B says the stem “The fraction ___ is ___ ÷ ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>22 dates:</b> “2 dates are left. Share them too: each child gets 2/4 more.”</li><li><b>Amna's 5 ÷ 3:</b> “Is 3/5 more or less than 1? Is 5 ÷ 3?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is the answer more or less than 1?”, then “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters on every desk. The ★★★ problems have grid paper: write both steps.</p>
<h4>Skip if overloaded</h4><p>Protect: fraction as division and short division to a decimal. Leave the cakes and the pizzas (★★★) until short division is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/8 = 1 ÷ 8 = 0.125: fraction as division and short division.</li><li>7 dates between 3: 2 1/3: a share with a fraction answer.</li></ul>
<h4>Show call</h4><p>Show “5/8 = 1.6”. “True or false? How do you know?” (False: 5/8 is less than 1; 5 ÷ 8 = 0.625.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The fraction ___ is ___ ÷ ___.” “I exchange 1 one for 10 tenths.” “Each child gets ___.”</p><h4>Support</h4><p>Place value counters and chart, paper circles to cut into equal slices, grid paper for short division.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for boxes 1 and 4; fraction strips for boxes 2 and 3.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: divide, exchange and numerator.",
                       point="A fraction is a division. 3/4 means 3 shared into 4 equal parts, so 3/4 = 3 ÷ 4.",
                       ell="Act it out: share 3 paper pizzas between 4 students. Frame: “The fraction 3/4 is 3 ÷ 4.”",
                       student="“3 shared between 4 is 3/4 each.” Choral, partner, alone.",
                       tier2="Paper circles cut into quarters; deal 1 slice of each circle to each student.",
                       watch="Dividing the wrong way (4 ÷ 3). Response: “The top is the amount we share. Is each share more or less than 1?”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we divide.", point="12 shared into 4 equal groups is 3.", say="“4 times what is 12?”", ell="Frame: “12 ÷ 4 = 3.”",
        tier2="12 counters in 4 groups.", watch="Writing 8 (subtracting). Response: “Share into 4 groups.”",
        tools=[{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}]),
    _gd(intro="In this problem we exchange 1 one.", point="1 one is worth 10 tenths: we can swap them.", say="“How many tenths make 1 whole?”",
        ell="Teach “exchange” with a swap gesture.", tier2="Swap a real 1 counter for 10 tenth counters.",
        watch="Writing 1. Response: “Count the tenths in 1 whole bar.”", tools=[PV("1")],
        stuck="Gate: if exchanging is not secure, practice with real counters first."),
    _gd(intro="In this problem we write 3/4 as a decimal.", point="3/4 = 75/100 = 0.75 (from yesterday).", say="“Make the denominator 100.”",
        ell="Frame: “3/4 is 75 hundredths.”", tier2="Known-facts card: 1/4 = 0.25.", watch="Writing 3.4 or 0.34. Response: “3/4 is less than 1. Make 100 first.”",
        tools=[{"k": "decimalgrid", "shaded": 75}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we share 3 pizzas between 4.", point="Cut every pizza into 4. Each child gets 1 slice from each pizza: 3 quarters = 3/4. So 3 ÷ 4 = 3/4.",
        steps="1. Cut each pizza into 4 equal slices. 2. Give each child 1 slice of each pizza. 3. Count one child's slices: 3 quarters.",
        say="“Each child gets 3 slices. Each slice is a quarter.”", student="“3 shared between 4 is 3/4 each.”",
        ell="Act it out with paper circles.", tier2="Color one child's slices.", watch="Writing 4/3. Response: “Is each child's share more or less than 1 pizza?”",
        tools=[MIX(3, 4)]),
    _gd(intro="In this problem we find 1 ÷ 2 as a decimal.", point="1 one will not share into 2. Exchange it for 10 tenths; 10 tenths ÷ 2 = 5 tenths = 0.5.",
        steps="1. 1 ÷ 2: 0 ones, write 0 and the point. 2. Exchange 1 one for 10 tenths. 3. 10 ÷ 2 = 5 tenths. 4. 0.5.",
        say="“Can we share 1 one into 2? What do we exchange it for?”", student="“I exchange 1 one for 10 tenths.”",
        ell="Teach “exchange” with a swap gesture.", tier2="Real counters on a place value chart.",
        watch="Writing 2 or 0.2. Response: “Is a half bigger or smaller than 1?”", tools=[PV("1")]),
    _gd(intro="In this problem we find 3 ÷ 4 as a decimal.", point="3 ones will not share into 4: exchange for 30 tenths. 30 ÷ 4 = 7 r 2, so exchange 2 tenths for 20 hundredths. 20 ÷ 4 = 5. 0.75.",
        steps="1. Write 3.00. 2. 3 ÷ 4 = 0, exchange: 30 tenths. 3. 30 ÷ 4 = 7, 2 left: exchange to 20 hundredths. 4. 20 ÷ 4 = 5. 5. 0.75.",
        say="“2 tenths are left. Exchange them for 20 hundredths. Keep sharing.”", student="“3/4 = 3 ÷ 4 = 0.75.”", ell="Frame: “I exchange ___ for ___.”",
        tier2="Place value counters on a chart; share into 4 groups.", watch="Writing 0.7 r 2. Response: “3 is 3.00. Exchange the 2 tenths for 20 hundredths.”",
        tools=[PV("3")]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we write fractions as divisions.", point="Numerator ÷ denominator: 2/3 = 2 ÷ 3. A division is a fraction: 3 ÷ 5 = 3/5.",
        say="“Top first, then ÷, then the bottom.”", ell="Point to the top, then the bottom, saying “2 divided by 3”.",
        tier2="Color the numerator red; it goes first.", watch="Writing 3 ÷ 2. Response: “The top is the amount we share.”", tools=[FB(3, 2)]),
    _gd(intro="In this problem we use short division.", point="4 ÷ 5: exchange 4 ones for 40 tenths. 40 ÷ 5 = 8 tenths. 0.8.", say="“4 ones into 5 groups? Exchange.”",
        ell="Frame: “4/5 = 4 ÷ 5 = ___.”", tier2="Counters: 40 tenths into 5 groups.", watch="Writing 1.25 (5 ÷ 4). Response: “Is 4/5 less than 1?”",
        tools=[PV("4")]),
    _gd(intro="In this problem we share 22 dates between 4.", point="22 ÷ 4 = 5 with 2 left. Share the 2 left: each child gets 2/4 = 1/2 more. 5 1/2 is between 5 and 6.",
        steps="1. Deal the dates: 5 each, 2 left. 2. Cut the 2 left into 4 equal parts each. 3. Each child gets 2/4 more. 4. 5 2/4 = 5 1/2. 5. It is between 5 and 6.",
        say="“Can we share the 2 left? Cut each one into 4.”", student="“Each child gets 5 and a half dates. That is between 5 and 6.”",
        ell="Pre-teach “dates” (show a date) and “left”. Frame: “Each child gets ___.”", tier2="22 counters and 4 plates; cut 2 paper dates.",
        watch="Writing 5 r 2. Response: “Can we share the 2 left? Each child gets part of them.”", tools=[SHARE(22, 4)]),
    _gd(intro="In this problem we check Amna's division.", point="3/5 = 3 ÷ 5 (less than 1). 5 ÷ 3 is more than 1.", say="“Is 3/5 more or less than 1? Is 5 ÷ 3?”",
        student="“Amna is not right because the numerator is divided by the denominator.”", ell="Frame: “Amna is not right because ___.”",
        tier2="Share 3 paper pizzas between 5 students.", watch="Agreeing with Amna. Response: “The top is the amount shared.”", tools=[FB(5, 3)]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write fractions as divisions.", point="★ Numerator ÷ denominator: 1/3 = 1 ÷ 3, 5/8 = 5 ÷ 8.",
        steps="1. Write the numerator. 2. Write ÷. 3. Write the denominator.", tell="“The top number goes first.”",
        ell="Frame: “The fraction ___ is ___ ÷ ___.”", tier2="Point to the top, then the bottom.", watch="Writing 3 ÷ 1. Response: “Top first.”",
        tools=[FB(8, 5)]),
    _gd(intro="In this problem we write divisions as fractions.", point="★ The number shared is the numerator: 2 ÷ 9 = 2/9, 7 ÷ 10 = 7/10.",
        steps="1. The first number goes on top. 2. The second number goes on the bottom.", tell="“First number on top.”",
        ell="Frame: “___ ÷ ___ is the fraction ___.”", tier2="Fraction strips: 2 ninths.", watch="Writing 9/2. Response: “Is 2 ÷ 9 more or less than 1?”",
        tools=[FB(9, 2)]),
    _gd(intro="In this problem we find 1/4 as a decimal.", point="★ 1 ÷ 4: exchange to 10 tenths: 2 each, 2 left; exchange to 20 hundredths: 5 each. 0.25.",
        steps="1. 1 ÷ 4 = 0: write 0 and the point. 2. 10 tenths ÷ 4 = 2, 2 left. 3. 20 hundredths ÷ 4 = 5. 4. 0.25.",
        tell="“Write the point above the point.”", ell="Frame: “I exchange ___ for ___.”", tier2="Counters on a place value chart.",
        watch="Writing 0.2 r 2. Response: “Exchange the 2 tenths and keep going.”", tools=[PV("1")]),
    _gd(intro="In this problem we find 3/8 as a decimal.", point="★★ 3 ÷ 8 needs 3 zeros: 30 ÷ 8 = 3 r 6, 60 ÷ 8 = 7 r 4, 40 ÷ 8 = 5. 0.375.",
        steps="1. Write 3.000. 2. Divide each place. 3. Exchange the remainder into the next place. 4. Stop when nothing is left.",
        tell="“Write 3 as 3.000. Keep exchanging what is left for the next place until nothing is left.”", ell="Frame: “3/8 = 3 ÷ 8 = ___.”", tier2="Multiplication chart for the 8s column.",
        watch="Writing 2.6 (8 ÷ 3). Response: “3/8 is less than 1. Is your answer less than 1?”", tools=[PV("3")]),
    _gd(intro="In this problem we choose the fraction for 7 ÷ 8.", point="★★ 7 ÷ 8 = 7/8 (top ÷ bottom). 8/7 is 8 ÷ 7.",
        steps="1. Write 7 ÷ 8 as a fraction. 2. Find it in the choices. 3. Circle it.", tell="“The first number is the numerator.”",
        ell="Read each choice aloud.", tier2="Cover the decimal choices first.", watch="Circling 8/7. Response: “Is 7 ÷ 8 less than 1?”",
        tools=[FB(8, 7)]),
    _gd(intro="In this problem we check if each statement is true.", point="★★ 1/2 = 0.5. 5/8 is less than 1, so not 1.6 (5 ÷ 8 = 0.625). 2/5 = 0.4.",
        steps="1. Write the fraction as a division. 2. Is the answer less than 1? 3. Divide to check. 4. Circle True or False.",
        tell="“A proper fraction is less than 1.”", ell="Teach True = right, False = not right.", tier2="Known-facts card: 1/2, 1/4, 1/5.",
        watch="Calling 5/8 = 1.6 true. Response: “1.6 is 8 ÷ 5. Which way around?”", tools=[PV("5")]),
    _gd(intro="In this problem we share 12 cakes between 5.", point="★★★ 12 ÷ 5 = 2 with 2 left; the 2 left shared into 5 is 2/5. 2 2/5 is between 2 and 3.",
        steps="1. 12 ÷ 5 = 2, 2 left. 2. Share the 2 left: 2/5 each. 3. Write 2 2/5. 4. Name the whole numbers either side.",
        tell="“Share the cakes that are left too.”", ell="Frame: “Each child gets ___ cakes.”", tier2="12 counters, 5 plates; cut 2 paper cakes.",
        watch="Writing 2 r 2. Response: “The 2 left are shared too: 2 fifths each.”", tools=[MIX(12, 5)],
        reveals="Shares with a fraction answer. Skip if overloaded."),
    _gd(intro="In this problem we compare two shares.", point="★★★ 3 ÷ 4 = 0.75. 4 ÷ 5 = 0.8. 0.8 > 0.75, so the 5 friends each get more.",
        steps="1. Write each share as a division. 2. Find each decimal. 3. Compare. 4. Explain.",
        tell="“Make both shares decimals. Then compare.”", ell="Frame: “___ get more because ___.”", tier2="Fraction bars for 3/4 and 4/5.",
        watch="Choosing 4 friends because there are fewer friends. Response: “There are more pizzas too. Find each share.”",
        tools=[{"k": "fractionlines", "dens": [4, 5], "marks": ["3/4", "4/5"]}], reveals="Uses division to compare fractions. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write 1/8 as a division and a decimal.", point="1/8 = 1 ÷ 8 = 0.125.", reveals="Fraction as division and short division.",
        ell="Read it aloud.", tier2="Allow place value counters.", watch="Writing 8 ÷ 1 = 8. Note it; reteach top ÷ bottom.", tools=[{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}, {"k": "fractionbar", "den": 8, "shaded": 1}]),
    _gd(intro="In this problem we share 7 dates between 3.", point="7 ÷ 3 = 2 with 1 left; 1/3 each: 2 1/3 dates.", reveals="Shares with a mixed number answer.",
        ell="Read it aloud. Show a date.", tier2="Allow counters.", watch="Writing 2 r 1. Note it; reteach sharing what is left.", tools=[{"k": "mixedfrac", "num": 7, "den": 3, "shape": "circle"}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 7, "remainder": 1, "item": "dates"}]),
]): p["guide"] = g
big_boxes(L)
finish(L)


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


PV4 = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}
FBR = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k}


def SD(n, d, dec):
    """support: n ÷ d as a decimal by sharing place value counters."""
    return _sup([f"Put {n} one counter{'s' if n > 1 else ''} on a place value chart.", f"{n} will not share into {d}: exchange for {n * 10} tenths.",
                 f"Share the counters into {d} equal groups. Exchange any left over for the next place and share again.", f"Each group: {dec}."],
                [f"Bar of {n} whole{'s' if n > 1 else ''} cut into {d} equal parts.", f"Number line 0 to 1: mark {n}/{d} at {dec}."],
                f"“{n}/{d} means {n} shared into {d}. We exchange so we can keep sharing.”",
                [PV4(str(n)), FBR(d, n), {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [float(dec)]}])


def SM(n, d, item):
    """support: n items shared by d with a fraction answer."""
    w, r = divmod(n, d)
    return _sup([f"Take {n} {item} (counters).", f"Deal them into {d} groups: {w} each, {r} left.", f"Cut each of the {r} left into {d} equal parts and share: each gets {r}/{d}.",
                 f"Each gets {w} and {r}/{d}."],
                [f"Bar of {n} in {d} equal parts.", f"Number line: {n}/{d} is between {w} and {w + 1}."], f"“{n} ÷ {d} = {n}/{d}. We share what is left too.”",
                [{"k": "equalgroups", "groups": d, "each": w, "total": n, "remainder": r, "item": item}, {"k": "mixedfrac", "num": n, "den": d, "shape": "circle"}])


def FD(pairs):
    """support: fraction <-> division"""
    return _sup(["Take " + " and ".join(f"{a} paper circle{'s' if a > 1 else ''}" for a, b in pairs) + ".",
                 "Share each set into equal parts: " + "; ".join(f"{a} shared into {b} gives {a}/{b} each" for a, b in pairs) + "."],
                ["Bar model: " + "; ".join(f"{a} bar{'s' if a > 1 else ''} cut into {b} groups" for a, b in pairs) + "."],
                "“The numerator is shared. The denominator is how many share it.”", [FBR(b, a) for a, b in pairs])


_cards("prereq", [
    _sup(["Take 12 counters.", "Share them into 4 groups.", "3 in each."], ["Bar of 12 in 4 parts."], "“Share into 4 equal groups.”", [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}]),
    _sup(["Put 1 one counter on the chart.", "Exchange it for tenth counters: 10."], ["Number line 0 to 1 in tenths: 10 jumps."], "“1 one is the same as 10 tenths.”",
         [PV4("1"), {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1}]),
    _sup(["Shade 3 quarters of a hundred square: 3 blocks of 25.", "75 hundredths: 0.75."], ["Hundred square in 4 blocks, 3 shaded."], "“1 quarter is 25 hundredths.”",
         [{"k": "decimalgrid", "shaded": 75}, FBR(4, 3)]),
])
_cards("ido", [_sup(["Cut 3 paper pizzas into 4 slices each.", "Give each of 4 children 1 slice from each pizza.", "Each child has 3 quarters: 3/4."],
                    ["Bar of 3 wholes cut into 4 equal groups: each group is 3 quarters."], "“3 shared by 4 is 3/4 each.”", [{"k": "mixedfrac", "num": 3, "den": 4, "shape": "circle"}, FBR(4, 3)]),
               SD(1, 2, "0.5"), SD(3, 4, "0.75")])
_cards("wedo", [FD([(2, 3), (4, 7), (3, 5)]),
                SD(4, 5, "0.8"),
                SM(22, 4, "dates"),
                _sup(["Take 3 paper strips. Share them into 5 equal parts.", "Each part is 3/5 of a strip.", "5 strips shared by 3 would give more than 1 each: not 3/5."],
                     ["Bar of 3 wholes cut into 5 groups."], "“3/5 is 3 shared into 5: 3 ÷ 5.”", [FBR(5, 3)])])
_cards("youdo", [FD([(1, 3), (5, 8)]), FD([(2, 9), (7, 10)]), SD(1, 4, "0.25"), SD(3, 8, "0.375"),
                 _sup(["Take 7 paper strips. Share them into 8 equal parts.", "Each gets 7/8."], ["Bar of 7 wholes in 8 groups."], "“7 ÷ 8 is 7 shared by 8: 7/8.”", [FBR(8, 7)]),
                 _sup(["Check each one with counters on a place value chart.", "1 ÷ 2: 10 tenths into 2: 0.5.", "5 ÷ 8: less than 1, so not 1.6.", "2 ÷ 5: 20 tenths into 5: 0.4."],
                      ["Number line 0 to 2: 0.5, 0.4 and 0.625 are all less than 1."], "“A fraction less than 1 gives a decimal less than 1.”",
                      [PV4("5"), {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "marks": [0.4, 0.5, 0.625]}]),
                 SM(12, 5, "cakes"),
                 _sup(["Cut 3 paper pizzas for 4 friends: 3/4 each.", "Cut 4 paper pizzas for 5 friends: 4/5 each.", "Lay one share on the other: 4/5 is bigger."],
                      ["Number line 0 to 1: mark 0.75 and 0.8."], "“Change both to decimals, then compare.”",
                      [{"k": "fractionlines", "dens": [4, 5], "marks": ["3/4", "4/5"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "marks": [0.75, 0.8]}])])
_cards("exit", [SD(1, 8, "0.125"), SM(7, 3, "dates")])

L["warm4_guides"] = [
    _gd(intro="In this box we use a division fact.", steps=["Think: 9 × ? = 63.", "9 × 7 = 63.", "63 ÷ 9 = 7."], point="Division undoes multiplication.",
        ell="Frame: “63 divided by 9 is ___.”", tier2="Multiplication chart: column 9.", watch="Writing 6 or 8.", tools=[{"k": "multchart", "col": 9}],
        support=dict(concrete=["Take 63 counters.", "Make rows of 9.", "Count the rows: 7."], visual=["Array 7 rows of 9."], say="“How many 9s make 63?”",
                     tools=[{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we add fractions with the same denominator.", steps=["The parts are ninths.", "2 ninths + 5 ninths = 7 ninths.", "7/9."],
        point="Same size parts: add how many parts; the size (ninths) stays.", ell="Frame: “2 ninths and 5 ninths is ___ ninths.”",
        tier2="Fraction strip of 9.", watch="Writing 7/18.", tools=[FBR(9, 7)],
        support=dict(concrete=["Take 2 ninth pieces and 5 ninth pieces.", "Put them together.", "Count: 7 ninths."], visual=["Bar of 9: shade 2, then 5 more."],
                     say="“The parts are still ninths.”", tools=[FBR(9, 7), {"k": "fractionlines", "dens": [9], "marks": ["2/9", "7/9"]}])),
    _gd(intro="In this box we find a fraction of an amount.", steps=["12 ÷ 4 = 3: 1 quarter.", "3 quarters: 3 × 3 = 9."], point="Find 1 quarter first, then take 3 of them.",
        ell="Frame: “1 quarter is ___, so 3 quarters is ___.”", tier2="12 counters in 4 groups.", watch="Writing 3 (only 1 quarter).",
        tools=[{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}],
        support=dict(concrete=["Share 12 counters into 4 groups: 3 each.", "Take 3 groups: 9."], visual=["Bar of 12 in 4 parts; shade 3."], say="“4 equal groups. Take 3.”",
                     tools=[{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, FBR(4, 3)])),
    _gd(intro="In this box we divide a 4-digit number by 4.", steps=["Short division.", "14 hundreds ÷ 4 = 3 r 2: exchange 2 hundreds for 20 tens.", "27 tens ÷ 4 = 6 r 3: 36 ones.", "36 ÷ 4 = 9: 369."],
        point="We share each place value and exchange what is left to the next place.", ell="Frame: “___ shared into 4 is ___.”",
        tier2="Place value counters in 4 groups.", watch="Writing 369 r … or 309.", tools=[{"k": "column", "op": "÷", "a": "1,476", "b": 4, "layout": "short"}],
        support=dict(concrete=["Make 1,476 with place value counters.", "Share into 4 groups, starting with the thousands.", "Exchange what is left for the next place."],
                     visual=["Bar of 1,476 in 4 equal parts: 369 each."], say="“Share, exchange, share again.”",
                     tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,476"}, {"k": "column", "op": "÷", "a": "1,476", "b": 4, "layout": "short"}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionbar barmodel numberline mixedfrac pvchart equalgroups (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 9, "area": 63, "answer": 7}],
        [{"k": "fractionbar", "den": 9, "shaded": 7}, {"k": "fractionlines", "dens": [9], "marks": ["2/9", "7/9"]}, {"k": "fractionstrips", "dens": [1, 9], "line": "2/9"}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "barbuilder", "target": {"mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3, "k": "barmodel"}}],
        [{"k": "column", "op": "÷", "a": "1,476", "b": 4, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,476"}, {"k": "base10", "a": 1476, "op": "show"}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "12", "cols": ["T", "O"]}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}, {"k": "base10", "a": 1, "op": "show"}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}, {"k": "pvchart", "digits": "0.75", "cols": ["O", "t", "h"]}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}, {"k": "mixedfrac", "num": 3, "den": 4, "shape": "circle"}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.5]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.75]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3"}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "2/3", "show": "?", "answer": "2/3"}]}, {"k": "pvchart", "digits": "3", "cols": ["O"]}],
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.8]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "4"}],
        [{"k": "barbuilder", "story": "4 children share 22 dates equally. 1. How many dates does each child get? 2. Between which 2 whole numbers is the answer?", "target": {"mode": "share", "total": 22, "groups": 4, "each": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 22, "groups": 4, "each": "?"}, {"k": "fractionbar", "den": 4, "shaded": 22, "bars": 6}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}, {"k": "pvchart", "digits": "5", "cols": ["O"]}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "5/8", "show": "?", "answer": "5/8"}]}, {"k": "fractionstrips", "dens": [1, 3, 8], "shade": {"8": 5, "3": 1}}],
        [{"k": "fractionbar", "den": 9, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "2/9", "show": "?", "answer": "2/9"}]}, {"k": "pvchart", "digits": "2", "cols": ["O"]}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.25]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.375]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3"}],
        [{"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "7/8", "show": "?", "answer": "7/8"}]}, {"k": "pvchart", "digits": "7", "cols": ["O"]}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "marks": [0.4, 0.5, 0.625]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "5"}, {"k": "base10", "a": 5, "op": "show"}],
        [{"k": "fractionbar", "den": 5, "shaded": 12, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": ["12/5"]}, {"k": "mixedfrac", "num": 12, "den": 5, "shape": "circle"}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "marks": [0.75, 0.8]}, {"k": "fractionlines", "dens": [4, 5], "marks": ["3/4", "4/5"]}, {"k": "zoomline", "n": "0.75"}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 8, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.125]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}],
        [{"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": ["7/3"]}, {"k": "mixedfrac", "num": 7, "den": 3, "shape": "circle"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 9}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ({"k": "fractionbar", "den": 9, "shaded": 7}, {"k": "fractionlines", "dens": [9], "marks": ["2/9", "7/9"]}),
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1,476"}, {"k": "column", "op": "÷", "a": "1,476", "b": 4, "layout": "short"}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1}),
        ({"k": "decimalgrid", "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.5]}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.75]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "fractionbar", "den": 3, "shaded": 2}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "4"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.8]}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": "ends", "marks": ["22/4"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 5, "shade": 3}, {"k": "fractionbar", "den": 5, "shaded": 3}),
    ],
    "youdo": [
        ({"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "5/8", "show": "?", "answer": "5/8"}]}),
        ({"k": "pvchart", "digits": "2", "cols": ["O"]}, {"k": "fractionbar", "den": 9, "shaded": 2}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.25]}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.375]}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 7}, {"k": "fractionbar", "den": 8, "shaded": 7}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "5"}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "marks": [0.4, 0.5, 0.625]}),
        ({"k": "sharemat", "total": 10, "groups": 5, "mode": "share"}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": ["12/5"]}),
        ({"k": "fractionlines", "dens": [4, 5], "marks": ["3/4", "4/5"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "marks": [0.75, 0.8]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.125]}),
        ({"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": ["7/3"]}),
    ],
})
