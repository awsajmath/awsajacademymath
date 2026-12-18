"""G5 · Compare and order any integers.
Sources: WRM Y6 Autumn Block 1 (Place value) Step 6 teaching slides, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Compare integers to 10,000,000 by place value: line the digits up in a chart (ones under ones), look
at the greatest column first and move right while the digits are equal; a number with more digits is greater
(132,812 &gt; 73,421 even though 7 &gt; 1). Record with &lt;, &gt; or =; order ascending and descending.
CCSS test type practised (G4 NBT test Q4: write &gt;, &lt; or = for 5- to 7-digit numbers) in You Do and Exit. Also: multiple
choice, circle all that apply, True / False with Explain, missing digit. Pictures are our own place value charts with the
deciding column in yellow. Year build yb77."""
from lessons import SBOX
from defs._yb77 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvchart, wb, slots, order_pic, COLS6, COLS7)

PV = lambda d, cols=COLS7: {"k": "pvchart", "cols": list(cols), "digits": str(d)}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
CMP = lambda a, b: big(f"{a} {SBOX} {b}")
O4 = "{B}, {B}, {B}, {B}"

WARM4 = [
    calc("7 × 9 =", "63", "Times tables", "fluency"),
    Wm(wq("Convert to centimeters.", None, "3 m = {B} cm"), "300", "3 m = ___ cm", "Measurement", "last week"),
    calc("8,113 + 3,926 =", "12,039", "Addition", "last month"),
    Wm(wq("How many right angles does a rectangle have?", None, "{B}"), "4", "How many right angles does a rectangle have?", "Geometry", "last term"),
]

L = dict(
    id="G5_Compare_and_order_any_integers", warm_h=30, check_h=46,
    tools=["pvchart", "numberline", "numcards"],
    grade="Grade 5",
    title="Compare and order any integers",
    ican="I can compare and order whole numbers to 10,000,000.",
    ccss="5.NBT.A.1, 4.NBT.A.2",
    wrm="WRM Year 6 · Autumn Block 1 · Step 6",
    prereq=[
        dict(q=CMP("45,312", "45,321") + fr("Write &lt;, &gt; or =."), a="&lt;", slide="45,312 ___ 45,321"),
        dict(q=wq("Circle the greatest.", None) + choices(["96,211", "96,121", "92,611"]), a="96,211", slide="Greatest: 96,211, 96,121 or 92,611?"),
        dict(q=wq("Circle the column of the 7.", None) + choices(["M", "HTh", "TTh"]) + fr("7,021,340"), a="M", slide="In 7,021,340, which column is the 7 in?"),
    ],
    intro=dict(
        vocab=[("greater than", "worth more: &gt;"), ("less than", "worth less: &lt;"), ("descending", "greatest to smallest")],
        svg=pvchart([132812, 73421], cols=COLS6, hot="HTh"),
        rule="Line up the ones. 132,812 has 1 hundred thousand; 73,421 has none. So 132,812 &gt; 73,421, even though 7 &gt; 1.",
        stem="The first place value column I need to look at is ___. ___ is greater than ___.",
    ),
    ido=[
        dict(wide=True, prompt="Laith says: “73,421 &gt; 132,812 because 7 &gt; 1.” Compare. Write &lt;, &gt; or =.", svg=pvchart([73421, 132812], cols=COLS6, hot="HTh"),
             work=CMP("73,421", "132,812"), a="&lt;", notes="Line up the ones. 73,421 has 0 hundred thousands. Laith is wrong: more digits, greater."),
        dict(wide=True, prompt="Compare. Write &lt;, &gt; or =.", svg=pvchart([247612, 247162], cols=COLS6, hot="H"), work=CMP("247,612", "247,162"), a="&gt;",
             notes="HTh, TTh, Th the same. Hundreds 6 and 1: 247,612 is greater."),
        dict(wide=True, prompt="Order from greatest to smallest. Write the letters.", svg=order_pic(["1,287,394", "987,654", "1,345,000", "1,287,943"]), work="",
             a="C, D, A, B (1,345,000, 1,287,943, 1,287,394, 987,654)", notes="987,654 has 6 digits: smallest. The 7-digit numbers: HTh 3, 2, 2; then tens 4 and 9."),
    ],
    wedo=[
        dict(wide=True, prompt="Compare. Write &lt;, &gt; or =.", work=CMP("3,218,000", "399,875"), a="&gt;",
             notes="3,218,000 has 7 digits; 399,875 has 6. More digits: greater."),
        dict(wide=True, prompt="Write a digit to make it true.", work=big(f"127,345 &gt; 12{SBOX},345"), a="0 to 6 (not 7, 8 or 9)",
             notes="HTh and TTh the same. The thousands decide: 7 must be greater, so 0 to 6."),
        dict(wide=True, prompt="Order the mountains from tallest to shortest. Write the letters.", svg=order_pic(["8,849 m", "6,190 m", "8,611 m", "5,895 m"]), work="", a="A, C, B, D (8,849 m, 8,611 m, 6,190 m, 5,895 m)",
             notes="All 4 digits. Thousands: 8, 6, 8, 5. A and C: hundreds 8 and 6."),
        dict(wide=True, prompt="“9,999,999 &lt; 10,000,000.” Circle True or False. Explain.", work=TF, a="True. 9,999,999 has 7 digits; 10,000,000 has 8.",
             notes="10,000,000 is 1 more than 9,999,999."),
    ],
    youdo=[
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=CMP("726,189", "725,189"), a="&gt;"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=CMP("96,121", "96,211"), a="&lt;"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=CMP("4,597,093", "4,597,093"), a="="),
        dict(stars=2, wide=True, prompt="Order from smallest to greatest. Write the letters.", svg=order_pic(["6,503,102", "651,300", "6,550,021", "690,210"]), work="",
             a="B, D, A, C (651,300, 690,210, 6,503,102, 6,550,021)"),
        dict(stars=2, prompt="Circle all the numbers greater than 2,500,000.", work=choices(["2,050,000", "2,500,001", "999,999", "3,000,000"]),
             a="2,500,001 and 3,000,000"),
        dict(stars=2, prompt="Which is the smallest? Circle it.", work=mc(["1,010,101", "1,001,110", "1,100,011"]), a="b) 1,001,110"),
        dict(stars=3, wide=True, prompt="Mona writes 45,000 · 405,000 · 450,000 · 4,500,000. Mona says: “It is descending.” Circle True or False. Explain.", work=TF,
             a="False. It is ascending: smallest to greatest."),
        dict(stars=3, prompt="Write a digit to make it true. Find all the digits.", work=big(f"5,{SBOX}48,000 &gt; 5,648,000"), a="7, 8 or 9"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=CMP("3,218,000", "3,281,000"), a="&lt;"),
        dict(wide=True, prompt="Order from smallest to greatest. Write the letters.", svg=order_pic(["6,503,102", "651,300", "6,550,021", "690,210"]), work="",
             a="B, D, A, C (651,300, 690,210, 6,503,102, 6,550,021)"),
    ],
)
# exit 2 must not repeat You Do 4: different numbers
L["exit"][1] = dict(wide=True, prompt="Order from smallest to greatest. Write the letters.", svg=order_pic(["3,402,110", "342,110", "3,420,011", "432,110"]), work="",
                    a="B, D, A, C (342,110, 432,110, 3,402,110, 3,420,011)")
L["student_intro"] = "In this lesson we will compare and order whole numbers to 10,000,000. We line up the columns first."
finish_warm(L, WARM4, "A multiplication chart for box 1; a meter stick for box 2; the column method for box 3; a paper rectangle and a square corner for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 6 · Compare and order any integers"
L["guide_url"] = ""
L["guide"] = guide(
    one="We compare integers by place value: align the digits and look at the greatest place first: “The first place value column I need to look at is ___; ___ is greater than ___.”",
    dnm="a bigger first digit does not mean a bigger number: 73,421 &lt; 132,812. Line up the ones, then compare from the greatest column; move right while equal.",
    model="A place value chart (M to O) with the digits aligned by the ones and the deciding column shaded.",
    avoid="Comparing before aligning; judging by the leading digit alone; mixing up ascending and descending.",
    strands=["times tables (fluency)", "measurement (last week)", "addition (last month)", "geometry (last term)"],
    checks=["45,312 &lt; 45,321.", "96,211 is greatest.", "The 7 in 7,021,340 is in the millions."],
    gate="if “compare the greatest place first” is not secure, compare 5- and 6-digit numbers with the same number of digits first.",
    vocab=[("greater than", "worth more: &gt;"), ("less than", "worth less: &lt;"), ("descending", "greatest to smallest")],
    words=["“Which place value column do we look at first?”", "“If that column is equal, what do we do next?”", "“Which has more digits? So which is greater?”",
           "“Which way does the open side of &lt; face?”"],
    routine="Place in the chart, ring the greatest column, move right while equal, write &lt; &gt; =, say why.",
    route=["Laith's trap: 73,421 vs 132,812.", "Same length: 247,612 vs 247,162.", "Order 7-digit numbers descending.", "We Do 1, partly worked: 4,682,150 and 4,627,903 compared to the ten thousands; students write the sign.",
           "Different lengths: 3,218,000 vs 399,875.", "Missing digits.", "Real data: mountain heights."],
    ido_watch=["<b>Agrees with Laith (7 &gt; 1):</b> “How many digits does each have? Line up the ones.”", "<b>Stops at the first equal column:</b> “Same? Move one column right.”"],
    talk="Partner A rings the first column that is different. Partner B says: “___ is greater than ___ because ___.” Swap.",
    wedo_watch=["<b>Writes 7 for the missing digit:</b> “Is 127,345 &gt; 127,345?”", "<b>Says False for 9,999,999 &lt; 10,000,000:</b> “Count the digits.”"],
    stuck="Forced choice: “Which has more digits?” before “Which is greater?” Use number cards in a chart.",
    indep="Check every child's first ★ problem within 2 minutes. Charts on tables. Say the stem before writing the symbol.",
    skip="Protect: align, compare from the greatest place, write &lt; &gt; =. Leave Mona's list and missing digits (★★★) until secure.",
    exits=["3,218,000 &lt; 3,281,000: compares to the hundred thousands.", "Orders 6- and 7-digit numbers by the greatest place."],
    show="Show “9,999,999 &lt; ten million.” “True or false? How do you know?” (True.)",
    stems="“The first place value column I need to look at is ___.” “___ is greater than / less than ___.” “They are equal here, so I look at the next column.”",
    support="Place value charts to M, number cards, number lines.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: greater than, less than and descending.",
                      point="A digit's value depends on its column, so we compare columns, not digits. 132,812 has a hundred thousand and 73,421 has none, so 132,812 is greater even though 7 &gt; 1.",
                      ell="Show &gt; with hands: the open side faces the greater number. Students echo “greater than”, “less than”.",
                      student="“The first column I look at is the hundred thousands. 132,812 is greater than 73,421.” Choral, partner, alone.",
                      tier2="Write both numbers in a chart; put a 0 in each empty column on the left.",
                      watch="Children who compare first digits. Response: “Line up the ones first.”")

attach(L, {
    "prereq": [
        N("In this problem we compare 2 numbers.", "TTh, Th, H the same; tens 1 &lt; 2.", ["Line up.", "Find the first different column.", "Write &lt;."], "Frame: “45,312 is less than 45,321.”",
          "Chart.", "Comparing the ones. Response: “Start at the left.”", tools=[PV(45312)]),
        N("In this problem we find the greatest.", "Th: 6, 6, 2. H: 2 and 1: 96,211.", ["Compare each column.", "Circle 96,211."], "Frame: “96,211 is the greatest.”", "Chart.",
          "Circling 92,611. Response: “Which column is different first?”", tools=[PV(96211)]),
        N("In this problem we name a column.", "7 digits: the first is the millions.", ["Count the digits: 7.", "Circle M."], "Frame: “The 7 is in the millions column.”", "Chart to M.",
          "Circling HTh. Response: “Count the columns.”", tools=[PV(7021340)], stuck="Gate: compare same-length numbers first if this is not secure."),
    ],
    "ido": [
        N("In this problem we check Laith.", "Line up the ones: 73,421 has no hundred thousands; 132,812 has 1. So 73,421 &lt; 132,812.",
          ["Line up the ones.", "Greatest column: HTh.", "0 and 1.", "Write &lt;."], "Frame: “The first place value column I need to look at is the hundred thousands.”",
          "Write a 0 in the empty HTh box.", "Agreeing with Laith. Response: “How many digits does each have?”", say="“Which place value column do we look at first?”", tools=[PV(132812)]),
        N("In this problem the hundreds decide.", "Equal columns cannot decide, so we move right until the hundreds: 6 &gt; 1.", ["HTh, TTh, Th: same.", "H: 6 and 1.", "Write &gt;."],
          "Frame: “They are equal here, so I look at the next column.”", "Ring each equal column.", "Comparing the tens. Response: “The hundreds came first.”", tools=[PV(247612)]),
        N("In this problem we order descending.", "987,654 has 6 digits: smallest. Then compare the 7-digit numbers column by column.",
          ["Smallest: 987,654.", "HTh: 3 is greatest: 1,345,000.", "1,287,943 and 1,287,394: hundreds 9 and 3.", "Write greatest first."],
          "Frame: “Descending means greatest first.”", "Number cards in a chart.", "Writing smallest first. Response: “Descending: greatest first.”", tools=[PV(1287943)]),
    ],
    "wedo": [
        N("In this problem the numbers have different lengths.", "7 digits against 6: 3,218,000 is greater.", ["Count the digits.", "Write &gt;."], "Frame: “3,218,000 has more digits.”",
          "Chart.", "Writing &lt; (3 &lt; 3, 2 &lt; 9). Response: “Line up the ones.”", tools=[PV(3218000)]),
        N("In this problem we find missing digits.", "The thousands decide: 7 must be greater than the missing digit, so 0 to 6.", ["HTh, TTh same.", "Th: 7 &gt; ?", "Digits 0 to 6."],
          "Frame: “The digit must be less than 7.”", "Try digits on a chart.", "Writing 7. Response: “Is it true if they are equal?”", tools=[PV(127345, COLS6)]),
        N("In this problem we order heights.", "Thousands first: 8, 8, 6, 5. Then A and C by hundreds: 8 &gt; 6.", ["Thousands: A and C have 8.", "Hundreds: A 8, C 6.", "A, C, B, D."],
          "Frame: “A is the tallest.”", "Chart.", "Ordering shortest first. Response: “Tallest to shortest: greatest first.”", tools=[PV(8849, ("Th", "H", "T", "O"))]),
        N("In this problem we check a statement.", "9,999,999 + 1 = 10,000,000: 8 digits, so it is greater. True.", ["Count digits: 7 and 8.", "Circle True."], "Frame: “It is true because ___.”",
          "Chart to TM.", "Circling False (9 &gt; 1). Response: “Count the digits.”", tools=[NL(9999990, 10000000, 1)]),
    ],
    "youdo": [
        N("In this problem we compare 6-digit numbers. This is an assessment question.", "Thousands 6 &gt; 5.", ["Line up.", "Th: 6 and 5.", "Write &gt;."], "Frame: “726,189 is greater.”", "Chart.",
          "Writing =. Response: “Check every column.”", tell="“Check each column from the left.”", tools=[PV(726189, COLS6)]),
        N("In this problem we compare 5-digit numbers. This is an assessment question.", "Hundreds 1 &lt; 2.", ["TTh, Th same.", "H: 1 and 2.", "Write &lt;."], "Frame: “96,121 is less.”", "Chart.",
          "Writing &gt;. Response: “Open side to the greater number.”", tell="“Move right while equal.”", tools=[PV(96121, COLS6)]),
        N("In this problem the numbers are the same.", "Every column is equal: =.", ["Check every column.", "Write =."], "Frame: “The numbers are equal.”", "Chart.",
          "Writing &gt;. Response: “Is any column different?”", tell="“Equal numbers get =.”", tools=[PV(4597093)]),
        N("In this problem we order 4 numbers.", "★★ 6-digit first: 651,300, 690,210. Then 6,503,102, 6,550,021.", ["Count digits.", "Order the 6-digit numbers.", "Order the 7-digit numbers."],
          "Frame: “___ is the smallest because ___.”", "Number cards in a chart.", "Ordering by first digit. Response: “Count the digits first.”",
          tell="“Cross off each number as you use it.”", tools=[PV(6503102)]),
        N("In this problem we circle all that apply.", "★★ 2,500,001 and 3,000,000 are greater. 2,050,000 is less (HTh 0 &lt; 5).", ["Compare each with 2,500,000.", "Circle 2 numbers."],
          "Frame: “2,500,001 is greater by 1.”", "Number line 2,000,000 to 3,000,000.", "Circling 2,050,000. Response: “Compare the hundred thousands.”",
          tell="“There may be more than 1.”", tools=[NL(2000000, 3000000, 100000)]),
        N("In this problem we find the smallest.", "★★ M same; HTh: 0, 0, 1; TTh: 1 and 0: 1,001,110.", ["HTh: 0, 0, 1.", "TTh: 1 and 0.", "Circle b)."], "Frame: “b) is smallest because ___.”",
          "Chart.", "Circling a). Response: “Which column is different next?”", tell="“Compare column by column.”", tools=[PV(1001110)]),
        N("In this problem we check Mona.", "★★★ Mona's numbers go from smallest to greatest: ascending, not descending.", ["Check each pair.", "They get greater.", "Circle False."],
          "Frame: “It is ascending because ___.”", "Staircase gesture.", "Circling True. Response: “Which comes first: the smallest or greatest?”", tell="“Ascending goes up.”",
          reveals="Knows ascending and descending. Skip if overloaded.", tools=[PV(4500000)]),
        N("In this problem we find all the digits.", "★★★ The hundred thousands decide: ? must be greater than 6: 7, 8, 9.", ["M same: 5.", "HTh: ? &gt; 6.", "Write 7, 8, 9."],
          "Frame: “The digit must be greater than 6.”", "Try digits.", "Including 6. Response: “Equal is not greater.”", tell="“Find every digit that works.”",
          reveals="Reasons with place value. Skip if overloaded.", tools=[PV(5748000)]),
    ],
    "exit": [
        N("In this problem we compare 7-digit numbers.", "M, HTh same; TTh 1 &lt; 8.", ["Line up.", "Write &lt;."], "Read the question aloud.", "Read aloud; no prompting.", "Writing &gt;. Note it.",
          reveals="Compares by the greatest different place."),
        N("In this problem we order 4 numbers.", "342,110, 432,110, 3,402,110, 3,420,011.", ["Count digits.", "Compare."], "Read the question aloud.", "Read aloud.",
          "Ordering by first digit. Note it.", reveals="Orders by highest place first."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def CS(a, b, col, say, cols=COLS7, nl=None):
    """compare 2 numbers: number cards in a place value chart, then a number line."""
    t = [PV(a.replace(",", ""), cols), PV(b.replace(",", ""), cols)]
    if nl: t.append(nl)
    return _S([f"Put {a} in a place value chart with number cards, ones under ones.", f"Put {b} in the row under it.",
               f"Start at the left. Move right while the cards match. Ring the {col} column."],
              [f"Draw both numbers in a chart. Shade the {col} column.", "Or mark both on a number line: the one further right is greater."], say, t)


def OS(nums, order, say):
    """order 4 numbers: cards in a chart, sort by digits then by the greatest column."""
    return _S(["Write each number on a card. Put the cards in a place value chart, ones under ones.", "Sort by how many digits first.",
               "Then compare the greatest column; move right while equal.", order],
              ["Draw a chart with the 4 numbers lined up.", "Ring the first column that is different in each pair."], say,
              [PV(n.replace(",", "").replace(" m", ""), COLS7 if len(n.replace(",", "")) > 6 else COLS6) for n in nums[:2]])


_add_support(L, {
    "prereq": [
        CS("45,312", "45,321", "tens", "“Same, same, same. The tens are different: 1 ten is less than 2 tens.”", COLS6),
        _S(["Put 96,211, 96,121 and 92,611 in a chart with number cards.", "Thousands: 6, 6, 2. Cross out 92,611.", "Hundreds: 2 and 1. 96,211 is greatest."],
           ["Draw the 3 numbers in a chart. Ring the thousands, then the hundreds."], "“Compare from the left, one column at a time.”", [PV(96211, COLS6), PV(96121, COLS6)]),
        _S(["Put 7,021,340 in a place value chart with counters.", "Point to each column from the right: O, T, H, Th, TTh, HTh, M.", "The 7 is in M."],
           ["Draw the chart. Write each digit under its column."], "“7 digits: the first digit is in the millions.”", [PV(7021340)]),
    ],
    "ido": [
        CS("73,421", "132,812", "hundred thousands", "“73,421 has no hundred thousands. 132,812 has 1. More digits, greater.”", COLS6, NL(0, 200000, 10000)),
        CS("247,612", "247,162", "hundreds", "“Equal columns do not decide. Move right until they are different.”", COLS6),
        OS(["1,287,394", "987,654", "1,345,000", "1,287,943"], "Greatest first: C, D, A, B.", "“Descending: greatest first.”"),
    ],
    "wedo": [
        CS("3,218,000", "399,875", "millions", "“7 digits against 6 digits: the 7-digit number is greater.”", nl=NL(0, 4000000, 500000)),
        _S(["Build 127,345 with number cards in a chart.", "Under it, build 12?,345 and try digit cards 9, 8, 7 ... in the thousands.", "Keep the digits that make it smaller: 0 to 6."],
           ["Draw both numbers in a chart. Ring the thousands.", "List the digits less than 7."], "“For &gt; to be true, the missing digit must be less than 7.”", [PV(127345, COLS6), PV(126345, COLS6)]),
        OS(["8,849 m", "6,190 m", "8,611 m", "5,895 m"], "Tallest first: A, C, B, D.", "“Thousands first. A and C both have 8; the hundreds decide.”"),
        _S(["Show 9,999,999 on a place value chart.", "Add 1 counter to the ones and exchange all the way: 10,000,000.", "It has 1 more digit."],
           ["Number line 9,999,990 to 10,000,000.", "10,000,000 is 1 jump to the right."], "“10,000,000 is 1 more than 9,999,999.”", [PV(9999999), NL(9999990, 10000000, 1)]),
    ],
    "youdo": [
        CS("726,189", "725,189", "thousands", "“6 thousands is more than 5 thousands.”", COLS6),
        CS("96,121", "96,211", "hundreds", "“1 hundred is less than 2 hundreds.”", COLS6),
        CS("4,597,093", "4,597,093", "every", "“Every column is the same, so the numbers are equal.”"),
        OS(["6,503,102", "651,300", "6,550,021", "690,210"], "Smallest first: B, D, A, C.", "“Ascending: smallest first. Count the digits first.”"),
        _S(["Mark 2,500,000 on a number line from 2,000,000 to 3,000,000.", "Put each card on the line.", "Circle the cards to the right of 2,500,000."],
           ["Number line 2,000,000 to 3,000,000 in hundred thousands.", "999,999 is off the line to the left."], "“Greater numbers are to the right.”",
           [NL(2000000, 3000000, 100000), PV(2050000)]),
        _S(["Put the 3 numbers in a chart with number cards.", "M: all 1. HTh: 0, 0, 1: cross out c).", "TTh: 1 and 0: b) is smallest."],
           ["Draw the chart. Ring the first different column for each pair."], "“Compare from the left, one column at a time.”", [PV(1010101), PV(1001110)]),
        _S(["Write Mona's 4 numbers on cards.", "Make a staircase: each card one step higher.", "The steps go up: ascending."],
           ["Draw a bar for each number: the bars get taller.", "Ascending goes up; descending goes down."], "“Mona's list goes from smallest to greatest: ascending.”",
           [PV(45000, COLS7), PV(4500000)]),
        _S(["Build 5,648,000 with cards.", "Under it, build 5,?48,000. Try digit cards in the hundred thousands.", "Keep 7, 8, 9: they make it greater."],
           ["Draw both numbers in a chart. Ring the hundred thousands.", "List the digits greater than 6."], "“Equal is not greater, so 6 does not work.”", [PV(5648000), PV(5748000)]),
    ],
    "exit": [
        CS("3,218,000", "3,281,000", "ten thousands", "“1 ten thousand is less than 8 ten thousands.”"),
        OS(["3,402,110", "342,110", "3,420,011", "432,110"], "Smallest first: B, D, A, C.", "“Count the digits, then compare from the left.”"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 9.", steps=["Think 7 × 10 = 70.", "Take away one 7: 63.", "Write 63."],
        point="7 groups of 9 is 7 groups of 10 with 7 taken away.", ell="Frame: “7 times 9 is ___.”", tier2="Multiplication chart: column 9, down to row 7.",
        watch="Writing 56 or 72. Response: “7 tens is 70. Take away 7.”", tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9}],
        support=_S(["Make 7 rows of 9 counters.", "Add 1 counter to each row: 7 rows of 10 = 70. Take the 7 off: 63."], ["Draw a 7 by 9 array."],
                   "“7 × 9 = 7 × 10 − 7.”", [{"k": "array", "rows": 7, "cols": 9}])),
    _gd(intro="In this box we convert meters to centimeters.", steps=["1 m = 100 cm.", "3 m = 3 × 100 cm.", "Write 300."],
        point="Each meter is 100 centimeters, so 3 meters is 3 groups of 100.", ell="Frame: “3 meters is ___ centimeters.”", tier2="Conversion table: 1, 2, 3 m.",
        watch="Writing 30 or 3,000. Response: “1 meter is 100 centimeters.”", tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
        support=_S(["Lay 3 meter sticks end to end.", "Count the centimeters in 100s: 100, 200, 300."], ["Draw 3 bars of 100 cm. Count in 100s."], "“3 meters is 3 hundred centimeters.”",
                   [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 100, "total": "?", "unit": "cm", "answer": 300}])),
    _gd(intro="In this box we add 8,113 + 3,926.", steps=["Ones: 3 + 6 = 9.", "Tens: 1 + 2 = 3.", "Hundreds: 1 + 9 = 10: exchange 10 hundreds for 1 thousand.", "Thousands: 8 + 3 + 1 = 12. Write 12,039."],
        point="10 hundreds make 1 thousand, and 10 thousands make 1 ten thousand.", ell="Frame: “8,113 plus 3,926 is ___.”", tier2="Place value counters on a chart.",
        watch="Writing 11,039 (lost exchange). Response: “10 hundreds: exchange for 1 thousand.”",
        tools=[{"k": "column", "op": "+", "a": "8,113", "b": "3,926"}, PV(8113, ("TTh", "Th", "H", "T", "O"))],
        support=_S(["Show both numbers with place value counters.", "Join each place, ones first.", "10 hundreds: exchange for 1 thousand."], ["Column method on squared paper."],
                   "“We exchange 10 for 1 in the next place.”", [PV(8113, ("TTh", "Th", "H", "T", "O")), {"k": "column", "op": "+", "a": "8,113", "b": "3,926"}])),
    _gd(intro="In this box we count the right angles in a rectangle.", steps=["Find each corner.", "Check it with a square corner.", "Count: 4."],
        point="A rectangle has 4 square corners: every angle is a right angle.", ell="Frame: “A rectangle has ___ right angles.”", tier2="Use a paper square corner to test each angle.",
        watch="Writing 2. Response: “Check every corner.”", tools=[{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}],
        support=_S(["Give a paper rectangle and a folded square corner.", "Test each corner: it fits.", "Count 4."], ["Draw a rectangle. Mark each square corner."],
                   "“Every corner of a rectangle is a right angle.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, {"k": "angle", "deg": 90}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart numberline arrowcards (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 100, "total": "?", "unit": "cm", "answer": 300}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200], [3, 300]]}],
        [{"k": "column", "op": "+", "a": "8,113", "b": "3,926"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "8113"}, {"k": "base10", "a": 8113, "b": 3926, "op": "+"}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, {"k": "angle", "deg": 90}, {"k": "geoboard", "size": 6, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "angles"]}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "45312"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [45312]}, {"k": "arrowcards", "n": "45312"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "96211"}, {"k": "numberline", "from": 90000, "to": 100000, "step": 1000, "labels": "ends", "marks": [96211]}, {"k": "arrowcards", "n": "96211"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "7021340"}, {"k": "numberline", "from": 7000000, "to": 8000000, "step": 100000, "labels": "ends", "marks": [7021340]}, {"k": "arrowcards", "n": "7021340"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "132812"}, {"k": "numberline", "from": 0, "to": 200000, "step": 10000, "labels": "all"}, {"k": "arrowcards", "n": "132812"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "247612"}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [247612]}, {"k": "arrowcards", "n": "247612"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1287943"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1287943]}, {"k": "arrowcards", "n": "1287943"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3218000"}, {"k": "numberline", "from": 0, "to": 4000000, "step": 500000, "labels": "all"}, {"k": "arrowcards", "n": "3218000"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "127345"}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [127345]}, {"k": "arrowcards", "n": "127345"}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "8849"}, {"k": "numberline", "from": 8000, "to": 9000, "step": 100, "labels": "ends", "marks": [8849]}, {"k": "arrowcards", "n": "8849"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "9999999"}, {"k": "numberline", "from": 9999990, "to": 10000000, "step": 1, "labels": "all"}, {"k": "arrowcards", "n": "9999999"}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "726189"}, {"k": "numberline", "from": 700000, "to": 800000, "step": 10000, "labels": "ends", "marks": [726189]}, {"k": "arrowcards", "n": "726189"}],
        [{"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "96121"}, {"k": "numberline", "from": 90000, "to": 100000, "step": 1000, "labels": "ends", "marks": [96121]}, {"k": "arrowcards", "n": "96121"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "4597093"}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4597093]}, {"k": "arrowcards", "n": "4597093"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "6503102"}, {"k": "numberline", "from": 6000000, "to": 7000000, "step": 100000, "labels": "ends", "marks": [6503102]}, {"k": "arrowcards", "n": "6503102"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "2050000"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "all"}, {"k": "arrowcards", "n": "2050000"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1001110"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1001110]}, {"k": "arrowcards", "n": "1001110"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "4500000"}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4500000]}, {"k": "arrowcards", "n": "4500000"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "5748000"}, {"k": "numberline", "from": 5000000, "to": 6000000, "step": 100000, "labels": "ends", "marks": [5748000]}, {"k": "arrowcards", "n": "5748000"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3218000"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3218000]}, {"k": "arrowcards", "n": "3218000"}],
        [{"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3402110"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3402110]}, {"k": "arrowcards", "n": "3402110"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 9}, {"k": "array", "rows": 7, "cols": 9}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 100, "total": "?", "unit": "cm", "answer": 300}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "8113"}, {"k": "column", "op": "+", "a": "8,113", "b": "3,926"}),
        ({"k": "protractor", "deg": 90}, {"k": "angle", "deg": 90}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "45312"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [45312]}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "96211"}, {"k": "numberline", "from": 90000, "to": 100000, "step": 1000, "labels": "ends", "marks": [96211]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "7021340"}, {"k": "numberline", "from": 7000000, "to": 8000000, "step": 100000, "labels": "ends", "marks": [7021340]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "73421"}, {"k": "numberline", "from": 0, "to": 200000, "step": 10000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "247612"}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [247612]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1287394"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1287943]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3218000"}, {"k": "numberline", "from": 0, "to": 4000000, "step": 500000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "127345"}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [127345]}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "8849"}, {"k": "numberline", "from": 8000, "to": 9000, "step": 100, "labels": "ends", "marks": [8849]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "9999999"}, {"k": "numberline", "from": 9999990, "to": 10000000, "step": 1, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "726189"}, {"k": "numberline", "from": 700000, "to": 800000, "step": 10000, "labels": "ends", "marks": [726189]}),
        ({"k": "pvchart", "cols": ["HTh", "TTh", "Th", "H", "T", "O"], "digits": "96121"}, {"k": "numberline", "from": 90000, "to": 100000, "step": 1000, "labels": "ends", "marks": [96121]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "4597093"}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4597093]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "6503102"}, {"k": "numberline", "from": 6000000, "to": 7000000, "step": 100000, "labels": "ends", "marks": [6503102]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "2050000"}, {"k": "numberline", "from": 2000000, "to": 3000000, "step": 100000, "labels": "all"}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "1010101"}, {"k": "numberline", "from": 1000000, "to": 2000000, "step": 100000, "labels": "ends", "marks": [1001110]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "45000"}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4500000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "5648000"}, {"k": "numberline", "from": 5000000, "to": 6000000, "step": 100000, "labels": "ends", "marks": [5748000]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3218000"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3218000]}),
        ({"k": "pvchart", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"], "digits": "3402110"}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": "ends", "marks": [3402110]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do type): the columns are compared to the ten thousands; students write the sign
add_problem(L, "wedo", dict(wide=True, prompt="Compare. Write &lt;, &gt; or =.", svg=pvchart([4682150, 4627903], cols=COLS7, hot="TTh"),
                            work=fr("M and HTh: the same. TTh: 8 and 2. 8 is more.") + CMP("4,682,150", "4,627,903"),
                            a="&gt;", notes="Partly worked: the columns are compared up to the ten thousands. Students write the sign."),
            dict(intro="In this problem we finish the last step.", point="The millions and hundred thousands are the same. 8 ten thousands is more than 2, so 4,682,150 &gt; 4,627,903.",
                 steps=["Read the line: the millions (M) and hundred thousands (HTh) are the same.", "Then the ten thousands (TTh): 8 and 2. 8 is more.", "Students write &gt;."],
                 say="“The same, the same. Then 8 and 2. Which number is greater? Write the sign.”", student="“4,682,150 is greater than 4,627,903.”",
                 ell="Frame: “___ is greater than ___.” Show &gt; with hands: the open side faces the greater number.", tier2="Put both numbers in a chart with number cards. Ring the ten thousands.",
                 watch="Writing &lt; (looks at the hundreds: 1 and 9). Response: “Which column is different first? 8 or 2?”",
                 stuck="Reteach the prerequisite: compare 6-digit numbers from the greatest column: 682,150 and 627,903 in a chart.", tools=[PV(4682150), PV(4627903)]),
            CS("4,682,150", "4,627,903", "ten thousands", "“The same, the same. 8 ten thousands is more than 2 ten thousands.”"),
            best=[PV(4682150), {"k": "numberline", "from": 4600000, "to": 4700000, "step": 10000, "labels": "ends", "marks": [4627903, 4682150]}, {"k": "arrowcards", "n": "4682150"}],
            tools=(PV(4682150), {"k": "numberline", "from": 4600000, "to": 4700000, "step": 10000, "labels": "ends", "marks": [4627903, 4682150]}), at=0)
# decision 7: the first 3 You Do problems are already ★ "Write &lt;, &gt; or =" (726,189 and 725,189; 96,121 and 96,211; 4,597,093 twice)
_C = "Reteach the prerequisite: compare from the greatest column. Put 45,312 and 45,321 in a chart with number cards; move right while the cards match."
_D = "Reteach the prerequisite: count the digits. Line up the ones in a chart: the number with more digits is greater."
_O = "Reteach the prerequisite: compare 2 numbers first. Sort 2 cards, then add the next card in its place."
_M = "Reteach the prerequisite: the millions column. Count 7 columns from the right on a chart: O, T, H, Th, TTh, HTh, M."
fill_teacher(L, {
    "prereq": [("“Start at the left. Which column is different first?”", _C), ("“Compare each column from the left.”", _C), ("“Count the digits. Which column is first?”", None)],
    "ido": [(None, _D), ("“Same? Move one column right.”", _C), ("“Count the digits first. Then compare from the left.”", _O)],
    "wedo": [(None, None), ("“How many digits does each number have?”", _D), ("“Which column decides? Is it true if they are equal?”", _C),
             ("“Thousands first. Tallest first.”", _O), ("“Count the digits.”", _D)],
    "youdo": [(None, _C), (None, _C), (None, _C), (None, _O), (None, _C), (None, _C),
              (None, "Reteach the prerequisite: ascending and descending. Stand 4 number cards in a staircase: going up is ascending."), (None, _C)],
    "exit": [("“Read it yourself. Line up the ones.”", _C), ("“Read it yourself. Count the digits first.”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write &lt;, &gt; or =" problems
