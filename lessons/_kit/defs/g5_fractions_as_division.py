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
        Wm(f'Find the answer.{big("8/9 ÷ 4 = {F}")}', "2/9", "8/9 ÷ 4 = ___", "Fractions", "last week"),
        calc("3/4 of 12 =", "9", "Fractions", "last month"),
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
             work=fr(sf(1, 2) + " = 1 ÷ 2 = {B}"), a="0.5"),
        dict(prompt="Find 3 ÷ 4. Exchange. Then keep dividing.", svg=sdiv("4", "3.00", "0.75", ex={1: "3", 2: "2"}),
             work=fr(sf(3, 4) + " = 3 ÷ 4 = {B}"), a="0.75"),
    ],
    wedo=[
        dict(prompt="Complete.", work=frs(sf(2, 3) + " = {B} ÷ {B}", sf(4, 7) + " = {B} ÷ {B}", "3 ÷ 5 = {F}"),
             a="2 ÷ 3. 4 ÷ 7. 3/5."),
        dict(prompt="Use short division. Find the decimal.", svg=sdiv("5", "4.0", boxes=True), work=fr(sf(4, 5) + " = {B}"),
             a="0.8"),
        dict(wide=True, multistep=True, prompt="4 children share 22 dates equally. 1. How many dates does each child get? 2. Between which 2 whole numbers is the answer?",
             svg=share_items(22, 4), work=frs("Each child gets {B} {F} dates.", "Between {B} and {B}"),
             a="5 2/4 = 5 1/2 dates. Between 5 and 6."),
        dict(prompt="Tiny says: “3/5 = 5 ÷ 3.” Is Tiny right? Explain.", work=yes_no() + lines(1),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), fraction ÷ integer (last week), fraction of an amount (last month), short division (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>12 ÷ 4 = 3.</li><li>1 one = 10 tenths.</li><li>3/4 = 0.75.</li></ul>
<div class="dnm"><b>Gate:</b> if “1 one = 10 tenths” is not secure, exchange real place value counters before any short division.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>divide</b> = share into equal groups</li><li><b>exchange</b> = swap 1 one for 10 tenths</li><li><b>numerator</b> = the top number: the amount we share</li></ul>
<h4>Teacher words</h4><ul><li>“Which number is shared? The top. Into how many parts? The bottom.”</li><li>“Can you share 1 one into 4 equal parts? What do you exchange it for?”</li></ul>
<h4>Routine</h4><p>Say the fraction as a division → set out short division → exchange → add a zero and keep dividing → read the decimal → check: less than 1?</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 pizzas between 4: each child gets 3 slices of 1/4: 3/4. So 3 ÷ 4 = 3/4.</li><li>1 ÷ 2: exchange 1 one for 10 tenths, share: 0.5.</li><li>3 ÷ 4: exchange, then add a zero: 0.75.</li></ol>
<h4>Watch for</h4><ul><li><b>3 ÷ 4 = 0.7 r 2:</b> “Add a zero and keep exchanging.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the fraction. B says the stem “The fraction ___ is ___ ÷ ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>22 dates:</b> “2 dates are left. Share them too: each child gets 2/4 more.”</li><li><b>Tiny's 5 ÷ 3:</b> “Is 3/5 more or less than 1? Is 5 ÷ 3?”</li></ul>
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
        say="“Add a zero. Keep dividing.”", student="“3/4 = 3 ÷ 4 = 0.75.”", ell="Frame: “I exchange ___ for ___.”",
        tier2="Place value counters on a chart; share into 4 groups.", watch="Writing 0.7 r 2. Response: “Add a zero placeholder and exchange the 2 tenths.”",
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
    _gd(intro="In this problem we check Tiny's division.", point="3/5 = 3 ÷ 5 (less than 1). 5 ÷ 3 is more than 1.", say="“Is 3/5 more or less than 1? Is 5 ÷ 3?”",
        student="“Tiny is not right because the numerator is divided by the denominator.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Share 3 paper pizzas between 5 students.", watch="Agreeing with Tiny. Response: “The top is the amount shared.”", tools=[FB(5, 3)]),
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
        tell="“Keep adding zeros until nothing is left.”", ell="Frame: “3/8 = 3 ÷ 8 = ___.”", tier2="Multiplication chart for the 8s column.",
        watch="Writing 2.6 (8 ÷ 3). Response: “3/8 is less than 1. Is your answer less than 1?”", tools=[PV("3")]),
    _gd(intro="In this problem we choose the fraction for 7 ÷ 8.", point="★★ 7 ÷ 8 = 7/8 (top ÷ bottom). 8/7 is 8 ÷ 7.",
        steps="1. Write 7 ÷ 8 as a fraction. 2. Find it in the choices. 3. Circle it.", tell="“The first number is the numerator.”",
        ell="Read each choice aloud.", tier2="Cover the decimal choices first.", watch="Circling 8/7. Response: “Is 7 ÷ 8 less than 1?”",
        tools=[FB(8, 7)]),
    _gd(intro="In this problem we check if each statement is true.", point="★★ 1/2 = 0.5. 5/8 is less than 1, so not 1.6 (5 ÷ 8 = 0.625). 2/5 = 0.4.",
        steps="1. Write the fraction as a division. 2. Is the answer less than 1? 3. Divide to check. 4. Circle True or False.",
        tell="“A proper fraction is less than 1.”", ell="Teach True = right, False = not right.", tier2="Known-facts card: 1/2, 1/4, 1/5.",
        watch="Calling 5/8 = 1.6 true. Response: “1.6 is 8 ÷ 5. Which way round?”", tools=[PV("5")]),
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
        ell="Read it aloud.", tier2="Allow place value counters.", watch="Writing 8 ÷ 1 = 8. Note it; reteach top ÷ bottom."),
    _gd(intro="In this problem we share 7 dates between 3.", point="7 ÷ 3 = 2 with 1 left; 1/3 each: 2 1/3 dates.", reveals="Shares with a mixed number answer.",
        ell="Read it aloud. Show a date.", tier2="Allow counters.", watch="Writing 2 r 1. Note it; reteach sharing what is left."),
]): p["guide"] = g
big_boxes(L)
finish(L)
